# Phase 3 pre-acquisition source-gate register — 2027-01-02

**Overall status: NO DATA SOURCE IS APPROVED FOR ACQUISITION OR TRAINING.** This register consolidates the current high-priority research candidates and their remaining gates. It is a research triage document, not legal clearance, an acquisition authorisation or a training-data manifest.

## Status meanings

- **CONDITIONAL** — positive initial rights/provenance evidence exists, but one or more legal, privacy, technical or project-owner gates remain open. Not approved.
- **HOLD** — a material unresolved blocker or scope boundary prevents acquisition/training at present.
- **EXCLUDE** — not suitable under the current project policy unless separately licensed or the policy changes.
- **NOT APPROVED** — applies to every row until an exact immutable source revision and subset receive explicit project-owner approval after the relevant gates are cleared.

## Candidate register

| Source | Exact source identity currently pinned | Preliminary status | Remaining gates before any approval |
|---|---|---|---|
| EEBO-TCP | Free catalogue pin `c8ff5cf9a08a7b003032bf63f6b91cabec4254bb`; expected Free count 32,853. TCP's FAQ states released transcription texts are public domain and unrestricted, but the FAQ and dedicated EEBO-TCP page use differing/approximate Phase II totals and describe pipeline/unreleased bulk files. The FAQ explicitly distinguishes EEBOdat (completed/released and never-completed/unreleased) from released-only MARC (unreleased pipeline excluded). Exact XML/MARC/EEBOdat/DTD bytes remain unavailable. | **HOLD — per-ID release eligibility blocker, not a stated TCP reuse restriction** | Keep E = F ∩ R ∩ P. Use released-only MARC as primary per-ID release evidence; inspect actual DTD/EEBOdat fields before defining P; stop if completion/release cannot be proven. Never infer eligibility from Phase I/II aggregate totals, Free count or bulk-folder membership. Preserve P4/P5 identity; exclude ProQuest page images. Current code only filters Free and is not safe for acquisition. |
| Tatoeba CC0 | Upstream `Tatoeba/tatoeba2` commit `0f5ef70a7aa1169e888a6f474d03cf3d2a36f74`; export name `sentences_CC0.tar.bz2`; no immutable export snapshot/checksum established. | **CONDITIONAL** | Pin a dated export and checksum; validate CC0-original-only rule; inspect current French Terms of Use; settle the ISO/SIL language-table annex before using any external language registry. No export/registry acquired. |
| OpenAssistant OASST1 | Hugging Face revision `fdf72ae0827c1cda404aff25b6603abec9e3399b`; source collection cutoff 2023-04-12. | **CONDITIONAL** | Confirm exact notice/consent and withdrawal terms; independently validate deletion and child-propagation semantics; PII/safety review; decide synthetic-message policy; measure English subset; preserve tree-group splits. HF metadata recheck was rate-limited (429); no rows accessed. |
| Databricks Dolly 15k | Hugging Face revision `bdd27f4d94b9c1f951818a7da7fd7aeea5dbff1a`. | **CONDITIONAL** | Resolve 15,011 vs 15,014 packaging count; legal review of CC BY-SA 3.0 ShareAlike implications for training and model/checkpoint distribution; trace Wikipedia-derived passages; quality/privacy review. |
| Taskmaster-2 | Google Research Datasets repository commit `d92cb6af3005f1dc09c39e75e7daf4a04905e00b`; archived 2026-04-19. | **HOLD** | Obtain exact participant instructions, consent/debriefing and ethics/IRB evidence; resolve Wizard-of-Oz disclosure; privacy/PII and withdrawal/removal review. CC BY 4.0 alone does not resolve participant rights. |
| Python documentation | CPython 3.11.18 commit `26badd80b6dc7786cd8fb63c3608a31f04754219`; 3.12.16 `2c2462afc5d978d31f3d073001fc202d269917ff`; 3.13.18 `0d4bd512fc429e3d4eacdd113c975e161f21644d`. | **CONDITIONAL** | Preserve each distinct glossary/licence snapshot; trace contributor and third-party content; separate PSF documentation text from Zero-Clause BSD code examples; legal review of training and weight distribution. |
| scikit-learn documentation | 1.9.1 commit `866c0f51e7560ef0303cbcc5f159df5382ea9e3f`; 1.10.0 `6bc0bbcca5e0d30fec68ec4be8363e5a1a787516`. | **CONDITIONAL** | Keep version snapshots separate; verify per-page source lineage and contributor/third-party notices; legal review of BSD-3-Clause use for model training/weights. |
| NumPy documentation | `v2.6.0` commit `58ae584403051dcd2056843dab10787c4647df74`; glossary and licence source blobs pinned. | **CONDITIONAL** | Separate source-tag identity from generated docs build; verify third-party material and page-level notices; legal review of BSD-3-Clause use for training/weights. Tag signature block was not cryptographically verified. |
| JAX documentation | `jax-v0.9.0` commit `2de5b8b070b3cfb31c0cca5b8107d62574bddbd1`; glossary blob matches current main. | **CONDITIONAL** | Preserve docs build identity; exclude XLA/OpenXLA and nested third-party content unless separately cleared; legal review of Apache-2.0 training/weight scope. |
| PyTorch documentation | `v2.16.0` source commit `27e20e8715c941909a0fabc8d9efb408936a04b1`. | **CONDITIONAL** | Map every proposed page to source/docstring paths and notices; reconcile contributor/third-party exceptions; legal review of BSD-3-Clause training/weight scope. |
| Hugging Face Datasets documentation | Stable docs version v5.2.0; Apache-2.0 source/index evidence. | **CONDITIONAL** | Pin exact source commit/build; restrict to English prose definitions and required explanatory notes; exclude logos, code/examples, Hub dataset cards/payloads and third-party linked material. Docs licence does not license datasets. |
| Google ML Glossary | Live English glossary page; licence evidence conflicts between page footer CC BY 4.0 and FAQ CC BY 3.0. | **HOLD** | Obtain rights-holder clarification; pin a version; define an allowlist; do not resolve the discrepancy by assumption. |
| NIST Language of Trustworthy AI glossary | Live AIRC spreadsheet still marked beta; separate NIST AI 100-3 report dated 2023-03-29. | **HOLD** | Wait for final release; obtain item-level source/author/licence mapping; distinguish the report from the spreadsheet. No spreadsheet opened. |
| The Carpentries Glosario | Repository main commit `7211b30b130948974159893cc880130ee37be495`; separate Zenodo v6 record `10.5281/zenodo.19327267` (2026-03-30). | **HOLD** | Resolve Zenodo v6 licence metadata and archive-to-commit identity; per-entry authorship/translation lineage and review; no further glossary-payload access pending scope review after accidental Contents-API retrieval. |
| Eurostat CODED / Statistics Explained | CODED description page accessible; registry and Statistics Explained affected by announced 23 Dec–4 Jan service interruption. | **HOLD pending restoration** | Recheck after service restoration; pin current CODED release/schema and item-level originating-institution rights. Do not use cached CODED2 search results as current evidence. |
| ONS glossary ecosystem | Current Service Manual documents a central Wagtail glossary and legacy Florence definitions; ONS terms updated 2026-05-08. | **CONDITIONAL** | Obtain a versioned central-glossary inventory/export; deduplicate central definitions reused across pages; verify entry-level OGL and third-party lineage. |
| NHS Data Model and Dictionary | Current Terminology Server agreement v2.0 and separate NHS Data Dictionary Terms and Conditions. | **HOLD** | Resolve the OGL listing versus Information Standards exclusion/no-adaptation terms; identify exact item/release classification; no server/TRUD access or terms acceptance. |
| OpenStax textbooks | Book-level audit only; no single catalogue-wide revision or licence. | **HOLD** | No further OpenStax access pending user review of the recorded terms-access scope deviation. Individual books vary between CC BY 4.0, CC BY-NC-SA 4.0 and explicit LLM-training prohibitions. No book approved. |

