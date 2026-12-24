# Model Architecture

Copyright 2026 Sherlock

## Status

The baseline architecture is implemented in `src/ipad_llm/model.py` and configured in `src/ipad_llm/config.py`. The model is an untrained implementation; no dataset integration or training is included in Phase 2. Changes require a decision record and matching tests.

## Implemented baseline

| Component | Target |
|---|---:|
| Architecture | Decoder-only Transformer |
| Vocabulary | 8,192 total token IDs |
| Transformer blocks | 4 |
| Hidden width | 256 |
| Attention heads | 4 |
| Head width | 64 |
| SwiGLU intermediate width | 704 |
| Maximum context | 512 tokens |
| Normalisation | Pre-RMSNorm |
| Position encoding | RoPE |
| Attention | Causal multi-head self-attention |
| Embeddings | Tied input/output |
| Objective | Next-token prediction |
| Optimiser | AdamW |
| Initial correctness precision | FP32 |
| Initial dropout | Disabled by default, configurable |

Projection biases are excluded. Mixed precision is deferred until numerical behaviour and target hardware are validated.

## Analytical parameter count

Let vocabulary size be V, hidden width d, block count L, and SwiGLU intermediate width f. With tied embeddings, four attention projections, three SwiGLU projections, two RMSNorm scale vectors per block, and one final RMSNorm scale vector:

`P = V*d + L*(4*d**2 + 3*d*f + 2*d) + d`

For V=8192, d=256, L=4, and f=704:

- Tied token embedding: 2,097,152 parameters.
- Per block: 4*(256**2) + 3*256*704 + 2*256 = 803,328.
- Four blocks: 3,213,312 parameters.
- Final RMSNorm: 256 parameters.
- **Analytical total: 5,310,720 trainable parameters.**

The implementation independently counts trainable parameters at construction and asserts this total. CI tests verify the analytical count and that input and output embeddings reference the same parameter object. Any architecture change must update the formula and assertion together.

## Required correctness properties

The implementation tests causal masking, padding-key masking, loss masking, safe all-padding batches, RoPE positions, explicit overlength handling, tied embeddings, seeded initialisation, parameter count, and shape/dtype/device/gradient contracts.

## Tokenizer contract

The implemented tokenizer is byte-level BPE with exactly 8,192 entries in total, including:

- `[UNK]`
- `[PAD]`
- `[BOS]`
- `[EOS]`
- `[USER]`
- `[ASSISTANT]`
- `[SYSTEM]`

Byte-level fallback represents arbitrary UTF-8 text without frequent unknown-token substitution. Retain the complete byte alphabet and assert the final vocabulary size, counting all seven special tokens. Keep `[UNK]` explicitly defined for exceptional unknown cases.

Tokenizer training accepts an explicit iterator of text; Phase 2 tests use synthetic text only. Version the vocabulary, special-token mapping, tokenizer configuration, and revision with each saved inference bundle. Incompatible tokenizer revisions must fail explicitly.

## Deferred decisions

Final model scale, context extension, attention optimisations, precision, and hardware-specific implementation remain open until profiling and controlled baselines provide evidence.
