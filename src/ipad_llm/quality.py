"""Deterministic quality screening, duplicate detection and audit reasons."""

from __future__ import annotations

import hashlib
import json
import os
import re
import sqlite3
import stat
import time
from dataclasses import dataclass, field
from pathlib import Path

from ipad_llm.datasets import CorpusRecord, ProcessingConfig, stable_hash
from ipad_llm.windows_security import secure_private_path


_EMAIL = re.compile(r"\b[A-Z0-9._%+-]+@[A-Z0-9.-]+\.[A-Z]{2,}\b", re.I)
_PHONE = re.compile(r"(?<!\w)(?:\+?\d[\d .()/-]{7,}\d)(?!\w)")
_IP = re.compile(r"\b(?:\d{1,3}\.){3}\d{1,3}\b")
_SECRET = re.compile(
    r"\b(?:api[_-]?key|password|secret|access[_-]?token)\s*[:=]\s*\S+",
    re.I,
)
_PROMPT_ATTACK = re.compile(
    r"\b(ignore|disregard)\s+(all\s+)?(previous|prior)\s+instructions\b",
    re.I,
)
_BOILERPLATE = re.compile(
    r"(cookie settings|enable javascript|all rights reserved|subscribe to our newsletter)",
    re.I,
)


@dataclass(frozen=True, slots=True)
class QualityResult:
    accepted: bool
    reasons: tuple[str, ...]
    indicators: dict[str, float | int | bool] = field(default_factory=dict)


class DuplicateIndexCapacityError(RuntimeError):
    """Raised rather than silently skipping near-duplicate candidates."""


class DuplicateIndex:
    """Exact SHA-256 plus banded SimHash and shingle verification.

    Locality-sensitive bands find a bounded candidate set. A candidate is only
    called near-duplicate when its word-shingle Jaccard similarity also clears
    the configured high-similarity threshold.
    """

    def __init__(
        self,
        max_near_candidates: int = 512,
        near_similarity_threshold: float = 0.85,
    ) -> None:
        if max_near_candidates < 1 or not 0 < near_similarity_threshold <= 1:
            raise ValueError("Invalid duplicate-index limits")
        self._exact: dict[str, str | None] = {}
        self._groups: dict[str, str] = {}
        self._buckets: list[dict[int, set[int]]] = [dict() for _ in range(4)]
        self._shingles: dict[int, list[tuple[frozenset[str], str | None]]] = {}
        self._count = 0
        self._transaction_undo: list[tuple[str, str | int]] | None = None
        self._max_candidates = max_near_candidates
        self._similarity_threshold = near_similarity_threshold

    @staticmethod
    def signature(text: str) -> int:
        words = re.findall(r"\w+", text.lower())
        if not words:
            return 0
        weights = [0] * 64
        for word in words:
            digest = hashlib.blake2b(word.encode("utf-8"), digest_size=8).digest()
            value = int.from_bytes(digest, "big")
            for bit in range(64):
                weights[bit] += 1 if value & (1 << bit) else -1
        result = 0
        for bit, weight in enumerate(weights):
            if weight >= 0:
                result |= 1 << bit
        return result

    @staticmethod
    def _shingle_set(text: str) -> frozenset[str]:
        words = re.findall(r"\w+", text.casefold())
        if len(words) < 3:
            return frozenset(words)
        return frozenset(" ".join(words[index : index + 3]) for index in range(len(words) - 2))

    @staticmethod
    def _band(signature: int, index: int) -> int:
        return (signature >> (index * 16)) & 0xFFFF

    @classmethod
    def _band_probe_values(cls, signature: int, index: int, *, radius: int) -> tuple[int, ...]:
        base = cls._band(signature, index)
        if radius == 0:
            return (base,)
        return (base, *(base ^ (1 << bit) for bit in range(16)))

    @property
    def candidate_limit(self) -> int:
        return self._max_candidates

    def begin_transaction(self) -> None:
        if self._transaction_undo is not None:
            raise RuntimeError("Duplicate-index transaction already active")
        # Record only mutations made by this transaction. A full index snapshot
        # scales with corpus size and can double peak memory during each import.
        self._transaction_undo = []

    def commit_transaction(self) -> None:
        self._transaction_undo = None

    def rollback_transaction(self) -> None:
        if self._transaction_undo is None:
            return
        for kind, value in reversed(self._transaction_undo):
            if kind == "exact":
                self._exact.pop(str(value), None)
            elif kind == "group":
                self._groups.pop(str(value), None)
            elif kind == "shingle":
                signature = int(value)
                entries = self._shingles.get(signature)
                if entries:
                    entries.pop()
                    self._count -= 1
                    if not entries:
                        self._shingles.pop(signature, None)
                        for index, bucket in enumerate(self._buckets):
                            band_value = self._band(signature, index)
                            values = bucket.get(band_value)
                            if values is not None:
                                values.discard(signature)
                                if not values:
                                    bucket.pop(band_value, None)
        self._transaction_undo = None

    def group_assignment(self, group_id: str) -> str | None:
        """Return the known split for a group without changing text-dedup state."""
        return self._groups.get(stable_hash(group_id))

    def register_group_assignment(self, group_id: str, split: str) -> None:
        """Persist a group assignment independently from text deduplication."""
        digest = stable_hash(group_id)
        previous = self._groups.get(digest)
        if previous is not None and previous != split:
            raise ValueError("Group already belongs to a different split")
        if previous is None:
            self._groups[digest] = split
            if self._transaction_undo is not None:
                self._transaction_undo.append(("group", digest))

    def check_and_add(
        self,
        text: str,
        max_hamming_distance: int = 7,
        *,
        split: str | None = None,
        group_id: str | None = None,
    ) -> str | None:
        if not 0 <= max_hamming_distance <= 7:
            raise ValueError("max_hamming_distance must be between 0 and 7")
        normalised = " ".join(text.casefold().split())
        digest = stable_hash(normalised)
        group_digest = stable_hash(group_id) if group_id else None
        if group_digest is not None and split is not None:
            previous_group_split = self._groups.get(group_digest)
            if previous_group_split is not None and previous_group_split != split:
                return "conflicting_group_split_assignment"
            if previous_group_split is None:
                self._groups[group_digest] = split
                if self._transaction_undo is not None:
                    self._transaction_undo.append(("group", group_digest))
        if digest in self._exact:
            previous_split = self._exact[digest]
            return (
                "conflicting_split_duplicate"
                if split is not None and previous_split is not None and previous_split != split
                else "exact_duplicate"
            )
        signature = self.signature(normalised)
        shingles = self._shingle_set(normalised)
        candidates: set[int] = set()
        probe_radius = 1 if max_hamming_distance > 3 else 0
        for index, bucket in enumerate(self._buckets):
            band_candidates: set[int] = set()
            for band_value in self._band_probe_values(signature, index, radius=probe_radius):
                band_candidates.update(bucket.get(band_value, ()))
            candidate_records = sum(
                len(self._shingles.get(candidate, ())) for candidate in band_candidates
            )
            if candidate_records > self._max_candidates:
                raise DuplicateIndexCapacityError(
                    "Near-duplicate candidate limit exceeded; refusing an incomplete comparison"
                )
            candidates.update(band_candidates)
        for candidate in candidates:
            if (signature ^ candidate).bit_count() > max_hamming_distance:
                continue
            for previous, previous_split in self._shingles.get(candidate, ()):
                union = shingles | previous
                similarity = len(shingles & previous) / len(union) if union else 1.0
                if similarity >= self._similarity_threshold:
                    if split is not None and previous_split is not None and previous_split != split:
                        return "conflicting_split_duplicate"
                    return "near_duplicate"
        for index, bucket in enumerate(self._buckets):
            bucket.setdefault(self._band(signature, index), set()).add(signature)
        self._shingles.setdefault(signature, []).append((shingles, split))
        self._count += 1
        if self._transaction_undo is not None:
            self._transaction_undo.append(("shingle", signature))
        self._exact[digest] = split
        if self._transaction_undo is not None:
            self._transaction_undo.append(("exact", digest))
        return None


