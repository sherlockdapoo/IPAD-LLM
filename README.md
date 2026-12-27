# IPAD LLM

Copyright 2026 Sherlock

IPAD LLM is a research and engineering project to build a genuine, data-trained language model with reproducible experiments, inspectable evaluation, and reliable checkpoint recovery.

## Status

Phase 2 provides the initial decoder-only Transformer, byte-level BPE tokenizer, CPU inference path, and integrity-checked model bundle format. Phase 3 dataset engineering is under development on its dedicated branch. No datasets have been approved, downloaded or processed, and the model remains untrained. No training or paid infrastructure has been started.

## Roadmap

1. Repository foundations.
2. Model architecture and implementation.
3. Dataset research and engineering.
4. Training infrastructure.
5. Training and evaluation.
6. Scaling and deployment.

## Initial model and tokenizer

- 5,310,720 trainable parameters.
- Decoder-only Transformer: 4 blocks, width 256, 4 attention heads, SwiGLU width 704, 512-token context.
- Pre-RMSNorm, RoPE, causal self-attention, tied input/output embeddings and FP32 correctness baseline.
- Byte-level BPE with exactly 8,192 total entries, including seven special tokens.

The model has not been trained and does not yet have learned language capability. The current architecture is an initial baseline, not a permanent model-size ceiling. Dataset infrastructure is designed independently of parameter count and context length.

## Development

Run the following from a Python 3.11–3.13 environment:

    python -m venv .venv
    python -m pip install --upgrade pip uv
    uv sync --locked --extra model
    uv run python -m unittest discover -s tests/unit -v
    uv run python -m unittest discover -s tests/integration -v
    python scripts/check_environment.py
    uv build

Do not commit datasets, weights, checkpoints, experiment outputs, caches, credentials, or local environments. See SECURITY.md and the project documentation.

Phase 3's hardening work adds a Linux/Windows test matrix and fail-closed Windows ACL handling for held-out data. Windows directory durability uses write-through rename operations rather than claiming POSIX directory-fsync equivalence. Cross-split fingerprint auditing is an explicit, separate evaluation operation; it does not modify training data or curriculum state. See [PR #4 hardening](docs/pr4-hardening.md) for details. The Windows behaviour remains subject to CI and target-volume validation.
