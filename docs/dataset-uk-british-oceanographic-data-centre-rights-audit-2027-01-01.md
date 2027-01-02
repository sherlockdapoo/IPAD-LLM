# UK British Oceanographic Data Centre (BODC) marine data rights audit — 2027-01-01

## Scope and disposition

**CONDITIONAL — high-priority marine-science structured-data source, but only for exact BODC records explicitly marked Open Data under OGL. HOLD or EXCLUDE all records with custom, commercial, academic-only, audiovisual, third-party or unclear terms.** BODC is the NERC-designated national data centre for oceanographic measurements and archives material from NERC-funded and other research. Its holdings include both BODC/NERC-owned material and data whose ownership remains with originating contributors. The repository is not a single uniformly licensed corpus.

BODC's current Data Deposit Conditions say depositors must own the data or have authority to deposit it; deposit grants BODC a non-exclusive, perpetual licence to use and disseminate the data for all uses/reuses, potentially including commercial use. BODC prefers Open Data with no access/use constraints, made publicly available under an appropriate OGL statement. This explains how future deposits may become open; it does not prove that every legacy holding has been cleared or that BODC owns every dataset.

## Exact OGL records: conditional route

BODC's deposit policy says data designated Open Data are publicly accessible with an appropriate OGL statement. A separate BODC OGL page describes a worldwide, royalty-free, perpetual, non-exclusive licence. BODC also hosts specialised catalogues where individual records may state that data are supplied under OGL. For example, the UK Glider/Autosub deployment catalogue states that its data are provided under the UK OGL and gives a recommended acknowledgement to data originators, BODC/NOC and the funding body.

Disposition: **CONDITIONAL** only where the exact dataset or deployment record carries a clear OGL notice and the rights chain is supported. Preserve the record-specific OGL version/URL, provider/originator, funder, DOI, attribution, dataset version, metadata and any third-party source restrictions. Do not use a repository-level OGL page or a catalogue-wide description as proof that an individual dataset is open.

## Restricted and commercial data licences

BODC's Data Licence Agreement states that data are made available under licence; unrestricted academic use may be free unless otherwise stipulated, but commercial use may require additional permission from the data source and may incur a charge. Ownership remains with NERC or the originating source. Users must not provide data or products to third parties without prior BODC consent, and outputs must acknowledge the source. Some uses may require co-authorship or other negotiated conditions.

BODC's FAQ says commercial restrictions and charges are governed by the commercial data licence agreement. Charges currently apply to commercial use of wave/current-meter data, tide-gauge data less than three months old and some CD-ROM products. BODC's data copyright page says certain licensed data cannot be copied/adapted, passed to third parties or made available on the internet; GIS/database transcription may require specific permission. Value-added or tradeable products may incur royalties.

These terms are not an open commercial training grant. **HOLD/EXCLUDE** datasets whose record or licence requires individual application, commercial permission/fee, no third-party redistribution, no adaptation, or no internet use. Do not infer permission to create model weights or downstream model distributions from an academic research licence.

## Audiovisual and third-party content

BODC's Data Deposit Conditions state that audiovisual data must be restricted to academic access under fair dealing unless the funder data policy addresses the rights or the copyright owner gives written agreement to waive the copyright. This category is **EXCLUDED** from the commercial-capable corpus absent that explicit waiver and compatible public licence.

BODC's copyright notice states that copyright in materials derived from NERC-funded work is vested in NERC, while non-NERC material may belong to NERC or the data contributors. BODC can give or seek permission on behalf of NERC and contributors, but a BODC licence does not necessarily clear third-party material beyond its stated scope. Source data can originate from academic and commercial bodies, monitoring stations, cruises, research projects and international programmes.

Where third-party data are included, preserve the originating provider's licence and acknowledgement. A BODC OGL statement should be relied on only for the information expressly covered by that statement. Exclude or separately hold third-party content, audiovisual material, proprietary imagery, commercial wave/current-meter data and other inputs whose terms do not permit the proposed reuse.

## Data discovery, DOIs and provenance

BODC provides a Published Data Library with DOI publication and DataCite metadata. It also provides self-service discovery for data series including CTD profiles, currents, gliders, samples and wave data. Some online access may require a BODC web-user registration; the database page says user information can be used to inform progress of requests and form part of data licence agreements. This audit did not register, request access or retrieve data.

BODC describes its role as collecting data from multiple sources, archiving original files, processing to standard formats, quality-controlling and calibrating where appropriate, integrating data into relational databases, documenting originators and processing, and redistributing data. It warns that data quality and fitness vary and that users must assess interpretation. For any future approved pilot, preserve the original source, collection project, station/platform/cruise, time/position, instrument, units, quality flags, processing history, BODC version, DOI and citation requirements.

