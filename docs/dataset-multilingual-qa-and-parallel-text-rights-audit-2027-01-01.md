# Multilingual QA and Parallel-Text Dataset Rights Audit

**Research date:** 2027-01-01  
**Scope:** TyDi QA, MLQA, XQuAD, FLORES-200, NLLB-Seed, NLLB-MD and Belebele.  
**Disposition:** No source is approved for acquisition or training. The candidate dispositions below are preliminary screening, not legal advice or final rights clearance. The distinction between a repository's software licence, a dataset licence, upstream source-work rights and benchmark-use guidance is mandatory.

## 245. TyDi QA — 11-language information-seeking QA

The official Google Research repository describes TyDi QA as 204,000 human-annotated question-answer pairs across 11 typologically diverse languages. Questions were written by information seekers who did not know the answers and collected directly in each language rather than translated. The repository provides primary SelectP/MinSpan tasks and a GoldP variant designed for compatibility with SQuAD-style systems. The repository is archived/read-only.

The GitHub repository exposes an Apache-2.0 repository licence, but the material reviewed does not clearly state that this licence applies to the dataset content itself. A code repository licence is not sufficient evidence that questions, answers, article passages or annotations are Apache-licensed. The task documentation identifies Wikipedia article passages as source material, so underlying source-text rights also require analysis.

**Disposition: HOLD.** Require a clear dataset-specific licence from the dataset maintainers, source article provenance, exact release/version and field-level rights before considering acquisition. Keep evaluation data separate from training.

