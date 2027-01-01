# UK NERC Environmental Data Service (EDS) and NERC environmental data rights audit — 2027-01-01

## Scope and disposition

**CONDITIONAL — high-priority umbrella discovery route for environmental science data, but only for exact records whose metadata and data-centre terms confirm OGL v3.0 or another compatible commercial-capable licence.** The NERC Environmental Data Service (EDS) is a network of specialist data centres and an integrated NERC Data Catalogue Service. Its holdings span atmosphere/climate, Earth observation, geoscience, marine, polar/cryosphere, solar/space physics, terrestrial and freshwater science. The EDS includes third-party deposits and materials supplied under statute, and individual data centres retain domain-specific licensing and access rules.

NERC's reuse FAQ says NERC datasets are published under OGL v3.0 by default, permitting commercial and non-commercial reuse with attribution, unless the dataset metadata Use Constraints specify another licence. This is a strong default for exact NERC OGL records, but it is not a blanket licence for every EDS holding, every partner dataset, every information product or every file associated with a dataset.

## NERC Data Policy: openness, timing and restrictions

NERC's current policy page says NERC-funded scientists must make environmental data openly available within two years of collection and deposit it in a NERC data centre for long-term preservation. The policy aims for environmental data to be available for anybody to use without restrictions. NERC's licensing and charging policy says environmental data are generally free of charge, with special cases involving third-party data; information products may carry charges.

The underlying NERC Data Policy recognises that third-party data can carry access/licence conditions, that restrictions may be supported by Environmental Information Regulations exceptions, and that data may be subject to a limited period of exclusive use to protect the research process. The policy's two-year sharing expectation and public-access presumption do not override third-party copyright, contractual restrictions, embargoes, EIR exceptions, personal-data protections or item-level Use Constraints.

## OGL v3.0 default and metadata exception

The EDS Data Re-use FAQs state that NERC datasets are published under OGL v3.0. OGL permits copying, publishing, distributing, transmitting, adapting and commercial/non-commercial exploitation, subject to source acknowledgement and any provider-specified attribution. The FAQ says where a dataset is under a different licence, that licence is specified in the dataset metadata field named Use Constraints. The FAQ was last updated 8 December 2021, so treat it as the published default guidance but verify current record-level metadata and the applicable data-centre licence.

The NERC-supplied OGL form includes a specific attribution statement: **“Contains data supplied by the Natural Environment Research Council.”** Dataset providers may require additional source/originator acknowledgements. Preserve the exact metadata attribution, data-centre citation, DOI, provider and funding acknowledgements. Do not replace the source attribution with BODC/EDS/NERC alone where the originating provider must also be credited.

Disposition: **CONDITIONAL** for exact dataset records whose Use Constraints explicitly specify OGL v3.0 (or another compatible commercial-capable licence), with clear owner/depositor authority and all upstream components covered. **HOLD** if Use Constraints are absent, custom, ambiguous or inconsistent with the OGL default FAQ. **EXCLUDE** if the record is restricted to academic/non-commercial use, has no redistribution, or requires a commercial agreement/fee not obtained.

## Environmental data versus information products

NERC EDS guidance distinguishes environmental data from information products. Environmental data are individual records obtained by measurement, observation or modelling of the natural world and human impacts, including calibration and quality control; examples include climate model outputs, instrument time series, CTD casts, groundwater chemistry and species observations. Information products add significant intellectual or commercial value through interpretation or combination, such as tidal predictions or land-cover maps, and are not covered by the NERC Data Policy in the same way.

The distinction matters: a public OGL environmental dataset does not automatically license a derived commercial product, software, model, map, or curated information product that incorporates third-party material. NERC says information products may be charged and are often available free only for non-commercial teaching/research. Review the exact product terms, rights holder and any upstream licences before considering these as corpus sources.

## Third-party data, restrictions and data-centre variation

The EDS says some data centres hold third-party data and physical specimens/materials supplied by others, sometimes under statute. NERC's data policy and licensing guidance recognise that third-party licence conditions may prevent free supply or impose charges. The EDS catalogue's Use Constraints field is the record-level signal for exceptions to the OGL default.

The five specialist data-centre domains identified by EDS are:
- British Oceanographic Data Centre (marine);
- Centre for Environmental Data Analysis (atmosphere, Earth observation, solar and space physics);
- Environmental Information Data Centre (terrestrial and freshwater);
- National Geoscience Data Centre (geoscience);
- UK Polar Data Centre (polar and cryosphere).

These repositories have their own operational licensing and deposit terms. BODC, BGS/NGDC and UKCEH/EIDC have separate audits in this project; this umbrella review does not supersede those findings. A repository-level OGL default should never override a more specific record licence, depositor restriction, third-party source condition or domain-specific rule.

## UKRI Research Data Policy transition

UKRI published a new UKRI Research Data Policy on 14 October 2026. The policy applies to in-scope funding opportunities launched on or after **1 April 2027**; it does not replace the rules for earlier opportunities and existing awards before that effective cohort. As of this audit date (1 January 2027), the new policy is published but not yet in effect for its stated scope.

The new policy's objective is to make UKRI-funded research data as open as possible and as closed as necessary, with FAIR metadata, persistent identifiers, clear accessible usage licences and ethical/legal restrictions. It encourages machine-actionable licences such as CC0 and CC BY, while more restrictive licences should be justified. It also recognises that data identifying protected-species locations or presenting dual-use concerns may need restricted access. These forward-looking requirements do not change the licence on existing NERC records and do not grant reuse rights to IPAD LLM.

