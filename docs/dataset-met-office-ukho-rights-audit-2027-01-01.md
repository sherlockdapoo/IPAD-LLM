# UK Met Office and UK Hydrographic Office data rights audit

**Date:** 2027-01-01  
**Phase:** 3 — dataset rights and provenance discovery  
**Scope:** Met Office open, managed and Weather DataHub products; UK Hydrographic Office (UKHO) published and supplied material. Preliminary rights screening only; not legal advice or final item-level clearance.

## Executive disposition

| Source | Preliminary disposition | Reason |
|---|---|---|
| Met Office Open Data category | **CONDITIONAL** for exact datasets confirmed as OGL-covered | The Met Office explicitly distinguishes Open data licensed under OGL from Managed and Internal data. A dataset must be confirmed as Open; third-party background rights and item-level exclusions remain relevant. |
| Met Office Managed data | **HOLD pending exact licence and written confirmation** | Managed datasets can use standard terms, research licences or bespoke licences; some are free, some charged, and some historical observations are purpose-specific. Commercial reuse is not a blanket training grant. |
| Met Office Weather DataHub | **HOLD for model training pending express clarification** | The FAQ describes a perpetual, worldwide, non-exclusive, non-transferable licence to exploit products in an application and permits commercial use subject to terms. It does not explicitly settle training, model-weight creation, checkpoint distribution or dataset redistribution. |
| Met Office Internal data | **EXCLUDE** | Internal data are not distributed externally under the Open Data Policy. |
| UK Hydrographic Office (UKHO) material | **HOLD pending signed licence expressly covering the intended use** | UKHO requires an agreement signed by both parties before reproduction. Commercial licensing is available, but scope is purpose-specific and third-party custodian rights may be involved. |

No source or dataset is approved for acquisition or training by this audit.

## 118. Met Office data categories and Weather DataHub

**Official rights evidence.** The Met Office Open Data Policy (updated 20 November 2024) defines three categories:
- **Open:** data assessed against its Open Data criteria and made available under the Open Government Licence.
- **Managed:** externally available data under controlled access and terms, which may include Met Office Standard Terms and Conditions, Research Licences or bespoke licences. It may be free or charged. The policy gives UKCP09 climate projections, wholesale raw model data and historical observations as examples.
- **Internal:** data used in production processes and not distributed externally.

The policy explains that the Met Office uses third-party data in its operations and only releases data as Open where it owns the intellectual property or is licensed to provide it under OGL. The policy also says data outside the Open criteria may still be available for wider use under other terms or for a fee.

**Open category — CONDITIONAL.** Only an exact dataset positively identified as Open and provided under OGL should be screened as a candidate. Record the dataset's OGL notice, attribution, version and all exclusions. The category-level policy is not proof that every Met Office website page, chart, image, observation or linked data service is Open.

**Managed category — HOLD.** The exact licence controls. A research-only, private-use, public-body or commercial-use permission must not be conflated with permission to train a general-purpose language model, create weights/checkpoints, retain derived artefacts or redistribute source/derived material. Seek written clarification where the licence does not expressly cover those activities. Do not assume a free-of-charge dataset is openly licensed.

**Weather DataHub — HOLD for training pending express clarification.** The Met Office Weather DataHub FAQ describes a perpetual, worldwide, non-exclusive, non-transferable licence to download, use, copy, publish, distribute, transmit, adapt and exploit DataHub products for use in an application. It says commercial use is allowed subject to the licence terms and requires the attribution “Powered by Met Office data”. However, the FAQ's application-use grant does not expressly resolve whether the licence includes:
- ingestion into a machine-learning training corpus;
- use as training or fine-tuning input for a language model;
- creation and retention of model weights, checkpoints or embeddings;
- redistribution of raw or transformed data, or model artefacts that may encode the source;
- use outside the described application context.

Do not infer that the broad words “adapt” or “exploit” settle those questions. Obtain written confirmation from the Met Office for the exact product and intended workflow before considering acquisition. This audit did not subscribe to a plan, order a product, or incur any charge.

**Website content and automated access.** The general Met Office website terms say website content may be governed by different licences, including Registered Content and DataPoint Reserved Content, and exclude third-party content such as images and videos. The terms also restrict robots, spiders, page scraping and other automated copying except for APIs provided or expressly authorised by the Met Office. Do not scrape the general website as a substitute for using an authorised data service.

