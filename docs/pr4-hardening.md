# PR #4 hardening and cross-platform validation

## Scope

This work hardens the existing Phase 3 dataset branch. It does not change the model, tokenizer, inference path, checkpoints, training configuration, or training state. All benchmarks and tests use synthetic data only.

## Windows security

On Windows, dataset staging directories and final held-out files are secured with an explicit DACL for the current user SID. The helper uses `whoami` to obtain the SID and `icacls` to reset inherited ACL state, disable inheritance, grant the current SID full control, and verify the resulting ACE set. It uses the `/L` option and rejects symlinks/reparse points in the inspected path. If the ACL cannot be established and verified, processing fails closed before writing dataset records.

The staging directory is secured before split files are created. The final held-out file receives a separately verified explicit ACL before publication. The implementation does not claim protection against local administrators, SYSTEM, backup operators, offline disk access, compromise of the current account, or malicious filesystem races outside the application process. NTFS ACLs are not equivalent to POSIX mode bits; the code verifies the DACL it requested rather than describing it as universally owner-only access.

The authoritative group-assignment registry lives in a dedicated private directory under the dataset output root. Its directory rejects symlink/reparse-point path components and is restricted to the current user on Windows; SQLite database and sidecar files inherit that directory ACL. POSIX registry directories must have no group or other permissions, and the database file is mode `0600`. Legacy registry contents are copied into the new location transactionally and the original database is retained. Legacy duplicate-index assignments are re-read under SQLite write locks on every reconciliation, so the migration marker does not suppress later assignments. A conflicting assignment aborts reconciliation without altering a source index.

On POSIX, the existing private staging directory and held-out file modes remain in place. The Windows ACL path does not weaken Linux permissions.

Before final held-out evaluation, POSIX readers and cross-split audits reject symlinked path components, require a private version directory and held-out source file, and recheck the opened held-out file's mode before copying it. This detects permission drift in published artifacts. The path walk is not anchored to directory descriptors, so a hostile same-user process could still race a parent-directory replacement between validation and file open. Snapshot hashing ensures consumed bytes match the manifest; the permission checks are not protection against hostile same-user filesystem races.

The Windows lock-owner liveness check uses `OpenProcess(PROCESS_QUERY_LIMITED_INFORMATION)` and `GetExitCodeProcess`; it does not call `os.kill(pid, 0)`, because Windows defines signal value zero as `CTRL_C_EVENT`. POSIX retains the conventional `os.kill(pid, 0)` existence check. Access-denied Windows process queries are treated as active/unknown, so recovery fails closed.

## Windows publication and durability

Windows file contents are flushed with the existing file-handle `fsync` calls. Critical file replacement and directory promotion use Win32 `MoveFileExW` with `MOVEFILE_WRITE_THROUGH`; no-replace publication omits `MOVEFILE_REPLACE_EXISTING`. A collision therefore fails instead of replacing an existing dataset version.

Windows does not expose a portable Python equivalent of POSIX directory `fsync`. The implementation does not claim identical directory-fsync semantics. It relies on write-through rename operations for critical moves and keeps publication journals recoverable. A stale journal left by an interrupted cleanup is safe to reconcile because replay is idempotent. Filesystem, storage-controller, network-share, and power-loss behaviour still require validation on the actual target volume; GitHub-hosted Windows CI is not a substitute for laptop/storage qualification.

## Cross-split fingerprint audit

`ipad_llm.cross_split_audit` provides a separate, explicit audit operation. It requires an evaluation-run identifier and an isolation acknowledgement. It verifies the published manifest and hashes for all non-held-out split files plus the held-out file, checks the held-out storage boundary before reading the protected file, and appends an access-audit event.

The audit compares only fingerprints already recorded in chunk-zero dataset records:
- SHA-256 of normalised text for exact matches.
- four 16-bit SimHash bands with one-bit multi-probe retrieval for candidate generation.
- Hamming distance and hashed 3-word shingles for near-match verification.

The audit output contains hashed record/source identifiers, match method, similarity and Hamming distance. It never emits held-out text, answers, or raw shingle values. It does not modify dataset records, curriculum plans, training parameters, or model state. Findings are a separate audit artefact and must not be fed into curriculum selection or model tuning.

The audit is deterministic fingerprint screening, not semantic deduplication. Deep paraphrases and conceptually equivalent content can be missed. Dense LSH buckets above the configured candidate limit abort the audit instead of returning an incomplete result. The current implementation materialises fingerprint metadata in memory; it is intended for controlled corpora and requires a disk-backed/sharded audit index before very large corpora.

