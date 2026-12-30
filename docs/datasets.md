# Dataset governance

Copyright 2026 Sherlock

## Status

Phase 3 implements model-independent dataset processing primitives and a research-only source catalogue. No external dataset has been approved, downloaded, processed or included in training. Research candidates are not inclusion approvals.

See [dataset-research.md](dataset-research.md) for the initial pinned candidate research, [dataset-source-register.md](dataset-source-register.md) for the current English-only source decisions and approval gates, and [dataset-engineering.md](dataset-engineering.md) for processing, split and recovery boundaries.

## Four isolated groups

Maintain four distinct dataset groups:

1. Training data.
2. Training-validation data.
3. Development benchmarks.
4. Protected final held-out evaluation data.

The final held-out set must not enter training, validation, prompt development or model tuning. The general training reader rejects the final held-out split. Final held-out records use a separate duplicate index and are not inserted into the training deduplication database. General analytics does not open held-out content. The evaluation reader requires an explicit evaluation-run identifier and isolation acknowledgement and writes an access audit event. This is still not an operating-system security boundary: same-user processes can access owner-readable files, so separate OS identities and storage permissions are required for strong isolation.

## Source approval gate

Every source must have a canonical publisher and URL, exact immutable source revision, subset, specific licence identifier and reference, provenance, category, commercial-use determination and attribution review. A source is not processable until it is explicitly marked approved. Unknown, generic or mixed licence metadata is insufficient. Composite datasets require component-level review.

The current approval fields are human attestations. They do not constitute legal advice or automatically verify upstream rights.

## Provenance and version metadata

Every processed version records source identity and revision, licence, subset, source-file SHA-256, processing configuration and fingerprint, tokenizer revision, split seed and proportions, software version, timestamp, record/token counts, rejection reasons, storage sizes and per-file hashes. Versions are immutable and are not overwritten.

## Quality and leakage controls

The quality engine records measurable indicators and reason codes for empty/short content, lexical diversity, repeated lines, boilerplate, suspicious instruction patterns, possible credentials and potential personal data. Exact duplicates use normalised SHA-256; near duplicates use bounded SimHash locality-sensitive buckets with Hamming verification. Training, training-validation and development share a non-held-out index; final held-out records use a separate index.

These heuristics do not detect every semantic duplicate, factual contradiction, unsafe record, generated-text defect or personal-data pattern. Human review remains required. Raw rejected records are not retained by default; the system stores a record hash and rejection reasons.

## Tokenizer compatibility

The dataset engine validates the existing byte-level BPE tokenizer revision and 8,192-entry vocabulary. It stores token IDs with the tokenizer revision. Sequence length is configurable and independent of model architecture; long examples are chunked rather than silently truncated. A future tokenizer revision requires re-tokenisation.

## Recovery and reproducibility

Processing occurs in a staging directory under an exclusive lock. The source file is hashed, each output file is hashed, and a complete manifest is written before atomic no-replace publication. A persistent SQLite group-assignment registry stores hashed group IDs separately from the training and held-out content indexes. An interrupted publication is reconciled through a durable journal; recovery replays each content split only into its matching index and group assignments only into the registry. Recovery is idempotent across partial commits and validates the published manifest and artifacts before replay. Legacy assignment migration leaves original indexes intact and fails closed on conflicts. Fine-grained processing resume is not yet implemented; interrupted pre-publication imports restart from the immutable pinned source and configuration. Inspect stale locks and staging directories before operator cleanup.

## Licensing boundary

Apache-2.0 applies to project software only. It does not automatically license datasets, pretrained weights, generated corpora or third-party assets. Each source requires its own review before acquisition, processing, training or redistribution.

## Controlled cross-split fingerprint audit

The optional `ipad_llm.cross_split_audit.audit_published_version` operation requires an explicit evaluation-run ID and isolation acknowledgement. It verifies published input hashes and the held-out storage boundary before reading final held-out data. It compares only fingerprints, emits hashed identifiers and match metadata, and does not change dataset contents or curriculum state. Findings must remain a separate audit artefact and must not be used for training selection or model tuning. See [PR #4 hardening](pr4-hardening.md) for its threat model and limitations.
