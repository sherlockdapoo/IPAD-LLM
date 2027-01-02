# Scientific question-answering dataset rights and provenance audit

**Research date:** 2026-12-31  
**Scope:** Documentation-only screening. No dataset payloads were downloaded, processed, or approved.

## SciQA (Open Research Knowledge Graph)

**Preliminary disposition: CONDITIONAL — high-priority small science/technical QA candidate, not approved.**

The published dataset card describes 2,565 question/answer records paired with SPARQL queries against the Open Research Knowledge Graph (ORKG). It reports a 70% training, 10% validation and 20% test split, and describes 100 manually authored questions plus 2,465 automatically generated questions. The card states CC BY 4.0. The reported archive is small (14.9 kB on the dataset page), but that figure is the hosted repository file size, not a verified expanded corpus size or token count.

Rights and provenance gates:
- Preserve the exact dataset-card revision and original Zenodo deposit/release identity before any future acquisition; the current review did not establish an immutable source revision.
- Verify the CC BY 4.0 notice against the original deposit and paper, including attribution requirements and any third-party elements.
- Establish whether generated questions, SPARQL queries and answer values inherit the dataset licence and whether the underlying ORKG facts/labels have independent provenance or attribution requirements.
- The dataset card's example contains research-entity names and code links; inspect fields for external URLs, identifiers and third-party content before any processing.
- The Hugging Face dataset viewer currently fails because the repository contains a legacy dataset-loading script unsupported by the current viewer runtime. This is an access/tooling issue, not evidence that the data is corrupt.
- Treat this as structured QA/reasoning data, not general prose. Normalise and validate SPARQL only in a later approved processing phase; do not execute untrusted queries against external endpoints.
- Keep validation and test partitions protected. Only consider the documented training partition for future training after rights, integrity, split and leakage checks.

Evidence:
- Dataset card: https://huggingface.co/datasets/orkg/SciQA
- Dataset paper: https://doi.org/10.1038/s41598-023-33607-z
- The card reports 2,565 records and the 70/10/20 split, and states CC BY 4.0.

## ScienceQA

**Preliminary disposition: EXCLUDE under the project's commercial-training-compatible policy, unless a separate compatible grant is obtained.**

The official project page describes 21,208 multimodal questions and explicitly states CC BY-NC-SA. A Hugging Face mirror displays a different CC BY-SA tag. The original project's explicit non-commercial restriction is decisive for this screening; the mirror's metadata does not override it. The dataset also includes curriculum-derived contexts, images, lectures and explanations, so third-party/source-level rights would require review even if licensing were resolved.

Evidence:
- Official project page: https://scienceqa.github.io/
- Mirror metadata: https://huggingface.co/datasets/derek-thomas/ScienceQA

Do not use the mirror's more permissive tag as a basis for acquisition or training.

## GPQA

**Preliminary disposition: HOLD — protected benchmark; do not use for training.**

The reviewed dataset card describes 448 expert-authored multiple-choice questions in biology, physics and chemistry and identifies CC BY 4.0. It also explicitly asks users not to reveal examples publicly to reduce benchmark leakage into foundation-model training corpora. Preserve the benchmark's integrity: do not ingest examples into the training corpus, do not reproduce examples in documentation, and reserve any future authorised evaluation use for a separate protected evaluation workflow.

Evidence:
- Dataset card: https://huggingface.co/datasets/Idavidrein/gpqa

## Corpus engineering implications

- None of these sources is approved for acquisition.
- No source files, examples, question text or benchmark answers were copied into this document.
- Do not combine licence labels from mirrors with original-source terms without resolving the discrepancy.
- If SciQA advances later, record the exact release, archive hash, original notice, attribution text, record counts by split, field inventory, source/URL counts, duplicate and near-duplicate results, and true tokenizer token counts.
- Preserve GPQA and all SciQA validation/test material outside the training manifest.

