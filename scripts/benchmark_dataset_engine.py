"""Synthetic, opt-in dataset-engine benchmark; never downloads external data."""

from __future__ import annotations

import argparse
import json
import os
import platform
import random
import sqlite3
import sys
import tempfile
import time
import tracemalloc
from pathlib import Path

from ipad_llm.datasets import ProcessingConfig, ProcessingStatus, SourceSpec
from ipad_llm.pipeline import DatasetProcessor
from ipad_llm.quality import SQLiteDuplicateIndex


class SyntheticTokenizer:
    revision = "synthetic-whitespace-v1"
    vocab_size = 8192

    def encode(self, text: str) -> list[int]:
        return [2 + (sum(token.encode("utf-8")) % 8190) for token in text.split()]


_WORD_BANK = tuple(f"term{index:04d}" for index in range(4096))


def synthetic_text(index: int) -> str:
    tokens = random.Random(index).choices(_WORD_BANK, k=32)
    if index > 0 and index % 100 == 0:
        tokens = random.Random(index - 1).choices(_WORD_BANK, k=32)
        tokens[-1] = f"mutation{index}"
    return f"Synthetic corpus record {index} " + " ".join(tokens)


def _source() -> SourceSpec:
    return SourceSpec(
        source_id="synthetic/performance",
        publisher="Local synthetic benchmark",
        source_url="https://example.invalid/synthetic",
        revision="e" * 40,
        subset="generated-only",
        license_id="Apache-2.0",
        license_url="https://www.apache.org/licenses/LICENSE-2.0",
        provenance="Generated deterministically by the local benchmark script.",
        category="synthetic",
        approval_status=ProcessingStatus.APPROVED,
        commercial_use=True,
        attribution_required=False,
        official_license_reference="https://www.apache.org/licenses/LICENSE-2.0",
        license_evidence_reference="Synthetic benchmark fixture; no external content.",
        commercial_use_assessment="Synthetic records contain no third-party material.",
        reviewer="local-benchmark",
        approval_timestamp="2026-12-27T00:00:00Z",
        approval_notes="Synthetic performance fixture only.",
    )


def _process_peak_rss_bytes() -> int | None:
    if os.name == "nt":
        import ctypes

        class ProcessMemoryCounters(ctypes.Structure):
            _fields_ = [
                ("cb", ctypes.c_ulong),
                ("PageFaultCount", ctypes.c_ulong),
                ("PeakWorkingSetSize", ctypes.c_size_t),
                ("WorkingSetSize", ctypes.c_size_t),
                ("QuotaPeakPagedPoolUsage", ctypes.c_size_t),
                ("QuotaPagedPoolUsage", ctypes.c_size_t),
                ("QuotaPeakNonPagedPoolUsage", ctypes.c_size_t),
                ("QuotaNonPagedPoolUsage", ctypes.c_size_t),
                ("PagefileUsage", ctypes.c_size_t),
                ("PeakPagefileUsage", ctypes.c_size_t),
            ]

        counters = ProcessMemoryCounters()
        counters.cb = ctypes.sizeof(counters)
        kernel32 = ctypes.windll.kernel32
        kernel32.GetCurrentProcess.restype = ctypes.c_void_p
        process = kernel32.GetCurrentProcess()
        get_memory_info = ctypes.windll.psapi.GetProcessMemoryInfo
        get_memory_info.argtypes = [
            ctypes.c_void_p,
            ctypes.POINTER(ProcessMemoryCounters),
            ctypes.c_ulong,
        ]
        get_memory_info.restype = ctypes.c_int
        if get_memory_info(process, ctypes.byref(counters), counters.cb):
            return int(counters.PeakWorkingSetSize)
        return None
    if sys.platform == "linux":
        try:
            for line in Path("/proc/self/status").read_text().splitlines():
                if line.startswith("VmHWM:"):
                    return int(line.split()[1]) * 1024
        except (OSError, ValueError, IndexError):
            return None
    try:
        import resource

        value = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss
        return int(value if sys.platform == "darwin" else value * 1024)
    except (ImportError, OSError, ValueError):
        return None


