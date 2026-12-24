import json
import tempfile
import unittest
from pathlib import Path

from ipad_llm.tokenizer import (
    DEFAULT_TOKENIZER_REVISION,
    SPECIAL_TOKENS,
    ByteBPETokenizer,
)


class ByteBPETokenizerTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        # Broad synthetic text provides enough distinct byte-level pairs for
        # the fixed-size vocabulary without downloading any external data.
        alphabet = "".join(chr(value) for value in range(32, 127))
        corpus = [
            f"{alphabet[index:]} {alphabet[:index]} {alphabet[index:]}"
            for index in range(len(alphabet))
        ]
        corpus.extend(
            f"{left}{right} {right}{left} {left}{right}" for left in alphabet for right in alphabet
        )
        cls.tokenizer = ByteBPETokenizer.train_from_iterator(corpus)

    def test_vocabulary_has_exactly_8192_entries(self) -> None:
        self.assertEqual(self.tokenizer.vocab_size, 8192)

    def test_all_seven_special_tokens_exist(self) -> None:
        self.assertEqual(len(SPECIAL_TOKENS), 7)
        for token in SPECIAL_TOKENS:
            self.assertIsNotNone(self.tokenizer.token_id(token))

    def test_complete_byte_alphabet_is_preserved(self) -> None:
        self.assertEqual(self.tokenizer.byte_alphabet_size, 256)

    def test_byte_level_encoding_round_trips_unicode(self) -> None:
        text = "Hello, 世界 — café 🌍"
        ids = self.tokenizer.encode(text)
        self.assertTrue(ids)
        self.assertEqual(self.tokenizer.decode(ids), text)

    def test_special_tokens_are_encoded_as_single_ids(self) -> None:
        for token in SPECIAL_TOKENS:
            self.assertEqual(len(self.tokenizer.encode(token)), 1)

    def test_save_and_load_preserves_revision_and_vocabulary(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            self.tokenizer.save(directory)
            loaded = ByteBPETokenizer.from_pretrained(
                directory,
                expected_revision=DEFAULT_TOKENIZER_REVISION,
            )
            self.assertEqual(loaded.vocab_size, 8192)
            self.assertEqual(loaded.revision, DEFAULT_TOKENIZER_REVISION)
            text = "Tokenizer compatibility ✓"
            self.assertEqual(loaded.decode(loaded.encode(text)), text)

    def test_byte_fallback_mismatch_fails_explicitly(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            self.tokenizer.save(directory)
            tokenizer_path = Path(directory) / "tokenizer.json"
            payload = json.loads(tokenizer_path.read_text(encoding="utf-8"))
            payload["model"]["byte_fallback"] = False
            tokenizer_path.write_text(json.dumps(payload), encoding="utf-8")
            with self.assertRaises(ValueError):
                ByteBPETokenizer.from_pretrained(directory)

    def test_incompatible_revision_fails_explicitly(self) -> None:
        with tempfile.TemporaryDirectory() as directory:
            self.tokenizer.save(directory)
            with self.assertRaises(ValueError):
                ByteBPETokenizer.from_pretrained(
                    directory,
                    expected_revision="unknown-revision",
                )


if __name__ == "__main__":
    unittest.main()
