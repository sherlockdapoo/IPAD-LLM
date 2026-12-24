# IPAD LLM

Copyright 2026 Sherlock

IPAD LLM is a research and engineering project to build a genuine, data-trained language model with reproducible experiments, inspectable evaluation, and reliable checkpoint recovery.

## Status

Phase 2 adds the initial decoder-only Transformer, byte-level BPE tokenizer, and CPU inference path. The model is untrained until a separately approved training phase. Dataset acquisition, training infrastructure, production training, and deployment remain deferred.

## Roadmap

1. Repository foundations.
2. Model architecture and implementation.
3. Dataset research and engineering.
4. Training infrastructure.
5. Training and evaluation.
6. Scaling and deployment.

## Initial decisions

- Python 3.11, 3.12, and 3.13 are intended supported versions, subject to CI.
- Model runtime: CPU-only PyTorch 2.7.1, Hugging Face Tokenizers 0.21.2, and NumPy 2.2.6, pinned in `requirements-model.txt` separately from the lightweight core `uv.lock`.
- Model architecture: decoder-only Transformer with 4 blocks, width 256, 4 attention heads, SwiGLU width 704, and 512-token context.
- Tokenizer: byte-level BPE with exactly 8,192 total entries, including seven special tokens.
- Software licence: Apache-2.0. This does not license datasets, external model weights, or third-party assets.

The architecture and tokenizer are implemented and tested. The model has not been trained and does not yet have learned language capability.

## Development

```bash
python -m venv .venv
python -m pip install --upgrade pip uv
uv sync --locked
uv pip install --python .venv -r requirements-model.txt
uv run python -m unittest discover -s tests/unit -v
uv run python -m unittest discover -s tests/integration -v
python scripts/check_environment.py
uv build
```

Do not commit datasets, weights, checkpoints, experiment outputs, caches, credentials, or local environments. See [SECURITY.md](SECURITY.md) and the [project documentation](docs/architecture.md).
