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
