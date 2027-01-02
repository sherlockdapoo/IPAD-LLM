# Dataset Research Prioritisation — Glossary Sources 445–456

**Prepared:** 2027-01-02  
**Purpose:** Rank the latest audited glossary sources for the next *rights-review and technical-validation stage*. This is not dataset approval, acquisition approval, a legal opinion or a training-data selection decision.

## Executive decision

No source in this document is approved for acquisition, processing, tokenisation, split assignment or training. The ranking below orders where the project should spend its next review effort if those activities are separately authorised.

The most practical next review set is the small, versioned technical-documentation group: official Python documentation, Hugging Face Transformers, NumPy, JAX and scikit-learn. These have comparatively clear permissive licence frameworks and strong technical relevance. The Carpentries Glosario is a promising structured/multilingual supplement, but needs careful record-level source and translation checks. Broad government statistics sources can add domain coverage but have more item-level exceptions. NHS and OECD sources have restrictions that make them poor near-term training candidates under the evidence currently available.

## Prioritised review tiers

### Tier A — first candidates for detailed legal and technical validation

| Source | Rights basis found | Main remaining gate | Review priority |
|---|---|---|---|
| 449 — Python Documentation Glossary (3.11–3.13) | PSF License Version 2; documentation licence permits reproduction, derivatives and distribution subject to notices and change summaries | Confirm training/model-weight interpretation; pin each version; exclude external/third-party material | Very high |
| 450 — Hugging Face Transformers Glossary | Apache 2.0 repository licence | Pin exact commit; check file-level/contributor notices; exclude code/media/third-party links unless separately cleared | Very high |
| 454 — NumPy Glossary | BSD 3-Clause documentation licence | Pin 1.26 and 2.x versions; check file-level notices and third-party examples | Very high |
| 455 — JAX Glossary | Apache 2.0 repository licence; documentation configuration carries Apache header | Pin exact commit; check file-level notices and external XLA references | High |
| 453 — scikit-learn Glossary | BSD 3-Clause project/docs evidence; 1.10.0 FAQ separately confirms documentation-image use under BSD 3-Clause and excludes the logo to separate branding terms | Preserve 1.9.1/1.10.0 snapshots; verify rendered-page-to-source/build mapping and third-party material; interpret AI-tools notice only within contribution workflow; legal review of training/weights | High |
| 456 — The Carpentries Glosario | Repository-specific CC BY 4.0; structured YAML | Check each definition's external-source lineage, translations, contributor credits and DOI/commit version | High |

**Why this tier comes first:** the material is focused on programming, numerical computing, ML engineering and data science. The licences provide a clearer starting framework than sources with no-derivatives, non-commercial or item-level restrictions. That does not settle whether a particular training and model-release workflow satisfies every licence condition.

### Tier B — valuable domain coverage, but more rights/provenance work

| Source | Rights basis found | Main remaining gate | Review priority |
|---|---|---|---|
| 445 — Eurostat CODED and Statistics Explained | EU-owned editorial content CC BY 4.0; covered statistical metadata reusable with attribution | CODED record-level originating institution/licence; third-party, non-Eurostat and co-publication exclusions; Statistics Explained page review after outage | High |
| 446 — ONS Glossary Ecosystem | Most ONS site content under OGL, subject to exceptions | Exact page/component must be OGL-covered; identify author/contributor; exclude third-party and personal data | High |
| 451 — Google Machine Learning Glossary | Current page footer says CC BY 4.0; code samples Apache 2.0 | Resolve conflicting Google ML Help FAQ stating CC BY 3.0; exclude third-party media and linked content | High |
| 452 — NIST “Language of Trustworthy AI” | General NIST reuse policy supports unmarked NIST content; technical-series policy has separate author/territorial rules | Wait for final release; map each definition to its source and licence; mixed authorship and standards rights | Medium-high |

