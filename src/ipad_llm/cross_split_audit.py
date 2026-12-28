"""Controlled cross-split fingerprint audit.

This module compares non-content fingerprints in an isolated audit operation.
It never returns held-out text, answers, shingle values, or raw identifiers.
Findings are audit evidence only: callers must not use them for curriculum,
training-parameter selection, or model tuning.
"""

from __future__ import annotations

import hashlib
import io
import json
import os
import re
import stat
from contextlib import ExitStack
from datetime import UTC, datetime
from collections.abc import Iterable, Iterator, Mapping
from dataclasses import asdict, dataclass
from pathlib import Path
from typing import Any, BinaryIO

from ipad_llm.snapshots import SnapshotIntegrityError, verified_snapshot
from ipad_llm.windows_security import secure_private_path


class CrossSplitAuditError(ValueError):
    """Raised when fingerprint inputs violate the audit boundary."""


def _hash(value: str) -> str:
    return hashlib.sha256(value.encode("utf-8")).hexdigest()


@dataclass(frozen=True, slots=True)
class Fingerprint:
    record_id_hash: str
    source_id_hash: str
    split: str
    digest: str
    signature: int
    shingles: frozenset[str]


@dataclass(frozen=True, slots=True)
class CrossSplitFinding:
    training_record_id_hash: str
    held_out_record_id_hash: str
    training_source_id_hash: str
    held_out_source_id_hash: str
    method: str
    jaccard: float
    hamming_distance: int


@dataclass(frozen=True, slots=True)
class CrossSplitAuditReport:
    schema_version: int
    training_fingerprints: int
    held_out_fingerprints: int
    exact_matches: int
    near_matches: int
    findings: tuple[CrossSplitFinding, ...]
    held_out_content_emitted: bool = False
    training_data_modified: bool = False
    curriculum_modified: bool = False


def _fingerprints(
    records: Iterable[Mapping[str, Any]], expected_split: str
) -> Iterator[Fingerprint]:
    for item in records:
        allowed_splits = (
            {"training", "training_validation", "development_benchmarks"}
            if expected_split == "non_held_out"
            else {expected_split}
        )
        if not isinstance(item, Mapping) or item.get("split") not in allowed_splits:
            raise CrossSplitAuditError("Fingerprint record has an unexpected split")
        record_id = item.get("record_id")
        source_id = item.get("source_id")
        digest = item.get("dedup_digest")
        signature = item.get("dedup_signature")
        shingles = item.get("dedup_shingles")
        if (
            not isinstance(record_id, str)
            or not isinstance(source_id, str)
            or not isinstance(digest, str)
            or not re.fullmatch(r"[0-9a-f]{64}", digest)
            or not isinstance(signature, str)
            or not re.fullmatch(r"[0-9a-f]{16}", signature)
            or not isinstance(shingles, list)
            or not all(isinstance(value, str) for value in shingles)
        ):
            raise CrossSplitAuditError("Record is missing valid deduplication fingerprints")
        yield Fingerprint(
            record_id_hash=_hash(record_id),
            source_id_hash=_hash(source_id),
            split=item["split"],
            digest=digest,
            signature=int(signature, 16),
            shingles=frozenset(_hash(value) for value in shingles),
        )


def _read_jsonl(snapshot: BinaryIO, expected_split: str) -> Iterator[dict[str, Any]]:
    snapshot.seek(0)
    wrapper = io.TextIOWrapper(snapshot, encoding="utf-8")
    try:
        for line in wrapper:
            if line.strip():
                try:
                    value = json.loads(line)
                except json.JSONDecodeError as error:
                    raise CrossSplitAuditError("Audit input contains invalid JSONL") from error
                if not isinstance(value, dict):
                    raise CrossSplitAuditError("Audit JSONL rows must be objects")
                if value.get("chunk_index") == 0:
                    allowed = (
                        {"training", "training_validation", "development_benchmarks"}
                        if expected_split == "non_held_out"
                        else {expected_split}
                    )
                    if value.get("split") not in allowed:
                        raise CrossSplitAuditError("Audit JSONL row has an unexpected split")
                    yield value
    except UnicodeError as error:
        raise CrossSplitAuditError("Audit input is not valid UTF-8 JSONL") from error
    finally:
        wrapper.detach()


