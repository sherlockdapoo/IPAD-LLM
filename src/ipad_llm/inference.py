"""Minimal, CPU-compatible model serialization and inference loading."""

from __future__ import annotations

import json
from pathlib import Path

import torch

from ipad_llm.config import ModelConfig
from ipad_llm.model import IPADLanguageModel
from ipad_llm.tokenizer import ByteBPETokenizer


def save_model(
    model: IPADLanguageModel,
    tokenizer: ByteBPETokenizer,
    directory: str | Path,
) -> None:
    """Save model weights, architecture config and tokenizer as an inference bundle."""
    if model.config.vocab_size != tokenizer.vocab_size:
        raise ValueError("Model and tokenizer vocabulary sizes do not match")
    if model.config.tokenizer_revision != tokenizer.revision:
        raise ValueError("Model and tokenizer revisions do not match")
    if model.config.pad_token_id != tokenizer.token_id("[PAD]"):
        raise ValueError("Model and tokenizer PAD token IDs do not match")
    destination = Path(directory)
    destination.mkdir(parents=True, exist_ok=True)
    config_path = destination / "config.json"
    weights_path = destination / "model.pt"
    temporary_weights = destination / "model.pt.tmp"
    config_path.write_text(
        json.dumps(model.config.to_dict(), indent=2, sort_keys=True) + "\n",
        encoding="utf-8",
    )
    torch.save(model.state_dict(), temporary_weights)
    temporary_weights.replace(weights_path)
    tokenizer.save(destination / "tokenizer")


def load_model(
    directory: str | Path,
    device: str | torch.device = "cpu",
) -> tuple[IPADLanguageModel, ByteBPETokenizer]:
    """Load only a compatible inference bundle; reject unsafe or mismatched weights."""
    source = Path(directory)
    config_data = json.loads((source / "config.json").read_text(encoding="utf-8"))
    config = ModelConfig.from_dict(config_data)
    tokenizer = ByteBPETokenizer.from_pretrained(
        source / "tokenizer",
        expected_revision=config.tokenizer_revision,
    )
    if config.vocab_size != tokenizer.vocab_size:
        raise ValueError("Model and tokenizer vocabulary sizes do not match")
    if config.pad_token_id != tokenizer.token_id("[PAD]"):
        raise ValueError("Model and tokenizer PAD token IDs do not match")
    model = IPADLanguageModel(config)
    state = torch.load(
        source / "model.pt",
        map_location=torch.device(device),
        weights_only=True,
    )
    model.load_state_dict(state, strict=True)
    model.to(device)
    model.eval()
    if model.output_projection.weight is not model.token_embedding.weight:
        raise RuntimeError("Loaded model lost tied input/output embeddings")
    return model, tokenizer


def generate_text(
    model: IPADLanguageModel,
    tokenizer: ByteBPETokenizer,
    prompt: str,
    max_new_tokens: int = 32,
) -> str:
    """Generate greedily from a text prompt using the loaded model and tokenizer."""
    prompt_ids = tokenizer.encode(prompt, add_bos=True)
    output_ids = model.generate(
        prompt_ids,
        max_new_tokens=max_new_tokens,
        eos_token_id=tokenizer.token_id("[EOS]"),
    )
    return tokenizer.decode(output_ids, skip_special_tokens=True)
