"""Controlled cross-split fingerprint audit.

This module compares non-content fingerprints in an isolated audit operation.
It never returns held-out text, answers, shingle values, or raw identifiers.
Findings are audit evidence only: callers must not use them for curriculum,
training-parameter selection, or model tuning.
"""
from __future__ import annotations

import hashlib
import json
import re
from collections.abc import Iterable, Iterator, Mapping
from dataclasses import asdict, dataclass
from pathlib import Path
from typing import Any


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


def _fingerprints(records: Iterable[Mapping[str, Any]], expected_split: str) -> Iterator[Fingerprint]:
    for item in records:
        if not isinstance(item, Mapping) or item.get("split") != expected_split:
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
            split=expected_split,
            digest=digest,
            signature=int(signature, 16),
            shingles=frozenset(_hash(value) for value in shingles),
        )


def _read_jsonl(path: Path, expected_split: str) -> Iterator[dict[str, Any]]:
    if path.is_symlink() or not path.is_file():
        raise CrossSplitAuditError("Audit input must be a regular, non-symlink file")
    with path.open("r", encoding="utf-8") as stream:
        for line in stream:
            if line.strip():
                value = json.loads(line)
                if not isinstance(value, dict):
                    raise CrossSplitAuditError("Audit JSONL rows must be objects")
                if value.get("chunk_index") == 0:
                    yield value


def audit_cross_split_fingerprints(
    training_records: Iterable[Mapping[str, Any]],
    held_out_records: Iterable[Mapping[str, Any]],
    *,
    max_hamming_distance: int = 3,
    minimum_jaccard: float = 0.85,
    max_findings: int = 100_000,
) -> CrossSplitAuditReport:
    """Compare training and held-out fingerprints without changing either corpus."""
    if not 0 <= max_hamming_distance <= 3 or not 0 < minimum_jaccard <= 1 or max_findings < 1:
        raise CrossSplitAuditError("Invalid cross-split audit limits")
    training = list(_fingerprints(training_records, "training"))
    held_out = list(_fingerprints(held_out_records, "final_held_out"))
    exact: dict[str, list[Fingerprint]] = {}
    for item in training:
        exact.setdefault(item.digest, []).append(item)
    findings: list[CrossSplitFinding] = []
    exact_count = 0
    near_count = 0
    for protected in held_out:
        candidates = exact.get(protected.digest, ())
        for candidate in candidates:
            exact_count += 1
            findings.append(CrossSplitFinding(
                candidate.record_id_hash, protected.record_id_hash,
                candidate.source_id_hash, protected.source_id_hash,
                "exact", 1.0, 0,
            ))
        if candidates:
            if len(findings) >= max_findings:
                raise CrossSplitAuditError("Finding limit exceeded; audit is incomplete")
            continue
        for candidate in training:
            distance = (candidate.signature ^ protected.signature).bit_count()
            if distance > max_hamming_distance:
                continue
            union = candidate.shingles | protected.shingles
            similarity = len(candidate.shingles & protected.shingles) / len(union) if union else 1.0
            if similarity >= minimum_jaccard:
                near_count += 1
                findings.append(CrossSplitFinding(
                    candidate.record_id_hash, protected.record_id_hash,
                    candidate.source_id_hash, protected.source_id_hash,
                    "near", round(similarity, 6), distance,
                ))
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


def audit_published_version(
    version_dir: str | Path,
    *,
    max_hamming_distance: int = 3,
    minimum_jaccard: float = 0.85,
    max_findings: int = 100_000,
) -> CrossSplitAuditReport:
    """Run a controlled audit over a published version; never emits raw content."""
    root = Path(version_dir)
    if root.is_symlink() or not root.is_dir():
        raise CrossSplitAuditError("Dataset version directory is unsafe")
    training = _read_jsonl(root / "training.jsonl", "training")
    held_out = _read_jsonl(root / "final_held_out.jsonl", "final_held_out")
    return audit_cross_split_fingerprints(
        training, held_out,
        max_hamming_distance=max_hamming_distance,
        minimum_jaccard=minimum_jaccard,
        max_findings=max_findings,
    )


def write_audit_report(report: CrossSplitAuditReport, destination: str | Path) -> Path:
    """Write a content-free report atomically; destination must be outside the version."""
    target = Path(destination)
    if target.exists() or target.is_symlink():
        raise CrossSplitAuditError("Audit report destination must not already exist")
    payload = asdict(report)
    target.parent.mkdir(parents=True, exist_ok=True)
    temporary = target.with_name(f".{target.name}.tmp")
    if temporary.exists() or temporary.is_symlink():
        raise CrossSplitAuditError("Audit temporary path already exists")
    with temporary.open("x", encoding="utf-8") as stream:
        json.dump(payload, stream, sort_keys=True, indent=2)
        stream.write("\n")
        stream.flush()
        import os
        os.fsync(stream.fileno())
    temporary.replace(target)
    return target
