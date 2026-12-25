import hashlib
import json
import os
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from ipad_llm.baseline import (
    BaselineIntegrityError,
    create_baseline_bundle,
    restore_baseline_bundle,
    tokenizer_fingerprint,
)
from ipad_llm.config import ModelConfig
from ipad_llm.model import IPADLanguageModel
from ipad_llm.tokenizer import ByteBPETokenizer


class BaselineBundleTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        alphabet = "".join(chr(value) for value in range(32, 127))
        corpus = [
            f"{left}{right} {right}{left} {left}{right}" for left in alphabet for right in alphabet
        ]
        corpus.extend(
            f"{alphabet[index:]} {alphabet[:index]} {alphabet[index:]}"
            for index in range(len(alphabet))
        )
        cls.tokenizer = ByteBPETokenizer.train_from_iterator(corpus)

    def make_model(self):
        config = ModelConfig(
            vocab_size=8192,
            num_layers=1,
            hidden_size=8,
            num_attention_heads=2,
            intermediate_size=16,
            max_context_length=16,
            tokenizer_revision=self.tokenizer.revision,
        )
        return IPADLanguageModel(config, seed=42)

    def create(self, path):
        return create_baseline_bundle(
            self.make_model(),
            self.tokenizer,
            path,
            initialisation_seed=42,
            model_version="phase-2",
        )

    def test_bundle_uses_atomic_directory_promotion(self):
        with tempfile.TemporaryDirectory() as temporary:
            destination = Path(temporary) / "baseline"
            real_rename = os.rename
            with patch("ipad_llm.baseline.os.rename", wraps=real_rename) as rename:
                path = self.create(destination)
            rename.assert_called_once()
            self.assertTrue((path / "baseline-manifest.json").is_file())
            self.assertEqual(list(Path(temporary).glob(".baseline.tmp-*")), [])

    def test_fingerprint_is_stable(self):
        first = tokenizer_fingerprint(self.tokenizer)
        second = tokenizer_fingerprint(self.tokenizer)
        self.assertEqual(first, second)

    def test_fingerprint_detects_changed_token_to_id_mapping(self):
        original = tokenizer_fingerprint(self.tokenizer)
        vocabulary = self.tokenizer._tokenizer.get_vocab(with_added_tokens=True)
        first, second = sorted(vocabulary)[:2]
        swapped = dict(vocabulary)
        swapped[first], swapped[second] = swapped[second], swapped[first]
        encoded = json.dumps(
            sorted(swapped.items(), key=lambda item: (item[0], item[1])),
            ensure_ascii=False,
            separators=(",", ":"),
        ).encode()
        self.assertNotEqual(original, hashlib.sha256(encoded).hexdigest())

    def test_exact_baseline_restoration(self):
        with tempfile.TemporaryDirectory() as temporary:
            path = self.create(Path(temporary) / "baseline")
            restored, tokenizer, manifest = restore_baseline_bundle(path)
            expected = self.make_model()
            for key, value in expected.state_dict().items():
                actual = restored.state_dict()[key]
                self.assertTrue((actual == value).all().item())
            self.assertEqual(
                tokenizer_fingerprint(tokenizer),
                tokenizer_fingerprint(self.tokenizer),
            )
            self.assertEqual(manifest["initialisation_seed"], 42)

    def test_corrupted_model_weights_rejected(self):
        with tempfile.TemporaryDirectory() as temporary:
            path = self.create(Path(temporary) / "baseline")
            weights = path / "model.pt"
            weights.write_bytes(weights.read_bytes() + b"corruption")
            with self.assertRaises(BaselineIntegrityError):
                restore_baseline_bundle(path)

    def test_corrupted_tokenizer_file_rejected(self):
        with tempfile.TemporaryDirectory() as temporary:
            path = self.create(Path(temporary) / "baseline")
            tokenizer_file = path / "tokenizer" / "tokenizer.json"
            tokenizer_file.write_text("{}", encoding="utf-8")
            with self.assertRaises(BaselineIntegrityError):
                restore_baseline_bundle(path)

    def test_missing_bundle_file_rejected(self):
        with tempfile.TemporaryDirectory() as temporary:
            path = self.create(Path(temporary) / "baseline")
            (path / "config.json").unlink()
            with self.assertRaises(BaselineIntegrityError):
                restore_baseline_bundle(path)

    def test_incomplete_manifest_rejected(self):
        with tempfile.TemporaryDirectory() as temporary:
            path = self.create(Path(temporary) / "baseline")
            manifest_path = path / "baseline-manifest.json"
            manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
            manifest["files"].pop("model.pt")
            manifest_path.write_text(json.dumps(manifest), encoding="utf-8")
            with self.assertRaises(BaselineIntegrityError):
                restore_baseline_bundle(path)

    def test_baseline_cannot_be_overwritten_and_remains_unchanged(self):
        with tempfile.TemporaryDirectory() as temporary:
            path = self.create(Path(temporary) / "baseline")
            before = (path / "baseline-manifest.json").read_bytes()
            with self.assertRaises(FileExistsError):
                self.create(path)
            self.assertEqual(
                (path / "baseline-manifest.json").read_bytes(),
                before,
            )

    def test_interrupted_staging_write_is_cleaned_without_promotion(self):
        with tempfile.TemporaryDirectory() as temporary:
            destination = Path(temporary) / "interrupted"
            with patch(
                "ipad_llm.baseline._write_manifest",
                side_effect=OSError("simulated interruption"),
            ):
                with self.assertRaises(OSError):
                    self.create(destination)
            self.assertFalse(destination.exists())
            self.assertEqual(
                list(Path(temporary).glob(".interrupted.tmp-*")),
                [],
            )

    def test_failed_staging_preserves_previous_valid_baseline(self):
        with tempfile.TemporaryDirectory() as temporary:
            path = self.create(Path(temporary) / "baseline")
            before = (path / "model.pt").read_bytes()
            with patch(
                "ipad_llm.baseline._write_manifest",
                side_effect=OSError("interrupted"),
            ):
                with self.assertRaises(OSError):
                    self.create(Path(temporary) / "staging-attempt")
            self.assertEqual((path / "model.pt").read_bytes(), before)
            restore_baseline_bundle(path)

    def test_missing_manifest_rejected(self):
        with tempfile.TemporaryDirectory() as temporary:
            path = self.create(Path(temporary) / "baseline")
            (path / "baseline-manifest.json").unlink()
            with self.assertRaises(BaselineIntegrityError):
                restore_baseline_bundle(path)


if __name__ == "__main__":
    unittest.main()
