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
- PyTorch is planned for later model implementation, not a Phase 1 dependency.
- Initial model direction: decoder-only Transformer.
- Tokenizer target: byte-level BPE with 8,192 total entries, including seven special tokens.
- Software licence: Apache-2.0. This does not license datasets, external model weights, or third-party assets.

These are design targets, not claims that the model or tokenizer already exists.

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
