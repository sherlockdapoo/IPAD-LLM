import hashlib
import json
import os
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from ipad_llm import pipeline as pipeline_module
from ipad_llm.analytics import read_analytics
from ipad_llm.tokenizer import ByteBPETokenizer

from ipad_llm.datasets import (
    DatasetError,
    DatasetSplit,
    ProcessingConfig,
    ProcessingStatus,
    SourceSpec,
    SplitConfig,
)
from ipad_llm.pipeline import DatasetProcessor
from ipad_llm.quality import (
    DuplicateIndexCapacityError,
    GroupAssignmentRegistry,
    SQLiteDuplicateIndex,
)


class IntegrationTokenizer:
    revision = "byte-bpe-v1"
    vocab_size = 8192

    def encode(self, text):
        return [index % 8192 for index, _ in enumerate(text.split(), start=2)]


def source(source_id, *, fixed_split=None, evaluation_only=False):
    return SourceSpec(
        source_id=source_id,
        publisher="Synthetic fixture",
        source_url="https://example.invalid/source",
        revision="b" * 40,
        subset="test",
        license_id="Apache-2.0",
        license_url="https://www.apache.org/licenses/LICENSE-2.0",
        provenance="Synthetic integration fixture",
        category="conversation",
        fixed_split=fixed_split,
        evaluation_only=evaluation_only,
        approval_status=ProcessingStatus.APPROVED,
        commercial_use=True,
        attribution_required=True,
        official_license_reference="https://www.apache.org/licenses/LICENSE-2.0",
        license_evidence_reference="Synthetic test evidence: fixture licence text",
        license_text_sha256="d" * 64,
        commercial_use_assessment="Synthetic fixture: commercial use explicitly reviewed",
        reviewer="automated-test-fixture",
        approval_timestamp="2026-12-26T00:00:00Z",
        approval_notes="Synthetic approval metadata used only by isolated tests.",
    )


