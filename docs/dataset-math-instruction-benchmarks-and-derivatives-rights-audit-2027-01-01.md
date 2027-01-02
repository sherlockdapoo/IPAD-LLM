# Math-instruction benchmarks and derivative-corpus rights audit

**Research date:** 2027-01-01  
**Scope:** Documentation-only review of MathInstruct and selected component/derivative datasets. This addendum supplements the mathematical reasoning audit (sections 292–296) and earlier AQuA-RAT/GSM8K/MATH reviews. No dataset payloads, questions, solutions, images or metadata were downloaded or processed.

## MathInstruct / MAmmoTH

**Disposition: HOLD as a complete aggregate; conditional only for a future source-filtered subset with verified rights.**

The Hugging Face card reports 262,039 rows (about 212 MB), a single training split and a top-level MIT tag. However, the card itself explicitly instructs users to check each subset's licence. Its published table identifies GSM8K (MIT), GSM8K-RFT (licence not listed), AQuA-RAT (Apache-2.0), MATH (MIT), TheoremQA (MIT), Camel-Math (CC BY-NC 4.0), NumGLUE (Apache-2.0), MathQA (Apache-2.0) and the authors' curated subset (MIT). The project describes the aggregate as compiled from 13 rationale datasets, six newly curated, so the displayed licence table does not account for every named component.

The aggregate MIT tag must not override the component licences or missing licence evidence. Exclude Camel-Math-derived records under the current commercial-training-compatible policy; keep GSM8K-RFT and any unlisted component on HOLD; preserve the exact source field and original record ID for all remaining rows. MATH-derived content remains HOLD under the existing contest-problem rights finding. A filtered subset can only be reconsidered after the full 13-source inventory, row-to-source mapping, licence scope and provenance are reconciled. The published single train split does not make the source datasets' original test material safe to ingest; protect all inherited benchmark evaluation records.

Evidence:
- https://huggingface.co/datasets/TIGER-Lab/MathInstruct
- https://huggingface.co/datasets/TIGER-Lab/MathInstruct/blob/main/README.md
- https://github.com/TIGER-AI-Lab/MAmmoTH
- https://arxiv.org/abs/2309.05653

## CAMEL Math

**Disposition: EXCLUDE under the current commercial-training-compatible policy.**

The official card describes 50,000 GPT-4-generated problem-solution pairs across 25 math topics and 25 subtopics. It declares CC BY-NC 4.0 and includes a gated prompt asking users to acknowledge research-only use; its disclaimer also describes the data as research-only and synthetically generated. The non-commercial restriction conflicts with the project's current commercial-training-compatible source policy. Do not accept the gate or use a mirror with a different or missing licence label to bypass the original restriction.

This dataset is also a named component of MathInstruct, so any aggregate or derivative that contains CAMEL Math records must retain that exclusion unless an authoritative, compatible grant is established for the exact records.

Evidence:
- https://huggingface.co/datasets/camel-ai/math
- https://huggingface.co/datasets/camel-ai/math/blob/main/README.md
- https://arxiv.org/abs/2303.17760

## MathQA

**Disposition: CONDITIONAL/HOLD for train-only use after AQuA-RAT source-rights verification; benchmark splits protected.**

The AllenAI card declares Apache-2.0 and reports 29,837 training, 4,475 validation and 2,985 test examples. It says MathQA annotates the AQuA-RAT dataset with a formal operational-program representation: AQuA-RAT supplies the questions, options, rationales and correct options, while MathQA adds annotated formulas and linear formulas. The card's source-dataset field identifies AQuA-RAT. It also leaves several dataset-governance fields (including source language producers, annotators and personal/sensitive information) incomplete.

The Apache-2.0 declaration is useful, but the derivative relationship means the AQuA-RAT source rights and the scope of the MathQA grant must both be checked. If it advances, preserve the original train/validation/test boundaries, use only the verified train partition for any training consideration, and keep validation/test outside training, tokenizer fitting and synthetic-data generation. The program representation is specialist structured supervision rather than ordinary prose and should be assessed for relevance separately.

Evidence:
- https://huggingface.co/datasets/allenai/math_qa
- https://huggingface.co/datasets/allenai/math_qa/blob/main/README.md
- https://math-qa.github.io/math-QA/
- https://aclanthology.org/N19-1245/

## TheoremQA

**Disposition: CONDITIONAL/HOLD for evaluation-only use; exclude from training and tokenizer fitting.**

The official card declares MIT and describes 800 human-expert-annotated question-answer pairs covering more than 350 theorems across mathematics, electrical engineering/computer science, physics and finance. The release has a single 800-row test split and includes a Picture image field as well as text. The authors describe it as a benchmark for evaluating whether language models can apply STEM theorems to university-level questions.

Keep the complete benchmark protected. Before any evaluation use, verify the licence covers all question/answer text and image assets, inspect theorem/source provenance and third-party textbook/paper material, and pin the exact release. Do not reclassify its only split as training merely because the card displays MIT.

Evidence:
- https://huggingface.co/datasets/TIGER-Lab/TheoremQA
- https://huggingface.co/datasets/TIGER-Lab/TheoremQA/blob/main/README.md
- https://github.com/wenhuchen/TheoremQA
- https://arxiv.org/abs/2305.12524

## NumGLUE

**Disposition: CONDITIONAL/HOLD as a protected benchmark; no training use until original task/source rights are verified.**

The reviewed Hugging Face normalized Parquet release declares Apache-2.0 and exposes eight original task types with train, validation and test partitions. Its default `all` configuration is a balanced view capped at 1,000 examples per task type per split; the `type_1` through `type_8` configurations expose each original type at full size. The card reports that the original NumGLUE development split is represented as Hugging Face validation. The normalized repository creates deterministic row IDs from split and source-row index, but the normalized layout is not a substitute for the original benchmark's source provenance or rights.

Pin the original NumGLUE release and this exact normalized revision, preserve all eight task types and original split mappings, and review each component's source/rights independently. Keep validation and test protected; do not use the default balanced view as a substitute for the full source split when checking benchmark contamination. The Apache tag on the normalized repository is not sufficient to clear all upstream tasks and embedded text.

Evidence:
- https://huggingface.co/datasets/tasksource/num-glue
- https://huggingface.co/datasets/tasksource/num-glue/blob/main/README.md
- https://arxiv.org/abs/2204.05660

## Cross-source controls

1. A multi-source instruction dataset must be licensed and traced component by component; its top-level tag cannot erase a non-commercial component or an unlicensed source.
2. Preserve source field, original record ID, source revision, original split, attribution, licence and transformation lineage for every record.
3. Exclude CAMEL Math and all derivatives containing its records under the current commercial-training-compatible policy.
4. Keep missing-licence components such as GSM8K-RFT on HOLD until authoritative terms are identified.
5. Preserve inherited validation/test boundaries from all component datasets and run duplicate/near-duplicate checks before any future split assignment.
6. No source is approved for acquisition or training by this audit. No data was downloaded, copied, sampled, processed or assigned to train, train-validation, dev or final-held-out. No access terms were accepted, permission requests made, contracts entered or payments made.
