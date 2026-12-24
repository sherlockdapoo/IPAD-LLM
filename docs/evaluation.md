# Evaluation Strategy

Copyright 2026 Sherlock

## Status

Phase 1 defines evaluation requirements only. No model metrics, benchmark scores, training results, or performance improvements are claimed.

## Core measurements

Record training and validation cross-entropy, perplexity, task-appropriate metrics, generation quality and repetition, tokens/second, examples/second, peak and steady-state memory, checkpoint save/verification/recovery success, and held-out generalisation.

Every metric must identify dataset revision and split, evaluation-code revision, model checkpoint, tokenizer revision, configuration, and seed where applicable.

## Baselines and comparisons

Establish a reproducible baseline before changing architecture, data mixture, optimiser settings, or training procedure. Compare controlled experiments under fixed dataset versions, prompts, and decoding settings.

Do not claim improvement based on training loss alone. Report uncertainty and limitations, and investigate regressions across capabilities rather than hiding them in aggregate scores.

## Data separation

Training and validation data support fitting and model selection. Development benchmarks support iterative engineering but repeated exposure must be tracked. Final held-out data must remain protected and must not influence training or tuning.

## Reporting

Distinguish measured values from estimates, targets, and missing measurements. Include failed runs and explain exclusions. Never fabricate missing metrics or infer results from incomplete logs.
