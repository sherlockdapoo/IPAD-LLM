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
- Duplicate indexes support processing transactions. The processor stages index mutations, publishes the immutable dataset version, and commits the index only after successful publication; exceptions roll back staged mutations. SQLite uses an explicit write transaction, while in-memory indexes record per-transaction mutations for rollback.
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


## Targeted reliability and scalability improvements

### Durable publication journal (SQLite-backed imports)

When the configured duplicate index is a `SQLiteDuplicateIndex`, publication now uses a durable sidecar transaction journal in the source/version directory:

1. Process records into a sibling staging directory while the SQLite deduplication transaction is active.
2. Close output streams, hash every staged JSONL file, verify the source has not changed, and fsync staged files and the staging directory.
3. Atomically write and fsync a `prepared` journal containing the operation identity, destination, staging path, source hash and processing-configuration fingerprint.
4. Promote the completed staging directory with the existing no-replace rename, fsync the parent directory, and atomically advance the journal to `published`.
5. Commit the SQLite transaction with `synchronous=FULL`, then remove the journal and fsync its parent directory.

The journal is deliberately separate from SQLite: a filesystem rename and a database commit are not one atomic transaction. The journal makes the cross-resource boundary recoverable instead of pretending it is atomic.

Before the next SQLite-backed import, recovery scans transaction journals. If a complete destination exists, recovery verifies its exact inventory, file sizes and SHA-256 hashes, operation ID, source hash and configuration fingerprint, then idempotently replays per-record exact hashes, SimHash signatures, shingle sets and group/split assignments into the non-held-out SQLite index. If a separate persistent held-out index is configured, its final-held-out rows are replayed only into that database. If the destination does not exist, recovery discards the abandoned staging directory and journal. Replaying after an already completed SQLite commit is safe because the index uses unique keys and insert-if-absent semantics.

This covers process termination before promotion, after promotion but before SQLite commit, and after SQLite commit but before journal cleanup, provided the same dataset root and SQLite index are available for recovery. An invalid or ambiguous journal fails closed and requires operator investigation; recovery does not delete a published version whose integrity check fails. In-memory indexes are process-local and cannot provide cross-process recovery; use the persistent SQLite index when deduplication state must survive process restarts. Recovery checks the recorded lock owner and skips journals belonging to an active process; locks on another host or with unreadable metadata fail closed. A dead same-host PID is treated as stale and its journal is reconciled before the next import.

### Processing checkpoints

This round does **not** add byte-offset resume checkpoints. Recovery reconciles publication and deduplication state, but an interrupted import that never published still restarts processing from the beginning of the pinned source. JSONL.GZ and arbitrary adapter resume boundaries remain unsupported. The source hash and configuration fingerprint are journalled so recovery cannot silently attach an unrelated operation to a published version.

### Held-out handling and audit

The final held-out JSONL file is created with owner-only file permissions (`0600`) inside a private staging directory. Training readers reject symbolic-link split files and symbolic-link version directories. General analytics verifies the held-out file inventory and size without opening its contents. Publication recovery also avoids hashing held-out contents through the training path; only a separately configured held-out index replays held-out deduplication metadata. The explicit evaluation reader appends and fsyncs a separate access event containing the evaluation-run ID, dataset version, held-out file hash and timestamp before yielding records.

These controls reduce accidental exposure and provide an audit trail, but they are **not a security boundary against another process running as the same operating-system user**. The application still stores split files in one version directory. Before real held-out evaluation, place the final evaluation data in separately permissioned storage owned by a dedicated OS identity or service, and give the training process no read permission. The application does not claim to enforce that deployment boundary itself.

### Deduplication memory and SQLite behaviour

The in-memory index now records only per-transaction mutations for rollback rather than copying its complete exact, group, LSH and shingle structures at transaction start. Rollback cost and temporary memory therefore scale with the current import's mutations rather than the entire pre-existing index.

SQLite continues to use WAL mode, explicit write transactions, full synchronous commit durability and a 30-second busy timeout. Its writer transaction still spans an import, so concurrent writers are serialised for the duration of processing. The new `database_metrics()` method reports row counts, page count, page size and database bytes. It does not replace host-level I/O or RSS profiling, and no concurrency throughput improvement is claimed.

### Benchmark contamination interface

`ipad_llm.contamination` provides a deterministic, dependency-free screening interface. It indexes explicitly supplied development-benchmark questions, answers and passages; it can flag known benchmark identifiers, normalised exact matches and high-overlap token n-grams. Matches include method labels, overlap score, hashes and a bounded candidate preview so reviewers can adjudicate likely false positives.

The detector refuses benchmark references not marked as development benchmarks and refuses corpus candidates marked `final_held_out`. It does not load final held-out answers. It does not understand meaning: token n-gram overlap can catch some lightly reworded questions, answers and passages, but cannot reliably identify deep paraphrases or conceptually equivalent content. It is a review queue generator, not proof of contamination or independence. No embedding model, external service or model download is used.

### Synthetic performance measurement

Run the opt-in synthetic benchmark from the repository root:

```bash
uv run python scripts/benchmark_dataset_engine.py --records 10000 100000 1000000
```

The script generates local synthetic JSONL only and reports elapsed time, records/s, tokens/s, Python `tracemalloc` peak, SQLite row/page metrics, dataset storage and SQLite/WAL storage. Use `--near-candidates` to change the bounded LSH candidate limit. Timing includes source generation only outside the measured processing interval; processing timing includes quality checks, tokenisation, deduplication, JSONL writes, hashing and publication.

The reported Python allocation peak excludes native SQLite allocations and process RSS. Results are hardware/filesystem/Python/SQLite dependent. The CI test workflow runs the 10,000- and 100,000-record profiles on Python 3.12 with an eight-candidate-per-band limit, and records the resulting measurements in the Actions log. The script separately measures pipeline throughput, isolated deduplication throughput, replay recovery time and index/storage growth. The script does not impose arbitrary pass/fail throughput targets. One-million-record runs remain opt-in and may require substantial time, disk space and memory. No benchmark result should be quoted until the command has actually run on a named environment; projections must be labelled separately.


### Streaming curriculum sampling

Curriculum sampling now accepts an iterable rather than requiring a fully materialised sequence. It uses deterministic per-category reservoir sampling and keeps no more than the allocated token budget in candidate records per category. Memory therefore scales with the configured token budget rather than the number of corpus records. The output is reproducible for a fixed input order, weights and seed; it is a weighted sample, not an optimisation guarantee for maximising the number of selected records.


The processor rejects using the same duplicate-index object or SQLite database for training and final held-out records. This prevents a training deduplication query from being influenced by protected evaluation examples. The default in-memory held-out index is not durable across process restarts; configure a separate SQLite database when persistent held-out duplicate tracking is required. The evaluation process must not pass its held-out index to the training process.
