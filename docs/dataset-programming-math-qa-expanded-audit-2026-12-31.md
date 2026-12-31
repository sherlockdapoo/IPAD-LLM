# Expanded programming, mathematics and educational-QA source audit

**Research date:** 2026-12-31  
**Scope:** Documentation-only research across programming/software engineering, mathematics/reasoning and educational question-answering. No dataset payloads were downloaded, processed, approved or assigned to splits.

## Programming and software engineering

### CodeSearchNet

**Disposition: HOLD pending file-level provenance and licence-filter verification.**

The official project distinguishes the MIT-licensed repository code/documentation from the source code included as dataset records. Its README says the original source-code licences are distributed with each language's data in `_licenses.pkl`. Therefore, the repository's MIT licence does not license the collected code. Any future consideration must preserve the per-record repository/file provenance and SPDX licence, exclude records whose original licence is not explicitly accepted by the project's policy, and retain attribution/notices where required. The upstream repository is archived (read-only), so a pinned dataset release and its licence metadata must be preserved.

Evidence:
- https://github.com/github/CodeSearchNet
- https://github.com/github/CodeSearchNet/blob/master/LICENSE

### The Stack v1 and The Stack v2

**Disposition: HOLD for this project; not a practical laptop acquisition target.**

BigCode documents The Stack v1 as a multi-terabyte source-code collection and explains that licensing is inherited from each original repository/file, with provenance metadata and a removal/opt-out process. Its v1.1 release excluded MPL/EPL/LGPL weak-copyleft files and included a much broader permissive-licence allowlist, but it still requires users to follow each original licence and keep current with removal updates.

The Stack v2 is substantially larger: its current dataset card reports approximately 67.5 TB full and 32.1 TB deduplicated, with an opt-out history. The deduplicated repository describes SWHIDs rather than embedding file content, so retrieval is a separate and consequential step. This scale is incompatible with the project's current local laptop storage and compute envelope. Do not acquire the full corpus. A future narrow, source-specific sample would still require file-level licence, provenance, opt-out freshness, attribution, secret/privacy and security screening; a dataset-level label is insufficient.

Evidence:
- https://www.bigcode-project.org/docs/about/the-stack/
- https://huggingface.co/datasets/bigcode/the-stack-v2
- https://huggingface.co/datasets/bigcode/the-stack-v2-dedup
- https://github.com/bigcode-project/opt-out-v2

### Mostly Basic Python Problems (MBPP)

**Disposition: HOLD pending original dataset-content licence confirmation; protect benchmark partitions.**

The original Google Research README describes approximately 1,000 crowdsourced Python programming problems, each with a task description, solution and automated tests. It defines task IDs 601–974 as training, 511–600 as validation, 11–510 as testing, and 1–10 as few-shot prompt examples not used for training. The Hugging Face mirror displays CC BY 4.0, but the original README does not itself state a dataset-content licence. The repository's general software licence cannot be assumed to grant rights in crowdsourced task text and solutions. Require confirmation from the original dataset authors or an authoritative release notice before acquisition. Keep test IDs 11–510 and few-shot IDs 1–10 outside training; do not treat the full 974-task benchmark as a training corpus.

Evidence:
- https://github.com/google-research/google-research/tree/master/mbpp
- https://huggingface.co/datasets/Muennighoff/mbpp

### APPS (Automated Programming Progress Standard)

**Disposition: HOLD pending dataset-content rights and source-problem lineage.**

The official repository describes a programming benchmark with a downloadable dataset of approximately 1.3 GB and provides training/evaluation code. GitHub displays an MIT licence for the repository, but that does not establish a licence for the competition/interview problem statements, test cases or collected solutions in the separate dataset archive. Establish each source platform's rights, original problem author terms, redistribution permission and benchmark split before any future use. Keep evaluation problems protected and do not import the benchmark wholesale into pretraining or instruction tuning.

Evidence:
- https://github.com/hendrycks/apps
- https://arxiv.org/abs/2105.09938

### Code Alpaca and Stanford Alpaca

**Disposition: EXCLUDE under the project's commercial-training-compatible policy unless a separate compatible grant is obtained.**

Stanford's original release explicitly labels its 52K instruction dataset CC BY-NC 4.0 and states that the dataset and models trained with it are for research/non-commercial use. The repository's Apache-2.0 code licence is separate from its data licence. Code Alpaca is a downstream code-instruction project built on the Alpaca/Self-Instruct approach; do not infer a permissive data licence from the repository's software licence or from the fact that examples are generated. Its own dataset rights and inherited prompt/seed-data lineage remain unverified, so it is HOLD independently; it must not be used as a route around the Stanford Alpaca non-commercial restriction.

Evidence:
- https://github.com/tatsu-lab/stanford_alpaca
- https://github.com/sahil280114/codealpaca

## Mathematics and quantitative reasoning

### MathQA

**Disposition: HOLD pending original AQuA-RAT rights reconciliation.**

The Hugging Face MathQA card displays Apache-2.0, but its own dataset summary says it was created by annotating the AQuA-RAT dataset with operational programs. The original AQuA-RAT repository describes roughly 100,000 crowdsourced algebra word problems and rationales but does not state a dataset-content licence in its README. The repository's software licence cannot be presumed to cover the question/rationale corpus. The derivative's mirror tag alone is insufficient to clear the upstream text, annotations or solutions. Require an explicit rights chain for AQuA-RAT and MathQA, plus a pinned source revision, before acquisition.

Evidence:
- https://huggingface.co/datasets/allenai/math_qa
- https://github.com/google-deepmind/AQuA

### AQuA-RAT

