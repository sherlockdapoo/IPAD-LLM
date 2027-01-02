# Hugging Face Datasets Documentation Rights and Corpus-Suitability Audit — 2027-01-02

## Scope
Research-only screening of the official Hugging Face Datasets library documentation as a possible English technical-prose source about dataset engineering. This audit concerns documentation source files only, not datasets hosted on the Hugging Face Hub.

## Source identity and provenance
- Official documentation: https://huggingface.co/docs/datasets/
- Documentation source repository: https://github.com/huggingface/datasets/tree/main/docs/source
- Project repository: https://github.com/huggingface/datasets
- The project repository identifies itself as Apache-2.0 licensed and links to the Datasets documentation. Documentation source is maintained within the same repository under `docs/source`.
- Documentation covers dataset loading, configuration, dataset features and schemas, map/filter transformations, caching, streaming, iterable datasets, Arrow-backed storage, dataset splits, versioning, inspection and interoperability with ML frameworks.
- Pin a release tag or immutable source commit and retain exact page/source paths, canonical URLs, language, page title, section hierarchy and retrieval timestamp. Do not mix the moving `main` docs with a stable release snapshot.

## Rights evidence
- The official `huggingface/datasets` repository publishes an Apache License 2.0 licence file.
- Apache 2.0 grants broad copyright permissions to reproduce, prepare derivative works, distribute and sublicense the licensed work, subject to its conditions, including preservation of notices, provision of a copy of the licence, marking modified files and handling any NOTICE file.
- Apache 2.0 does not grant trademark rights. Project names and marks must not be used to imply endorsement.
- The repository-level licence is promising evidence for repository-authored documentation but is not blanket clearance for third-party embedded content, imported excerpts, images, diagrams, code from external projects or any dataset hosted elsewhere.
- The reviewed public evidence does not expressly resolve commercial LLM training, model-weight use or all applicable international rights. Legal review remains required before acquisition/training.

## Corpus suitability
The documentation is directly relevant to robust dataset engineering: deterministic loading, split structures, dataset features, schema typing, streaming, caching, map/filter transformations, data fingerprints, version pinning, Arrow and reproducible preprocessing.

Important exclusions and controls:
- This is not a licence assessment of any Hub dataset. A dataset card's licence and the underlying source-work rights must be reviewed independently for every dataset.
- Exclude dataset payloads, samples, user-submitted Hub content, discussion threads, issues, pull requests, profiles and account data.
- Exclude code blocks, scripts, notebooks, tutorials and copied examples unless separately reviewed under their exact file-level licence and provenance.
- Exclude third-party diagrams, screenshots, media, quoted external text and linked pages unless separately cleared.
- Preserve the distinction between stable release documentation and the moving main branch; note deprecated or version-specific APIs.
- Remove navigation boilerplate only under a documented transformation policy that preserves attribution and provenance.

## Operational and quality gates
Before any future acquisition:
1. Obtain legal review of commercial LLM-training and resulting model/checkpoint use under Apache 2.0 and applicable jurisdiction.
2. Pin an immutable Datasets release/source revision and create an allowlist of English prose pages.
3. Record per-file path, hash, canonical URL, release, copyright/licence evidence, retrieval date and exclusions.
4. Treat Hub-hosted datasets as separate assets with independent dataset-card, source-work, privacy and provenance review.
5. Preserve Apache 2.0 notices and any applicable NOTICE content; identify modified or normalised material.
6. Deduplicate against the existing Hugging Face Transformers, Python, NumPy, JAX and scikit-learn documentation candidates.
7. Validate text extraction, code removal, page-version consistency, duplicate pages, stale/deprecated API descriptions and technical accuracy.

## Disposition
**HIGH-PRIORITY CONDITIONAL candidate for a narrowly allowlisted English Hugging Face Datasets documentation subset; HOLD acquisition/training pending immutable revision pinning, page-level provenance and legal review of commercial LLM-training/model-weight scope.**

No Hub dataset was selected or assessed as cleared by this audit. No documentation page or dataset was enumerated, downloaded, extracted, sampled, retained, processed, tokenised, approved or assigned to splits. No licence was accepted and no provider was contacted.

## Official references reviewed
- Datasets documentation: https://huggingface.co/docs/datasets/
- Official source repository and repository licence: https://github.com/huggingface/datasets
- Documentation source tree: https://github.com/huggingface/datasets/tree/main/docs/source
- Apache License 2.0: https://github.com/huggingface/datasets/blob/main/LICENSE

This is a preliminary source-screening record, not legal advice or final rights clearance.
