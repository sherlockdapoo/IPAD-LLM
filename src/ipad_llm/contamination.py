"""Deterministic, reviewable benchmark-contamination screening.

This module compares corpus candidates only with explicitly supplied benchmark
references (normally development benchmarks). It deliberately does not load or
open final held-out evaluation material.
"""

from __future__ import annotations

import hashlib
import re
import unicodedata
from collections import defaultdict
from collections.abc import Iterable
from dataclasses import dataclass


class ContaminationError(ValueError):
    """Raised when contamination inputs violate the evaluation boundary."""


def _normalise(value: str) -> str:
    return " ".join(re.findall(r"\w+", unicodedata.normalize("NFKC", value).casefold()))


def _ngrams(tokens: list[str], size: int) -> frozenset[str]:
    if not tokens:
        return frozenset()
    if len(tokens) < size:
        return frozenset({" ".join(tokens)})
    return frozenset(
        " ".join(tokens[index : index + size]) for index in range(len(tokens) - size + 1)
    )


def _digest(value: str) -> str:
    return hashlib.sha256(value.encode("utf-8")).hexdigest()


def _review_preview(value: str) -> str:
    preview = value[:160].replace("\n", " ")
    preview = re.sub(
        r"[A-Z0-9._%+-]+@[A-Z0-9.-]+\.[A-Z]{2,}",
        "[redacted-email]",
        preview,
        flags=re.I,
    )
    preview = re.sub(
        r"\b(?:api[_-]?key|password|secret|token)\s*[:=]\s*\S+",
        "[redacted-secret]",
        preview,
        flags=re.I,
    )
    preview = re.sub(r"(?<!\w)\+?\d[\d .()/-]{7,}\d(?!\w)", "[redacted-number]", preview)
    preview = re.sub(r"\b(?:\d{1,3}\.){3}\d{1,3}\b", "[redacted-ip]", preview)
    return preview


@dataclass(frozen=True, slots=True)
class BenchmarkExample:
    benchmark_id: str
    question: str
    answer: str = ""
    passages: tuple[str, ...] = ()
    split: str = "development_benchmarks"

    def __post_init__(self) -> None:
        if (
            not isinstance(self.benchmark_id, str)
            or not isinstance(self.question, str)
            or not self.benchmark_id.strip()
            or not self.question.strip()
        ):
            raise ContaminationError("Benchmark ID and question are required")
        if self.split != "development_benchmarks":
            raise ContaminationError(
                "Only development benchmarks may be indexed; final held-out is prohibited"
            )
        if not isinstance(self.passages, tuple) or any(
            not isinstance(item, str) or not item.strip() for item in self.passages
        ):
            raise ContaminationError("Benchmark passages must be a tuple of non-empty strings")


@dataclass(frozen=True, slots=True)
class CorpusCandidate:
    record_id: str
    source_id: str
    text: str
    split: str
    known_benchmark_ids: tuple[str, ...] = ()


@dataclass(frozen=True, slots=True)
class ContaminationMatch:
    record_id: str
    source_id: str
    benchmark_id: str
    methods: tuple[str, ...]
    score: float
    candidate_hash: str
    benchmark_field_hash: str
    review_preview: str


@dataclass(frozen=True, slots=True)
class _BenchmarkField:
    benchmark_id: str
    field_type: str
    normalised: str
    shingles: frozenset[str]


