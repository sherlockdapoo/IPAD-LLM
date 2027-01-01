# UK official statistics, geospatial data and social research data rights audit

**Date:** 2027-01-01  
**Phase:** 3 — dataset rights and provenance discovery  
**Scope:** Office for National Statistics (ONS) publications and statistical products, ONS Open Geography Portal, the UK National Data Library (formerly data.gov.uk), and UK Data Service collections. Preliminary screening only; not legal advice or final dataset clearance.

## Executive disposition

| Source | Preliminary disposition | Reason |
|---|---|---|
| ONS statistical publications and datasets | **CONDITIONAL** for exact OGL-covered items | ONS states most website content is under OGL v3.0, but third-party photographs, illustrations and videos are excluded. Large-scale collection must comply with the ONS fair-use and technical access policy. |
| ONS Open Geography Portal | **CONDITIONAL** for exact OGL v3.0 items | Portal says all content is OGL except where stated. Some products embed OS, Royal Mail or Northern Ireland/Land and Property Services rights and require separate attribution/licensing. |
| UK National Data Library / data.gov.uk directory | **DISCOVERY INDEX ONLY; licence each dataset at source** | The National Data Library permits reuse under OGL or another licence that applies to the item. The directory links to datasets published by separate publishers; it is not a blanket licence for every linked record. |
| UK Data Service open collections | **CONDITIONAL** per collection's displayed OGL/CC or other open licence | Open data is subject to its collection-specific open licence; verify rights, privacy and depositor restrictions at collection level. |
| UK Data Service safeguarded collections | **HOLD; require written confirmation for ML/LLM training and any model-derived artefacts** | The 25 February 2026 EUL v16.00 restricts use to declared purposes, requires prior permission for other purposes, restricts sharing derived datasets, and prohibits “Online Data Tools” without explicit written permission. Commercial projects may use only safeguarded EUL data and are subject to licensing/administrative fees. |
| UK Data Service controlled / Secure Access collections | **EXCLUDE from this project's candidate training pool** | The Service states controlled datasets are not available for commercial use; access is tightly governed through its trusted research environment. |

No source or collection is approved for acquisition or training by this audit.

## 112. Office for National Statistics (ONS) statistical publications and datasets

**Official rights evidence.** ONS terms, last updated 8 May 2026, state that most website content is Crown copyright and published under OGL v3.0. The same terms expressly exclude some photographs, illustrations and videos supplied under third-party copyright arrangements. ONS says its website content changes and may be removed without notice; the most up-to-date version is on the ONS website.

**Disposition: CONDITIONAL.** Exact statistical tables, releases, time series and datasets that are clearly OGL-covered may be screened as potential commercial-reuse candidates under OGL v3.0. Do not extend this conclusion to every item hosted on ons.gov.uk, embedded media, linked external content or third-party products. Preserve the ONS source attribution and the exact licence statement for each item.

**Access and acquisition controls.** ONS's Fair Use Policy (last updated 30 April 2026) permits fair downloading for users' own use but reserves the right to restrict access where large-volume scraping affects service availability. A bot, crawler or scraper must follow ONS technical guidance and use an appropriate identifying User-Agent header with contact details; ONS may block requests that omit it. Therefore, OGL reuse rights do not authorise unbounded scraping or service-disruptive acquisition.

**Exclusions and controls:**
- Exclude third-party photographs, illustrations, video and linked content unless the relevant rights holder grants compatible permission.
- Record the publication/release identifier, table or dataset identifier, source URL, publisher, release date, reference period, version/revision, retrieval timestamp, licence evidence and content hash.
- Preserve statistical definitions, units, denominators, geographic coverage, methodology and revision status. Do not strip metadata that is needed to interpret the figures.
- Keep a record of source updates and corrections; do not silently combine superseded and current releases.
- Follow ONS crawler technical guidance, identify the client, rate-limit access responsibly and stop if the service owner requests it.
- Do not treat the ONS terms' general OGL statement as proof that any particular embedded or linked item is covered.

## 113. ONS Open Geography Portal

**Official rights evidence.** The Open Geography Portal describes itself as the ONS definitive source of geographic products, web applications, story maps, services and APIs. Its portal notice says all content is available under OGL v3.0 except where otherwise stated. ONS's geography licensing page says digital boundaries and reference maps are OGL-covered and supplies specific attribution text.

