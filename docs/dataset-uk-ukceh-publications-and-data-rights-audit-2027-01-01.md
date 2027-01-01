# UK Centre for Ecology & Hydrology (UKCEH) publications and environmental data rights audit — 2027-01-01

## Scope and disposition

**CONDITIONAL — high-priority UK ecology, hydrology, climate and environmental-science source, but only for (1) exact EIDC records carrying OGL v3 and (2) individual publications with a compatible open licence.** UKCEH uses several different rights routes: EIDC OGL records, a restrictive standard click-through licence, commercial information-product licences, and publisher-specific publication rights. The presence of a dataset in the EIDC, a staff publication in the NERC Open Research Archive (NORA), or a free-to-view page does not establish a single organisation-wide licence.

## Environmental Information Data Centre (EIDC): item-level OGL

The EIDC's OGL v3 page says that the resource is available under OGL and requires the attribution **“Contains data supplied by UK Centre for Ecology & Hydrology.”** It also requires copyright notices identified in the dataset metadata to accompany copies, publications and reports, and requires citation of relevant key publications, DOIs and acknowledgements in full.

The EIDC deposit agreement states that OGL is the default for deposited data unless:
- the resource is an information product rather than environmental data (under NERC data policy);
- third-party data or contractual obligations preclude OGL; or
- the depositor requests CC BY 4.0, which is broadly similar to OGL and can be used where there are no Crown copyright issues.

The depositor is responsible for selecting an appropriate licence and confirming IPR ownership. For grant-funded data, IPR normally rests with the PI/grant-holder's employer, subject to the terms of the grant. This means that neither the EIDC platform nor UKCEH curation automatically proves UKCEH owns every dataset. Preserve the exact dataset metadata, depositor, rights holder, licence, copyright statement, citations and DOI.

## Standard click-through licence: internal-use and no-financial-gain constraints

The EIDC's standard click-through licence is materially different from OGL:
- It grants a non-exclusive, non-transferable, royalty-free licence for the permitted purposes only and prohibits sublicensing.
- Individuals may use data for personal use; corporate entities/partnerships may use it for internal business use.
- Publications and reports based on the data may be disseminated to third parties.
- Derived products/services may be made accessible only if they do not substitute for UKCEH products, users receive no more rights than the licence grants, and no direct or indirect financial gain is sought unless a UKCEH value-added reseller agreement permits it.
- The data itself may not be made available on an internet site, sold, sublicensed, transferred or otherwise distributed to third parties.
- The licensee must keep the data and related information confidential and ensure all permitted users comply with restrictions.

These are not open commercial-reuse terms and do not grant a general corpus-distribution or model-training right. **HOLD** standard click-through records unless an exact, separately executed licence expressly covers the proposed ML use and downstream model rights. Do not assume that the right to publish reports based on the data extends to publishing the raw data or a trained model.

## Information products and commercial licensing

UKCEH says its information products are licensed flexibly for commercial, non-commercial and academic customers; they can be used internally and for developing/selling value-added products. Academic access may be available free of charge through EDINA Environment Digimap or directly from UKCEH. Access is requested through the product's own quote/licensing process.

Examples include Land Cover Maps, high-resolution habitat mapping, Land Cover Plus products, rainfall frequency grids, digital flood-risk maps, hydrological terrain models and river networks. These are information products, not automatically open environmental data. A product's free-to-view status or academic access does not establish OGL rights or AI/ML permission. Each product's exact licence, fees, permitted use, resale conditions, derivative-product rules and any third-party source data must be checked separately.

## Publications, journals and archive

UKCEH's Library and Archive Service holds more than 40,000 books, reports, theses and maps, as well as approximately 900 hardcopy journal titles. Its archive includes work from UKCEH and predecessor organisations. From 2006, staff publications have been entered into NORA with full-text access where possible.

This is a discovery/access route, not a blanket content licence:
- Peer-reviewed journal papers remain subject to publisher and article-level rights, including any open-access licence and third-party material exclusions.
- NORA full-text access does not itself establish CC BY/OGL or commercial ML rights; inspect the record and version-specific licence.
- Contract reports and reports not online may require a request; restricted/confidential reports are supplied only after written approval from the customer and/or nominated UKCEH author. No request or contact was made.
- Books, chapters, theses, maps, figures and historical predecessor-body material require item-level rights and territorial/copyright-term review.

UKCEH's research integrity statement says it follows UKRI and funder open-access policies and makes peer-reviewed papers available via publishers or post-prints in NORA where possible. Open access is not synonymous with a permissive commercial licence; verify the exact licence on the article or repository record.

## Candidate classes

