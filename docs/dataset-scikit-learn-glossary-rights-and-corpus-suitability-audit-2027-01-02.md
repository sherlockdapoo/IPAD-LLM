# scikit-learn Glossary of Common Terms and API Elements — rights and corpus-suitability audit

**Audit date:** 2027-01-02  
**Source number:** 453  
**Scope:** The official scikit-learn glossary source file (`doc/glossary.rst`) and versioned documentation pages for scikit-learn 1.9.1 and 1.10.0, plus the repository licence and project authorship information. This audit excludes the full user guide, API reference, example gallery, external packages, linked websites, and third-party material.

## Executive disposition

**HIGH-PRIORITY CONDITIONAL candidate for English classical machine-learning, statistical-learning, estimator/API, data representation, model evaluation and training terminology; HOLD acquisition/training pending file-level provenance and legal review of model-training scope.**

The scikit-learn glossary is designed to document the conventions used in scikit-learn and its API for users and contributors. It covers general ML concepts and highly structured framework terminology: estimator types, class APIs, metadata routing, callbacks, target types, methods, parameters, attributes, sample properties, array-like inputs, fitting, transformations, cross-validation, scoring, feature representation, data leakage, model evaluation and estimator lifecycle. The glossary is substantial and is integrated with the API Reference and User Guide to reduce inconsistent terminology.

The stable 1.10.0 documentation page displays a BSD License notice and copyright attribution to the scikit-learn developers. The project README also identifies the project as distributed under the 3-Clause BSD license. The About page explains that INRIA holds copyright over work done by people employed by INRIA at the time of their contributions, while the project is maintained by a broad contributor community. The repository's BSD 3-Clause licence permits redistribution and modification subject to retaining notices, reproducing notices in binary distributions and not using contributor names for endorsement. A future corpus should pin the exact documentation release and preserve attribution.

## Rights and provenance evidence

1. **Documentation page notice.** The stable glossary page footer states © 2007–2026 scikit-learn developers (BSD License). The rendered page is generated from the repository's `doc/glossary.rst` source.
2. **Repository licence.** The scikit-learn README identifies the project as distributed under the 3-Clause BSD licence; repository metadata identifies BSD-3-Clause and the `COPYING` licence file.
3. **BSD 3-Clause permissions and conditions.** The licence permits redistribution and use in source and binary forms, with or without modification, provided source redistributions retain the copyright notice, conditions and disclaimer; binary redistributions reproduce them in documentation/materials; and neither the copyright holder's nor contributors' names are used to endorse derived products without permission.
4. **Contributor ownership.** The scikit-learn About page says INRIA holds copyright over work done by people employed by INRIA at the time of contribution. The project is community-developed. Preserve the exact release's copyright and contributor notices; do not assume a single individual or organisation owns every contribution.
5. **External links and third-party references.** Glossary entries link to NumPy, pandas, PyTorch, JAX, joblib, Wikipedia, external packages and other documentation. Those links do not license the linked material. Exclude external linked content and any third-party text, code, images or assets unless independently cleared.
6. **Branding and endorsement.** The project has separate branding/logo terms. Exclude scikit-learn logos and branding, and do not use contributor or project names to imply endorsement.
7. **Version and API-specific meaning.** Definitions are explicitly tied to scikit-learn conventions and API behaviour. Keep the version label and avoid treating framework-specific definitions as universal ML definitions.
8. **LLM-specific questions.** The BSD licence permits modification and redistribution, but does not expressly discuss LLM training, tokenisation, derived corpora or model-weight distribution. Legal review should confirm the intended use and how to preserve notices/attribution in a training-data and model-release context.

## Corpus suitability and quality

- The glossary explicitly aims to represent scikit-learn's tacit and explicit conventions and to link terms to the API Reference and User Guide.
- It is unusually structured: general concepts, estimator types, metadata routing, callbacks, target types, methods, parameters, attributes and data/sample properties are distinct sections.
- Definitions are useful for classical ML concepts such as estimator, classifier, regressor, transformer, feature, sample, target, cross-validation, scoring, data leakage, fit/transform, random state, model evaluation and metadata routing.
- Many definitions are framework-specific and describe API contracts, parameter names, return shapes, fitted-state conventions and version-specific behaviour. Preserve these qualifiers.
- The glossary is maintained as part of the scikit-learn release documentation. Pin the exact release and documentation source revision; do not rely on the floating `stable` URL alone.
- The 1.10.0 documentation identifies Python 3.12 as the minimum supported version for the package. A 1.9.1 snapshot may be more compatible with a Python 3.11-oriented environment. Keep 1.9.1 and 1.10.0 as separate versions and do not combine their definitions without version labels.
- The glossary includes code examples and references to external packages. For a first text-only terminology supplement, extract only term labels and prose definitions; handle examples separately.
- Validate changed definitions, deprecated API names, duplicates, broken cross-references, release-specific parameters and code-block boundaries.