class DatasetEngineIntegrationTests(unittest.TestCase):
    def test_two_sources_share_duplicate_index_and_keep_versions_separate(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            first_text = (
                "A distinctive paragraph explains a useful scientific concept "
                "with enough words to pass the configured content checks."
            )
            first_file = root / "first.jsonl"
            second_file = root / "second.jsonl"
            first_file.write_text(
                json.dumps({"id": "a1", "text": first_text}) + "\n",
                encoding="utf-8",
            )
            second_file.write_text(
                json.dumps({"id": "b1", "text": first_text}) + "\n",
                encoding="utf-8",
            )
            config = ProcessingConfig(
                min_characters=20,
                near_duplicate_hamming_distance=0,
                split=SplitConfig(0.7, 0.1, 0.1, 0.1, seed=23),
            )
            with SQLiteDuplicateIndex(root / "dedup.sqlite") as shared_index:
                processor = DatasetProcessor(
                    config, IntegrationTokenizer(), duplicate_index=shared_index
                )
                first = processor.process_jsonl(
                    source("fixture/first", fixed_split=DatasetSplit.TRAIN),
                    first_file,
                    root / "processed",
                    version="v1",
                )
                second = processor.process_jsonl(
                    source("fixture/second", fixed_split=DatasetSplit.TRAIN),
                    second_file,
                    root / "processed",
                    version="v1",
                )
                first_manifest = json.loads((first / "dataset-manifest.json").read_text())
                second_manifest = json.loads((second / "dataset-manifest.json").read_text())
                self.assertEqual(first_manifest["statistics"]["accepted_records"], 1)
                self.assertEqual(second_manifest["statistics"]["duplicate_records"], 1)
                self.assertEqual(second_manifest["statistics"]["accepted_records"], 0)

    def test_source_mutation_after_initial_hash_is_rejected(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            source_file = root / "input.jsonl"
            source_file.write_text(
                json.dumps(
                    {
                        "id": "original",
                        "text": (
                            "An original scientific explanation with enough words "
                            "for quality checks."
                        ),
                    }
                )
                + "\n",
                encoding="utf-8",
            )
            config = ProcessingConfig(
                min_characters=20,
                near_duplicate_hamming_distance=0,
            )
            destination = root / "processed" / "fixture__source-hash" / "v1"
            original_hash = pipeline_module._sha256_file
            source_hash_calls = 0

            def mutate_after_initial_hash(path):
                nonlocal source_hash_calls
                digest = original_hash(path)
                if Path(path) == source_file:
                    source_hash_calls += 1
                if source_hash_calls == 1 and Path(path) == source_file:
                    source_file.write_text(
                        json.dumps(
                            {
                                "id": "mutated",
                                "text": (
                                    "A different scientific explanation with enough words "
                                    "for quality checks."
                                ),
                            }
                        )
                        + "\n",
                        encoding="utf-8",
                    )
                return digest

            with SQLiteDuplicateIndex(root / "dedup.sqlite") as index:
                processor = DatasetProcessor(config, IntegrationTokenizer(), duplicate_index=index)
                with patch(
                    "ipad_llm.pipeline._sha256_file",
                    side_effect=mutate_after_initial_hash,
                ):
                    with self.assertRaisesRegex(DatasetError, "Source file changed"):
                        processor.process_jsonl(
                            source("fixture/source-hash", fixed_split=DatasetSplit.TRAIN),
                            source_file,
                            root / "processed",
                            version="v1",
                        )
                self.assertEqual(source_hash_calls, 2)
                self.assertEqual(index.database_metrics()["records"], 0)
                self.assertFalse(destination.exists())

    def test_failed_publication_rolls_back_persistent_duplicate_index_and_can_retry(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            source_file = root / "input.jsonl"
            text = (
                "A distinct scientific explanation contains enough useful words "
                "to pass quality checks and exercise the persistent duplicate index."
            )
            source_file.write_text(
                json.dumps({"id": "stable-record", "text": text}) + "\n",
                encoding="utf-8",
            )
            config = ProcessingConfig(min_characters=20, near_duplicate_hamming_distance=0)
            with SQLiteDuplicateIndex(root / "dedup.sqlite") as index:
                processor = DatasetProcessor(config, IntegrationTokenizer(), duplicate_index=index)
                with patch(
                    "ipad_llm.pipeline._promote_no_replace",
                    side_effect=OSError("simulated publication failure"),
                ):
                    with self.assertRaises(OSError):
                        processor.process_jsonl(
                            source("fixture/transaction"),
                            source_file,
                            root / "processed",
                            version="failed",
                        )
                retry = processor.process_jsonl(
                    source("fixture/transaction"),
                    source_file,
                    root / "processed",
                    version="retry",
                )
                manifest = json.loads((retry / "dataset-manifest.json").read_text())
                self.assertEqual(manifest["statistics"]["accepted_records"], 1)

    def test_invalid_source_policy_prevents_any_output(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            source_file = root / "input.jsonl"
            source_file.write_text(
                json.dumps({"id": "r1", "text": "A sufficiently long valid sample record."}) + "\n",
                encoding="utf-8",
            )
            blocked = SourceSpec(
                source_id="fixture/blocked",
                publisher="Fixture",
                source_url="https://example.invalid",
                revision="c" * 40,
                subset="default",
                license_id="unknown",
                license_url="https://example.invalid/license",
                provenance="Unverified",
                category="general_language",
                approval_status=ProcessingStatus.RESEARCH_ONLY,
                commercial_use=None,
                attribution_required=None,
            )
            processor = DatasetProcessor(ProcessingConfig(), IntegrationTokenizer())
            with self.assertRaises(ValueError):
                processor.process_jsonl(blocked, source_file, root / "processed", version="v1")
            self.assertFalse((root / "processed").exists())


class RealTokenizerIntegrationTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        # 20,000 unique four-letter words provide enough staged BPE merges
        # (character pairs, then word-pair merges) without external data.
        def word(index):
            letters = []
            for _ in range(4):
                index, remainder = divmod(index, 26)
                letters.append(chr(ord("a") + remainder))
            return "".join(reversed(letters))

        corpus = " ".join(word(index) for index in range(20_000))
        cls.tokenizer = ByteBPETokenizer.train_from_iterator([corpus])

    def test_exact_approved_vocabulary_and_special_tokens(self):
        from ipad_llm.tokenizer import SPECIAL_TOKENS

        self.assertEqual(self.tokenizer.vocab_size, 8192)
        self.assertEqual(len(SPECIAL_TOKENS), 7)
        self.assertEqual(self.tokenizer.byte_alphabet_size, 256)
        self.assertTrue(all(self.tokenizer.token_id(token) is not None for token in SPECIAL_TOKENS))

    def test_unicode_byte_fallback_ids_and_repeatability(self):
        text = "Hello, café — 東京 — 🧪 — naïve."
        first = self.tokenizer.encode(text)
        second = self.tokenizer.encode(text)
        self.assertEqual(first, second)
        self.assertTrue(first)
        self.assertTrue(all(type(token_id) is int and 0 <= token_id < 8192 for token_id in first))
        self.assertEqual(self.tokenizer.decode(first), text)

    def test_saved_tokenizer_revision_compatibility(self):
        with tempfile.TemporaryDirectory() as temporary:
            self.tokenizer.save(temporary)
            loaded = ByteBPETokenizer.from_pretrained(temporary)
            self.assertEqual(
                loaded.encode("stable unicode ✓"), self.tokenizer.encode("stable unicode ✓")
            )
            with self.assertRaises(ValueError):
                ByteBPETokenizer.from_pretrained(
                    temporary, expected_revision="incompatible-revision"
                )


class PublicationRecoveryTests(unittest.TestCase):
    def _write_source(self, root):
        path = root / "recover.jsonl"
        text = (
            "A distinctive educational record describes reliable dataset recovery "
            "and persistent duplicate index consistency across process interruptions."
        )
        path.write_text(json.dumps({"id": "recover-1", "text": text}) + "\n", encoding="utf-8")
        return path, text

    def _processor(self, index):
        config = ProcessingConfig(min_characters=20, near_duplicate_hamming_distance=0)
        return DatasetProcessor(config, IntegrationTokenizer(), duplicate_index=index)

    def test_crash_after_publication_before_sqlite_commit_is_reconciled_idempotently(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            source_file, text = self._write_source(root)
            with SQLiteDuplicateIndex(root / "dedup.sqlite") as index:
                processor = self._processor(index)
                with patch.object(
                    index,
                    "commit_transaction",
                    side_effect=SystemExit("simulated crash"),
                ):
                    with self.assertRaises(SystemExit):
                        processor.process_jsonl(
                            source("fixture/recovery", fixed_split=DatasetSplit.TRAIN),
                            source_file,
                            root / "processed",
                            version="v1",
                        )
            version = root / "processed" / "fixture__recovery" / "v1"
            self.assertTrue((version / "dataset-manifest.json").is_file())
            self.assertTrue((version.parent / ".v1.transaction.json").is_file())
            with SQLiteDuplicateIndex(root / "dedup.sqlite") as recovered_index:
                processor = self._processor(recovered_index)
                self.assertEqual(
                    processor.recover_publications(root / "processed"),
                    {"recovered": 1, "discarded": 0},
                )
                self.assertEqual(
                    processor.recover_publications(root / "processed"),
                    {"recovered": 0, "discarded": 0},
                )
                self.assertEqual(
                    recovered_index.check_and_add(
                        text,
                        split="training",
                        group_id="recover-1",
                    ),
                    "exact_duplicate",
                )

    def test_sqlite_commit_error_preserves_published_version_for_recovery(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            source_file, text = self._write_source(root)
            with SQLiteDuplicateIndex(root / "dedup.sqlite") as index:
                processor = self._processor(index)
                with patch.object(
                    index,
                    "commit_transaction",
                    side_effect=OSError("commit outcome uncertain"),
                ):
                    with self.assertRaisesRegex(OSError, "commit outcome uncertain"):
                        processor.process_jsonl(
                            source("fixture/commit-error", fixed_split=DatasetSplit.TRAIN),
                            source_file,
                            root / "processed",
                            version="v1",
                        )
            version = root / "processed" / "fixture__commit-error" / "v1"
            self.assertTrue((version / "dataset-manifest.json").is_file())
            self.assertTrue((version.parent / ".v1.transaction.json").is_file())
            with SQLiteDuplicateIndex(root / "dedup.sqlite") as recovered_index:
                processor = self._processor(recovered_index)
                self.assertEqual(
                    processor.recover_publications(root / "processed"),
                    {"recovered": 1, "discarded": 0},
                )
                self.assertEqual(
                    recovered_index.check_and_add(text, split="training", group_id="recover-1"),
                    "exact_duplicate",
                )

    def test_crash_after_sqlite_commit_before_journal_cleanup_is_reconciled(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            source_file, text = self._write_source(root)
            journal_path = root / "processed" / "fixture__post-commit" / ".v1.transaction.json"
            original_unlink = Path.unlink

            def interrupt_journal_cleanup(path, *args, **kwargs):
                if path == journal_path:
                    raise SystemExit("simulated crash after SQLite commit")
                return original_unlink(path, *args, **kwargs)

            with SQLiteDuplicateIndex(root / "dedup.sqlite") as index:
                processor = self._processor(index)
                with patch.object(Path, "unlink", new=interrupt_journal_cleanup):
                    with self.assertRaisesRegex(SystemExit, "after SQLite commit"):
                        processor.process_jsonl(
                            source(
                                "fixture/post-commit",
                                fixed_split=DatasetSplit.TRAIN,
                            ),
                            source_file,
                            root / "processed",
                            version="v1",
                        )

            version = root / "processed" / "fixture__post-commit" / "v1"
            self.assertTrue((version / "dataset-manifest.json").is_file())
            self.assertTrue(journal_path.is_file())
            with SQLiteDuplicateIndex(root / "dedup.sqlite") as recovered_index:
                processor = self._processor(recovered_index)
                self.assertEqual(
                    processor.recover_publications(root / "processed"),
                    {"recovered": 1, "discarded": 0},
                )
                self.assertFalse(journal_path.exists())
                self.assertEqual(
                    recovered_index.check_and_add(text, split="training", group_id="recover-1"),
                    "exact_duplicate",
                )

    def test_missing_published_version_fails_closed_without_erasing_index(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            source_file, _ = self._write_source(root)
            database = root / "dedup.sqlite"
            with SQLiteDuplicateIndex(database) as index:
                processor = self._processor(index)
                version = processor.process_jsonl(
                    source("fixture/missing-published", fixed_split=DatasetSplit.TRAIN),
                    source_file,
                    root / "processed",
                    version="v1",
                )
                manifest = json.loads((version / "dataset-manifest.json").read_text())
                journal_path = version.parent / ".v1.transaction.json"
                journal_path.write_text(
                    json.dumps(
                        {
                            "journal_version": 1,
                            "operation_id": manifest["operation_id"],
                            "state": "published",
                            "destination": str(version.resolve()),
                            "staging": str((version.parent / ".v1.staging-abandoned").resolve()),
                            "source_sha256": manifest["source"]["raw_file_sha256"],
                            "config_fingerprint": manifest["processing"]["config_fingerprint"],
                            "duplicate_index_path": str(database.resolve()),
                            "held_out_duplicate_index_path": None,
                        }
                    ),
                    encoding="utf-8",
                )
                import shutil

                shutil.rmtree(version)
                with self.assertRaisesRegex(ValueError, "missing version"):
                    processor.recover_publications(root / "processed")
                self.assertTrue(journal_path.is_file())
                self.assertGreater(index.database_metrics()["records"], 0)

    def test_crash_before_promotion_discards_staging_and_allows_retry(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            source_file, _ = self._write_source(root)
            with SQLiteDuplicateIndex(root / "dedup.sqlite") as index:
                processor = self._processor(index)
                with patch(
                    "ipad_llm.pipeline._promote_no_replace",
                    side_effect=SystemExit("simulated crash"),
                ):
                    with self.assertRaises(SystemExit):
                        processor.process_jsonl(
                            source("fixture/pre-promotion", fixed_split=DatasetSplit.TRAIN),
                            source_file,
                            root / "processed",
                            version="v1",
                        )
            with SQLiteDuplicateIndex(root / "dedup.sqlite") as recovered_index:
                processor = self._processor(recovered_index)
                self.assertEqual(
                    processor.recover_publications(root / "processed"),
                    {"recovered": 0, "discarded": 1},
                )
                version = processor.process_jsonl(
                    source("fixture/pre-promotion"),
                    source_file,
                    root / "processed",
                    version="v1",
                )
                self.assertTrue((version / "dataset-manifest.json").is_file())

    def test_crash_during_processing_discards_staged_files(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            source_file, _ = self._write_source(root)
            with SQLiteDuplicateIndex(root / "dedup.sqlite") as index:
                processor = self._processor(index)
                with patch(
                    "ipad_llm.pipeline.write_jsonl",
                    side_effect=SystemExit("simulated crash"),
                ):
                    with self.assertRaises(SystemExit):
                        processor.process_jsonl(
                            source("fixture/during-processing", fixed_split=DatasetSplit.TRAIN),
                            source_file,
                            root / "processed",
                            version="v1",
                        )
            with SQLiteDuplicateIndex(root / "dedup.sqlite") as recovered_index:
                processor = self._processor(recovered_index)
                self.assertEqual(
                    processor.recover_publications(root / "processed"),
                    {"recovered": 0, "discarded": 1},
                )
                parent = root / "processed" / "fixture__during-processing"
                self.assertEqual(list(parent.glob(".v1.staging-*")), [])
                self.assertFalse((parent / ".v1.transaction.json").exists())

    def test_stale_lock_is_detected_and_never_stolen_automatically(self):
        import socket

        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            source_file, _ = self._write_source(root)
            parent = root / "processed" / "fixture__stale"
            parent.mkdir(parents=True)
            lock = parent / ".v1.processing.lock"
            lock.write_text(
                json.dumps(
                    {
                        "pid": 99999999,
                        "host": socket.gethostname(),
                        "operation_id": "stale-operation",
                        "created_at": "2026-12-26T00:00:00Z",
                    }
                ),
                encoding="utf-8",
            )
            with SQLiteDuplicateIndex(root / "dedup.sqlite") as index:
                processor = self._processor(index)
                with self.assertRaisesRegex(ValueError, "Stale dataset lock"):
                    processor.process_jsonl(
                        source("fixture/stale"),
                        source_file,
                        root / "processed",
                        version="v1",
                    )
            self.assertTrue(lock.is_file())

    def test_concurrent_distinct_imports_serialize_on_shared_sqlite_index(self):
        import threading

        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            database = root / "shared.sqlite"
            with SQLiteDuplicateIndex(database):
                pass
            text = (
                "A shared synthetic record validates serialized concurrent imports "
                "against one persistent duplicate index."
            )
            sources = []
            for index in range(2):
                source_file = root / f"source-{index}.jsonl"
                source_file.write_text(
                    json.dumps({"id": "shared-record", "text": text}) + "\n",
                    encoding="utf-8",
                )
                sources.append((source_file, f"fixture/concurrent-{index}"))
            barrier = threading.Barrier(2)
            results = []
            errors = []

            def run_import(source_file, source_id):
                try:
                    with SQLiteDuplicateIndex(database) as index:
                        processor = self._processor(index)
                        barrier.wait(timeout=10)
                        version = processor.process_jsonl(
                            source(source_id, fixed_split=DatasetSplit.TRAIN),
                            source_file,
                            root / "processed",
                            version="v1",
                        )
                        manifest = json.loads(
                            (version / "dataset-manifest.json").read_text(encoding="utf-8")
                        )
                        results.append(manifest["statistics"])
                except Exception as error:
                    errors.append(error)

            workers = [threading.Thread(target=run_import, args=item) for item in sources]
            for worker in workers:
                worker.start()
            for worker in workers:
                worker.join(timeout=20)
            self.assertTrue(all(not worker.is_alive() for worker in workers))
            self.assertEqual(errors, [])
            self.assertEqual(len(results), 2)
            self.assertEqual(sum(item["accepted_records"] for item in results), 1)
            self.assertEqual(sum(item["duplicate_records"] for item in results), 1)

    def test_recovery_skips_an_active_concurrent_import(self):
        import threading
        from ipad_llm.datasets import iter_jsonl

        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            source_file, _ = self._write_source(root)
            started = threading.Event()
            release = threading.Event()
            errors = []

            class BlockingAdapter:
                name = "blocking-jsonl-test"

                def iter_records(self, path):
                    started.set()
                    if not release.wait(timeout=10):
                        raise RuntimeError("test release timed out")
                    yield from iter_jsonl(path)

            class RecoveryProbe:
                def recover_published_version(self, _path):
                    raise AssertionError("Active transaction must not be replayed")

            def run_first():
                try:
                    with SQLiteDuplicateIndex(root / "dedup.sqlite") as index:
                        processor = self._processor(index)
                        processor.process_jsonl(
                            source("fixture/concurrent", fixed_split=DatasetSplit.TRAIN),
                            source_file,
                            root / "processed",
                            version="v1",
                            adapter=BlockingAdapter(),
                        )
                except Exception as error:
                    errors.append(error)

            worker = threading.Thread(target=run_first)
            worker.start()
            self.assertTrue(started.wait(timeout=10))
            config = ProcessingConfig(min_characters=20, near_duplicate_hamming_distance=0)
            processor = DatasetProcessor(
                config, IntegrationTokenizer(), duplicate_index=RecoveryProbe()
            )
            self.assertEqual(
                processor.recover_publications(root / "processed"),
                {"recovered": 0, "discarded": 0},
            )
            with self.assertRaisesRegex(ValueError, "Another processor owns"):
                processor.process_jsonl(
                    source("fixture/concurrent"),
                    source_file,
                    root / "processed",
                    version="v1",
                )
            release.set()
            worker.join(timeout=10)
            self.assertFalse(worker.is_alive())
            self.assertEqual(errors, [])


class InMemoryDuplicateTransactionTests(unittest.TestCase):
    def test_rollback_uses_mutation_log_and_restores_index(self):
        from ipad_llm.quality import DuplicateIndex

        index = DuplicateIndex()
        text = "A distinct text record for validating mutation-log rollback behaviour."
        index.begin_transaction()
        self.assertIsNone(index.check_and_add(text))
        self.assertGreater(len(index._transaction_undo), 0)
        index.rollback_transaction()
        self.assertEqual(index._count, 0)
        self.assertEqual(index._exact, {})
        self.assertEqual(index._shingles, {})
        self.assertIsNone(index.check_and_add(text))


class SQLiteTransactionMetricsTests(unittest.TestCase):
    def test_sqlite_reports_writer_wait_and_transaction_duration(self):
        with tempfile.TemporaryDirectory() as temporary:
            with SQLiteDuplicateIndex(
                Path(temporary) / "metrics.sqlite",
                max_candidate_checks=8,
                near_similarity_threshold=0.2,
            ) as index:
                index.begin_transaction()
                with patch.object(index, "signature", return_value=0):
                    near_duplicate = index.check_and_add(
                        "alpha beta",
                        split=DatasetSplit.TRAIN.value,
                        group_id="near-duplicate-a",
                    )
                    self.assertIsNone(near_duplicate)
                    near_duplicate = index.check_and_add(
                        "alpha gamma",
                        split=DatasetSplit.TRAIN.value,
                        group_id="near-duplicate-b",
                    )
                    self.assertEqual(near_duplicate, "near_duplicate")
                index.commit_transaction()
                metrics = index.database_metrics()
            self.assertGreaterEqual(metrics["transaction_lock_wait_seconds"], 0.0)
            self.assertGreaterEqual(metrics["transaction_duration_seconds"], 0.0)
            self.assertEqual(metrics["records"], 1)
            self.assertEqual(metrics["candidate_query_count"], 2)
            self.assertGreaterEqual(metrics["candidate_rows_returned"], 4)

    def test_batched_lsh_query_fails_closed_when_a_probe_band_exceeds_limit(self):
        with tempfile.TemporaryDirectory() as temporary:
            with SQLiteDuplicateIndex(
                Path(temporary) / "candidate-cap.sqlite",
                max_candidate_checks=2,
                near_similarity_threshold=1.0,
            ) as index:
                index.begin_transaction()
                with patch.object(index, "signature", return_value=0):
                    for value in range(3):
                        result = index.check_and_add(
                            f"distinct synthetic phrase {value} alpha beta",
                            split=DatasetSplit.TRAIN.value,
                            group_id=f"candidate-cap-{value}",
                        )
                        self.assertIsNone(result)
                    with self.assertRaises(DuplicateIndexCapacityError):
                        index.check_and_add(
                            "distinct synthetic phrase overflow alpha beta",
                            split=DatasetSplit.TRAIN.value,
                            group_id="candidate-cap-overflow",
                        )
                index.commit_transaction()
                metrics = index.database_metrics()
            self.assertEqual(metrics["records"], 3)
            self.assertEqual(metrics["candidate_query_count"], 4)
            self.assertGreater(metrics["candidate_rows_returned"], 8)


class HeldOutIndexSeparationTests(unittest.TestCase):
    def test_recovery_restores_assignment_for_duplicate_rejected_group(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            source_file = root / "training.jsonl"
            text = "Two group records share this exact content and only one is published."
            source_file.write_text(
                "\n".join(
                    json.dumps({"id": record_id, "text": text})
                    for record_id in ("accepted-group", "duplicate-group")
                )
                + "\n",
                encoding="utf-8",
            )
            training_path = root / "training.sqlite"
            held_out_path = root / "held-out.sqlite"
            registry_path = root / "registry.sqlite"
            with (
                SQLiteDuplicateIndex(training_path) as training,
                SQLiteDuplicateIndex(held_out_path) as held_out,
                GroupAssignmentRegistry(registry_path) as registry,
            ):
                processor = DatasetProcessor(
                    ProcessingConfig(min_characters=10, near_duplicate_hamming_distance=0),
                    IntegrationTokenizer(),
                    duplicate_index=training,
                    held_out_duplicate_index=held_out,
                    group_assignment_registry=registry,
                )
                commit_calls = 0
                original_commit = registry.commit_transaction

                def interrupt_registry_commit():
                    nonlocal commit_calls
                    commit_calls += 1
                    if commit_calls == 2:
                        raise OSError("interrupt registry commit")
                    original_commit()

                with patch.object(
                    registry,
                    "commit_transaction",
                    side_effect=interrupt_registry_commit,
                ):
                    with self.assertRaisesRegex(OSError, "interrupt registry"):
                        processor.process_jsonl(
                            source("fixture/duplicate-groups", fixed_split=DatasetSplit.TRAIN),
                            source_file,
                            root / "processed",
                            version="v1",
                        )
            with (
                SQLiteDuplicateIndex(training_path) as training,
                SQLiteDuplicateIndex(held_out_path) as held_out,
                GroupAssignmentRegistry(registry_path) as registry,
            ):
                processor = DatasetProcessor(
                    ProcessingConfig(min_characters=10, near_duplicate_hamming_distance=0),
                    IntegrationTokenizer(),
                    duplicate_index=training,
                    held_out_duplicate_index=held_out,
                    group_assignment_registry=registry,
                )
                self.assertEqual(
                    processor.recover_publications(root / "processed"),
                    {"recovered": 1, "discarded": 0},
                )
                self.assertEqual(
                    registry.group_assignment("accepted-group"), DatasetSplit.TRAIN.value
                )
                self.assertEqual(
                    registry.group_assignment("duplicate-group"), DatasetSplit.TRAIN.value
                )

    def test_recovery_replays_every_partial_database_commit_prefix(self):
        for failed_commit in ("training", "held_out", "registry"):
            with (
                self.subTest(failed_commit=failed_commit),
                tempfile.TemporaryDirectory() as temporary,
            ):
                root = Path(temporary)
                source_file = root / "heldout.jsonl"
                text = (
                    f"A unique held out record recovers after {failed_commit} commit interruption."
                )
                source_file.write_text(
                    json.dumps({"id": "partial-commit-group", "text": text}) + "\n",
                    encoding="utf-8",
                )
                training_path = root / "training.sqlite"
                held_out_path = root / "held-out.sqlite"
                registry_path = root / "registry.sqlite"
                with (
                    SQLiteDuplicateIndex(training_path) as training,
                    SQLiteDuplicateIndex(held_out_path) as held_out,
                    GroupAssignmentRegistry(registry_path) as registry,
                ):
                    processor = DatasetProcessor(
                        ProcessingConfig(min_characters=10),
                        IntegrationTokenizer(),
                        duplicate_index=training,
                        held_out_duplicate_index=held_out,
                        group_assignment_registry=registry,
                    )
                    commit_target = {
                        "training": training,
                        "held_out": held_out,
                        "registry": registry,
                    }[failed_commit]
                    commit_calls = [0]
                    original_commit = commit_target.commit_transaction

                    def interrupt_commit(
                        failed_commit=failed_commit,
                        original_commit=original_commit,
                        commit_calls=commit_calls,
                    ):
                        commit_calls[0] += 1
                        if failed_commit != "registry" or commit_calls[0] == 2:
                            raise OSError(f"interrupted {failed_commit} commit")
                        original_commit()

                    with patch.object(
                        commit_target,
                        "commit_transaction",
                        side_effect=interrupt_commit,
                    ):
                        with self.assertRaisesRegex(OSError, "interrupted"):
                            processor.process_jsonl(
                                source(
                                    f"fixture/partial-{failed_commit}",
                                    fixed_split=DatasetSplit.HELD_OUT,
                                    evaluation_only=True,
                                ),
                                source_file,
                                root / "processed",
                                version="v1",
                            )

                with (
                    SQLiteDuplicateIndex(training_path) as training,
                    SQLiteDuplicateIndex(held_out_path) as held_out,
                    GroupAssignmentRegistry(registry_path) as registry,
                ):
                    processor = DatasetProcessor(
                        ProcessingConfig(min_characters=10),
                        IntegrationTokenizer(),
                        duplicate_index=training,
                        held_out_duplicate_index=held_out,
                        group_assignment_registry=registry,
                    )
                    self.assertEqual(
                        processor.recover_publications(root / "processed"),
                        {"recovered": 1, "discarded": 0},
                    )
                    self.assertEqual(
                        processor.recover_publications(root / "processed"),
                        {"recovered": 0, "discarded": 0},
                    )
                    self.assertEqual(training.database_metrics()["records"], 0)
                    self.assertEqual(held_out.database_metrics()["records"], 1)
                    self.assertIsNone(training.group_assignment("partial-commit-group"))
                    self.assertIsNone(held_out.group_assignment("partial-commit-group"))
                    self.assertEqual(
                        registry.group_assignment("partial-commit-group"),
                        DatasetSplit.HELD_OUT.value,
                    )

    def test_crash_recovery_replays_held_out_only_into_its_separate_index(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            source_file = root / "heldout.jsonl"
            text = "A protected evaluation record remains in its isolated persistent index."
            source_file.write_text(
                json.dumps({"id": "heldout-recovery", "text": text}) + "\n",
                encoding="utf-8",
            )
            training_db = root / "training.sqlite"
            heldout_db = root / "evaluation.sqlite"
            registry_db = root / "processed" / ".group-assignment-registry.sqlite"
            with (
                SQLiteDuplicateIndex(training_db) as training_index,
                SQLiteDuplicateIndex(heldout_db) as heldout_index,
                GroupAssignmentRegistry(registry_db) as registry,
            ):
                processor = DatasetProcessor(
                    ProcessingConfig(min_characters=10),
                    IntegrationTokenizer(),
                    duplicate_index=training_index,
                    held_out_duplicate_index=heldout_index,
                    group_assignment_registry=registry,
                )
                with patch.object(
                    training_index,
                    "commit_transaction",
                    side_effect=SystemExit("crash between index commits"),
                ):
                    with self.assertRaises(SystemExit):
                        processor.process_jsonl(
                            source(
                                "fixture/heldout-recovery",
                                fixed_split=DatasetSplit.HELD_OUT,
                                evaluation_only=True,
                            ),
                            source_file,
                            root / "processed",
                            version="v1",
                        )
            with (
                SQLiteDuplicateIndex(training_db) as training_index,
                SQLiteDuplicateIndex(heldout_db) as heldout_index,
                GroupAssignmentRegistry(
                    root / "processed" / ".group-assignment-registry.sqlite"
                ) as registry,
            ):
                processor = DatasetProcessor(
                    ProcessingConfig(min_characters=10),
                    IntegrationTokenizer(),
                    duplicate_index=training_index,
                    held_out_duplicate_index=heldout_index,
                    group_assignment_registry=registry,
                )
                self.assertEqual(
                    processor.recover_publications(root / "processed"),
                    {"recovered": 1, "discarded": 0},
                )
                self.assertEqual(training_index.database_metrics()["records"], 0)
                self.assertEqual(heldout_index.database_metrics()["records"], 1)
                self.assertIsNone(training_index.group_assignment("heldout-recovery"))
                self.assertIsNone(heldout_index.group_assignment("heldout-recovery"))
                self.assertEqual(
                    registry.group_assignment("heldout-recovery"), DatasetSplit.HELD_OUT.value
                )
                audit = (
                    root / "processed" / "fixture__heldout-recovery" / ".evaluation-access.jsonl"
                )
                self.assertTrue(audit.is_file())
                audit_event = json.loads(audit.read_text(encoding="utf-8").splitlines()[0])
                self.assertEqual(audit_event["event"], "held_out_dedup_recovery")
                self.assertEqual(
                    heldout_index.check_and_add(
                        text,
                        split=DatasetSplit.HELD_OUT.value,
                        group_id="heldout-recovery",
                    ),
                    "exact_duplicate",
                )

    def test_held_out_records_never_enter_training_duplicate_index(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            source_file = root / "heldout.jsonl"
            text = (
                "A protected evaluation example must stay outside the training "
                "duplicate index and its ordinary analytics reader."
            )
            source_file.write_text(
                json.dumps({"id": "heldout-1", "text": text}) + "\n",
                encoding="utf-8",
            )
            training_db = root / "training.sqlite"
            heldout_db = root / "evaluation.sqlite"
            registry_db = root / "processed" / ".group-assignment-registry.sqlite"
            with (
                SQLiteDuplicateIndex(training_db) as training_index,
                SQLiteDuplicateIndex(heldout_db) as heldout_index,
                GroupAssignmentRegistry(registry_db) as registry,
            ):
                processor = DatasetProcessor(
                    ProcessingConfig(min_characters=10),
                    IntegrationTokenizer(),
                    duplicate_index=training_index,
                    held_out_duplicate_index=heldout_index,
                    group_assignment_registry=registry,
                )
                version = processor.process_jsonl(
                    source(
                        "fixture/protected",
                        fixed_split=DatasetSplit.HELD_OUT,
                        evaluation_only=True,
                    ),
                    source_file,
                    root / "processed",
                    version="v1",
                )
                self.assertEqual(training_index.database_metrics()["records"], 0)
                self.assertEqual(heldout_index.database_metrics()["records"], 1)
                self.assertIsNone(training_index.group_assignment("heldout-1"))
                self.assertIsNone(heldout_index.group_assignment("heldout-1"))
                self.assertEqual(
                    registry.group_assignment("heldout-1"), DatasetSplit.HELD_OUT.value
                )
                self.assertEqual(
                    heldout_index.check_and_add(
                        text, split=DatasetSplit.HELD_OUT.value, group_id="heldout-1"
                    ),
                    "exact_duplicate",
                )
                original_open = Path.open

                def guarded_open(path, *args, **kwargs):
                    if path.name == "final_held_out.jsonl":
                        raise AssertionError("General analytics attempted to read held-out content")
                    return original_open(path, *args, **kwargs)

                with patch.object(Path, "open", guarded_open):
                    analytics = read_analytics(version)
                self.assertEqual(analytics.processing_status, "complete")

                training_file = root / "training.jsonl"
                training_text = (
                    "A private training record remains only in its training content index "
                    "and never enters the held out benchmark index."
                )
                training_file.write_text(
                    json.dumps({"id": "training-1", "text": training_text}) + "\n",
                    encoding="utf-8",
                )
                training_version = processor.process_jsonl(
                    source("fixture/training", fixed_split=DatasetSplit.TRAIN),
                    training_file,
                    root / "processed",
                    version="v1",
                )
                self.assertEqual(training_index.database_metrics()["records"], 1)
                self.assertEqual(heldout_index.database_metrics()["records"], 1)
                self.assertIsNone(training_index.group_assignment("training-1"))
                self.assertIsNone(heldout_index.group_assignment("training-1"))
                self.assertEqual(registry.group_assignment("training-1"), DatasetSplit.TRAIN.value)
                self.assertEqual(
                    training_index.check_and_add(training_text, split="training"),
                    "exact_duplicate",
                )
                self.assertEqual(heldout_index.database_metrics()["records"], 1)
                self.assertTrue((training_version / "dataset-manifest.json").is_file())

            with SQLiteDuplicateIndex(training_db) as shared_index:
                with self.assertRaises(ValueError):
                    DatasetProcessor(
                        ProcessingConfig(min_characters=10),
                        IntegrationTokenizer(),
                        duplicate_index=shared_index,
                        held_out_duplicate_index=shared_index,
                    )
            with (
                SQLiteDuplicateIndex(training_db) as training_index,
                SQLiteDuplicateIndex(training_db) as heldout_index,
            ):
                with self.assertRaises(ValueError):
                    DatasetProcessor(
                        ProcessingConfig(min_characters=10),
                        IntegrationTokenizer(),
                        duplicate_index=training_index,
                        held_out_duplicate_index=heldout_index,
                    )


class HeldOutIsolationTests(unittest.TestCase):
    def _write_evaluation_version(self, root, payload):
        version = root / "version-verified"
        version.mkdir(mode=0o700)
        held_out = version / "final_held_out.jsonl"
        held_out.write_bytes(payload)
        if os.name != "nt":
            held_out.chmod(0o600)
        manifest = {
            "status": "complete",
            "files": {
                held_out.name: {
                    "sha256": hashlib.sha256(payload).hexdigest(),
                    "size_bytes": len(payload),
                }
            },
        }
        (version / "dataset-manifest.json").write_text(json.dumps(manifest), encoding="utf-8")
        return version, held_out

    def test_evaluation_uses_verified_snapshot_after_same_length_source_replacement(self):
        from contextlib import contextmanager

        from ipad_llm.pipeline import read_final_held_out_for_evaluation

        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            original = b'{"id":"old","split":"final_held_out"}\n'
            replacement = b'{"id":"new","split":"final_held_out"}\n'
            self.assertEqual(len(original), len(replacement))
            version, held_out = self._write_evaluation_version(root, original)
            make_snapshot = pipeline_module.verified_snapshot

            @contextmanager
            def snapshot_then_replace(
                path, expected_sha256, expected_size, *, require_private_source=False
            ):
                with make_snapshot(
                    path,
                    expected_sha256,
                    expected_size,
                    require_private_source=require_private_source,
                ) as snapshot:
                    held_out.write_bytes(replacement)
                    yield snapshot

            with patch("ipad_llm.pipeline.verified_snapshot", side_effect=snapshot_then_replace):
                records = list(
                    read_final_held_out_for_evaluation(
                        version,
                        evaluation_run_id="snapshot-test-1",
                        acknowledge_isolation=True,
                    )
                )
            self.assertEqual(records[0]["id"], "old")
            self.assertEqual(held_out.read_bytes(), replacement)

    def test_evaluation_reader_validates_every_row_before_yielding_it(self):
        from ipad_llm.pipeline import read_final_held_out_for_evaluation

        invalid_rows = [
            b'{"id":"bad","split":"training"}\n',
            b'{"id":"bad","split":"training_validation"}\n',
            b'{"id":"bad","split":"development"}\n',
            b"[]\n",
            b"{invalid json\n",
        ]
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            version, _ = self._write_evaluation_version(
                root, b'{"id":"good","split":"final_held_out"}\n'
            )
            accepted = list(
                read_final_held_out_for_evaluation(
                    version,
                    evaluation_run_id="row-validation-good",
                    acknowledge_isolation=True,
                )
            )
            self.assertEqual(accepted, [{"id": "good", "split": "final_held_out"}])

            held_out = version / "final_held_out.jsonl"
            for index, invalid in enumerate(invalid_rows):
                with self.subTest(invalid=invalid):
                    payload = b'{"id":"good","split":"final_held_out"}\n' + invalid
                    held_out.write_bytes(payload)
                    if os.name != "nt":
                        held_out.chmod(0o600)
                    manifest = {
                        "status": "complete",
                        "files": {
                            held_out.name: {
                                "sha256": hashlib.sha256(payload).hexdigest(),
                                "size_bytes": len(payload),
                            }
                        },
                    }
                    (version / "dataset-manifest.json").write_text(
                        json.dumps(manifest), encoding="utf-8"
                    )
                    iterator = read_final_held_out_for_evaluation(
                        version,
                        evaluation_run_id=f"row-validation-{index}",
                        acknowledge_isolation=True,
                    )
                    self.assertEqual(next(iterator), {"id": "good", "split": "final_held_out"})
                    with self.assertRaises(DatasetError):
                        next(iterator)
                    iterator.close()

    def test_early_evaluation_iterator_close_cleans_up_snapshot(self):
        from ipad_llm.pipeline import read_final_held_out_for_evaluation

        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            payload = b'{"id":"first","split":"final_held_out"}\n'
            version, _ = self._write_evaluation_version(root, payload)
            real_temporary_directory = tempfile.TemporaryDirectory
            directories = []

            def track_directory(*args, **kwargs):
                directory = real_temporary_directory(*args, **kwargs)
                directories.append(Path(directory.name))
                return directory

            with patch(
                "ipad_llm.snapshots.tempfile.TemporaryDirectory",
                side_effect=track_directory,
            ):
                iterator = read_final_held_out_for_evaluation(
                    version,
                    evaluation_run_id="snapshot-cleanup-1",
                    acknowledge_isolation=True,
                )
                self.assertEqual(next(iterator)["id"], "first")
                iterator.close()
            self.assertEqual(len(directories), 1)
            self.assertFalse(directories[0].exists())

    @unittest.skipIf(os.name == "nt", "POSIX permission bits are not Windows ACLs")
    def test_evaluation_rejects_permissive_version_directory(self):
        from ipad_llm.pipeline import read_final_held_out_for_evaluation

        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            version, _ = self._write_evaluation_version(
                root, b'{"id":"held","split":"final_held_out"}\n'
            )
            version.chmod(0o755)
            with self.assertRaisesRegex(DatasetError, "private"):
                list(
                    read_final_held_out_for_evaluation(
                        version,
                        evaluation_run_id="unsafe-directory",
                        acknowledge_isolation=True,
                    )
                )

    @unittest.skipIf(os.name == "nt", "POSIX permission bits are not Windows ACLs")
    def test_evaluation_rejects_permissive_held_out_source_file(self):
        from ipad_llm.pipeline import read_final_held_out_for_evaluation

        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            version, held_out = self._write_evaluation_version(
                root, b'{"id":"held","split":"final_held_out"}\n'
            )
            held_out.chmod(0o644)
            with self.assertRaisesRegex(DatasetError, "private"):
                list(
                    read_final_held_out_for_evaluation(
                        version,
                        evaluation_run_id="unsafe-source-mode",
                        acknowledge_isolation=True,
                    )
                )

    @unittest.skipIf(os.name == "nt", "POSIX symlink path test")
    def test_evaluation_rejects_symlinked_parent_component(self):
        from ipad_llm.pipeline import read_final_held_out_for_evaluation

        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            target_parent = root / "actual"
            target_parent.mkdir(mode=0o700)
            version, _ = self._write_evaluation_version(
                target_parent, b'{"id":"held","split":"final_held_out"}\n'
            )
            linked_parent = root / "linked"
            try:
                linked_parent.symlink_to(target_parent, target_is_directory=True)
            except (OSError, NotImplementedError) as error:
                self.skipTest(f"Directory symlink creation is unavailable: {error}")
            with self.assertRaisesRegex(DatasetError, "symlink|symbolic"):
                list(
                    read_final_held_out_for_evaluation(
                        linked_parent / version.name,
                        evaluation_run_id="symlink-parent",
                        acknowledge_isolation=True,
                    )
                )

    @unittest.skipIf(os.name == "nt", "POSIX permission inspection test")
    def test_evaluation_fails_closed_when_permission_inspection_fails(self):
        from ipad_llm.pipeline import read_final_held_out_for_evaluation

        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            version, _ = self._write_evaluation_version(
                root, b'{"id":"held","split":"final_held_out"}\n'
            )
            with patch(
                "ipad_llm.snapshots.os.lstat",
                side_effect=PermissionError("synthetic permission inspection failure"),
            ):
                with self.assertRaises(DatasetError):
                    list(
                        read_final_held_out_for_evaluation(
                            version,
                            evaluation_run_id="permission-inspection-failure",
                            acknowledge_isolation=True,
                        )
                    )

    def test_evaluation_reads_are_audited_and_training_rejects_symlinks(self):
        import os

        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            source_file = root / "heldout.jsonl"
            source_file.write_text(
                json.dumps(
                    {
                        "id": "heldout-1",
                        "text": (
                            "A protected benchmark record contains enough distinct words "
                            "for testing."
                        ),
                    }
                )
                + "\n",
                encoding="utf-8",
            )
            values = {
                field: getattr(source("fixture/heldout"), field)
                for field in source("fixture/heldout").__dataclass_fields__
            }
            from ipad_llm.datasets import DatasetSplit

            values["fixed_split"] = DatasetSplit.HELD_OUT
            values["evaluation_only"] = True
            approved = SourceSpec(**values)
            processor = DatasetProcessor(
                ProcessingConfig(min_characters=10), IntegrationTokenizer()
            )
            version = processor.process_jsonl(
                approved, source_file, root / "processed", version="v1"
            )
            heldout_path = version / "final_held_out.jsonl"
            if os.name != "nt":
                self.assertEqual(heldout_path.stat().st_mode & 0o777, 0o600)
            list(
                __import__(
                    "ipad_llm.pipeline", fromlist=["read_final_held_out_for_evaluation"]
                ).read_final_held_out_for_evaluation(
                    version, evaluation_run_id="audit-test-001", acknowledge_isolation=True
                )
            )
            audit = version.parent / ".evaluation-access.jsonl"
            self.assertTrue(audit.is_file())
            event = json.loads(audit.read_text(encoding="utf-8").splitlines()[0])
            self.assertEqual(event["evaluation_run_id"], "audit-test-001")
            self.assertEqual(event["event"], "final_held_out_read")
            heldout_path.write_text(
                heldout_path.read_text(encoding="utf-8").replace("protected", "tampered!"),
                encoding="utf-8",
            )
            with self.assertRaises(DatasetError):
                list(
                    __import__(
                        "ipad_llm.pipeline", fromlist=["read_final_held_out_for_evaluation"]
                    ).read_final_held_out_for_evaluation(
                        version,
                        evaluation_run_id="audit-test-002",
                        acknowledge_isolation=True,
                    )
                )
            train_path = version / "training.jsonl"
            train_path.unlink()
            try:
                train_path.symlink_to(heldout_path)
            except (OSError, NotImplementedError):
                self.skipTest("Symbolic links are unavailable on this platform")
            from ipad_llm.pipeline import read_training_split

            with self.assertRaises(ValueError):
                list(read_training_split(version, "training"))


if __name__ == "__main__":
    unittest.main()
