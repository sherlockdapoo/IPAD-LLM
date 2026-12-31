# Dataset discovery addendum — educational science QA and reasoning benchmarks (2026-12-31)

**Scope:** Research-only rights and provenance screening of QASC and AI2 ARC. No dataset files were downloaded, processed, approved or assigned to splits.

## 48. Educational science QA candidates

| Source | Coverage / reported scale | Rights and provenance evidence | Current disposition |
|---|---|---|---|
| [QASC — Question Answering via Sentence Composition](https://github.com/allenai/qasc) — official AllenAI repository; Hub mirror [allenai/qasc](https://huggingface.co/datasets/allenai/qasc) | 9,980 eight-way multiple-choice grade-school science questions: 8,134 train, 926 development and 920 test. The original project also releases a corpus of approximately 17 million science sentences for evidence retrieval. Dataset records include questions, answer options, answer key, two supporting facts and a combined fact field. | The official AllenAI README states that the released data is under CC BY 4.0. The repository's QASC dataset card repeats CC BY 4.0. However, its dataset-card fields for source data, language producers, annotation process, annotators, personal/sensitive information and known limitations are largely marked “More Information Needed”. The release licence is useful evidence but does not resolve the provenance and rights of all fact-corpus sentences or establish a full privacy/quality audit. | **CONDITIONAL / high-priority small educational-QA candidate.** Pin the official repository commit and exact data archive hashes; audit the 17M-sentence corpus separately from the question/answer records; establish upstream fact provenance and licence; preserve CC BY 4.0 attribution; inspect question/answer correctness, duplicates, annotation artefacts, personal data and safety. Use train only if later approved. Keep development for dev-only and test protected; do not train on, fit the tokenizer to, or tune source selection against held-out material. |
| [AI2 Reasoning Challenge (ARC)](https://allenai.org/data/arc) — official dataset; Hub card [allenai/ai2_arc](https://huggingface.co/datasets/allenai/ai2_arc) | 7,787 genuine grade-school multiple-choice science questions, divided into ARC-Easy and ARC-Challenge. The current Hub card exposes train/validation/test splits for each configuration. ARC-Challenge Hub metadata reports 1,119 train, 299 validation and 1,172 test questions; ARC-Easy is a separate configuration. The original project also includes a large science-sentence corpus. | The current dataset card declares CC BY-SA 4.0. The original ARC paper describes questions collected from a variety of sources, including questions supplied under licence by a research partner affiliated with AI2. The dataset's ShareAlike condition and source-specific rights/provenance of contributed questions and associated science-sentence corpus require separate review. A repository or loader licence must not be substituted for the dataset-content licence. | **CONDITIONAL for research consideration; HOLD for model-training acquisition until ShareAlike implications are reviewed.** Pin the official dataset revision and configuration; establish whether the science corpus has the same rights basis; preserve attribution; inspect original source/partner provenance, answer correctness, duplication and educational level. Treat validation as dev-only and test as protected evaluation. Do not use test questions or answers for pretraining, tokenizer fitting or tuning. |

## 49. Comparative assessment

- QASC has the clearer commercial-reuse path on its face because the official project states CC BY 4.0, but its data-card provenance and privacy documentation is incomplete. Its separate 17M-sentence evidence corpus must not be assumed to have the same provenance quality as the curated QA examples without verification.
- ARC has a declared CC BY-SA 4.0 dataset licence and substantial benchmark value, but ShareAlike implications for model/checkpoint distribution need specialist review. The official paper's partner-supplied source questions also warrant source-level provenance checks.
- Neither dataset should be treated as general pretraining text at full weight. Their strongest use is controlled educational QA/instruction examples after rights and content review, not a replacement for broad, rights-cleared English prose.
- Preserve benchmark isolation. Only explicitly approved training records may enter the training corpus. Dev and test splits must remain separate from tokenizer fitting, training, hyperparameter selection and corpus deduplication decisions that could leak held-out text.
- Do not report question counts as token counts or as evidence of broad corpus sufficiency. Measure only after approved acquisition, canonical serialization and project-tokenizer counting.
- No source is approved in this addendum. No files were downloaded.

## Primary evidence reviewed

- AllenAI official QASC repository and README: https://github.com/allenai/qasc
- AllenAI QASC Hub card and split inventory: https://huggingface.co/datasets/allenai/qasc
- AllenAI official ARC project page: https://allenai.org/data/arc
- AllenAI ARC dataset card and configuration split metadata: https://huggingface.co/datasets/allenai/ai2_arc
- ARC original paper: https://arxiv.org/abs/1803.05457

**Disposition summary:** QASC is CONDITIONAL under CC BY 4.0 pending source/provenance/privacy and corpus separation checks. ARC is CONDITIONAL/HOLD pending source provenance and CC BY-SA model-distribution review. Both retain protected dev/test splits.
