# Dataset engine architecture

## Scope and non-goals

Phase 3 introduces model-independent dataset infrastructure. It does not modify ModelConfig, the Transformer, the byte-level BPE tokenizer, baseline bundles, inference, or training. It does not download datasets or begin model training. Dataset acquisition is separate from processing and requires a pinned source plus explicit licence approval.

## Package boundaries

- datasets.py: source metadata, policy gate, records, split/config types, stable hashes and streaming JSONL input.
- sources.py: research-only catalogue of inspected candidates and pinned Hub revisions.
- quality.py: deterministic heuristic quality indicators, PII/credential pattern screening, boilerplate flags and exact/near-duplicate detection.
- pipeline.py: streaming normalisation, tokenisation, context chunking, split routing, rejection audit, manifest creation, immutable publication and protected split readers.
- curriculum.py: model-independent ordered stages and configurable sampling weights.
- analytics.py: manifest-backed corpus analytics with artifact hash and inventory verification.

The code uses the standard library and the existing tokenizer interface. It intentionally does not add the Hugging Face datasets library, Arrow, pandas or a download client as a mandatory dependency. External source loaders can supply mappings to a future adapter; this release's built-in importer is JSONL and JSONL.GZ.

## Licence and provenance gate

A SourceSpec requires a publisher, URL, exact 40/64-character commit, subset, specific licence identifier, licence reference, provenance and category. It is rejected unless its status is explicitly APPROVED, commercial-use status is known and compatible with the configured policy, and attribution obligations have been reviewed. other, unknown and generic cc licence labels are rejected. Research catalogue entries are never automatically promoted to approved sources.

The approval booleans are human attestations, not automated legal determinations. The system does not independently prove that a publisher owns every record or that a licence covers every upstream component.

## Quality engine

Each record receives deterministic indicators: character/word counts, unique-token ratio and repeated-line ratio. Configurable rules flag empty/short content, low lexical diversity, repeated lines, boilerplate, suspicious instruction patterns, possible credentials, and potential email/phone/IP personal data. Rejection reasons and a hash of each rejected raw record are retained. Raw rejected content is not retained by default; the opt-in retention flag must be considered against privacy and licence restrictions.

Exact duplicates use normalised-text SHA-256. Near-duplicate candidates use 64-bit SimHash locality-sensitive bands and exact Hamming verification. This is a heuristic, not semantic deduplication. A shared DuplicateIndex can be passed to successive source processors to detect cross-source duplicates in one processing session. SQLiteDuplicateIndex provides a persistent disk-backed exact-hash and LSH index that can be reused across imports and restarts. Its candidate query is bounded and remains a heuristic; very large corpora still need sharding, capacity planning and profiling.

The rules are intentionally transparent and explainable. They do not reliably identify factual contradictions, all low-quality generated text, all PII, or every safety-policy violation. Human review and more capable classifiers remain necessary before large-scale ingestion.

## Split integrity

The system names four separate groups: training, training_validation, development_benchmarks, and final_held_out. Split ratios and seed are configuration, not fixed category proportions. A stable hash of a group identifier assigns all records from one conversation/group to the same split. Sources that are intrinsically benchmark or held-out sources can pin fixed_split to development_benchmarks or final_held_out, preventing their records from being randomly assigned to training. Each processed record carries its split, source revision, tokenizer revision and source/category identifiers.

General-purpose training readers reject the final held-out split. A separate evaluation reader requires a named evaluation run and explicit isolation acknowledgement. This is an application-level guardrail, not an operating-system security boundary: the files must also be stored with restrictive filesystem permissions and excluded from training manifests, backups used for training, prompts and tuning workflows. Development benchmarks can be repeatedly observed and must be tracked as such. Benchmark contamination checks are not yet semantic; exact and near-duplicate screening is the current foundation.

## Tokenisation and model independence

The processor validates the existing tokenizer revision and 8,192-entry vocabulary. The configured sequence length is independent of model architecture and defaults to the current 512-token context. Long records are split into overlapping or non-overlapping token chunks according to configuration; no content is silently truncated. Token IDs and their tokenizer revision are stored in each example. Reuse with a future tokenizer requires re-tokenisation; reuse with a compatible unchanged tokenizer is possible. Model configuration is intentionally not embedded in corpus identity, so the same corpus can support multiple model sizes and context lengths.

## Immutable versions and recovery

A version includes source revision, licence metadata, raw-file SHA-256, processing configuration and fingerprint, tokenizer revision, timestamp, software version, statistics and per-file hashes. Processing writes to a sibling staging directory, holds an exclusive lock, hashes the source before processing, and publishes only a complete version using atomic no-replace directory promotion. Existing versions are never overwritten.

