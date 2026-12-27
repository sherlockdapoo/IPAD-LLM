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

Exact duplicates use normalised-text SHA-256. Near-duplicate candidates use 64-bit SimHash locality-sensitive bands and exact Hamming verification. This is a heuristic, not semantic deduplication. Training, training-validation and development records share the non-held-out index for cross-source checks. Final held-out records use a separate index and never enter the training duplicate database. SQLiteDuplicateIndex provides a persistent disk-backed exact-hash and LSH index; its candidate query is bounded per band and fails closed on overflow; it remains a heuristic. Very large corpora still need sharding, capacity planning and profiling.

The rules are intentionally transparent and explainable. They do not reliably identify factual contradictions, all low-quality generated text, all PII, or every safety-policy violation. Human review and more capable classifiers remain necessary before large-scale ingestion.

## Split integrity

The system names four separate groups: training, training_validation, development_benchmarks, and final_held_out. Split ratios and seed are configuration, not fixed category proportions. A stable hash of a group identifier assigns all records from one conversation/group to the same split. Sources that are intrinsically benchmark or held-out sources can pin fixed_split to development_benchmarks or final_held_out, preventing their records from being randomly assigned to training. Each processed record carries its split, source revision, tokenizer revision and source/category identifiers.

General-purpose training readers reject the final held-out split. A separate evaluation reader requires a named evaluation run and explicit isolation acknowledgement, verifies the held-out file hash and records access. Held-out files use owner-only permissions, and general analytics does not open their contents. These are application-level controls, not an operating-system security boundary: same-user processes can still read them. Use a separate OS identity and storage permission boundary before real evaluation. Development benchmarks can be repeatedly observed and must be tracked as such.

## Tokenisation and model independence

The processor validates the existing tokenizer revision and 8,192-entry vocabulary. The configured sequence length is independent of model architecture and defaults to the current 512-token context. Long records are split into overlapping or non-overlapping token chunks according to configuration; no content is silently truncated. Token IDs and their tokenizer revision are stored in each example. Reuse with a future tokenizer requires re-tokenisation; reuse with a compatible unchanged tokenizer is possible. Model configuration is intentionally not embedded in corpus identity, so the same corpus can support multiple model sizes and context lengths.

## Immutable versions and recovery

A version includes source revision, licence metadata, raw-file SHA-256, processing configuration and fingerprint, tokenizer revision, timestamp, software version, statistics and per-file hashes. Processing writes to a sibling staging directory, holds an exclusive lock, hashes the source before processing, and publishes only a complete version using atomic no-replace directory promotion. Existing versions are never overwritten.

Incomplete staging output is not published as a completed version. For SQLite-backed imports, a durable sidecar journal coordinates staging, no-replace promotion and index commitment; recovery validates the published version and replays deduplication state idempotently. Interrupted imports that have not published still restart from the beginning of the pinned source: durable byte-offset checkpoints and in-file resume are not implemented.

## Analytics

`read_analytics` reads only completed manifests, verifies the exact JSONL inventory and hashes of non-held-out artifacts, and checks the held-out file's size without opening its contents. It exposes source/accepted/rejected/duplicate counts, tokens, per-category tokens, split counts, rejection reasons, average sequence length and storage bytes. The dedicated evaluation reader verifies the held-out hash and audits access. No actual corpus has been processed in this phase.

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
- Duplicate indexes support processing transactions. Training/validation/development records and final-held-out records use separate indexes. SQLite-backed publication uses a durable sidecar journal and idempotent recovery; SQLite uses explicit write transactions, while in-memory indexes record per-transaction mutations for rollback.
- Non-held-out exact duplicate records retain split provenance. Reuse of the same content across non-held-out split groups is recorded as a conflicting split duplicate and rejected. Held-out data is deliberately excluded from the training index; this reduces evaluation leakage but does not replace semantic benchmark-contamination analysis.
- Curriculum plans bind dataset version identifiers, token budget, sequence length and seed. Sampling accepts iterables and uses deterministic per-category reservoirs bounded by allocated token budgets. It is reproducible for a fixed record order, weights and seed; curriculum quality has not been experimentally evaluated.
- Fine-grained restart from a durable byte-offset checkpoint is not yet implemented. Failed pre-publication processing restarts from the pinned source; partial staging is discarded and the duplicate-index transaction rolls back.
- Held-out file permissions and audit logging reduce accidental access, but they do not protect against another process running as the same OS identity. Use separate filesystem ownership and permissions before real evaluation.