| Class | Disposition | Gate |
|---|---|---|
| EIDC environmental-data record explicitly under OGL v3 | **CONDITIONAL — high-priority structured-data candidate** | Preserve metadata copyright notice, exact attribution, DOI/key publications, depositor and IPR ownership evidence; screen third-party/personal/sensitive data. |
| EIDC record under CC BY 4.0 | **CONDITIONAL by record** | Verify exact CC BY 4.0 grant, depositor authority, third-party components and metadata attribution. |
| EIDC standard click-through licence record | **HOLD** | Internal/personal-use limits, no data distribution, no sublicensing, no financial gain for derived products absent reseller agreement; require separate explicit ML/model rights. |
| UKCEH information products | **HOLD pending exact commercial licence** | Product-level licence/quote governs; academic fee-free access is not commercial or ML permission. |
| NORA / publisher open-access articles | **CONDITIONAL by exact article/version** | Verify publisher licence, author accepted manuscript status, embargo, article version, third-party figures and any CC BY/other rights. |
| UKCEH reports/books/chapters/theses and predecessor-body archive | **HOLD pending item-level rights** | Archive availability is not a licence; check copyright owner, publisher, funder and item-specific rights. |
| Restricted/confidential contract reports | **EXCLUDE absent written approval and compatible rights** | UKCEH states customer and/or nominated-author written approval is required for access. |
| Third-party, personal, confidential or sensitive data/material | **EXCLUDE/HOLD by component** | Respect data protection, contractual terms, depositor/partner rights and exact metadata exceptions. |

## Inventory and operational evidence

The Library and Archive describes holdings of more than 40,000 books, reports, theses and maps and about 900 hardcopy journal titles. NORA contains staff publications from 2006 onward where full text is available. These figures describe library/archive holdings, not a rights-cleared or fully digitised corpus.

EIDC is a data repository with dataset-level metadata, licences, DOIs and attribution requirements. The reviewed sources did not establish a complete machine-readable inventory of English full-text publications with rights status, a complete English-only text snapshot, a stable bulk publication-text export, or reliable corpus/token counts. EIDC data records are structured environmental data and should remain separate from prose unless a future project design explicitly approves a separate dataset track.

For any future approved pilot, preserve: EIDC DOI/record identifier; dataset title; depositor and PI/grant-holder employer; rights holder; exact licence and version; full metadata copyright statement; required attribution and citations; third-party source/contract terms; data type and schema; spatial/temporal coverage; update/version history; privacy/sensitivity assessment; and source lineage.

For publications, preserve DOI, title, author list, publisher, journal/book/report type, exact version (published version or accepted manuscript), copyright holder, open-access licence, embargo, funder/contract, third-party figure/table/photo credits, repository record, publication date and correction/supersession status.

## Recommendation

Retain UKCEH as a **CONDITIONAL source**:
- Prioritise EIDC records with explicit OGL v3 or CC BY 4.0 metadata, after confirming depositor rights, attribution and third-party/privacy exclusions. Keep these on a separate structured-data track.
- Hold standard click-through records because their internal-use, confidentiality, no-data-distribution and no-financial-gain restrictions are not open commercial corpus rights.
- Hold information products until exact commercial licence and AI/ML rights are established.
- Consider NORA publications only where the exact article/version carries a compatible open licence; do not infer rights from repository access.
- Exclude restricted/confidential reports absent the required written approval and compatible rights.

This audit is preliminary rights screening, not legal advice or final clearance. OGL or CC BY compatibility with model training, model weights/checkpoints and downstream distribution still requires qualified legal review.

## Official sources reviewed

- UKCEH — EIDC OGL v3 licence: https://eidc.ceh.ac.uk/licences/OGL
- UKCEH — EIDC standard click-through licence: https://eidc.ceh.ac.uk/licences/standard-click-through
- EIDC — deposit agreement and default licensing rules: https://eidc.ac.uk/deposit/agreement/plain
- UKCEH — Information products: https://www.ceh.ac.uk/data/information-products
- UKCEH — Data portal and services: https://www.ceh.ac.uk/data
- UKCEH — Library and Archive Service: https://www.ceh.ac.uk/cy/node/17090
- UKCEH — Research Integrity statement (open research and NORA): https://www.ceh.ac.uk/sites/default/files/2022-12/UKCEH-Research-Integrity-Statement-12-2022-2.pdf
- Example EIDC dataset-specific OGL resource: https://eidc.ceh.ac.uk/licences/OGL
- UKCEH — data licensing policy (historical CEH policy): https://www.ceh.ac.uk/sites/default/files/Centre%20for%20Ecology%20and%20Hydrology%20Data%20Licensing%20Policy.pdf

## Acquisition and processing status

No UKCEH account, EIDC login, dataset search/export/download, API call, publication/PDF/HTML download, sample, contact, permission request, licence acceptance, information-product quote, acquisition, processing, approval or split assignment occurred. No training, evaluation, model, tokenizer, application or infrastructure changes were made.
