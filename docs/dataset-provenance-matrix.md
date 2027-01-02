# Phase 3 dataset provenance and licence evidence matrix

**Research snapshot:** 2027-01-01  
**Project policy:** English-only; commercial training is an intended use; text-only baseline.  
**Status:** Research and acquisition-readiness record only. No source is approved for ingestion.  
**Repository base:** `main` at `18507ea19e5125c1e0ca87d403cd44864e35bd89`.

This document consolidates the priority shortlist into a consistent evidence matrix. It does not grant permission, constitute legal advice, authorise acquisition, or replace source-specific review by a qualified UK intellectual-property and data-protection solicitor. Public availability, a dataset-card licence field, or a collection-level licence is not sufficient by itself to clear every underlying work, contributor, transcript, annotation, or third-party component.

The priority labels below refer to different corpus tracks, not one universal queue. EEBO-TCP priority 1 is the long-form historical-English candidate; the Tatoeba CC0-only export is separately priority 1 for a bounded engineering pilot. Neither is approved. See [Phase 3 readiness and priority crosswalk](phase-3-readiness-and-priority-crosswalk-2027-01-01.md).

## 1. Decision vocabulary

- **HOLD** — a material rights, access, provenance, privacy, language, or release-identity question remains unresolved. Do not acquire or ingest.
- **CONDITIONAL** — potentially suitable only after the listed evidence and validation gates are satisfied and the project owner explicitly approves the exact subset.
- **EXCLUDE** — incompatible with the current project policy as released. Reconsider only if the policy or a documented permission route changes.
- **APPROVED** — reserved for a specific immutable release, configuration, split, and subset after all gates and explicit project approval. No source currently has this status.

A conditional candidate is not pre-approved. No candidate may be downloaded, processed, or used for training solely because it appears in this matrix.

## 2. Priority-source evidence matrix

| Source | Exact release identity currently recorded | Language and content | Licence / rights evidence | Split and text scope | Decision |
|---|---|---|---|---|---|
| **Tatoeba CC0-only original-sentence export** | Separate weekly CC0-only original-sentence export; exact snapshot not yet pinned. | Short sentences; preserve raw `Lang` values and verify language-code standard/English allowlist. | Explicit CC0-only export, distinct from general CC BY export; translations and audio are not included in this rights scope. | Bounded sentence-level engineering pilot only; exact snapshot, privacy/safety, duplicates and quality remain untested. | **CONDITIONAL — bounded-pilot priority 1** |
| **EEBO-TCP Phase I / II** | TCP Phase I and II; approximately 25,000 and nearly 40,000 works respectively. Exact released-file IDs and checksums have not yet been selected. | Predominantly historical English; optional language tags and mixed-language divisions mean English must be verified at document/section level. | TCP states that released text transcriptions are reusable without TCP-imposed restrictions. This does not grant rights to ProQuest page images or independently clear third-party material. | Use only records on official released-file lists with completed/edited production status. Exclude the approximately 4,080-file unedited/partly edited tranche, pipeline/unreleased records, and all page images. Prefer original P4 XML. | **CONDITIONAL — long-form priority 1** |
| **Taskmaster-2** | Original Google Research Taskmaster-2 release/repository. Exact repository commit and archive checksums are still to be pinned. | 17,289 English task-oriented dialogues across seven domains. Wizard-of-Oz: crowdsourced participants act as users and trained operators provide assistant turns; do not label the whole corpus spontaneous everyday conversation. | CC BY 4.0 is identified in the original project documentation. Preserve attribution and licence notices; verify the exact release's notices and any collection-specific terms. | Dialogue text/transcripts only. Select exact released files and record any train/evaluation division. Do not infer missing split semantics. | **HOLD — participant consent/privacy evidence outstanding** |
| **GSM8K** | OpenAI GSM8K; Hub card/revision previously inspected at `740312add88f781978c0658806c59bc2815b9866`. | English grade-school multi-step mathematics questions and worked solutions. | Dataset card identifies MIT. Retain the exact copyright and permission notice. The card documents crowdsourced creation and an estimated residual disagreement rate around 1.7%; provenance fields are not complete for every item. | Card reports 7,473 train and 1,319 test. Candidate use is train split only. The test split must remain isolated from training, tuning, prompt selection, and model selection. | **CONDITIONAL — priority 3** |
| **DeepMind Mathematics Dataset** | Google DeepMind `mathematics_dataset`; TFDS `math_dataset` version 1.0.0. Generator source revision and generated-record manifest still need to be pinned. | English templated/programmatically generated mathematics problems and answers. | Generator repository is Apache-2.0 licensed. Generator licence does not automatically settle every question about generated outputs or third-party components. Preserve the software licence and assess output rights separately. | TFDS catalogue reports 1,999,998 train and 10,000 test examples. Training split only is a candidate; keep test isolated. | **CONDITIONAL — priority 4** |
| **Dolly 15K** | Databricks Dolly 15K; exact repository commit, file hashes, and row count for the selected release still need to be pinned. | English employee-created instruction/response examples; includes multiple task types and some Wikipedia-derived context. | CC BY-SA 3.0 is stated for the dataset. Preserve attribution and notices. Identify copied or adapted upstream material; obtain qualified review of ShareAlike implications for training, distributed weights, and downstream materials. | Exact JSON release and all records need source-level review. No split is approved. | **CONDITIONAL — priority 5** |
| **AI2 ARC** | Hugging Face `allenai/ai2_arc`, metadata revision `210d026faf9955653af8916fad021475a3f00453`. Exact configuration and file checksums still need pinning. | English science questions, multiple-choice answers, and supporting metadata. | CC BY-SA 4.0 appears in dataset metadata. The original question sources and embedded components have not been independently cleared item by item. | Keep benchmark/evaluation records separate; select only a source-verified training-compatible subset if rights and contamination review pass. | **HOLD — priority 6** |
| **MultiWOZ 2.1** | Cambridge repository record, DOI `10.17863/CAM.41572`. Exact downloadable archive revision and checksums still need to be recorded. | English human-human written task-oriented dialogues; not unrestricted general chat. | Cambridge record identifies CC BY 4.0. Verify the exact 2.1 release, upstream content and attribution requirements; do not substitute 2.0, 2.2, or repackaged derivatives. | Select only exact 2.1 dialogue files. Preserve source IDs and annotations; review database/schema material separately. | **CONDITIONAL — priority 7** |
| **CEDD — Claire English Dialogue Dataset, CC BY-SA subset** | Hub revision `3704bf27bb314a8f89f3c476246f0bc8a0e79922`; configuration `default`; card lists train and test. | Card describes monolingual English. Heterogeneous sources include parliamentary and task-oriented content; this is not uniformly spontaneous dialogue. | Subset is labelled CC BY-SA 4.0, but each retained source keeps its own licence and conditions. The distinct original Claire release is CC BY-NC-SA 4.0 and must not be confused with this subset. | Card reports 466,391 conversations and 6,399,027 turns. Keep the supplied test split protected. Require component-by-component provenance, licence, and attribution mapping before any use. | **CONDITIONAL — priority 8** |
| **PleIAs English Public Domain Books** | Hub revision `0d451478c7d517a72298431f47bf57aa9c4e0e1e`. Exact selected row IDs and file checksums have not been pinned. | Intended English historical-book collection; OCR/formatting quality and language purity require validation. | Public-domain claims and metadata are leads, not proof of UK public-domain status for each work, translation, edition, or editorial contribution. Apply UK copyright rules title by title. | Dataset card reports 736,214 titles; a previous viewer snapshot showed 914,237 rows. The discrepancy is unresolved. Do not use aggregate figures as verified title counts or token counts. | **CONDITIONAL — priority 9** |