## Explicit exclusions and non-candidates

- MIT OpenCourseWare, OpenLearn, Khan Academy and CK-12 remain excluded under the current commercial-training policy absent clear separate permission.
- arXiv bulk full-text and Common Crawl remain on hold because archive availability does not clear individual article/page rights.
- Wikipedia, Wikibooks, MDN and other ShareAlike/copyleft sources require separate analysis of obligations and model distribution; do not merge them into permissive-source groups.
- ProQuest EEBO page images are excluded; only appropriately released TCP transcripts are candidates.

## Scope deviations recorded

1. **Carpentries Glosario:** a GitHub Contents API metadata query unexpectedly returned the glossary payload; the initial 5,000 characters were surfaced in tool output. No local file or durable copy was retained, and no corpus processing occurred. Further payload access stopped.
2. **OpenStax:** its Terms of Use state that access/use constitutes acceptance. OpenStax terms and book pages were accessed without separate project-owner approval; this may constitute acceptance under the posted terms. No account, separate permission form, full book download or corpus processing occurred. Further access stopped pending user review.

Both incidents are documented in their source audits and root memory. They are not acquisition approvals.

## Acquisition and processing gate

No source is approved. Before any acquisition, the project must have:
1. exact source, immutable revision, subset and format;
2. rights/licence and third-party provenance review for that exact subset;
3. privacy, consent, safety and removal/withdrawal review where human-generated content is involved;
4. explicit project-owner approval for that exact source/version/subset and action;
5. a validated acquisition manifest, checksums, source-specific tests and a private data root outside Git;
6. a documented exclusion, deduplication, language and grouped-split policy.

