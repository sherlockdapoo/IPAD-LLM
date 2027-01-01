# UK Cefas publications and marine-science data rights audit — 2027-01-01

## Scope and disposition

**CONDITIONAL — high-priority UK marine and freshwater science source, with two distinct tracks: (1) exact publication-level OGL reports and (2) individually verified Cefas Data Portal records under OGL v3.0.** Do not treat the Cefas publication catalogue, all scientific papers, WaveNet, or every historical dataset as one uniform corpus. Cefas is a Defra executive agency and its current policy and data hub provide strong evidence of an OGL-by-default approach for published science data, but both publication and dataset exceptions are material.

## Publications: mixed rights by item and version

Cefas's publications page says it produces reports and other publications for government, public/private organisations and NGOs; research appears in a range of media, including scientific journals; and statutory reports are published through GOV.UK. Its search catalogue includes reports and scientific papers. Catalogue presence is not a licence grant.

Reviewed publication examples demonstrate materially different terms:
- Cefas report template examples from 2021, 2023 and 2024 state that the information is licensed under OGL v3.0.
- Cefas's 2022–23 Annual Report and Accounts carries an OGL v3.0 notice except where otherwise stated and requires separate permission for identified third-party copyright.
- The 2018 *PREMIAM – Pollution Response in Emergencies – Marine Impact Assessment and Monitoring: Post-incident monitoring guidelines* is Crown copyright but expressly permits reuse only for research for non-commercial purposes, private study or internal circulation. It requires accurate/non-misleading reuse, Crown copyright and title acknowledgement, and separate third-party permission. It is **not** a commercial-capable corpus candidate under the current project policy.
- The 2013 Cefas Science Series technical report example likewise limits reuse to non-commercial research, private study or internal circulation and directs other uses to a separate Click-Use licence.

Therefore:
- **CONDITIONAL:** exact reports/statutory publications whose own copyright page expressly grants OGL v3.0 and identifies the rights holder.
- **EXCLUDE under current project policy:** items carrying a non-commercial/private-study/internal-use-only grant unless a separate compatible commercial-capable permission is independently evidenced.
- **HOLD:** peer-reviewed journal papers, publisher-hosted material, commissioned reports and collaborative works until publisher/contractor/co-author and third-party component rights are verified.
- Exclude logos and separately credited images, maps, figures, tables, photographs, source datasets and quoted third-party text unless their own rights are cleared.

The 2026 Science Data Management Policy applies to Cefas staff, contractors and collaborators and explicitly addresses third-party data, but it is an internal data-governance policy, not a blanket publication licence. It promotes publicly funded data availability and Q-FAIR practices; it does not override item-level copyright or publisher terms.

## Cefas Data Portal and Data Hub: OGL-by-default with metadata exceptions

Cefas's Data Archive Centre page states that the Cefas Data Portal is the core location for published data and metadata records and that all data available from the Portal are openly available under OGL and accessible through download and API links.

The Data Hub terms are more precise: Data Hub data/information are made available under OGL v3.0 **unless specifically stated otherwise in the metadata**. The licence is worldwide, royalty-free, perpetual and non-exclusive and permits copying, distribution, adaptation and commercial/non-commercial exploitation. It specifies a detailed Crown/Cefas attribution statement. The licence excludes personal data, material not accessed by publication or authorised information disclosure, public-sector logos/crests/Royal Arms (subject to the stated integral-document exception), third-party rights the provider cannot license, and other IP such as patents, trademarks and design rights.

The October 2026 Science Data Management Policy (CPP011 v4.3) states that data should be made openly available under OGL by default unless an exception and reason to withhold is reviewed through an auditable process. It identifies sensitive, personal, commercial and licensed data as examples requiring different handling. It also requires third-party data lineage and documentation, dataset ownership, quality control, unique identifiers, clear metadata/licence conditions, machine-readable formats, and secure handling of sensitive data. This policy strengthens the case for metadata-driven screening, not blanket ingestion.

The Cefas DOI page lists individual datasets and licences. Preserve DOI, holding/recordset IDs, exact metadata version, provider and licence/attribution. The API documentation describes holdings and recordsets, paginated access and CSV export, but this audit did not call any API or retrieve data.

## WaveNet and other specialist portals: mixed third-party conditions

WaveNet explicitly warns that its displayed data come from public and private sources and are divided into three reuse classes:
1. Fully downloadable data under OGL.
2. Downloadable only for non-commercial government and academic use.
3. Not downloadable; visualisation-only, with no download by any means.

It identifies the rights holder and restrictions on each location's Advanced Information tab or the visualisation/download refinement interface. It also notes that the European 6 km wave model displayed is provided by the Met Office. Thus, WaveNet is **not** one blanket OGL dataset: only exact records in the OGL class may be considered; non-commercial and visualisation-only classes are excluded from the proposed commercial-capable corpus. Third-party data need their own licence and attribution.

Cefas's wider data catalogue includes specialist holdings such as FishDAC, fish stomach records, fisheries survey data, harmful algal bloom surveillance, pollution, pathogens and genomics. The broad OGL statement does not remove the need to check metadata exceptions, personal/sensitive data, commercial confidentiality, vessel/fisheries disclosure risks, third-party rights, and any dataset-specific restrictions.

## Candidate classes