class SemanticContaminationDetector:
    """Index deterministic text fingerprints and emit human-reviewable matches.

    "Semantic" here means contamination screening beyond byte-for-byte equality:
    normalisation and token n-gram overlap can flag lightly reworded passages.
    It does not infer meaning and cannot reliably detect deep paraphrases.
    """

    def __init__(
        self,
        benchmarks: Iterable[BenchmarkExample],
        *,
        ngram_size: int = 5,
        minimum_jaccard: float = 0.72,
        max_matches: int = 10_000,
    ) -> None:
        if ngram_size < 1 or not 0 < minimum_jaccard <= 1 or max_matches < 1:
            raise ContaminationError("Invalid contamination detector limits")
        self.ngram_size = ngram_size
        self.minimum_jaccard = minimum_jaccard
        self.max_matches = max_matches
        self._exact: dict[str, list[_BenchmarkField]] = defaultdict(list)
        self._inverted: dict[str, list[tuple[_BenchmarkField, int]]] = defaultdict(list)
        self._ids: set[str] = set()
        self._fields: list[_BenchmarkField] = []
        self._first_field: dict[str, _BenchmarkField] = {}
        for benchmark in benchmarks:
            if benchmark.benchmark_id in self._ids:
                raise ContaminationError(f"Duplicate benchmark ID: {benchmark.benchmark_id}")
            self._ids.add(benchmark.benchmark_id)
            values = [("question", benchmark.question), ("answer", benchmark.answer)]
            values.extend(("passage", passage) for passage in benchmark.passages)
            for field_type, raw in values:
                normalised = _normalise(raw)
                if not normalised:
                    continue
                field = _BenchmarkField(
                    benchmark.benchmark_id,
                    field_type,
                    normalised,
                    _ngrams(normalised.split(), ngram_size),
                )
                self._fields.append(field)
                self._first_field.setdefault(field.benchmark_id, field)
                self._exact[_digest(normalised)].append(field)
                for shingle in field.shingles:
                    self._inverted[shingle].append((field, len(field.shingles)))

    def scan(self, candidates: Iterable[CorpusCandidate]) -> list[ContaminationMatch]:
        matches: list[ContaminationMatch] = []
        for candidate in candidates:
            if (
                not isinstance(candidate.record_id, str)
                or not isinstance(candidate.source_id, str)
                or not isinstance(candidate.text, str)
                or not isinstance(candidate.split, str)
            ):
                raise ContaminationError("Corpus candidate fields must be strings")
            if candidate.split not in {
                "training",
                "training_validation",
                "development_benchmarks",
            }:
                raise ContaminationError(
                    "Only training, training-validation and development candidates may be scanned"
                )
            if not candidate.record_id.strip() or not candidate.source_id.strip():
                raise ContaminationError("Corpus candidate requires record and source identifiers")
            normalised = _normalise(candidate.text)
            if not normalised:
                continue
            tokens = normalised.split()
            candidate_shingles = _ngrams(tokens, self.ngram_size)
            evidence: dict[str, dict[str, object]] = {}
            evidence_fields: dict[str, _BenchmarkField] = {}
            best_scores: dict[str, float] = {}
            for benchmark_id in candidate.known_benchmark_ids:
                if benchmark_id in self._ids:
                    evidence.setdefault(benchmark_id, {})["known_benchmark_id"] = 1.0
                    evidence_fields.setdefault(benchmark_id, self._first_field[benchmark_id])
                    best_scores[benchmark_id] = 1.0
            for field in self._exact.get(_digest(normalised), ()):
                evidence.setdefault(field.benchmark_id, {})["exact_text"] = 1.0
                evidence_fields[field.benchmark_id] = field
                best_scores[field.benchmark_id] = 1.0
            overlaps: dict[tuple[str, str, str], tuple[int, _BenchmarkField, int]] = {}
            for shingle in candidate_shingles:
                for field, field_size in self._inverted.get(shingle, ()):
                    key = (field.benchmark_id, field.field_type, field.normalised)
                    previous = overlaps.get(key)
                    if previous is None:
                        overlaps[key] = (1, field, field_size)
                    else:
                        overlaps[key] = (previous[0] + 1, field, field_size)
            for (benchmark_id, field_type, _), (
                intersection,
                field,
                field_size,
            ) in overlaps.items():
                union = len(candidate_shingles) + field_size - intersection
                score = intersection / union if union else 0.0
                if score >= self.minimum_jaccard:
                    method = f"{field_type}_ngram_overlap"
                    evidence.setdefault(benchmark_id, {})[method] = score
                    if score >= best_scores.get(benchmark_id, 0.0):
                        evidence_fields[benchmark_id] = field
                        best_scores[benchmark_id] = score
            for benchmark_id, methods in evidence.items():
                field = evidence_fields.get(benchmark_id, self._first_field[benchmark_id])
                scores = [value for value in methods.values() if isinstance(value, float)]
                score = max(scores, default=1.0)
                preview = _review_preview(candidate.text)
                matches.append(
                    ContaminationMatch(
                        record_id=candidate.record_id,
                        source_id=candidate.source_id,
                        benchmark_id=benchmark_id,
                        methods=tuple(sorted(methods)),
                        score=round(score, 6),
                        candidate_hash=_digest(normalised),
                        benchmark_field_hash=_digest(field.normalised),
                        review_preview=preview,
                    )
                )
                if len(matches) > self.max_matches:
                    raise ContaminationError(
                        "Contamination match limit exceeded; scan results would be incomplete"
                    )
        return matches
