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
- Duplicate indexes support processing transactions. Training/validation/development records and final-held-out records use separate content indexes. A dedicated SQLite `GroupAssignmentRegistry` is the single persistent authority for hashed group-to-split assignments; the pipeline never writes assignments into either content index. SQLite-backed publication uses a durable sidecar journal and idempotent recovery; SQLite uses explicit write transactions, while in-memory indexes record per-transaction mutations for rollback.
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

No representative real-corpus profile has been run. The separate `Dataset scalability` GitHub Actions workflow runs synthetic 10,000- and 100,000-record workloads and reports pipeline, isolated deduplication and index-replay throughput. It runs manually on demand and automatically for pull requests or pushes that change the dataset engine, benchmark scripts, tests or the extended workflow. Routine unit/integration CI does not repeat these expensive profiles on every push. The current SQLite write transaction serialises concurrent import writers for the duration of an import, favouring consistency over parallel ingestion. Benchmark on the target laptop/storage before changing that trade-off.


## Split integrity and audit details

Group assignments are stable across sources and persisted as SHA-256 group identifiers with their split. Reusing a conversation/group identifier under a different split is rejected even when the record text differs. Exact and near-duplicate content also carries split provenance; conflicting split reuse is rejected. Records include a hashed group identifier and whether their split was assigned by a pinned source rule or the stable group-hash policy.

Sources marked evaluation-only must be explicitly pinned to development benchmarks or final held-out evaluation; they cannot be assigned to training or training-validation. This is a metadata guard and depends on the source reviewer correctly marking benchmark/evaluation sources.

The analytics reader rejects unexpected files, symbolic links, unsafe inventory paths and malformed file-integrity metadata. It does not open final held-out content; its integrity hash is checked only by the dedicated evaluation reader or a separately configured held-out-index recovery operation.


## Targeted reliability and scalability improvements

### Group assignment registry and durable publication journal

Each output root contains `.group-assignment-registry.sqlite` unless a registry path is explicitly injected. The registry stores SHA-256 group hashes and split names, uses WAL with `synchronous=FULL`, and performs assignment checks and inserts in `BEGIN IMMEDIATE` transactions. Same-split registration is idempotent; a different split for an existing hash fails atomically. Raw group IDs are not written to this database.

At startup and before journal recovery, the registry imports legacy assignment rows from the configured duplicate indexes in one registry transaction. The source indexes are never modified or deleted. Repeated migration is safe. If legacy rows or the registry disagree about a group, migration fails closed and leaves all source databases intact for review. The explicit registry path is journalled; recovery with a different path fails closed.

Publication uses a durable sidecar transaction journal in the source/version directory:

1. Process records into a sibling staging directory while the registry and both SQLite deduplication transactions are active.
2. Close output streams, hash every staged JSONL file, verify the source has not changed, and fsync staged files and the staging directory.
3. Atomically write and fsync a `prepared` journal containing the operation identity, destination, staging path, source hash, processing-configuration fingerprint and all three database identities.
4. Promote the completed staging directory with the existing no-replace rename, fsync the parent directory, and atomically advance the journal to `published`.
5. Commit the training content index, held-out content index and group registry, then remove the journal and fsync its parent directory.

The published `group-assignments.jsonl` ledger contains only hashed IDs and split names for newly registered groups, including groups whose content was rejected as a duplicate. It is included in the manifest and secured with the staging directory. This lets recovery restore assignment state that cannot be inferred from accepted output records alone.

The journal is deliberately separate from SQLite: a filesystem rename and three database commits are not one atomic transaction. After a complete destination is validated, recovery replays each content split only into its matching content index and restores group assignments only into the registry. The legacy group tables in content indexes are neither used by the pipeline nor populated during recovery. Inserts are idempotent, so recovery safely handles termination after zero, one or two of the three commits, as well as after all commits but before journal cleanup. If any target commit fails, the journal remains for another replay. If the destination does not exist, recovery discards the abandoned staging directory and journal because all active transactions roll back on process termination.

This covers process termination before promotion, after promotion but before or between database commits, and after all commits but before journal cleanup, provided the same dataset root, registry and persistent content indexes are available for recovery. An invalid or ambiguous journal fails closed and requires operator investigation; recovery does not delete a published version whose integrity check fails. In-memory content indexes remain process-local and cannot provide cross-process content recovery. Recovery checks the recorded lock owner and skips journals belonging to an active process; locks on another host or with unreadable metadata fail closed. A dead same-host PID is treated as stale and its journal is reconciled before the next import. Legacy published versions without the hashed assignment ledger cannot recover assignments that were not recorded in content rows; an associated journal therefore fails closed instead of silently losing those assignments.

### Processing checkpoints

This round does **not** add byte-offset resume checkpoints. Recovery reconciles publication and deduplication state, but an interrupted import that never published still restarts processing from the beginning of the pinned source. JSONL.GZ and arbitrary adapter resume boundaries remain unsupported. The source hash and configuration fingerprint are journalled so recovery cannot silently attach an unrelated operation to a published version.

