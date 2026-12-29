"""Streaming, auditable dataset processing and immutable version publication."""

from __future__ import annotations

import ctypes
import errno
import hashlib
import io
import json
import os
import re
import shutil
import socket
import stat
import sys
import tempfile
from collections import Counter
from collections.abc import Iterator, Mapping
from dataclasses import asdict
from pathlib import Path
from typing import Any

from ipad_llm.adapters import DEFAULT_ADAPTERS, DatasetAdapter
from ipad_llm.datasets import (
    CorpusRecord,
    DatasetError,
    DatasetPolicyError,
    DatasetSplit,
    ProcessingConfig,
    SourceSpec,
    assign_split,
    stable_hash,
    utc_timestamp,
    write_jsonl,
)
from ipad_llm.quality import DuplicateIndex, GroupAssignmentRegistry, assess_quality
from ipad_llm.snapshots import (
    SnapshotIntegrityError,
    verified_snapshot,
    verify_private_directory,
    verify_private_file,
)
from ipad_llm.windows_security import secure_private_path


class ProtectedEvaluationError(DatasetPolicyError):
    """Raised when held-out data is accessed outside an explicit evaluation flow."""


def _sha256_file(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def _process_is_alive(pid: int) -> bool:
    if pid < 1:
        return False
    if os.name != "nt":
        try:
            os.kill(pid, 0)
        except ProcessLookupError:
            return False
        except PermissionError:
            return True
        return True
    kernel32 = ctypes.WinDLL("kernel32", use_last_error=True)
    open_process = kernel32.OpenProcess
    open_process.argtypes = [ctypes.c_uint32, ctypes.c_int, ctypes.c_uint32]
    open_process.restype = ctypes.c_void_p
    handle = open_process(0x1000, False, pid)
    if not handle:
        error_number = ctypes.get_last_error()
        if error_number in {5, 87, 1168}:
            return error_number == 5
        raise OSError(error_number, "OpenProcess failed while checking lock owner")
    try:
        exit_code = ctypes.c_ulong()
        get_exit_code = kernel32.GetExitCodeProcess
        get_exit_code.argtypes = [ctypes.c_void_p, ctypes.POINTER(ctypes.c_ulong)]
        get_exit_code.restype = ctypes.c_int
        if not get_exit_code(handle, ctypes.byref(exit_code)):
            error_number = ctypes.get_last_error()
            raise OSError(error_number, "GetExitCodeProcess failed while checking lock owner")
        return exit_code.value == 259
    finally:
        close_handle = kernel32.CloseHandle
        close_handle.argtypes = [ctypes.c_void_p]
        close_handle.restype = ctypes.c_int
        close_handle(handle)


def _windows_move_write_through(source: Path, destination: Path, *, replace: bool) -> None:
    """Use same-volume Win32 rename with MOVEFILE_WRITE_THROUGH."""
    move_file = ctypes.WinDLL("kernel32", use_last_error=True).MoveFileExW
    move_file.argtypes = [ctypes.c_wchar_p, ctypes.c_wchar_p, ctypes.c_uint]
    move_file.restype = ctypes.c_int
    flags = 0x00000008 | (0x00000001 if replace else 0)
    if not move_file(str(source), str(destination), flags):
        error_number = ctypes.get_last_error()
        if error_number in {80, 183}:
            raise FileExistsError(destination)
        raise OSError(error_number, "MoveFileExW failed", str(destination))


def _promote_no_replace(staging: Path, destination: Path) -> None:
    """Atomically publish a directory without ever replacing an existing version."""
    if os.name == "nt":
        _windows_move_write_through(staging, destination, replace=False)
        return
    if sys.platform == "linux":
        libc = ctypes.CDLL(None, use_errno=True)
        renameat2 = getattr(libc, "renameat2", None)
        if renameat2 is None:
            raise DatasetError("This Linux platform lacks atomic no-replace directory promotion")
        renameat2.argtypes = [
            ctypes.c_int,
            ctypes.c_char_p,
            ctypes.c_int,
            ctypes.c_char_p,
            ctypes.c_uint,
        ]
        renameat2.restype = ctypes.c_int
        result = renameat2(-100, os.fsencode(staging), -100, os.fsencode(destination), 1)
        if result == 0:
            return
        error_number = ctypes.get_errno()
        if error_number == errno.EEXIST:
            raise FileExistsError(destination)
        raise OSError(error_number, os.strerror(error_number), str(destination))
    raise DatasetError("Safe atomic no-replace directory promotion is unsupported on this platform")


def _fsync_directory(path: Path) -> None:
    if os.name == "nt":
        # Windows has no portable POSIX-equivalent directory fsync. Critical
        # renames use MoveFileExW(MOVEFILE_WRITE_THROUGH); stale journal removal
        # is safe because replay is idempotent. Do not claim POSIX semantics.
        return
    descriptor = os.open(path, os.O_RDONLY)
    try:
        os.fsync(descriptor)
    finally:
        os.close(descriptor)


def _atomic_write_json(path: Path, value: Mapping[str, Any]) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    descriptor, temporary_name = tempfile.mkstemp(prefix=f".{path.name}.", dir=path.parent)
    temporary = Path(temporary_name)
    try:
        with os.fdopen(descriptor, "w", encoding="utf-8") as stream:
            json.dump(value, stream, ensure_ascii=False, sort_keys=True, indent=2)
            stream.write("\n")
            stream.flush()
            os.fsync(stream.fileno())
        if os.name == "nt":
            _windows_move_write_through(temporary, path, replace=True)
        else:
            os.replace(temporary, path)
        _fsync_directory(path.parent)
    finally:
        temporary.unlink(missing_ok=True)


def _fsync_staging_tree(staging: Path) -> None:
    for path in staging.iterdir():
        if path.is_file() and not path.is_symlink():
            with path.open("r+b") as stream:
                stream.flush()
                os.fsync(stream.fileno())
    _fsync_directory(staging)


def _index_identity(index: Any) -> str | None:
    database_path = getattr(index, "database_path", None)
    return str(Path(database_path).resolve()) if database_path is not None else None


def _verify_published_version(directory: Path) -> dict[str, Any]:
    manifest_path = directory / "dataset-manifest.json"
    if manifest_path.is_symlink() or not manifest_path.is_file():
        raise DatasetError("Published dataset is missing its regular manifest")
    try:
        manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as error:
        raise DatasetError("Published dataset manifest is unreadable") from error
    if not isinstance(manifest, dict) or manifest.get("status") != "complete":
        raise DatasetError("Published dataset manifest is not complete")
    files = manifest.get("files")
    if not isinstance(files, dict):
        raise DatasetError("Published dataset file inventory is invalid")
    expected = set(files) | {"dataset-manifest.json"}
    actual = {item.name for item in directory.iterdir()}
    if actual != expected:
        raise DatasetError("Published dataset file inventory does not match its manifest")
    for name, metadata in files.items():
        relative = Path(name)
        if relative.is_absolute() or ".." in relative.parts or len(relative.parts) != 1:
            raise DatasetError("Published dataset contains an unsafe inventory path")
        path = directory / relative
        if path.is_symlink() or not path.is_file() or not isinstance(metadata, dict):
            raise DatasetError("Published dataset contains an unsafe or missing artifact")
        if name == f"{DatasetSplit.HELD_OUT.value}.jsonl":
            if metadata.get("size_bytes") != path.stat().st_size:
                raise DatasetError("Published held-out artifact size does not match its manifest")
            continue
        if (
            metadata.get("sha256") != _sha256_file(path)
            or metadata.get("size_bytes") != path.stat().st_size
        ):
            raise DatasetError("Published dataset artifact failed integrity verification")
    return manifest


class DatasetProcessor:
    """Build a content-addressed dataset version from a reviewed, pinned source."""

    def __init__(
        self,
        config: ProcessingConfig,
        tokenizer: Any,
        *,
        duplicate_index: DuplicateIndex | None = None,
        held_out_duplicate_index: DuplicateIndex | None = None,
        group_assignment_registry: GroupAssignmentRegistry | None = None,
    ) -> None:
        if getattr(tokenizer, "revision", None) != config.tokenizer_revision:
            raise DatasetError("Tokenizer revision does not match processing configuration")
        if getattr(tokenizer, "vocab_size", None) != config.expected_vocab_size:
            raise DatasetError("Tokenizer vocabulary does not match the approved specification")
        if not callable(getattr(tokenizer, "encode", None)):
            raise DatasetError("Tokenizer must provide encode(text)")
        self.config = config
        self.tokenizer = tokenizer
        self.group_assignments = group_assignment_registry
        self.duplicates = (
            duplicate_index
            if duplicate_index is not None
            else DuplicateIndex(max_near_candidates=config.max_duplicate_candidates_per_band)
        )
        self.held_out_duplicates = (
            held_out_duplicate_index
            if held_out_duplicate_index is not None
            else DuplicateIndex(max_near_candidates=config.max_duplicate_candidates_per_band)
        )
        for index in (self.duplicates, self.held_out_duplicates):
            if (
                getattr(index, "candidate_limit", config.max_duplicate_candidates_per_band)
                != config.max_duplicate_candidates_per_band
            ):
                raise DatasetError("Duplicate index candidate limit must match ProcessingConfig")
        if self.duplicates is self.held_out_duplicates:
            raise DatasetError("Training and final held-out duplicate indexes must be separate")
        training_database = getattr(self.duplicates, "database_path", None)
        held_out_database = getattr(self.held_out_duplicates, "database_path", None)
        if (
            training_database is not None
            and held_out_database is not None
            and Path(training_database).resolve() == Path(held_out_database).resolve()
        ):
            raise DatasetError("Training and final held-out indexes cannot share a SQLite database")
        registry_database = getattr(self.group_assignments, "database_path", None)
        if registry_database is not None and any(
            database is not None and Path(database).resolve() == Path(registry_database).resolve()
            for database in (training_database, held_out_database)
        ):
            raise DatasetError("Group assignments must use a separate SQLite database")

    def process_jsonl(
        self,
        source: SourceSpec,
        input_path: str | Path,
        output_root: str | Path,
        *,
        version: str,
        adapter: DatasetAdapter | None = None,
    ) -> Path:
        source.validate(allow_noncommercial=self.config.allow_noncommercial)
        if not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9._-]{0,127}", version):
            raise DatasetError("Version must be a path-safe identifier of at most 128 characters")
        if not Path(input_path).is_file():
            raise FileNotFoundError(input_path)
        owns_registry = self.group_assignments is None
        if owns_registry:
            registry_path = (
                Path(os.path.abspath(output_root))
                / ".group-assignment-registry"
                / "registry.sqlite"
            )
            if any(
                database is not None and Path(database).resolve() == registry_path
                for database in (
                    getattr(self.duplicates, "database_path", None),
                    getattr(self.held_out_duplicates, "database_path", None),
                )
            ):
                raise DatasetError("Group assignments must use a separate SQLite database")
            self.group_assignments = GroupAssignmentRegistry(registry_path)
        try:
            return self._process_jsonl(
                source, input_path, output_root, version=version, adapter=adapter
            )
        finally:
            if owns_registry:
                self.group_assignments.close()
                self.group_assignments = None

    def _process_jsonl(
        self,
        source: SourceSpec,
        input_path: str | Path,
        output_root: str | Path,
        *,
        version: str,
        adapter: DatasetAdapter | None = None,
    ) -> Path:
        source.validate(allow_noncommercial=self.config.allow_noncommercial)
        output_base = Path(output_root)
        self.recover_publications(output_base)
        if not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9._-]{0,127}", version):
            raise DatasetError("Version must be a path-safe identifier of at most 128 characters")
        source_path = Path(input_path)
        selected_adapter = adapter or DEFAULT_ADAPTERS.get("text-jsonl-v1")
        if not source_path.is_file():
            raise FileNotFoundError(source_path)
        expected_source_hash = _sha256_file(source_path)
        destination = output_base / source.source_id.replace("/", "__") / version
        destination.parent.mkdir(parents=True, exist_ok=True)
        lock_path = destination.parent / f".{version}.processing.lock"
        journal_path = destination.parent / f".{version}.transaction.json"
        persistent_recovery = True
        operation_id = stable_hash(
            f"{source.source_id}:{source.revision}:{version}:"
            f"{self.config.fingerprint()}:{expected_source_hash}:{selected_adapter.name}"
        )
        try:
            descriptor = os.open(lock_path, os.O_CREAT | os.O_EXCL | os.O_WRONLY, 0o600)
        except FileExistsError as error:
            try:
                if lock_path.is_symlink():
                    raise DatasetError("Processing lock cannot be a symbolic link")
                owner = json.loads(lock_path.read_text(encoding="utf-8"))
                owner_pid = owner.get("pid")
                owner_host = owner.get("host")
                if owner_host == socket.gethostname() and isinstance(owner_pid, int):
                    if not _process_is_alive(owner_pid):
                        raise DatasetError(
                            "Stale dataset lock detected; inspect its journal and staging "
                            "directory before manually removing the lock"
                        ) from error
                elif owner_host != socket.gethostname():
                    raise DatasetError(
                        "Dataset lock belongs to another host; verify that operation before cleanup"
                    ) from error
            except (OSError, TypeError, json.JSONDecodeError, AttributeError):
                raise DatasetError(
                    "Dataset lock metadata is unreadable; manual inspection is required"
                ) from error
            raise DatasetError("Another processor owns this dataset version lock") from error
        lock_metadata = {
            "pid": os.getpid(),
            "host": socket.gethostname(),
            "operation_id": operation_id,
            "created_at": utc_timestamp(),
        }
        with os.fdopen(descriptor, "w", encoding="utf-8") as lock_stream:
            json.dump(lock_metadata, lock_stream, sort_keys=True)
            lock_stream.flush()
            os.fsync(lock_stream.fileno())
        if persistent_recovery:
            staging = destination.parent / f".{version}.staging-{operation_id[:16]}"
            try:
                if staging.exists():
                    raise DatasetError(
                        "An unjournalled staging directory already exists; "
                        "inspect it before retrying"
                    )
                _atomic_write_json(
                    journal_path,
                    {
                        "journal_version": 1,
                        "operation_id": operation_id,
                        "state": "processing",
                        "destination": str(destination.resolve()),
                        "staging": str(staging.resolve()),
                        "source_sha256": expected_source_hash,
                        "config_fingerprint": self.config.fingerprint(),
                        "duplicate_index_path": _index_identity(self.duplicates),
                        "held_out_duplicate_index_path": _index_identity(self.held_out_duplicates),
                        "group_assignment_registry_path": _index_identity(self.group_assignments),
                        "created_at": utc_timestamp(),
                    },
                )
                staging.mkdir(mode=0o700)
                if os.name == "nt":
                    secure_private_path(staging, directory=True)
            except Exception:
                if "staging" in locals():
                    shutil.rmtree(staging, ignore_errors=True)
                journal_path.unlink(missing_ok=True)
                lock_path.unlink(missing_ok=True)
                raise
        else:
            try:
                staging = Path(
                    tempfile.mkdtemp(prefix=f".{version}.staging-", dir=destination.parent)
                )
                if os.name == "nt":
                    secure_private_path(staging, directory=True)
            except Exception:
                if "staging" in locals():
                    shutil.rmtree(staging, ignore_errors=True)
                lock_path.unlink(missing_ok=True)
                raise
        stats: dict[str, Any] = {
            "source_records": 0,
            "accepted_records": 0,
            "rejected_records": 0,
            "duplicate_records": 0,
            "token_count": 0,
            "tokens_by_category": Counter(),
            "records_by_split": Counter(),
            "rejections_by_reason": Counter(),
            "sequence_length_sum": 0,
            "sequence_count": 0,
        }
        published = False
        index_committed = False
        transaction_started = False
        held_out_transaction_started = False
        registry_transaction_started = False
        try:
            ordered_indexes = sorted(
                (self.duplicates, self.held_out_duplicates),
                key=lambda index: _index_identity(index) or "",
            )
            for index in ordered_indexes:
                index.begin_transaction()
                if index is self.duplicates:
                    transaction_started = True
                else:
                    held_out_transaction_started = True
            self.group_assignments.begin_transaction()
            registry_transaction_started = True
            self.group_assignments.migrate_from_indexes(self.duplicates, self.held_out_duplicates)
            split_paths = {
                split: (staging / f"{split.value}.jsonl").open("w", encoding="utf-8")
                for split in DatasetSplit
            }
            rejected_path = (staging / "rejected.jsonl").open("w", encoding="utf-8")
            assignments_path = (staging / "group-assignments.jsonl").open("w", encoding="utf-8")
            try:
                for raw in selected_adapter.iter_records(source_path):
                    stats["source_records"] += 1
                    try:
                        record = CorpusRecord.from_mapping(
                            raw, source_id=source.source_id, category=source.category
                        )
                        quality = assess_quality(record, self.config)
                        if not quality.accepted:
                            self._reject(
                                rejected_path, raw, record.record_id, quality.reasons, stats
                            )
                            continue
                        token_ids = self.tokenizer.encode(record.text)
                        if not token_ids:
                            self._reject(
                                rejected_path, raw, record.record_id, ("empty_tokenisation",), stats
                            )
                            continue
                        if not isinstance(token_ids, list | tuple) or any(
                            type(token_id) is not int
                            or not 0 <= token_id < self.config.expected_vocab_size
                            for token_id in token_ids
                        ):
                            self._reject(
                                rejected_path, raw, record.record_id, ("invalid_token_ids",), stats
                            )
                            continue
                        split = source.fixed_split or assign_split(
                            record.group_id, self.config.split
                        )
                        known_assignment = self.group_assignments.group_assignment(record.group_id)
                        if known_assignment is not None and known_assignment != split.value:
                            self._reject(
                                rejected_path,
                                raw,
                                record.record_id,
                                ("conflicting_group_split_assignment",),
                                stats,
                            )
                            stats["duplicate_records"] += 1
                            continue
                        if known_assignment is None:
                            self.group_assignments.register_group_assignment(
                                record.group_id, split.value
                            )
                            write_jsonl(
                                assignments_path,
                                {
                                    "group_id_hash": stable_hash(record.group_id),
                                    "split": split.value,
                                },
                            )
                        active_duplicate_index = (
                            self.held_out_duplicates
                            if split is DatasetSplit.HELD_OUT
                            else self.duplicates
                        )
                        duplicate_reason = active_duplicate_index.check_and_add(
                            record.text,
                            self.config.near_duplicate_hamming_distance,
                            split=split.value,
                        )
                        if duplicate_reason:
                            self._reject(
                                rejected_path, raw, record.record_id, (duplicate_reason,), stats
                            )
                            stats["duplicate_records"] += 1
                            continue
                        normalised_record_text = " ".join(record.text.casefold().split())
                        dedup_digest = stable_hash(normalised_record_text)
                        dedup_signature = (
                            f"{active_duplicate_index.signature(normalised_record_text):016x}"
                        )
                        dedup_shingles = sorted(
                            active_duplicate_index._shingle_set(normalised_record_text)
                        )
                        stride = self.config.max_sequence_length - self.config.sequence_overlap
                        for chunk_index, start in enumerate(range(0, len(token_ids), stride)):
                            chunk = token_ids[start : start + self.config.max_sequence_length]
                            if not chunk:
                                continue
                            item = {
                                "record_id": record.record_id,
                                "parent_record_id": record.record_id,
                                "chunk_index": chunk_index,
                                "category": record.category,
                                "source_id": record.source_id,
                                "source_revision": source.revision,
                                "split": split.value,
                                "split_assignment": (
                                    "source_fixed" if source.fixed_split else "group_hash_v1"
                                ),
                                "group_id_hash": stable_hash(record.group_id),
                                "tokenizer_revision": self.config.tokenizer_revision,
                                "dedup_digest": dedup_digest if chunk_index == 0 else None,
                                "dedup_signature": (dedup_signature if chunk_index == 0 else None),
                                "dedup_shingles": dedup_shingles if chunk_index == 0 else None,
                                "token_ids": chunk,
                                "token_count": len(chunk),
                                "text_hash": stable_hash(record.text),
                                "quality_indicators": quality.indicators,
                                "metadata": dict(record.metadata),
                            }
                            write_jsonl(split_paths[split], item)
                            stats["token_count"] += len(chunk)
                            stats["tokens_by_category"][record.category] += len(chunk)
                            stats["sequence_length_sum"] += len(chunk)
                            stats["sequence_count"] += 1
                        stats["accepted_records"] += 1
                        stats["records_by_split"][split.value] += 1
                    except DatasetError as error:
                        self._reject(
                            rejected_path,
                            raw,
                            str(raw.get("id", "")),
                            (f"invalid_record:{error}",),
                            stats,
                        )
            finally:
                for stream in split_paths.values():
                    stream.close()
                rejected_path.close()
                assignments_path.close()

            held_out_path = staging / f"{DatasetSplit.HELD_OUT.value}.jsonl"
            if held_out_path.exists():
                os.chmod(held_out_path, 0o600)
                if os.name == "nt":
                    secure_private_path(held_out_path, directory=False)
            assignments_path = staging / "group-assignments.jsonl"
            os.chmod(assignments_path, 0o600)
            if os.name == "nt":
                secure_private_path(assignments_path, directory=False)
            file_hashes = {}
            for path in sorted(staging.glob("*.jsonl")):
                file_hashes[path.name] = {
                    "sha256": _sha256_file(path),
                    "size_bytes": path.stat().st_size,
                }
            if _sha256_file(source_path) != expected_source_hash:
                raise DatasetError("Source file changed during processing; refusing publication")
            source_metadata = asdict(source)
            source_metadata["approval_status"] = source.approval_status.value
            source_metadata["raw_file_sha256"] = expected_source_hash
            manifest = {
                "format_version": 1,
                "status": "complete",
                "operation_id": operation_id,
                "dataset_version": version,
                "source": source_metadata,
                "processing": {
                    "config": {
                        "config_version": self.config.config_version,
                        "tokenizer_revision": self.config.tokenizer_revision,
                        "expected_vocab_size": self.config.expected_vocab_size,
                        "max_sequence_length": self.config.max_sequence_length,
                        "sequence_overlap": self.config.sequence_overlap,
                        "split": {
                            "training": self.config.split.training,
                            "training_validation": self.config.split.training_validation,
                            "development_benchmarks": self.config.split.development_benchmarks,
                            "final_held_out": self.config.split.final_held_out,
                            "seed": self.config.split.seed,
                        },
                        "near_duplicate_hamming_distance": (
                            self.config.near_duplicate_hamming_distance
                        ),
                        "min_characters": self.config.min_characters,
                        "min_unique_token_ratio": self.config.min_unique_token_ratio,
                        "max_repeated_line_ratio": self.config.max_repeated_line_ratio,
                    },
                    "config_fingerprint": self.config.fingerprint(),
                    "software_version": "0.1.0",
                    "adapter": selected_adapter.name,
                    "split_assignment_policy": (
                        "source_fixed" if source.fixed_split else "sha256_group_bucket_v1"
                    ),
                    "created_at": utc_timestamp(),
                },
                "statistics": {
                    "source_records": stats["source_records"],
                    "accepted_records": stats["accepted_records"],
                    "rejected_records": stats["rejected_records"],
                    "duplicate_records": stats["duplicate_records"],
                    "token_count": stats["token_count"],
                    "tokens_by_category": dict(stats["tokens_by_category"]),
                    "records_by_split": dict(stats["records_by_split"]),
                    "rejections_by_reason": dict(stats["rejections_by_reason"]),
                    "average_sequence_length": (
                        stats["sequence_length_sum"] / stats["sequence_count"]
                        if stats["sequence_count"]
                        else 0.0
                    ),
                },
                "files": file_hashes,
            }
            (staging / "dataset-manifest.json").write_text(
                json.dumps(manifest, ensure_ascii=False, sort_keys=True, indent=2) + "\n",
                encoding="utf-8",
            )
            _fsync_staging_tree(staging)
            if persistent_recovery:
                _atomic_write_json(
                    journal_path,
                    {
                        "journal_version": 1,
                        "operation_id": operation_id,
                        "state": "prepared",
                        "destination": str(destination.resolve()),
                        "staging": str(staging.resolve()),
                        "source_sha256": expected_source_hash,
                        "config_fingerprint": self.config.fingerprint(),
                        "duplicate_index_path": _index_identity(self.duplicates),
                        "held_out_duplicate_index_path": _index_identity(self.held_out_duplicates),
                        "group_assignment_registry_path": _index_identity(self.group_assignments),
                        "created_at": utc_timestamp(),
                    },
                )
            _promote_no_replace(staging, destination)
            published = True
            _fsync_directory(destination.parent)
            if persistent_recovery:
                _atomic_write_json(
                    journal_path,
                    {
                        "journal_version": 1,
                        "operation_id": operation_id,
                        "state": "published",
                        "destination": str(destination.resolve()),
                        "staging": str(staging.resolve()),
                        "source_sha256": expected_source_hash,
                        "config_fingerprint": self.config.fingerprint(),
                        "duplicate_index_path": _index_identity(self.duplicates),
                        "held_out_duplicate_index_path": _index_identity(self.held_out_duplicates),
                        "group_assignment_registry_path": _index_identity(self.group_assignments),
                        "created_at": utc_timestamp(),
                    },
                )
            self.duplicates.commit_transaction()
            transaction_started = False
            if held_out_transaction_started:
                self.held_out_duplicates.commit_transaction()
                held_out_transaction_started = False
            if registry_transaction_started:
                self.group_assignments.commit_transaction()
                registry_transaction_started = False
            index_committed = True
            journal_path.unlink(missing_ok=True)
            _fsync_directory(destination.parent)
            return destination
        except Exception:
            if transaction_started:
                self.duplicates.rollback_transaction()
            if held_out_transaction_started:
                self.held_out_duplicates.rollback_transaction()
            if registry_transaction_started:
                self.group_assignments.rollback_transaction()
            # Once a journaled version has been promoted, keep it and the journal
            # for recovery if the SQLite commit or journal cleanup is uncertain.
            if published and not journal_path.exists() and not index_committed:
                shutil.rmtree(destination, ignore_errors=True)
                _fsync_directory(destination.parent)
            shutil.rmtree(staging, ignore_errors=True)
            if not journal_path.exists() or not published:
                journal_path.unlink(missing_ok=True)
            raise
        finally:
            lock_path.unlink(missing_ok=True)

    def recover_publications(self, output_root: str | Path) -> dict[str, int]:
        owns_registry = self.group_assignments is None
        if owns_registry:
            registry_path = (
                Path(os.path.abspath(output_root))
                / ".group-assignment-registry"
                / "registry.sqlite"
            )
            if any(
                database is not None and Path(database).resolve() == registry_path
                for database in (
                    getattr(self.duplicates, "database_path", None),
                    getattr(self.held_out_duplicates, "database_path", None),
                )
            ):
                raise DatasetError("Group assignments must use a separate SQLite database")
            self.group_assignments = GroupAssignmentRegistry(registry_path)
        try:
            return self._recover_publications(output_root)
        finally:
            if owns_registry:
                self.group_assignments.close()
                self.group_assignments = None

    def _recover_publications(self, output_root: str | Path) -> dict[str, int]:
        """Reconcile journals against separately scoped persistent dedup indexes."""
        training_recover = getattr(self.duplicates, "recover_published_version", None)
        held_out_recover = getattr(self.held_out_duplicates, "recover_published_version", None)
        if self.group_assignments is None:
            raise DatasetError("Group-assignment registry is unavailable")
        root = Path(output_root).resolve()
        legacy_registry_path = (
            Path(os.path.abspath(output_root)) / ".group-assignment-registry.sqlite"
        )
        legacy_registry_exists = os.path.lexists(legacy_registry_path)
        self.group_assignments.migrate_from_legacy_registry(legacy_registry_path)
        accepted_registry_identities = {_index_identity(self.group_assignments)}
        if legacy_registry_exists:
            accepted_registry_identities.add(str(legacy_registry_path.resolve()))
        if not root.exists():
            self.group_assignments.migrate_from_indexes(self.duplicates, self.held_out_duplicates)
            return {"recovered": 0, "discarded": 0}
        journal_paths = sorted(root.rglob(".*.transaction.json"))
        if not journal_paths:
            self.group_assignments.migrate_from_indexes(self.duplicates, self.held_out_duplicates)
            return {"recovered": 0, "discarded": 0}
        recovered = 0
        discarded = 0
        for journal_path in journal_paths:
            if journal_path.is_symlink() or not journal_path.is_file():
                raise DatasetError("Unsafe publication journal encountered")
            lock_path = journal_path.with_name(
                journal_path.name.removesuffix(".transaction.json") + ".processing.lock"
            )
            if lock_path.exists():
                if lock_path.is_symlink() or not lock_path.is_file():
                    raise DatasetError("Unsafe processing lock encountered during recovery")
                try:
                    owner = json.loads(lock_path.read_text(encoding="utf-8"))
                    owner_pid = owner.get("pid")
                    owner_host = owner.get("host")
                    if owner_host != socket.gethostname():
                        raise DatasetError(
                            "A journal is locked by another host; recovery is deferred"
                        )
                    if type(owner_pid) is not int or owner_pid < 1:
                        raise DatasetError("Processing lock has no valid process ID")
                    if _process_is_alive(owner_pid):
                        continue
                except (OSError, TypeError, json.JSONDecodeError, AttributeError) as error:
                    raise DatasetError("Processing lock metadata is unreadable") from error
            try:
                journal = json.loads(journal_path.read_text(encoding="utf-8"))
                if (
                    not isinstance(journal, dict)
                    or journal.get("journal_version") != 1
                    or journal.get("state") not in {"processing", "prepared", "published"}
                ):
                    raise DatasetError("Malformed publication journal")
                if journal.get("duplicate_index_path") != _index_identity(self.duplicates):
                    raise DatasetError(
                        "Publication journal refers to a different training duplicate index"
                    )
                if journal.get("held_out_duplicate_index_path") != _index_identity(
                    self.held_out_duplicates
                ):
                    raise DatasetError(
                        "Publication journal refers to a different held-out duplicate index"
                    )
                if (
                    journal.get(
                        "group_assignment_registry_path", _index_identity(self.group_assignments)
                    )
                    not in accepted_registry_identities
                ):
                    raise DatasetError(
                        "Publication journal refers to a different group-assignment registry"
                    )
                destination = Path(journal["destination"]).resolve()
                staging = Path(journal["staging"]).resolve()
                if not destination.is_relative_to(root) or not staging.is_relative_to(root):
                    raise DatasetError("Publication journal path escapes the dataset root")
                if destination.parent != journal_path.parent.resolve():
                    raise DatasetError(
                        "Publication journal destination does not match its location"
                    )
                if destination.exists():
                    manifest = _verify_published_version(destination)
                    if manifest.get("operation_id") != journal.get("operation_id"):
                        raise DatasetError(
                            "Published version operation identity does not match journal"
                        )
                    if manifest.get("source", {}).get("raw_file_sha256") != journal.get(
                        "source_sha256"
                    ):
                        raise DatasetError("Published version source hash does not match journal")
                    if manifest.get("processing", {}).get("config_fingerprint") != journal.get(
                        "config_fingerprint"
                    ):
                        raise DatasetError("Published version configuration does not match journal")
                    self.group_assignments.migrate_from_indexes(
                        self.duplicates, self.held_out_duplicates
                    )
                    if callable(training_recover):
                        training_recover(
                            destination,
                            splits=(
                                "training",
                                "training_validation",
                                "development_benchmarks",
                            ),
                            group_splits=(),
                        )
                    if callable(held_out_recover):
                        _append_held_out_access_audit(
                            destination,
                            event="held_out_dedup_recovery",
                            evaluation_run_id=f"recovery-{journal['operation_id']}",
                            expected_sha256=manifest.get("files", {})
                            .get("final_held_out.jsonl", {})
                            .get("sha256"),
                        )
                        held_out_recover(
                            destination,
                            splits=("final_held_out",),
                            group_splits=(),
                        )
                    self.group_assignments.recover_published_version(destination)
                    recovered += 1
                else:
                    if journal.get("state") == "published":
                        raise DatasetError(
                            "Published journal points to a missing version; "
                            "duplicate-index state is uncertain"
                        )
                    self.group_assignments.migrate_from_indexes(
                        self.duplicates, self.held_out_duplicates
                    )
                    discarded += 1
                if staging.exists():
                    if staging.is_symlink() or staging.parent != destination.parent:
                        raise DatasetError("Unsafe abandoned staging directory")
                    shutil.rmtree(staging)
                journal_path.unlink()
                lock_path.unlink(missing_ok=True)
                _fsync_directory(journal_path.parent)
            except (KeyError, OSError, TypeError, json.JSONDecodeError) as error:
                raise DatasetError(
                    f"Cannot recover publication journal {journal_path.name}"
                ) from error
        return {"recovered": recovered, "discarded": discarded}

    def _reject(self, stream, raw: Mapping[str, Any], record_id: str, reasons, stats) -> None:
        stats["rejected_records"] += 1
        for reason in reasons:
            stats["rejections_by_reason"][reason] += 1
        audit = {
            "record_id_hash": stable_hash(record_id) if record_id else None,
            "reasons": list(reasons),
            "raw_record_hash": stable_hash(json.dumps(raw, ensure_ascii=False, sort_keys=True)),
        }
        write_jsonl(stream, audit)


