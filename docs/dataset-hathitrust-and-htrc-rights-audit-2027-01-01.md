# HathiTrust Digital Library and HTRC text/data access rights audit — 2027-01-01

**Scope:** Research-only review of HathiTrust Digital Library book access, HathiTrust Research Center (HTRC) sunset, Extracted Features v2.5 and public-domain/open-access download conditions. No HathiTrust account, API, dataset request, file transfer, book, OCR, page image, Extracted Features file or sample was accessed or downloaded. This is a preliminary rights/provenance screen, not legal advice or final clearance.

## 1. Executive disposition

- **HathiTrust full-text books and OCR: CONDITIONAL only for individually verified public-domain or explicitly open-licensed works, with item-level UK rights and source restrictions.** A "full view" label or ability to download is an access status, not by itself a commercial training licence. Some Google-digitised public-domain books have one-page-at-a-time download restrictions for non-members; full-volume download depends on source and institutional access agreements. Do not circumvent these access restrictions or infer rights from technical availability.
- **In-copyright and limited/search-only works: EXCLUDE from the text corpus absent a separate explicit rights-holder grant covering model training.** HathiTrust states limited/search-only volumes are restricted due to copyright and are not available for full reading even to members. The accessible non-consumptive research features described by HTRC are not a licence to retrieve the underlying expressive text.
- **HTRC Extracted Features (EF) v2.5: CONDITIONAL for a separate derived-feature/metadata research use, not a substitute for a language-model text corpus.** The published dataset has a CC BY 4.0 licence, but its records contain per-page word/token counts, POS-tagged features, line/header/footer statistics and metadata rather than ordinary ordered prose. It includes features derived from both public-domain/CC works and in-copyright volumes. The dataset licence must not be treated as a licence to the underlying books.
- **HTRC Data Capsule and Analytics Algorithms: unavailable after 30 September 2026.** HathiTrust's transition guide says public-facing HTRC services were discontinued after that date and that HTRC will formally close at the end of 2026. The HathiTrust Digital Library continues reading/download access for material in the public domain or licensed for open access, subject to its existing item and vendor restrictions.

## 2. Full-text access is not a blanket reuse grant

HathiTrust's current help material distinguishes:
- full-view works, which can be read online;
- public-domain works without vendor download restrictions, which may be downloaded in full;
- some Google-digitised public-domain works, for which non-members may download one page at a time;
- works made available under Creative Commons licences, where the exact licence and scope must be checked;
- limited/search-only works, which are restricted due to copyright and are not available for full reading or download.

The current login guidance states that member-library affiliation may provide additional download functionality and access to copyrighted works in appropriate situations through specified services. That access is tied to institutional/member conditions; it is not a public grant for commercial LLM training or a transferable right to bulk extract text.

The rights-holder guidance says HathiTrust makes only lawful uses of preserved materials it is entitled to make under U.S. copyright law and provides no viewing access to copyrighted publications without explicit permission from the copyright holder. It also describes a Creative Commons declaration process through which a rights holder may open a work for full-version distribution. A work-specific declaration must be inspected directly; do not infer it from a full-view label or a generic collection page.

For IPAD LLM, each proposed book would need:
1. Exact HathiTrust volume ID and canonical record.
2. Author, publication date, edition, translator/editor, source institution and digitisation source.
3. Exact item-level accessRights, accessProfile, vendor restrictions and any Creative Commons declaration/rights-holder grant.
4. Independent UK copyright assessment; a U.S. public-domain status or HathiTrust access flag alone does not settle UK protection.
5. Separate review of introductions, illustrations, advertisements, annotations, inserts, scans and other third-party components.
6. OCR provenance and quality assessment, including page order, missing/duplicate pages, language, encoding and recognition errors.
7. A documented right to retain, transform and use the text for training and to distribute resulting model/checkpoint artifacts under the project's intended terms.

## 3. HTRC sunset and remaining services

The official 2026 HTRC Transition Guide states:
- after 30 September 2026, Data Capsule services were discontinued;
- Analytics Algorithms were no longer accessible;
- Analytics Gateway logins ended, leaving static informational pages;
- HathiTrust + Bookworm and access to derived datasets were identified as services transitioning to HathiTrust and/or another host;
- HTRC funding and data sharing were to cease at the end of 2026, when the Center would formally close.

As of this 1 January 2027 audit, the old HTRC Analytics/Data Capsule workflow must not be treated as an active acquisition or processing route. The HathiTrust Digital Library itself remains available for reading and downloads of public-domain or open-licensed material, subject to source and item restrictions. The current public pages do not establish a new general bulk full-text training route for copyrighted works.

