"""PyTorch decoder-only Transformer with pre-RMSNorm, RoPE and SwiGLU."""

from __future__ import annotations

import math
from collections.abc import Sequence

import torch
from torch import nn
from torch.nn import functional as F

from ipad_llm.config import DEFAULT_CONFIG, ModelConfig


class RMSNorm(nn.Module):
    """Root-mean-square normalisation with one learned scale vector."""

    def __init__(self, dimension: int, eps: float = 1e-6) -> None:
        super().__init__()
        self.weight = nn.Parameter(torch.ones(dimension))
        self.eps = eps

    def forward(self, values: torch.Tensor) -> torch.Tensor:
        variance = values.float().pow(2).mean(dim=-1, keepdim=True)
        normalized = values * torch.rsqrt(variance + self.eps).to(values.dtype)
        return normalized * self.weight


class RotaryEmbedding(nn.Module):
    """Apply rotary position embeddings to tensors shaped [batch, heads, time, dim]."""

    def __init__(self, head_dimension: int, base: float = 10_000.0) -> None:
        super().__init__()
        if head_dimension % 2:
            raise ValueError("RoPE requires an even head dimension")
        inverse_frequency = 1.0 / (
            base ** (torch.arange(0, head_dimension, 2, dtype=torch.float32) / head_dimension)
        )
        self.register_buffer("inverse_frequency", inverse_frequency, persistent=False)

    def apply(self, values: torch.Tensor, position_ids: torch.Tensor) -> torch.Tensor:
        if values.ndim != 4:
            raise ValueError("RoPE input must have shape [batch, heads, time, dimension]")
        if position_ids.shape != (values.shape[0], values.shape[2]):
            raise ValueError("position_ids must have shape [batch, time]")
        angles = position_ids.to(self.inverse_frequency.dtype).unsqueeze(-1)
        angles = angles * self.inverse_frequency.view(1, 1, -1)
        cosine = angles.cos().unsqueeze(1).to(values.dtype)
        sine = angles.sin().unsqueeze(1).to(values.dtype)
        even = values[..., 0::2]
        odd = values[..., 1::2]
        rotated_even = even * cosine - odd * sine
        rotated_odd = even * sine + odd * cosine
        return torch.stack((rotated_even, rotated_odd), dim=-1).flatten(-2)


class CausalSelfAttention(nn.Module):
    def __init__(self, config: ModelConfig) -> None:
        super().__init__()
        self.heads = config.num_attention_heads
        self.head_dimension = config.head_dimension
        self.dropout = config.dropout
        width = config.hidden_size
        self.query = nn.Linear(width, width, bias=False)
        self.key = nn.Linear(width, width, bias=False)
        self.value = nn.Linear(width, width, bias=False)
        self.output = nn.Linear(width, width, bias=False)
        self.rope = RotaryEmbedding(self.head_dimension)

    def _split_heads(self, values: torch.Tensor) -> torch.Tensor:
        batch, time, width = values.shape
        return values.view(batch, time, self.heads, self.head_dimension).transpose(1, 2)

    def forward(
        self,
        values: torch.Tensor,
        attention_mask: torch.Tensor,
        position_ids: torch.Tensor,
    ) -> torch.Tensor:
        batch, time, _ = values.shape
        query = self.rope.apply(self._split_heads(self.query(values)), position_ids)
        key = self.rope.apply(self._split_heads(self.key(values)), position_ids)
        value = self._split_heads(self.value(values))

        causal = torch.ones((time, time), dtype=torch.bool, device=values.device).tril()
        allowed = causal.view(1, 1, time, time) & attention_mask[:, None, None, :].bool()
        attended = F.scaled_dot_product_attention(
            query,
            key,
            value,
            attn_mask=allowed,
            dropout_p=self.dropout if self.training else 0.0,
            is_causal=False,
        )
        attended = attended.transpose(1, 2).contiguous().view(batch, time, -1)
        return self.output(attended)


class SwiGLU(nn.Module):
    """Bias-free gated feed-forward network."""

    def __init__(self, config: ModelConfig) -> None:
        super().__init__()
        self.gate = nn.Linear(config.hidden_size, config.intermediate_size, bias=False)
        self.up = nn.Linear(config.hidden_size, config.intermediate_size, bias=False)
        self.down = nn.Linear(config.intermediate_size, config.hidden_size, bias=False)

    def forward(self, values: torch.Tensor) -> torch.Tensor:
        return self.down(F.silu(self.gate(values)) * self.up(values))


class TransformerBlock(nn.Module):
    def __init__(self, config: ModelConfig) -> None:
        super().__init__()
        self.attention_norm = RMSNorm(config.hidden_size)
        self.attention = CausalSelfAttention(config)
        self.feed_forward_norm = RMSNorm(config.hidden_size)
        self.feed_forward = SwiGLU(config)
        self.dropout = nn.Dropout(config.dropout)

    def forward(
        self,
        values: torch.Tensor,
        attention_mask: torch.Tensor,
        position_ids: torch.Tensor,
    ) -> torch.Tensor:
        values = values + self.dropout(
            self.attention(self.attention_norm(values), attention_mask, position_ids)
        )
        return values + self.dropout(self.feed_forward(self.feed_forward_norm(values)))


def count_parameters(model: nn.Module) -> int:
    """Count unique trainable parameters, avoiding duplicate tied references."""
    return sum(parameter.numel() for parameter in model.parameters() if parameter.requires_grad)


