# NumPy Glossary — rights and corpus-suitability audit

**Audit date:** 2027-01-02  
**Source number:** 454  
**Scope:** The official NumPy glossary in the versioned NumPy 1.26 and 2.x documentation, the NumPy documentation licence page and the NumPy repository's documentation-licence statement. This audit excludes the full user guide, API reference, example gallery, external packages, linked websites, third-party datasets, binary wheels and bundled native libraries.

## Executive disposition

**HIGH-PRIORITY CONDITIONAL candidate for English numerical-computing, array programming, tensor/data representation, memory-layout, indexing, vectorization and scientific-Python terminology; HOLD acquisition/training pending exact-version pinning, third-party-content review and legal confirmation of model-training scope.**

The NumPy glossary defines concepts central to numerical computing and scientific Python: ndarray and array-like objects, dimensions, axes, broadcasting, indexing, strides, contiguous memory, views and copies, data types, byte order, ufuncs, vectorization, masked arrays and related terms. It includes code examples that clarify shape, indexing, memory and casting behaviour. This can complement Python and ML glossaries by giving precise definitions for array and tensor operations used throughout data processing and model pipelines.

NumPy's official licence documentation states that both source code and documentation are licensed under the BSD 3-Clause License. The BSD licence permits redistribution and modification, subject to retaining the copyright notice, conditions and disclaimer and not using contributor names for endorsement. The glossary should be pinned to a specific release; a current stable documentation URL is mutable, and definitions/examples can change across NumPy versions.

## Rights and provenance evidence

1. **Documentation licence.** NumPy's official `doc/source/license.rst` states that NumPy source code and documentation are licensed under BSD 3-Clause (SPDX `BSD-3-Clause`). This directly covers the official documentation, including the glossary, subject to any file-specific notice.
2. **BSD 3-Clause permissions and conditions.** NumPy's licence permits redistribution and use in source and binary forms, with or without modification, provided source redistributions retain the copyright notice, conditions and disclaimer; binary redistributions reproduce the notice and disclaimer in accompanying documentation/materials; and the NumPy Developers' or contributors' names are not used to endorse derived products without prior written permission.
3. **Contributor provenance.** NumPy is maintained by a broad community. Its About page identifies institutional and individual contributors, and the documentation licence identifies NumPy Developers as copyright holders. Preserve the copyright notice and any applicable file-level attribution.
4. **Third-party components.** NumPy's repository includes vendored components with their own licences. These components are not the same as the glossary prose, but their presence demonstrates why file-level notices matter. Exclude third-party package documentation, external linked content, images and code copied from other projects unless separately cleared.
5. **Code examples.** Glossary entries include NumPy code snippets and output. The repository documentation licence covers NumPy documentation, but any snippet explicitly attributed to another source or copied from a third-party project requires separate review. A text-only glossary corpus can omit code blocks; if examples are included, keep source path and licence metadata.
6. **Branding and endorsement.** BSD 3-Clause does not grant rights to use NumPy names or contributor names to endorse derived products. Exclude logos and branding and do not imply NumPy endorsement.
7. **Version scope.** NumPy's glossary evolves with array APIs, dtype behaviour, indexing and memory-layout details. Keep version labels explicit. NumPy 1.26 documentation is a useful earlier baseline; NumPy 2.x documentation should be stored as a separate snapshot, not silently merged.
8. **LLM-specific questions.** BSD 3-Clause permits modification and redistribution, but does not expressly discuss LLM training, tokenisation, derived corpora or model-weight distribution. Legal review should confirm the intended use and notice/attribution requirements in the training and release context.

## Corpus suitability and quality