## Near-duplicate candidate limits and recall

The in-memory index now applies its candidate bound to the number of candidate records examined for a query, rather than stopping indexing after a global record count. SQLite applies its bound independently to each of the four 16-bit LSH bands after one-bit multi-probe expansion and fetches one row beyond the configured limit to detect overflow.

If any candidate bound is exceeded, `DuplicateIndexCapacityError` aborts the comparison. The engine does not silently truncate candidates and continue as if deduplication were complete. The setting is therefore a resource ceiling with fail-closed behaviour, not a recall-preserving sampling setting.

The contamination scanner also treats `max_matches` as a result ceiling: it continues examining candidates after reaching the ceiling and raises `ContaminationError` if another match is found. A scan only returns normally when its full input has been examined and the returned matches are complete.

The 64-bit signature is partitioned into four 16-bit bands. For a Hamming radius up to seven, at least one band differs by at most one bit, so exact and one-bit-neighbour probes provide a candidate-retrieval guarantee for that signature radius. The final Jaccard threshold can still produce false negatives for semantically related text whose shingle overlap is below threshold. Candidate buckets above the configured limit abort the audit; shingle Jaccard remains a heuristic verification stage. It does not provide semantic recall guarantees.

`scripts/benchmark_dedup_recall.py` evaluates a deterministic synthetic set of one-token mutations and unrelated negative examples. It reports precision, recall, false-positive rate, confusion counts, elapsed time, Python/OS/SQLite versions and the source commit SHA. Results are synthetic and should not be treated as production recall.

## CI and benchmark methodology

The Tests workflow runs the full unit/integration suite on:
- Ubuntu and Windows.
- Python 3.11, 3.12 and 3.13.

Python 3.12 jobs also run the synthetic 10,000/100,000-record dataset-engine profile and the synthetic deduplication precision/recall profile on both operating systems.

The dataset benchmark records the workflow's PR-head commit SHA, Python version, OS/platform, SQLite version, records and tokens processed, duplicate rate, elapsed time, records/s, tokens/s, Python `tracemalloc` peak, process peak RSS where the platform exposes it, SQLite/storage metrics and recovery replay throughput. Linux and Windows results must be reported separately; they are not directly comparable unless the hardware and storage environment are controlled.

### Verified Python 3.12 CI measurements

