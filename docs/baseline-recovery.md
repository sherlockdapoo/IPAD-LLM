# Model bundle integrity and Phase 2 baseline recovery

## Separate identity classes

- `create_model_bundle` always creates a generic `ipad-llm-model-bundle`. Use it for miniature tests, newly initialised models and imported artifacts. It cannot claim official Phase 2 identity.
- `create_phase2_baseline_bundle` is restricted to the complete approved Phase 2 architecture, FP32 parameters, tied input/output embeddings, no projection biases, and independently verified historical provenance.
- Restore APIs enforce the corresponding bundle type. A generic bundle cannot be restored as an official baseline.

The official architecture is: decoder-only Transformer; vocabulary 8,192; four layers; hidden width 256; four heads of width 64; SwiGLU width 704; context 512; pre-RMSNorm; RoPE; tied embeddings; FP32; no projection biases; architecture version `decoder-transformer-v1`; zero dropout for the FP32 baseline artifact.

## Provenance

The manifest records artifact origin and source, nullable initialisation seed, explicit seed-verification status, provenance-verification status, independent historical-authenticity status, model version, architecture fingerprint, dependency versions, tokenizer metadata and per-file SHA-256/size.

Checksums establish consistency with a manifest, not historical authenticity. The provenance flags are recorded attestations supplied by the caller; this API cannot independently authenticate an external historical source by itself. Official identity must only be requested after a separate provenance review. Newly initialised weights are explicitly marked as new and cannot receive official identity. The original Phase 2 weights and exact tokenizer artifacts remain missing from this repository. No historical baseline has been recovered or recreated.

## Manifest and restore validation

Version 2 validates the JSON root type, exact required keys, field types, format and bundle versions, provenance fields, architecture identity, tokenizer metadata, SHA-256 syntax, non-negative integer file sizes, exact file records, exact file/directory inventory, config compatibility and exact tokenizer token-to-ID fingerprint. Boolean values are not accepted as integers. Malformed structures raise `BaselineIntegrityError`.

Restore verifies every artifact and metadata field before loading state. Missing, unexpected, corrupt, malformed, incompatible or symbolic-link artifacts fail closed.

## Atomic publication and concurrency

Writers acquire an exclusive sibling lock with `O_CREAT | O_EXCL`. Concurrent creators fail closed; they cannot take over an existing lock. Staging uses a sibling directory on the same filesystem, and the staged bundle is fully verified before promotion. On Linux, `renameat2(RENAME_NOREPLACE)` atomically rejects any existing destination. On Windows, the native same-volume rename is used, which fails if the destination exists. Other platforms fail closed until a safe atomic no-replace primitive is implemented; they do not fall back to a racy check-then-rename.

Failed writes remove only their own staging directory and release only the lock token they own. Existing destination data is never intentionally overwritten.

### Stale-lock recovery

1. Stop starting writes to the affected destination.
2. Inspect and preserve the lock JSON (PID, hostname, creation time and token).
3. Confirm the recorded process is no longer active on the recorded host. If the host is unavailable, obtain operator confirmation.
4. Manually remove the stale lock only after that check.
5. Retry creation and restore-verify the resulting bundle.
6. Keep an independent backup.

Locks are never automatically stolen or removed based on age: PID reuse, clock skew and remote hosts make that unsafe. Malformed lock files also fail closed and require manual inspection.