## Candidate boundary

**Potential future candidate:** English glossary headings and prose definitions from the official scikit-learn documentation, pinned to a specific release and source commit, with section, term, definition, version, canonical URL and applicable attribution retained.

**Exclude:** scikit-learn branding/logos, external linked content, third-party package documentation, images, code examples unless separately cleared, and any file-level content carrying a different licence.

## Operational and legal gates before any future acquisition

1. Select an exact stable release and pin its documentation/source revision.
2. Verify the `doc/glossary.rst` file and any file-level notices at that revision.
3. Preserve the BSD 3-Clause copyright notice, conditions and disclaimer in any distributed source-derived corpus or documentation as required.
4. Keep 1.9.1 and 1.10.0 snapshots separate; label version-specific API semantics and Python compatibility.
5. Extract only glossary content; exclude external links, code examples, images, branding and unrelated documentation.
6. Preserve section hierarchy, term aliases, cross-references, API names, parameter names, release version and retrieval timestamp.
7. Obtain legal review of commercial LLM training, tokenisation, derived dataset distribution and model-weight implications under BSD 3-Clause.
8. Measure eligible term count and token yield only after separately approved acquisition and processing.

## Actions not taken

No repository clone, source-file retrieval, API call, bulk download, sample retention, account action, licence acceptance, permission request, acquisition, processing, tokenisation, source approval or split assignment occurred. The public versioned glossary, repository README, repository source path and About page were viewed for rights and suitability research only. No training, model/tokenizer, evaluation, application or infrastructure work occurred.

## Official sources reviewed

- scikit-learn 1.10.0 Glossary: https://scikit-learn.org/stable/glossary.html
- scikit-learn 1.9.1 Glossary: https://scikit-learn.org/1.9/glossary.html
- scikit-learn glossary source file: https://github.com/scikit-learn/scikit-learn/blob/main/doc/glossary.rst
- scikit-learn repository README: https://github.com/scikit-learn/scikit-learn/blob/main/README.rst
- scikit-learn About us / copyright holders: https://scikit-learn.org/stable/about.html
- scikit-learn repository COPYING: https://github.com/scikit-learn/scikit-learn/blob/main/COPYING

## Research conclusion

The scikit-learn Glossary of Common Terms and API Elements is a **HIGH-PRIORITY CONDITIONAL** candidate for English classical ML, estimator/API and statistical-learning terminology. The rendered documentation page carries a BSD licence notice and the repository identifies BSD 3-Clause, which permits redistribution and modification subject to retaining notices and avoiding endorsement. The glossary is framework-specific and version-sensitive, with community and institutional contributors and external references. Pin exact releases, preserve version/API context and exclude third-party material. Legal review remains necessary for LLM training and model-weight distribution. No source is approved for acquisition or training.


## Release, Python compatibility and provenance recheck — 2027-01-02

The official documentation selector now identifies **1.10.0** as stable and **1.11.dev0** as the development documentation. The 1.10.0 project metadata requires Python **>=3.12**, while the versioned 1.9.1 project metadata requires Python **>=3.11**. Both metadata snapshots identify the project licence as BSD-3-Clause and list `COPYING` as the licence file. For IPAD LLM's Python 3.11 minimum, 1.9.1 is the compatible release baseline if package/example execution is ever needed; 1.10.0 is a distinct 3.12+ documentation/API snapshot. Do not combine 1.9.1, 1.10.0 or 1.11.dev0 definitions without explicit version labels. For text-only glossary use, the Python runtime minimum does not itself change the prose licence or make 1.10.0 unusable as a source; it matters for executing examples or tooling.

Read-only GitHub inspection also retrieved the current main-branch glossary source and repository metadata:

