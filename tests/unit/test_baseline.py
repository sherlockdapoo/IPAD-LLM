import hashlib
import json
import tempfile
import threading
import unittest
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path
from unittest.mock import patch

from ipad_llm.baseline import (
    MANIFEST_NAME,
    BaselineIntegrityError,
    _promote,
    create_model_bundle,
    create_phase2_baseline_bundle,
    restore_model_bundle,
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
        return create_model_bundle(
            self.make_model(),
            self.tokenizer,
            path,
            initialisation_seed=42,
            model_version="test-model",
            artifact_origin="newly-initialised",
            artifact_source="synthetic-test-fixture",
        )

    def manifest(self, path):
        file = path / MANIFEST_NAME
        return file, json.loads(file.read_text(encoding="utf-8"))

    def test_miniature_model_is_generic_not_official(self):
        with tempfile.TemporaryDirectory() as temporary:
            path = self.create(Path(temporary) / "model")
            _, data = self.manifest(path)
            self.assertEqual(data["bundle_type"], "ipad-llm-model-bundle")
            self.assertFalse(data["architecture_identity"]["official_phase2"])
            self.assertEqual(data["provenance"]["artifact_origin"], "newly-initialised")

    def test_miniature_model_cannot_receive_official_identity(self):
        with tempfile.TemporaryDirectory() as temporary:
            with self.assertRaises(BaselineIntegrityError):
                create_phase2_baseline_bundle(
                    self.make_model(),
                    self.tokenizer,
                    Path(temporary) / "baseline",
                    initialisation_seed=42,
                    model_version="phase-2",
                    artifact_source="synthetic-test-fixture",
                    provenance_verified=True,
                    seed_verified=True,
                    historical_authenticity_established=True,
                )

    def test_official_identity_requires_verified_historical_provenance(self):
        with tempfile.TemporaryDirectory() as temporary:
            with self.assertRaises(BaselineIntegrityError):
                create_phase2_baseline_bundle(
                    IPADLanguageModel(
                        ModelConfig(tokenizer_revision=self.tokenizer.revision), seed=42
                    ),
                    self.tokenizer,
                    Path(temporary) / "baseline",
                    initialisation_seed=42,
                    model_version="phase-2",
                    artifact_source="synthetic-test-fixture",
                    provenance_verified=False,
                    seed_verified=False,
                    historical_authenticity_established=False,
                )

    def test_tokenizer_fingerprint_is_stable_and_mapping_sensitive(self):
        original = tokenizer_fingerprint(self.tokenizer)
        self.assertEqual(original, tokenizer_fingerprint(self.tokenizer))
        vocab = self.tokenizer._tokenizer.get_vocab(with_added_tokens=True)
        first, second = sorted(vocab)[:2]
        swapped = dict(vocab)
        swapped[first], swapped[second] = swapped[second], swapped[first]
        canonical = json.dumps(
            sorted(swapped.items(), key=lambda pair: (pair[0], pair[1])),
            ensure_ascii=False,
            sort_keys=True,
            separators=(",", ":"),
        ).encode("utf-8")
        self.assertNotEqual(original, hashlib.sha256(canonical).hexdigest())

    def test_exact_generic_bundle_restoration(self):
        with tempfile.TemporaryDirectory() as temporary:
            path = self.create(Path(temporary) / "model")
            restored, tokenizer, manifest = restore_model_bundle(path)
            expected = self.make_model()
            for key, value in expected.state_dict().items():
                self.assertTrue((restored.state_dict()[key] == value).all().item())
            self.assertEqual(
                tokenizer_fingerprint(tokenizer), tokenizer_fingerprint(self.tokenizer)
            )
            self.assertEqual(manifest["provenance"]["initialisation_seed"], 42)

    def test_corrupt_and_missing_files_are_rejected(self):
        with tempfile.TemporaryDirectory() as temporary:
            path = self.create(Path(temporary) / "model")
            weights = path / "model.pt"
            weights.write_bytes(weights.read_bytes() + b"corrupt")
            with self.assertRaises(BaselineIntegrityError):
                restore_model_bundle(path)
        with tempfile.TemporaryDirectory() as temporary:
            path = self.create(Path(temporary) / "model")
            (path / "config.json").unlink()
            with self.assertRaises(BaselineIntegrityError):
                restore_model_bundle(path)

    def test_unexpected_files_are_rejected(self):
        with tempfile.TemporaryDirectory() as temporary:
            path = self.create(Path(temporary) / "model")
            (path / "extra.txt").write_text("unexpected", encoding="utf-8")
            with self.assertRaises(BaselineIntegrityError):
                restore_model_bundle(path)

    def test_malformed_json_roots_are_rejected(self):
        for raw in ("[]", "null", '"string"', "42", "{"):
            with self.subTest(raw=raw), tempfile.TemporaryDirectory() as temporary:
                path = self.create(Path(temporary) / "model")
                (path / MANIFEST_NAME).write_text(raw, encoding="utf-8")
                with self.assertRaises(BaselineIntegrityError):
                    restore_model_bundle(path)

    def test_invalid_manifest_field_types_are_rejected(self):
        mutations = [
            ("format_version", True),
            ("bundle_type", []),
            ("model_version", None),
            ("dependency_versions", []),
            ("provenance", []),
            ("architecture_identity", None),
            ("tokenizer_metadata", []),
            ("tokenizer_fingerprint", 123),
            ("files", []),
        ]
        for key, replacement in mutations:
            with self.subTest(key=key), tempfile.TemporaryDirectory() as temporary:
                path = self.create(Path(temporary) / "model")
                manifest_path, data = self.manifest(path)
                data[key] = replacement
                manifest_path.write_text(json.dumps(data), encoding="utf-8")
                with self.assertRaises(BaselineIntegrityError):
                    restore_model_bundle(path)

    def test_invalid_provenance_types_are_rejected(self):
        for key, replacement in (
            ("initialisation_seed", True),
            ("provenance_verified", 1),
            ("seed_verified", "yes"),
            ("historical_authenticity_established", "yes"),
        ):
            with self.subTest(key=key), tempfile.TemporaryDirectory() as temporary:
                path = self.create(Path(temporary) / "model")
                manifest_path, data = self.manifest(path)
                data["provenance"][key] = replacement
                manifest_path.write_text(json.dumps(data), encoding="utf-8")
                with self.assertRaises(BaselineIntegrityError):
                    restore_model_bundle(path)

    def test_malformed_file_records_are_rejected(self):
        records = [
            {"sha256": "bad", "size_bytes": 1},
            {"sha256": "a" * 64, "size_bytes": True},
            {"sha256": 123, "size_bytes": 1},
            [],
        ]
        for record in records:
            with self.subTest(record=record), tempfile.TemporaryDirectory() as temporary:
                path = self.create(Path(temporary) / "model")
                manifest_path, data = self.manifest(path)
                data["files"]["model.pt"] = record
                manifest_path.write_text(json.dumps(data), encoding="utf-8")
                with self.assertRaises(BaselineIntegrityError):
                    restore_model_bundle(path)

    def test_tokenizer_metadata_mismatch_is_rejected(self):
        with tempfile.TemporaryDirectory() as temporary:
            path = self.create(Path(temporary) / "model")
            metadata = path / "tokenizer" / "tokenizer_config.json"
            value = json.loads(metadata.read_text(encoding="utf-8"))
            value["revision"] = "forged"
            metadata.write_text(json.dumps(value), encoding="utf-8")
            manifest_path, data = self.manifest(path)
            data["files"]["tokenizer/tokenizer_config.json"] = {
                "sha256": hashlib.sha256(metadata.read_bytes()).hexdigest(),
                "size_bytes": metadata.stat().st_size,
            }
            manifest_path.write_text(json.dumps(data), encoding="utf-8")
            with self.assertRaises(BaselineIntegrityError):
                restore_model_bundle(path)

    def test_existing_bundle_cannot_be_overwritten(self):
        with tempfile.TemporaryDirectory() as temporary:
            path = self.create(Path(temporary) / "model")
            before = (path / MANIFEST_NAME).read_bytes()
            with self.assertRaises(FileExistsError):
                self.create(path)
            self.assertEqual((path / MANIFEST_NAME).read_bytes(), before)

    def test_interrupted_staging_write_never_promotes(self):
        with tempfile.TemporaryDirectory() as temporary:
            destination = Path(temporary) / "interrupted"
            with patch("ipad_llm.baseline._verify", side_effect=OSError("interrupted")):
                with self.assertRaises(OSError):
                    self.create(destination)
            self.assertFalse(destination.exists())
            self.assertEqual(list(Path(temporary).glob(".interrupted.staging-*")), [])

    def test_destination_conflict_during_promotion_is_preserved(self):
        with tempfile.TemporaryDirectory() as temporary:
            destination = Path(temporary) / "race"

            def conflict(_source, target):
                target.mkdir()
                (target / "owner-file").write_text("external owner", encoding="utf-8")
                raise FileExistsError("destination created by another writer")

            with patch("ipad_llm.baseline._promote", side_effect=conflict):
                with self.assertRaises(FileExistsError):
                    self.create(destination)
            self.assertEqual(
                (destination / "owner-file").read_text(encoding="utf-8"), "external owner"
            )
            self.assertEqual(list(Path(temporary).glob(".race.staging-*")), [])

    def test_atomic_promotion_rejects_existing_destination_without_replacing_it(self):
        with tempfile.TemporaryDirectory() as temporary:
            root = Path(temporary)
            staging = root / "staging"
            destination = root / "destination"
            staging.mkdir()
            (staging / "staged").write_text("staged", encoding="utf-8")
            destination.mkdir()
            (destination / "owner-file").write_text("original", encoding="utf-8")
            with self.assertRaises(FileExistsError):
                _promote(staging, destination)
            self.assertTrue((staging / "staged").is_file())
            self.assertEqual((destination / "owner-file").read_text(encoding="utf-8"), "original")

    def test_concurrent_creators_cannot_overwrite(self):
        with tempfile.TemporaryDirectory() as temporary:
            destination = Path(temporary) / "shared"
            barrier = threading.Barrier(2)

            def attempt():
                barrier.wait()
                try:
                    self.create(destination)
                    return "created"
                except (BaselineIntegrityError, FileExistsError):
                    return "rejected"

            with ThreadPoolExecutor(max_workers=2) as pool:
                results = list(pool.map(lambda _: attempt(), range(2)))
            self.assertEqual(results.count("created"), 1)
            self.assertEqual(results.count("rejected"), 1)
            restore_model_bundle(destination)

    def test_stale_lock_fails_closed_without_stealing(self):
        with tempfile.TemporaryDirectory() as temporary:
            destination = Path(temporary) / "locked"
            lock = Path(temporary) / ".locked.bundle.lock"
            lock.write_text(
                json.dumps(
                    {
                        "token": "stale",
                        "pid": 99999999,
                        "host": "unknown",
                        "created_unix": 1,
                    }
                ),
                encoding="utf-8",
            )
            before = lock.read_bytes()
            with self.assertRaises(BaselineIntegrityError):
                self.create(destination)
            self.assertEqual(lock.read_bytes(), before)
            self.assertFalse(destination.exists())

    def test_failed_new_bundle_preserves_existing_valid_bundle(self):
        with tempfile.TemporaryDirectory() as temporary:
            valid = self.create(Path(temporary) / "valid")
            before = (valid / "model.pt").read_bytes()
            with patch("ipad_llm.baseline._promote", side_effect=OSError("failed")):
                with self.assertRaises(OSError):
                    self.create(Path(temporary) / "failed")
            self.assertEqual((valid / "model.pt").read_bytes(), before)
            restore_model_bundle(valid)


if __name__ == "__main__":
    unittest.main()