- The glossary is a focused technical terminology source rather than a general-purpose prose corpus.
- Core terms include array, ndarray, array scalar, array-like, shape, axis, broadcasting, indexing, strides, C/Fortran order, contiguous, dtype, casting, byte order, ufunc, vectorization, view and copy.
- Several terms are NumPy-specific conventions or API meanings. Preserve the framework namespace and version; do not present them as universal definitions where semantics differ across Python, PyTorch, JAX or other array libraries.
- The glossary's examples show concrete operations and outputs. Preserve code/example boundaries if included, and ensure examples remain linked to the exact NumPy version.
- NumPy's documentation is versioned. Pin the release URL, source revision and retrieval timestamp; do not use the floating `stable` or `devdocs` URL as a reproducible dataset version.
- The NumPy 1.26 glossary can support an older baseline, while 2.x glossaries capture later changes. Compare definitions and retain version deltas explicitly.
- Validate aliases, duplicate terms, changed dtype semantics, indexing behaviour, memory-layout definitions, broken cross-references and encoding.
- This source is best used as a supplementary terminology set for scientific computing and data pipelines, not as a replacement for the NumPy User Guide or API Reference.

## Candidate boundary

**Potential future candidate:** English term headings and prose definitions from the official NumPy glossary, pinned to specific 1.26 and 2.x documentation revisions, with term aliases, definition, section, version, canonical URL and applicable attribution retained.

**Exclude:** third-party package documentation, external linked material, images, logos, unrelated documentation, and any example or component with a different file-level licence unless separately cleared.

## Operational and legal gates before any future acquisition

1. Select exact NumPy documentation releases and pin their source revisions.
2. Verify the glossary source file and any file-level notices at each selected revision.
3. Preserve the BSD 3-Clause copyright notice, conditions and disclaimer in any distributed source-derived corpus or accompanying documentation as required.
4. Keep 1.26 and 2.x definitions separate; record version-specific behaviour and API changes.
5. Extract only glossary terms and definitions initially; keep code examples separate and exclude third-party snippets or external links unless cleared.
6. Preserve term aliases, section hierarchy, cross-references, exact version, source URL and retrieval timestamp.
7. Obtain legal review of commercial LLM training, tokenisation, derived dataset distribution and model-weight implications under BSD 3-Clause.
8. Measure eligible term counts and token yield only after separately approved acquisition and processing.

## Actions not taken

No repository clone, source-file retrieval, API call, bulk download, sample retention, account action, licence acceptance, permission request, acquisition, processing, tokenisation, source approval or split assignment occurred. Official versioned glossary, NumPy documentation-licence and repository policy pages were viewed for rights and suitability research only. No training, model/tokenizer, evaluation, application or infrastructure work occurred.

## Official sources reviewed

- NumPy 2.5 Glossary: https://numpy.org/doc/stable/glossary.html
- NumPy 1.26 Glossary: https://numpy.org/doc/1.26/glossary.html
- NumPy Documentation Licence: https://numpy.org/doc/stable/license.html
- NumPy Documentation Licence source: https://github.com/numpy/numpy/blob/main/doc/source/license.rst
- NumPy repository README / project information: https://numpy.org/about/
- NumPy repository licence metadata: https://github.com/numpy/numpy/blob/main/pyproject.toml

## Research conclusion

The official NumPy Glossary is a **HIGH-PRIORITY CONDITIONAL** candidate for numerical-computing and array-programming terminology. NumPy expressly licenses its documentation under BSD 3-Clause, permitting modification and redistribution subject to retaining notices and avoiding endorsement. Version-specific API semantics and third-party references/examples must be separated. Legal review remains necessary for LLM training and model-weight distribution. No source is approved for acquisition or training.


## NumPy 2.6.0 release and documentation-version follow-up — 2027-01-02

The official NumPy homepage now identifies **NumPy 2.6.0** as the latest release and gives its release date as **2026-12-28**. The official 2.6.0 release notes are published under the development documentation site, whose manual identifies itself as **2.7.dev0**. The 2.6.0 notes document new API/terminology-relevant changes, including `numpy.top_k`, `numpy.minmax`, new abstract DType classes, DLPack support for NumPy scalars, and changes to `StringDType`; they also record deprecations/removals such as `numpy.isfortran` and `numpy.typing.mypy_plugin`.

At the same time, the official `/doc/stable/` manual still identifies itself as **NumPy 2.5** and its glossary/licence pages are served from that 2.5 manual. Direct attempts to open `/doc/2.6/glossary.html` and `/doc/2.6/license.html` returned inaccessible-resource errors. The development manual exposes the 2.6.0 release notes but identifies itself as 2.7.dev0; it must not be silently treated as an immutable 2.6.0 documentation snapshot. These are separate release/documentation states, not evidence that a 2.6 glossary or licence page does not exist.

