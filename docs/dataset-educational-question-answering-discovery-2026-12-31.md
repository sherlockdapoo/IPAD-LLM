# Dataset discovery addendum — educational question answering and explanations (2026-12-31)

**Scope:** Research-only screening of educational and reading-comprehension question/answer datasets. No dataset files were downloaded, processed, approved or assigned to splits.

## 51. Educational QA and explanation candidates

| Source | Coverage / observed scale | Rights and provenance findings | Current decision |
|---|---|---|---|
| [OpenBookQA](https://allenai.org/data/open-book-qa) | English science/common-knowledge QA designed to test use of a supplied set of core facts. TensorFlow Datasets documents 5,957 four-choice questions, 5,167 crowdsourced facts and train/validation/test splits of 4,957/500/500. | The Hugging Face dataset card currently reports an unknown licence. The GitHub source repository has an Apache-2.0 licence, but a Hugging Face discussion records the maintainer's clarification that the repository licence applies to the code repository and the dataset is not hosted there. Therefore the repository licence cannot be assumed to cover the separately distributed dataset files. Crowd-worker identifiers are anonymised in the TFDS schema, but privacy and source-provenance checks remain necessary. | **HOLD.** Obtain explicit dataset-content licensing evidence from the dataset rights holder. Do not infer rights from the Apache-2.0 licence on loader/source code or from TensorFlow documentation terms. If rights are clarified, retain core-fact links, question IDs and original splits; keep validation/test protected and check for overlap with ARC and other science QA benchmarks. |
| [Microsoft Research WikiQA**](https://www.microsoft.com/en-us/download/details.aspx?id=52419) | English open-domain question/sentence pairs. Microsoft's official download page reports 3,047 questions and 29,258 candidate sentences, with 1,473 sentences labelled as answers. Questions were sourced from Bing query logs and linked to Wikipedia pages; candidate answers are Wikipedia summary sentences annotated through crowdsourcing. | The official download page describes the corpus and offers a download but does not establish a clear dataset-content licence or commercial AI-training permission. The question source is search-query logs and the answer sentences originate from Wikipedia, creating separate privacy/provenance and upstream-content rights questions. | **HOLD.** Do not treat public download availability as a training licence. Require a dataset-level rights statement and review query-log privacy, Wikipedia text provenance, attribution and model/checkpoint distribution. If later cleared, preserve source page/revision metadata and keep official evaluation partitions protected. |
| [SciQ](https://huggingface.co/datasets/allenai/sciq) | 13,679 crowdsourced English science exam questions in physics, chemistry, biology and related topics; most examples include a supporting paragraph. | The dataset card declares CC BY-NC 3.0. The non-commercial restriction is incompatible with the project's default commercial-training-compatible policy. | **EXCLUDE under current project policy.** Do not acquire or process unless the rights holder provides a clearly applicable alternative licence or express written permission covering the intended training and distribution. |
| [Natural Questions](https://ai.google.com/research/NaturalQuestions/download) | Real, anonymised and aggregated search queries paired with Wikipedia pages and human annotations; see the separate reasoning addendum for detailed release sizes, rights and split controls. | Google declares CC BY-SA 3.0. Query privacy, Wikipedia lineage and ShareAlike/model-distribution implications remain unresolved. | **HOLD**, as recorded in the reasoning addendum. It is not an approved educational corpus. |
| [AI2 ARC](https://allenai.org/data/arc) | Science question-answering benchmark with challenge/easy subsets and supporting knowledge requirements. The existing research register records the pinned candidate and ShareAlike concern. | CC BY-SA 4.0 is declared in the inspected Hub metadata, but attribution, ShareAlike implications, upstream source content and benchmark contamination remain review requirements. | **CONDITIONAL only as a benchmark-derived candidate.** Preserve exact subset and source split; keep validation/test protected; review rights and overlap before any training decision. |
| [StrategyQA](https://allenai.org/data/strategyqa) | Implicit multi-hop reasoning questions with decompositions and evidence paragraphs; see the separate reasoning addendum. | Dataset-level rights and evidence-paragraph provenance were not established in this review. | **HOLD**, as recorded in the reasoning addendum. |

## 52. Educational QA quality and split controls

- Multiple-choice benchmarks teach a narrow response format and should not dominate general-language pretraining.
- Preserve question, answer options, correct answer, supporting evidence and source identifiers as separate structured fields until a versioned serializer is approved.
- Do not turn answer keys or held-out evaluation material into ordinary training prose.
- Keep official validation/test splits protected from training, tokenizer fitting, prompt design and hyperparameter selection.
- Check for duplicate or paraphrased questions across OpenBookQA, ARC, SciQ, StrategyQA, Natural Questions, WikiQA and any derived instruction/reasoning mixtures.
- Review question ambiguity, answer-key errors, evidence sufficiency, stale facts, annotation disagreement and crowd-worker privacy.
- Dataset cards, code licences, download availability and documentation-site licences are distinct evidence classes. Only a licence that clearly covers the actual dataset content can pass the rights gate.
- No source count is a tokenizer-token count. No token budget or acquisition size is asserted.

## Primary evidence reviewed

- TensorFlow Datasets, [OpenBookQA catalogue entry](https://www.tensorflow.org/datasets/catalog/openbookqa).
- Hugging Face, [OpenBookQA dataset card](https://huggingface.co/datasets/allenai/openbookqa) and [licence clarification discussion](https://huggingface.co/datasets/allenai/openbookqa/discussions/4).
- Allen Institute for AI, [OpenBookQA source repository licence](https://github.com/allenai/OpenBookQA/blob/main/LICENSE) and [dataset page](https://allenai.org/data/open-book-qa).
- Microsoft, [WikiQA official download and dataset description](https://www.microsoft.com/en-us/download/details.aspx?id=52419).
- Hugging Face, [SciQ dataset card and declared CC BY-NC 3.0 licence](https://huggingface.co/datasets/allenai/sciq).
- Google, [Natural Questions official release and licence](https://ai.google.com/research/NaturalQuestions/download).
- Allen Institute for AI, [AI2 ARC dataset page](https://allenai.org/data/arc).

**No source in this addendum is approved.** OpenBookQA and WikiQA remain HOLD pending dataset-content rights; SciQ is excluded under current policy; Natural Questions and StrategyQA remain HOLD; ARC remains conditional under the existing review. No records were downloaded or processed.