def audit_cross_split_fingerprints(
    training_records: Iterable[Mapping[str, Any]],
    held_out_records: Iterable[Mapping[str, Any]],
    *,
    max_hamming_distance: int = 7,
    minimum_jaccard: float = 0.85,
    max_findings: int = 100_000,
    max_candidates_per_band: int = 50_000,
) -> CrossSplitAuditReport:
    """Compare non-content fingerprints; overflow aborts rather than hiding matches."""
    if (
        not 0 <= max_hamming_distance <= 7
        or not 0 < minimum_jaccard <= 1
        or max_findings < 1
        or max_candidates_per_band < 1
    ):
        raise CrossSplitAuditError("Invalid cross-split audit limits")
    training = list(_fingerprints(training_records, "non_held_out"))
    held_out = list(_fingerprints(held_out_records, "final_held_out"))
    exact: dict[str, list[Fingerprint]] = {}
    bands: dict[tuple[int, int], list[int]] = {}
    for index, item in enumerate(training):
        exact.setdefault(item.digest, []).append(item)
        for band_index in range(4):
            value = (item.signature >> (band_index * 16)) & 0xFFFF
            bands.setdefault((band_index, value), []).append(index)
    findings: list[CrossSplitFinding] = []
    exact_count = 0
    near_count = 0
    for protected in held_out:
        exact_candidates = exact.get(protected.digest, ())
        for candidate in exact_candidates:
            exact_count += 1
            findings.append(
                CrossSplitFinding(
                    candidate.record_id_hash,
                    protected.record_id_hash,
                    candidate.source_id_hash,
                    protected.source_id_hash,
                    "exact",
                    1.0,
                    0,
                )
            )
        if exact_candidates:
            if len(findings) >= max_findings:
                raise CrossSplitAuditError("Finding limit exceeded; audit is incomplete")
            continue
        candidate_indexes: set[int] = set()
        probe_radius = 1 if max_hamming_distance > 3 else 0
        for band_index in range(4):
            base = (protected.signature >> (band_index * 16)) & 0xFFFF
            probe_values = (
                (base,) if probe_radius == 0 else (base, *(base ^ (1 << bit) for bit in range(16)))
            )
            band_candidates: set[int] = set()
            for value in probe_values:
                band_candidates.update(bands.get((band_index, value), ()))
            if len(band_candidates) > max_candidates_per_band:
                raise CrossSplitAuditError(
                    "Cross-split LSH candidate limit exceeded; audit is incomplete"
                )
            candidate_indexes.update(band_candidates)
        for candidate_index in candidate_indexes:
            candidate = training[candidate_index]
            distance = (candidate.signature ^ protected.signature).bit_count()
            if distance > max_hamming_distance:
                continue
            union = candidate.shingles | protected.shingles
            similarity = len(candidate.shingles & protected.shingles) / len(union) if union else 1.0
            if similarity >= minimum_jaccard:
                near_count += 1
                findings.append(
                    CrossSplitFinding(
                        candidate.record_id_hash,
                        protected.record_id_hash,
                        candidate.source_id_hash,
                        protected.source_id_hash,
                        "near",
                        round(similarity, 6),
                        distance,
                    )
                )
                if len(findings) >= max_findings:
                    raise CrossSplitAuditError("Finding limit exceeded; audit is incomplete")
    return CrossSplitAuditReport(
        schema_version=1,
        training_fingerprints=len(training),
        held_out_fingerprints=len(held_out),
        exact_matches=exact_count,
        near_matches=near_count,
        findings=tuple(findings),
    )


def _append_audit_event(version_dir: Path, evaluation_run_id: str, digest: str) -> None:
    audit_path = version_dir.parent / ".evaluation-access.jsonl"
    if audit_path.is_symlink():
        raise CrossSplitAuditError("Evaluation audit log cannot be a symlink")
    flags = os.O_CREAT | os.O_APPEND | os.O_WRONLY | getattr(os, "O_NOFOLLOW", 0)
    descriptor = os.open(audit_path, flags, 0o600)
    try:
        if hasattr(os, "fchmod"):
            os.fchmod(descriptor, 0o600)
        event = {
            "event": "cross_split_fingerprint_audit",
            "evaluation_run_id": evaluation_run_id,
            "dataset_version": version_dir.name,
            "held_out_sha256": digest,
            "timestamp": datetime.now(UTC).isoformat(),
        }
        payload = (json.dumps(event, sort_keys=True) + "\n").encode("utf-8")
        offset = 0
        while offset < len(payload):
            offset += os.write(descriptor, payload[offset:])
        os.fsync(descriptor)
    finally:
        os.close(descriptor)
    if os.name == "nt":
        secure_private_path(audit_path, directory=False)


def _reject_symlink_components(path: Path) -> None:
    candidate = Path(os.path.abspath(path))
    for component in (candidate, *candidate.parents):
        if component.is_symlink():
            raise CrossSplitAuditError("Dataset version paths cannot contain symlink components")