def run_workload(record_count: int, *, near_candidates: int = 512) -> dict[str, object]:
    if record_count < 1 or near_candidates < 1:
        raise ValueError("record_count and near_candidates must be positive")
    with tempfile.TemporaryDirectory(prefix="ipad-llm-benchmark-") as temporary:
        root = Path(temporary)
        source_file = root / "synthetic.jsonl"
        with source_file.open("w", encoding="utf-8") as stream:
            for index in range(record_count):
                row = {
                    "id": f"record-{index:09d}",
                    "group_id": f"group-{index:09d}",
                    "text": synthetic_text(index),
                }
                stream.write(json.dumps(row, separators=(",", ":")) + "\n")
        config = ProcessingConfig(
            min_characters=12,
            min_unique_token_ratio=0.01,
            near_duplicate_hamming_distance=7,
            tokenizer_revision="synthetic-whitespace-v1",
            max_duplicate_candidates_per_band=near_candidates,
        )
        database = root / "dedup.sqlite"
        tracemalloc.start()
        started = time.perf_counter()
        with SQLiteDuplicateIndex(database, max_candidate_checks=near_candidates) as index:
            processor = DatasetProcessor(config, SyntheticTokenizer(), duplicate_index=index)
            version = processor.process_jsonl(
                _source(), source_file, root / "processed", version=f"n-{record_count}"
            )
            elapsed = time.perf_counter() - started
            metrics = index.database_metrics()
        _, peak_memory = tracemalloc.get_traced_memory()
        tracemalloc.stop()
        dedup_database = root / "dedup-only.sqlite"
        dedup_started = time.perf_counter()
        with SQLiteDuplicateIndex(
            dedup_database, max_candidate_checks=near_candidates
        ) as dedup_index:
            dedup_index.begin_transaction()
            for index_value in range(record_count):
                text = synthetic_text(index_value)
                dedup_index.check_and_add(
                    text,
                    max_hamming_distance=7,
                    split="training",
                    group_id=f"group-{index_value:09d}",
                )
            dedup_index.commit_transaction()
            dedup_metrics = dedup_index.database_metrics()
        dedup_elapsed = time.perf_counter() - dedup_started
        recovery_database = root / "recovery.sqlite"
        recovery_started = time.perf_counter()
        with SQLiteDuplicateIndex(
            recovery_database, max_candidate_checks=near_candidates
        ) as recovery_index:
            recovered_records = recovery_index.recover_published_version(version)
            recovery_metrics = recovery_index.database_metrics()
        recovery_elapsed = time.perf_counter() - recovery_started
        manifest = json.loads((version / "dataset-manifest.json").read_text(encoding="utf-8"))
        output_bytes = sum(path.stat().st_size for path in version.iterdir() if path.is_file())
        database_bytes = sum(
            path.stat().st_size
            for path in (database, Path(f"{database}-wal"), Path(f"{database}-shm"))
            if path.exists()
        )
        dedup_storage_bytes = sum(
            path.stat().st_size
            for path in (
                dedup_database,
                Path(f"{dedup_database}-wal"),
                Path(f"{dedup_database}-shm"),
            )
            if path.exists()
        )
        recovery_storage_bytes = sum(
            path.stat().st_size
            for path in (
                recovery_database,
                Path(f"{recovery_database}-wal"),
                Path(f"{recovery_database}-shm"),
            )
            if path.exists()
        )
        accepted = int(manifest["statistics"]["accepted_records"])
        tokens = int(manifest["statistics"]["token_count"])
        return {
            "git_commit_sha": os.environ.get("IPAD_LLM_GIT_SHA"),
            "python_version": sys.version.split()[0],
            "operating_system": platform.platform(),
            "sqlite_version": sqlite3.sqlite_version,
            "process_peak_rss_bytes": _process_peak_rss_bytes(),
            "records_requested": record_count,
            "records_processed": int(manifest["statistics"]["source_records"]),
            "records_accepted": accepted,
            "tokens_processed": tokens,
            "elapsed_seconds": round(elapsed, 6),
            "records_per_second": round(record_count / elapsed, 3) if elapsed else None,
            "tokens_per_second": round(tokens / elapsed, 3) if elapsed else None,
            "peak_python_tracemalloc_bytes": peak_memory,
            "near_duplicate_candidate_limit_per_band": near_candidates,
            "sqlite": metrics,
            "dedup_only_seconds": round(dedup_elapsed, 6),
            "dedup_records_per_second": (
                round(record_count / dedup_elapsed, 3) if dedup_elapsed else None
            ),
            "dedup_only_sqlite": dedup_metrics,
            "recovery_replay_seconds": round(recovery_elapsed, 6),
            "recovery_records_replayed": recovered_records,
            "recovery_records_per_second": (
                round(recovered_records / recovery_elapsed, 3) if recovery_elapsed else None
            ),
            "recovery_sqlite": recovery_metrics,
            "dataset_storage_bytes": output_bytes,
            "sqlite_storage_bytes_including_wal": database_bytes,
            "dedup_only_storage_bytes": dedup_storage_bytes,
            "recovery_storage_bytes": recovery_storage_bytes,
            "total_storage_bytes": (
                output_bytes + database_bytes + dedup_storage_bytes + recovery_storage_bytes
            ),
            "measurements_are_synthetic": True,
            "controlled_near_duplicate_rate": 0.01,
            "max_candidate_checks_per_band": near_candidates,
            "limitations": [
                "tracemalloc excludes native SQLite allocations and process RSS",
                "timing includes JSONL writing, tokenisation, quality checks, "
                "deduplication and publication",
                "dense near-duplicate buckets above the configured per-band limit fail closed",
                "results depend on host hardware, filesystem, Python and SQLite versions",
            ],
        }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--records",
        type=int,
        nargs="+",
        default=[10_000],
        help="synthetic workload sizes (for example 10000 100000 1000000)",
    )
    parser.add_argument("--near-candidates", type=int, default=512)
    args = parser.parse_args()
    results = [run_workload(count, near_candidates=args.near_candidates) for count in args.records]
    print(json.dumps(results, indent=2, sort_keys=True))


if __name__ == "__main__":
    main()
