# Phase 2 baseline bundle and recovery

## Recovery status

The Phase 2 source tree contains the architecture and tokenizer implementation, but no persisted initial model state or exact tokenizer files from the original Phase 2 run. Reinitialising with seed 42 is deterministic under a matching runtime; it does not prove recovery of the original tensor bytes or tokenizer vocabulary.

Do not create a bundle from a newly trained tokenizer and label it as the historical baseline. The bundle API accepts a caller-supplied model/tokenizer pair and records the supplied seed. Provenance must be established before calling it the original baseline.

## Creating and restoring

Call create_baseline_bundle(model, tokenizer, path, initialisation_seed=..., model_version=...) to create a new immutable bundle. The destination must not already exist. Artifacts are written into a sibling temporary directory, hashed and verified, then promoted with a same-filesystem directory rename. An exclusive sibling lock serialises creators. A stale lock after a hard process termination fails closed and requires deliberate operator inspection.

Call restore_baseline_bundle(path) to verify the manifest, exact file set, byte sizes, SHA-256 hashes, tokenizer revision and token-to-ID fingerprint before loading state. Corrupt, missing, unexpected or incompatible files are rejected.

The fingerprint is SHA-256 over canonical UTF-8 JSON containing every vocabulary token and integer ID, sorted deterministically. It detects remapping even when vocabulary size and revision strings are unchanged.

The manifest records seed, model version, Python/PyTorch/tokenizers/package versions, tokenizer revision and fingerprint, and hashes/sizes for config, weights and both tokenizer files.

## Operational limits

- A manifest proves files have not changed since it was generated; it does not independently prove historical provenance or that the supplied seed generated the supplied weights.
- Keep the first baseline in immutable, backed-up storage. The API prevents overwriting the target path but cannot prevent an administrator or external process from deleting files.
- The original Phase 2 tokenizer and weights remain unrecoverable unless their exact artifacts are supplied from an external retained copy.
- No training, dataset acquisition or architecture changes are part of baseline recovery.
