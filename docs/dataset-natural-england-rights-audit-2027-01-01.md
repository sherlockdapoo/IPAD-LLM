# Natural England environmental and geospatial data rights audit

**Date:** 2027-01-01  
**Phase:** 3 — dataset rights and provenance discovery  
**Scope:** Natural England's Open Data Geoportal, Access to Evidence publications, and partner/contractor-only or third-party geospatial data. Preliminary screening only; not legal advice or final item-level clearance.

## Executive disposition

| Source | Preliminary disposition | Reason |
|---|---|---|
| Natural England Open Data Geoportal | **CONDITIONAL** for exact OGL v3.0-labelled items | Geoportal states OGL v3.0 applies except where otherwise stated. The GOV.UK guide distinguishes OGL data from Non-Commercial Government Licence and bespoke items; exact metadata and component rights control. |
| Natural England datasets marked Non-Commercial Government Licence (NCGL) | **EXCLUDE** under the project's current commercial-training policy | Natural England says these licences are used where third-party rights prevent OGL and may exclude commercial use. |
| Natural England records carrying legacy “Terms of Use” wording | **EXCLUDE / HOLD pending metadata correction** | Natural England says its Terms of Use has been discontinued and those records should now be treated under the NCGL. Do not infer OGL coverage from stale legacy wording. |
| Natural England Access to Evidence reports | **CONDITIONAL** for exact OGL-covered report content | The site-wide default is OGL unless otherwise stated, but images, maps and data have item-level licences; Natural England photographs use NCGL v2.0 and participant quotations are not OGL. |
| Restricted / partner-only / contractor-only or third-party data | **EXCLUDE from candidate pool absent a separate compatible licence** | Access requires Natural England consent and is limited to contractors or partners working with Natural England; third-party restrictions apply. |

No source or dataset is approved for acquisition or training by this audit.

## 120. Natural England Open Data Geoportal and environmental datasets

**Official rights evidence.** Natural England's GOV.UK guidance, last updated 23 October 2026, says that where possible it publishes data under OGL. OGL permits commercial and non-commercial use with source acknowledgement. Where third-party intellectual property prevents OGL, Natural England uses the Non-Commercial Government Licence or a bespoke licence. The guidance expressly says the former Natural England Terms of Use has been discontinued and that any dataset still stating that licence should now use the Non-Commercial Government Licence.

The Natural England Open Data Geoportal states that all content is available under OGL v3.0 except where otherwise stated. Its catalogue includes geographic products, applications, story maps, services and APIs. The catalogue-wide notice is not a substitute for the exact dataset metadata and any item-specific exclusions.

Natural England's geographic work request and licence forms page, updated 14 April 2026, lists separate licence forms for marine and hydrology, aerial photography and height data, geology, Land Cover Map vector data, marine/coastal data and Ordnance Survey mapping. It also records that the soils-data licence form was removed because that data is now accessible under an open licence. This demonstrates that data within the same organisation's portfolio can have materially different rights and that individual source classes are periodically reclassified.

**Disposition: CONDITIONAL for exact OGL v3.0-labelled items.** A dataset can be considered for later screening only when its own catalogue record or metadata confirms OGL v3.0 and no contrary third-party rights, personal-data or use restrictions apply. Preserve the exact item-level licence, acknowledgement and source lineage. Do not infer that all Geoportal content, all data shown in MAGIC, or all data linked from the Geoportal are OGL.

**NCGL and legacy terms — EXCLUDE.** Items marked NCGL are not compatible with the project's current commercial-training policy. The same exclusion applies to legacy Natural England Terms of Use records because the current official guidance maps those to NCGL. If a catalogue record is ambiguous, stale or contradictory, set it to HOLD until Natural England corrects or clarifies the record.

**Restricted and third-party data — EXCLUDE absent separate permission.** Natural England states that restricted or third-party data requires its consent and is available only to contractors or partners working with it. A public map, web application or visible layer does not establish a right to download, reproduce or train on all underlying layers. Third-party source rights must be cleared independently.