def _append_held_out_access_audit(
    version_path: Path,
    *,
    event: str,
    evaluation_run_id: str,
    expected_sha256: str | None = None,
) -> str:
    held_out_path = version_path / f"{DatasetSplit.HELD_OUT.value}.jsonl"
    if version_path.is_symlink() or held_out_path.is_symlink():
        raise ProtectedEvaluationError("Held-out audit refuses symbolic-link paths")
    descriptor = os.open(held_out_path, os.O_RDONLY | getattr(os, "O_NOFOLLOW", 0))
    stream = os.fdopen(descriptor, "rb")
    if not stat.S_ISREG(os.fstat(descriptor).st_mode):
        stream.close()
        raise ProtectedEvaluationError("Held-out audit requires a regular file")
    digest = hashlib.sha256()
    for chunk in iter(lambda: stream.read(1024 * 1024), b""):
        digest.update(chunk)
    stream.close()
    digest_value = digest.hexdigest()
    if expected_sha256 is not None and digest_value != expected_sha256:
        raise DatasetError("Held-out artifact failed its manifest hash during audited access")
    audit_path = version_path.parent / ".evaluation-access.jsonl"
    if audit_path.is_symlink():
        raise ProtectedEvaluationError("Evaluation audit log cannot be a symbolic link")
    audit_descriptor = os.open(
        audit_path,
        os.O_CREAT | os.O_APPEND | os.O_WRONLY | getattr(os, "O_NOFOLLOW", 0),
        0o600,
    )
    try:
        if hasattr(os, "fchmod"):
            os.fchmod(audit_descriptor, 0o600)
        os.write(
            audit_descriptor,
            (
                json.dumps(
                    {
                        "event": event,
                        "evaluation_run_id": evaluation_run_id,
                        "dataset_version": version_path.name,
                        "held_out_sha256": digest_value,
                        "timestamp": utc_timestamp(),
                    },
                    sort_keys=True,
                )
                + "\n"
            ).encode("utf-8"),
        )
        os.fsync(audit_descriptor)
    finally:
        os.close(audit_descriptor)
    return digest_value