However, geography products can incorporate third-party intellectual property:
- Digital boundaries/reference maps require ONS attribution and an OS copyright/database-right notice.
- ONS postcode products derived from Code-Point Open may also contain Royal Mail copyright/database-right material.
- The ONS licence page says Northern Ireland postcode data (postcodes beginning BT) requires a separate commercial licence from Land and Property Services (LPS); the Northern Ireland End User Licence issued with the data is for internal business use only.
- Some lookup products and UPRN products have product-specific source and rights statements; do not assume the portal-wide default overrides the terms displayed for a specific product.

**Disposition: CONDITIONAL.** Exact products whose own metadata and notices confirm OGL v3.0 coverage are plausible candidates. Products with embedded OS, Royal Mail, GeoPlace, LPS or other third-party rights need the required attribution and any additional licence. Northern Ireland postcode products are not cleared for commercial reuse by the general ONS portal notice.

**Exclusions and controls:**
- Exclude logos and marks unless separately authorised.
- Do not use Northern Ireland postcode data commercially without the required LPS licence.
- Preserve source/product name, geography vintage, boundary version, coordinate reference system, geographic codes, lookup version, source attribution and all third-party copyright statements.
- Maintain temporal consistency: historical and current boundaries, codes and lookup tables must be versioned and not silently mixed.
- Check exact product metadata and download-page notices before any acquisition.

## 114. UK National Data Library (formerly data.gov.uk) directory

**Official rights evidence.** The UK National Data Library is being developed as the successor service for discovering trusted public data. Its own pages and directory are distinct: the directory links to datasets published by central government, local authorities and public bodies. The National Data Library's reuse statement permits republishing its content where the conditions of OGL or another applicable licence are met, and directs users to the dataset publisher for questions about a directory item. Its pages also state that content is OGL v3.0 except where otherwise stated.

**Disposition: DISCOVERY INDEX ONLY.** The National Data Library is a discovery and curation layer, not a single blanket data licence. A listing, API endpoint or directory record does not make the linked dataset OGL-covered. Determine the publisher, source URL, licence, rights holder, access conditions and any third-party restrictions at the dataset's own landing page and in its metadata.

**Exclusions and controls:**
- Do not bulk-ingest the directory itself as if it were the underlying dataset corpus.
- Do not infer reuse rights from a dataset's public listing or a missing licence field.
- Treat unknown, ambiguous, absent or conflicting licence metadata as HOLD.
- Record publisher, canonical dataset landing page, stable dataset identifier, version/date, licence URI/version, access restrictions, third-party rights and the date the licence evidence was checked.
- The National Data Library says its directory is undergoing fixes to navigation and data errors; independently validate dataset links and metadata before relying on them.

## 115. UK Data Service collections

**Collection-specific access model.** The UK Data Service describes three access levels negotiated with the data owner:
- **Open:** available without registration under the open licence shown for the collection, for example OGL or a Creative Commons licence.
- **Safeguarded:** requires registration and acceptance of the End User Licence Agreement (EUL), with possible additional collection-specific conditions or agreements.
- **Controlled:** detailed, sensitive or confidential data accessed through the UKDS SecureLab trusted research environment or another approved secure route.

**Open collections — CONDITIONAL.** An open access label is not a substitute for reading the actual collection licence. Screen each collection's licence, depositor terms, documentation, personal-data content, third-party rights and permitted redistribution. Only collections whose exact licence is compatible with the project's intended training and checkpoint distribution can be considered further.

**Safeguarded collections — HOLD.** The current published EUL reviewed is version 16.00 dated 25 February 2026. It states that the registered user may use a collection only for the declared purposes in the Project Information and must obtain permission before using any part of the collection for another type of use or purpose. It also restricts sharing data or derived datasets, including synthetic datasets, to authorised users and conditions.