No source downloads, samples, tokenisation, split assignment, training, evaluation or paid infrastructure are authorised by this register. The EEBO `--download` path must remain unused until the F ∩ R ∩ P release gate is implemented and separately approved.


## Additional research queue not yet ready for exact source approval

These sources remain part of the wider Phase 3 discovery backlog. Their current status is recorded to prevent an unpinned lead from being mistaken for an approved source.

| Source family | Current evidence/status | Remaining work |
|---|---|---|
| Go documentation | HIGH-PRIORITY CONDITIONAL research lead. | Pin exact Go release and documentation build; trace page-to-source files; inspect file-level and third-party notices/assets; legal review of training and model-weight scope. |
| Rust documentation | HIGH-PRIORITY CONDITIONAL research lead. | Pin exact Rust release and Rustdoc build; trace page-to-source and dependency-generated material; inspect file-level and third-party notices; legal review of training and model-weight scope. |
| PostgreSQL documentation | HIGH-PRIORITY CONDITIONAL research lead. | Pin exact server/docs release; trace page-to-source and contributed extensions; inspect licence and third-party notices/assets; legal review of training and model-weight scope. |
| legislation.gov.uk | CONDITIONAL research lead. | Pin exact Acts/instruments and versions; distinguish statutory text from explanatory notes, editorial content and third-party material; verify Crown copyright/OGL and any excluded content at item level. |
| EUR-Lex | CONDITIONAL research lead. | Pin exact legal acts and versions; distinguish official legal text from metadata, editorial summaries and third-party content; verify applicable EU reuse/database-rights terms per source. |
| Wikipedia / Wikibooks / MDN | HOLD pending copyleft/share-alike and model-distribution analysis. | Identify exact licence/version and source subsets; determine attribution, share-alike, database-rights and derivative-work implications for the intended training corpus and model weights. Do not merge into permissive-source groups. |
| Common Crawl | HOLD. | Bulk archive access does not clear the rights of crawled pages. Require page-level provenance/licence and exclusion controls before any reconsideration. |
| arXiv full-text bulk | HOLD. | Bulk access does not grant one uniform reuse licence; require article-level licence and rights provenance. |
| MIT OpenCourseWare / OpenLearn / Khan Academy / CK-12 | EXCLUDE under the current commercial-training policy absent clear separate permission. | Do not acquire or process without a separately documented permission and policy decision. |

