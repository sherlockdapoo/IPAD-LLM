# Ordnance Survey OpenData and Environment Agency data rights audit

**Date:** 2027-01-01  
**Phase:** 3 — dataset rights and provenance discovery  
**Scope:** Ordnance Survey (OS) OpenData products and Environment Agency datasets published through the Defra Data Services Platform. Preliminary rights screening only; not legal advice or final item-level clearance.

## Executive disposition

| Source | Preliminary disposition | Reason |
|---|---|---|
| OS OpenData portfolio | **CONDITIONAL — high-priority candidate family for later item-level review** | OS states its OpenData portfolio is available for unrestricted free commercial and personal reuse under OGL. Exact product, coverage, attribution and third-party content still need verification. |
| OS premium / licensed data and PSGA-only data | **HOLD / EXCLUDE absent an applicable commercial licence** | Premium and other licensed OS data use separate product/customer-specific licences; public-sector member terms are not a general commercial-training licence. |
| Environment Agency datasets under OGL | **CONDITIONAL** per exact dataset | OGL permits commercial reuse subject to terms, but personal data and third-party rights remain excluded and dataset metadata must be checked. |
| Environment Agency Conditional Licence datasets | **HOLD pending exact condition and training-rights review** | Conditional licences carry dataset-specific restrictions and may have one-year permitted-use periods, personal-data conditions and sharing controls. Commercial use is not automatically prohibited or permitted by the licence name alone. |

No source or dataset is approved for acquisition or training by this audit.

## 116. Ordnance Survey (OS) OpenData

**Official rights evidence.** OS describes OS OpenData as a portfolio of free digital geospatial datasets covering Great Britain and states that the portfolio is available for unrestricted, free commercial and personal reuse under OGL. The OS OpenData page lists products including Boundary-Line, Code-Point Open, OS Open Names, OS Open Roads, OS Open Rivers, OS Open UPRN, OS Open USRN, OS OpenMap Local, OS Open Zoomstack, OS Open Greenspace, OS Terrain 50 and other mapping/reference products. OS states that products are downloadable for offline use.

OS's copyright acknowledgement guidance gives the standard attribution: “Contains OS data © Crown copyright [and database right] [year].” It states that Code-Point Open contains additional third-party rights and requires extra acknowledgement, including Royal Mail and National Statistics data statements as applicable.

**Disposition: CONDITIONAL — high-priority candidate family for later item-level review.** OS OpenData has unusually clear commercial-reuse language and is a promising source family for structured geography and factual location data. However, this audit does not treat a portfolio statement as clearance for every file or for any product outside OS OpenData. Confirm the exact product's OGL status, data vintage, geographic coverage, embedded third-party content and attribution before any future acquisition. The project should separately obtain legal review that the exact OGL grant covers the intended LLM-training and checkpoint-distribution workflow.

**Exclusions and controls:**
- Do not confuse OS OpenData with OS Premium products, OS MasterMap or other paid/licensed datasets.
- Do not use PSGA Member Licence data under assumptions that apply only to public-sector members; OS describes the Member Licence as a non-commercial licence for members' core public-service purposes.
- Code-Point Open requires additional third-party attribution; verify all source components and rights before inclusion.
- OS OpenData coverage is Great Britain. Do not infer Northern Ireland coverage or rights from the portfolio title; use a separately licensed source for any Northern Ireland data.
- Preserve product name, product identifier, geographic extent, release/vintage, retrieval date, source URL, OGL evidence, attribution text and content hash.
- Preserve geographic identifiers, coordinate reference systems, geometry validity and versioned boundary definitions.
- Do not use OS branding, logos or trademarks without separate permission.
- Keep the exact original attribution in the dataset manifest and any required derived-data notices.

## 117. Environment Agency datasets — Defra Data Services Platform

**Official rights evidence.** The Defra Data Services Platform's licence overview states that dataset-specific licence information appears in each dataset's metadata under the “Licence” heading. Most platform datasets are provided under OGL or an Environment Agency Conditional Licence, but other rights regimes can apply, including Natural England's Non-Commercial Government Licence, Natural England Maps and Data Terms of Use, Ordnance Survey licences, Rural Payments Agency dataset conditions and UK Centre for Ecology & Hydrology licences. Where no specific licence is named, the platform describes different conditions depending on the registered user and relationship to the relevant public body or contract.

