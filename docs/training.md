# Training and Checkpoint Engineering

Copyright 2026 Sherlock

## Status

Phase 1 does not implement or start model training. No production training, cloud compute, paid infrastructure, or model-weight upload is authorised by this foundation work.

## Planned training design

The planned framework is PyTorch with AdamW. Learning rate, weight decay, batch size, sequence length, gradient accumulation, warmup, cosine decay, gradient clipping, precision, and random seed must be explicit configuration values rather than hidden constants.

The system should support reproducible configurations, separate training and validation paths, next-token loss with target masking, learning-rate scheduling, gradient clipping and accumulation, safe interruption, loss/perplexity tracking, throughput and memory profiling, and periodic recoverable checkpoints.

No final optimiser hyperparameters or substantial training hardware are selected in Phase 1.

## Checkpoint contents

A resumable checkpoint should preserve model weights, optimiser state, scheduler state, RNG states, sampler/progress state, and exact model, tokenizer, dataset, and configuration revisions.

An inference export should contain weights, architecture configuration, tokenizer files, and compatibility metadata. It is not a resumable training checkpoint.

## Integrity and recovery

Use atomic writes or a temporary-write-and-promote protocol. Store integrity hashes and a completion manifest. Advance the latest-checkpoint pointer only after the new checkpoint is fully written and verified.

Never overwrite or delete the only known-good checkpoint. Failed uploads, interrupted writes, corrupt files, or incompatible revisions must leave the previous verified checkpoint recoverable.

## Required tests

Test interrupted local saves, failed remote uploads, corrupted latest checkpoints, incompatible model/tokenizer revisions, preservation of the previous verified checkpoint, and restoration of model, optimiser, scheduler, RNG, and sampler state.

## Compute approval

Assess CPU, GPU, RAM, storage, operating system, thermal limits, and framework compatibility before choosing a device. Compare local, cloud, and hybrid options. Paid compute or production training requires separate explicit approval, cost limits, and a safe-stop plan.
