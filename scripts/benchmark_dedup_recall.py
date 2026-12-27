"""Measure deterministic near-duplicate precision/recall on synthetic ground truth."""

from __future__ import annotations

import json
import os
import platform
import sqlite3
import sys
import time

from ipad_llm.quality import DuplicateIndex


def _git_sha() -> str | None:
    return os.environ.get("IPAD_LLM_GIT_SHA")


def run_benchmark(*, pairs: int = 100, seed: int = 20261227) -> dict[str, object]:
    if pairs < 1:
        raise ValueError("pairs must be positive")
    index = DuplicateIndex(max_near_candidates=max(10_000, pairs * 20))
    references: list[str] = []
    positives: list[str] = []
    negatives: list[str] = []
    for pair in range(pairs):
        words = [f"topic{seed}_{pair}_term{number}" for number in range(128)]
        references.append(" ".join(words))
        changed = list(words)
        changed[64] = f"topic{seed}_{pair}_mutation64"
        positives.append(" ".join(changed))
        negatives.append(
            " ".join(f"unrelated{seed}_{pair}_term{number}" for number in range(128))
        )

    started = time.perf_counter()
    for text in references:
        index.check_and_add(text)
    true_positive = false_negative = false_positive = true_negative = 0
    for text in positives:
        if index.check_and_add(text) == "near_duplicate":
            true_positive += 1
        else:
            false_negative += 1
    for text in negatives:
        if index.check_and_add(text) == "near_duplicate":
            false_positive += 1
        else:
            true_negative += 1
    elapsed = time.perf_counter() - started
    precision = (
        true_positive / (true_positive + false_positive)
        if true_positive + false_positive
        else 1.0
    )
    recall = (
        true_positive / (true_positive + false_negative)
        if true_positive + false_negative
        else 1.0
    )
    return {
        "git_commit_sha": _git_sha(),
        "python_version": sys.version.split()[0],
        "operating_system": platform.platform(),
        "sqlite_version": sqlite3.sqlite_version,
        "generator": {
            "seed": seed,
            "positive_pairs": pairs,
            "negative_pairs": pairs,
            "tokens_per_record": 128,
            "mutation_count_per_positive": 1,
            "known_duplicate_rate_in_queries": 0.5,
        },
        "true_positive": true_positive,
        "false_positive": false_positive,
        "false_negative": false_negative,
        "true_negative": true_negative,
        "precision": round(precision, 6),
        "recall": round(recall, 6),
        "false_positive_rate": (
            round(false_positive / (false_positive + true_negative), 6)
            if false_positive + true_negative
            else 0.0
        ),
        "elapsed_seconds": round(elapsed, 6),
        "queries_per_second": round((2 * pairs) / elapsed, 3) if elapsed else None,
        "candidate_limit": index._max_candidates,
        "candidate_limit_policy": "fail closed; never truncate a dense candidate set",
        "measurements_are_synthetic": True,
    }


if __name__ == "__main__":
    print(json.dumps(run_benchmark(), indent=2, sort_keys=True))
