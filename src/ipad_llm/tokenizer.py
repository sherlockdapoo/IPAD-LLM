"""Versioned byte-level BPE tokenizer with byte fallback."""

from __future__ import annotations

import json
from collections.abc import Iterable
from pathlib import Path

from tokenizers import Tokenizer, decoders, models, pre_tokenizers, trainers

from ipad_llm.config import TOKENIZER_REVISION

SPECIAL_TOKENS = ("[UNK]", "[PAD]", "[BOS]", "[EOS]", "[USER]", "[ASSISTANT]", "[SYSTEM]")
DEFAULT_TOKENIZER_REVISION = TOKENIZER_REVISION
DEFAULT_VOCAB_SIZE = 8192


class ByteBPETokenizer:
    """Small, strict wrapper around Hugging Face Tokenizers' byte-level BPE."""

    def __init__(self, tokenizer: Tokenizer, revision: str = DEFAULT_TOKENIZER_REVISION) -> None:
        if not revision:
            raise ValueError("Tokenizer revision must not be empty")
        self._tokenizer = tokenizer
        self.revision = revision
        self._validate()

    def _validate(self) -> None:
        size = self._tokenizer.get_vocab_size(with_added_tokens=True)
        if size != DEFAULT_VOCAB_SIZE:
            raise ValueError(f"Expected tokenizer vocabulary size 8192, got {size}")
        serialized = json.loads(self._tokenizer.to_str())
        model_config = serialized.get("model", {})
        if model_config.get("type") != "BPE" or model_config.get("byte_fallback") is not True:
            raise ValueError("Tokenizer must use byte-fallback BPE")
        if serialized.get("pre_tokenizer", {}).get("type") != "ByteLevel":
            raise ValueError("Tokenizer must use the ByteLevel pre-tokenizer")
        if serialized.get("decoder", {}).get("type") != "ByteLevel":
            raise ValueError("Tokenizer must use the ByteLevel decoder")
        missing = [token for token in SPECIAL_TOKENS if self._tokenizer.token_to_id(token) is None]
        if missing:
            raise ValueError(f"Tokenizer is missing special tokens: {missing}")
        missing_bytes = [
            symbol
            for symbol in pre_tokenizers.ByteLevel.alphabet()
            if self._tokenizer.token_to_id(symbol) is None
        ]
        if missing_bytes:
            raise ValueError("Tokenizer does not preserve the complete 256-byte alphabet")

    @property
    def vocab_size(self) -> int:
        return self._tokenizer.get_vocab_size(with_added_tokens=True)

    @property
    def byte_alphabet_size(self) -> int:
        return sum(
            self._tokenizer.token_to_id(symbol) is not None
            for symbol in pre_tokenizers.ByteLevel.alphabet()
        )

    def token_id(self, token: str) -> int | None:
        return self._tokenizer.token_to_id(token)

    def encode(
        self,
        text: str,
        add_bos: bool = False,
        add_eos: bool = False,
    ) -> list[int]:
        encoded = self._tokenizer.encode(text, add_special_tokens=False)
        ids = list(encoded.ids)
        if add_bos:
            ids.insert(0, self._required_token_id("[BOS]"))
        if add_eos:
            ids.append(self._required_token_id("[EOS]"))
        return ids

    def decode(self, token_ids: Iterable[int], skip_special_tokens: bool = True) -> str:
        return self._tokenizer.decode(list(token_ids), skip_special_tokens=skip_special_tokens)

    def _required_token_id(self, token: str) -> int:
        token_id = self.token_id(token)
        if token_id is None:
            raise ValueError(f"Required special token {token} is missing")
        return token_id

    @classmethod
    def train_from_iterator(
        cls,
        iterator: Iterable[str],
        vocab_size: int = DEFAULT_VOCAB_SIZE,
        revision: str = DEFAULT_TOKENIZER_REVISION,
    ) -> ByteBPETokenizer:
        if vocab_size != DEFAULT_VOCAB_SIZE:
            raise ValueError("IPAD LLM requires exactly 8192 vocabulary entries")
        tokenizer = Tokenizer(models.BPE(unk_token="[UNK]", byte_fallback=True))
        tokenizer.pre_tokenizer = pre_tokenizers.ByteLevel(add_prefix_space=False)
        tokenizer.decoder = decoders.ByteLevel()
        trainer = trainers.BpeTrainer(
            vocab_size=vocab_size,
            min_frequency=1,
            initial_alphabet=pre_tokenizers.ByteLevel.alphabet(),
            special_tokens=list(SPECIAL_TOKENS),
            show_progress=False,
        )
        tokenizer.train_from_iterator(iterator, trainer=trainer)
        return cls(tokenizer, revision=revision)

    def save(self, directory: str | Path) -> None:
        destination = Path(directory)
        destination.mkdir(parents=True, exist_ok=True)
        self._tokenizer.save(str(destination / "tokenizer.json"))
        metadata = {
            "format_version": 1,
            "revision": self.revision,
            "vocab_size": self.vocab_size,
            "special_tokens": list(SPECIAL_TOKENS),
            "byte_fallback": True,
            "pre_tokenizer": "ByteLevel",
        }
        (destination / "tokenizer_config.json").write_text(
            json.dumps(metadata, indent=2, sort_keys=True) + "\n",
            encoding="utf-8",
        )

    @classmethod
    def from_pretrained(
        cls,
        directory: str | Path,
        expected_revision: str = DEFAULT_TOKENIZER_REVISION,
    ) -> ByteBPETokenizer:
        source = Path(directory)
        metadata_path = source / "tokenizer_config.json"
        tokenizer_path = source / "tokenizer.json"
        if not metadata_path.is_file() or not tokenizer_path.is_file():
            raise FileNotFoundError("Tokenizer files are incomplete")
        metadata = json.loads(metadata_path.read_text(encoding="utf-8"))
        revision = metadata.get("revision")
        if revision != expected_revision:
            raise ValueError(
                f"Tokenizer revision mismatch: expected {expected_revision!r}, got {revision!r}"
            )
        if metadata.get("format_version") != 1:
            raise ValueError("Unsupported tokenizer configuration format")
        if metadata.get("byte_fallback") is not True:
            raise ValueError("Tokenizer metadata does not enable byte fallback")
        if metadata.get("pre_tokenizer") != "ByteLevel":
            raise ValueError("Tokenizer metadata declares an incompatible pre-tokenizer")
        if metadata.get("vocab_size") != DEFAULT_VOCAB_SIZE:
            raise ValueError("Tokenizer metadata declares an incompatible vocabulary size")
        if tuple(metadata.get("special_tokens", ())) != SPECIAL_TOKENS:
            raise ValueError("Tokenizer special-token mapping is incompatible")
        tokenizer = Tokenizer.from_file(str(tokenizer_path))
        return cls(tokenizer, revision=revision)