class IPADLanguageModel(nn.Module):
    """Decoder-only next-token model. The output projection shares the embedding weight."""

    def __init__(self, config: ModelConfig = DEFAULT_CONFIG, seed: int = 42) -> None:
        super().__init__()
        self.config = config
        with torch.random.fork_rng(devices=[]):
            torch.manual_seed(seed)
            self.token_embedding = nn.Embedding(config.vocab_size, config.hidden_size)
            self.blocks = nn.ModuleList(
                TransformerBlock(config) for _ in range(config.num_layers)
            )
            self.final_norm = RMSNorm(config.hidden_size)
            self.output_projection = nn.Linear(
                config.hidden_size, config.vocab_size, bias=False
            )
            self.apply(self._initialise)
            self.output_projection.weight = self.token_embedding.weight

        actual = count_parameters(self)
        if actual != config.expected_parameters:
            raise RuntimeError(
                f"Parameter count mismatch: expected {config.expected_parameters}, got {actual}"
            )
        if self.output_projection.weight is not self.token_embedding.weight:
            raise RuntimeError("Input and output embeddings are not tied")

    @staticmethod
    def _initialise(module: nn.Module) -> None:
        if isinstance(module, nn.Linear):
            nn.init.normal_(module.weight, mean=0.0, std=0.02)
        elif isinstance(module, nn.Embedding):
            nn.init.normal_(module.weight, mean=0.0, std=0.02)
        elif isinstance(module, RMSNorm):
            nn.init.ones_(module.weight)

    @property
    def device(self) -> torch.device:
        return self.token_embedding.weight.device

    def forward(
        self,
        input_ids: torch.Tensor,
        attention_mask: torch.Tensor | None = None,
        position_ids: torch.Tensor | None = None,
    ) -> torch.Tensor:
        if input_ids.ndim != 2:
            raise ValueError("input_ids must have shape [batch, sequence]")
        if input_ids.dtype != torch.long:
            raise TypeError("input_ids must use torch.long")
        batch, time = input_ids.shape
        if time == 0:
            raise ValueError("input sequence must not be empty")
        if time > self.config.max_context_length:
            raise ValueError(
                f"Sequence length {time} exceeds context limit "
                f"{self.config.max_context_length}"
            )
        if input_ids.numel() and (
            input_ids.min().item() < 0 or input_ids.max().item() >= self.config.vocab_size
        ):
            raise ValueError("input token ID is outside the configured vocabulary")
        if attention_mask is None:
            attention_mask = torch.ones_like(input_ids, dtype=torch.bool)
        elif attention_mask.shape != input_ids.shape:
            raise ValueError("attention_mask must have the same shape as input_ids")
        else:
            attention_mask = attention_mask.to(device=input_ids.device, dtype=torch.bool)
        if position_ids is None:
            position_ids = attention_mask.long().cumsum(dim=-1).sub(1).clamp_min(0)
        elif position_ids.shape != input_ids.shape:
            raise ValueError("position_ids must have the same shape as input_ids")

        values = self.token_embedding(input_ids)
        for block in self.blocks:
            values = block(values, attention_mask, position_ids)
        return self.output_projection(self.final_norm(values))

    def compute_loss(
        self,
        logits: torch.Tensor,
        targets: torch.Tensor,
        attention_mask: torch.Tensor | None = None,
    ) -> torch.Tensor:
        """Next-token cross entropy; PAD targets and masked target positions are ignored."""
        if logits.ndim != 3 or targets.ndim != 2:
            raise ValueError("logits and targets must have shapes [B,T,V] and [B,T]")
        if logits.shape[:2] != targets.shape:
            raise ValueError("logits and targets must share batch and sequence dimensions")
        if targets.shape[1] < 2:
            return logits.sum() * 0.0
        shifted_logits = logits[:, :-1, :].contiguous()
        shifted_targets = targets[:, 1:].contiguous()
        valid = shifted_targets.ne(self.config.pad_token_id)
        if attention_mask is not None:
            if attention_mask.shape != targets.shape:
                raise ValueError("attention_mask must have the same shape as targets")
            valid = valid & attention_mask[:, 1:].to(device=targets.device, dtype=torch.bool)
        if not valid.any():
            return logits.sum() * 0.0
        masked_targets = shifted_targets.masked_fill(~valid, self.config.pad_token_id)
        return F.cross_entropy(
            shifted_logits.view(-1, self.config.vocab_size),
            masked_targets.view(-1),
            ignore_index=self.config.pad_token_id,
        )

    @torch.inference_mode()
    def generate(
        self,
        prompt_token_ids: Sequence[int],
        max_new_tokens: int = 32,
        eos_token_id: int | None = None,
    ) -> list[int]:
        if max_new_tokens < 0:
            raise ValueError("max_new_tokens must be non-negative")
        generated = [int(token) for token in prompt_token_ids]
        if not generated:
            raise ValueError("prompt_token_ids must not be empty")
        if len(generated) > self.config.max_context_length:
            raise ValueError("Prompt exceeds the configured context length")
        if any(token < 0 or token >= self.config.vocab_size for token in generated):
            raise ValueError("Prompt contains a token outside the configured vocabulary")
        was_training = self.training
        self.eval()
        try:
            for _ in range(max_new_tokens):
                context = generated[-self.config.max_context_length :]
                input_ids = torch.tensor([context], dtype=torch.long, device=self.device)
                logits = self(input_ids)
                next_token = int(torch.argmax(logits[0, -1]).item())
                generated.append(next_token)
                if eos_token_id is not None and next_token == eos_token_id:
                    break
        finally:
            self.train(was_training)
        return generated
