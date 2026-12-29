"""Versioned, licence-gated dataset engineering primitives.

This module deliberately uses the Python standard library. Source acquisition is
separate from processing; callers must provide an exact, reviewed source revision.
"""

from __future__ import annotations

import gzip
import hashlib
import json
import math
import re
from collections.abc import Iterator, Mapping
from dataclasses import asdict, dataclass, field
from datetime import UTC, datetime
from enum import StrEnum
from pathlib import Path
from typing import Any, TextIO


class DatasetError(ValueError):
    """Base error for invalid dataset metadata or records."""


class DatasetPolicyError(DatasetError):
    """Raised when a source has not passed the explicit inclusion policy."""


class DatasetSplit(StrEnum):
    TRAIN = "training"
    TRAIN_VALIDATION = "training_validation"
    DEVELOPMENT = "development_benchmarks"
    HELD_OUT = "final_held_out"


class ProcessingStatus(StrEnum):
    RESEARCH_ONLY = "research_only"
    PENDING_REVIEW = "pending_review"
    APPROVED = "approved"
    REJECTED = "rejected"


@dataclass(frozen=True, slots=True)
class SourceSpec:
    source_id: str
    publisher: str
    source_url: str
    revision: str
    subset: str
    license_id: str
    license_url: str
    provenance: str
    category: str
    approval_status: ProcessingStatus = ProcessingStatus.PENDING_REVIEW
    commercial_use: bool | None = None
    attribution_required: bool | None = None
    restrictions: tuple[str, ...] = ()
    upstream_sources: tuple[str, ...] = ()
    fixed_split: DatasetSplit | None = None
    evaluation_only: bool = False
    official_license_reference: str | None = None
    license_evidence_reference: str | None = None
    license_text_sha256: str | None = None
    commercial_use_assessment: str | None = None
    reviewer: str | None = None
    approval_timestamp: str | None = None
    approval_notes: str | None = None

    def validate(self, *, allow_noncommercial: bool = False) -> None:
        required = (
            self.source_id,
            self.publisher,
            self.source_url,
            self.revision,
            self.subset,
            self.license_id,
            self.license_url,
            self.provenance,
            self.category,
        )
        if any(not value.strip() for value in required):
            raise DatasetError("Source metadata contains an empty required field")
        source_parts = self.source_id.split("/")
        if not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9._/-]{0,255}", self.source_id) or any(
            part in {"", ".", ".."} for part in source_parts
        ):
            raise DatasetError("Source identifier must be a safe publisher/dataset path")
        if not re.fullmatch(r"[0-9a-f]{40}|[0-9a-f]{64}", self.revision):
            raise DatasetError("Source revision must be a pinned 40- or 64-character commit")
        if self.fixed_split is not None and not isinstance(self.fixed_split, DatasetSplit):
            raise DatasetError("fixed_split must be a supported DatasetSplit value")
        if not isinstance(self.evaluation_only, bool):
            raise DatasetError("evaluation_only must be boolean")
        if self.fixed_split is DatasetSplit.HELD_OUT and not self.evaluation_only:
            raise DatasetPolicyError(
                "Final held-out sources must be explicitly marked evaluation-only"
            )
        if self.evaluation_only and self.fixed_split not in {
            DatasetSplit.DEVELOPMENT,
            DatasetSplit.HELD_OUT,
        }:
            raise DatasetPolicyError(
                "Evaluation-only sources must be pinned to development or final held-out"
            )
        if self.approval_status is not ProcessingStatus.APPROVED:
            raise DatasetPolicyError("Dataset source has not been explicitly approved")
        if not isinstance(self.commercial_use, bool):
            raise DatasetPolicyError("Commercial-use permission must be explicitly reviewed")
        if not self.commercial_use and not allow_noncommercial:
            raise DatasetPolicyError("Non-commercial-only data is disabled by policy")
        if not isinstance(self.attribution_required, bool):
            raise DatasetPolicyError("Attribution obligations must be explicitly reviewed")
        if self.license_id.lower() in {"other", "unknown", "cc", ""}:
            raise DatasetPolicyError("Dataset licence is not a sufficiently specific identifier")
        evidence = (
            self.official_license_reference,
            self.license_evidence_reference,
            self.commercial_use_assessment,
            self.reviewer,
            self.approval_timestamp,
            self.approval_notes,
        )
        if any(not isinstance(value, str) or not value.strip() for value in evidence):
            raise DatasetPolicyError(
                "Approved sources require official licence, evidence, assessment, reviewer, "
                "timestamp and notes"
            )
        if self.license_text_sha256 is not None and not re.fullmatch(
            r"[0-9a-f]{64}", self.license_text_sha256
        ):
            raise DatasetPolicyError(
                "Licence text SHA-256 must be a 64-character lowercase hex digest"
            )
        try:
            datetime.fromisoformat(self.approval_timestamp.replace("Z", "+00:00"))
        except (TypeError, ValueError) as error:
            raise DatasetPolicyError("Approval timestamp must be ISO-8601") from error