def assess_quality(record: CorpusRecord, config: ProcessingConfig) -> QualityResult:
    text = record.text.strip()
    reasons: list[str] = []
    words = re.findall(r"\w+", text.casefold())
    unique_ratio = len(set(words)) / len(words) if words else 0.0
    lines = [line.strip() for line in text.splitlines() if line.strip()]
    repeated_ratio = 1 - (len(set(lines)) / len(lines)) if lines else 0.0
    if not text:
        reasons.append("empty")
    if len(text) < config.min_characters:
        reasons.append("too_short")
    if words and unique_ratio < config.min_unique_token_ratio:
        reasons.append("low_lexical_diversity")
    if lines and repeated_ratio > config.max_repeated_line_ratio:
        reasons.append("repetitive_lines")
    if _EMAIL.search(text):
        reasons.append("potential_personal_email")
    if _PHONE.search(text):
        reasons.append("potential_personal_phone")
    if _IP.search(text):
        reasons.append("potential_personal_ip")
    if _SECRET.search(text):
        reasons.append("possible_credential")
    if _PROMPT_ATTACK.search(text):
        reasons.append("suspicious_instruction_pattern")
    if _BOILERPLATE.search(text):
        reasons.append("boilerplate")
    indicators: dict[str, float | int | bool] = {
        "character_count": len(text),
        "word_count": len(words),
        "unique_token_ratio": round(unique_ratio, 6),
        "repeated_line_ratio": round(repeated_ratio, 6),
        "contains_email_pattern": bool(_EMAIL.search(text)),
        "contains_phone_pattern": bool(_PHONE.search(text)),
        "contains_secret_pattern": bool(_SECRET.search(text)),
    }
    return QualityResult(not reasons, tuple(sorted(set(reasons))), indicators)