### Adapter coverage and recovery boundary

The adapter registry currently implements two streaming JSONL shapes:

- Text JSONL: rows with a stable identifier and string text/content.
- Messages JSONL: rows with a non-empty messages array; role/from and content/value aliases are normalised.

These are reusable format adapters, not dataset approvals or complete upstream-specific integrations. In particular, OpenAssistant parent/child message-tree reconstruction, Parquet/Arrow readers, and any source-specific field mapping remain unimplemented until exact dataset subsets are selected and reviewed. Unsupported formats fail explicitly rather than being guessed.

SQLite WAL recovery rolls back an uncommitted transaction after process termination. The sidecar journal covers the cross-resource window after directory promotion and before SQLite commit: recovery verifies the published version and idempotently reconstructs the matching index. A journal that refers to a missing published version fails closed because index state may already have committed.

The processor re-hashes the input after streaming and refuses publication if the bytes changed during processing. Failed runs discard staging and can be retried from the same pinned input; resumable byte-offset checkpoints are not implemented.

No representative real-corpus profile has been run. CI runs synthetic 10,000- and 100,000-record workloads and reports pipeline, isolated deduplication and index-replay throughput. The current SQLite write transaction serialises concurrent import writers for the duration of an import, favouring consistency over parallel ingestion. Benchmark on the target laptop/storage before changing that trade-off.


## Split integrity and audit details

Group assignments are stable across sources and persisted as SHA-256 group identifiers with their split. Reusing a conversation/group identifier under a different split is rejected even when the record text differs. Exact and near-duplicate content also carries split provenance; conflicting split reuse is rejected. Records include a hashed group identifier and whether their split was assigned by a pinned source rule or the stable group-hash policy.

Sources marked evaluation-only must be explicitly pinned to development benchmarks or final held-out evaluation; they cannot be assigned to training or training-validation. This is a metadata guard and depends on the source reviewer correctly marking benchmark/evaluation sources.

The analytics reader rejects unexpected files, symbolic links, unsafe inventory paths and malformed file-integrity metadata. It does not open final held-out content; its integrity hash is checked only by the dedicated evaluation reader or a separately configured held-out-index recovery operation.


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

SQLite continues to use WAL mode, explicit write transactions, full synchronous commit durability and a 30-second busy timeout. Its writer transaction still spans an import, so concurrent writers are serialised for the duration of processing. LSH candidate retrieval batches all eight bands into one SQL statement per record, using eight indexed subqueries with an independent SQL `LIMIT` for each band. `database_metrics()` reports row/page counts, database bytes, candidate-query and candidate-row counts, writer-lock wait and transaction duration. It does not replace host-level I/O or RSS profiling, and no concurrency throughput improvement is claimed.

### Benchmark contamination interface

`ipad_llm.contamination` provides a deterministic, dependency-free screening interface. It indexes explicitly supplied development-benchmark questions, answers and passages; it can flag known benchmark identifiers, normalised exact matches and high-overlap token n-grams. Matches include method labels, overlap score, hashes and a bounded candidate preview so reviewers can adjudicate likely false positives.

The detector refuses benchmark references not marked as development benchmarks and refuses corpus candidates marked `final_held_out`. It does not load final held-out answers. It does not understand meaning: token n-gram overlap can catch some lightly reworded questions, answers and passages, but cannot reliably identify deep paraphrases or conceptually equivalent content. It is a review queue generator, not proof of contamination or independence. No embedding model, external service or model download is used.

### Synthetic performance measurement