- `doc/glossary.rst` main-branch blob SHA: **`898ff2df8e1d53b7c3c14f46356a768461f129cf`**.
- `COPYING` main-branch blob SHA: **`3d7ee432c15b685eaa654b6abe8f8e3ea8126a8d`**, with BSD 3-Clause and copyright attribution to the scikit-learn developers (2007–2026).
- `pyproject.toml` main-branch blob SHA: **`22b873fa76d03bbc661071dc04833c87119002c7`**, declaring Python >=3.12 and BSD-3-Clause.
- Version 1.9.1 `pyproject.toml` blob SHA: **`741b76f330584973b5822fe048d01a88a6f83a99`**, declaring Python >=3.11 and BSD-3-Clause.
- Version 1.10.0 `pyproject.toml` blob SHA: **`bae7922602206a355f5acef12d569157a268e2f2`**, declaring Python >=3.12 and BSD-3-Clause.
- `README.rst` main-branch blob SHA: **`fee88bc7dc5bbc622f124bfc80a62c836d7dac56`**, identifying the project as community-maintained and distributed under the 3-Clause BSD licence.

The current glossary source begins with Sphinx directives and the glossary content, not a standalone file-level copyright header. The repository's `COPYING` file is the baseline licence evidence; preserve the exact version's notices and check file history/contributor records before any future redistribution. The scikit-learn project blog explains that historical per-file author lines were often incomplete or misleading and that the project is standardising notices to “The scikit-learn developers” with SPDX BSD-3-Clause. This reinforces the need to retain repository-level attribution rather than infer sole authorship from old inline names. The About page confirms that INRIA holds copyright over work by people employed there at the time of their contribution, alongside a broad community contributor base.

The glossary source file was read-only retrieved through GitHub during this follow-up for blob/provenance verification. It was not cloned, saved locally, transformed into a dataset or tokenised. This supersedes the earlier statement that no source-file retrieval had occurred; no bulk corpus acquisition or processing occurred. The candidate remains **HIGH-PRIORITY CONDITIONAL**. Exact release source commit, file-history attribution and LLM training/model-weight interpretation remain open; no approval or split assignment is implied.

