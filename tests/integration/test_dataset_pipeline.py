import json
import tempfile
import unittest
from pathlib import Path

from ipad_llm.datasets import (
    ProcessingConfig,
    ProcessingStatus,
    SourceSpec,
    SplitConfig,
)
from ipad_llm.pipeline import DatasetProcessor
from ipad_llm.quality import SQLiteDuplicateIndex


class IntegrationTokenizer:
    revision = "byte-bpe-v1"
    vocab_size = 8192

    def encode(self, text):
        return [index % 8192 for index, _ in enumerate(text.split(), start=2)]


def source(source_id):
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
        approval_status=ProcessingStatus.APPROVED,
        commercial_use=True,
        attribution_required=True,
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
                    source("fixture/first"), first_file, root / "processed", version="v1"
                )
                second = processor.process_jsonl(
                    source("fixture/second"), second_file, root / "processed", version="v1"
                )
                first_manifest = json.loads((first / "dataset-manifest.json").read_text())
                second_manifest = json.loads((second / "dataset-manifest.json").read_text())
                self.assertEqual(first_manifest["statistics"]["accepted_records"], 1)
                self.assertEqual(second_manifest["statistics"]["duplicate_records"], 1)
                self.assertEqual(second_manifest["statistics"]["accepted_records"], 0)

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


if __name__ == "__main__":
    unittest.main()