@dataclass(frozen=True, slots=True)
class CorpusRecord:
    record_id: str
    text: str
    category: str
    source_id: str
    group_id: str = ""
    metadata: Mapping[str, Any] = field(default_factory=dict)

    @classmethod
    def from_mapping(
        cls,
        value: Mapping[str, Any],
        *,
        source_id: str,
        category: str,
    ) -> CorpusRecord:
        record_id = str(value.get("id") or value.get("record_id") or "").strip()
        if not record_id:
            raise DatasetError("Record is missing a stable id")
        text = normalise_record_text(value)
        group_id = str(value.get("group_id") or value.get("conversation_id") or record_id)
        return cls(
            record_id=record_id,
            text=text,
            category=category,
            source_id=source_id,
            group_id=group_id,
            metadata=_allowlisted_metadata(value),
        )


_METADATA_ALLOWLIST = frozenset({"language", "license_id", "subset", "dataset_name"})
_METADATA_VALUE = re.compile(r"^[A-Za-z0-9][A-Za-z0-9 ._+:/-]{0,127}$")
_METADATA_SENSITIVE = re.compile(
    r"(?:[A-Z0-9._%+-]+@[A-Z0-9.-]+\.[A-Z]{2,}|"
    r"(?:api[_-]?key|password|secret|token)\s*[:=]|"
    r"\+?\d[\d .()/-]{7,}\d)",
    re.IGNORECASE,
)


def _allowlisted_metadata(value: Mapping[str, Any]) -> dict[str, str]:
    """Keep only small, reviewed metadata fields; never copy arbitrary source payloads."""
    result: dict[str, str] = {}
    for key in _METADATA_ALLOWLIST:
        item = value.get(key)
        if not isinstance(item, str):
            continue
        candidate = item.strip()
        if (
            candidate
            and _METADATA_VALUE.fullmatch(candidate)
            and not _METADATA_SENSITIVE.search(candidate)
        ):
            result[key] = candidate
    return result


def normalise_record_text(value: Mapping[str, Any]) -> str:
    """Convert supported text and message records into a stable plain-text form."""
    raw = value.get("text") or value.get("content")
    if isinstance(raw, str):
        return raw.replace("\r\n", "\n").replace("\r", "\n").strip()
    messages = value.get("messages")
    if isinstance(messages, list):
        parts: list[str] = []
        for message in messages:
            if not isinstance(message, Mapping):
                continue
            role = str(message.get("role") or message.get("from") or "unknown").strip().lower()
            content = message.get("content") or message.get("value") or ""
            if isinstance(content, str) and content.strip():
                parts.append(f"{role}: {content.strip()}")
        return "\n".join(parts)
    raise DatasetError("Record must contain text/content or a messages list")


@dataclass(frozen=True, slots=True)
class SplitConfig:
    training: float = 0.90
    training_validation: float = 0.05
    development_benchmarks: float = 0.03
    final_held_out: float = 0.02
    seed: int = 20261226

    def __post_init__(self) -> None:
        values = (
            self.training,
            self.training_validation,
            self.development_benchmarks,
            self.final_held_out,
        )
        if any(not math.isfinite(value) or value < 0 for value in values):
            raise DatasetError("Split proportions must be finite and non-negative")
        if abs(sum(values) - 1.0) > 1e-9:
            raise DatasetError("Split proportions must sum to 1")