**Exclusions and controls:**
- Exclude Internal data.
- Do not assume OGL applies to Managed products, DataHub products, registered content, DataPoint reserved content or third-party material.
- For every candidate, retain the exact product ID, dataset name, category, licence version, order/plan terms, API terms, attribution, source URL, retrieval timestamp, version, geographic/temporal coverage and content hash.
- Preserve forecast issue time, valid time, model run, variable names, units, grid/coordinate metadata, station identifiers and quality flags where relevant.
- Weather observations and forecasts are time-sensitive; retain the exact issue/retrieval time and do not silently mix forecast vintages.
- Obtain explicit written clarification for model training, derivative model artefacts, retention and redistribution if not expressly addressed.
- Respect authorised API routes, plan quotas, usage limits and applicable service terms.

## 119. UK Hydrographic Office (UKHO)

**Official rights evidence.** UKHO's copyright licensing service states that a licence agreement signed by both the user and UKHO must be in place before reproducing UKHO material. It distinguishes commercial from non-commercial/low-value commercial purposes and supplies digital data to commercial users under commercial licence agreements. Its licensing team says it can issue commercial and non-commercial licences and may amend an existing agreement or develop a new agreement if existing templates do not cover the intended purpose.

UKHO material can contain third-party copyright owned by other hydrographic offices, port authorities and other custodian organisations. Some custodians authorise UKHO to grant licences on their behalf, but this does not establish that every third-party component is covered by every UKHO agreement. The UKHO datasets page lists the licensable data types and custodians.

**Disposition: HOLD pending signed licence expressly covering model training.** UKHO's willingness to license commercial reuse is not itself a grant. A signed agreement is required before reproduction, and the agreement must be checked for the exact dataset, purpose, territory, term, permitted transformations, sublicensing, derived artefacts, retention and redistribution. Ask UKHO to confirm explicitly whether training/fine-tuning a language model, retaining weights/checkpoints and distributing those artefacts are covered. For custodianship material, confirm that the relevant custodian rights are included. No licence application or contact was made.

**Exclusions and controls:**
- Do not copy or reproduce UKHO material before a fully signed agreement is in place.
- Do not assume non-commercial educational or low-value licences cover commercial development or model training.
- Identify whether each product includes third-party custodian data and obtain the necessary rights for every component.
- Keep UKHO material separate from OGL-only public-sector sources; do not label it OGL by virtue of Crown copyright.
- Preserve dataset/product identifiers, licence agreement version, signatures/effective date, custodian list, attribution, permitted purpose, territory, term, update rights and any supply restrictions.
- Do not infer permission to redistribute source data, derived datasets, weights, checkpoints or embeddings unless the signed agreement expressly permits it.
- Do not use navigational or safety-critical material as a basis for operational decisions; this project audit concerns rights, not validation or safety certification.

## Cross-source dataset engineering gates

For any candidate:
1. Verify the exact product and its licence category before acquisition.
2. Separate permission to access or use data in an application from permission to train or fine-tune a model.
3. Obtain written permission where training, derived weights/checkpoints, retention or redistribution are not explicit.
4. Preserve third-party rights and custodianship terms at component level.
5. Store licence evidence, product/version identifiers, attribution and retrieval timestamps in the provenance manifest.
6. Record dynamic forecast or observation vintages so data cannot be silently mixed across incompatible runs.
7. Do not acquire a dataset until its rights, privacy, quality and split-leakage gates are complete.

## Official sources reviewed

1. Met Office, [Open Data Policy](https://www.metoffice.gov.uk/policies/open-data-policy) — updated 20 November 2024; Open, Managed and Internal categories, OGL criteria and background rights.
2. Met Office, [Weather DataHub support FAQs](https://datahub.metoffice.gov.uk/support/faqs) — application licence, commercial-use FAQ and attribution.
3. Met Office, [Website Terms of Use](https://www.metoffice.gov.uk/policies/tandc) — registered/reserved/third-party content and automated scraping restrictions.
4. Met Office, [Legal policies and procedures](https://www.metoffice.gov.uk/policies/legal) — licence categories and free/chargeable arrangements.
5. UK Hydrographic Office, [Datasets and obtaining data](https://copyright.ukho.gov.uk/datasets.aspx) — signed agreement, commercial supply and custodian rights.
6. UK Hydrographic Office, [Copyright Licensing — About Us and FAQs](https://copyright.ukho.gov.uk/aboutus.aspx) — licence scope, ability to create/amend agreements and when reproduction may begin.
7. UK Government, [About UKHO services](https://www.gov.uk/government/organisations/uk-hydrographic-office/about/about-our-services) — UKHO data and product context.

## Research boundary

This addendum records public rights and licensing research only. No Met Office data, Weather DataHub product, historical observation, forecast, UKHO chart, hydrographic dataset, third-party custodian material or other data content was downloaded, copied, sampled, processed, approved or assigned to a dataset split. No subscription, paid order, licence application, permission request or contact was made. No model, tokenizer, training configuration, application code or infrastructure was changed.