**Exclusions and controls:**
- Check the licence field and complete metadata for every dataset; record licence URI/version, attribution, use constraints, limitations on public use, copyright, lineage and any third-party components.
- Do not rely on the Geoportal-wide OGL notice when a particular record states a different licence.
- Exclude NCGL, bespoke non-commercial and partner-restricted data under the current project policy.
- Treat old “Natural England Terms of Use” references as NCGL according to the updated official guidance, not as a permissive open licence.
- Preserve third-party mapping, imagery, aerial photography, height, geological, marine, hydrology and other component rights. Do not infer that Natural England can license a third party's rights.
- Check for personal data, participant information and location-sensitive ecological records; public visibility alone is not an adequate privacy or sensitivity assessment.
- Preserve geography vintage, coordinate reference system, boundary version, species/habitat taxonomy, survey date, observation period, methodology and uncertainty fields where relevant.
- Record retrieval date, source version, metadata snapshot and content hash. Environmental layers and protected-site boundaries may be revised; do not silently combine versions.
- Keep the original attribution in the provenance manifest and downstream dataset documentation.

## 121. Natural England Access to Evidence publications

**Official rights evidence.** Natural England's Access to Evidence copyright page says information on that site is published under OGL unless otherwise stated. It specifically identifies Natural England photographs as available under NCGL v2.0 for public-sector information, says images/data/maps used in reports state their licence within the report, and says quotations from project participants are not shared under OGL v3.0 and should not be reused or reproduced.

**Disposition: CONDITIONAL by exact report and component.** The report text may be screened where OGL applies, but each embedded image, map, dataset, photograph and quotation must be checked against its own notice. Natural England photographs under NCGL and participant quotations excluded from OGL are not cleared for commercial training under the current policy. A PDF's general site-level copyright notice does not override an item-specific licence or third-party credit.

**Exclusions and controls:**
- Do not treat every PDF as a single uniformly licensed object.
- Extract and preserve report title, author, publication date, report identifier, version, source URL and the exact copyright/licence statement.
- Exclude photographs under NCGL and participant quotations not offered under OGL.
- Review maps, figures, photographs and tables for third-party rights and personal or confidential content.
- Preserve citations and attribution for any OGL-covered text that is later approved.

## Cross-source dataset engineering gates

For any candidate:
1. Confirm item-level OGL v3.0 coverage in the authoritative catalogue metadata.
2. Verify that all third-party components and underlying source layers are separately licensed for the intended use.
3. Exclude NCGL and legacy Natural England Terms of Use records under the current commercial-training policy.
4. Keep report text, photographs, maps, figures, participant quotations and source datasets as separately rights-tracked components.
5. Record provenance, metadata snapshot, retrieval date, version, content hash and required attribution.
6. Apply privacy and ecological-sensitivity checks before acquisition or release.
7. Do not download or assign any item to a split until legal, quality, privacy and leakage gates are complete.

## Official sources reviewed

1. Natural England, [How to access Natural England's maps and data](https://www.gov.uk/guidance/how-to-access-natural-englands-maps-and-data) — last updated 23 October 2026; OGL, NCGL, discontinued legacy Terms of Use, restricted/third-party data and access routes.
2. Natural England, [Open Data Geoportal](https://naturalengland-defra.opendata.arcgis.com/) — catalogue notice: OGL v3.0 except where otherwise stated.
3. Natural England, [Geographic work request and licence forms](https://www.gov.uk/government/collections/natural-england-geographic-work-request-and-licence-forms) — last updated 14 April 2026; separate licences by data category and soils-data open-licence update.
4. Natural England, [Access to Evidence copyright](https://publications.naturalengland.org.uk/copyright) — OGL default, photographs under NCGL v2.0, item-level map/data/image licensing and participant quotation exclusion.
5. The National Archives, [Open Government Licence v3.0](https://www.nationalarchives.gov.uk/doc/open-government-licence/version/3/) — terms and exclusions.
6. The National Archives, [Non-Commercial Government Licence v2.0](https://www.nationalarchives.gov.uk/doc/non-commercial-government-licence/version/2/) — relevant non-commercial licence family.

## Research boundary

This addendum records public rights and licensing research only. No Natural England dataset, map, image, photograph, report, participant quotation, third-party layer or other data content was downloaded, copied, sampled, processed, approved or assigned to a dataset split. No licence form, access request or permission request was submitted. No model, tokenizer, training configuration, application code or infrastructure was changed.
