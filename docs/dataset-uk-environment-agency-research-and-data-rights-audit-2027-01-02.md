# UK Environment Agency research publications and environmental data rights audit — 2027-01-02

## Disposition

**CONDITIONAL — exact Environment Agency research publications and GOV.UK text carrying an item-specific OGL v3.0 notice. Dataset records are CONDITIONAL only where their own metadata explicitly grants OGL or another approved commercial-capable licence. Environment Agency Conditional Licence datasets are HOLD pending a clear determination that persistent corpus retention and model-training use are permitted for the required duration. Documents marked “all rights reserved” or requiring prior permission are EXCLUDED absent a separate grant.**

This is a preliminary source screen, not legal advice or a final rights determination. No source is approved for acquisition or training.

## Research programme and publication discovery

The Environment Agency's research page describes a substantial applied-science programme spanning:
- environment and human health;
- ecosystem protection and nature recovery;
- net zero and circular economy;
- climate adaptation and resilience;
- chemical hazards and UK REACH;
- flood and coastal erosion risk management (FCERM), including a multi-partner programme with Defra, the Environment Agency, Welsh Government and Natural Resources Wales.

The research page points to a Chief Scientist's Group research collection and FCERM research outputs. The Environment Agency publication scheme separately links research, a publications catalogue and the Defra Data Services Platform. These are useful discovery routes, but they combine different content classes and contributors; a collection or publisher name does not establish one licence for every item.

## Item-specific OGL evidence and counterexamples

The GOV.UK research and publication-scheme pages carry the standard GOV.UK OGL v3.0 footer, subject to “except where otherwise stated”. A reviewed Environment Agency Annual Report 2020–21 expressly states Crown copyright and OGL v3.0, except where otherwise stated, and requires separate permission for identified third-party copyright material.

However, an Environment Agency climate adaptation report, “Living better with a changing climate” (2021), states “All rights reserved” and that it may be reproduced only with prior Environment Agency permission. This is a direct counterexample to assuming that every EA research report or PDF is OGL. The exact report copyright page and component credits must control.

Therefore:
- exact GOV.UK research-page prose and exact EA reports with a clear OGL v3.0 notice are **CONDITIONAL**;
- reports with prior-permission or “all rights reserved” notices are **EXCLUDED/HOLD** absent a separate grant;
- commissioned research, university/consultant contributions, joint programmes, figures, maps, photographs, datasets and quoted third-party material require item-level rights-chain checks;
- the general publication scheme and free access do not grant reuse rights beyond the applicable item licence.

## Environment Agency environmental data licensing

The Defra Data Services Platform FAQ, created 17 December 2026, distinguishes two important licensing paths:
- OGL for many low-risk datasets, with broad commercial reuse subject to OGL terms and attribution;
- the Environment Agency Conditional Licence where rights held by others, personal data, commercially confidential information, national security or other risks require additional conditions.

The FAQ says dataset metadata and supporting information control. It also explains that the Conditional Licence's one-year permitted-use period begins at download, and that the period is intended to encourage currency because affected datasets contain personal information. Users are told to keep data current and use an API where available.

An inspected example dataset record using the Environment Agency Conditional Licence includes special conditions restricting use to internal or personal purposes, limiting sublicensing and stating a one-year period. Another public dataset record (2024 Waste Data Interrogator) also uses the Conditional Licence and contains commercially confidential site information, with operator details withheld where confidentiality is accepted.

The 17 December 2026 FAQ clarifies that wording about personal/internal use does not by itself rule out other uses; the complete licence, conditions, warnings and supporting information must be read. That clarification does not remove the one-year term, personal-data context, record-specific conditions or uncertainty about retaining a static training corpus and model-derived artefacts after the licence period.

For IPAD LLM:
- exact dataset records marked OGL may be considered conditionally after privacy, third-party rights, provenance and quality checks;
- Conditional Licence datasets are **HOLD** until legal review confirms that acquisition, persistent storage, preprocessing, model training and retention of derived artefacts are all permitted for the required duration;
- do not infer that a licence allowing some commercial use automatically permits perpetual corpus retention or redistribution;
- personal data remains excluded from OGL and requires separate lawful basis and safeguards; this project does not seek protected or identifiable environmental records;
- datasets with confidential business/site information, restricted locations or third-party rights are excluded unless the exact record demonstrates an appropriate approved basis.