**Why this tier is second:** the sources could add substantial statistics, responsible-AI and broad ML vocabulary, but the rights are heterogeneous at page or record level. No bulk acquisition should be considered until those exceptions are resolved.

### Tier C — restricted; do not acquire or train under current evidence

| Source | Finding | Current handling |
|---|---|---|
| 447 — NHS Data Model and Dictionary | Information Standards are expressly excluded from OGL; copying/reuse is permitted but adaptation, amendment or decompilation is prohibited without prior consent. Terminology Server access requires agreement acceptance, including public read-only access. | Do not access the Terminology Server or accept terms. Hold training pending legal review and any required separately authorised consent. |

### Tier D — excluded from current training-candidate pool

| Source | Finding | Current handling |
|---|---|---|
| 448 — OECD Glossary of Statistical Terms (2008) | Publication-specific notice directs public/commercial use and translation requests to OECD; many definitions are quoted from third-party standards/publications; print edition is a spring-2007 snapshot. | Historical reference only. Do not acquire or train under current evidence. |

## Common technical validation gates

For any future approved source, the dataset pipeline should preserve, where available:

- Exact source title, canonical URL and publisher/author.
- Immutable repository commit, release number, DOI or version identifier.
- Exact licence version and the applicable notice at the source/file/record level.
- Term, definition, language, domain/framework scope and definition type.
- Related terms, cross-references, source citations and external-source lineage.
- Publication date, last-updated date, retrieval timestamp and retired/deprecated status.
- Contributor/translator attribution and translation lineage.
- Transformation history, exclusions and deduplication decisions.

The eventual processing pipeline must not flatten multiple definitions into one, erase framework/version qualifiers, mix translations without language metadata, or ingest linked third-party content merely because it appears in an open-licensed glossary.

## Common rights gates

Before any source is approved:

1. Legal review must confirm the exact source components and licence version.
2. Verify that third-party material is either excluded or separately cleared.
3. Confirm attribution, change-disclosure, notice, non-endorsement and database-right obligations.
4. Review commercial LLM training, text-and-data mining, tokenisation, derived dataset distribution and model-weight release.
5. Record any restrictions as machine-enforceable source/record filters rather than relying only on prose notes.
6. Obtain explicit user approval before any download, account/terms acceptance, provider contact, permission request, acquisition, processing or training.

## What this document does not authorise

This prioritisation does not authorise dataset download, bulk extraction, API access, account registration, licence/terms acceptance, provider contact, permission requests, paid services, processing, tokenisation, training, evaluation or split assignment. No dataset has been acquired or approved by this review. No model, tokenizer, training, application or infrastructure work was performed.

## Conclusion

The next sensible stage is a separate, explicitly authorised pre-acquisition review of Tier A, followed by Tier B where its added coverage justifies the extra rights work. Tier C remains blocked and Tier D remains excluded. Dataset approval must be a separate evidence-backed decision; a permissive-looking licence or a high-priority label is not itself approval to train.


## Tier A / Tier B release and source-boundary recheck — 2027-01-02

The latest framework/documentation rechecks refine version selection and source boundaries without changing any source's approval status:

- **Python documentation:** current version-specific glossary/release review covers Python 3.11.18, 3.12.16 and 3.13.18. Keep definitions version-scoped; do not blend moving main content with tagged docs.
- **NumPy:** latest release 2.6.0 and stable documentation 2.5 are not the same version snapshot. Keep them separate until the matching stable documentation is published and pinned; do not silently label 2.5 docs as 2.6.
- **JAX:** glossary source is pinned to a repository commit and Apache 2.0 repository/docs configuration evidence was found. The README describes JAX as a research project rather than an official Google product. File-level and nested third-party notices remain to be reconciled; external XLA/OpenXLA references stay excluded.
- **scikit-learn:** release metadata confirms 1.9.1 requires Python >=3.11 and 1.10.0 requires Python >=3.12; both are BSD-3-Clause. For IPAD LLM's Python 3.11 floor, 1.9.1 is the compatible execution baseline if examples/tooling are ever run. Keep 1.10.0 and development docs as separate snapshots; retain contributor/institutional attribution and source-file provenance checks.
- **PyTorch:** stable 2.16.0 requires Python >=3.11. The published docs site is generated from source docstrings; its site repository is generated output with BSD-3-Clause terms, but contributors retain copyright and exceptions can exist. Trace each future page to source files and notices; package composite licensing/NOTICE is not blanket docs clearance.
- **Hugging Face Datasets:** stable docs v5.2.0 source/index and Apache 2.0 repository evidence were pinned. Exclude embedded logos, code, examples, Hub dataset cards/payloads and linked third-party material; docs rights do not license datasets.
- **Google ML Glossary:** the page-specific CC BY 4.0 footer and domain-level CC BY 3.0 FAQ conflict remains unresolved. Keep on hold pending authoritative clarification.
- **Tatoeba language validation:** ISO 639-3/SIL tables remain a separate validation dependency, not training content. Current Ethnologue general terms identify a table-specific annex, but the annex and current official SIL download page remain inaccessible; do not embed or redistribute a table snapshot yet.

These checks are evidence refinement, not a promotion of candidates to APPROVED. All Tier A sources remain conditional pending exact component-level provenance and legal review of commercial LLM training, dataset redistribution and model-weight release. No data source was acquired, processed or split; no implementation or training is authorised by this prioritisation document.


## Glosario source-456 version and provenance recheck — 2027-01-02

The candidate remains HIGH-PRIORITY CONDITIONAL / HOLD for acquisition and training. Pinning `main` to commit `7211b30b130948974159893cc880130ee37be495` (2026-10-05) gives a reproducible repository revision whose `LICENSE.md` states CC BY 4.0. The distinct Zenodo v6 archive (DOI `10.5281/zenodo.19327267`, 2026-03-30) contains `glossary_2026-03-20.yml` with MD5 `6fe8e30d64a7a2ecdf06833af85d678d`; it predates the pinned repository revision. The rendered record's Rights / License field showed no value, and its API metadata/archive-to-commit mapping were not verified. Do not substitute a later repository licence for the unverified archive metadata.

The repository README/help confirm the YAML structure and that the project accepts both new definitions and translations in many languages. That does not prove per-entry authorship, source lineage, translation review or correctness. Any future allowlist must retain language and translation lineage, preserve related-term references, and exclude uncleared external-source text. The audit also records an accidental retrieval of the glossary payload by a metadata endpoint; no local copy, corpus processing, tokenisation, training or split assignment resulted, and further payload access is stopped. No approval status changes.


## NIST source-452 final-release gate recheck — 2027-01-02

The official AIRC landing page still describes the glossary as beta and says a final release will follow. The separate AI 100-3 report is dated 2023-03-29 and has four listed authors, including external contributors. NIST Technical Series instructions updated 2026-11-06 support DOI/version discipline and terminology-currency checks, but do not establish a licence for the separate spreadsheet. The spreadsheet's Google Sheet/PDF/XLSX/CSV links were not opened. Keep source 452 conditional/hold until a final release and per-definition author/source/licence mapping are available. No approval or acquisition.


## Eurostat source-445 service restoration gate — 2027-01-02

The official CODED metadata page remains available, but the Euro SDMX Registry concept-scheme endpoint and Statistics Explained are within the announced 23 December–4 January service interruption. A cached CODED2 v1.0 search result is not accepted as current release evidence. Recheck after restoration; do not download, enumerate or infer a schema during this audit. Candidate status remains conditional/hold.


## ONS source-446 central glossary and CMS migration recheck — 2027-01-02

