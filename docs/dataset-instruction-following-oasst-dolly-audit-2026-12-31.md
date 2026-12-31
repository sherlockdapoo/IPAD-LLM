# Dataset discovery addendum — instruction-following and assistant dialogue audit (2026-12-31)

**Scope:** Research-only audit of OpenAssistant OASST1 and Databricks Dolly 15k using their pinned Hugging Face dataset revisions, dataset cards, repository licence files, official project documentation and Dataset Viewer metadata. No records were downloaded or inspected, no datasets were processed or approved, and no split assignments were made.

## 44. OpenAssistant OASST1

**Candidate:** [OpenAssistant/oasst1](https://huggingface.co/datasets/OpenAssistant/oasst1)  
**Inspected repository revision:** `fdf72ae0827c1cda404aff25b6603abec9e3399b`  
**Declared licence:** Apache License 2.0  
**Source collection cutoff:** 12 April 2023

### Provenance and structure

The official dataset card describes a human-generated, human-annotated assistant-style conversation corpus collected through the OpenAssistant website, with more than 13,500 volunteers. It reports 161,443 messages across 35 languages and 461,292 quality ratings. Messages form branching conversation trees; the roles alternate between prompter and assistant. The card distinguishes a full export from a quality-filtered `ready_for_export` subset.

The pinned Hugging Face Dataset Viewer exposes the ready subset as:
- Train: 84,437 messages.
- Validation: 4,401 messages.
- Total: 88,838 messages.
- 18 columns; approximately 41.6 MB of Parquet files.

These figures describe the Viewer-ready subset, not the 161,443-message full export. The card describes 10,364 ready-for-export trees containing 88,838 messages. Preserve this distinction in all future inventory and token-count reports.

The schema includes message and parent IDs, a user identifier, creation date, text, role, language, review/deletion state, rank, synthetic/model provenance, toxicity-related scores, tree identifiers/state, and quality/safety labels. The card reports 71,956 English messages in the full all-message export; that is not a verified English count for the ready subset. Any English-only subset count must be computed from the pinned ready export's `lang` field during a separately authorised processing stage.

### Rights and limitations

- The repository contains an Apache License 2.0 file, the dataset card declares `apache-2.0`, and OpenAssistant's official FAQ explicitly states that its data is released under Apache-2.0 for commercial as well as other use.
- This is stronger evidence than relying on a Hub metadata tag alone. Still preserve the exact pinned revision, licence text, card, upstream source, and source-specific rights evidence in the eventual manifest.
- The collection consists of volunteer-submitted conversational text. The presence of pseudonymous `user_id` values does not prove that message text is free of personal data. The card's review labels include PII and appropriateness-related signals, but those labels are not a guarantee that every record is safe or free of personal information.
- The dataset includes both human and synthetic/model-associated records, indicated by `synthetic` and `model_name`. Do not silently mix them. Retain provenance and decide explicitly whether synthetic assistant messages are in scope.
- It is multilingual and older than the current model era. A general-English corpus should select English records only and measure dialect, topic and conversational-register coverage rather than assuming the full multilingual count is relevant.
- Branching trees contain multiple alternative responses and nested replies. A message-level random split would leak context and near-duplicate branches across splits. Keep complete `message_tree_id` groups together; preserve the upstream validation split as development-only unless a separately approved split policy says otherwise.
- Exclude deleted, spam/negative-review and unresolved high-risk records. Apply independent privacy and content-suitability screening; do not rely solely on automated labels. Remove direct user identifiers from any training serialization while retaining only the minimum non-identifying provenance required for auditing.
- The dataset is not a pure instruction dataset: it is conversational dialogue with prompts, assistant responses, branching alternatives, human ratings and synthetic/model-associated messages. Its suitability depends on a documented transformation that preserves roles and tree structure without turning rating metadata into model text.

### Disposition

**CONDITIONAL — high-priority dialogue and assistant-response candidate; possible instruction-following support.** Apache-2.0 evidence is comparatively clear, and the ready subset is modest in storage terms. Before acquisition approval, require a documented rights/provenance sign-off, privacy and safety screening design, English-subset measurement, synthetic-record policy, tree-level split policy, and a reproducible serialization specification. No acquisition or processing is approved by this audit.

## 45. Databricks Dolly 15k — reconciliation and quality notes

**Candidate:** [databricks/databricks-dolly-15k](https://huggingface.co/datasets/databricks/databricks-dolly-15k)  
**Inspected repository revision:** `bdd27f4d94b9c1f951818a7da7fd7aeea5dbff1a`  
**Declared licence:** Creative Commons Attribution-ShareAlike 3.0 Unported (CC BY-SA 3.0)

The pinned dataset card documents human-generated English instruction/response records created by Databricks employees across creative writing, closed/open QA, summarisation, information extraction, classification and brainstorming. It explicitly permits academic and commercial use under CC BY-SA 3.0. The card also says selected records contain passages copied from Wikipedia, and that annotator guidance was deliberately concise rather than a strict rubric.

The current Dataset Viewer reports 15,011 rows in one train split, while the TensorFlow Datasets catalogue reports 15,014 examples. The repository card describes more than 15,000 records. Treat the 3-row difference as an unresolved packaging/count discrepancy; do not substitute one count for another. The pinned JSONL file is approximately 13.1 MB. The Viewer schema has four fields: `instruction`, `context`, `response` and `category`.

**Disposition remains CONDITIONAL, not approved.** CC BY-SA 3.0 permits commercial reuse with attribution and ShareAlike obligations, but the implications for downstream model/checkpoint distribution require legal review. Preserve the source card and exact revision, trace Wikipedia-derived context, implement attribution and licence notices, inspect quality and factuality, and screen for personal or unsuitable content. The employee contributor pool and Wikipedia source passages also create topic, demographic and factual-coverage limitations. Keep this source separate from Apache-2.0 sources in licence accounting.

## 46. Practical corpus controls

- Keep OASST1 and Dolly in separate source/licence classes; never merge their provenance into a generic "open instruction data" label.
- OASST1's upstream train/validation split is message-level in the Viewer. During any future processing, group by conversation tree and ensure no tree crosses train/dev/held-out boundaries. Do not assume the upstream validation split is a final held-out benchmark.
- For OASST1, report counts separately for all messages, ready messages, English ready messages, human vs synthetic assistant messages, excluded records, unique conversation trees and post-filter records. Token counts must use the project's actual tokenizer and exact chat serializer.
- For Dolly, record the exact count from the acquired pinned artefact after integrity verification and document why it differs from other catalogue representations, if the discrepancy persists.
- Do not create a new "training-ready" status until licensing, privacy, suitability, deduplication, tree-level leakage checks, attribution, and deterministic tokenization/serialization are verified.
- Neither dataset is a substitute for broad pretraining text. OASST1 is a bounded conversation corpus; Dolly is a small instruction-tuning corpus.

## Primary evidence reviewed

- Hugging Face, [OpenAssistant/oasst1 dataset card and pinned revision](https://huggingface.co/datasets/OpenAssistant/oasst1/tree/fdf72ae0827c1cda404aff25b6603abec9e3399b).
- OpenAssistant, [official FAQ — data licence](https://projects.laion.ai/Open-Assistant/docs/faq).
- OpenAssistant, [OASST1 paper](https://arxiv.org/abs/2304.07327).
- Hugging Face, [Databricks Dolly 15k dataset card and pinned revision](https://huggingface.co/datasets/databricks/databricks-dolly-15k/tree/bdd27f4d94b9c1f951818a7da7fd7aeea5dbff1a).
- Databricks, [Dolly 2.0 release and dataset licensing explanation](https://www.databricks.com/blog/2023/04/12/dolly-first-open-commercially-viable-instruction-tuned-llm).
- TensorFlow Datasets, [Databricks Dolly catalogue and example count](https://www.tensorflow.org/datasets/catalog/databricks_dolly).

**No source in this addendum is approved for acquisition or training.** OASST1 is conditional with relatively strong Apache-2.0 evidence but requires privacy, safety, provenance and tree-level leakage controls. Dolly remains conditional under CC BY-SA 3.0 and its unresolved row-count discrepancy. No files or records were downloaded or processed.