An interrupted or corrupt run cannot publish a complete manifest. Restart by preserving the raw source, inspecting/removing only an operator-confirmed stale lock and incomplete staging directory, then re-running with the same pinned source and configuration. The current implementation is restartable from the immutable source, not checkpoint-resumable within a partially processed file. Fine-grained offset recovery is deferred until a durable journal and replay protocol can be tested.

## Analytics

read_analytics reads only completed manifests, verifies the exact JSONL inventory and SHA-256/byte size of each listed artifact, then exposes source/accepted/rejected/duplicate counts, tokens, per-category tokens, split counts, rejection reasons, average sequence length and storage bytes. It never fabricates processing metrics. No actual corpus has been processed in this phase.

## Future scaling

- Category names are data values rather than a fixed enum; new categories do not require schema changes.
- Sampling weights and curriculum stages are experiment configuration.
- Source and processing manifests do not hardcode model parameter counts.
- Token budgets and sequence length are independent configuration.
- Current in-memory near-duplicate indexing is suitable for controlled small/medium processing only; larger corpora need a persistent LSH/MinHash index and sharded processing.
- Current JSONL token arrays are inspectable but not storage-optimal; packed arrays require a future versioned storage format.
- No training or performance claim follows from adding this infrastructure.


## Reliability and security hardening

- Corpus metadata uses a strict allowlist (language, license_id, subset, dataset_name); arbitrary source fields, conversation payloads and unrecognised metadata are discarded. Values are length/character constrained and common email, phone and credential patterns are rejected. This is minimisation, not comprehensive privacy detection.
- Rejected-record output stores identifiers, rejection reasons and a content hash only. Raw rejected records cannot be enabled through configuration.
- An approved source now requires an official licence reference, evidence reference, written commercial-use assessment, reviewer, ISO-8601 approval timestamp and reviewer notes. An optional SHA-256 digest can pin locally retained licence text. These fields are human attestations, not automated legal verification.
- Duplicate indexes support processing transactions. The processor stages index mutations, publishes the immutable dataset version, and commits the index only after successful publication; exceptions roll back staged mutations. SQLite uses an explicit write transaction, while in-memory indexes restore a pre-run snapshot.
- Exact duplicate records retain split provenance. Reuse of the same content across different split groups is recorded as a conflicting split duplicate and rejected. This reduces split leakage but does not replace semantic benchmark-contamination analysis.
- Curriculum plans now bind dataset version identifiers, token budget, sequence length and seed. Sampling is deterministic for a fixed record order, weights and seed. Curriculum performance has not been experimentally evaluated.
- Fine-grained restart from a durable byte-offset checkpoint is not yet implemented. Failed processing restarts from the pinned source; partial staging is discarded and the duplicate-index transaction rolls back.
- Application-level held-out readers are API guards only. They do not provide operating-system isolation. Protect held-out files with separate filesystem permissions, identities or storage boundaries before any real evaluation workflow.


### Adapter coverage and recovery boundary

The adapter registry currently implements two streaming JSONL shapes:

- Text JSONL: rows with a stable identifier and string text/content.
- Messages JSONL: rows with a non-empty messages array; role/from and content/value aliases are normalised.

These are reusable format adapters, not dataset approvals or complete upstream-specific integrations. In particular, OpenAssistant parent/child message-tree reconstruction, Parquet/Arrow readers, and any source-specific field mapping remain unimplemented until exact dataset subsets are selected and reviewed. Unsupported formats fail explicitly rather than being guessed.

Duplicate-index transactions roll back on ordinary processing and publication exceptions. SQLite WAL recovery also rolls back an uncommitted transaction after process termination. There remains a narrow cross-resource crash window after the dataset directory is atomically promoted but before the SQLite transaction commits: a hard process or machine failure in that interval can leave a published version whose duplicate entries were rolled back. Automatic journal reconciliation for that case is not implemented yet. Do not treat the persistent index as crash-consistent across that boundary until recovery journaling is added and tested.

The processor re-hashes the input after streaming and refuses publication if the bytes changed during processing. Failed runs discard staging and can be retried from the same pinned input; resumable byte-offset checkpoints are not implemented.

Performance profiling on representative corpora has not been run. The current SQLite write transaction serialises concurrent import writers for the duration of an import, favouring consistency over parallel ingestion. Benchmark before changing that trade-off.


## Split integrity and audit details

Group assignments are stable across sources and persisted as SHA-256 group identifiers with their split. Reusing a conversation/group identifier under a different split is rejected even when the record text differs. Exact and near-duplicate content also carries split provenance; conflicting split reuse is rejected. Records include a hashed group identifier and whether their split was assigned by a pinned source rule or the stable group-hash policy.

Sources marked evaluation-only must be explicitly pinned to development benchmarks or final held-out evaluation; they cannot be assigned to training or training-validation. This is a metadata guard and depends on the source reviewer correctly marking benchmark/evaluation sources.

The analytics reader now rejects unexpected files, symbolic links, unsafe inventory paths and malformed file-integrity metadata before returning corpus statistics.