No Conditional Licence was accepted, and no dataset/API was accessed or downloaded.

## Provenance, temporal validity and technical quality

Environment Agency data may change over time. Where a dataset is eligible, preserve exact record identifier, provider, licence and version, attribution, download/publication date, update frequency, schema, geography, measurement units, data cut-off, privacy/confidentiality caveats, and source lineage. Do not overwrite older releases; represent revisions explicitly.

For scientific and technical reports, preserve report identifier, title, authors/institutions, funder, publication date, version, exact copyright statement, third-party credits, methodology, uncertainty, geographic coverage, data period, corrections and supersession. Distinguish measurements, model outputs, scenario assumptions, regulatory guidance and recommendations. Deduplicate across Chief Scientist's Group, FCERM, GOV.UK and partner repositories. Check PDF extraction, tables, equations, references and appendices separately.

## Corpus route and unresolved evidence

- Research discovery: Environment Agency research page, Chief Scientist's Group collection and FCERM research outputs.
- Publication discovery: Environment Agency publication scheme and publications catalogue.
- Environmental data discovery: Defra Data Services Platform, with licence and supporting-information review at the individual record.
- The reviewed sources do not establish a complete rights-tagged full-text research inventory, stable bulk report export, complete dataset inventory, immutable corpus snapshot, total licensed item count or token count.
- The EA Conditional Licence's interaction with long-term model-training corpus retention and derived artefact retention remains unresolved for this project.

## Decision and next gates

**CONDITIONAL candidate** for exact OGL v3.0 research reports and GOV.UK text. **HOLD** Conditional Licence datasets pending explicit legal assessment of duration and downstream model-training rights. Exclude prior-permission/all-rights-reserved reports and third-party content without clearance.

Before any future acquisition approval:
1. Create an exact manifest of report records and dataset records, with immutable identifiers and versions.
2. Capture each report's own copyright page and each dataset's full licence, metadata, conditions and update policy.
3. Confirm rights-holder authority and exclude prior-permission, confidential, personal, third-party and restricted components.
4. Resolve whether any Conditional Licence record permits persistent corpus retention, training, derived artefact retention and model distribution beyond its one-year term; otherwise exclude it.
5. Preserve provenance, dates, units, methods, uncertainty, corrections and source hashes.
6. Obtain separate user approval before any downloads, acquisition, processing or split assignment.

## Actions not taken

No account creation, API call, catalogue search/export, dataset query, file download, sample, email, provider contact, permission request, licence acceptance, contract, payment, acquisition, processing, tokenisation, source approval or split assignment occurred. No Conditional Licence was accepted and no personal/confidential dataset was accessed. No model, tokenizer, training, evaluation, application or infrastructure changes occurred.

## Official sources reviewed

- Environment Agency, [Research at the Environment Agency](https://www.gov.uk/government/organisations/environment-agency/about/research).
- Environment Agency, [Publication scheme](https://www.gov.uk/government/organisations/environment-agency/about/publication-scheme).
- Defra Data Services Platform, [Reusing Environment Agency data: licences and permissions](https://environment.data.gov.uk/support/faqs/275874594/2106753025), created 17 December 2026.
- Defra Data Services Platform, [Overview of Licences](https://environment.data.gov.uk/support/faqs/275874594/275874729), updated 4 November 2024.
- Environment Agency, [Environment Agency Annual Report and Accounts 2020–21](https://assets.publishing.service.gov.uk/media/619f817ed3bf7f055d72d5ef/EA_Annual_Report_2020.21.pdf), OGL v3.0 notice.
- Environment Agency, [Living better with a changing climate](https://assets.publishing.service.gov.uk/government/uploads/system/uploads/attachment_data/file/1025955/environment-agency-climate-change-adaptation-report.pdf), 2021, prior-permission notice.
- Defra Data Services Platform, [Environment Agency Conditional Licence example record](https://dsp.environment.data.gov.uk/dataset/2daf3d6c-4840-4411-972f-cdef29ca5fa8).
- The National Archives, [Open Government Licence](https://www.nationalarchives.gov.uk/information-management/re-using-public-sector-information/uk-government-licensing-framework/open-government-licence/).