def read_training_split(
    version_dir: str | Path, split: DatasetSplit | str
) -> Iterator[dict[str, Any]]:
    """Stream a manifest-verified non-held-out split from a stable snapshot."""
    try:
        selected_split = DatasetSplit(split)
    except (TypeError, ValueError) as error:
        raise DatasetError("Unknown dataset split") from error
    if selected_split is DatasetSplit.HELD_OUT:
        raise ProtectedEvaluationError(
            "Final held-out data is unavailable to training or general-purpose readers"
        )

    version_path = Path(version_dir)
    if version_path.is_symlink() or not version_path.is_dir():
        raise ProtectedEvaluationError("Dataset version directory must be a real directory")

    manifest_path = version_path / "dataset-manifest.json"
    if manifest_path.is_symlink():
        raise DatasetError("Training reader refuses a symbolic-link manifest")
    try:
        manifest_descriptor = os.open(manifest_path, os.O_RDONLY | getattr(os, "O_NOFOLLOW", 0))
    except FileNotFoundError as error:
        raise DatasetError("Training reader requires a dataset manifest") from error
    with os.fdopen(manifest_descriptor, "r", encoding="utf-8") as manifest_stream:
        if not stat.S_ISREG(os.fstat(manifest_descriptor).st_mode):
            raise DatasetError("Training manifest must be a regular file")
        try:
            manifest = json.load(manifest_stream)
        except (OSError, UnicodeError, json.JSONDecodeError) as error:
            raise DatasetError("Training dataset manifest is unreadable") from error

    files = manifest.get("files") if isinstance(manifest, dict) else None
    metadata = files.get(f"{selected_split.value}.jsonl") if isinstance(files, dict) else None
    if (
        not isinstance(manifest, dict)
        or manifest.get("status") != "complete"
        or not isinstance(metadata, dict)
        or not isinstance(metadata.get("sha256"), str)
        or not re.fullmatch(r"[0-9a-f]{64}", metadata["sha256"])
        or type(metadata.get("size_bytes")) is not int
        or metadata["size_bytes"] < 0
    ):
        raise DatasetError("Training split is absent from a valid complete manifest")

    path = version_path / f"{selected_split.value}.jsonl"
    if path.is_symlink():
        raise ProtectedEvaluationError("Training readers refuse symbolic-link split files")
    try:
        descriptor = os.open(path, os.O_RDONLY | getattr(os, "O_NOFOLLOW", 0))
    except FileNotFoundError as error:
        raise DatasetError("Manifest-listed training artifact is missing") from error

    # Copy to a private temporary snapshot while hashing. Consumers never receive
    # records until the complete source artifact has passed integrity checks.
    with (
        os.fdopen(descriptor, "rb") as source_stream,
        tempfile.TemporaryFile(mode="w+b") as snapshot,
    ):
        initial_stat = os.fstat(descriptor)
        if not stat.S_ISREG(initial_stat.st_mode):
            raise DatasetError("Training split artifact must be a regular file")
        digest = hashlib.sha256()
        size = 0
        for chunk in iter(lambda: source_stream.read(1024 * 1024), b""):
            digest.update(chunk)
            size += len(chunk)
            snapshot.write(chunk)
        final_stat = os.fstat(descriptor)
        if (
            digest.hexdigest() != metadata["sha256"]
            or size != metadata["size_bytes"]
            or initial_stat.st_size != final_stat.st_size
            or initial_stat.st_mtime_ns != final_stat.st_mtime_ns
            or initial_stat.st_ino != final_stat.st_ino
        ):
            raise DatasetError("Training split artifact failed manifest integrity verification")

        snapshot.seek(0)
        with io.TextIOWrapper(snapshot, encoding="utf-8") as stream:
            for line_number, line in enumerate(stream, start=1):
                if not line.strip():
                    continue
                try:
                    record = json.loads(line)
                except json.JSONDecodeError as error:
                    raise DatasetError(
                        f"Training split contains invalid JSON on line {line_number}"
                    ) from error
                if not isinstance(record, dict) or record.get("split") != selected_split.value:
                    raise DatasetError(
                        f"Training split contains a record assigned to another split "
                        f"on line {line_number}"
                    )
                yield record