### Held-out handling and audit

The final held-out JSONL file is created with owner-only file permissions (`0600`) inside a private staging directory. Training readers reject symbolic-link split files and symbolic-link version directories. General analytics verifies the held-out file inventory and size without opening its contents. Publication recovery also avoids hashing held-out contents through the training path; only a separately configured held-out index replays held-out deduplication metadata. The explicit evaluation reader appends and fsyncs a separate access event containing the evaluation-run ID, dataset version, held-out file hash and timestamp before yielding records.

These controls reduce accidental exposure and provide an audit trail, but they are **not a security boundary against another process running as the same operating-system user**. The application still stores split files in one version directory. Before real held-out evaluation, place the final evaluation data in separately permissioned storage owned by a dedicated OS identity or service, and give the training process no read permission. The application does not claim to enforce that deployment boundary itself.

### Deduplication memory and SQLite behaviour

The in-memory index now records only per-transaction mutations for rollback rather than copying its complete exact, group, LSH and shingle structures at transaction start. Rollback cost and temporary memory therefore scale with the current import's mutations rather than the entire pre-existing index.

SQLite continues to use WAL mode, explicit write transactions, full synchronous commit durability and a 30-second busy timeout. Its writer transaction still spans an import, so concurrent writers are serialised for the duration of processing. LSH candidate retrieval partitions each 64-bit SimHash signature into four 16-bit bands and batches the four band lookups into one SQL statement per record. For the configured Hamming radius of seven, one-bit multi-probe retrieval checks each exact band value and its one-bit neighbours; exact Hamming distance and shingle overlap are then verified. The per-band candidate ceiling is enforced independently for each band. `database_metrics()` reports row/page counts, database bytes, candidate-query and candidate-row counts, writer-lock wait and transaction duration. It does not replace host-level I/O or RSS profiling, and no concurrency throughput improvement is claimed.

### Benchmark contamination interface

`ipad_llm.contamination` provides a deterministic, dependency-free screening interface. It indexes explicitly supplied development-benchmark questions, answers and passages; it can flag known benchmark identifiers, normalised exact matches and high-overlap token n-grams. Matches include method labels, overlap score, hashes and a bounded candidate preview so reviewers can adjudicate likely false positives.

The detector refuses benchmark references not marked as development benchmarks and refuses corpus candidates marked `final_held_out`. It does not load final held-out answers. It does not understand meaning: token n-gram overlap can catch some lightly reworded questions, answers and passages, but cannot reliably identify deep paraphrases or conceptually equivalent content. It is a review queue generator, not proof of contamination or independence. No embedding model, external service or model download is used.

### Synthetic performance measurement

Run the opt-in synthetic benchmark from the repository root:

```bash
uv run python scripts/benchmark_dataset_engine.py --records 10000 100000 --near-candidates 512
```

The script generates local synthetic JSONL only and reports elapsed time, records/s, tokens/s, Python `tracemalloc` peak, process peak RSS where supported, SQLite/index metrics, storage and recovery replay throughput. The CI dataset-engine profile explicitly uses `--near-candidates 512`, which sets the candidate ceiling to 512 records per LSH band for this workload. The `ProcessingConfig.max_duplicate_candidates_per_band` default is also 512; the in-memory and SQLite duplicate indexes enforce the configured per-band ceiling. Timing includes quality checks, tokenisation, deduplication, JSONL writes, hashing and publication; source generation is outside the measured processing interval. The one-million-record profile is opt-in and was not part of the cited CI measurements.

#### Verified cross-platform CI benchmark measurements

