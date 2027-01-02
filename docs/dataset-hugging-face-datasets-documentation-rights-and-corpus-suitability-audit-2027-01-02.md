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


## Stable 5.2.0 release and source-file provenance recheck — 2027-01-02

The official Hugging Face Datasets documentation identifies **v5.2.0** as the latest stable version; the moving `main` documentation explicitly says it requires installation from source. Keep the stable v5.2.0 pages separate from the moving main docs and any older release pages.

Read-only GitHub inspection at the repository ref/tag `5.2.0` returned:

- `docs/source/index.mdx` blob SHA **`27d5b252948e3e6da8ce4fb6a2a139c654c34e6d`**; the same blob was returned from `main` during this review.
- `src/datasets/__init__.py` blob SHA **`f837b8fb118472ed44c5a0aa5a2bde754adf6836`**, with a file-level Apache License 2.0 header and `__version__ = "5.2.0"`.
- `setup.py` blob SHA **`c0f30a15c6b24200d3ee0ffff9b7c6c9d697e733`**, declaring version `5.2.0` and Apache 2.0.
- Root `LICENSE` blob SHA **`d645695673349e3947e8e5ae42332d0ac3164cd7`**, containing Apache License 2.0.
- A root `NOTICE` path lookup returned 404 at both `5.2.0` and `main`; this does not rule out notices in subdirectories or notices in embedded/linked material.

The documentation index itself has no Apache header at its start and embeds an external logo image from a Hugging Face documentation-images Hub repository. Exclude logos/images and all external assets. The broader docs include code examples and references to Hub datasets; a documentation licence does not grant rights to any Hub dataset, dataset card, underlying source work, user submission or linked content. Those are separate assets and remain outside this audit.

**Candidate boundary refinement:** use only a narrowly allowlisted set of English conceptual guides and reference prose from the v5.2.0 documentation. Exclude tutorials, code blocks, notebooks, sample dataset records, dataset cards, Hub payloads, discussion content, images, logos, videos, external quotations and linked pages unless separately cleared. Preserve page/source path, v5.2.0 tag, source blob SHA, page title, section, canonical URL, retrieval timestamp, copyright/licence notices and transformation history. The tag plus the inspected blob identities improve reproducibility, but exact per-page hashes and contributor/third-party review are still required before any page is approved.

The documentation index, setup metadata and package version file were retrieved read-only through GitHub to verify version and licence provenance. They were not saved locally, transformed into a dataset or tokenised. No Hub dataset or payload was accessed, enumerated, downloaded, sampled or processed. No source approval or split assignment occurred. Candidate remains **HIGH-PRIORITY CONDITIONAL**; legal review of commercial LLM training and model-weight distribution remains open.

Additional official evidence:
- [Stable Datasets documentation v5.2.0](https://huggingface.co/docs/datasets/v5.2.0/index).
- [Moving main documentation](https://huggingface.co/docs/datasets/main/index) — requires installation from source.
- [Documentation index source at tag 5.2.0](https://github.com/huggingface/datasets/blob/5.2.0/docs/source/index.mdx).
- [Version metadata at tag 5.2.0](https://github.com/huggingface/datasets/blob/5.2.0/src/datasets/__init__.py) and [setup.py](https://github.com/huggingface/datasets/blob/5.2.0/setup.py).
- [Apache 2.0 LICENSE at tag 5.2.0](https://github.com/huggingface/datasets/blob/5.2.0/LICENSE).
