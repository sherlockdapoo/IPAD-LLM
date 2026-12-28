import hashlib
import json
import os
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from ipad_llm.adapters import DatasetAdapterRegistry, MessagesJSONLAdapter, TextJSONLAdapter
from ipad_llm.analytics import read_analytics
from ipad_llm.curriculum import (
    CurriculumPlan,
    CurriculumStage,
    normalise_sampling_weights,
    sample_records,
)
from ipad_llm.datasets import (
    CorpusRecord,
    DatasetError,
    DatasetPolicyError,
    DatasetSplit,
    ProcessingConfig,
    ProcessingStatus,
    SourceSpec,
    SplitConfig,
    assign_split,
    iter_jsonl,
    normalise_record_text,
)
from ipad_llm.pipeline import (
    DatasetProcessor,
    ProtectedEvaluationError,
    read_final_held_out_for_evaluation,
    read_training_split,
)
from ipad_llm.quality import (
    DuplicateIndex,
    GroupAssignmentRegistry,
    SQLiteDuplicateIndex,
    assess_quality,
)


class FakeTokenizer:
    revision = "byte-bpe-v1"
    vocab_size = 8192

    def encode(self, text):
        return [sum(token.encode("utf-8")) % 8192 for token in text.split()]


def approved_source():
    return SourceSpec(
        source_id="example/source",
        publisher="Example",
        source_url="https://example.invalid/dataset",
        revision="a" * 40,
        subset="default",
        license_id="Apache-2.0",
        license_url="https://www.apache.org/licenses/LICENSE-2.0",
        provenance="Synthetic test fixture",
        category="general_language",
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


class DatasetPrimitiveTests(unittest.TestCase):
    def test_metadata_is_allowlisted_and_sensitive_values_are_not_copied(self):
        record = CorpusRecord.from_mapping(
            {
                "id": "record-1",
                "text": "A harmless explanatory record with sufficient text.",
                "language": "en",
                "license_id": "Apache-2.0",
                "email": "private@example.com",
                "api_key": "secret-token-value",
                "messages": [{"role": "user", "content": "private conversation metadata"}],
                "arbitrary_source_payload": {"private": "value"},
            },
            source_id="example/source",
            category="general_language",
        )
        self.assertEqual(record.metadata, {"language": "en", "license_id": "Apache-2.0"})

    def test_message_records_normalise_with_roles(self):
        text = normalise_record_text(
            {
                "messages": [
                    {"role": "user", "content": "Explain this clearly."},
                    {"role": "assistant", "content": "Here is a detailed explanation."},
                ]
            }
        )
        self.assertEqual(
            text,
            "user: Explain this clearly.\nassistant: Here is a detailed explanation.",
        )

    def test_split_config_requires_sum_one(self):
        with self.assertRaises(DatasetError):
            SplitConfig(
                training=0.8,
                training_validation=0.1,
                development_benchmarks=0.1,
                final_held_out=0.1,
            )

    def test_split_config_rejects_non_finite_proportions(self):
        with self.assertRaises(DatasetError):
            SplitConfig(
                training=float("nan"),
                training_validation=0.0,
                development_benchmarks=0.0,
                final_held_out=1.0,
            )

    def test_group_split_is_deterministic(self):
        config = SplitConfig(0.25, 0.25, 0.25, 0.25, seed=7)
        self.assertEqual(
            assign_split("conversation-1", config),
            assign_split("conversation-1", config),
        )
        splits = {assign_split(f"group-{index}", config) for index in range(1000)}
        self.assertEqual(splits, set(DatasetSplit))

    def test_evaluation_only_source_cannot_be_assigned_to_training(self):
        source = approved_source()
        values = {field: getattr(source, field) for field in source.__dataclass_fields__}
        values["evaluation_only"] = True
        values["fixed_split"] = DatasetSplit.TRAIN
        with self.assertRaises(DatasetPolicyError):
            SourceSpec(**values).validate()
        values["fixed_split"] = DatasetSplit.DEVELOPMENT
        SourceSpec(**values).validate()
        values["fixed_split"] = DatasetSplit.HELD_OUT
        values["evaluation_only"] = False
        with self.assertRaises(DatasetPolicyError):
            SourceSpec(**values).validate()
        values["evaluation_only"] = True
        SourceSpec(**values).validate()

    def test_source_requires_explicit_approval(self):
        source = approved_source()
        values = {field: getattr(source, field) for field in source.__dataclass_fields__}
        values["approval_status"] = ProcessingStatus.PENDING_REVIEW
        with self.assertRaises(DatasetPolicyError):
            SourceSpec(**values).validate()

    def test_source_rejects_unknown_commercial_rights(self):
        source = approved_source()
        values = {field: getattr(source, field) for field in source.__dataclass_fields__}
        values["commercial_use"] = None
        with self.assertRaises(DatasetPolicyError):
            SourceSpec(**values).validate()

    def test_source_rejects_non_boolean_commercial_metadata(self):
        source = approved_source()
        values = {field: getattr(source, field) for field in source.__dataclass_fields__}
        values["commercial_use"] = "yes"
        with self.assertRaises(DatasetPolicyError):
            SourceSpec(**values).validate()

    def test_source_rejects_path_traversal_identifier(self):
        source = approved_source()
        values = {field: getattr(source, field) for field in source.__dataclass_fields__}
        values["source_id"] = "../outside"
        with self.assertRaises(DatasetError):
            SourceSpec(**values).validate()

    def test_adapter_registry_exposes_explicit_streaming_adapters(self):
        registry = DatasetAdapterRegistry()
        self.assertEqual(
            set(registry.names()),
            {TextJSONLAdapter.name, MessagesJSONLAdapter.name},
        )
        with self.assertRaises(DatasetError):
            registry.get("unknown-dataset-format")

    def test_messages_adapter_normalises_role_and_content_aliases(self):
        with tempfile.TemporaryDirectory() as temporary:
            path = Path(temporary) / "messages.jsonl"
            path.write_text(
                json.dumps(
                    {
                        "id": "conversation-1",
                        "messages": [
                            {"from": "user", "value": "Question"},
                            {"role": "assistant", "content": "Answer"},
                        ],
                    }
                )
                + "\n",
                encoding="utf-8",
            )
            rows = list(MessagesJSONLAdapter().iter_records(path))
            self.assertEqual(rows[0]["messages"][0], {"role": "user", "content": "Question"})

    def test_jsonl_rejects_corrupt_rows(self):
        with tempfile.TemporaryDirectory() as temporary:
            path = Path(temporary) / "bad.jsonl"
            path.write_text('{"id":"one","text":"valid"}\nnot-json\n', encoding="utf-8")
            with self.assertRaisesRegex(DatasetError, "line 2"):
                list(iter_jsonl(path))

    def test_duplicate_index_detects_conflicting_split_assignments(self):
        index = DuplicateIndex()
        text = "A sufficiently long example with distinct information for testing."
        self.assertIsNone(index.check_and_add(text, split=DatasetSplit.TRAIN.value))
        self.assertEqual(
            index.check_and_add(text, split=DatasetSplit.HELD_OUT.value),
            "conflicting_split_duplicate",
        )

    def test_group_id_cannot_be_assigned_to_conflicting_splits(self):
        index = DuplicateIndex()
        self.assertIsNone(
            index.check_and_add(
                "Distinct first record with enough unique words for screening.",
                split=DatasetSplit.TRAIN.value,
                group_id="shared-conversation",
            )
        )
        self.assertEqual(
            index.check_and_add(
                "A completely different second record with enough unique words.",
                split=DatasetSplit.HELD_OUT.value,
                group_id="shared-conversation",
            ),
            "conflicting_group_split_assignment",
        )

    def test_duplicate_index_transaction_rolls_back(self):
        index = DuplicateIndex()
        text = "A sufficiently long example with distinct information for testing."
        index.begin_transaction()
        self.assertIsNone(index.check_and_add(text))
        index.rollback_transaction()
        self.assertIsNone(index.check_and_add(text))

    def test_duplicate_index_detects_exact_duplicates(self):
        index = DuplicateIndex()
        text = "A sufficiently long example with distinct information for testing."
        self.assertIsNone(index.check_and_add(text))
        self.assertEqual(index.check_and_add(text), "exact_duplicate")

    def test_sqlite_duplicate_index_persists_across_instances(self):
        with tempfile.TemporaryDirectory() as temporary:
            database = Path(temporary) / "dedup.sqlite"
            text = "A sufficiently long example with distinct information for testing."
            with SQLiteDuplicateIndex(database) as index:
                self.assertIsNone(index.check_and_add(text))
            with SQLiteDuplicateIndex(database) as reopened:
                self.assertEqual(reopened.check_and_add(text), "exact_duplicate")

    def test_sqlite_group_split_conflict_is_detected(self):
        with tempfile.TemporaryDirectory() as temporary:
            database = Path(temporary) / "groups.sqlite"
            with SQLiteDuplicateIndex(database) as index:
                self.assertIsNone(
                    index.check_and_add(
                        "First unrelated record with enough distinct content.",
                        split=DatasetSplit.TRAIN.value,
                        group_id="conversation-shared",
                    )
                )
                self.assertEqual(
                    index.check_and_add(
                        "Second unrelated record with entirely different content.",
                        split=DatasetSplit.HELD_OUT.value,
                        group_id="conversation-shared",
                    ),
                    "conflicting_group_split_assignment",
                )

    def test_sqlite_transaction_rolls_back_and_split_conflicts_are_detected(self):
        with tempfile.TemporaryDirectory() as temporary:
            database = Path(temporary) / "transaction.sqlite"
            text = "A sufficiently long example with distinct information for testing."
            with SQLiteDuplicateIndex(database) as index:
                index.begin_transaction()
                self.assertIsNone(index.check_and_add(text, split=DatasetSplit.TRAIN.value))
                index.rollback_transaction()
                self.assertIsNone(index.check_and_add(text, split=DatasetSplit.HELD_OUT.value))
                self.assertEqual(
                    index.check_and_add(text, split=DatasetSplit.TRAIN.value),
                    "conflicting_split_duplicate",
                )

    def test_quality_flags_potential_personal_data(self):
        config = ProcessingConfig()
        record = CorpusRecord(
            "pii",
            "Contact user@example.com for more information about the account.",
            "general_language",
            "example/source",
        )
        result = assess_quality(record, config)
        self.assertFalse(result.accepted)
        self.assertIn("potential_personal_email", result.reasons)


class DatasetPipelineTests(unittest.TestCase):
    def setUp(self):
        self.config = ProcessingConfig(
            max_sequence_length=16,
            split=SplitConfig(0.25, 0.25, 0.25, 0.25, seed=19),
            min_characters=20,
        )
        self.processor = DatasetProcessor(self.config, FakeTokenizer())

    def write_source(self, path, *, count=80, duplicate=False):
        rows = []
        for index in range(count):
            rows.append(
                {
                    "id": f"record-{index}",
                    "group_id": f"group-{index}",
                    "category": "general_language",
                    "text": (
                        f"Record number {index} describes a distinct educational subject "
                        f"with several useful facts and a unique identifier code {index * 37}."
                    ),
                }
            )
        if duplicate:
            rows.append({**rows[0], "id": "duplicate-record", "group_id": "duplicate-group"})
        path.write_text("".join(json.dumps(row) + "\n" for row in rows), encoding="utf-8")

    def test_pipeline_publishes_manifest_and_all_four_splits(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            source_file = root / "source.jsonl"
            self.write_source(source_file)
            version = self.processor.process_jsonl(
                approved_source(), source_file, root / "processed", version="v1"
            )
            manifest = json.loads((version / "dataset-manifest.json").read_text())
            self.assertEqual(manifest["status"], "complete")
            self.assertEqual(manifest["statistics"]["source_records"], 80)
            self.assertEqual(manifest["statistics"]["accepted_records"], 80)
            self.assertEqual(
                set(manifest["statistics"]["records_by_split"]),
                {split.value for split in DatasetSplit},
            )
            training_records = list(read_training_split(version, DatasetSplit.TRAIN))
            self.assertEqual(
                len({record["record_id"] for record in training_records}),
                manifest["statistics"]["records_by_split"][DatasetSplit.TRAIN.value],
            )
            with self.assertRaises(ProtectedEvaluationError):
                list(read_training_split(version, DatasetSplit.HELD_OUT))
            with self.assertRaises(ProtectedEvaluationError):
                list(read_training_split(version, DatasetSplit.HELD_OUT.value))
            held_out = list(
                read_final_held_out_for_evaluation(
                    version, evaluation_run_id="eval-001", acknowledge_isolation=True
                )
            )
            self.assertEqual(
                len({record["record_id"] for record in held_out}),
                manifest["statistics"]["records_by_split"][DatasetSplit.HELD_OUT.value],
            )

    def test_group_identity_cannot_cross_fixed_splits_across_sources(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            training_source_file = root / "training-source.jsonl"
            held_out_source_file = root / "held-out-source.jsonl"
            shared_group = "conversation-shared-across-sources"
            training_source_file.write_text(
                json.dumps(
                    {
                        "id": "training-record",
                        "group_id": shared_group,
                        "category": "general_language",
                        "text": "A training conversation with distinct content and enough words.",
                    }
                )
                + "\n",
                encoding="utf-8",
            )
            held_out_source_file.write_text(
                json.dumps(
                    {
                        "id": "held-out-record",
                        "group_id": shared_group,
                        "category": "general_language",
                        "text": "A separate held out conversation with entirely different wording.",
                    }
                )
                + "\n",
                encoding="utf-8",
            )

            training_values = {
                field: getattr(approved_source(), field)
                for field in approved_source().__dataclass_fields__
            }
            training_values["source_id"] = "example/training-source"
            training_values["fixed_split"] = DatasetSplit.TRAIN
            training_source = SourceSpec(**training_values)

            held_out_values = {
                field: getattr(approved_source(), field)
                for field in approved_source().__dataclass_fields__
            }
            held_out_values["source_id"] = "example/held-out-source"
            held_out_values["fixed_split"] = DatasetSplit.HELD_OUT
            held_out_values["evaluation_only"] = True
            held_out_source = SourceSpec(**held_out_values)

            self.processor.process_jsonl(
                training_source, training_source_file, root / "processed", version="v1"
            )
            held_out_version = self.processor.process_jsonl(
                held_out_source, held_out_source_file, root / "processed", version="v1"
            )

            manifest = json.loads((held_out_version / "dataset-manifest.json").read_text())
            self.assertEqual(manifest["statistics"]["accepted_records"], 0)
            self.assertEqual(manifest["statistics"]["rejected_records"], 1)
            self.assertEqual(
                manifest["statistics"]["rejections_by_reason"],
                {"conflicting_group_split_assignment": 1},
            )

    def test_group_split_assignments_persist_across_sqlite_processor_restart(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            training_file = root / "training.jsonl"
            held_out_file = root / "held-out.jsonl"
            shared_group = "persistent-shared-conversation-group"
            training_file.write_text(
                json.dumps(
                    {
                        "id": "persistent-training-record",
                        "group_id": shared_group,
                        "category": "general_language",
                        "text": "Training source contains distinct and sufficiently long content.",
                    }
                )
                + "\n",
                encoding="utf-8",
            )
            held_out_file.write_text(
                json.dumps(
                    {
                        "id": "persistent-held-out-record",
                        "group_id": shared_group,
                        "category": "general_language",
                        "text": "Held out source contains different and sufficiently long content.",
                    }
                )
                + "\n",
                encoding="utf-8",
            )
            training_values = {
                field: getattr(approved_source(), field)
                for field in approved_source().__dataclass_fields__
            }
            training_values.update(
                source_id="example/persistent-training", fixed_split=DatasetSplit.TRAIN
            )
            held_out_values = {
                field: getattr(approved_source(), field)
                for field in approved_source().__dataclass_fields__
            }
            held_out_values.update(
                source_id="example/persistent-held-out",
                fixed_split=DatasetSplit.HELD_OUT,
                evaluation_only=True,
            )
            training_db = root / "training-index.sqlite"
            held_out_db = root / "held-out-index.sqlite"
            with (
                SQLiteDuplicateIndex(training_db) as training_index,
                SQLiteDuplicateIndex(held_out_db) as held_out_index,
            ):
                processor = DatasetProcessor(
                    self.config,
                    FakeTokenizer(),
                    duplicate_index=training_index,
                    held_out_duplicate_index=held_out_index,
                )
                processor.process_jsonl(
                    SourceSpec(**training_values), training_file, root / "processed", version="v1"
                )

            with (
                SQLiteDuplicateIndex(training_db) as training_index,
                SQLiteDuplicateIndex(held_out_db) as held_out_index,
            ):
                processor = DatasetProcessor(
                    self.config,
                    FakeTokenizer(),
                    duplicate_index=training_index,
                    held_out_duplicate_index=held_out_index,
                )
                held_out_version = processor.process_jsonl(
                    SourceSpec(**held_out_values),
                    held_out_file,
                    root / "processed",
                    version="v1",
                )

            manifest = json.loads((held_out_version / "dataset-manifest.json").read_text())
            self.assertEqual(manifest["statistics"]["accepted_records"], 0)
            self.assertEqual(
                manifest["statistics"]["rejections_by_reason"],
                {"conflicting_group_split_assignment": 1},
            )

    def test_fixed_source_split_prevents_benchmark_records_entering_training(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            source_file = root / "source.jsonl"
            self.write_source(source_file, count=12)
            values = {
                field: getattr(approved_source(), field)
                for field in approved_source().__dataclass_fields__
            }
            values["fixed_split"] = DatasetSplit.HELD_OUT
            values["evaluation_only"] = True
            held_out_source = SourceSpec(**values)
            version = self.processor.process_jsonl(
                held_out_source, source_file, root / "processed", version="v1"
            )
            manifest = json.loads((version / "dataset-manifest.json").read_text())
            self.assertEqual(
                manifest["statistics"]["records_by_split"],
                {DatasetSplit.HELD_OUT.value: 12},
            )
            self.assertEqual(list(read_training_split(version, DatasetSplit.TRAIN)), [])

    def test_duplicate_records_are_rejected_and_audited(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            source_file = root / "source.jsonl"
            self.write_source(source_file, count=20, duplicate=True)
            source_values = {
                field: getattr(approved_source(), field)
                for field in approved_source().__dataclass_fields__
            }
            source_values["fixed_split"] = DatasetSplit.TRAIN
            version = self.processor.process_jsonl(
                SourceSpec(**source_values), source_file, root / "processed", version="v1"
            )
            manifest = json.loads((version / "dataset-manifest.json").read_text())
            self.assertEqual(manifest["statistics"]["duplicate_records"], 1)
            self.assertIn("exact_duplicate", (version / "rejected.jsonl").read_text())

    def test_existing_version_is_never_overwritten(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            source_file = root / "source.jsonl"
            self.write_source(source_file, count=10)
            first = self.processor.process_jsonl(
                approved_source(), source_file, root / "processed", version="v1"
            )
            before = (first / "dataset-manifest.json").read_bytes()
            with self.assertRaises(FileExistsError):
                self.processor.process_jsonl(
                    approved_source(), source_file, root / "processed", version="v1"
                )
            self.assertEqual((first / "dataset-manifest.json").read_bytes(), before)

    def test_corrupt_source_never_publishes_partial_version(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            source_file = root / "source.jsonl"
            source_file.write_text('{"id":"ok","text":"A valid long enough record here"}\n{bad\n')
            with self.assertRaises(DatasetError):
                self.processor.process_jsonl(
                    approved_source(), source_file, root / "processed", version="v1"
                )
            parent = root / "processed" / "example__source"
            self.assertFalse((parent / "v1").exists())
            self.assertEqual(list(parent.glob("*.processing.lock")), [])

    def test_analytics_rejects_unlisted_artifacts_and_symlinks(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            source_file = root / "source.jsonl"
            self.write_source(source_file, count=8)
            version = self.processor.process_jsonl(
                approved_source(), source_file, root / "processed", version="v1"
            )
            extra = version / "unexpected.txt"
            extra.write_text("not in the manifest", encoding="utf-8")
            with self.assertRaises(DatasetError):
                read_analytics(version)
            extra.unlink()
            external = root / "external.txt"
            external.write_text("external", encoding="utf-8")
            link = version / "unexpected-link.jsonl"
            link.symlink_to(external)
            with self.assertRaises(DatasetError):
                read_analytics(version)

    def test_tokenizer_revision_mismatch_is_rejected(self):
        class IncompatibleTokenizer(FakeTokenizer):
            revision = "other-revision"

        with self.assertRaises(DatasetError):
            DatasetProcessor(self.config, IncompatibleTokenizer())

    def test_invalid_token_ids_are_rejected(self):
        class InvalidTokenizer(FakeTokenizer):
            def encode(self, text):
                return [self.vocab_size]

        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            source_file = root / "source.jsonl"
            self.write_source(source_file, count=1)
            processor = DatasetProcessor(self.config, InvalidTokenizer())
            version = processor.process_jsonl(
                approved_source(), source_file, root / "processed", version="v1"
            )
            manifest = json.loads((version / "dataset-manifest.json").read_text())
            self.assertEqual(manifest["statistics"]["accepted_records"], 0)
            self.assertEqual(manifest["statistics"]["rejections_by_reason"]["invalid_token_ids"], 1)

    def test_path_traversal_version_is_rejected(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            source_file = root / "source.jsonl"
            self.write_source(source_file, count=1)
            with self.assertRaises(DatasetError):
                self.processor.process_jsonl(
                    approved_source(), source_file, root / "processed", version=".."
                )
            self.assertFalse((root / "processed").exists())

    def test_analytics_verifies_artifact_hashes(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            source_file = root / "source.jsonl"
            self.write_source(source_file, count=12)
            version = self.processor.process_jsonl(
                approved_source(), source_file, root / "processed", version="v1"
            )
            analytics = read_analytics(version)
            self.assertEqual(analytics.source_records, 12)
            self.assertGreater(analytics.storage_bytes, 0)
            train_file = version / f"{DatasetSplit.TRAIN.value}.jsonl"
            train_file.write_text(train_file.read_text() + "{}\n")
            with self.assertRaises(DatasetError):
                read_analytics(version)

    def test_held_out_access_requires_explicit_evaluation_context(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            source_file = root / "source.jsonl"
            self.write_source(source_file, count=10)
            version = self.processor.process_jsonl(
                approved_source(), source_file, root / "processed", version="v1"
            )
            with self.assertRaises(ProtectedEvaluationError):
                list(
                    read_final_held_out_for_evaluation(
                        version, evaluation_run_id="", acknowledge_isolation=True
                    )
                )
            with self.assertRaises(ProtectedEvaluationError):
                list(
                    read_final_held_out_for_evaluation(
                        version, evaluation_run_id="eval", acknowledge_isolation=False
                    )
                )

    def test_training_reader_rejects_artifact_hash_mismatch(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            source_file = root / "source.jsonl"
            self.write_source(source_file, count=12)
            version = self.processor.process_jsonl(
                approved_source(), source_file, root / "processed", version="v1"
            )

            training_file = version / "training.jsonl"
            training_file.write_text(
                training_file.read_text(encoding="utf-8") + "{}\n",
                encoding="utf-8",
            )

            with self.assertRaises(DatasetError):
                list(read_training_split(version, DatasetSplit.TRAIN))

    def test_training_reader_rejects_records_from_another_split(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            source_file = root / "source.jsonl"
            self.write_source(source_file, count=12)
            version = self.processor.process_jsonl(
                approved_source(), source_file, root / "processed", version="v1"
            )

            training_file = version / "training.jsonl"
            record = {
                "record_id": "injected-held-out-record",
                "split": DatasetSplit.HELD_OUT.value,
            }
            payload = json.dumps(record) + "\n"
            training_file.write_text(payload, encoding="utf-8")

            manifest_path = version / "dataset-manifest.json"
            manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
            manifest["files"]["training.jsonl"]["sha256"] = hashlib.sha256(
                payload.encode("utf-8")
            ).hexdigest()
            manifest["files"]["training.jsonl"]["size_bytes"] = len(payload.encode("utf-8"))
            manifest_path.write_text(json.dumps(manifest), encoding="utf-8")

            with self.assertRaises(DatasetError):
                list(read_training_split(version, DatasetSplit.TRAIN))

    def test_training_reader_rejects_missing_manifest(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            source_file = root / "source.jsonl"
            self.write_source(source_file, count=12)
            version = self.processor.process_jsonl(
                approved_source(), source_file, root / "processed", version="v1"
            )

            (version / "dataset-manifest.json").unlink()

            with self.assertRaises(DatasetError):
                list(read_training_split(version, DatasetSplit.TRAIN))


class CurriculumTests(unittest.TestCase):
    def test_curriculum_stages_are_configurable(self):
        plan = CurriculumPlan(
            "experiment-a",
            (
                CurriculumStage("foundation", ("general_language", "knowledge"), 1.0),
                CurriculumStage("reasoning", ("reasoning", "math"), 0.4),
            ),
        )
        self.assertEqual(len(plan.to_dict()["stages"]), 2)

    def test_sampling_weights_normalise(self):
        result = normalise_sampling_weights({"conversation": 2, "science": 1})
        self.assertAlmostEqual(result["conversation"], 2 / 3)
        self.assertAlmostEqual(sum(result.values()), 1.0)

    def test_zero_sampling_weights_are_rejected(self):
        with self.assertRaises(DatasetError):
            normalise_sampling_weights({"conversation": 0, "science": 0})


class CurriculumSamplingTests(unittest.TestCase):
    def test_curriculum_sampling_is_reproducible_and_obeys_token_budget(self):
        records = [
            {"category": "general", "token_count": 5, "id": str(index)} for index in range(10)
        ] + [{"category": "math", "token_count": 5, "id": f"m{index}"} for index in range(10)]
        first = sample_records(records, weights={"general": 1, "math": 1}, token_budget=30, seed=9)
        second = sample_records(records, weights={"general": 1, "math": 1}, token_budget=30, seed=9)
        self.assertEqual(first, second)
        self.assertLessEqual(sum(record["token_count"] for record in first), 30)


class CurriculumStreamingTests(unittest.TestCase):
    def test_streaming_generator_sampling_is_reproducible_and_budget_bounded(self):
        def records():
            for index in range(5000):
                yield {"category": "general", "token_count": 1, "id": f"g-{index}"}
                yield {"category": "math", "token_count": 2, "id": f"m-{index}"}
                yield {"category": "ignored", "token_count": 1, "id": f"x-{index}"}
                yield {"category": "general", "token_count": 0, "id": f"z-{index}"}

        first = sample_records(
            records(), weights={"general": 1, "math": 1}, token_budget=20, seed=41
        )
        second = sample_records(
            records(), weights={"general": 1, "math": 1}, token_budget=20, seed=41
        )
        self.assertEqual(first, second)
        self.assertLessEqual(sum(item["token_count"] for item in first), 20)
        self.assertTrue(all(item["category"] in {"general", "math"} for item in first))
        self.assertTrue(all(item["token_count"] > 0 for item in first))


class DuplicateCandidateConfigurationTests(unittest.TestCase):
    def test_processing_config_applies_candidate_limit_to_default_indexes(self):
        config = ProcessingConfig(max_duplicate_candidates_per_band=17)
        processor = DatasetProcessor(config, FakeTokenizer())
        self.assertEqual(processor.duplicates.candidate_limit, 17)
        self.assertEqual(processor.held_out_duplicates.candidate_limit, 17)

    def test_injected_index_limit_must_match_processing_config(self):
        with tempfile.TemporaryDirectory() as temporary:
            with SQLiteDuplicateIndex(
                Path(temporary) / "dedup.sqlite", max_candidate_checks=10
            ) as index:
                with self.assertRaisesRegex(DatasetError, "must match ProcessingConfig"):
                    DatasetProcessor(
                        ProcessingConfig(max_duplicate_candidates_per_band=11),
                        FakeTokenizer(),
                        duplicate_index=index,
                    )

    def test_candidate_limit_must_be_positive(self):
        with self.assertRaises(DatasetError):
            ProcessingConfig(max_duplicate_candidates_per_band=0)


class GroupAssignmentRegistryTests(unittest.TestCase):
    def test_registry_rejects_symlink_database_and_parent(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            target = root / "target.sqlite"
            target.touch()
            link = root / "linked.sqlite"
            parent_link = root / "linked-parent"
            try:
                link.symlink_to(target)
                parent_link.symlink_to(root, target_is_directory=True)
            except (OSError, NotImplementedError):
                self.skipTest("Symlink creation is unavailable")
            with self.assertRaises(ValueError):
                GroupAssignmentRegistry(link)
            with self.assertRaises(ValueError):
                GroupAssignmentRegistry(parent_link / "registry.sqlite")

    @unittest.skipIf(os.name == "nt", "POSIX mode bits are not Windows ACLs")
    def test_registry_rejects_existing_non_private_directory(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary) / "open-directory"
            root.mkdir(mode=0o755)
            root.chmod(0o755)
            with self.assertRaises(ValueError):
                GroupAssignmentRegistry(root / "registry.sqlite")

    @unittest.skipUnless(os.name == "nt", "Windows ACL behavior is Windows-specific")
    def test_windows_private_directory_acl_is_applied_and_verified(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary) / "registry-dir"
            root.mkdir()
            with patch("ipad_llm.quality.secure_private_path") as secure:
                with GroupAssignmentRegistry(root / "registry.sqlite"):
                    pass
            secure.assert_any_call(root, directory=True)

    def test_migration_imports_assignments_added_after_an_empty_migration(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            with (
                SQLiteDuplicateIndex(root / "training.sqlite") as training,
                GroupAssignmentRegistry(root / "registry.sqlite") as registry,
            ):
                self.assertEqual(registry.migrate_from_indexes(training), 0)
                training.register_group_assignment("late-legacy-group", "training")
                self.assertEqual(registry.migrate_from_indexes(training), 1)
                self.assertEqual(registry.group_assignment("late-legacy-group"), "training")
                self.assertEqual(registry.migrate_from_indexes(training), 0)

    def test_interrupted_migration_rolls_back_and_can_be_retried(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            with (
                SQLiteDuplicateIndex(root / "training.sqlite") as training,
                GroupAssignmentRegistry(root / "registry.sqlite") as registry,
            ):
                training.register_group_assignment("retry-group", "training")
                original = registry._register_hash

                def fail_once(group_hash, split):
                    original(group_hash, split)
                    raise RuntimeError("simulated interruption")

                with patch.object(registry, "_register_hash", side_effect=fail_once):
                    with self.assertRaises(RuntimeError):
                        registry.migrate_from_indexes(training)
                self.assertIsNone(registry.group_assignment("retry-group"))
                self.assertEqual(registry.migrate_from_indexes(training), 1)

    def test_failed_nested_migration_rolls_back_only_its_savepoint(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            database = root / "registry.sqlite"
            with (
                GroupAssignmentRegistry(database) as registry,
                SQLiteDuplicateIndex(root / "legacy.sqlite") as legacy,
            ):
                new_group, conflicting_group = sorted(
                    ("nested-new-group", "nested-conflicting-group"),
                    key=lambda value: hashlib.sha256(value.encode()).hexdigest(),
                )
                registry.register_group_assignment(conflicting_group, "final_held_out")
                legacy.begin_transaction()
                legacy.register_group_assignment(new_group, "training")
                legacy.register_group_assignment(conflicting_group, "training")

                registry.begin_transaction()
                registry.register_group_assignment("outer-before-migration", "training")
                with self.assertRaisesRegex(ValueError, "different split"):
                    registry.migrate_from_indexes(legacy)

                self.assertTrue(registry._transaction_active)
                self.assertIsNone(registry.group_assignment(new_group))
                registry.register_group_assignment("outer-after-migration-error", "training")
                registry.commit_transaction()

                self.assertEqual(registry.group_assignment("outer-before-migration"), "training")
                self.assertEqual(
                    registry.group_assignment("outer-after-migration-error"), "training"
                )
                self.assertIsNone(registry.group_assignment(new_group))
                self.assertEqual(registry.group_assignment(conflicting_group), "final_held_out")
                legacy.commit_transaction()

    def test_successful_nested_migration_waits_for_outer_commit(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            database = root / "registry.sqlite"
            with (
                GroupAssignmentRegistry(database) as registry,
                GroupAssignmentRegistry(database) as observer,
                SQLiteDuplicateIndex(root / "legacy.sqlite") as legacy,
            ):
                legacy.begin_transaction()
                legacy.register_group_assignment("nested-success-group", "training")

                registry.begin_transaction()
                registry.register_group_assignment("outer-success-write", "training")
                self.assertEqual(registry.migrate_from_indexes(legacy), 1)
                self.assertTrue(registry._transaction_active)
                self.assertEqual(registry.group_assignment("nested-success-group"), "training")
                self.assertIsNone(observer.group_assignment("nested-success-group"))

                registry.commit_transaction()
                self.assertEqual(observer.group_assignment("nested-success-group"), "training")
                self.assertEqual(observer.group_assignment("outer-success-write"), "training")
                legacy.commit_transaction()

    def test_previous_default_registry_is_preserved_and_imported(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            previous = root / ".group-assignment-registry.sqlite"
            with GroupAssignmentRegistry(previous) as legacy:
                legacy.register_group_assignment("previous-registry-group", "training")
            with GroupAssignmentRegistry(root / "private" / "registry.sqlite") as current:
                self.assertEqual(current.migrate_from_legacy_registry(previous), 1)
                self.assertEqual(current.migrate_from_legacy_registry(previous), 0)
                self.assertEqual(current.group_assignment("previous-registry-group"), "training")
            with GroupAssignmentRegistry(previous) as legacy:
                self.assertEqual(legacy.group_assignment("previous-registry-group"), "training")

    def test_migration_waits_for_concurrent_legacy_writer_and_imports_commit(self):
        from concurrent.futures import ThreadPoolExecutor
        from threading import Event
        from time import sleep

        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            database = root / "training.sqlite"
            registry_database = root / "registry.sqlite"
            with SQLiteDuplicateIndex(database) as writer:
                writer.begin_transaction()
                writer.register_group_assignment("concurrent-legacy-group", "training")
                started = Event()

                def migrate():
                    with (
                        SQLiteDuplicateIndex(database) as reader,
                        GroupAssignmentRegistry(registry_database) as registry,
                    ):
                        started.set()
                        return registry.migrate_from_indexes(reader)

                with ThreadPoolExecutor(max_workers=1) as executor:
                    future = executor.submit(migrate)
                    self.assertTrue(started.wait(timeout=5))
                    sleep(0.1)
                    self.assertFalse(future.done())
                    writer.commit_transaction()
                    self.assertEqual(future.result(timeout=10), 1)
            with GroupAssignmentRegistry(registry_database) as registry:
                self.assertEqual(registry.group_assignment("concurrent-legacy-group"), "training")

    def test_legacy_migration_is_idempotent_and_keeps_source_assignments(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            with (
                SQLiteDuplicateIndex(root / "training.sqlite") as training,
                SQLiteDuplicateIndex(root / "held-out.sqlite") as held_out,
                GroupAssignmentRegistry(root / "registry.sqlite") as registry,
            ):
                training.register_group_assignment("legacy-training", "training")
                held_out.register_group_assignment("legacy-held-out", "final_held_out")
                self.assertEqual(registry.migrate_from_indexes(training, held_out), 2)
                self.assertEqual(registry.migrate_from_indexes(training, held_out), 0)
                self.assertEqual(registry.group_assignment("legacy-training"), "training")
                self.assertEqual(registry.group_assignment("legacy-held-out"), "final_held_out")
                self.assertEqual(training.group_assignment("legacy-training"), "training")
                self.assertEqual(held_out.group_assignment("legacy-held-out"), "final_held_out")

    def test_registry_persists_hashed_assignments_and_rejects_conflicts(self):
        with tempfile.TemporaryDirectory() as temporary:
            database = Path(temporary) / "assignments.sqlite"
            group_id = "registry-private-group"
            with GroupAssignmentRegistry(database) as registry:
                registry.register_group_assignment(group_id, DatasetSplit.TRAIN.value)
                registry.register_group_assignment(group_id, DatasetSplit.TRAIN.value)
                with self.assertRaises(ValueError):
                    registry.register_group_assignment(group_id, DatasetSplit.HELD_OUT.value)
                row = registry._connection.execute(
                    "SELECT group_hash, split FROM group_assignments"
                ).fetchone()
                self.assertEqual(row, (hashlib.sha256(group_id.encode()).hexdigest(), "training"))
                self.assertNotIn(group_id, row[0])
            with GroupAssignmentRegistry(database) as reopened:
                self.assertEqual(reopened.group_assignment(group_id), DatasetSplit.TRAIN.value)

    def test_two_connections_serialize_concurrent_conflicting_assignments(self):
        from concurrent.futures import ThreadPoolExecutor
        from threading import Barrier

        with tempfile.TemporaryDirectory() as temporary:
            database = Path(temporary) / "concurrent-assignments.sqlite"
            barrier = Barrier(2)

            def assign(split):
                with GroupAssignmentRegistry(database) as registry:
                    barrier.wait(timeout=5)
                    try:
                        registry.register_group_assignment("concurrent-group", split)
                        return "assigned"
                    except ValueError:
                        return "conflict"

            with ThreadPoolExecutor(max_workers=2) as executor:
                outcomes = list(
                    executor.map(
                        assign,
                        (DatasetSplit.TRAIN.value, DatasetSplit.HELD_OUT.value),
                    )
                )
            with GroupAssignmentRegistry(database) as registry:
                self.assertCountEqual(outcomes, ["assigned", "conflict"])
                self.assertIn(
                    registry.group_assignment("concurrent-group"),
                    (DatasetSplit.TRAIN.value, DatasetSplit.HELD_OUT.value),
                )

    def test_legacy_migration_is_atomic_and_preserves_source_indexes_on_conflict(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            with (
                SQLiteDuplicateIndex(root / "training.sqlite") as training,
                SQLiteDuplicateIndex(root / "held-out.sqlite") as held_out,
                GroupAssignmentRegistry(root / "registry.sqlite") as registry,
            ):
                training.register_group_assignment("legacy-conflict", "training")
                held_out.register_group_assignment("legacy-conflict", "final_held_out")
                with self.assertRaises(ValueError):
                    registry.migrate_from_indexes(training, held_out)
                self.assertIsNone(registry.group_assignment("legacy-conflict"))
                self.assertEqual(training.group_assignment("legacy-conflict"), "training")
                self.assertEqual(held_out.group_assignment("legacy-conflict"), "final_held_out")


if __name__ == "__main__":
    unittest.main()
