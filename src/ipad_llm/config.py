"""Versioned configuration for the IPAD LLM decoder-only Transformer."""

from __future__ import annotations

from dataclasses import asdict, dataclass
from typing import Any

TOKENIZER_REVISION = "byte-bpe-v1"


@dataclass(frozen=True, slots=True)
class ModelConfig:
    """Immutable architecture and tokenizer compatibility settings."""

    vocab_size: int = 8192
    num_layers: int = 4
    hidden_size: int = 256
    num_attention_heads: int = 4
    intermediate_size: int = 704
    max_context_length: int = 512
    dropout: float = 0.0
    pad_token_id: int = 1
    tokenizer_revision: str = TOKENIZER_REVISION
    architecture_version: str = "decoder-transformer-v1"

    def __post_init__(self) -> None:
        if self.vocab_size <= 0:
            raise ValueError("vocab_size must be positive")
        if self.num_layers <= 0:
            raise ValueError("num_layers must be positive")
        if self.hidden_size <= 0 or self.num_attention_heads <= 0:
            raise ValueError("hidden_size and num_attention_heads must be positive")
        if self.hidden_size % self.num_attention_heads:
            raise ValueError("hidden_size must be divisible by num_attention_heads")
        if self.intermediate_size <= 0 or self.max_context_length <= 0:
            raise ValueError("intermediate_size and max_context_length must be positive")
        if not 0.0 <= self.dropout < 1.0:
            raise ValueError("dropout must be in the range [0, 1)")
        if not 0 <= self.pad_token_id < self.vocab_size:
            raise ValueError("pad_token_id must be within the vocabulary")
        if not self.tokenizer_revision:
            raise ValueError("tokenizer_revision must not be empty")
        if self.architecture_version != "decoder-transformer-v1":
            raise ValueError(f"Unsupported architecture version: {self.architecture_version!r}")
        if self.hidden_size // self.num_attention_heads % 2:
            raise ValueError("RoPE requires an even attention head dimension")

    @property
    def head_dimension(self) -> int:
        return self.hidden_size // self.num_attention_heads

    @property
    def expected_parameters(self) -> int:
        """Independent analytical count for the bias-free, tied-weight model."""
        v, d, layers, intermediate = (
            self.vocab_size,
            self.hidden_size,
            self.num_layers,
            self.intermediate_size,
        )
        return v * d + layers * (4 * d**2 + 3 * d * intermediate + 2 * d) + d

    def to_dict(self) -> dict[str, Any]:
        return asdict(self)

    @classmethod
    def from_dict(cls, values: dict[str, Any]) -> ModelConfig:
        allowed = set(cls.__dataclass_fields__)
        unknown = set(values) - allowed
        if unknown:
            raise ValueError(f"Unknown model configuration fields: {sorted(unknown)}")
        return cls(**values)


DEFAULT_CONFIG = ModelConfig()