The accessible 2.5 documentation licence page reproduces the BSD 3-Clause conditions: retain the copyright notice, conditions and disclaimer in source redistributions; reproduce them in accompanying material for binary redistributions; and do not use the NumPy Developers' or contributors' names for endorsement without prior written permission. NumPy's current documentation-source licence page states that NumPy source code and documentation are BSD 3-Clause. The repository's vendored components and wheel-bundled libraries have separate licences, but those software/binary components are outside this glossary-only scope and must not be conflated with the documentation licence.

**Revision policy update:** keep the 1.26 glossary as a distinct historical baseline; retain the accessible 2.5 glossary as a separately labelled snapshot; add 2.6.0 only when its exact released documentation artefact and applicable licence page can be pinned and inspected. Do not use floating `stable` or `devdocs` as an immutable 2.6.0 source. Compare glossary definitions against the 2.6.0 release notes for changed API terms, but do not ingest the release notes under this glossary audit.

The candidate remains **HIGH-PRIORITY CONDITIONAL**. The 2.6.0 discovery strengthens the need for version pinning; it does not alter the BSD 3-Clause rights analysis or establish LLM training/model-weight treatment. No NumPy corpus or glossary file was downloaded, extracted or processed. No source approval or split assignment occurred.

Additional official evidence:
- [NumPy homepage and latest release notice](https://numpy.org/) — identifies NumPy 2.6.0 and release date 2026-12-28.
- [NumPy 2.6.0 release notes](https://numpy.org/devdocs/release/2.6.0-notes.html) — released 2026-12-28, served from the 2.7.dev0 development manual.
- [Current stable documentation index](https://numpy.org/doc/stable/) and [stable glossary](https://numpy.org/doc/stable/glossary.html) — still identify as NumPy 2.5 at review time.
- [Stable documentation licence page](https://numpy.org/doc/stable/license.html) and [repository documentation licence source](https://github.com/numpy/numpy/blob/main/doc/source/license.rst) — BSD 3-Clause for source and documentation.
- [Repository packaging metadata](https://github.com/numpy/numpy/blob/main/pyproject.toml) — documents additional licences for vendored components; not a substitute for the glossary's documentation licence.


## 2027-01-02 NumPy 2.6.0 release-tag source pin

A read-only Git reference lookup now resolves the annotated release tag `v2.6.0` (tag object `45bb8e9c7e0683ac0664b42b226f689145e2086f`) to source commit **`58ae584403051dcd2056843dab10787c4647df74`**, dated 2026-12-28T17:32:03Z. The tag message identifies it as the NumPy 2.6.0 release and contains a PGP signature block; the signature was not cryptographically verified in this review. The commit tree is `1905fe1c618a1d773f59b0e1d12e26f0f75040b2`.

At that release commit, Git tree metadata pins:

- `doc/source/glossary.rst`: blob `5d3fa78e6fcd6da56e16b31a1fbafea46c609630`, 18,888 bytes.
- `doc/source/license.rst`: blob `087753cc31f6d6bb327a00a9e64a640cca107988`, 2,612 bytes.
- Root `LICENSE.txt`: blob `25784aa10df37635b7f6a1f87781b767dabcff4d`, 1,543 bytes.
- `pyproject.toml`: blob `3215eca83b93a958147d0f788133560354be3a99`, 14,142 bytes.

The current `main` head at the time of comparison was `19f26db5eb625885d1eb63bf7de0070423ee2595` (2027-01-02T01:27:20Z). Its glossary, documentation-licence and root LICENSE blobs are identical to the v2.6.0 release tag, while `pyproject.toml` differs. This confirms the glossary/licence source files are unchanged between that release tag and current main at the time of review.

This closes the source-file identity gap for a reproducible 2.6.0 glossary candidate, but not the documentation-build gap: the public stable site still identifies as 2.5 and the 2.6.0 release notes are served from a 2.7.dev0 development manual. Use the pinned v2.6.0 source blobs for a future release-specific candidate and keep the generated docs build identity separate. The tag's signature block is recorded but not verified; no assertion of cryptographic authenticity is made.

Only Git ref, commit and tree metadata were inspected; no glossary or licence file content was retrieved in this step. No source acquisition, processing, tokenisation, approval or split assignment occurred. The candidate remains HIGH-PRIORITY CONDITIONAL / HOLD pending legal review of LLM training/model-weight scope and any file-level third-party provenance.


## 2027-01-02 current official licence-page and packaging-boundary recheck

Reopened the current NumPy 2.5 stable documentation licence page and the repository's current `doc/source/license.rst` and `pyproject.toml`. The stable manual identifies itself as NumPy 2.5; its licence page reproduces the BSD 3-Clause notice and copyright line. The repository documentation-source licence statement expressly applies BSD 3-Clause to NumPy source code and documentation. This supports the glossary documentation rights basis independently of the Python package metadata.

The current repository `pyproject.toml` is packaging metadata for the moving development tree (the retrieved preview identifies version 2.7.0.dev0 and Python >=3.13). Its SPDX expression and enumerated vendored-component licences concern packaging/source-distribution artefacts and bundled components; they must not be substituted for the separate documentation licence or used to infer the licence of an individual glossary passage. Likewise, the NumPy documentation licence page distinguishes the BSD-licensed documentation from libraries bundled into published binary wheels, which have their own notices. Those wheel/runtime dependencies are outside this glossary-only candidate boundary.

**Refined boundary:** retain only the official, version-pinned glossary source file and any NumPy-authored explanatory prose confirmed by the applicable documentation licence. Keep code examples separately attributable; exclude third-party material, external links, images, logos and software/binary-wheel content unless separately cleared. Preserve BSD 3-Clause copyright, conditions and disclaimer; do not imply NumPy or contributor endorsement. The v2.6.0 source-file pin previously recorded remains useful, but the public stable rendered manual is still 2.5 and the release-specific rendered 2.6 manual was not verified in this recheck.

**Disposition unchanged:** HIGH-PRIORITY CONDITIONAL / HOLD. No LLM-specific permission determination, source approval, acquisition or processing. No glossary content was downloaded or extracted.

Official evidence rechecked: https://numpy.org/doc/stable/license.html ; https://github.com/numpy/numpy/blob/main/doc/source/license.rst ; https://github.com/numpy/numpy/blob/main/pyproject.toml .


## 2027-01-02 NumPy AI-policy scope clarification

Rechecked the current official NumPy AI Policy page on the development documentation site (the page identifies its manual as NumPy 2.7.dev0). The policy is expressly framed around contributions to NumPy repositories: submitters remain responsible for code regardless of AI assistance; AI use in a NumPy pull request must be disclosed with tools, usage and generated material; generated code must meet project quality and copyright standards; and an AI agent may not autonomously write code and submit a NumPy pull request without human checking and submission. The policy also says AI should not speak for contributors in project communications except translation/grammar editing.

**Scope distinction:** these are contribution and project-governance rules. They do not state a licence for, permission to, or prohibition on third-party LLM training using NumPy documentation. They should not be misread as an AI-training restriction. Conversely, the BSD 3-Clause documentation licence does not erase these separate contribution rules when someone contributes to NumPy itself. The documentation licence remains the direct rights evidence for the glossary; the AI Policy supplies context only and does not settle training, tokenisation, derived-corpus or model-weight questions.

The AI Policy page is served from the mutable `devdocs` tree, not the pinned v2.6.0 release documentation. Record it as a current policy-page observation, not as a policy file proven to exist at the v2.6.0 source commit. No policy page, glossary payload or dataset was downloaded or processed. Source 454 remains HIGH-PRIORITY CONDITIONAL / HOLD; no acquisition or training approval.

Official evidence: https://numpy.org/devdocs/dev/ai_policy.html ; https://github.com/numpy/numpy/blob/main/doc/source/license.rst ; https://numpy.org/doc/stable/license.html .