class SQLiteDuplicateIndex(DuplicateIndex):
    """Persistent exact and near-duplicate index for multi-source processing.

    SQLite keeps the full exact-hash and LSH indexes on disk, allowing separate
    processor instances to share deduplication state across source imports and
    interrupted processing sessions.
    """

    def __init__(
        self,
        database_path: str | Path,
        *,
        max_candidate_checks: int = 512,
        near_similarity_threshold: float = 0.85,
    ) -> None:
        if max_candidate_checks < 1:
            raise ValueError("max_candidate_checks must be positive")
        super().__init__(
            max_near_candidates=max_candidate_checks,
            near_similarity_threshold=near_similarity_threshold,
        )
        path = Path(database_path)
        path.parent.mkdir(parents=True, exist_ok=True)
        self.database_path = path.resolve()
        self._connection = sqlite3.connect(self.database_path)
        self._connection.execute("PRAGMA foreign_keys = ON")
        self._connection.execute("PRAGMA journal_mode = WAL")
        self._connection.execute("PRAGMA synchronous = FULL")
        self._connection.execute("PRAGMA busy_timeout = 30000")
        self._connection.execute(
            """
            CREATE TABLE IF NOT EXISTS records (
                digest TEXT PRIMARY KEY,
                signature TEXT NOT NULL,
                shingles TEXT NOT NULL,
                split TEXT
            )
            """
        )
        self._connection.execute(
            """
            CREATE TABLE IF NOT EXISTS groups (
                group_hash TEXT PRIMARY KEY,
                split TEXT NOT NULL
            )
            """
        )
        self._connection.execute(
            """
            CREATE TABLE IF NOT EXISTS bands (
                band_index INTEGER NOT NULL,
                band_value INTEGER NOT NULL,
                digest TEXT NOT NULL REFERENCES records(digest),
                PRIMARY KEY (band_index, band_value, digest)
            )
            """
        )
        columns = {row[1] for row in self._connection.execute("PRAGMA table_info(records)")}
        if "split" not in columns:
            self._connection.execute("ALTER TABLE records ADD COLUMN split TEXT")
        self._connection.execute(
            "CREATE TABLE IF NOT EXISTS index_metadata (key TEXT PRIMARY KEY, value TEXT NOT NULL)"
        )
        layout = self._connection.execute(
            "SELECT value FROM index_metadata WHERE key = 'simhash_band_layout'"
        ).fetchone()
        if layout is None:
            # Older Phase 3 development indexes used eight 8-bit bands. Rebuild
            # from stored signatures before using the new four 16-bit layout.
            self._connection.execute("DELETE FROM bands")
            existing_records = self._connection.execute(
                "SELECT digest, signature FROM records"
            ).fetchall()
            for digest, signature_text in existing_records:
                signature = int(signature_text, 16)
                self._connection.executemany(
                    "INSERT INTO bands(band_index, band_value, digest) VALUES (?, ?, ?)",
                    [(index, self._band(signature, index), digest) for index in range(4)],
                )
            self._connection.execute(
                "INSERT INTO index_metadata(key, value) VALUES (?, ?)",
                ("simhash_band_layout", "simhash64-4x16-v1"),
            )
        elif layout[0] != "simhash64-4x16-v1":
            raise ValueError("SQLite duplicate index uses an unsupported SimHash band layout")
        self._connection.execute(
            "CREATE INDEX IF NOT EXISTS idx_bands_lookup ON bands(band_index, band_value)"
        )
        self._connection.commit()
        self._transaction_active = False
        self._transaction_started_at: float | None = None
        self.last_transaction_duration_seconds: float | None = None
        self.last_transaction_lock_wait_seconds: float | None = None
        self.candidate_query_count = 0
        self.candidate_rows_returned = 0

    @property
    def candidate_limit(self) -> int:
        return self._max_candidates

    def begin_transaction(self) -> None:
        if self._transaction_active:
            raise RuntimeError("SQLite duplicate-index transaction already active")
        requested_at = time.perf_counter()
        self._connection.execute("BEGIN IMMEDIATE")
        acquired_at = time.perf_counter()
        self.last_transaction_lock_wait_seconds = acquired_at - requested_at
        self._transaction_started_at = acquired_at
        self._transaction_active = True

    def commit_transaction(self) -> None:
        if self._transaction_active:
            started_at = self._transaction_started_at
            try:
                self._connection.commit()
            except Exception:
                if started_at is not None:
                    self.last_transaction_duration_seconds = time.perf_counter() - started_at
                raise
            self.last_transaction_duration_seconds = (
                time.perf_counter() - started_at if started_at is not None else None
            )
            self._transaction_active = False
            self._transaction_started_at = None

    def rollback_transaction(self) -> None:
        if self._transaction_active:
            started_at = self._transaction_started_at
            self._connection.rollback()
            self.last_transaction_duration_seconds = (
                time.perf_counter() - started_at if started_at is not None else None
            )
            self._transaction_active = False
            self._transaction_started_at = None

    def group_assignment(self, group_id: str) -> str | None:
        """Return the known split for a group without changing text-dedup state."""
        row = self._connection.execute(
            "SELECT split FROM groups WHERE group_hash = ?", (stable_hash(group_id),)
        ).fetchone()
        return row[0] if row else None

    def register_group_assignment(self, group_id: str, split: str) -> None:
        """Persist a group assignment independently from text deduplication."""
        digest = stable_hash(group_id)
        if self._transaction_active:
            self._connection.execute(
                "INSERT OR IGNORE INTO groups(group_hash, split) VALUES (?, ?)",
                (digest, split),
            )
            row = self._connection.execute(
                "SELECT split FROM groups WHERE group_hash = ?", (digest,)
            ).fetchone()
        else:
            with self._connection:
                self._connection.execute(
                    "INSERT OR IGNORE INTO groups(group_hash, split) VALUES (?, ?)",
                    (digest, split),
                )
                row = self._connection.execute(
                    "SELECT split FROM groups WHERE group_hash = ?", (digest,)
                ).fetchone()
        if row is None or row[0] != split:
            raise ValueError("Group already belongs to a different split")

    def check_and_add(
        self,
        text: str,
        max_hamming_distance: int = 7,
        *,
        split: str | None = None,
        group_id: str | None = None,
    ) -> str | None:
        if not 0 <= max_hamming_distance <= 7:
            raise ValueError("max_hamming_distance must be between 0 and 7")
        normalised = " ".join(text.casefold().split())
        digest = stable_hash(normalised)
        group_digest = stable_hash(group_id) if group_id else None
        if group_digest is not None and split is not None:

            def register_group() -> str:
                self._connection.execute(
                    "INSERT OR IGNORE INTO groups(group_hash, split) VALUES (?, ?)",
                    (group_digest, split),
                )
                row = self._connection.execute(
                    "SELECT split FROM groups WHERE group_hash = ?", (group_digest,)
                ).fetchone()
                return row[0]

            if self._transaction_active:
                registered_split = register_group()
            else:
                with self._connection:
                    registered_split = register_group()
            if registered_split != split:
                return "conflicting_group_split_assignment"
        existing = self._connection.execute(
            "SELECT split FROM records WHERE digest = ?", (digest,)
        ).fetchone()
        if existing:
            return (
                "conflicting_split_duplicate"
                if split is not None and existing[0] is not None and existing[0] != split
                else "exact_duplicate"
            )

        signature = self.signature(normalised)
        shingles = self._shingle_set(normalised)
        candidates: dict[str, tuple[str, str, str | None]] = {}
        probe_radius = 1 if max_hamming_distance > 3 else 0
        clauses: list[str] = []
        parameters: list[int] = []
        for band_index in range(4):
            probe_values = self._band_probe_values(signature, band_index, radius=probe_radius)
            placeholders = ", ".join("?" for _ in probe_values)
            clauses.append(f"(bands.band_index = ? AND bands.band_value IN ({placeholders}))")
            parameters.extend((band_index, *probe_values))
        query = (
            "SELECT bands.band_index, records.digest, records.signature, "
            "records.shingles, records.split "
            "FROM bands JOIN records ON records.digest = bands.digest WHERE "
            + " OR ".join(clauses)
            + " ORDER BY bands.band_index, records.digest LIMIT ?"
        )
        rows = self._connection.execute(
            query, (*parameters, (self._max_candidates * 4) + 1)
        ).fetchall()
        self.candidate_query_count += 1
        self.candidate_rows_returned += len(rows)
        if len(rows) > self._max_candidates * 4:
            raise DuplicateIndexCapacityError(
                "SQLite LSH candidate limit exceeded; refusing an incomplete comparison"
            )
        band_counts = [0] * 4
        for row in rows:
            band_counts[row[0]] += 1
            if band_counts[row[0]] > self._max_candidates:
                raise DuplicateIndexCapacityError(
                    "SQLite LSH candidate limit exceeded; refusing an incomplete comparison"
                )
            candidates.setdefault(row[1], (row[2], row[3], row[4]))
        for row in candidates.values():
            candidate_signature = int(row[0], 16)
            if (signature ^ candidate_signature).bit_count() > max_hamming_distance:
                continue
            previous = frozenset(json.loads(row[1]))
            union = shingles | previous
            similarity = len(shingles & previous) / len(union) if union else 1.0
            if similarity >= self._similarity_threshold:
                if split is not None and row[2] is not None and row[2] != split:
                    return "conflicting_split_duplicate"
                return "near_duplicate"

        def insert_record() -> None:
            inserted = self._connection.execute(
                """
                INSERT OR IGNORE INTO records(digest, signature, shingles, split)
                VALUES (?, ?, ?, ?)
                """,
                (digest, f"{signature:016x}", json.dumps(sorted(shingles)), split),
            )
            if inserted.rowcount:
                self._connection.executemany(
                    "INSERT INTO bands(band_index, band_value, digest) VALUES (?, ?, ?)",
                    [(index, self._band(signature, index), digest) for index in range(4)],
                )

        if self._transaction_active:
            insert_record()
        else:
            with self._connection:
                insert_record()
        return None

    def recover_published_version(
        self,
        version_dir: str | Path,
        *,
        splits: tuple[str, ...] = (
            "training",
            "training_validation",
            "development_benchmarks",
        ),
        group_splits: tuple[str, ...] | None = None,
    ) -> int:
        """Idempotently reconcile only the explicitly selected dataset splits."""
        allowed_splits = {
            "training",
            "training_validation",
            "development_benchmarks",
            "final_held_out",
        }
        if not splits or any(split not in allowed_splits for split in splits):
            raise ValueError("Recovery requires an explicit set of supported dataset splits")
        if self._transaction_active:
            raise RuntimeError(
                "Cannot recover a published version inside an active index transaction"
            )
        root = Path(version_dir)
        manifest_path = root / "dataset-manifest.json"
        if root.is_symlink() or manifest_path.is_symlink() or not manifest_path.is_file():
            raise ValueError("Cannot recover an unsafe or incomplete dataset directory")
        manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
        if not isinstance(manifest, dict) or manifest.get("status") != "complete":
            raise ValueError("Cannot recover an incomplete dataset version")
        file_inventory = manifest.get("files")
        if not isinstance(file_inventory, dict):
            raise ValueError("Published dataset has no valid file inventory")
        selected_group_splits = group_splits if group_splits is not None else splits
        if any(split not in allowed_splits for split in selected_group_splits):
            raise ValueError("Recovery requires supported group split assignments")
        inserted_count = 0
        with self._connection:
            for split in dict.fromkeys((*selected_group_splits, *splits)):
                recover_records = split in splits
                path = root / f"{split}.jsonl"
                metadata = file_inventory.get(path.name)
                if (
                    path.is_symlink()
                    or not path.is_file()
                    or not isinstance(metadata, dict)
                    or not isinstance(metadata.get("sha256"), str)
                    or not isinstance(metadata.get("size_bytes"), int)
                ):
                    raise ValueError(f"Published split is missing or unsafe: {split}")
                digest_builder = hashlib.sha256()
                byte_count = 0
                with path.open("rb") as binary_stream:
                    for raw_line in binary_stream:
                        digest_builder.update(raw_line)
                        byte_count += len(raw_line)
                        if not raw_line.strip():
                            continue
                        item = json.loads(raw_line.decode("utf-8"))
                        if not isinstance(item, dict):
                            raise ValueError("Published dataset record must be an object")
                        if item.get("chunk_index") != 0:
                            continue
                        digest = item.get("dedup_digest")
                        signature_text = item.get("dedup_signature")
                        shingles = item.get("dedup_shingles")
                        group_hash = item.get("group_id_hash")
                        assigned_split = item.get("split")
                        if (
                            not isinstance(digest, str)
                            or not re.fullmatch(r"[0-9a-f]{64}", digest)
                            or not isinstance(signature_text, str)
                            or not re.fullmatch(r"[0-9a-f]{16}", signature_text)
                            or not isinstance(shingles, list)
                            or not all(isinstance(value, str) for value in shingles)
                            or not isinstance(group_hash, str)
                            or not re.fullmatch(r"[0-9a-f]{64}", group_hash)
                            or assigned_split != split
                        ):
                            raise ValueError(
                                "Published record lacks valid deduplication recovery metadata"
                            )
                        if split in selected_group_splits:
                            self._connection.execute(
                                "INSERT OR IGNORE INTO groups(group_hash, split) VALUES (?, ?)",
                                (group_hash, assigned_split),
                            )
                            group_row = self._connection.execute(
                                "SELECT split FROM groups WHERE group_hash = ?", (group_hash,)
                            ).fetchone()
                            if group_row is None or group_row[0] != assigned_split:
                                raise ValueError(
                                    "Recovered group has a conflicting split assignment"
                                )
                        if not recover_records:
                            continue
                        cursor = self._connection.execute(
                            """
                            INSERT OR IGNORE INTO records(digest, signature, shingles, split)
                            VALUES (?, ?, ?, ?)
                            """,
                            (digest, signature_text, json.dumps(shingles), assigned_split),
                        )
                        if cursor.rowcount:
                            signature = int(signature_text, 16)
                            self._connection.executemany(
                                """
                                INSERT OR IGNORE INTO bands(band_index, band_value, digest)
                                VALUES (?, ?, ?)
                                """,
                                [
                                    (index, self._band(signature, index), digest)
                                    for index in range(4)
                                ],
                            )
                            inserted_count += 1
                        else:
                            existing = self._connection.execute(
                                "SELECT split FROM records WHERE digest = ?", (digest,)
                            ).fetchone()
                            if existing is None or existing[0] != assigned_split:
                                raise ValueError(
                                    "Recovered duplicate has a conflicting split assignment"
                                )
                if byte_count != metadata.get(
                    "size_bytes"
                ) or digest_builder.hexdigest() != metadata.get("sha256"):
                    raise ValueError(f"Published split failed integrity verification: {split}")
        return inserted_count

    def database_metrics(self) -> dict[str, int | float | None]:
        """Return inspectable SQLite index size and row-count diagnostics."""
        page_count = int(self._connection.execute("PRAGMA page_count").fetchone()[0])
        page_size = int(self._connection.execute("PRAGMA page_size").fetchone()[0])
        records = int(self._connection.execute("SELECT COUNT(*) FROM records").fetchone()[0])
        groups = int(self._connection.execute("SELECT COUNT(*) FROM groups").fetchone()[0])
        bands = int(self._connection.execute("SELECT COUNT(*) FROM bands").fetchone()[0])
        return {
            "records": records,
            "groups": groups,
            "band_rows": bands,
            "page_count": page_count,
            "page_size_bytes": page_size,
            "database_bytes": page_count * page_size,
            "transaction_duration_seconds": self.last_transaction_duration_seconds,
            "transaction_lock_wait_seconds": self.last_transaction_lock_wait_seconds,
            "candidate_query_count": self.candidate_query_count,
            "candidate_rows_returned": self.candidate_rows_returned,
        }

    def close(self) -> None:
        self.rollback_transaction()
        self._connection.close()

    def __enter__(self) -> SQLiteDuplicateIndex:
        return self

    def __exit__(self, exc_type, exc_value, traceback) -> None:
        self.close()