@dataclass(frozen=True, slots=True)
class ProcessingConfig:
    config_version: int = 1
    tokenizer_revision: str = "byte-bpe-v1"
    expected_vocab_size: int = 8192
    max_sequence_length: int = 512
    sequence_overlap: int = 0
    split: SplitConfig = field(default_factory=SplitConfig)
    near_duplicate_hamming_distance: int = 7
    max_duplicate_candidates_per_band: int = 512
    min_characters: int = 24
    min_unique_token_ratio: float = 0.12
    max_repeated_line_ratio: float = 0.60
    allow_noncommercial: bool = False
    retain_rejected_records: bool = False

    def __post_init__(self) -> None:
        if self.config_version != 1:
            raise DatasetError("Unsupported processing configuration version")
        if not isinstance(self.split, SplitConfig):
            raise DatasetError("split must be a validated SplitConfig")
        if not self.tokenizer_revision or self.expected_vocab_size != 8192:
            raise DatasetError("Processing requires the approved 8192-entry tokenizer")
        if (
            self.max_sequence_length < 1
            or not 0 <= self.sequence_overlap < self.max_sequence_length
        ):
            raise DatasetError("Invalid sequence length or overlap")
        if not 0 <= self.near_duplicate_hamming_distance <= 7:
            raise DatasetError("Near-duplicate distance must be between 0 and 7")
        if self.max_duplicate_candidates_per_band < 1:
            raise DatasetError("Duplicate candidate limit must be positive")
        if self.min_characters < 0 or not 0 <= self.min_unique_token_ratio <= 1:
            raise DatasetError("Invalid quality thresholds")
        if not 0 <= self.max_repeated_line_ratio <= 1:
            raise DatasetError("Invalid repeated-line threshold")
        if self.retain_rejected_records:
            raise DatasetError("Raw rejected-record retention is disabled for privacy")

    def fingerprint(self) -> str:
        payload = json.dumps(asdict(self), sort_keys=True, separators=(",", ":"))
        return hashlib.sha256(payload.encode()).hexdigest()


def stable_hash(value: str) -> str:
    return hashlib.sha256(value.encode()).hexdigest()


def assign_split(group_id: str, config: SplitConfig) -> DatasetSplit:
    """Assign whole groups deterministically so conversation siblings cannot leak."""
    digest = hashlib.sha256(f"{config.seed}:{group_id}".encode()).digest()
    fraction = int.from_bytes(digest[:8], "big") / 2**64
    edges = (
        (config.training, DatasetSplit.TRAIN),
        (config.training + config.training_validation, DatasetSplit.TRAIN_VALIDATION),
        (
            config.training + config.training_validation + config.development_benchmarks,
            DatasetSplit.DEVELOPMENT,
        ),
    )
    for edge, split in edges:
        if fraction < edge:
            return split
    return DatasetSplit.HELD_OUT


def iter_jsonl(path: str | Path) -> Iterator[dict[str, Any]]:
    """Stream JSONL or JSONL.GZ records; never load a full corpus into memory."""
    source = Path(path)
    opener = gzip.open if source.suffix == ".gz" else open
    with opener(source, "rt", encoding="utf-8") as stream:
        for line_number, line in enumerate(stream, start=1):
            if not line.strip():
                continue
            try:
                value = json.loads(line)
            except json.JSONDecodeError as error:
                raise DatasetError(f"Invalid JSON on line {line_number}") from error
            if not isinstance(value, dict):
                raise DatasetError(f"Expected a JSON object on line {line_number}")
            yield value


def write_jsonl(stream: TextIO, value: Mapping[str, Any]) -> None:
    stream.write(json.dumps(value, ensure_ascii=False, sort_keys=True, separators=(",", ":")))
    stream.write("\n")


def utc_timestamp() -> str:
    return datetime.now(UTC).isoformat()
