# Python Packaging User Guide Rights and Corpus-Suitability Audit — 2027-01-02

## Scope
Research-only screening of the official Python Packaging User Guide (PyPUG) as a possible English technical-prose source for packaging, distribution, build metadata and Python project workflows. This audit covers guide prose only, not package artifacts, source repositories linked from the guide, PyPI package metadata or third-party projects discussed in examples.

## Source identity and provenance
- Official guide: https://packaging.python.org/
- Official source repository: https://github.com/python/packaging.python.org
- Repository description identifies it as the Python Packaging User Guide and says the guide aims to be the authoritative resource for packaging and installing Python distributions using current tools.
- The repository contains guide source under `source/`, alongside build scripts, tests and Sphinx extensions.
- The repository README states that the guide is licensed under Creative Commons Attribution-ShareAlike 3.0 (CC BY-SA 3.0).
- The README records that the guide was forked from the “Hitchhiker's Guide to Packaging” in March 2013. Historical inherited content and contributor provenance should therefore be checked before any exact-page selection.
- The guide is actively maintained; pin a release/commit and retain page URL, source path, language, title, heading hierarchy, revision and retrieval timestamp. Do not mix current content with old archived snapshots.

## Rights evidence
- The official repository README expressly identifies CC BY-SA 3.0 as the guide licence.
- CC BY-SA 3.0 requires attribution, a link/copy of the licence and indication of changes; adaptations must be distributed under the same or a compatible licence.
- The ShareAlike obligation creates a material downstream compatibility question for any derived training corpus, dataset redistribution, model weights or other distributed artefacts. Do not assume that model training is outside the scope of the adaptation or share-alike analysis.
- The README-level licence is useful evidence for the guide, but it does not automatically clear third-party quotations, external examples, screenshots, diagrams, logos, package documentation or linked resources.
- The guide's content is technical and frequently discusses external packages, tools and specifications. Those referenced works remain separately licensed.
- Legal review is required before any acquisition or training decision, including commercial use, model/checkpoint distribution, ShareAlike interpretation and applicable UK/international rights.

## Corpus suitability
The guide has high topical relevance to reproducible Python software and dataset tooling:
- package/distribution concepts and Python packaging standards;
- `pyproject.toml`, build backends, metadata and SPDX licence expressions;
- source distributions and wheels;
- dependency declarations, version constraints and environment considerations;
- publishing and installing packages, and package-index workflows.

Risks and exclusions:
- Much of the prose is procedural and includes commands, TOML, Python snippets and project-tree examples. Code/configuration blocks must be excluded from a prose-only candidate unless separately assessed.
- Examples name real projects and may reproduce their metadata, licence declarations or other third-party content. Preserve source attribution and exclude copied third-party passages unless separately cleared.
- Specifications and standards linked from the guide have their own licences and should not be imported through link-following.
- Exclude issue comments, pull requests, mailing lists, user submissions, package release records, PyPI metadata, and linked package/source payloads.
- Current pages can change as packaging standards evolve; preserve dated versions and flag deprecated/legacy guidance rather than flattening incompatible eras into one corpus.

## Operational and quality gates
Before any future acquisition:
1. Obtain legal review of CC BY-SA 3.0 for commercial LLM training, derived datasets, model/checkpoint distribution and ShareAlike obligations in relevant jurisdictions.
2. Pin an immutable repository commit and create an exact English prose-page allowlist.
3. Record per-page source path, canonical URL, revision, content hash, attribution, licence evidence and retrieval date.
4. Separate guide-authored explanation from third-party quotations, standards text, package metadata and examples.
5. Preserve attribution, licence URL, change notices and ShareAlike requirements in any approved transformation.
6. Exclude code/configuration blocks, external assets, screenshots, diagrams, issue/PR content and linked resources unless independently cleared.
7. Validate extraction, duplicate overlap with Python/PyPA docs, stale/deprecated guidance and technical correctness.

## Disposition
**CONDITIONAL / HOLD for the current commercial-capable training policy.** The guide is highly relevant English technical prose and has an explicit CC BY-SA 3.0 notice, but ShareAlike implications for the corpus and resulting model/checkpoints are unresolved. Do not acquire or train on it unless legal review confirms compatibility and all exact-page provenance and third-party exclusions are satisfied.

No guide pages were enumerated, downloaded, extracted, sampled, retained, processed, tokenised, approved or assigned to splits. No licence was accepted and no provider was contacted.

## Official references reviewed
- Python Packaging User Guide: https://packaging.python.org/
- Official source repository and README/licence statement: https://github.com/python/packaging.python.org
- Guide source tree: https://github.com/python/packaging.python.org/tree/main/source

This is a preliminary source-screening record, not legal advice or final rights clearance.
