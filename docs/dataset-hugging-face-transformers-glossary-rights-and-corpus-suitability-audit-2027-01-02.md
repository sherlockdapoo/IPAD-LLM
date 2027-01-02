# Hugging Face Transformers Glossary — rights and corpus-suitability audit

**Audit date:** 2027-01-02  
**Source number:** 450  
**Scope:** The English Transformers documentation glossary source file in the official `huggingface/transformers` repository (`docs/source/en/glossary.md`), its rendered documentation page and the repository's Apache License 2.0. This audit excludes linked model repositories, external papers/PEPs, third-party datasets, video embeds, images and material outside the glossary page.

## Executive disposition

**HIGH-PRIORITY CONDITIONAL candidate for English machine-learning, deep-learning, NLP, transformer architecture, tokenization, inference and distributed-training terminology; HOLD acquisition/training pending revision pinning, contributor/third-party review and legal confirmation of model-training scope.**

The official Transformers glossary is expressly intended to define general machine-learning and Transformers-specific terms used throughout the documentation. It includes concepts directly relevant to decoder-only language models and their data/model pipelines: attention masks, autoregressive and causal language modelling, decoder models, input IDs, token IDs, tokenization, position IDs, pretraining, self-supervised learning, inference, transformer architecture, tensor/pipeline parallelism and ZeRO. Entries often include examples and cross-links to related API/documentation topics.

The glossary source is in the official `huggingface/transformers` repository. The repository's root LICENSE is Apache License 2.0. Apache 2.0 permits reproduction, derivative works and distribution subject to its conditions, including providing a copy of the licence, marking modified files, retaining applicable notices and preserving required attribution/NOTICE material. The rendered glossary also contains video embeds and code examples, so a future corpus should be text-only by default and should retain the exact repository revision.

## Rights and provenance evidence

1. **Repository licence.** The official `huggingface/transformers` repository contains an Apache License, Version 2.0. The glossary source file is located within that repository. The repository-level licence is the starting point for the source file, subject to file-specific notices and third-party exclusions.
2. **Apache copyright grant.** Apache 2.0 grants a perpetual, worldwide, non-exclusive, no-charge, royalty-free, irrevocable copyright licence to reproduce, prepare derivative works, publicly display, publicly perform, sublicense and distribute the licensed work, subject to the licence conditions.
3. **Redistribution conditions.** Recipients of the work or derivatives must receive a copy of the licence; modified files must carry prominent notices stating that changes were made; applicable copyright, patent, trademark and attribution notices must be retained; and any required NOTICE file attribution must be reproduced as specified.
4. **Third-party material.** The glossary includes references to external model checkpoints, papers, documentation and other resources. A link or mention does not make the linked resource part of the licensed glossary. Exclude linked external content and any embedded third-party text/media unless independently cleared.
5. **Video and visual embeds.** The rendered page contains a YouTube embed and the documentation site includes Hugging Face branding and interface assets. Exclude videos, images, logos, site chrome and other visual assets from a glossary text corpus.
6. **Code examples.** The glossary includes code snippets and model identifiers. The repository licence may cover repository-authored code, but snippets can reference external model assets or third-party systems. The simplest initial boundary is to exclude code blocks and retain glossary prose/term labels only; any later code-example inclusion should receive separate file- and provenance-level review.
7. **Trademark and endorsement.** Apache 2.0 does not grant trademark rights to use the Hugging Face name or marks to endorse products. Exclude logos and branding and do not imply Hugging Face endorsement.
8. **Contributor and file-level notices.** Apache 2.0 applies to contributions made available under the repository licence, but any file-specific notices or third-party contributions take precedence for those components. Preserve source path, commit revision and all applicable notices; check the exact glossary file before acquisition.
9. **LLM-specific questions.** Apache 2.0 permits derivatives and distribution, but does not expressly address model training or model-weight distribution. Legal review should confirm the intended text extraction, tokenisation, training and model release comply with the licence and notice conditions. No legal conclusion is made about whether model weights are or are not derivative works.