class GroupAssignmentRegistry:
    """Persistent, authoritative mapping from hashed groups to dataset splits."""

    _SPLITS = frozenset(
        {
            "training",
            "training_validation",
            "development_benchmarks",
            "final_held_out",
        }
    )

    def __init__(self, database_path: str | Path) -> None:
        path = Path(database_path)
        self._check_no_reparse_components(path.parent, allow_missing=True)
        path.parent.mkdir(parents=True, exist_ok=True, mode=0o700)
        self._secure_parent_directory(path.parent)
        if path.is_symlink():
            raise ValueError("Group-assignment registry cannot use a symlink database path")
        database_exists = os.path.lexists(path)
        if database_exists:
            try:
                info = os.lstat(path)
            except OSError as error:
                raise ValueError("Cannot inspect group-assignment registry database") from error
            if (
                path.is_symlink()
                or getattr(info, "st_file_attributes", 0) & 0x0400
                or not path.is_file()
                or getattr(info, "st_nlink", 1) != 1
            ):
                raise ValueError("Group-assignment registry must be a regular database file")
            if os.name == "nt":
                secure_private_path(path, directory=False)
        for suffix in ("-wal", "-shm"):
            sidecar = Path(f"{path}{suffix}")
            if os.path.lexists(sidecar):
                info = os.lstat(sidecar)
                if (
                    sidecar.is_symlink()
                    or getattr(info, "st_file_attributes", 0) & 0x0400
                    or not sidecar.is_file()
                    or getattr(info, "st_nlink", 1) != 1
                ):
                    raise ValueError("Registry SQLite sidecars must be regular files")
                if os.name == "nt":
                    secure_private_path(sidecar, directory=False)
        self.database_path = path.resolve()
        self._connection = sqlite3.connect(self.database_path, timeout=30.0)
        if os.name == "nt":
            secure_private_path(self.database_path, directory=False)
        else:
            self.database_path.chmod(stat.S_IRUSR | stat.S_IWUSR)
        self._connection.execute("PRAGMA busy_timeout = 30000")
        if not database_exists:
            deadline = time.monotonic() + 30.0
            while True:
                try:
                    self._connection.execute("PRAGMA journal_mode = WAL")
                    break
                except sqlite3.OperationalError as error:
                    if "locked" not in str(error).lower() or time.monotonic() >= deadline:
                        self._connection.close()
                        raise
                    time.sleep(0.05)
        self._connection.execute("PRAGMA synchronous = FULL")
        tables = {
            row[0]
            for row in self._connection.execute(
                "SELECT name FROM sqlite_master WHERE type = 'table'"
            )
        }
        if "group_assignments" not in tables or "registry_metadata" not in tables:
            with self._connection:
                self._connection.execute(
                    """
                    CREATE TABLE IF NOT EXISTS group_assignments (
                        group_hash TEXT PRIMARY KEY,
                        split TEXT NOT NULL CHECK (
                            split IN (
                                'training', 'training_validation',
                                'development_benchmarks', 'final_held_out'
                            )
                        )
                    )
                    """
                )
                self._connection.execute(
                    "CREATE TABLE IF NOT EXISTS registry_metadata "
                    "(key TEXT PRIMARY KEY, value TEXT NOT NULL)"
                )
        self._connection.commit()
        self._transaction_active = False

    @staticmethod
    def _check_no_reparse_components(directory: Path, *, allow_missing: bool) -> None:
        absolute = Path(os.path.abspath(directory))
        for component in reversed((absolute, *absolute.parents)):
            try:
                info = os.lstat(component)
            except FileNotFoundError:
                if allow_missing:
                    continue
                raise ValueError("Cannot verify group-assignment registry path") from None
            except OSError as error:
                raise ValueError("Cannot verify group-assignment registry path") from error
            if component.is_symlink() or (getattr(info, "st_file_attributes", 0) & 0x0400):
                raise ValueError("Group-assignment registry path contains a reparse point")

    @classmethod
    def _secure_parent_directory(cls, directory: Path) -> None:
        absolute = Path(os.path.abspath(directory))
        cls._check_no_reparse_components(absolute, allow_missing=False)
        if os.name == "nt":
            secure_private_path(absolute, directory=True)
            return
        mode = stat.S_IMODE(os.stat(absolute).st_mode)
        if mode & 0o077:
            raise ValueError("Group-assignment registry directory must be private (mode 0700)")

    def begin_transaction(self) -> None:
        if self._transaction_active:
            raise RuntimeError("Group-assignment transaction already active")
        self._connection.execute("BEGIN IMMEDIATE")
        self._transaction_active = True

    def commit_transaction(self) -> None:
        if self._transaction_active:
            self._connection.commit()
            self._transaction_active = False

    def rollback_transaction(self) -> None:
        if self._transaction_active:
            self._connection.rollback()
            self._transaction_active = False

    def group_assignment(self, group_id: str) -> str | None:
        row = self._connection.execute(
            "SELECT split FROM group_assignments WHERE group_hash = ?",
            (stable_hash(group_id),),
        ).fetchone()
        return row[0] if row else None

    def register_group_assignment(self, group_id: str, split: str) -> None:
        if split not in self._SPLITS:
            raise ValueError("Unsupported group-assignment split")
        group_hash = stable_hash(group_id)
        if self._transaction_active:
            self._register_hash(group_hash, split)
        else:
            with self._connection:
                self._register_hash(group_hash, split)

    def _register_hash(self, group_hash: str, split: str) -> None:
        self._connection.execute(
            "INSERT INTO group_assignments(group_hash, split) VALUES (?, ?) "
            "ON CONFLICT(group_hash) DO NOTHING",
            (group_hash, split),
        )
        row = self._connection.execute(
            "SELECT split FROM group_assignments WHERE group_hash = ?", (group_hash,)
        ).fetchone()
        if row is None or row[0] != split:
            raise ValueError("Group already belongs to a different split")

    def migrate_from_legacy_registry(self, database_path: str | Path) -> int:
        """Import a prior default registry without changing its database."""
        source = Path(database_path)
        absolute = Path(os.path.abspath(source))
        source_exists = True
        for component in (absolute, *absolute.parents):
            try:
                info = os.lstat(component)
            except FileNotFoundError:
                if component == absolute:
                    source_exists = False
                continue
            except OSError as error:
                raise ValueError("Cannot verify legacy registry path") from error
            if component.is_symlink() or getattr(info, "st_file_attributes", 0) & 0x0400:
                raise ValueError("Legacy registry path contains a symlink or reparse point")
        if not source_exists:
            return 0
        if not source.is_file():
            raise ValueError("Legacy registry must be a regular database file")
        connection = sqlite3.connect(f"{absolute.as_uri()}?mode=ro", uri=True, timeout=30)
        try:
            rows = connection.execute(
                "SELECT group_hash, split FROM group_assignments ORDER BY group_hash"
            ).fetchall()
        except sqlite3.Error as error:
            raise ValueError("Legacy registry assignments cannot be read safely") from error
        finally:
            connection.close()
        return self._import_hashed_assignments(rows, "legacy_registry_v1")

    def _import_hashed_assignments(self, rows: list[tuple[str, str]], migration_key: str) -> int:
        assignments: dict[str, str] = {}
        for group_hash, split in rows:
            if (
                not isinstance(group_hash, str)
                or not re.fullmatch(r"[0-9a-f]{64}", group_hash)
                or split not in self._SPLITS
            ):
                raise ValueError("Legacy group assignment cannot be reconciled safely")
            previous = assignments.setdefault(group_hash, split)
            if previous != split:
                raise ValueError("Legacy assignments contain conflicting group splits")
        if self._transaction_active:
            raise RuntimeError("Cannot migrate legacy assignments inside an active transaction")
        self.begin_transaction()
        imported = 0
        try:
            for group_hash, split in sorted(assignments.items()):
                existing = self._connection.execute(
                    "SELECT split FROM group_assignments WHERE group_hash = ?", (group_hash,)
                ).fetchone()
                self._register_hash(group_hash, split)
                imported += int(existing is None)
            self._connection.execute(
                "INSERT INTO registry_metadata(key, value) VALUES (?, 'complete') "
                "ON CONFLICT(key) DO UPDATE SET value = excluded.value",
                (migration_key,),
            )
            self.commit_transaction()
        except Exception:
            self.rollback_transaction()
            raise
        return imported

    def migrate_from_indexes(self, *indexes: DuplicateIndex) -> int:
        """Import compatible legacy assignments atomically without mutating source indexes."""
        source_identities = []
        for position, index in enumerate(indexes):
            database_path = getattr(index, "database_path", None)
            if database_path is not None:
                source_identities.append(str(Path(database_path).resolve()))
            else:
                source_identities.append(
                    f"memory:{position}:{type(index).__module__}.{type(index).__qualname__}"
                )
        migration_identity = json.dumps(sorted(source_identities), separators=(",", ":"))
        owns_transaction = not self._transaction_active
        locked_indexes: list[SQLiteDuplicateIndex] = []
        sqlite_indexes = sorted(
            (index for index in indexes if isinstance(index, SQLiteDuplicateIndex)),
            key=lambda index: str(index.database_path),
        )
        if not owns_transaction and any(not index._transaction_active for index in sqlite_indexes):
            raise RuntimeError(
                "Legacy SQLite indexes must be locked before an active registry transaction"
            )
        assignments: set[tuple[str, str]] = set()
        savepoint_name = "group_assignment_migration"
        savepoint_active = False
        try:
            if not owns_transaction:
                self._connection.execute(f"SAVEPOINT {savepoint_name}")
                savepoint_active = True
            for index in sqlite_indexes:
                if not index._transaction_active:
                    index.begin_transaction()
                    locked_indexes.append(index)
            for index in indexes:
                if isinstance(index, SQLiteDuplicateIndex):
                    source_assignments = index._connection.execute(
                        "SELECT group_hash, split FROM groups ORDER BY group_hash"
                    ).fetchall()
                else:
                    source_assignments = list(getattr(index, "_groups", {}).items())
                for group_hash, split in source_assignments:
                    if (
                        not isinstance(group_hash, str)
                        or not re.fullmatch(r"[0-9a-f]{64}", group_hash)
                        or split not in self._SPLITS
                    ):
                        raise ValueError("Legacy group assignment cannot be reconciled safely")
                    assignments.add((group_hash, split))
            by_group: dict[str, str] = {}
            for group_hash, split in assignments:
                previous = by_group.setdefault(group_hash, split)
                if previous != split:
                    raise ValueError("Legacy indexes contain conflicting group assignments")
            if owns_transaction:
                self.begin_transaction()
            newly_imported = 0
            for group_hash, split in sorted(assignments):
                existing = self._connection.execute(
                    "SELECT split FROM group_assignments WHERE group_hash = ?", (group_hash,)
                ).fetchone()
                self._register_hash(group_hash, split)
                newly_imported += int(existing is None)
            self._connection.execute(
                "INSERT INTO registry_metadata(key, value) VALUES ('legacy_migration_v1', ?) "
                "ON CONFLICT(key) DO UPDATE SET value = excluded.value",
                (migration_identity,),
            )
            if owns_transaction:
                self.commit_transaction()
            else:
                self._connection.execute(f"RELEASE SAVEPOINT {savepoint_name}")
                savepoint_active = False
            return newly_imported
        except BaseException:
            if owns_transaction:
                self.rollback_transaction()
            elif savepoint_active:
                self._connection.execute(f"ROLLBACK TO SAVEPOINT {savepoint_name}")
                self._connection.execute(f"RELEASE SAVEPOINT {savepoint_name}")
                savepoint_active = False
            raise
        finally:
            for index in reversed(locked_indexes):
                index._connection.rollback()
                index._transaction_active = False
                index._transaction_started_at = None

    def recover_published_version(self, version_dir: str | Path) -> int:
        """Idempotently restore group assignments from a verified published version."""
        if self._transaction_active:
            raise RuntimeError("Cannot recover assignments inside an active transaction")
        root = Path(version_dir)
        manifest_path = root / "dataset-manifest.json"
        if root.is_symlink() or manifest_path.is_symlink() or not manifest_path.is_file():
            raise ValueError("Cannot recover assignments from an unsafe dataset directory")
        manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
        files = manifest.get("files") if isinstance(manifest, dict) else None
        if (
            not isinstance(manifest, dict)
            or manifest.get("status") != "complete"
            or not isinstance(files, dict)
        ):
            raise ValueError("Cannot recover assignments from an incomplete dataset version")
        assignments: list[tuple[str, str]] = []
        assignment_path = root / "group-assignments.jsonl"
        assignment_metadata = files.get(assignment_path.name)
        if (
            assignment_path.is_symlink()
            or not assignment_path.is_file()
            or not isinstance(assignment_metadata, dict)
            or not isinstance(assignment_metadata.get("sha256"), str)
            or not isinstance(assignment_metadata.get("size_bytes"), int)
        ):
            raise ValueError("Published version lacks a safe group-assignment ledger")
        assignment_digest = hashlib.sha256()
        assignment_size = 0
        with assignment_path.open("rb") as stream:
            for raw_line in stream:
                assignment_digest.update(raw_line)
                assignment_size += len(raw_line)
                if not raw_line.strip():
                    continue
                item = json.loads(raw_line.decode("utf-8"))
                group_hash = item.get("group_id_hash") if isinstance(item, dict) else None
                split = item.get("split") if isinstance(item, dict) else None
                if (
                    not isinstance(group_hash, str)
                    or not re.fullmatch(r"[0-9a-f]{64}", group_hash)
                    or split not in self._SPLITS
                ):
                    raise ValueError("Published group-assignment ledger is malformed")
                assignments.append((group_hash, split))
        if (
            assignment_size != assignment_metadata["size_bytes"]
            or assignment_digest.hexdigest() != assignment_metadata["sha256"]
        ):
            raise ValueError("Published group-assignment ledger failed integrity verification")
        for split in sorted(self._SPLITS):
            path = root / f"{split}.jsonl"
            metadata = files.get(path.name)
            if (
                path.is_symlink()
                or not path.is_file()
                or not isinstance(metadata, dict)
                or not isinstance(metadata.get("sha256"), str)
                or not isinstance(metadata.get("size_bytes"), int)
            ):
                raise ValueError(f"Published split is missing or unsafe: {split}")
            digest_builder = hashlib.sha256()
            byte_count = 0
            with path.open("rb") as stream:
                for raw_line in stream:
                    digest_builder.update(raw_line)
                    byte_count += len(raw_line)
                    if not raw_line.strip():
                        continue
                    item = json.loads(raw_line.decode("utf-8"))
                    if not isinstance(item, dict) or item.get("chunk_index") != 0:
                        continue
                    group_hash = item.get("group_id_hash")
                    if (
                        not isinstance(group_hash, str)
                        or not re.fullmatch(r"[0-9a-f]{64}", group_hash)
                        or item.get("split") != split
                    ):
                        raise ValueError("Published record lacks valid group-assignment metadata")
                    assignments.append((group_hash, split))
            if (
                byte_count != metadata["size_bytes"]
                or digest_builder.hexdigest() != metadata["sha256"]
            ):
                raise ValueError(f"Published split failed integrity verification: {split}")
        self.begin_transaction()
        inserted = 0
        try:
            for group_hash, split in assignments:
                before = self._connection.total_changes
                self._register_hash(group_hash, split)
                inserted += self._connection.total_changes - before
            self.commit_transaction()
        except Exception:
            self.rollback_transaction()
            raise
        return inserted

    def close(self) -> None:
        self.rollback_transaction()
        self._connection.close()

    def __enter__(self) -> GroupAssignmentRegistry:
        return self

    def __exit__(self, exc_type, exc_value, traceback) -> None:
        self.close()
