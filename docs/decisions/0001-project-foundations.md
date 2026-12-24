# ADR 0001: Project Foundations

- Status: Accepted
- Date: 2026-12-24
- Scope: Phase 1 repository foundations

## Context

IPAD LLM is a fresh project. Historical projects are reference material only; their source code, credentials, datasets, workflows, infrastructure, training configurations, and architecture are not presumed reusable.

## Decisions

1. Use Python 3.11, 3.12, and 3.13 as intended supported versions, subject to CI compatibility.
2. Plan PyTorch for later model implementation; do not add it as a Phase 1 dependency.
3. Use a decoder-only Transformer as the initial model direction.
4. Target an 8,192-entry tokenizer vocabulary, counting all seven special tokens.
5. Use byte-level BPE with byte fallback and retain an explicit `[UNK]` token.
6. Use Apache License 2.0 for project software. Dataset, checkpoint, and external model-weight licensing remains independent.
7. Use `Sherlock` as the requested public copyright notice name, with year 2026.
8. Keep generated datasets, model weights, checkpoints, experiment outputs, caches, and credentials out of Git.
9. Require reproducible experiments, inspectable evidence, integrity-checked checkpoints, and explicit approval for paid compute or production training.
10. Implement Phase 1 only; do not add model, tokenizer, dataset, training, inference, or checkpoint implementation.

## Analytical parameter count

For the proposed architecture with tied embeddings and no projection biases:

[
P = Vd + L(4d^2 + 3df + 2d) + d
]

Using (V=8192), (d=256), (L=4), and (f=704), the analytical total is 5,310,720 trainable parameters. The future model implementation must assert the actual count and verify tied embeddings.

## Consequences

Phase 1 validates packaging, environment reporting, documentation, and CI without requiring model libraries, datasets, GPUs, or cloud compute. Architecture and dataset candidates remain specifications until later implementation and approval gates.
