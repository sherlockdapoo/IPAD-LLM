import hashlib
import json
import tempfile
import unittest
from pathlib import Path

from ipad_llm.corpus_audit import audit_corpus
from ipad_llm.datasets import DatasetError


class FakeTokenizer:
    revision = "test-tokenizer-v1"

    def encode(
        self,
        text: str,
        add_bos: bool = False,
        add_eos: bool = False,
    ) -> list[int]:
        result = [ord(char) for char in text]
        if add_bos:
            result.insert(0, 1)
        if add_eos:
            result.append(2)
        return result


class CorpusAuditTests(unittest.TestCase):
    def _fixture(self, root: Path, *, approval: str = "approved"):
        data = root / "train.jsonl"
        rows = [
            {"id": "a", "text": "alpha beta", "group_id": "g1"},
            {"id": "b", "text": "alpha beta", "group_id": "g2"},
            {"id": "c", "text": "gamma delta", "group_id": "g3"},
        ]
        data.write_text("".join(json.dumps(row) + "\n" for row in rows), encoding="utf-8")
        manifest = {
            "format_version": 1,
            "approval_status": approval,
            "commercial_training": True,
            "approval_evidence": "docs/approved-source-review.md#source-a",
            "tokenizer_revision": "test-tokenizer-v1",
            "serialization_revision": "record-text-v1",
            "add_bos": True,
            "add_eos": True,
            "files": [
                {
                    "path": "train.jsonl",
                    "sha256": hashlib.sha256(data.read_bytes()).hexdigest(),
                    "source_id": "test/source",
                    "subset": "train",
                    "split": "training",
                    "language_verified": True,
                    "rights_status": "approved",
                    "source_approved": True,
                }
            ],
        }
        manifest_path = root / "manifest.json"
        manifest_path.write_text(json.dumps(manifest), encoding="utf-8")
        return manifest_path, data

    def test_counts_unique_text_and_serialization_tokens(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            manifest, _ = self._fixture(root)
            report = audit_corpus(manifest, root, FakeTokenizer())
            train = report["splits"]["training"]
            self.assertEqual(train["raw_records"], 3)
            self.assertEqual(train["unique_records"], 2)
            self.assertEqual(train["duplicate_records"], 1)
            expected_tokens = len("alpha beta") + 2 + len("gamma delta") + 2
            self.assertEqual(train["serialized_tokens"], expected_tokens)
            self.assertEqual(report["training_tokens"], train["serialized_tokens"])

    def test_rejects_unapproved_manifest(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            manifest, _ = self._fixture(root, approval="pending_review")
            with self.assertRaises(DatasetError):
                audit_corpus(manifest, root, FakeTokenizer())

    def test_rejects_file_hash_mismatch(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            manifest, data = self._fixture(root)
            data.write_text('{"id":"changed","text":"tampered"}\n', encoding="utf-8")
            with self.assertRaises(DatasetError):
                audit_corpus(manifest, root, FakeTokenizer())

    def test_rejects_tokenizer_revision_mismatch(self):
        class WrongTokenizer(FakeTokenizer):
            revision = "wrong"

        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            manifest, _ = self._fixture(root)
            with self.assertRaises(DatasetError):
                audit_corpus(manifest, root, WrongTokenizer())


if __name__ == "__main__":
    unittest.main()
