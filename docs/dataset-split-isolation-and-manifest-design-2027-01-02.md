# Dataset split isolation and manifest design — 2027-01-02

**Status: design only.** No source has been approved, no data has been acquired or processed, and no split assignment has been made. This document defines the required four-partition contract for future approved datasets.

## 1. Partition semantics

| Partition | Purpose | Permitted use | Prohibited use |
|---|---|---|---|
| train | Examples used for gradient updates. | Model optimisation and training diagnostics. | Final evaluation; repeated manual selection based on held-out performance. |
| train-validation | Examples excluded from gradient updates but evaluated during training. | Periodic validation loss, overfitting checks, early stopping and training-run diagnostics. | Gradient updates; repeated architecture/hyperparameter tuning intended to optimise the final benchmark. |
| dev | Development/evaluation set used after training checkpoints are produced. | Checkpoint selection, ablations, prompt/decoding development and error analysis. | Gradient updates; reporting as the final unbiased result. |
| final-held-out | Sealed evaluation set reserved for final reporting. | One governed final evaluation after model/configuration decisions are frozen. | Training, prompt development, data filtering, hyperparameter tuning, repeated checkpoint selection or interactive inspection of examples. |

The four partitions are distinct. Do not collapse train-validation and dev into one set, and never use final-held-out as a second dev set.

## 2. Group before splitting

The split unit is the highest-level unit whose members could leak information across partitions. Determine and persist group IDs before assigning any record.

| Source/data shape | Required grouping unit |
|---|---|
| Multi-turn conversations (OASST1, Taskmaster, future dialogue sources) | Entire conversation/tree, including all parent/child messages, assistant/user turns and sibling branches. |
| Instruction/response data (Dolly and similar) | Original instruction, all paraphrases/variants, generated responses and linked source prompt. |
| Tatoeba sentences | Exact/near-duplicate sentence cluster and translation-family cluster; keep all translations and linked variants in one partition. |
| EEBO-TCP / books / legislation / EUR-Lex | Underlying work or legal instrument, edition/version and related transcriptions; do not place chapters or versions of the same work in different partitions. |
| Technical documentation | Canonical page/section family across language variants and adjacent version snapshots; related code examples and prose stay together even if code is later excluded. |
| Duplicates and near-duplicates | Canonical content cluster, including normalized exact duplicates and detected near-duplicates. |
| Contributor/session-derived material | Pseudonymous contributor/session group where lawful and available; never expose direct identifiers in manifests. |

If the correct grouping unit is unknown, quarantine the affected records; do not fall back to row-level random splitting.

## 3. Assignment procedure

1. Freeze the exact approved source manifest, source revisions, subset rules and exclusion rules.
2. Validate rights, provenance, privacy, safety and removal status before any split.
3. Normalize only under a versioned, documented normalization policy; retain raw-source hashes and transformation lineage.
4. Detect exact duplicates and near-duplicates before assignment. Resolve canonical groups without discarding provenance.
5. Build stable group IDs using source identity plus canonical group identity. Use keyed/pseudonymous identifiers for sensitive contributor/session groups; do not put raw identifiers in public manifests.
6. Choose and record a deterministic seed and a group-aware assignment algorithm. Ratios and stratification targets remain **TBD** until the approved source mix, language distribution and token counts are known; do not invent fixed percentages now.
7. Stratify at group level where appropriate by language, source family, task type, dialogue/tree size and other non-sensitive attributes. Stratification must never split a group.
8. Assign groups to train, train-validation, dev and final-held-out. Preserve a frozen final-held-out assignment; any reallocation requires a new dataset version and documented approval.
9. Verify partition and group disjointness, duplicate isolation, source-revision pinning, language coverage, counts and token totals before publishing manifests.
10. Store the resulting manifests and data only in the private data root outside Git. Commit the schema, design, code and non-sensitive aggregate reports—not generated dataset rows, text, manifests containing sensitive identifiers, checkpoints or model outputs.

