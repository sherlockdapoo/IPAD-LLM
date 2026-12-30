# IPAD LLM

Copyright 2026 Sherlock

IPAD LLM is a research and engineering project to build a genuine, data-trained language model with reproducible experiments, inspectable evaluation, and reliable checkpoint recovery.

## Status

The initial Phase 3 dataset-engineering foundation is implemented and validated across Linux and Windows with Python 3.11–3.13 CI. It provides controlled dataset ingestion and preparation, provenance and licensing metadata, deduplication and quality checks, four-way split handling, durable publication/recovery, and protected final-held-out evaluation.

No datasets have been approved, downloaded, or processed. The model remains untrained; no training or paid infrastructure has been started. Dataset selection, licence review, and any real-data processing require separate approval. See the [dataset research](docs/dataset-research.md) and [source-by-source register](docs/dataset-source-register.md) for current evidence and decisions.

## Roadmap

1. Repository foundations — complete.
2. Model architecture and implementation — initial baseline implemented; untrained.
3. Dataset research and engineering — engineering foundation implemented; real dataset research/acquisition and processing remain pending.
4. Training infrastructure — not started.
5. Training and evaluation — not started.
6. Scaling and deployment — not started.

## Initial model and tokenizer

- 5,310,720 trainable parameters.
- Decoder-only Transformer: 4 blocks, width 256, 4 attention heads, SwiGLU width 704, 512-token context.
- Pre-RMSNorm, RoPE, causal self-attention, tied input/output embeddings and FP32 correctness baseline.
- Byte-level BPE with exactly 8,192 total entries, including seven special tokens.

The model has not been trained and does not yet have learned language capability. The current architecture is an initial baseline, not a permanent model-size ceiling. Dataset infrastructure is designed independently of parameter count and context length.

## Phase 3 dataset-engineering foundation

The dataset pipeline supports JSONL and JSONL.GZ ingestion, validation and cleaning, deterministic deduplication, quality analysis, provenance/licence metadata, and versioned publication. Data roles are kept separate across four groups:

1. Training.
2. Training validation.
3. Development benchmarks.
4. Protected final held-out evaluation.

Publication and registry operations include journaling, integrity checks, recovery and idempotent reconciliation. Held-out access is an explicit evaluation operation with isolation acknowledgement, audit logging, private-source checks, manifest verification, and consumption of verified snapshots. Cross-split fingerprint auditing is separate from training and does not modify training data or curriculum state.

The implementation includes Windows-specific private ACL handling and publication/lock behaviour, alongside POSIX permission enforcement. CI covers Ubuntu and Windows on Python 3.11, 3.12 and 3.13. Synthetic scalability and deduplication precision/recall profiles are test fixtures, not evidence of real-corpus performance or semantic-paraphrase detection.

See [PR #4 hardening](docs/pr4-hardening.md) and the dataset documentation for implementation details and known limitations. Real-corpus profiling, representative-scale capacity work, and validation on the target laptop remain outstanding.

## Development

Run the following from a Python 3.11–3.13 environment:

    python -m venv .venv
    python -m pip install --upgrade pip uv
    uv sync --locked --extra model
    uv run python -m unittest discover -s tests/unit -v
    uv run python -m unittest discover -s tests/integration -v
    python scripts/check_environment.py
    uv build

Do not commit datasets, weights, checkpoints, experiment outputs, caches, credentials, or local environments. See [SECURITY.md](SECURITY.md) and the project documentation.