The paired Ubuntu/Windows benchmark is from GitHub Actions [Tests run 52139385829](https://github.com/sherlockdapoo/IPAD-LLM/actions/runs/52139385829). The benchmark source commit and PR head tested by that run was `e22ce1d8d7fdd3f3a4d2f5733ed620261a9642ff`. This is the benchmark/code commit, not the later documentation-only PR head `e48c7ea88d4703080a475b1e2d0565462c4fc5b6`; the benchmark results below must not be described as having been run on that later documentation commit.

The dataset-engine profile used synthetic JSONL, a controlled 1% near-duplicate rate, 10,000 and 100,000 records, and a 512-candidate ceiling per LSH band. The measured processing interval includes JSONL writing, tokenisation, quality checks, deduplication and publication. Source generation is outside the measured interval.

##### Dataset-engine throughput and memory

| Platform / records | Elapsed | Records/s | Tokens/s | Python peak | Process peak RSS | Recovery replay |
|---|---:|---:|---:|---:|---:|---:|
| Ubuntu / 10k | 52.309 s | 191.172 | 6,882.179 | 3.40 MB | 34.34 MB | 0.467 s; 21,007 records/s |
| Windows / 10k | 57.273 s | 174.602 | 6,285.666 | 3.42 MB | 34.62 MB | 1.094 s; 8,967 records/s |
| Ubuntu / 100k | 678.572 s | 147.368 | 5,305.261 | 15.19 MB | 59.89 MB | 8.005 s; 12,234 records/s |
| Windows / 100k | 794.220 s | 125.910 | 4,532.748 | 15.21 MB | 38.30 MB | 18.597 s; 5,266 records/s |

Python peak is measured by `tracemalloc`; process peak RSS is the platform process high-water mark and includes native allocations. These are different measurements. RSS values are not a controlled cross-OS memory comparison because runner environments and measurement APIs differ.

##### SQLite and deduplication profile

| Platform / records | SQLite | Transaction time | Dedup-only time | Dedup records/s | SQLite DB size |
|---|---:|---:|---:|---:|---:|
| Ubuntu / 10k | 3.46.1 | 3.909 s | 3.914 s | 2,555.126 | 23.38 MB |
| Windows / 10k | 3.49.1 | 6.002 s | 6.046 s | 1,653.914 | 23.38 MB |
| Ubuntu / 100k | 3.46.1 | 121.088 s | 121.119 s | 825.631 | 235.13 MB |
| Windows / 100k | 3.49.1 | 207.418 s | 207.502 s | 481.923 | 235.13 MB |

SQLite transaction time covers the benchmark's deduplication write transaction; it is not a standalone database microbenchmark. The 100k workload returned about 10 million LSH candidate rows, so candidate verification and SQLite query work dominate this synthetic workload.

The 10k profile processed 360,000 tokens; the 100k profile processed 3,600,000 tokens on each platform. All requested records were accepted. The separate precision/recall microbenchmark uses a 10,000 candidate ceiling; that setting is not the dataset-engine profile's 512-per-band ceiling.

##### Synthetic precision/recall

| Metric | Ubuntu | Windows |
|---|---:|---:|
| True positives | 100 | 100 |
| False positives | 0 | 0 |
| False negatives | 0 | 0 |
| True negatives | 100 | 100 |
| Precision | 1.000 | 1.000 |
| Recall | 1.000 | 1.000 |
| F1 | 1.000 | 1.000 |
| False-positive rate | 0.000 | 0.000 |
| Queries/s | 866.490 | 908.621 |
| Elapsed | 0.231 s | 0.220 s |

The deterministic generator used seed `20261227`, 100 positive pairs and 100 negative pairs, 128 tokens per record, exactly one token mutation per positive, and a 50% known-duplicate query rate. These are deliberately controlled synthetic results, not a representative corpus or a statistically meaningful production recall estimate.

##### Candidate limits and interpretation

The default candidate ceiling is 512 per LSH band for the dataset-engine profile. The separate precision/recall microbenchmark uses `candidate_limit=10000` so its small controlled test set does not trigger the resource guard. If a candidate bucket exceeds its configured ceiling, the index raises `DuplicateIndexCapacityError` and aborts the comparison; it does not silently truncate candidates or report an incomplete comparison as complete. This is a fail-closed resource limit, not a recall-preserving sampling mechanism.

The 64-bit signature is divided into four 16-bit bands. One-bit multi-probe retrieval supports candidate generation through Hamming radius seven; exact Hamming distance and shingle Jaccard verification follow. The synthetic precision/recall result does not establish semantic duplicate recall, and the Jaccard stage can still miss semantically related content with insufficient shingle overlap.

The paired benchmark's Ubuntu and Windows results are not controlled hardware comparisons. Python patch versions differ (Ubuntu 3.12.16; Windows 3.12.10), as do SQLite versions (3.46.1 and 3.49.1), hosted runner hardware, storage, filesystem and runner contention. The Windows slowdown in SQLite/deduplication and recovery is observed in this run but cannot be attributed to the operating system alone. The 100k profile is materially slower than 10k and has a large candidate-row workload; profile representative data and qualify the workload on the target laptop before real ingestion.

All results in this section are synthetic. They do not demonstrate real-world duplicate recall, representative-corpus throughput, target-laptop performance, model quality or training progress. No real dataset was downloaded or processed for these measurements.

### Streaming curriculum sampling

Curriculum sampling now accepts an iterable rather than requiring a fully materialised sequence. It uses deterministic per-category reservoir sampling and keeps no more than the allocated token budget in candidate records per category. Memory therefore scales with the configured token budget rather than the number of corpus records. The output is reproducible for a fixed input order, weights and seed; it is a weighted sample, not an optimisation guarantee for maximising the number of selected records.


The processor rejects using the same duplicate-index object or SQLite database for training and final held-out records. This prevents a training deduplication query from being influenced by protected evaluation examples. The default in-memory held-out index is not durable across process restarts; configure a separate SQLite database when persistent held-out duplicate tracking is required. The evaluation process must not pass its held-out index to the training process.

## PR #4 cross-platform hardening

See [PR #4 hardening](pr4-hardening.md) for the Windows ACL model, write-through publication semantics, cross-split fingerprint audit, near-duplicate candidate overflow policy, benchmark methodology and remaining platform limitations. Windows ACL enforcement is fail-closed and is not described as protection from local administrators or compromise of the current account. Windows directory durability is not claimed to be POSIX-equivalent; critical renames use write-through Win32 operations and publication journals remain replayable.
