# Mathematical reasoning and synthetic-math corpus rights audit

**Research date:** 2027-01-01  
**Scope:** Documentation-only review of additional mathematical reasoning, synthetic problem/solution and process-supervision datasets. This addendum supplements the existing mathematics and reasoning audits. No dataset payloads, problems, solutions, labels or metadata were downloaded or processed.

## NuminaMath-CoT

**Disposition: HOLD pending version-specific licence and source-lineage review.**

The current Hugging Face main revision observed during this review is `9d8d210c9f6a36c8f3cd84045668c9b7800ef517`, whose card declares Apache-2.0. Earlier pinned card revisions `ebee60ff7e3ba95d0da84886898c0cf8118d5023` and `36edc8ba491ba47e10327b4f45036cdaffaf1e97` declared CC BY-NC 4.0. This material licence-label change must be resolved against the authoritative project release and applicable source rights before any use; a later metadata change does not automatically establish rights in third-party source works.

The card describes approximately 860K chain-of-thought math problems sourced from online exam PDFs and mathematics forums, including AoPS forum, AMC/AIME, Chinese K–12, GSM8K, MATH, olympiads, Orca-Math and synthetic subsets. Processing includes OCR, segmentation, English translation and solution realignment. The current card metadata reports 859,494 train rows and 100 test rows, while its source-breakdown table totals 859,608 records (a 14-record discrepancy against the reported train+test count). The test split must remain protected.

Require source-by-source rights for exam papers, forum posts, contest problems, translations and embedded GSM8K/MATH/Orca-Math records; retain exact source IDs, version, OCR/translation lineage, attribution and deduplication evidence. Do not assume the aggregate Apache tag resolves upstream rights.

Evidence:
- https://huggingface.co/datasets/project-numina/NuminaMath-CoT
- https://huggingface.co/datasets/project-numina/NuminaMath-CoT/tree/9d8d210c9f6a36c8f3cd84045668c9b7800ef517
- https://huggingface.co/datasets/project-numina/NuminaMath-CoT/tree/ebee60ff7e3ba95d0da84886898c0cf8118d5023
- https://huggingface.co/datasets/project-numina/NuminaMath-CoT/tree/36edc8ba491ba47e10327b4f45036cdaffaf1e97
- https://github.com/project-numina/aimo-progress-prize

## MetaMathQA

**Disposition: CONDITIONAL/HOLD for a source-filtered training candidate; no blanket approval.**

The current dataset card declares MIT and reports approximately 395,000 rows (about 396 MB). The original card states that all examples are augmented from the training sets of GSM8K and MATH and that none of the augmented data comes from their test sets; it also exposes an `original_question` field intended to identify the source question. This is useful lineage evidence, but the MIT tag on the assembled dataset does not by itself resolve the underlying problem/solution rights.

The existing project audit treats GSM8K's train split as CONDITIONAL pending release-level rights/provenance verification and MATH as HOLD because the source repository's MIT licence does not establish a complete rights chain for third-party contest problems. Therefore, do not treat the full MetaMathQA set as cleared. A future GSM8K-only subset could be reconsidered after row-level source validation; MATH-derived rows remain HOLD until contest-content rights are resolved. Pin the exact dataset revision, preserve original source split IDs and deduplicate against GSM8K, MATH and all derivatives.

Evidence:
- https://huggingface.co/datasets/meta-math/MetaMathQA
- https://huggingface.co/datasets/meta-math/MetaMathQA/blob/main/README.md
- https://arxiv.org/abs/2309.12284
- https://github.com/openai/grade-school-math
- https://github.com/hendrycks/math

## OpenMathInstruct-1

**Disposition: CONDITIONAL/HOLD; the dataset licence is commercial-use compatible on its face, but upstream problem rights remain a blocking gate.**

The card reports 1.8 million problem-solution pairs. Its current repository metadata reports approximately 8.94 GB of stored files. Questions and expected answers come from the GSM8K and MATH training subsets; generated solutions were produced with the permissively licensed Mixtral-8x7B model, using text reasoning and Python-executed code blocks. The published train and validation subsets together cover the full training partitions of GSM8K and MATH. No original GSM8K/MATH test subset is described as included.

The dataset is governed by the NVIDIA License, not a generic MIT/Apache grant. The reviewed licence grants a broad perpetual, worldwide, royalty-free copyright licence, including commercial use, but redistribution requires distributing under that licence, including its complete text and retaining notices; patent-claim termination and trademark limitations also apply. The licence does not independently clear upstream GSM8K/MATH problem statements or expected answers. Under the existing project audit, a GSM8K-only row-filtered subset may be reconsidered after provenance verification; MATH-derived rows remain HOLD pending contest-source clearance. Keep exact revisions, source dataset labels, original training-split identifiers and all licence notices. Do not acquire the 8.94 GB corpus without a separate acquisition decision.