**Disposition: HOLD pending dataset-content licence and contributor-rights evidence.**

The original project describes approximately 100,000 multiple-choice algebra problems with natural-language rationales and separate train/dev/test files. Its README documents the data structure and crowdsourcing but does not provide a clear data licence. A GitHub repository licence, where present, must be treated as software-only unless the dataset files are expressly included. Preserve original split identities and do not use evaluation material as training data.

Evidence:
- https://github.com/google-deepmind/AQuA

## Educational question-answering and reading comprehension

### Natural Questions

**Disposition: HOLD pending ShareAlike and underlying Wikipedia-content review; protect evaluation splits.**

Google's official release states CC BY-SA 3.0 and reports approximately 307,000 training examples, 8,000 development examples and 8,000 test examples. It offers a simplified training representation of about 4 GB, while the full release is about 42 GB and includes rendered Wikipedia HTML. The questions originate from real search queries and answers are annotated against Wikipedia pages. The ShareAlike obligation and source-page rights need legal review before considering training; keep development/test material protected and account for page snapshots, contributor annotations and possible benchmark contamination.

Evidence:
- https://ai.google.com/research/NaturalQuestions/download
- https://github.com/google-research-datasets/natural-questions

### BoolQ

**Disposition: HOLD pending ShareAlike and passage-source review; protect evaluation partitions.**

The original dataset README and Hugging Face card identify CC BY-SA 3.0. It contains 15,942 naturally occurring yes/no questions paired with passages, with 9,427 training, 3,270 development and 3,245 test examples. Passage/page provenance and the ShareAlike consequences require review; retain the original split boundaries and exclude dev/test from any training manifest.

Evidence:
- https://github.com/google-research-datasets/boolean-questions
- https://huggingface.co/datasets/google/boolq

### WikiQA

**Disposition: HOLD pending an explicit dataset-content licence and rights basis for Bing-query-derived questions and Wikipedia passages.**

Microsoft's official download page reports 3,047 questions and 29,258 candidate sentences, including 1,473 labelled answer sentences. It says questions were sourced from Bing query logs and candidate answers from Wikipedia article summaries. The official download page makes the corpus publicly available but does not itself provide an explicit dataset-content licence. Public availability is not a training grant; the HF mirror also lists the licence as `other`. Obtain authoritative rights clarification before any acquisition.

Evidence:
- https://www.microsoft.com/en-us/download/details.aspx?id=52419
- https://huggingface.co/datasets/microsoft/wiki_qa

### SQuAD 1.1 and 2.0

**Disposition: HOLD pending dataset-content licensing and Wikipedia source-work review.**

The official Stanford project describes SQuAD as crowdworker-authored questions over Wikipedia articles, with answers grounded in passage spans; SQuAD 2.0 adds unanswerable adversarial questions. The official overview does not provide a sufficiently clear dataset-content licence for this project’s acquisition policy. Do not infer rights from the Wikipedia source licence alone: question/annotation contributions and the assembled dataset need their own rights basis. Preserve benchmark partitions and prevent test examples from entering training.

Evidence:
- https://rajpurkar.github.io/SQuAD-explorer/

### OpenBookQA

**Disposition: HOLD pending dataset-content and source-fact rights confirmation.**

The AllenAI repository contains an Apache-2.0 LICENSE file, but the existence of a repository software licence is not by itself proof that all question text, answer choices, facts and third-party source material are covered by that grant. Confirm the dataset-specific licence notice and source-fact provenance. If it advances, keep official evaluation partitions protected and verify that question and fact records are not duplicated from held-out sources.

Evidence:
- https://github.com/allenai/OpenBookQA
- https://github.com/allenai/OpenBookQA/blob/main/LICENSE
- https://huggingface.co/datasets/allenai/openbookqa

### SciQ

**Disposition: EXCLUDE under the project's commercial-training-compatible policy.**

The reviewed AllenAI dataset card states CC BY-NC 3.0. Its source-provenance, annotator and privacy sections are also incomplete. Do not treat its public availability or an alternate mirror as permission for commercial model training absent a separate compatible grant.

Evidence:
- https://huggingface.co/datasets/allenai/sciq

### ARC

**Disposition: unchanged — CONDITIONAL/HOLD under the existing audit.**

The reviewed mirror displays CC BY-SA 4.0, and the existing Phase 3 addendum already records the ShareAlike, source-provenance and benchmark-split gates. This batch makes no new approval or change to that disposition.

Evidence:
- https://huggingface.co/datasets/allenai/ai2_arc

## Cross-source engineering and acquisition controls

1. **Separate software and dataset licences.** A repository's MIT/Apache licence does not automatically license crowdsourced questions, source code, answer text, annotations or third-party source works.
2. **Preserve original provenance.** Store immutable release/revision, publisher, source URLs, record IDs, per-record licence evidence and attribution requirements.
3. **Do not collapse ShareAlike obligations.** CC BY-SA 3.0/4.0 sources require a separate legal review of transformations, corpus distribution and model/checkpoint distribution before use.
4. **Protect benchmarks.** Maintain test/dev/few-shot partitions outside training manifests; add source-level and near-duplicate checks to prevent leakage.
5. **Treat mirrors as discovery aids, not final authority.** Resolve conflicts against original publisher terms and release records.
6. **Measure actual corpus properties later.** No row counts, archive sizes or claimed token totals in this audit are verified downloads or tokenizer counts. Use the approved tokenizer and exact serializer only after acquisition is authorised.
7. **No acquisition occurred.** This document records research dispositions only. No dataset payloads, code files, problem statements or question examples were downloaded or copied.