Run the opt-in synthetic benchmark from the repository root:

```bash
uv run python scripts/benchmark_dataset_engine.py --records 10000 100000 1000000
```

The script generates local synthetic JSONL only and reports elapsed time, records/s, tokens/s, Python `tracemalloc` peak, SQLite row/page metrics, dataset storage and SQLite/WAL storage. Use `--near-candidates` to change the bounded LSH candidate limit. Timing includes quality checks, tokenisation, deduplication, JSONL writes, hashing and publication; source generation is outside the measured processing interval.

#### Latest verified PR benchmark measurements

The latest completed pull-request-triggered post-optimisation benchmark is from GitHub Actions run **52129955952**, job **Tests (Python 3.12)** (job ID **161194201073**), on PR head commit `9f43635216c735f51c8a359d6ffbc55b6f979d8d`. The job log identifies CPython **3.12.16** on a GitHub-hosted Linux runner.

| Synthetic records | Elapsed processing time | Records/s | Tokens/s | Python tracemalloc peak |
|---:|---:|---:|---:|---:|
| 10,000 | 56.138765 s | 178.130 | 6,412.681 | 3,427,771 bytes |
| 100,000 | 586.708514 s | 170.442 | 6,135.926 | 14,291,875 bytes |

For the 100,000-record workload, the pre-batching baseline was 928.11 seconds and 107.75 records/s (3,879 tokens/s). Against that baseline, the latest measured result is approximately **58.2% higher in records/s** and takes approximately **36.8% less processing time**. For 10,000 records, the prior baseline was 91.04 seconds and 109.84 records/s (3,954 tokens/s); the latest run is approximately **62.2% higher in records/s** and takes approximately **38.3% less processing time**. These are comparisons between synthetic runs, not guarantees for real corpora or other hardware.

The 100,000-record benchmark reports 1,106,518,431 bytes of total benchmark storage. This total aggregates the generated dataset and separate SQLite/index benchmark artifacts (including primary, isolated deduplication and recovery databases); it is **not** the storage requirement of one production dataset import. The 10,000-record run reports 110,341,886 bytes on the same aggregate basis.

These measurements use synthetic data only and are specific to one GitHub-hosted Linux environment and Python 3.12.16. Python `tracemalloc` excludes native SQLite allocations and process RSS. Timing includes JSONL writing, tokenisation, quality checks, deduplication and publication, while source generation is outside the measured interval. Results depend on host hardware, filesystem, Python and SQLite versions; they do not establish laptop or real-corpus performance. No representative real-corpus profile has been run. The CI workflow runs the 10,000- and 100,000-record profiles with an eight-candidate-per-band LSH limit. The script also reports isolated deduplication throughput, recovery replay time and index/storage growth. One-million-record runs remain opt-in and may require substantial time, disk space and memory.

### Streaming curriculum sampling

Curriculum sampling now accepts an iterable rather than requiring a fully materialised sequence. It uses deterministic per-category reservoir sampling and keeps no more than the allocated token budget in candidate records per category. Memory therefore scales with the configured token budget rather than the number of corpus records. The output is reproducible for a fixed input order, weights and seed; it is a weighted sample, not an optimisation guarantee for maximising the number of selected records.


The processor rejects using the same duplicate-index object or SQLite database for training and final held-out records. This prevents a training deduplication query from being influenced by protected evaluation examples. The default in-memory held-out index is not durable across process restarts; configure a separate SQLite database when persistent held-out duplicate tracking is required. The evaluation process must not pass its held-out index to the training process.

## PR #4 cross-platform hardening

See [PR #4 hardening](pr4-hardening.md) for the Windows ACL model, write-through publication semantics, cross-split fingerprint audit, near-duplicate candidate overflow policy, benchmark methodology and remaining platform limitations. Windows ACL enforcement is fail-closed and is not described as protection from local administrators or compromise of the current account. Windows directory durability is not claimed to be POSIX-equivalent; critical renames use write-through Win32 operations and publication journals remain replayable.
