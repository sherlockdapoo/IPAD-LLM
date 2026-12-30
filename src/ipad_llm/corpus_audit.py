"""Fail-closed corpus manifest and tokenizer-count audit.

This module never downloads sources. It verifies already-authorised local JSONL
files against a pinned manifest and counts with the project's exact tokenizer.
"""

from __future__ import annotations

import hashlib
import json
from collections import defaultdict
from collections.abc import Mapping
from dataclasses import dataclass
from pathlib import Path, PureWindowsPath
from typing import Any, Protocol

from ipad_llm.datasets import DatasetError, DatasetSplit, iter_jsonl, normalise_record_text


class Encoder(Protocol):
    revision: str

    def encode(
        self, text: str, add_bos: bool = False, add_eos: bool = False
    ) -> list[int]: ...


@dataclass(frozen=True, slots=True)
class FileSpec:
    path: str
    sha256: str
    source_id: str
    subset: str
    split: DatasetSplit


def sha256_file(path: Path, chunk_size: int = 1024 * 1024) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as stream:
        while chunk := stream.read(chunk_size):
            digest.update(chunk)
    return digest.hexdigest()


def load_manifest(path: str | Path) -> tuple[dict[str, Any], list[FileSpec]]:
    manifest_path = Path(path)
    try:
        payload = json.loads(manifest_path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as error:
        raise DatasetError(f"Cannot read manifest: {error}") from error
    if not isinstance(payload, dict) or payload.get("format_version") != 1:
        raise DatasetError("Unsupported or malformed corpus manifest")
    if payload.get("approval_status") != "approved":
        raise DatasetError("Manifest is not explicitly approved for corpus counting")
    if payload.get("commercial_training") is not True:
        raise DatasetError("Manifest does not affirm commercial-training permission")
    evidence = payload.get("approval_evidence")
    if not isinstance(evidence, str) or not evidence.strip():
        raise DatasetError("Manifest must reference its approval evidence")
    tokenizer_revision = payload.get("tokenizer_revision")
    if not isinstance(tokenizer_revision, str) or not tokenizer_revision.strip():
        raise DatasetError("Manifest must pin the tokenizer revision")
    serialization_revision = payload.get("serialization_revision")
    if not isinstance(serialization_revision, str) or not serialization_revision.strip():
        raise DatasetError("Manifest must pin the text serialization revision")
    files_value = payload.get("files")
    if not isinstance(files_value, list) or not files_value:
        raise DatasetError("Manifest must contain at least one file")
    files: list[FileSpec] = []
    seen_paths: set[str] = set()
    for item in files_value:
        if not isinstance(item, Mapping):
            raise DatasetError("Manifest file entries must be objects")
        relative = item.get("path")
        digest = item.get("sha256")
        source_id = item.get("source_id")
        subset = item.get("subset")
        split_value = item.get("split")
        values = (relative, digest, source_id, subset, split_value)
        if not all(isinstance(value, str) and value.strip() for value in values):
            raise DatasetError("Manifest file entry is missing required string fields")
        if (
            Path(relative).is_absolute()
            or PureWindowsPath(relative).is_absolute()
            or "\\" in relative
            or ".." in Path(relative).parts
            or "\x00" in relative
        ):
            raise DatasetError("Manifest paths must be safe relative paths")
        if relative in seen_paths:
            raise DatasetError(f"Duplicate manifest path: {relative}")
        seen_paths.add(relative)
        if len(digest) != 64 or any(char not in "0123456789abcdef" for char in digest):
            raise DatasetError(f"Invalid SHA-256 for {relative}")
        if not relative.endswith((".jsonl", ".jsonl.gz")):
            raise DatasetError(f"Only JSONL and JSONL.GZ files are supported: {relative}")
        try:
            split = DatasetSplit(split_value)
        except ValueError as error:
            raise DatasetError(f"Unsupported split for {relative}") from error
        if item.get("language_verified") is not True:
            raise DatasetError(f"Language is not verified for {relative}")
        if item.get("rights_status") != "approved":
            raise DatasetError(f"Rights are not approved for {relative}")
        if item.get("source_approved") is not True:
            raise DatasetError(f"Source approval is missing for {relative}")
        files.append(FileSpec(relative, digest, source_id, subset, split))
    return payload, files


def audit_corpus(
    manifest_path: str | Path,
    data_root: str | Path,
    tokenizer: Encoder,
) -> dict[str, Any]:
    """Verify approved JSONL files and return reproducible split/token metrics.

    Exact duplicate text is counted once within a split. The same exact text or
    group/conversation ID appearing in different splits is a hard leakage error.
    """
    manifest, files = load_manifest(manifest_path)
    if tokenizer.revision != manifest["tokenizer_revision"]:
        raise DatasetError(
            f"Tokenizer revision mismatch: manifest={manifest['tokenizer_revision']!r}, "
            f"loaded={tokenizer.revision!r}"
        )
    root = Path(data_root).resolve()
    add_bos = manifest.get("add_bos", False)
    add_eos = manifest.get("add_eos", False)
    if not isinstance(add_bos, bool) or not isinstance(add_eos, bool):
        raise DatasetError("add_bos and add_eos must be booleans")

    metrics: dict[str, dict[str, int]] = defaultdict(
        lambda: {
            "files": 0,
            "raw_records": 0,
            "unique_records": 0,
            "duplicate_records": 0,
            "content_tokens": 0,
            "serialized_tokens": 0,
        }
    )
    seen_text_splits: dict[str, str] = {}
    unique_texts: set[str] = set()
    seen_groups: dict[str, str] = {}
    source_metrics: dict[str, dict[str, int]] = defaultdict(
        lambda: {
            "raw_records": 0,
            "unique_records": 0,
            "duplicate_records": 0,
            "serialized_tokens": 0,
        }
    )
    total_bytes = 0

    for spec in files:
        file_path = (root / spec.path).resolve()
        if root not in file_path.parents:
            raise DatasetError(f"Manifest path escapes data root: {spec.path}")
        if not file_path.is_file():
            raise DatasetError(f"Manifest file does not exist: {spec.path}")
        actual_hash = sha256_file(file_path)
        if actual_hash != spec.sha256:
            raise DatasetError(f"SHA-256 mismatch for {spec.path}")
        total_bytes += file_path.stat().st_size
        split_key = spec.split.value
        metrics[split_key]["files"] += 1

        for line_number, value in enumerate(iter_jsonl(file_path), start=1):
            metrics[split_key]["raw_records"] += 1
            source_metrics[spec.source_id]["raw_records"] += 1
            text = normalise_record_text(value)
            if not text:
                raise DatasetError(f"Empty text at {spec.path}:{line_number}")
            group_id = str(
                value.get("group_id") or value.get("conversation_id") or value.get("id") or ""
            )
            if group_id:
                group_key = f"{spec.source_id}:{group_id}"
                previous_split = seen_groups.setdefault(group_key, split_key)
                if previous_split != split_key:
                    raise DatasetError(f"Group leakage across splits: {group_key}")

            fingerprint = hashlib.sha256(text.encode("utf-8")).hexdigest()
            previous_split = seen_text_splits.setdefault(fingerprint, split_key)
            if previous_split != split_key:
                raise DatasetError(f"Exact-text leakage across splits: {fingerprint}")
            unique_key = f"{split_key}:{fingerprint}"
            if unique_key in unique_texts:
                metrics[split_key]["duplicate_records"] += 1
                source_metrics[spec.source_id]["duplicate_records"] += 1
                continue
            unique_texts.add(unique_key)

            content_ids = tokenizer.encode(text)
            serialized_ids = tokenizer.encode(text, add_bos=add_bos, add_eos=add_eos)
            metrics[split_key]["unique_records"] += 1
            metrics[split_key]["content_tokens"] += len(content_ids)
            metrics[split_key]["serialized_tokens"] += len(serialized_ids)
            source_metrics[spec.source_id]["unique_records"] += 1
            source_metrics[spec.source_id]["serialized_tokens"] += len(serialized_ids)

    return {
        "format_version": 1,
        "tokenizer_revision": tokenizer.revision,
        "serialization_revision": manifest["serialization_revision"],
        "manifest_sha256": sha256_file(Path(manifest_path)),
        "total_source_bytes": total_bytes,
        "splits": {key: dict(value) for key, value in sorted(metrics.items())},
        "sources": {key: dict(value) for key, value in sorted(source_metrics.items())},
        "training_tokens": metrics[DatasetSplit.TRAIN.value]["serialized_tokens"],
        "protected_tokens": {
            split.value: metrics[split.value]["serialized_tokens"]
            for split in (
                DatasetSplit.TRAIN_VALIDATION,
                DatasetSplit.DEVELOPMENT,
                DatasetSplit.HELD_OUT,
            )
            if split.value in metrics
        },
        "note": (
            "Counts are local JSONL records after exact-text deduplication; "
            "no source was downloaded."
        ),
    }