Evidence:
- https://huggingface.co/datasets/nvidia/OpenMathInstruct-1
- https://huggingface.co/datasets/nvidia/OpenMathInstruct-1/blob/main/README.md
- https://huggingface.co/datasets/nvidia/OpenMathInstruct-1/blob/main/LICENSE
- https://arxiv.org/abs/2402.10176
- https://github.com/openai/grade-school-math
- https://github.com/hendrycks/math

## Orca-Math Word Problems 200K

**Disposition: CONDITIONAL/HOLD pending seed-source rights review.**

The Microsoft dataset card declares MIT and reports 200,035 English training rows. It says the answers were generated using Azure GPT-4 Turbo and identifies Lila and DMath as source data. Microsoft's paper describes a synthetic set of approximately 200K grade-school math problems produced through a multi-agent process. The dataset has a single train split and no separate held-out split in the reviewed card.

The MIT declaration is useful evidence for the released dataset but does not eliminate the need to review the rights and source terms for Lila and DMath seed questions, or any source material retained in the generated questions. Pin the exact release and source revisions, document the generation process, assess duplication against existing GSM8K/MetaMath/Numina sources and preserve the card's stated out-of-scope caution that the dataset is not intended for educational systems or organisations. No source rows are approved by this screening.

Evidence:
- https://huggingface.co/datasets/microsoft/orca-math-word-problems-200k
- https://huggingface.co/datasets/microsoft/orca-math-word-problems-200k/blob/main/README.md
- https://www.microsoft.com/en-us/research/publication/orca-math-unlocking-the-potential-of-slms-in-grade-school-math/
- https://huggingface.co/datasets/allenai/lila
- https://arxiv.org/abs/2106.15772

## PRM800K Process Supervision Dataset

**Disposition: HOLD for training or evaluation pending dataset-content rights and split review; specialist process-supervision utility only.**

OpenAI describes PRM800K as approximately 800,000 step-level correctness labels for model-generated solutions to MATH problems. The release contains raw human labels and labeler instructions. Its example schema includes a labeler UUID and submission timestamp, so any future use needs a privacy/minimisation review and a determination of whether those identifiers and timestamps should be excluded. The repository's MIT licence text is framed around software and associated documentation; it does not clearly establish the rights to the full dataset records, human annotations or the embedded MATH problems and solutions.

The repository documents a nonstandard MATH split: 4,500 problems from the original MATH test partition were moved into the expanded training set, with only 500 randomly selected problems remaining as held-out evaluation. This is a critical leakage boundary. Do not treat the original MATH test split as wholly held out when using PRM800K, and do not use the 500 held-out problems or associated scored samples for training, tokenizer fitting or model selection. The dataset's step-level labels may be more relevant to a future verifier/process-reward workflow than to the current next-token language-model baseline.

Require exact release/file hashes, explicit dataset-content and annotator-data rights, source-level MATH clearance, labeler privacy controls, and the precise 4,500/500 split mapping before reconsideration.

Evidence:
- https://github.com/openai/prm800k
- https://github.com/openai/prm800k/blob/main/README.md
- https://github.com/openai/prm800k/blob/main/LICENSE
- https://arxiv.org/abs/2305.20050
- https://github.com/hendrycks/math

## Cross-source controls

1. Preserve the exact dataset revision, source dataset, source row ID, original split, generation model/version, source licence, attribution and transformation history.
2. Treat a permissive licence on an assembled or generated dataset as distinct from the rights in embedded source questions, answers, contest problems, forum posts and annotations.
3. Deduplicate all derivatives across GSM8K, MATH, MetaMathQA, OpenMathInstruct, NuminaMath, Orca-Math and PRM800K before assigning any future split.
4. Protect all explicit test/held-out records, including the 100 NuminaMath test records and PRM800K's special 500-problem MATH holdout; never fit the tokenizer or select model settings on protected evaluation content.
5. Keep process labels and labeler metadata separate from ordinary text-pretraining examples; apply privacy minimisation and a distinct task-utility assessment.
6. No source is approved for acquisition or training by this audit. No data was downloaded, copied, sampled, processed or assigned to train, train-validation, dev or final-held-out. No access terms were accepted, permission requests made, contracts entered or payments made.