Sources:
- [Official TyDi QA repository](https://github.com/google-research-datasets/tydiqa) — task description, scale, language coverage, repository status and visible repository licence.
- [TyDi QA paper](https://aclanthology.org/2020.tacl-1.30/) — collection methodology and task design.

## 246. MLQA — multilingual extractive QA

The official Facebook Research repository describes MLQA as a cross-lingual extractive QA benchmark with more than 5,000 QA instances (12,000 English instances) across English, Arabic, German, Spanish, Hindi, Vietnamese and Simplified Chinese. The data is highly parallel. The repository explicitly states that the dataset is derived from Wikipedia paragraphs and licensed CC BY-SA 3.0; its code is separately licensed under the repository's LICENSE file.

The repository publishes development and test splits, with separate language combinations. It explicitly describes MLQA as an evaluation corpus and asks users to limit test-set evaluation to prevent overfitting. These benchmark splits must not be repurposed as general training text or leaked into training/validation corpora.

**Disposition: CONDITIONAL / HOLD for evaluation-only use; EXCLUDE from the current general pretraining corpus.** A future benchmark acquisition would need to preserve CC BY-SA 3.0 attribution and upstream Wikipedia provenance, assess ShareAlike implications, pin exact files and isolate test data. No current training inclusion.

Sources:
- [Official MLQA repository](https://github.com/facebookresearch/MLQA) — dataset description, language/split counts, evaluation guidance and explicit dataset licence.
- [MLQA paper](https://arxiv.org/abs/1910.07475) — benchmark design.

## 247. XQuAD — professionally translated cross-lingual QA

The official Google DeepMind repository describes XQuAD as 1,190 question-answer pairs over 240 paragraphs drawn from the SQuAD v1.1 development set, professionally translated into ten additional languages, with a later Romanian addition. The repository explicitly states CC BY-SA 4.0 for the dataset.

The source relationship to SQuAD v1.1 is material: the rights analysis must preserve provenance of the original English passages/questions and the professional translations, not treat the top-level XQuAD notice as proof that every upstream component is independently cleared. The repository labels the dataset as a benchmark and provides language-specific JSON files.

**Disposition: CONDITIONAL / HOLD for evaluation-only use; EXCLUDE from general pretraining for now.** Require source-level rights and translation provenance review, CC BY-SA 4.0 attribution/ShareAlike analysis, a pinned release and strict benchmark isolation.

Sources:
- [Official XQuAD repository](https://github.com/google-deepmind/xquad) — dataset composition, SQuAD v1.1 lineage, language files and CC BY-SA 4.0 notice.
- [XQuAD paper](https://arxiv.org/abs/1910.11856) — cross-lingual evaluation design.

## 248. FLORES-200 — multilingual translation benchmark

The archived Facebook Research FLORES repository states that FLORES-200 is licensed CC BY-SA 4.0. It records the 2022 release and directs users to newer FLORES and NLLB-Seed versions maintained by the Open Language Data Initiative. The archived repository is no longer updated, so any future use must identify whether the intended source is the original FLORES-200 snapshot or a successor release.

FLORES-200 is a professionally translated multilingual benchmark, not an unrestricted general-purpose text corpus. CC BY-SA 4.0 requires attribution and raises ShareAlike questions for adaptations and redistribution. The exact version, language coverage, translation provenance and benchmark contamination controls must be preserved.

**Disposition: CONDITIONAL / HOLD for evaluation-only use; not approved for pretraining.** Use the maintained successor only after its own exact release and licence are separately reviewed; do not infer that a newer project inherits every term from the archived repository.

Sources:
- [Original Facebook Research FLORES repository](https://github.com/facebookresearch/flores) — archived status and separate licences for FLORES-200, NLLB-Seed, NLLB-MD and Toxicity-200.
- [Open Language Data Initiative FLORES](https://github.com/openlanguagedata/flores) — successor project linked by the original maintainers.

## 249. NLLB-Seed and NLLB-MD — distinguish dataset licences

The same original Meta/Facebook Research repository lists separate licences for the related resources:
- NLLB-Seed: CC BY-SA 4.0.
- NLLB-MD: CC BY-NC 4.0.

These must not be treated as one corpus under one licence. NLLB-Seed's ShareAlike terms require attribution and legal review of downstream adaptation/distribution. NLLB-MD's NonCommercial restriction is incompatible with the project's current commercial-training-compatible source policy. The repository also links to newer Open Language Data Initiative versions, which require independent review of their exact licence and release metadata.

**Disposition:**
- **NLLB-Seed: CONDITIONAL / HOLD**, with source and version pinning, attribution, ShareAlike lifecycle analysis and translation provenance required.
- **NLLB-MD: EXCLUDE** under the current commercial-training-compatible policy because of CC BY-NC 4.0.
- No blanket permission is inferred for other NLLB resources or successor versions.

Source: [Original FLORES/NLLB repository](https://github.com/facebookresearch/flores) — dataset-by-dataset licence table and successor links.

## 250. Belebele — 122-language reading-comprehension benchmark

The official Meta repository describes Belebele as a parallel multiple-choice reading-comprehension benchmark spanning 122 language variants (115 distinct languages ignoring scripts), with 109,800 questions and 488 passages. It states that each question is linked to a short passage from FLORES-200. The repository explicitly licenses the Belebele dataset under CC BY-SA 4.0.

The same README warns that the separate assembled training set and assembly code are licensed differently: the majority is CC BY-NC, with some components under other licences. The dataset licence must not be confused with the training-set licence or code dependencies. Because Belebele is presented as an evaluation benchmark, all questions, passages, translations and answer keys must be kept out of training and protected evaluation splits must remain intact.

**Disposition: CONDITIONAL / HOLD for evaluation-only use; EXCLUDE from general pretraining.** Require CC BY-SA attribution and ShareAlike review, source/translation provenance for FLORES-derived passages, exact release pinning, and benchmark isolation. Do not use the separately licensed training set under an assumption that the benchmark's CC BY-SA notice covers it.

Sources:
- [Official Meta Belebele repository](https://github.com/facebookresearch/belebele) — 122 variants, composition, FLORES-200 passage linkage and separate dataset/training-set licence notices.
- [Hugging Face dataset card](https://huggingface.co/datasets/facebook/belebele) — current dataset listing identifies CC BY-SA 4.0 and text-only JSON format.

## 251. Cross-dataset controls and current decision

| Dataset | Published rights signal | Intended role | Current disposition |
|---|---|---|---|
| TyDi QA | Repository Apache-2.0 licence visible, but dataset-content licence not clearly established | Multilingual QA candidate | HOLD |
| MLQA | Dataset CC BY-SA 3.0; Wikipedia-derived | Evaluation benchmark | CONDITIONAL / HOLD for evaluation; exclude from pretraining |
| XQuAD | Dataset CC BY-SA 4.0; derived from SQuAD v1.1 and professional translations | Evaluation benchmark | CONDITIONAL / HOLD for evaluation; exclude from pretraining |
| FLORES-200 | CC BY-SA 4.0; archived 2022 release | Translation benchmark | CONDITIONAL / HOLD for evaluation; exclude from pretraining |
| NLLB-Seed | CC BY-SA 4.0 | Parallel-text candidate | CONDITIONAL / HOLD |
| NLLB-MD | CC BY-NC 4.0 | Parallel-text candidate | EXCLUDE |
| Belebele | Benchmark dataset CC BY-SA 4.0; separate assembled training set mostly CC BY-NC | Evaluation benchmark | CONDITIONAL / HOLD for evaluation; exclude from pretraining |

Before any future acquisition, require a manifest with exact release/tag/commit, file URLs and hashes, language/script identifiers, upstream source provenance, licence version, attribution text, translation provenance and dataset-specific use restrictions. Keep all benchmark questions, answers, passages and translated variants isolated from train and train-validation data; use dev only under an explicit evaluation plan and reserve final-held-out data from model selection. Deduplicate parallel and near-parallel content across languages to avoid split leakage. Maintain separate source-level rights records for benchmark datasets, upstream corpora, translation layers, training subsets and code.

## Current project status

- No TyDi QA, MLQA, XQuAD, FLORES-200, NLLB-Seed, NLLB-MD or Belebele files, examples, translations, passages, questions, answers or metadata were downloaded, copied, sampled or processed.
- No source was approved or assigned to train, train-validation, dev or final-held-out manifests.
- No permission request, licence acceptance, registration, contract or payment occurred.
- No model, tokenizer, application, training configuration, evaluation material or infrastructure changed.
- No local tests were run; this batch is documentation-only.

## Primary sources reviewed

1. [TyDi QA official repository](https://github.com/google-research-datasets/tydiqa).
2. [TyDi QA paper](https://aclanthology.org/2020.tacl-1.30/).
3. [MLQA official repository](https://github.com/facebookresearch/MLQA).
4. [MLQA paper](https://arxiv.org/abs/1910.07475).
5. [XQuAD official repository](https://github.com/google-deepmind/xquad).
6. [XQuAD paper](https://arxiv.org/abs/1910.11856).
7. [Original FLORES/NLLB repository](https://github.com/facebookresearch/flores).
8. [Open Language Data Initiative FLORES successor](https://github.com/openlanguagedata/flores).
9. [Meta Belebele official repository](https://github.com/facebookresearch/belebele).
10. [Hugging Face Belebele dataset card](https://huggingface.co/datasets/facebook/belebele).