These are not exact source approval proposals yet: release identities, file-level notices and/or rights evidence remain incomplete. No downloads, provider contact, permission requests or acquisition actions are authorised by this queue.


## Technical documentation release-pin update — sources 458–460

| Source | Exact source identity now pinned | Status | Remaining gates |
|---|---|---|---|
| Go documentation (458) | Go 1.27.5, commit `f5502b774a978526436e7e00b1ddcdd37467d183`; root LICENSE and selected doc source blobs recorded. | CONDITIONAL | Separate Go website build, exact licence scope, page-to-source mapping, vendored/third-party exclusions and legal review. |
| Rust documentation (459) | Rust 1.101.0 tag object `cfbec056cdf4b17b769577b37d38d1d6be234a55`, target commit `4fe83d837d4fb63f0c49e9bf5c74ea07cb8ced25`; rustdoc guide and root COPYRIGHT metadata recorded. | CONDITIONAL | Rust documentation spans separate repositories (Reference, Book, Cargo Book, standard library); pin and review each separately. Recursive tree was truncated; third-party notices remain open. |
| PostgreSQL documentation (460) | PostgreSQL 19.0 tag `REL_19_0`, commit `5c839a2a08b9b87a349be97371fac6c5a2873b10`; root COPYRIGHT and SGML source tree recorded. | CONDITIONAL | Pin generated manual build/translations, map pages to SGML, inspect third-party images/links and legal scope for training/weights. |

See [Go, Rust and PostgreSQL documentation source audit](dataset-go-rust-postgresql-documentation-rights-audit-2027-01-02.md). These source pins do not approve acquisition.


## Legal-text source rights recheck — sources 461–462

| Source | Updated rights evidence | Status | Remaining gates |
|---|---|---|---|
| legislation.gov.uk (461) | Default OGL v3.0 except otherwise stated; site also includes EUR-Lex-derived material. Westlaw and British History Online contributions have specific attribution requirements; historical original enactments may not represent current law. | CONDITIONAL | Pin exact acts/versions and effective dates; separate statutory text, consolidated text, explanatory notes, correction slips, historical material and third-party assets. |
| EUR-Lex (462) | Legal documents generally reusable commercially/non-commercially under Decision 2011/833/EU unless special conditions; editorial content/summaries/consolidated texts CC BY 4.0; metadata CC0; IAS and third-party material have separate restrictions. | CONDITIONAL | Pin exact CELEX/ELI acts, Official Journal versions, languages, corrigenda and consolidation dates; exclude special-condition and third-party content; legal review. |

See [UK legislation and EUR-Lex rights audit](dataset-uk-legislation-eurlex-rights-and-corpus-suitability-audit-2027-01-02.md). No legal records or bulk files were retrieved; neither source is approved.


## EEBO-TCP metadata inspection update — 2027-01-02

**Status remains HOLD / not approved.** Project-owner approval was received for read-only metadata inspection only. The current official TCP FAQ links the current EEBOdat all-received file, DTD 4.0 and released-only MARC file, but the exact linked files were inaccessible through the available reader. The historical official GitHub mirror contains DTD 3.0 and an older EEBOdat snapshot, not the exact current files.

Observed in the historical DTD 3.0: `D` is a proofing disposition, `DDAT` is delivery to ETS, and `ODAT` is the online-availability date. Historical sample records demonstrate that delivery/proofing fields may exist without an online date, and some records lack production fields entirely. The current `TCP.csv` index is a broad 2015 list with a `Status` field (sampled value `Free`) but no dedicated released/pipeline field; it is not the official released-only MARC manifest.