Workflow: [Tests run 52139385829](https://github.com/sherlockdapoo/IPAD-LLM/actions/runs/52139385829)  
Benchmark source SHA: `e22ce1d8d7fdd3f3a4d2f5733ed620261a9642ff`  
Benchmark settings: synthetic JSONL corpus, 1% controlled near-duplicate rate, 512 candidate ceiling per LSH band, 10,000 and 100,000 requested records. The measured processing time includes JSONL writing, tokenisation, quality checks, deduplication and publication; it is not just the deduplication phase.

#### Dataset engine throughput and memory

| Platform / records | Elapsed | Records/s | Tokens/s | Python peak | Process peak RSS | Recovery replay |
|---|---:|---:|---:|---:|---:|---:|
| Ubuntu / 10k | 52.309 s | 191.172 | 6,882.179 | 3.40 MB | 34.34 MB | 0.467 s; 21,007 records/s |
| Windows / 10k | 57.273 s | 174.602 | 6,285.666 | 3.42 MB | 34.62 MB | 1.094 s; 8,967 records/s |
| Ubuntu / 100k | 678.572 s | 147.368 | 5,305.261 | 15.19 MB | 59.89 MB | 8.005 s; 12,234 records/s |
| Windows / 100k | 794.220 s | 125.910 | 4,532.748 | 15.21 MB | 38.30 MB | 18.597 s; 5,266 records/s |

Memory values are bytes converted to decimal MB. Python peak is measured by `tracemalloc`; process peak RSS is the platform process high-water mark and includes native allocations. These two measurements are not interchangeable. RSS is not a reliable cross-OS comparison of equivalent memory pressure because runner environments and measurement APIs differ.

#### SQLite and deduplication profile

| Platform / records | SQLite | SQLite transaction time | Dedup-only time | Dedup records/s | SQLite DB size |
|---|---:|---:|---:|---:|---:|
| Ubuntu / 10k | 3.46.1 | 3.909 s | 3.914 s | 2,555.126 | 23.38 MB |
| Windows / 10k | 3.49.1 | 6.002 s | 6.046 s | 1,653.914 | 23.38 MB |
| Ubuntu / 100k | 3.46.1 | 121.088 s | 121.119 s | 825.631 | 235.13 MB |
| Windows / 100k | 3.49.1 | 207.418 s | 207.502 s | 481.923 | 235.13 MB |

SQLite transaction time covers the benchmark's deduplication write transaction; it is not a standalone database microbenchmark. The SQLite versions differ between hosted runners. The 100k profile also returns about 10 million LSH candidate rows, so candidate verification and SQLite query work dominate this synthetic workload. The results show a measurable Windows slowdown in this runner configuration, especially in SQLite/deduplication and recovery. They do not establish an OS-only cause: runner hardware, storage, Python patch version (Ubuntu 3.12.16; Windows 3.12.10), SQLite version, filesystem and hosted-runner contention differ.

The 10k profile processed 360,000 tokens; the 100k profile processed 3,600,000 tokens on each platform. All requested records were accepted. The benchmark reports the configured 512 candidate ceiling per band. A dense bucket that exceeds the ceiling aborts the operation rather than silently dropping candidates. The separate precision/recall microbenchmark uses a larger 10,000 candidate ceiling so the small controlled test set does not trigger that resource guard.

#### Synthetic precision/recall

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

The deterministic generator uses seed `20261227`, 100 positive pairs and 100 negative pairs, 128 tokens per record, exactly one token mutation per positive, and a 50% known-duplicate query rate. This is a deliberately controlled synthetic test, not a representative corpus or a statistically meaningful production recall estimate. The measured F1 is calculated from the reported precision and recall.

Candidate overflow is a fail-closed condition, not a false-negative result: the implementation raises `DuplicateIndexCapacityError` when the per-band candidate limit is exceeded. Unit/integration regression tests exercise this behaviour for the in-memory and SQLite paths. The recall microbenchmark's `candidate_limit=10000` is separate from the dataset-engine profile's 512-per-band setting.

#### Reproducibility and interpretation

Both platform runs used the same PR head SHA, benchmark scripts, random seed, record counts, duplicate rate and candidate settings. Their unit/integration suites passed, and both benchmark scripts exited successfully. This establishes repeatability of the benchmark procedure and matching synthetic outcomes across these two CI executions; it does not establish bit-for-bit timing reproducibility or generalise to other machines. Hardware, storage, runner contention, Python patch versions and SQLite versions differ.

The 100k profile is substantially slower than the 10k profile on both systems, and the number of returned candidate rows grows sharply. This is a scalability warning for the current synthetic distribution, not a correctness regression: all records were accepted, benchmark jobs succeeded, and candidate overflow remains fail-closed. Before real corpus ingestion, profile representative data, evaluate sharding/index strategies, and qualify the workload on the target laptop and filesystem. Cross-split audit fingerprint materialisation remains O(N) memory and is a separate known scaling limit.

## Main branch protection

The repository's main branch was observed without branch protection or required status checks during the hardening preflight. The recommended policy is:
- Require a pull request before merging.
- Require CI quality/build checks for Python 3.11, 3.12 and 3.13.
- Require Tests checks for Python 3.11, 3.12 and 3.13 on both Ubuntu and Windows.
- Require the branch to be up to date.
- Block force pushes and branch deletion.
- Include administrators in the policy and avoid routine bypass.

The available GitHub connection in this session exposes repository protection reads but not the administrative write operation needed to configure branch protection. Therefore no repository settings were changed. An owner/admin must apply the policy in GitHub repository settings or through an appropriately authorised administration interface.

## Remaining limitations

- Windows ACL and filesystem behaviour must pass the new Windows CI matrix and still needs validation on the user's actual NTFS volume.
- Windows does not receive POSIX-equivalent directory-fsync semantics; write-through rename and replayable journals are the documented alternative.
- Local administrators/SYSTEM and same-account compromise remain outside the held-out isolation boundary.
- Cross-split fingerprint auditing currently uses in-memory fingerprint collections; very large audits need a disk-backed implementation.
- LSH candidate overflow fails closed; operators may need to adjust the documented cap or shard the audit/index after profiling.
- Fingerprint matching is not semantic contamination detection.
- Synthetic benchmark measurements do not establish real-corpus throughput or model quality.
- No real dataset, training, Phase 4 work, paid infrastructure or deployment is authorised by this PR.
