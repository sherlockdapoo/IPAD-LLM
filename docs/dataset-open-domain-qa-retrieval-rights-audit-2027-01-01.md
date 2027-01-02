# Open-Domain QA and Retrieval Dataset Rights Audit

**Research date:** 2027-01-01  
**Scope:** MS MARCO, ORCAS and HotpotQA. Natural Questions is not re-audited here because it already has dedicated HOLD assessments in the existing reasoning and educational-QA addenda.  
**Disposition:** MS MARCO and ORCAS are **EXCLUDE** under the current commercial-training-compatible source policy. HotpotQA is **CONDITIONAL / HOLD** pending legal review of CC BY-SA 4.0 obligations, source lineage and benchmark isolation. This is preliminary screening, not legal advice or final clearance.

## 241. MS MARCO — scope, scale and rights

Microsoft describes MS MARCO as a family of machine-reading-comprehension and information-retrieval datasets spanning question answering, passage/document ranking, keyphrase extraction and conversational search. The official document-ranking page lists a 3.2-million-document corpus and 367,013 training queries. The passage-ranking page lists 8,841,823 passages and 1,010,916 queries; some supplied training artifacts are very large (including a 272.2 GB full training-triples file and a 175 GB top-1000 training file).

The controlling Terms and Conditions state that MS MARCO is intended **only for non-commercial research**, is provided without extending any licence or other intellectual-property rights, and may include documents for which Microsoft does not own the underlying rights. Use automatically signifies agreement to those terms, and violation terminates use rights. A CC BY 4.0 licence shown for Microsoft's website documentation or repository material is not a licence for the dataset itself.

**Disposition: EXCLUDE** from the current acquisition/training plan. The non-commercial-only purpose is incompatible with the project's current commercial-training-compatible source policy, and the terms expressly do not grant underlying document rights.

Sources:
- [MS MARCO Terms and Conditions](https://microsoft.github.io/msmarco/Notice.html).
- [MS MARCO document and passage ranking datasets](https://microsoft.github.io/msmarco/Datasets.html).

## 242. ORCAS — rights boundary

The same official Microsoft Terms and Conditions expressly cover both MS MARCO and ORCAS. They state non-commercial research purpose only, no extension of licence or other intellectual-property rights, and warn that Microsoft may not own rights in underlying documents. No separate ORCAS dataset-content licence or commercial training grant was established in this review.

**Disposition: EXCLUDE** under the current policy. Do not infer that Microsoft's repository code/documentation licence covers ORCAS data or the underlying source documents.

Source: [MS MARCO and ORCAS Terms and Conditions](https://microsoft.github.io/msmarco/Notice.html).

## 243. HotpotQA — dataset and source-corpus licence

The HotpotQA project describes a multi-hop question-answering corpus with supporting-fact annotations. Its official homepage states that the dataset is distributed under CC BY-SA 4.0 and separately states that the processed Wikipedia corpus used in its creation is also released under CC BY-SA 4.0. The project repository distinguishes the dataset licence from the Apache 2.0 licence on its baseline code; the software licence must not be substituted for the data licence.

The public repository describes the JSON fields as question, answer, supporting facts, context paragraphs, question type and difficulty level. It documents training, development and test files separately. The fullwiki test file is published without answer/supporting-fact labels, while dev sets are available for local evaluation. These benchmark partitions must remain isolated from any training corpus; use of test material as training data would undermine the benchmark.

CC BY-SA 4.0 is an attribution and ShareAlike licence, not a public-domain dedication. The dataset's explicit licence is a useful rights signal, but it does not settle how ShareAlike applies to tokenised/filtered training examples, model weights/checkpoints, generated outputs or later distribution. The provenance and rights of every included third-party element should still be checked against the release documentation and underlying source material.

**Disposition: CONDITIONAL / HOLD.** Retain as a candidate for a later legal review, but do not acquire or train on it now. Require a documented attribution strategy, source/release pin, ShareAlike analysis for the complete model lifecycle, and benchmark split controls before any approval.

Sources:
- [HotpotQA official homepage](https://hotpotqa.github.io/) — dataset and processed Wikipedia corpus CC BY-SA 4.0 notices.
- [HotpotQA repository README](https://github.com/hotpotqa/hotpot) — release files, schema, benchmark split descriptions and distinction between dataset and code licences.

## 244. Cross-source decision and acquisition gates

| Source | Rights signal | Current disposition | Main blocker |
|---|---|---|---|
| MS MARCO | Non-commercial research only; no dataset/IP licence grant; underlying document rights may not be held by Microsoft | EXCLUDE | Conflicts with commercial-training-compatible policy; source-document rights unresolved |
| ORCAS | Same published terms as MS MARCO | EXCLUDE | Non-commercial-only terms and no underlying rights grant |
| HotpotQA | Dataset and processed Wikipedia corpus stated as CC BY-SA 4.0 | CONDITIONAL / HOLD | ShareAlike lifecycle implications, attribution implementation and source-item provenance |
| Natural Questions | Existing dedicated audits | HOLD (unchanged) | Refer to existing reasoning and educational-QA audits; no new decision in this addendum |

Before any candidate is approved, a later acquisition plan must pin exact release URLs and hashes, preserve source and licence provenance, document attribution and any ShareAlike analysis, validate duplicates and source overlap, protect dev/test partitions, and record privacy/quality screening. No benchmark split is reassigned by this audit.

## Current project status

- No MS MARCO, ORCAS, HotpotQA or Natural Questions files, records, passages, questions, labels or metadata were downloaded, copied, sampled or processed.
- No source was approved or assigned to train, train-validation, dev or final-held-out manifests.
- No permission request, licence acceptance, registration, contract or payment occurred.
- No model, tokenizer, application, training configuration, evaluation material or infrastructure changed.
- No local tests were run; this is documentation-only work.

## Primary sources reviewed

1. Microsoft, [MS MARCO Terms and Conditions](https://microsoft.github.io/msmarco/Notice.html).
2. Microsoft, [MS MARCO Datasets](https://microsoft.github.io/msmarco/Datasets.html).
3. HotpotQA project, [official homepage](https://hotpotqa.github.io/).
4. HotpotQA project, [official repository README](https://github.com/hotpotqa/hotpot).