ONS now documents a central glossary in Wagtail reused across new supporting-methodology and quality/methods pages, while older Florence content may retain local definitions. Existing methodology publications are due to be transformed and published in Wagtail during 2027. Bulletin glossaries are short (3–6 terms, up to 50 words each). This favours a narrow, structured terminology subset with central-key deduplication, not bulk publication text. No public glossary export/API or record-level rights schedule was verified. Keep source conditional/hold.


## NHS source-447 terms-precedence recheck — 2027-01-02

The Terminology Server agreement lists NHS Data Model and Dictionary under OGL but requires agreement acceptance even for public, non-authenticated read access. The current dictionary website terms exclude Information Standards from OGL and prohibit adapting, amending or decompiling them without prior consent; TRUD separately requires an open account for content under its OGL licence. The exact content/release boundary and terms precedence remain unresolved. Do not access either service or acquire content. Keep source 447 HOLD pending legal review.


## PyTorch v2.16.0 source pin follow-up — 2027-01-02

The official source tag `v2.16.0` is now pinned to commit `27e20e8715c941909a0fabc8d9efb408936a04b1` (2026-12-11T19:31:21Z). This resolves the release commit identity only. Per-page documentation-to-source/docstring mapping, source-file hashes and contributor/third-party notice reconciliation remain open. The candidate remains conditional/hold; no page or data is approved.


## JAX source-455 tag-level glossary pin — 2027-01-02

The `jax-v0.9.0` tag resolves to `2de5b8b070b3cfb31c0cca5b8107d62574bddbd1`; its `docs/glossary.rst` blob (`0c36792ad1461f4824d0fe358cf12917ea8727a4`) is identical to current main `ab8adabb5f07b25d0aa2f0be1433efe4d2d1581c`. The documentation configuration differs, and current main updates its XLA dependency; keep the glossary file pin distinct from docs build identity and exclude external XLA/OpenXLA material. The tag is a reproducible candidate, not asserted as latest stable. No source content accessed or approval granted.


## NumPy source-454 2.6.0 release-source pin — 2027-01-02

NumPy `v2.6.0` resolves to commit `58ae584403051dcd2056843dab10787c4647df74` (2026-12-28T17:32:03Z); the release glossary and documentation-licence source blobs are now pinned and match current main. The generated stable documentation still identifies as 2.5, while 2.6 release notes are served from a 2.7.dev0 manual; keep source and rendered-build identities separate. The tag signature block was not cryptographically verified. Candidate remains conditional/hold; no source content was retrieved or approved.


## scikit-learn source-453 release-tag pin — 2027-01-02

Pinned 1.9.1 to commit `866c0f51e7560ef0303cbcc5f159df5382ea9e3f` and 1.10.0 to `6bc0bbcca5e0d30fec68ec4be8363e5a1a787516`. The glossary source blobs differ between releases, while both share the same COPYING blob; 1.10.0 matches current main. Keep 1.9.1 (Python >=3.11) and 1.10.0 (Python >=3.12) as separate source snapshots. This pins release provenance, not item-level contributor history or LLM training rights. Candidate remains conditional/hold.


## Python source-449 release-tag pin — 2027-01-02

Pinned CPython 3.11.18, 3.12.16 and 3.13.18 to exact commits and `Doc/glossary.rst` / `Doc/license.rst` blobs. The glossary blobs differ across all three releases; 3.13 also has distinct copyright/root licence blobs. Keep the snapshots separate, retain code examples as a distinct Zero-Clause BSD component, and continue legal review of PSF License Version 2 for LLM training/model weights. Candidate remains conditional/hold; only Git metadata was inspected in this pinning step.


## OpenStax source-457 book-level selection gate — 2027-01-02

Treat OpenStax as individually licensed books, not one corpus. CC BY 4.0 examples (Principles of Economics 3e, College Algebra with Corequisite Support) remain conditional pending third-party lineage and LLM/model-weight legal review. CC BY-NC-SA books are on hold for the commercial model project. Books with explicit LLM-training prohibitions (including Medical-Surgical Nursing and World History Volume 1) are excluded absent prior written permission. No book or section is approved.

 
## OpenStax source-457 access hold — 2027-01-02