## 4. Manifest contract

Create four separate private manifests, one per partition:

- `train.jsonl`
- `train-validation.jsonl`
- `dev.jsonl`
- `final-held-out.jsonl`

Each row should contain metadata only, not copied source text:

| Field | Meaning |
|---|---|
| example_id | Stable opaque ID for the approved example. |
| group_id | Stable opaque ID for the highest-level split group. |
| source_id | Project source-register ID. |
| source_revision | Immutable source commit, release, DOI/version or export snapshot. |
| source_subset | Exact approved subset/filter identifier. |
| source_record_id | Original source record identifier, pseudonymised if required. |
| source_license_id | Exact licence/terms record reviewed for this source subset. |
| provenance_ref | Non-sensitive pointer to source page/section/record lineage. |
| language | Validated language code plus original raw code retained in private metadata when needed. |
| content_hash | SHA-256 of canonical content; do not include content itself in the manifest. |
| record_type | Dialogue, sentence, instruction/response, glossary entry, documentation section, etc. |
| split | One of train, train-validation, dev, final-held-out. |
| split_seed | Frozen seed used for the dataset version. |
| assignment_version | Split algorithm/configuration version. |
| exclusion_state | Included, quarantined or excluded, with a controlled reason code. |
| rights_review_id | Link to the exact source/subset rights decision. |
| deletion_state | Current source deletion/withdrawal state where applicable. |

Do not place raw participant IDs, email addresses, names, precise locations, or unredacted personal data in manifests. If source deletion or withdrawal is signalled, all linked records and derived copies must be traced and removed or quarantined according to the approved policy.

## 5. Isolation and leakage tests

A future implementation must fail closed unless all checks pass:

- Pairwise disjoint example IDs across the four manifests.
- Pairwise disjoint group IDs across the four manifests.
- No duplicate/near-duplicate cluster crosses partitions.
- No conversation tree, instruction family, translation family, work/edition or documentation page family crosses partitions.
- Every record maps to one exact approved source revision, subset and rights review.
- No unapproved, unlicensed, deleted, withdrawn, unresolved-language or quarantined record appears in any partition.
- Final-held-out manifest and data are inaccessible to training jobs and routine development tooling.
- Rebuilding with the same inputs, algorithm version and seed produces identical manifests and hashes.
- Aggregate counts and token totals reconcile with the source and partition manifests.
- The final-held-out evaluation procedure is versioned and logged; any access for debugging or tuning invalidates its sealed status and requires a new held-out version.

## 6. Source-specific constraints already identified

- OASST1: keep entire conversation trees together; exclude deleted messages and descendants according to verified source semantics; quarantine unresolved PII/safety cases.
- Taskmaster-2: keep complete dialogues together; source remains on hold pending participant notice, consent/debriefing, privacy and withdrawal evidence.
- Dolly: keep each instruction/response pair and source lineage together; preserve CC BY-SA attribution/ShareAlike analysis.
- Tatoeba: keep translation families and near-duplicate sentences together; retain original language code and distinguish unknown/unresolved codes.
- EEBO-TCP: group by work/edition and preserve release IDs; no assignment until F ∩ R ∩ P eligibility is implemented and verified.
- Documentation/books/legal sources: group by canonical page/section/work and version family; do not split adjacent versions or derived translations across partitions.

## 7. Current state and approval boundary

- No partition has been created.
- No ratios, seed or assignment algorithm have been selected.
- No source is approved for acquisition.
- No source data has been sampled, tokenised or assigned to train/train-validation/dev/final-held-out.
- This design does not authorise data acquisition, transformation, splitting, training, evaluation or access to final-held-out data.

**Next gate:** after exact source approvals and separately authorised acquisition, inspect the approved data's structure and distributions, then choose and test group-aware ratios and assignment configuration. Do not perform that inspection or assignment before approval.