The Environment Agency's reuse FAQ, created 17 December 2026, says commercial reuse is possible unless the licence specifically restricts it. It also warns that conditional terms may be required for third-party rights, confidential information, personal data, national security or other risks. The FAQ states that OGL excludes personal data, and that some Environment Agency datasets contain personal data which the Agency is legally required to publish. That publication duty does not automatically provide the same permission or lawful basis to downstream users.

The same FAQ states that the Environment Agency Conditional Licence may set a one-year permitted-use period beginning on download, and that downloading again renews the licence. It recommends keeping data up to date, checking the metadata's update frequency and using an API where available. It does not give a blanket answer for retention of older versions or model artefacts; those issues need dataset-specific clarification.

**Disposition:**
- **OGL-labelled datasets — CONDITIONAL.** Potential commercial-reuse candidates only where the dataset metadata, licence and supporting information confirm OGL coverage and no personal/third-party restrictions apply.
- **Environment Agency Conditional Licence datasets — HOLD pending exact conditions.** Read the actual licence, the dataset's “Use constraints” and all warnings. A licence that says “personal” or “internal” is not automatically non-commercial according to the Agency's FAQ, but the precise conditions may still restrict the proposed use. Do not infer a general commercial or LLM-training permission from the FAQ.
- **Other named licences — HOLD pending their own review.** Natural England, OS, RPA, UKCEH and other rights holders require their own licence checks; do not treat the Environment Agency host platform as the rights holder for every dataset.

**Exclusions and controls:**
- Treat personal data as a separate legal and privacy gate. OGL expressly excludes personal data; statutory publication by the Agency does not itself authorise downstream training or re-identification.
- For each dataset, retain the dataset ID, exact licence name/version/URL, metadata snapshot, all “Use constraints”, warnings, attribution, download date and content hash.
- If the Conditional Licence applies, record the one-year permitted-use expiry from each download and define refresh/deletion/supersession handling before any data is acquired.
- Do not assume that re-downloading resolves obligations for retained earlier versions, trained weights or derived artefacts; obtain written clarification where the licence is unclear.
- Do not share source data, derived datasets or model artefacts unless the exact licence permits it.
- Use published APIs and update schedules where required; avoid stale data when the source contains personal or operational information.
- Exclude third-party, confidential, commercially sensitive, security-sensitive or otherwise restricted content unless the appropriate rights holder grants compatible permission.
- Do not assume the platform's general FAQ replaces the binding dataset licence and metadata.

## Cross-source dataset engineering gates

For any candidate:
1. Confirm the exact dataset's own licence and all supporting metadata before acquisition.
2. Explicitly record whether commercial use, automated acquisition, LLM training, transformations, derived weights/checkpoints, redistribution and retention are permitted.
3. Preserve attribution, third-party rights statements, source identifiers, release versions and retrieval timestamps.
4. Apply a separate privacy review, particularly for Environment Agency records containing personal data.
5. Implement licence expiry, refresh, correction and deletion obligations in the provenance manifest.
6. Keep train, validation, development and final held-out assignment separate and auditable; do not place source datasets into splits before rights and quality gates are complete.

## Official sources reviewed

1. Ordnance Survey, [OS OpenData products](https://www.ordnancesurvey.co.uk/products/open-data) — portfolio scope, OGL commercial reuse and product list.
2. Ordnance Survey, [OS copyright acknowledgements](https://www.ordnancesurvey.co.uk/customers/public-sector/public-sector-licensing/copyright-acknowledgments) — attribution, Code-Point Open and third-party rights.
3. Ordnance Survey, [Helpful licensing terms](https://www.ordnancesurvey.co.uk/customers/public-sector/public-sector-licensing/licensing-terms) — distinction between OS OpenData and non-commercial public-sector Member Licence.
4. Defra Data Services Platform, [Overview of licences](https://environment.data.gov.uk/support/faqs/275874594/275874729) — dataset-level licence metadata and alternative licensing regimes.
5. Environment Agency / Defra Data Services Platform, [Reusing Environment Agency data: licences and permissions](https://environment.data.gov.uk/support/faqs/275874594/2106753025) — updated 17 December 2026; commercial reuse, personal data, conditional licences, one-year period and update expectations.
6. The National Archives, [Open Government Licence v3.0](https://www.nationalarchives.gov.uk/doc/open-government-licence/version/3/) — governing OGL terms and exclusions.

## Research boundary

This addendum records public rights research only. No OS product, Environment Agency dataset, Defra Data Services Platform record or other data content was downloaded, copied, sampled, processed, approved or assigned to a dataset split. No licence application or permission request was made. No model, tokenizer, training configuration, application code or infrastructure was changed.