## Corpus suitability and quality

- The glossary is highly relevant to language-model engineering and modern ML systems.
- Relevant term families include tokenization and input IDs; causal language modelling and autoregressive decoders; attention masks and position IDs; pretraining and self-supervised learning; embeddings, backbones and model heads; inference and pipelines; and data/model parallelism.
- Definitions sometimes simplify concepts for documentation readers. Retain the original context and link to the corresponding technical documentation rather than treating each short definition as a complete formal specification.
- The glossary includes examples based on specific Transformers APIs and model families. If included later, keep examples linked to the library version and API release; otherwise omit them from a text-only terminology supplement.
- The documentation is continuously maintained. Pin an exact Git commit SHA, glossary file path, retrieval timestamp and release/version before acquisition; do not use a floating `main` branch snapshot as a reproducible dataset revision.
- Some terms are specific to Hugging Face Transformers, while others are general ML terminology. Preserve a `scope` or `namespace` field so framework-specific usage is not mistaken for a universal definition.
- Definitions and examples may change as library APIs and model architectures evolve. Compare revisions and retain superseded definitions only with explicit version labels.
- Validate duplicate labels, inconsistent terminology, broken cross-references, stale model/API names, code-block extraction boundaries and accidental capture of navigation/embedded media.

## Candidate boundary

**Potential future candidate:** English glossary headings and prose definitions from `huggingface/transformers/docs/source/en/glossary.md`, pinned to an exact repository commit, with term, definition, scope, cross-references, source path, commit SHA and retrieval timestamp retained.

**Exclude:** video embeds, images, logos, site navigation, third-party text/media, linked papers/PEPs/model repositories, code examples unless separately cleared, and any file-specific restricted content.

## Operational and legal gates before any future acquisition

1. Pin the exact `huggingface/transformers` commit SHA and verify the glossary source file and its file-level notices at that revision.
2. Review the root Apache 2.0 licence and any applicable NOTICE or attribution files; preserve required notices and change records.
3. Keep glossary prose separate from code snippets, video embeds, images and third-party links.
4. Preserve term labels, definitions, framework-specific scope, cross-references, source path, repository revision and retrieval timestamp.
5. Compare the pinned glossary against previous revisions and flag changes to API/model names and technical definitions.
6. Obtain legal review of commercial LLM training, text-and-data mining, transformations, derived dataset distribution and model-weight release under Apache 2.0.
7. Measure eligible term count and token yield only after separately approved acquisition and processing.

## Actions not taken

No repository clone, source-file retrieval, API call, bulk download, sample retention, account action, licence acceptance, permission request, acquisition, processing, tokenisation, source approval or split assignment occurred. The public rendered glossary, source-path search result and repository licence page were reviewed for rights and suitability only. No training, model/tokenizer, evaluation, application or infrastructure work occurred.

## Official sources reviewed

- Hugging Face Transformers Glossary: https://huggingface.co/docs/transformers/glossary
- Hugging Face Transformers glossary source: https://github.com/huggingface/transformers/blob/main/docs/source/en/glossary.md
- Hugging Face Transformers repository LICENSE: https://github.com/huggingface/transformers/blob/main/LICENSE
- Apache License 2.0: https://www.apache.org/licenses/LICENSE-2.0

## Research conclusion

The Hugging Face Transformers Glossary is a **HIGH-PRIORITY CONDITIONAL** candidate for English ML/LLM engineering terminology. Its source is within a repository licensed under Apache 2.0, which permits derivative works and distribution subject to notice and attribution requirements. The glossary's continuous updates, code examples, video embeds and third-party links require a pinned revision and narrow text-only boundary. Legal review remains necessary for model training and model-weight implications. No source is approved for acquisition or training.


## Source revision and file-level licence recheck — 2027-01-02

A read-only GitHub API inspection was used to verify the source file's own licence header and an immutable repository revision. The inspected candidate commit is **`bca8e2bce57fcb10b418a54c37b8585d35449c16`** (commit dated 2026-12-31; message concerns serving stop-sequence handling). At that commit:

- `docs/source/en/glossary.md` has Git blob SHA **`ac893e3fbfb472e2f6f60f7150c6dcf6565337c2`** and begins with a file-level copyright notice for 2020 The Hugging Face Team and an explicit Apache License 2.0 header.
- Root `LICENSE` has Git blob SHA **`68b7d66c97d66c58de883ed0c451af2b3183e6f3`** and contains Apache License 2.0.
- The same glossary blob SHA was returned when the file was fetched from `main` during this review, so the inspected source file content matched the pinned commit at that time. This pins the file content, not a promise that the floating branch will remain unchanged.
- A root `NOTICE` path lookup returned 404. This only establishes that no root file at that exact path was available; it is not a claim that no nested or other attribution notices exist. A future approved redistribution review must inspect the relevant repository tree and preserve any applicable NOTICE material.

The raw glossary source includes doc-builder-specific syntax, a YouTube embed component and code examples. A future text-only candidate must explicitly exclude embedded media, navigation/build syntax, code blocks unless separately reviewed, and linked third-party resources. The source file was retrieved read-only through GitHub for header/blob verification; it was not cloned, written to local storage, transformed into a dataset or tokenised.

This improves provenance reproducibility but does not change the disposition: **HIGH-PRIORITY CONDITIONAL**; acquisition/training remain on HOLD pending contributor/third-party checks and legal review of LLM training and model-weight distribution. No source approval or processing is implied.

Pinned references:
- [Glossary source at the inspected commit](https://github.com/huggingface/transformers/blob/bca8e2bce57fcb10b418a54c37b8585d35449c16/docs/source/en/glossary.md)
- [Repository LICENSE at the inspected commit](https://github.com/huggingface/transformers/blob/bca8e2bce57fcb10b418a54c37b8585d35449c16/LICENSE)
- [Apache License 2.0 text](https://www.apache.org/licenses/LICENSE-2.0)


## 2027-01-02 glossary-file history and AI-assisted copy-edit review

A read-only GitHub commit-history query scoped to `docs/source/en/glossary.md` returned 13 commits in the available path history response. One commit in that history, `e01524f54c203594d7a64c460493d53f50ad3da7` (2026-07-31), includes the co-author trailer `Claude Fable 5 <noreply@anthropic.com>`. Its patch to the English glossary was inspected separately from the other 191 files in that repository-wide commit. The glossary-specific changes are limited to (a) the standard doc-builder boilerplate grammar correction “contain” → “contains”, (b) a grammar correction “Shards gets” → “Shards get”, and (c) heading capitalisation “token Type IDs” → “token type IDs”. No technical definition or explanatory paragraph was added or substantively rewritten in this commit's glossary patch.

The pinned audit revision `bca8e2bce57fcb10b418a54c37b8585d35449c16` is a descendant of that commit according to GitHub's compare endpoint (2,010 commits ahead, zero behind), so the copy-edit change is part of the inspected revision's history. This is positive evidence of limited AI-assisted copy editing in the source history, not proof that all glossary material was AI-authored or that no other AI-assisted contributions exist. The scoped history response is not a full contributor-level rights audit; retain the per-file Apache 2.0 notice and repository licence, and keep external citations, embedded media, code examples and linked third-party material outside the text-only candidate unless separately cleared.

**Disposition unchanged:** HIGH-PRIORITY CONDITIONAL / HOLD. This history check does not resolve legal treatment of LLM training, tokenisation, derived corpus or model-weight distribution and does not approve acquisition. No glossary file was downloaded for corpus processing; the GitHub API returned the file's source in a read-only provenance check only. No local copy, extraction, tokenisation, split assignment or training occurred.

Evidence inspected: commit `e01524f54c203594d7a64c460493d53f50ad3da7` and compare from that commit to pinned revision `bca8e2bce57fcb10b418a54c37b8585d35449c16`.