OpenStax Terms of Use state that accessing/using the service constitutes acceptance. The audit accessed OpenStax pages without separate user approval; this may constitute acceptance and is recorded as a scope deviation. No further OpenStax access is authorised pending user review. No books or sections are approved.


## NIST source-452 official catalogue cross-check — 2027-01-02

A second official AIRC page, the Technical Reports catalogue, was checked against the live glossary landing page. It still lists NIST AI 100-3 and explicitly says a final glossary release will be published later; the glossary page continues to call the spreadsheet beta. This corroborates the unresolved final-release gate but does not establish spreadsheet content rights. Keep the methodology report separate from the spreadsheet. No spreadsheet/download link was opened, no records were retrieved, and source 452 remains HIGH-PRIORITY CONDITIONAL / HOLD.


## NumPy source-454 documentation-vs-packaging licence boundary — 2027-01-02

A current official recheck confirms the NumPy stable rendered manual is 2.5 and its licence page reproduces the BSD 3-Clause notice. The repository's `doc/source/license.rst` expressly applies BSD 3-Clause to source code and documentation. Do not use the moving development `pyproject.toml` SPDX expression (currently previewed as 2.7.0.dev0 / Python >=3.13 with enumerated vendored licences) as a substitute for the glossary's documentation licence. Similarly, wheel-bundled native libraries have their own notices and are outside the glossary-only boundary. Preserve the documentation BSD notice/conditions/disclaimer and no-endorsement condition; keep third-party examples/material excluded unless separately cleared. This refines the scope boundary but does not change source 454's HIGH-PRIORITY CONDITIONAL / HOLD status or authorise acquisition/training.


## scikit-learn source-453 rendered-documentation lineage follow-up — 2027-01-02

The official release-tag build chain confirms that scikit-learn 1.10.0 documentation is built by Sphinx from the main repository's `doc/` sources and deployed from release branch `1.10.X` to the website's `1.10` directory. The exact 1.10.0 tag commit is `6bc0bbcca5e0d30fec68ec4be8363e5a1a787516`; its glossary source blob is `898ff2df8e1d53b7c3c14f46356a768461f129cf`. The site currently points `stable` to `1.10`. The deployment script is designed to include the source CI SHA in the deployment commit message, but the website repository's current glossary path history contains only an “Initial commit after purging history” commit; the exact published HTML-to-source commit link is therefore not preserved. This narrows, but does not close, the provenance gate. Source 453 remains HIGH-PRIORITY CONDITIONAL / HOLD; exact artifact attestation, third-party/contributor review and legal LLM-use analysis remain open. The rendered glossary page was opened for version metadata; its HTML response included the body, but no local retention or processing occurred. See the [source-453 audit](dataset-scikit-learn-glossary-rights-and-corpus-suitability-audit-2027-01-02.md).

The source register and source-456 audit also now explicitly distinguish two prior retrieval events: scikit-learn's glossary source file was read-only retrieved for blob/provenance verification, and the Carpentries metadata query unexpectedly returned the Glosario payload body. Neither event resulted in a local corpus copy or processing; the Carpentries payload access was stopped.


## scikit-learn source-453 contributor-history metadata follow-up — 2027-01-02

Path-scoped GitHub history for `doc/glossary.rst` returned 99 records / 53 distinct author display names at 1.10.0 and 96 / 51 at 1.9.1, extending to 2018-01-02. No explicit AI-tool/vendor/co-author markers were found in the inspected messages, but this is not proof of no AI assistance, complete authorship, rights assignment or original authorship of every definition. It narrows the metadata provenance question only; source 453 remains HIGH-PRIORITY CONDITIONAL / HOLD pending file/section-level third-party review and legal LLM-use assessment.