## 4. Extracted Features v2.5: useful derived statistics, not prose

The official EF v2.5 documentation describes a snapshot of the HathiTrust corpus from April 2025:
- 18,725,868 volume-level JSON-LD files;
- 6,867,699,164 pages;
- 3,255,304,293,468 tokens represented in the feature statistics;
- 9,969,251 files derived from in-copyright volumes;
- 7,816,840 files derived from public-domain and Creative Commons volumes;
- approximately 4.4 TB compressed for the full dataset.

The documentation says the dataset is not continuously updated, that some HathiTrust volumes have no EF file, and that the schema is versioned. EF 2.5 uses JSON-LD and records volume identifiers, metadata, rights-related fields, page counts, token/POS counts and line/header/footer information. The token statistics are extracted from OCR text and organised by page/section; they do not preserve ordinary sentence and paragraph order or the complete original prose. They cannot be used as a replacement for the source text in next-token language-model pretraining.

The EF dataset's published CC BY 4.0 notice applies to the derived feature dataset. It does not grant a licence to reproduce or train directly on the underlying in-copyright books. The accessRights, accessProfile and lastRightsUpdateDate fields are useful provenance/rights signals, but must be preserved and interpreted carefully; they do not replace item-level rights verification. The published volume counts and 4.4 TB size are documentation values for the April 2025 snapshot, not a fresh measurement of current files.

A future approved EF research task should:
- pin the EF 2.5 dataset citation, snapshot/access date, schema version and licence;
- retain the source volume ID and rights fields for every record;
- preserve CC BY 4.0 attribution and indicate modifications;
- exclude or separately classify in-copyright-derived records if the intended downstream use or legal interpretation is uncertain;
- avoid converting word-frequency/POS features into pseudo-sentences or claiming they are a text corpus;
- measure OCR-derived feature quality, language coverage, historical/genre bias and missing-volume coverage;
- not rely on the discontinued HTRC Data Capsule or Analytics Algorithms.

## 5. Recommended project treatment

| Material | Disposition | Boundary |
|---|---|---|
| Public-domain/open-licensed HathiTrust book text | **CONDITIONAL** | Exact item licence/rights, UK territorial status, source/vendor restrictions and third-party component checks. |
| In-copyright or limited/search-only full text | **EXCLUDE** | No training without separate explicit rights-holder permission covering intended model use. |
| HTRC Extracted Features v2.5 | **CONDITIONAL, derived-feature use only** | CC BY 4.0 applies to the feature dataset; not underlying book text. Not suitable as ordinary sequential LM pretraining text. |
| HTRC Data Capsule and Analytics Algorithms | **UNAVAILABLE** | Public-facing services discontinued after 30 September 2026. |
| HathiTrust + Bookworm and derived datasets | **CONDITIONAL availability** | Transition page identifies continuation; verify current hosting, licence and version before any future access. |

**No HathiTrust source is approved for IPAD LLM acquisition or training.** No account, membership, API, data request, licence acceptance, rights-holder contact, dataset download, sample, processing or split assignment occurred. No model, tokenizer, application, training, evaluation or infrastructure change was made.

## Primary evidence reviewed

- HathiTrust Research Center, [2026 HTRC Transition Guide](https://htrc.atlassian.net/wiki/spaces/COM/pages/1324810243/2026+HTRC+Transition+Guide) — service sunset and transition.
- HTRC, [Extracted Features v2.5](https://go.illinois.edu/EF25) — dataset snapshot, licence, counts, schema and feature semantics.
- HTRC, [Derived Datasets](https://htrc.atlassian.net/wiki/spaces/COM/pages/43287791/HTRC+Derived+Datasets) — distinction between metadata and derived features.
- HathiTrust Help Center, [Logging In](https://hathitrust.atlassian.net/wiki/spaces/GS/pages/2386919473/Logging+In) — full-view, public-domain and member access/download differences.
- HathiTrust Help Center, [What You Can Do as the Rights Holder of a Book in our Collection](https://hathitrust.atlassian.net/wiki/spaces/GS/pages/2387378213/) — rights-holder declarations and full-version distribution.
- HTRC, [Downloading Extracted Features](https://hathitrust.atlassian.net/wiki/spaces/COM/pages/43288147/Downloading+Extracted+Features) — EF 2.5 file layout and historical rsync guidance.
- University of Illinois School of Information Sciences, [Downie presents TORCHLITE in Germany](https://ischool.illinois.edu/news-events/news/2026/05/downie-presents-torchlite-germany) — context for the scale and purpose of derived features.