**Remaining release-evidence blockers:** current `mdata4.dtd`, current `eebodat.allreceived.sgm`, current `eebo_MARC.mtxt`, and the released-title XML body have not been obtained. The F ∩ R ∩ P design remains unchanged; do not map historical DTD 3.0 fields onto the current schema, do not infer release from `D` or `DDAT`, and do not run acquisition. No corpus text, page images, dataset samples, or bulk data were retrieved. See `docs/eebo-tcp-release-manifest-reconciliation-design-2027-01-02.md` for exact source identities and findings.


## EEBO-TCP official metadata link refresh — 2027-01-02

The live TCP FAQ was re-opened. It confirms that extracted EEBOdat contains both completed/released and never-completed/never-online records, while the separate released-only MARC export excludes unreleased pipeline files. It describes the production .dat format as SGML with one record per line and workflow fields, and warns that XML headers are reduced projections of the underlying MARC/production data. Exact official links to EEBOdat, DTD 4.0 and released-only MARC were followed, but all three target bodies remain inaccessible to the available reader. No current metadata bytes or per-ID release evidence were obtained. EEBO-TCP remains HOLD / not approved; no acquisition or --download is authorised. See docs/eebo-tcp-release-manifest-reconciliation-design-2027-01-02.md for the full evidence record.


## Released-title XML endpoint follow-up — 2027-01-02

The official [released-title index](https://www.textpartnership.net/docs/filelists/release_lists.html) is readable and identifies machine-readable XML lists for EEBO Phase 1, Phase 2 and combined phases, with four sort orders per group. Four exact official XML URLs were followed (Phase 1 STC sort, Phase 2 STC sort, combined STC sort, combined date sort); all four XML bodies returned inaccessible-resource errors. No XML bytes or identifier schema were obtained. These lists remain uninspected metadata candidates, not an allowlist and not a substitute for the released-only MARC export. EEBO-TCP remains HOLD / not approved; no acquisition or --download is authorised.

## NIST source-452 final-release cross-check — 2027-01-02

The official AIRC Technical Reports catalogue independently still lists NIST AI 100-3 and says a final glossary release will be published at a later date. The glossary landing page continues to describe the spreadsheet as beta. This confirms the final-release gate remains open; no spreadsheet/download link was opened and no item-level rights evidence was obtained. Source 452 remains HOLD pending final release and definition-level source/author/licence mapping.


## Source 454 NumPy licence-boundary recheck — 2027-01-02

Current official NumPy evidence distinguishes the BSD 3-Clause documentation licence (including the glossary) from moving package metadata, vendored components and native libraries bundled in binary wheels, which have separate notices. The stable rendered manual remains labelled 2.5. Use the source-file/documentation licence for the glossary; do not infer its rights from the development tree's package SPDX expression. Keep third-party material out, preserve BSD notices and no-endorsement condition. Source 454 remains HIGH-PRIORITY CONDITIONAL / HOLD; no acquisition or processing.


## scikit-learn 1.10.0 FAQ and AI-policy scope clarification — source 453

The current stable documentation is 1.10.0 (development docs: 1.11.dev0). The official FAQ explicitly places repository/documentation-generated images under BSD 3-Clause, while the logo has separate branding terms. The contributing guide's AI-tools notice is framed around automated issues/PRs and contributor review/disclosure; it does not expressly decide model training or weight distribution. PyPI 1.10.0 metadata confirms BSD-3-Clause, Python >=3.12 and provenance metadata for 37 release files, but does not attest the rendered docs build. Keep the glossary text-only, version-pinned and separate from images/logo/third-party links; retain release notices and page/source mapping. Source 453 remains CONDITIONAL / HOLD pending provenance and legal review. No package or corpus payload acquired. See `docs/dataset-scikit-learn-glossary-rights-and-corpus-suitability-audit-2027-01-02.md`.