def read_final_held_out_for_evaluation(
    version_dir: str | Path, *, evaluation_run_id: str, acknowledge_isolation: bool
) -> Iterator[dict[str, Any]]:
    """Open final held-out data only through an explicitly named evaluation operation."""
    if (
        not acknowledge_isolation
        or not isinstance(evaluation_run_id, str)
        or not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9._:-]{0,127}", evaluation_run_id)
    ):
        raise ProtectedEvaluationError(
            "Explicit evaluation-run identity and isolation acknowledgement are required"
        )
    version_path = Path(version_dir)
    try:
        verify_private_directory(version_path)
    except SnapshotIntegrityError as error:
        raise ProtectedEvaluationError(
            "Dataset version directory must be private and contain no symlinks or unsafe paths"
        ) from error
    path = version_path / f"{DatasetSplit.HELD_OUT.value}.jsonl"
    if path.is_symlink():
        raise ProtectedEvaluationError("Evaluation reader refuses symbolic-link held-out files")
    if not path.is_file():
        raise FileNotFoundError(path)
    if os.name != "nt":
        try:
            verify_private_file(path)
        except SnapshotIntegrityError as error:
            raise DatasetError("Held-out source file must be private and regular") from error
    audit_path = version_path.parent / ".evaluation-access.jsonl"
    if audit_path.is_symlink():
        raise ProtectedEvaluationError("Evaluation audit log cannot be a symbolic link")
    manifest_path = version_path / "dataset-manifest.json"
    if manifest_path.is_symlink() or not manifest_path.is_file():
        raise DatasetError("Held-out evaluation manifest is missing or unsafe")
    if os.name == "nt":
        secure_private_path(manifest_path, directory=False)
    try:
        manifest_descriptor = os.open(manifest_path, os.O_RDONLY | getattr(os, "O_NOFOLLOW", 0))
        with os.fdopen(manifest_descriptor, "r", encoding="utf-8") as manifest_stream:
            if not stat.S_ISREG(os.fstat(manifest_descriptor).st_mode):
                raise DatasetError("Held-out evaluation manifest must be a regular file")
            manifest = json.load(manifest_stream)
    except (OSError, UnicodeError, json.JSONDecodeError) as error:
        raise DatasetError("Held-out evaluation manifest is unreadable") from error
    file_inventory = manifest.get("files") if isinstance(manifest, dict) else None
    file_metadata = file_inventory.get(path.name) if isinstance(file_inventory, dict) else None
    if (
        not isinstance(manifest, dict)
        or manifest.get("status") != "complete"
        or not isinstance(file_metadata, dict)
        or not isinstance(file_metadata.get("sha256"), str)
        or not re.fullmatch(r"[0-9a-f]{64}", file_metadata["sha256"])
        or type(file_metadata.get("size_bytes")) is not int
        or file_metadata.get("size_bytes") < 0
    ):
        raise DatasetError("Held-out evaluation manifest metadata is invalid")

    try:
        snapshot_context = verified_snapshot(
            path,
            file_metadata["sha256"],
            file_metadata["size_bytes"],
            require_private_source=True,
        )
        with snapshot_context as snapshot:
            audit = {
                "event": "final_held_out_read",
                "evaluation_run_id": evaluation_run_id,
                "dataset_version": version_path.name,
                "held_out_sha256": file_metadata["sha256"],
                "timestamp": utc_timestamp(),
            }
            audit_descriptor = os.open(
                audit_path,
                os.O_CREAT | os.O_APPEND | os.O_WRONLY | getattr(os, "O_NOFOLLOW", 0),
                0o600,
            )
            try:
                if hasattr(os, "fchmod"):
                    os.fchmod(audit_descriptor, 0o600)
                os.write(
                    audit_descriptor,
                    (json.dumps(audit, sort_keys=True) + "\n").encode("utf-8"),
                )
                os.fsync(audit_descriptor)
            finally:
                os.close(audit_descriptor)

            with io.TextIOWrapper(snapshot, encoding="utf-8") as stream:
                try:
                    for line_number, line in enumerate(stream, start=1):
                        if not line.strip():
                            continue
                        try:
                            record = json.loads(line)
                        except json.JSONDecodeError as error:
                            raise DatasetError(
                                f"Held-out evaluation artifact contains invalid JSON "
                                f"on line {line_number}"
                            ) from error
                        if not isinstance(record, dict):
                            raise DatasetError(
                                f"Held-out evaluation artifact row must be an object "
                                f"on line {line_number}"
                            )
                        if record.get("split") != DatasetSplit.HELD_OUT.value:
                            raise DatasetError(
                                f"Held-out evaluation artifact contains a record assigned "
                                f"to another split on line {line_number}"
                            )
                        yield record
                except UnicodeError as error:
                    raise DatasetError(
                        "Held-out evaluation artifact is not valid UTF-8 JSONL"
                    ) from error
    except SnapshotIntegrityError as error:
        raise DatasetError(
            "Held-out evaluation artifact failed manifest integrity verification"
        ) from error