The EUL defines “Online Data Tools” to include internet/cloud software, applications or platforms that process, analyse, manipulate or generate data, including AI and generative AI tools. Clause 5(5) says users must not use Online Data Tools in connection with collection use unless the Data Service Provider gives explicit written permission. This is a data-security and onward-transfer control. The definition is specifically framed around internet/cloud-based tools; it should not be stretched to assert that all local offline processing is automatically prohibited. However, the declared-purpose requirement and prior-permission clause still apply. Before any training, local or remote, seek written confirmation that the exact project purpose, model-training activity, derived weights/checkpoints, retention and distribution are permitted.

The UK Data Service's current use guidance says commercial use is subject to licensing and administrative fees and that only safeguarded EUL data may be used for commercial projects. It excludes Special Licence, Secure Access and Safe Room Access collections from commercial projects. The current access-conditions page separately confirms that controlled data are restricted to the SecureLab/approved trusted research environment.

**Controlled collections — EXCLUDE from this project's candidate training pool.** The Service states controlled data are not available for commercial use. Their access and use are governed by project approval, accredited researcher requirements, trusted environments and output controls. Do not attempt to export, train on or derive model artefacts from controlled data under a general open-data workflow.

**Additional controls:**
- Do not treat the UK Data Service website's own copyright terms as the licence for underlying deposited datasets.
- Some website guidance, templates and training materials are CC BY-NC-SA 4.0; exclude them from commercial training under the current policy unless a separate compatible permission exists.
- For safeguarded data, preserve the exact EUL version, collection-specific special conditions, approved Project Information and written permissions. No use outside the declared purpose.
- Do not share raw data or derived datasets/checkpoints unless the data owner and Service Provider expressly authorise it.
- Protect confidentiality and do not attempt to identify individuals, households or organisations from data.
- Collection metadata identifies original creators, depositors and rights holders; preserve their required acknowledgements and citations.
- No registration, access request, EUL acceptance or data request was made.

## Cross-source dataset engineering gates

For any source reconsidered:
1. Confirm the exact item-level licence and rights holder, not merely the host website or directory.
2. Record commercial-training, transformation, derived-weight/checkpoint, redistribution, retention and update permissions explicitly.
3. Separate open statistical aggregates from personal, household, safeguarded or controlled microdata.
4. Preserve source release, definitions, reference periods, geography vintages, units, methodology and corrections.
5. Keep source provenance, licence evidence and content hashes in a versioned manifest.
6. Do not acquire any dataset until its rights status is approved and its privacy, quality, duplication and split-leakage controls are specified.

## Official sources reviewed

1. ONS, [Terms and conditions](https://www.ons.gov.uk/help/terms-conditions) — updated 8 May 2026; OGL scope and third-party copyright exemptions.
2. ONS, [Fair use policy](https://www.ons.gov.uk/help/fair-use-policy) — updated 30 April 2026; large-volume scraping and crawler identification requirements.
3. ONS, [Geography licences](https://www.ons.gov.uk/methodology/geography/licences) — OGL, OS/Royal Mail attribution and Northern Ireland postcode licensing.
4. ONS, [Open Geography Portal](https://geoportal.statistics.gov.uk/) — portal-wide OGL v3.0 notice except where otherwise stated.
5. UK National Data Library, [About](https://www.data.gov.uk/about) — directory scope and item-level reuse licensing.
6. UK Data Service, [Access levels and conditions](https://ukdataservice.ac.uk/find-data/access-conditions/) — open, safeguarded and controlled access.
7. UK Data Service, [How can I use data for my project?](https://ukdataservice.ac.uk/help/access-policy/how-can-i-use-your-data-for-my-project/) — commercial project classification and permitted access tiers.
8. UK Data Service, [End User Licence Agreement v16.00](https://ukdataservice.ac.uk/app/uploads/cd137-enduserlicence.pdf) — 25 February 2026; declared-purpose, derived-data sharing and Online Data Tools conditions.
9. UK Data Service, [Terms and conditions](https://ukdataservice.ac.uk/terms-and-conditions/) — website content and CC BY-NC-SA 4.0 materials.

## Research boundary

This addendum records public rights and access-policy research only. No ONS table, geography product, National Data Library directory dataset, UK Data Service collection, microdata, documentation or other data content was downloaded, copied, sampled, processed, approved or assigned to a dataset split. No access request, registration, EUL acceptance, permission request or licence application was made. No model, tokenizer, training configuration, application code or infrastructure was changed.