## Candidate classes

| Class | Disposition | Gate |
|---|---|---|
| Exact BODC record explicitly marked Open Data under OGL | **CONDITIONAL — high-priority structured-data candidate** | Verify item-level OGL, rights-holder/depositor authority, provider, DOI, attribution and third-party components. |
| UK Glider/Autosub deployment catalogue data explicitly OGL | **CONDITIONAL by record** | Preserve project/funder/originator acknowledgement and exact OGL scope. |
| Dataset under BODC Data Licence Agreement with academic-only/free academic use | **EXCLUDE under current project policy** | Academic access does not grant commercial training, redistribution or model rights. |
| Dataset requiring commercial permission, fee or royalty | **HOLD/EXCLUDE** | No permission, quote, payment or contract authorised; separate compatible grant required. |
| Commercial wave/current-meter data and recent tide-gauge data under paid restrictions | **HOLD/EXCLUDE** | FAQ identifies commercial charges; exact commercial licence required. |
| Audiovisual data | **EXCLUDE** | Academic fair-dealing access only unless funder policy or rights-holder waiver expressly clears it. |
| Third-party, contributor-owned or mixed-source data without explicit OGL authority | **HOLD/EXCLUDE by component** | Originator rights and attribution control; repository custody is not ownership. |
| BODC-derived maps/graphics/GIS transcriptions and value-added products under restrictive licence | **EXCLUDE absent specific permission** | Copyright notice says copying/adaptation/GIS transcription may require permission and royalties may apply. |

## Inventory and operational evidence

BODC provides several holdings inventories, data series catalogues, a Published Data Library and data discovery interfaces. The reviewed pages do not establish a current count of all records with item-level OGL, a complete English narrative-text inventory, a bulk text export, corpus size or token count. BODC's FAQ notes that not all holdings are currently accessible online. This is principally a structured marine-observation repository, not a ready-made long-form prose corpus.

For a future approved pilot, capture dataset ID/DOI, title, abstract, data originator, funder, owner, deposit authority, exact licence and version, OGL statement, all acknowledgements, third-party source terms, format/schema, units, station/cruise/platform, timestamps, coordinates/resolution, quality flags, processing and calibration history, version/supersession, embargo/access status and audiovisual/privacy review.

## Recommendation

Retain BODC as a **CONDITIONAL high-priority structured-data source**:
1. Consider only exact records explicitly published as Open Data under OGL, with rights-holder authority and all originator/funder attribution captured.
2. Keep academic-only, commercial-licence, fee/royalty, no-redistribution and no-internet records outside the corpus.
3. Exclude audiovisual data unless a compatible open grant/waiver is explicitly evidenced.
4. Preserve the provenance and quality-control history; do not treat BODC's repository custody or its licence to disseminate as ownership of the underlying data.
5. Do not infer training/weights rights from academic access, public discovery, or the presence of a BODC licence agreement.

This audit is preliminary rights screening, not legal advice or final clearance. OGL compatibility with model training, model weights/checkpoints and downstream distribution still requires qualified legal review.

## Official sources reviewed

- BODC — Data Deposit Conditions: https://www.bodc.ac.uk/submit_data/submission_guidelines/deposit_conditions/
- BODC — Copyright: https://www.bodc.ac.uk/resources/help_and_hints/using_this_web_site/copyright/
- BODC — Data Licence: https://www.bodc.ac.uk/data/documents/nodb/599336/
- BODC — Data Licence Agreement: https://www.bodc.ac.uk/data/documents/nodb/267795/
- BODC — Open Government Licence: https://www.bodc.ac.uk/data/documents/nodb/281361/
- BODC — FAQ, including commercial restrictions: https://www.bodc.ac.uk/resources/help_and_hints/faq/
- BODC — Data citation and DOIs: https://www.bodc.ac.uk/submit_data/data_citations/
- BODC — BODC database and self-service access: https://www.bodc.ac.uk/data/bodc_database/
- BODC — UK Glider/Autosub catalogue (OGL notice): https://platforms.bodc.ac.uk/
- BODC — NOC data delivery: https://www.bodc.ac.uk/projects/partners/research_centres/nocl/data_delivery/

## Acquisition and processing status

No BODC account, registration, data search, dataset request, API call, data download, sample, licence application, commercial quote, contact, permission request, licence acceptance, acquisition, processing, approval or split assignment occurred. No training, evaluation, model, tokenizer, application or infrastructure changes were made.