## Privacy, ecological sensitivity, and research ethics

UKRI's new policy expressly recognises that ethical restrictions can apply to data identifying protected-species locations and to research with dual-use potential. EDS records may also include data about people, volunteer observers, research participants, vessels, infrastructure or commercial operators. NERC/EDS publication and reuse must be consistent with applicable law, ethical approvals, data-provider restrictions and the exact record licence.

For any future approved candidate, screen for personal data, sensitive species/habitat/geological locations, confidential or commercially sensitive source information, third-party data, restrictions in the Use Constraints field, embargo status and any special access agreements. Preserve only the released version and its licence; do not reconstruct suppressed detail or infer permissions from the catalogue.

## Candidate classes

| Class | Disposition | Gate |
|---|---|---|
| Exact EDS dataset with Use Constraints explicitly stating OGL v3.0 | **CONDITIONAL — high-priority structured-data candidate** | Verify data ownership/depositor authority, provider attribution, DOI, metadata and all third-party components. |
| Exact EDS dataset with another compatible commercial-capable licence | **CONDITIONAL by record** | Verify full licence, version, attribution, authority and any conditions. |
| Dataset relying only on the generic OGL-default FAQ, with missing/ambiguous Use Constraints | **HOLD** | Confirm exact record metadata and current data-centre terms before acquisition. |
| Third-party dataset or data with special statutory/provider terms | **HOLD/EXCLUDE by record** | Exact originator licence and any fee, embargo, redistribution or commercial conditions control. |
| Academic-only/non-commercial/no-redistribution records | **EXCLUDE under current project policy** | Not compatible with commercial-capable corpus or model distribution. |
| NERC information products, derived maps, tidal predictions and value-added products | **HOLD** | Not automatically covered by NERC environmental data policy; product-specific terms and fees apply. |
| Data under embargo or exclusive-use period | **HOLD until released under compatible terms** | Preserve embargo end date and public-release version. |
| Personal, protected-species, dual-use or confidential records | **EXCLUDE/HOLD by component** | Legal/ethical restrictions and exact record terms control. |

## Inventory and operational evidence

The EDS integrated NERC Data Catalogue Service provides discovery across the five specialist data centres. The EDS describes its holdings as vast and says some centres also hold physical specimens and third-party materials. No current count of all records explicitly marked OGL, complete English narrative-text inventory, stable bulk text export, corpus size or token count was established in this review. The catalogue is a discovery route; the data-centre record and Use Constraints remain authoritative.

For a future approved pilot, preserve EDS catalogue ID, data-centre ID, dataset DOI, title/abstract, creator/originator, rights holder, funder, depositor authority, Use Constraints, exact licence/version/URL, attribution, metadata snapshot, format/schema/units, collection methods, instrument/software, quality-control history, processing, time/space coverage, embargo, version/supersession, third-party inputs, sensitivity and access conditions.

## Recommendation

Retain NERC EDS as a **CONDITIONAL high-priority discovery source**, not a blanket approved corpus:
1. Search only after an authorised acquisition task; use the integrated catalogue to identify exact candidate records, not as evidence of rights clearance.
2. Require the dataset's Use Constraints to explicitly identify OGL v3.0 or another compatible commercial-capable licence; capture every attribution and provider term.
3. Hold records with missing/unclear Use Constraints, third-party restrictions, information-product status, embargoes, academic-only or non-commercial conditions.
4. Maintain the separate BODC, BGS/NGDC and UKCEH/EIDC audit findings; resolve every dataset's actual rights and provenance individually.
5. Track the UKRI policy transition carefully: the new policy applies to funding opportunities launched on/after 1 April 2027, not retroactively to all existing records.

This audit is preliminary rights screening, not legal advice or final clearance. OGL compatibility with model training, model weights/checkpoints and downstream distribution still requires qualified legal review.

## Official sources reviewed

- UKRI — NERC Data Policy (last updated 31 March 2022): https://www.ukri.org/who-we-are/nerc/our-policies-and-standards/nerc-data-policy/
- NERC EDS — Data re-use FAQs (last updated 8 December 2021): https://help.eds.ukri.org/article/5033-data-re-use-faqs
- NERC EDS — Find data / integrated catalogue and data-centre domains: https://eds.ukri.org/services/find-data
- NERC EDS — Data Licensing & Agreements: https://help.eds.ukri.org/article/5115-data-licensing-agreements
- NERC EDS — Policies: https://eds.ukri.org/policies
- NERC EDS — Environmental data versus information product: https://help.eds.ukri.org/article/5119-environmental-data-vs-information-product
- UKRI — UKRI Research Data Policy (published 14 October 2026; applies to in-scope funding opportunities from 1 April 2027): https://www.ukri.org/publications/uk-research-and-innovation-research-data-policy/ukri-research-data-policy/
- UKRI — NERC Data Policy Guidance Notes (2023): https://www.ukri.org/wp-content/uploads/2023/03/NERC-07032023-Guidance-notes-for-the-NERC-Data-Policy-final-22022023.pdf
- UKRI — NERC Policy on Licensing and Charging for Information: https://www.ukri.org/wp-content/uploads/2016/02/NERC-220322-Policy-LicensingAndChargingForInformation.pdf
- UKRI — announcement of new UKRI Research Data Policy (15 October 2026): https://eds.ukri.org/node/315

## Acquisition and processing status

No EDS/NERC catalogue search, account, API call, dataset request/download, sample, data-centre contact, licence application, permission request, licence acceptance, acquisition, processing, approval or split assignment occurred. No training, evaluation, model, tokenizer, application or infrastructure changes were made.