## 3. Source-specific evidence and blocking checks

### 3.1 EEBO-TCP

Primary references:
- [TCP FAQ: bulk downloads, released phases, reuse and images](https://www.textpartnership.net/pages/faq.html)
- [TCP machine-readable release lists](https://www.textpartnership.net/docs/filelists/release_lists.html)
- [TCP capture and keying specifications](https://www.textpartnership.net/docs/dox/instruct3.html)
- [TCP mission and reuse statement](https://www.textpartnership.net/pages/about-the-tcp.html)

Required before approval:
1. Obtain and reconcile the official released-title list, released-file MARC list, and EEBOdat production log.
2. Build an allowlist of released, completed/edited records; reject unedited, partly edited, pipeline, and unreleased files.
3. Preserve original P4 XML, TCP identifiers, bibliographic metadata, and checksums.
4. Use `LANG` as positive evidence where present, but never infer English from a missing tag. Combine document/section-level language identification with human review.
5. Exclude page images and image-derived material. Review mathematical and non-text structures separately.
6. Measure transcription/extraction quality on an approved sample. TCP's 99.995% figure is a specification target, not a measured guarantee for every record.
7. Treat the often-quoted approximately 1.6-billion-word figure as a rough file-size-derived estimate, not a measured word or tokenizer-token count.

### 3.2 Taskmaster-2

Primary reference:
- [Google Research Taskmaster-2 repository](https://github.com/google-research-datasets/Taskmaster)

Required before approval:
1. Pin the repository commit, release archive, individual file hashes, and licence/attribution files.
2. Verify the CC BY 4.0 notice against the exact archived release.
3. Preserve the Wizard-of-Oz collection methodology in provenance metadata.
4. Record the task domain for every dialogue and avoid presenting the corpus as representative of unrestricted conversation.
5. Verify exact transcript format, role labels, and any train/evaluation split before assigning project splits.

### 3.3 GSM8K

Primary references:
- [OpenAI GSM8K dataset card](https://huggingface.co/datasets/openai/gsm8k)
- [GSM8K source repository](https://github.com/openai/grade-school-math)

Required before approval:
1. Pin the exact Hub revision and files for the `main` configuration.
2. Preserve MIT notices and original question/solution provenance.
3. Validate arithmetic, reasoning steps, malformed examples, and personal information.
4. Use training records only if approved. Never use the test split for training, tuning, prompt selection, or model selection.
5. Keep an immutable test manifest and check for overlap with other mathematics sources.

### 3.4 DeepMind Mathematics

Primary references:
- [DeepMind mathematics dataset generator](https://github.com/google-deepmind/mathematics_dataset)
- [Generator Apache-2.0 licence](https://github.com/google-deepmind/mathematics_dataset/blob/master/LICENSE)
- [TensorFlow Datasets catalogue](https://www.tensorflow.org/datasets/catalog/math_dataset)

Required before approval:
1. Pin generator source revision, TFDS version, configuration, and exact generated split files.
2. Preserve Apache-2.0 software notices.
3. Obtain a separate assessment of generated-output rights and any third-party content.
4. Measure answer correctness, template repetition, task coverage, difficulty, and distribution.
5. Protect the test split and decontaminate against evaluation benchmarks.

### 3.5 Dolly 15K

Primary references:
- [Databricks Dolly 15K repository](https://github.com/databrickslabs/dolly)
- [Dolly dataset card](https://huggingface.co/datasets/databricks/databricks-dolly-15k)
- [CC BY-SA 3.0 legal code](https://creativecommons.org/licenses/by-sa/3.0/legalcode)

Required before approval:
1. Pin the exact commit, data file, and checksums.
2. Preserve attribution, licence, and change notices.
3. Identify Wikipedia-derived and other upstream content.
4. Review ShareAlike implications with qualified counsel, including any planned model-weight distribution.
5. Validate English, personal information, quality, and duplicate overlap.

### 3.6 AI2 ARC

Primary references:
- [AI2 ARC dataset card](https://huggingface.co/datasets/allenai/ai2_arc)
- [AI2 ARC project repository](https://github.com/allenai/ARC)

Required before approval:
1. Pin configuration, split files, and checksums.
2. Establish source and rights provenance for original questions and embedded material.
3. Confirm CC BY-SA 4.0 scope applies to the exact material proposed for use.
4. Preserve attribution and assess ShareAlike implications.
5. Keep benchmark material protected and test for overlap with other science datasets.

**Current blocker:** the collection-level metadata is not sufficient to clear underlying question sources. Remain HOLD until source-level evidence is documented.

### 3.7 MultiWOZ 2.1

Primary references:
- [Cambridge repository record, DOI 10.17863/CAM.41572](https://doi.org/10.17863/CAM.41572)
- [Original MultiWOZ repository](https://github.com/budzianowski/multiwoz)

Required before approval:
1. Pin the Cambridge 2.1 release archive and file hashes.
2. Confirm the CC BY 4.0 notice and preserve attribution.
3. Verify upstream source/annotation provenance.
4. Keep 2.1 separate from 2.0, 2.2, and repackaged derivatives.
5. Retain dialogue IDs and metadata; review non-dialogue database files separately.

### 3.8 CEDD CC BY-SA subset

Primary references:
- [CEDD CC BY-SA subset](https://huggingface.co/datasets/OpenLLM-France/Claire-Dialogue-English-CC-BY-SA)
- [Original Claire English Dialogue release](https://huggingface.co/datasets/OpenLLM-France/Claire-Dialogue-English-0.1)
- [CC BY-SA 4.0 legal code](https://creativecommons.org/licenses/by-sa/4.0/legalcode)

Required before approval:
1. Use only the pinned CC BY-SA subset, never substitute the original CC BY-NC-SA release.
2. Preserve source identity and exact upstream licence for every retained component.
3. Resolve the source-level terms for all component datasets and any third-party material.
4. Preserve attribution and obtain specialist advice on ShareAlike implications.
5. Protect the supplied test split and evaluate speaker names, personal information, and source-type imbalance.

### 3.9 PleIAs English Public Domain Books

Primary reference:
- [PleIAs English Public Domain Books](https://huggingface.co/datasets/PleIAs/English-PD-Books)

Required before approval:
1. Pin exact data files, row IDs, and checksums; reconcile the reported title/row-count discrepancy.
2. Verify author, death date, country, publication history, translation, edition, and editorial contributions for every retained work under applicable UK rules.
3. Preserve each work's original provenance and rights evidence.
4. Profile OCR errors, encoding, duplicates, language purity, and document segmentation.
5. Do not infer UK public-domain status solely from a US public-domain label or publication-age threshold.

## 4. Licence and intended-use review

This table is a screening aid, not a legal opinion about model training or weights.

| Licence / status | General commercial-use position | Evidence and obligations to record |
|---|---|---|
| MIT | Generally permits commercial use | Preserve copyright and permission notices; retain exact licence file and source attribution. |
| Apache-2.0 | Generally permits commercial use | Preserve licence, applicable NOTICE and copyright notices; record modifications where required. |
| CC BY 4.0 | Generally permits commercial use | Provide appropriate attribution, link the licence, indicate changes, and avoid implying endorsement. |
| CC BY-SA 4.0 / 3.0 | Commercial use is generally permitted | Meet attribution and ShareAlike conditions for adaptations where applicable; obtain specialist advice on training and model distribution. |
| Public domain | Depends on the actual work and jurisdiction | Record title-level authorship, dates, country, edition/translation rights, and the applicable public-domain basis. |
| CC BY-NC variants | Not compatible with the project's intended commercial use under the licence | Exclude unless a separate, valid permission covering the intended use is obtained. |
| Unknown, mixed, custom, or gated terms | Not established | Hold. Do not download behind gates, accept terms, or infer permission. |

For every candidate, separately assess:
- permission to access and copy the source;
- permission to use the exact text for commercial machine-learning training;
- rights in annotations, transcripts, recordings, and third-party components;
- attribution, notice, ShareAlike, deletion, and downstream obligations;
- intended model-weight distribution and hosted/API use;
- privacy, consent, personal information, and withdrawal/removal handling.

A licence that permits commercial reuse of source material does not automatically answer every question about the resulting model, training records, or distribution plan.

## 5. Mandatory provenance record for every selected item

Before any source can move to APPROVED, its immutable manifest must record:

| Field | Required value |
|---|---|
| Internal source ID | Stable project identifier |
| Publisher / rightsholder | Original publisher and known upstream contributors |
| Release identity | Version, immutable commit/revision, and archive identity |
| Configuration | Exact configuration name and parameters |
| Split | Exact upstream split and project split mapping |
| File identity | Relative path, byte size, SHA-256, and source URI |
| Language | Evidence, detection method, confidence, and human-review outcome |
| Content type | Human, scripted, Wizard-of-Oz, synthetic, or mixed |
| Collection method | Documented creation and annotation methodology |
| Licence | Exact licence name, version, and source notice |
| Upstream rights | Per-source or per-record licence/provenance evidence |
| Intended-use rights | Commercial training, evaluation, deployment, and distribution evidence |
| Attribution | Required attribution text, notices, and change statements |
| Privacy | PII screening, consent basis where applicable, retention/removal controls |
| Quality | Sampling plan, measured error rates, rejection thresholds, and results |
| Exclusions | Excluded rows/files/components and reasons |
| Evidence archive | Dated copies or stable URLs of source documentation and terms |
| Decision | HOLD / CONDITIONAL / EXCLUDE / APPROVED |
| Approval record | Reviewer, date, exact subset, and explicit project-owner authorisation |

Do not put source files, dataset payloads, checkpoints, or generated training outputs in Git. Commit only documentation, code, manifests that contain metadata, and small non-sensitive test fixtures.

## 6. Acquisition gate

A source can be proposed for approval only when all of the following are true:

1. Exact immutable release, configuration, files, and split are identified.
2. English-only scope is demonstrated for the exact selected records.
3. The source and upstream rights evidence supports the intended commercial use.
4. Attribution, ShareAlike, model-distribution, deletion, and downstream obligations are documented.
5. Privacy, consent, and sensitive-content risks have a documented treatment.
6. A representative quality and contamination review has been completed under a separately approved review plan.
7. The exact subset has a reproducible manifest and checksums.
8. Qualified legal review has resolved material legal uncertainties.
9. The project owner explicitly approves that exact source and subset for acquisition.

**No source in this document currently passes all nine gates.** This document does not authorise dataset downloads, access requests, purchases, agreements, processing, split assignment, or training. Any gated or contractual route requires appropriate adult involvement; no agreement is to be accepted on the user's behalf.

## 7. Current status and next work

| Work item | Status |
|---|---|
| Priority-source comparison | Documented |
| Licence and provenance evidence fields | Defined |
| Primary references | Linked |
| Immutable source revisions | Partially recorded; several releases still need exact pins |
| File-level manifests and checksums | Not created |
| Upstream rights clearance | Outstanding |
| Privacy and quality validation | Not started |
| Explicit source approval | None |
| Dataset acquisition / processing | Not started |
| Model training | Not started |

The next work should be a read-only, source-specific evidence pass for EEBO-TCP and Taskmaster-2, followed by an approval review. Do not expand the shortlist or start acquisition until these priority candidates have exact release manifests and their blockers are resolved.