Additional official evidence:
- [scikit-learn 1.10.0 stable documentation](https://scikit-learn.org/stable/) and [1.11.dev0 development documentation](https://scikit-learn.org/dev/).
- [scikit-learn 1.9.1 installation documentation](https://scikit-learn.org/1.9/install.html) and [1.9.1 glossary](https://scikit-learn.org/1.9/glossary.html).
- [1.10.0 About/copyright page](https://scikit-learn.org/1.10/about.html) — INRIA employment-based copyright and community contributors.
- [scikit-learn authorship notice update](https://blog.scikit-learn.org/updates/authorship-info/) — explanation of standardised developer attribution.
- [scikit-learn COPYING](https://github.com/scikit-learn/scikit-learn/blob/main/COPYING) and [pyproject.toml](https://github.com/scikit-learn/scikit-learn/blob/main/pyproject.toml).


## 2027-01-02 scikit-learn release-tag and glossary-source pin

Read-only Git reference and tree inspection now resolves the versioned tags:

- **1.9.1** tag object `f0668270731746c1b4517f0e9e2cd5b8c2ba3784`, commit `866c0f51e7560ef0303cbcc5f159df5382ea9e3f`, dated 2026-09-10T05:14:20Z.
- **1.10.0** tag object `9b47141cead04005d3454bb7e6ccf04bcdd6d50b`, commit `6bc0bbcca5e0d30fec68ec4be8363e5a1a787516`, dated 2026-12-09T15:26:28Z.

At 1.9.1, `doc/glossary.rst` is blob `718428a94d3af0b1e1946f3f6790888a3de3cb51` (96,868 bytes), `COPYING` is `3d7ee432c15b685eaa654b6abe8f8e3ea8126a8d`, and `pyproject.toml` is `741b76f330584973b5822fe048d01a88a6f83a99`.

At 1.10.0, `doc/glossary.rst` is blob `898ff2df8e1d53b7c3c14f46356a768461f129cf` (97,234 bytes), `COPYING` is the same blob `3d7ee432c15b685eaa654b6abe8f8e3ea8126a8d`, and `pyproject.toml` is `bae7922602206a355f5acef12d569157a268e2f2`. The 1.10.0 glossary blob matches the previously inspected current-main glossary blob; the 1.9.1 glossary is a distinct snapshot. This confirms the need to keep the two releases version-separated rather than merge their definitions.

This pins exact release source files and licence-file identity, but does not complete the contributor-history or page/section-level third-party provenance review. The repository's COPYING file is identical across both releases; no new legal conclusion is made about commercial LLM training or model-weight distribution. Only Git ref/commit/tree metadata was inspected in this step; no glossary or licence file content was retrieved. The candidate remains HIGH-PRIORITY CONDITIONAL / HOLD.


## 2027-01-02 stable 1.10.0 documentation-scope and AI-policy recheck

The official documentation selector now identifies **1.10.0** as stable and **1.11.dev0** as the development documentation. The official 1.10.0 FAQ gives a specific rights clarification for imagery: images in the scikit-learn repository and images generated within the documentation may be used under the BSD 3-Clause License, while the scikit-learn logo is governed by separate branding terms. This supports retaining the existing text-only glossary boundary and explicitly excluding the logo/brand assets; it does not independently establish a blanket licence for every linked or third-party asset.

The 1.10.0 contributing guide now displays an AI-tools notice. Its surrounding section concerns contributing to scikit-learn: automated or shallow issue/PR submissions are discouraged, AI-assisted contributions require human review and disclosure, and the guide says project contributions must be licensable under BSD 3-Clause. This is a project contribution-process policy, not an express statement about dataset acquisition, model training or model-weight distribution. Do not convert it into either a training permission or a blanket training prohibition. The same guide confirms the project requires contributors to hold rights to license each contribution; this reinforces that repository-level licensing does not eliminate the need to investigate embedded third-party material.

The official 1.10.0 About page confirms INRIA copyright over work contributed by people employed there at the time, alongside the wider community contributor base. The 2024 authorship-policy post explains why historical per-file author labels can be incomplete and why the project standardised many notices to “The scikit-learn developers” with SPDX BSD-3-Clause. Accordingly, preserve release-level notices and do not treat inline author strings as a complete rights ledger.

PyPI records 1.10.0 as released 2026-12-09, with BSD-3-Clause package metadata, Python >=3.12 and provenance metadata for all 37 release files. This is useful package-release provenance, but it is not by itself a reproducible attestation of the rendered documentation build or the glossary page's exact source mapping. Keep the already pinned 1.10.0 source commit and glossary blob as the source identity; do not substitute the package attestation for documentation-build provenance.

**Updated boundary:** glossary prose and term structure only from an exact versioned documentation/source snapshot; preserve copyright/licence notices and release/API context. Exclude the logo and branding, external linked content, third-party text/code, examples unless separately reviewed, and any asset without an independently verified rights basis. The current 1.9.1 and 1.10.0 glossary snapshots remain distinct. The candidate remains **HIGH-PRIORITY CONDITIONAL / HOLD** pending page-to-source/build provenance, contributor/third-party review and legal review of commercial LLM training, derived corpus and model-weight implications. No source is approved.

No glossary content, package archive, source distribution, wheel, image or other corpus payload was downloaded or processed during this recheck. Only public documentation pages and release metadata were reviewed. No acquisition, tokenisation, split assignment, training, model/tokenizer/app/infrastructure change or local test run occurred.

Additional official sources reviewed:
- https://scikit-learn.org/stable/faq.html (1.10.0 FAQ, image permissions and separate logo terms)
- https://scikit-learn.org/stable/developers/contributing.html (1.10.0 contribution and AI-tools policy)
- https://scikit-learn.org/stable/about.html (copyright and community contributors)
- https://blog.scikit-learn.org/updates/authorship-info/ (standardised authorship/licence notices)
- https://pypi.org/project/scikit-learn/1.10.0/ (release date, package licence, Python minimum and artifact provenance)


## 2027-01-02 published-documentation build-lineage recheck

The remaining rendered-page-to-source question was investigated against the official release-tag build configuration and the separate documentation-hosting repository. This strengthens the source mapping, but does not provide a preserved, independently verifiable artifact-to-commit attestation.

### Verified build chain

- The official `scikit-learn.github.io` repository README states that it hosts HTML generated by Sphinx from the reStructuredText (`.rst`) files in the main `scikit-learn` repository's `doc/` directory. It identifies `/stable/` as the latest release documentation and `/dev/` as documentation for the current main branch.
- The official 1.10.0 maintainer/release guide says that release branches use the `1.10.X` name and that pushes to a release branch trigger the CircleCI documentation build and upload process.
- At the exact 1.10.0 source tag, `.circleci/config.yml` (blob `9035ece912059ac592927a8419a63398cb49f343`) checks out the source, runs `build_tools/circle/build_doc.sh`, stores the generated HTML and passes it to the deploy job. The deploy job invokes `build_tools/circle/push_doc.sh` for main and `A.B.X` release branches.
- The pinned `build_doc.sh` (blob `6cc298470bdce6d73eb99e73db5e6143eb51215d`) changes into `doc/` and runs the documentation Makefile. The pinned `doc/Makefile` (blob `bbdf1bc562b41ad564706ad0cd5da2e96be4fce1`) invokes Sphinx with that directory as its source root; `doc/conf.py` (blob `99938eed1ba6706c725fb4f67b096fcad197dc8a`) declares `.rst` as the source suffix and sets the documentation release/version metadata.
- The pinned `push_doc.sh` (blob `f959b8b65c85c88c6a646940e9d749a7854e4ae7`) maps a release branch such as `1.10.X` to the website directory `1.10`, copies the generated HTML there, and constructs the deployment commit message using the source `CIRCLE_SHA1`.
- The source tag resolves to commit `6bc0bbcca5e0d30fec68ec4be8363e5a1a787516`; at that commit, `doc/glossary.rst` is blob `898ff2df8e1d53b7c3c14f46356a768461f129cf`. The published website's `1.10/glossary.html` identifies itself as the scikit-learn 1.10.0 glossary page. The site repository's `stable` pointer targets `1.10` (commit `d3037da7eccdb897059f4f8a934eed26804eba5b`).


### Contributor-history metadata review

A path-scoped GitHub commit-history query was run against `doc/glossary.rst` at each pinned release tag (metadata only; no file patch or glossary text was retrieved):

- 1.10.0: 99 path-history records returned, with 53 distinct commit-author display names; the oldest returned record is dated 2018-01-02.
- 1.9.1: 96 path-history records returned, with 51 distinct commit-author display names; the oldest returned record is dated 2018-01-02.
- The inspected commit messages/bodies/trailers contained no explicit co-author or AI-tool/vendor markers for Claude, Copilot, OpenAI, ChatGPT, Gemini, Anthropic, GPT, Cursor, Codeium or Cody.

This is bounded Git metadata evidence, not a complete human-contributor roster, a copyright assignment ledger, proof that AI tools were never used, or proof that every definition is original. Git commit authorship does not by itself establish copyright ownership or authority to license embedded third-party passages. Retain the institutional/community ownership caveat, BSD-3-Clause notices and record/section-level third-party review requirements.

### Limit of the evidence

The website repository's path history for `1.10/glossary.html` currently exposes only commit `5d53489aa3ee6fe32e3f5e3f180c9a9bc4afd27c`, whose message says “Initial commit after purging history”. Therefore the deployment commit message that the source-side script is designed to create, including `CIRCLE_SHA1`, is not preserved in the currently visible website history. The process-level mapping is corroborated (release branch → Sphinx build from `doc/` → `1.10` deployment directory), and the release tag/file blob are pinned, but the exact published HTML artifact cannot be cryptographically tied to that source commit from the surviving public history alone. Do not describe this as a complete build attestation.

### Retrieval-scope note

The published `1.10/glossary.html` page was opened to inspect its version identity and page metadata; the returned HTML also contained the glossary body. This was not retained as a local file, extracted, sampled, transformed, tokenised or added to IPAD LLM. No further glossary-page or source-payload access was performed. This is recorded for transparency; it does not authorise acquisition or processing.

### Updated disposition

Source 453 remains **HIGH-PRIORITY CONDITIONAL / HOLD for acquisition and training**. The Sphinx source path and release deployment route are now corroborated, reducing the page-to-source uncertainty. Outstanding gates remain exact deployed-artifact-to-source attestation, file/section-level third-party provenance, contributor-history review, and legal analysis of commercial LLM training, derived-corpus distribution and model-weight implications. Keep the 1.9.1 and 1.10.0 snapshots separate. No source is approved.

### Additional primary sources reviewed

- https://github.com/scikit-learn/scikit-learn.github.io/blob/main/README.md
- https://scikit-learn.org/stable/developers/maintainer.html
- https://github.com/scikit-learn/scikit-learn/blob/1.10.0/.circleci/config.yml
- https://github.com/scikit-learn/scikit-learn/blob/1.10.0/build_tools/circle/build_doc.sh
- https://github.com/scikit-learn/scikit-learn/blob/1.10.0/build_tools/circle/push_doc.sh
- https://github.com/scikit-learn/scikit-learn/blob/1.10.0/doc/Makefile
- https://github.com/scikit-learn/scikit-learn/blob/1.10.0/doc/conf.py
- https://github.com/scikit-learn/scikit-learn.github.io/commit/d3037da7eccdb897059f4f8a934eed26804eba5b
