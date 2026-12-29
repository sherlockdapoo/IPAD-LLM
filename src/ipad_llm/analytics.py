"""Verified corpus analytics derived from completed dataset manifests."""

from __future__ import annotations

import hashlib
import json
from dataclasses import dataclass
from pathlib import Path
from typing import Any

from ipad_llm.datasets import DatasetError


@dataclass(frozen=True, slots=True)
class CorpusAnalytics:
    source_records: int
    accepted_records: int
    rejected_records: int
    duplicate_records: int
    token_count: int
    tokens_by_category: dict[str, int]
    records_by_split: dict[str, int]
    rejections_by_reason: dict[str, int]
    average_sequence_length: float
    storage_bytes: int
    processing_status: str

    def to_dict(self) -> dict[str, Any]:
        return {
            "source_records": self.source_records,
            "accepted_records": self.accepted_records,
            "rejected_records": self.rejected_records,
            "duplicate_records": self.duplicate_records,
            "token_count": self.token_count,
            "tokens_by_category": dict(sorted(self.tokens_by_category.items())),
            "records_by_split": dict(sorted(self.records_by_split.items())),
            "rejections_by_reason": dict(sorted(self.rejections_by_reason.items())),
            "average_sequence_length": self.average_sequence_length,
            "storage_bytes": self.storage_bytes,
            "processing_status": self.processing_status,
        }


def read_analytics(version_dir: str | Path) -> CorpusAnalytics:
    root = Path(version_dir)
    manifest_path = root / "dataset-manifest.json"
    if root.is_symlink() or not root.is_dir():
        raise DatasetError("Dataset version directory is missing or unsafe")
    if not manifest_path.is_file() or manifest_path.is_symlink():
        raise DatasetError("Dataset manifest is missing or unsafe")
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    if manifest.get("status") != "complete":
        raise DatasetError("Analytics are unavailable for an incomplete dataset version")
    file_records = manifest.get("files")
    if not isinstance(file_records, dict):
        raise DatasetError("Dataset file inventory is missing")
    expected_names = set(file_records)
    actual_paths = list(root.rglob("*"))
    if any(path.is_symlink() for path in actual_paths):
        raise DatasetError("Dataset version contains a symbolic link")
    actual_names = {path.relative_to(root).as_posix() for path in actual_paths if path.is_file()}
    if expected_names | {"dataset-manifest.json"} != actual_names:
        raise DatasetError("Dataset file inventory does not match the version directory")
    for name, record in file_records.items():
        if (
            Path(name).name != name
            or Path(name).is_absolute()
            or not isinstance(record, dict)
            or set(record) != {"sha256", "size_bytes"}
        ):
            raise DatasetError("Dataset manifest contains an unsafe file record")
        if (
            not isinstance(record["sha256"], str)
            or len(record["sha256"]) != 64
            or any(character not in "0123456789abcdef" for character in record["sha256"])
            or isinstance(record["size_bytes"], bool)
            or not isinstance(record["size_bytes"], int)
            or record["size_bytes"] < 0
        ):
            raise DatasetError("Dataset manifest contains invalid integrity metadata")
        path = root / name
        if path.is_symlink() or not path.is_file():
            raise DatasetError(f"Dataset artifact is missing or unsafe: {name}")
        if name == "final_held_out.jsonl":
            if path.stat().st_size != record.get("size_bytes"):
                raise DatasetError("Protected held-out artifact size does not match its manifest")
            # General analytics must not read final evaluation content. The
            # dedicated evaluation reader verifies its hash and records access.
            continue
        digest_builder = hashlib.sha256()
        with path.open("rb") as stream:
            for chunk in iter(lambda: stream.read(1024 * 1024), b""):
                digest_builder.update(chunk)
        digest_matches = digest_builder.hexdigest() == record.get("sha256")
        size_matches = path.stat().st_size == record.get("size_bytes")
        if not digest_matches or not size_matches:
            raise DatasetError(f"Dataset artifact integrity check failed: {name}")
    stats = manifest.get("statistics")
    if not isinstance(stats, dict):
        raise DatasetError("Dataset statistics are missing")
    return CorpusAnalytics(
        source_records=int(stats["source_records"]),
        accepted_records=int(stats["accepted_records"]),
        rejected_records=int(stats["rejected_records"]),
        duplicate_records=int(stats["duplicate_records"]),
        token_count=int(stats["token_count"]),
        tokens_by_category={str(k): int(v) for k, v in stats["tokens_by_category"].items()},
        records_by_split={str(k): int(v) for k, v in stats["records_by_split"].items()},
        rejections_by_reason={str(k): int(v) for k, v in stats["rejections_by_reason"].items()},
        average_sequence_length=float(stats["average_sequence_length"]),
        storage_bytes=sum(path.stat().st_size for path in root.rglob("*") if path.is_file()),
        processing_status="complete",
    )