| Class | Disposition | Gate |
|---|---|---|
| Cefas statutory/technical reports with exact OGL v3.0 notice | **CONDITIONAL** | Verify publication copyright page, version/date, rights holder, attribution and third-party exclusions. |
| Cefas reports limited to non-commercial research/private study/internal circulation | **EXCLUDE under current project policy** | A separate compatible grant would be needed for commercial-capable training. |
| Peer-reviewed journal articles and publisher outputs | **HOLD** | Exact publisher/author licence and third-party rights required; catalogue presence is insufficient. |
| Collaborative/commissioned reports | **CONDITIONAL or HOLD by exact document** | Preserve the explicit final-publication grant where present, but screen co-authors, contractors, partner data, figures and annexes. |
| Cefas Data Portal records explicitly OGL v3.0 | **CONDITIONAL — high-priority structured-data track** | Metadata must not state otherwise; preserve DOI/holding/recordset ID, version, attribution, lineage and quality/privacy screening. |
| Data Hub records with metadata-specific licence/exceptions | **HOLD/EXCLUDE by record** | Respect the exact record licence; personal data and third-party rights are excluded from OGL. |
| WaveNet OGL-class records | **CONDITIONAL — separate structured-data track** | Confirm exact OGL class and rights holder at each location/record. |
| WaveNet non-commercial-only records | **EXCLUDE under current project policy** | Limited to non-commercial government/academic use. |
| WaveNet visualisation-only records | **EXCLUDE** | Explicitly not available for download. |
| Logos, third-party images/maps/figures, source datasets and externally owned material | **EXCLUDE/HOLD by component** | Separate permission/licence and provenance required. |

## Inventory and operational evidence

The publications catalogue exposes search and a recent-first publications list, but the reviewed pages do not establish a complete rights-tagged machine-readable inventory, a complete English-only publication snapshot, a stable bulk text export, or reliable document/token counts. Cefas Data Portal provides data discovery, APIs and downloads for published records, but the portal is primarily a structured-data repository and is not evidence of a bulk narrative corpus.

For a future approved pilot, preserve publication ID/title, authors/editors, rights holder, publisher, publication type, version/date, exact copyright notice, licence version, attribution, third-party credits, report origin/commissioner, partner roles, annexes and appendices, language, correction/supersession status, and privacy review.

For Data Portal records, preserve DOI, holding ID, recordset ID, exact metadata snapshot and retrieval date, dataset title, publisher/owner, OGL or other licence, required attribution, schema/format, source lineage, temporal/spatial coverage, quality flags, update cadence, personal/commercial/sensitive-data screening, and third-party rights. Retain WaveNet's explicit class and rights-holder fields.

## Recommendation

Retain Cefas as a **CONDITIONAL high-priority candidate**:
- For prose, include only individually verified OGL v3.0 statutory/technical publications. Exclude historical non-commercial-only reports and hold journal/collaborative outputs until rights are clear.
- For structured science data, the Cefas Data Portal is a strong OGL-by-default candidate, but every metadata record must be checked for exceptions, third-party ownership, privacy, sensitivity and lineage.
- Keep WaveNet segregated by its three explicit licensing classes; only OGL-class records may be considered.
- Do not infer commercial-training rights from the internal data policy or a portal's public availability. Qualified legal review is still required for model training, weights/checkpoints and downstream distribution.

This audit is preliminary rights screening, not legal advice or final clearance.

## Official sources reviewed

- Cefas — Publications: https://www.cefas.co.uk/data-and-publications/publications/
- Cefas — Data Archive Centre: https://www.cefas.co.uk/data-and-publications/cefas-data-archive-centre/
- Cefas — Data Hub Terms and Conditions: https://www.cefas.co.uk/data-and-publications/cefas-data-hub-terms-and-conditions/
- Cefas — Data Hub APIs & WMS: https://www.cefas.co.uk/data-and-publications/cefas-data-hub-apis/
- Cefas — Digital Object Identifiers: https://www.cefas.co.uk/data-and-publications/dois/
- Cefas — WaveNet Data Policy: https://www.cefas.co.uk/data-and-publications/wavenet/data-policy/
- Cefas — Science Data Management Policy CPP011 v4.3, October 2026: https://www.cefas.co.uk/media/wumgbpfr/cpp011-science-data-management-policy-2026-final.pdf
- Example OGL Cefas publications (2021, 2023, 2024): https://www.cefas.co.uk/media/4nxk5h1u/c7710-fss-2020-summary-report-final-v1-150721-to-fss.pdf; https://www.cefas.co.uk/media/r52msm1i/c7710-fss-2022-summary-report-final-v1-24-03-23.pdf; https://www.cefas.co.uk/media/aren4lty/issue-1-fao-vibrio-protocol-final.pdf
- Example non-commercial-only Cefas publication (PREMIAM, 2018): https://www.cefas.co.uk/media/frwmhths/ccs0118760460-1_prem_2nd_ed_web.pdf
- Example non-commercial-only Cefas Science Series report (2013): https://www.cefas.co.uk/publications/techrep/sciencetechnicalreportno152.pdf

## Acquisition and processing status

No Cefas account, API call, portal search/export, data download, publication/PDF/HTML download, sample, contact, permission request, licence acceptance, acquisition, processing, approval or split assignment occurred. No training, evaluation, model, tokenizer, application or infrastructure changes were made.