def audit_published_version(
    version_dir: str | Path,
    *,
    evaluation_run_id: str,
    acknowledge_isolation: bool,
    max_hamming_distance: int = 7,
    minimum_jaccard: float = 0.85,
    max_findings: int = 100_000,
    max_candidates_per_band: int = 50_000,
) -> CrossSplitAuditReport:
    """Audit a published version only in an explicitly named evaluation context."""
    if (
        not acknowledge_isolation
        or not isinstance(evaluation_run_id, str)
        or not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9._:-]{0,127}", evaluation_run_id)
    ):
        raise CrossSplitAuditError(
            "Explicit evaluation identity and isolation acknowledgement are required"
        )
    root = Path(version_dir)
    if root.is_symlink() or not root.is_dir():
        raise CrossSplitAuditError("Dataset version directory is unsafe")
    if os.name != "nt":
        _reject_symlink_components(root)
    manifest_path = root / "dataset-manifest.json"
    if manifest_path.is_symlink() or not manifest_path.is_file():
        raise CrossSplitAuditError("Dataset manifest is missing or unsafe")
    if os.name == "nt":
        secure_private_path(manifest_path, directory=False)
    try:
        manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as error:
        raise CrossSplitAuditError("Dataset manifest cannot be read") from error
    if not isinstance(manifest, dict) or manifest.get("status") != "complete":
        raise CrossSplitAuditError("Only complete dataset versions can be audited")
    files = manifest.get("files")
    if not isinstance(files, dict):
        raise CrossSplitAuditError("Dataset manifest file inventory is invalid")
    training_paths = (
        root / "training.jsonl",
        root / "training_validation.jsonl",
        root / "development_benchmarks.jsonl",
    )
    held_out_path = root / "final_held_out.jsonl"
    if os.name == "nt":
        secure_private_path(root, directory=True)
    else:
        if stat.S_IMODE(root.stat().st_mode) & 0o077:
            raise CrossSplitAuditError("Dataset version directory permissions are not private")
        if held_out_path.is_symlink() or not held_out_path.is_file():
            raise CrossSplitAuditError("Held-out audit input is missing or unsafe")
        if stat.S_IMODE(held_out_path.stat().st_mode) & 0o077:
            raise CrossSplitAuditError("Held-out file permissions are not private")
    with ExitStack() as snapshots:
        verified_files = {}
        for path in (*training_paths, held_out_path):
            metadata = files.get(path.name)
            if path.is_symlink() or not path.is_file() or not isinstance(metadata, dict):
                raise CrossSplitAuditError("Audit input is missing or unsafe")
            digest = metadata.get("sha256")
            size = metadata.get("size_bytes")
            if (
                not isinstance(digest, str)
                or not re.fullmatch(r"[0-9a-f]{64}", digest)
                or type(size) is not int
                or size < 0
            ):
                raise CrossSplitAuditError("Audit input manifest metadata is invalid")
            try:
                verified_files[path.name] = snapshots.enter_context(
                    verified_snapshot(path, digest, size)
                )
            except SnapshotIntegrityError as error:
                raise CrossSplitAuditError(
                    "Audit input failed manifest integrity verification"
                ) from error
        _append_audit_event(root, evaluation_run_id, files[held_out_path.name]["sha256"])
        return audit_cross_split_fingerprints(
            (
                record
                for path in training_paths
                for record in _read_jsonl(verified_files[path.name], "non_held_out")
            ),
            _read_jsonl(verified_files[held_out_path.name], "final_held_out"),
            max_hamming_distance=max_hamming_distance,
            minimum_jaccard=minimum_jaccard,
            max_findings=max_findings,
            max_candidates_per_band=max_candidates_per_band,
        )


def write_audit_report(
    report: CrossSplitAuditReport,
    destination: str | Path,
    *,
    version_dir: str | Path,
) -> Path:
    """Write a content-free report atomically outside the protected dataset version."""
    requested = Path(destination)
    if requested.exists() or requested.is_symlink():
        raise CrossSplitAuditError("Audit report destination must not already exist")
    root = Path(version_dir).resolve()
    target = requested.resolve()
    if target.is_relative_to(root):
        raise CrossSplitAuditError("Audit reports must be stored outside the dataset version")
    payload = asdict(report)
    target.parent.mkdir(parents=True, exist_ok=True)
    temporary = target.with_name(f".{target.name}.tmp")
    if temporary.exists() or temporary.is_symlink():
        raise CrossSplitAuditError("Audit temporary path already exists")
    with temporary.open("x", encoding="utf-8") as stream:
        json.dump(payload, stream, sort_keys=True, indent=2)
        stream.write("\n")
        stream.flush()
        os.fsync(stream.fileno())
    temporary.replace(target)
    return target
