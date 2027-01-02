# Scotland Scottish Environment Protection Agency (SEPA) publications and environmental data rights audit — 2027-01-01

## Scope and disposition

**CONDITIONAL — exact SEPA data products and records explicitly released under OGL v3.0; HOLD by default for other data and general publications.** SEPA's current data catalogue says data are distributed across multiple platforms and users must check the licence and attribution for each data type. SEPA has an Open Data Hub beta, public-register data under OGL 3.0, hydrometric time-series data under OGL, and specific downloadable flood-map datasets under OGL. These are bounded, item-specific grants, not evidence that all SEPA information is open.

SEPA also publishes a general Data Reuse Statement v3.1 (February 2016) with a restrictive non-commercial licence for SEPA-owned data and no rights in third-party data. The existence of that general statement alongside later OGL products makes exact record/product licence evidence essential. Do not apply the restrictive terms to a separately and expressly OGL-licensed product, and do not generalise an OGL product notice to unrelated datasets or underlying models.

## General data reuse terms: restrictive default, third-party exclusion

SEPA's General Terms and Conditions of Use of Data v3.1 (February 2016) grant a non-exclusive, non-transferable, perpetual, royalty-free, worldwide licence to use SEPA-owned data for non-commercial use only. They prohibit commercial use, distribution or sharing with third parties, public internet publication, copying for third parties and several other uses. Third-party data is expressly excluded from the grant and requires a separate written licence from SEPA or the relevant provider.

The general attribution statement is: **“Contains SEPA data © Scottish Environment Protection Agency and database right [year]. All rights reserved”.** The year is the year of receipt for digital data and year of publication for paper data. Separate acknowledgements apply to third-party data.

These general terms are not compatible with the current commercial-capable training corpus policy. A product-specific OGL notice is needed before a SEPA source can be considered. A free download, public map, data catalogue entry or API endpoint does not itself override the relevant terms.

## Explicit OGL data products and services

### Open Data Hub
SEPA's current Data page describes an Open Data Hub public beta with around 30 spatial datasets, including authorised sites, flooding, bathing-water catchments and drinking-water protected areas. The hub says users can search, view and download datasets, but use remains subject to licensing and attribution; it directs users to a guidance page for licence information. SEPA's broader list of environmental data likewise says the data are spread across several platforms and requires licence/acknowledgement checks for each type.

Disposition: **CONDITIONAL by exact dataset record**. Record the item-level licence and attribution; do not assume all hub layers are OGL. Preserve third-party components, including base mapping, imagery, hydrological inputs and any partner data.

### Public register and authorisations
SEPA's environmental data list says authorisation information and documents on its public register are under OGL 3.0. Related authorisation data can be accessed through the Open Data Hub and mapping services. Treat each public-register record and attachment separately: personal, commercially confidential, legally restricted or third-party material may be redacted, excepted or separately licensed.

Disposition: **CONDITIONAL — explicit OGL 3.0 public-register records**, with record/attachment-level screening and required attribution.

### Hydrometric time-series data
SEPA's Time Series Data Service states that live and historical high-resolution environmental observations are provided as open data under OGL, without registration. It provides a programmatic API for rainfall, river, groundwater and tidal levels, with metadata and data-validity/revision information. SEPA's hydrometry guide describes a network of roughly 400 rain gauges and 400 river gauging stations plus smaller tide and loch-level networks, and confirms OGL 3.0 for the API data.

Disposition: **CONDITIONAL — high-priority structured-data candidate**. Preserve station identifiers, observation timestamps, units, quality flags, validity/revision history, metadata, retrieval date and exact OGL attribution. Treat these as structured time-series data, not narrative text. SEPA warns that values may later be revised and users must assess suitability.

### Flood maps
SEPA's Flood Maps FAQs state that downloadable flood hazard datasets showing extent, depth and velocity for river, coastal and surface-water flooding are available under OGL and may be used commercially. The website viewer has separate restrictions: copying/printing from the viewer is not permitted. SEPA cannot provide the models underlying the maps because those models are built using data licensed from multiple providers and the underlying data/models are not covered by the map OGL grant. Some additional flood datasets are available only to statutory flood-risk-management or civil-contingency bodies because of provider restrictions.

The Flood Map Version 3.0 attribution statement (5 February 2025) confirms OGL 3.0 for the SEPA product but lists many upstream contributors, including Airbus/GeoPerspectives, Infoterra, Caledonian Maritime Assets, Cefas and the Environment Agency, with distinct copyright/attribution notices. SEPA explains that OGL flood maps derive from multiple third-party datasets and that those credits must be included when reusing the product.

Disposition: **CONDITIONAL — only the published downloadable flood-map products explicitly released under OGL 3.0**. Exclude underlying licensed models/source datasets, restricted non-OGL flood products and viewer-only copies. Preserve the full attribution statement for every component and the product version/date.

## Publications, reports and other narrative material

SEPA's Guide to Information says that where SEPA holds copyright in published information, it may be copied/reproduced without formal permission if reproduced accurately, not used in a misleading context and the source is identified. The guide also says where SEPA does not hold copyright, this will be made clear. This reproduction statement is not itself a clear commercial OGL grant for all prose, reports or publications.

SEPA's Class 9 open-data page describes a historical objective to publish environmental data under OGL, excluding personal and commercially sensitive information. It is a policy/objective statement, not a licence for every report or dataset. General data terms v3.1 remain non-commercial unless an exact product/record is explicitly released under OGL.

Disposition: **HOLD** for general reports, guidance, web prose, scientific publications and other narrative material unless the exact document carries an explicit compatible licence or copyright notice granting commercial reuse. Review author/publisher, contractor, co-author, third-party image/map/figure, quoted text and underlying dataset rights separately.

## Personal, commercial, third-party and operational sensitivity

SEPA's access-to-information page says FOI/EIR exemptions can include personal information, commercially confidential information, information about to be published and national-security information. Public availability does not mean all such material is suitable for corpus ingestion.

Flood mapping illustrates a critical provenance boundary: the published map product can be OGL while the underlying model and licensed inputs are not. Other spatial datasets may likewise combine SEPA and external rights. A product's OGL grant cannot be extended to third-party inputs, raw data, model files or components that SEPA is not authorised to license.

For a future approved candidate, screen for personal information, commercially confidential permit/operator information, third-party provider restrictions, sensitive infrastructure or operational detail, and map/model components whose licence differs from the final published product. Preserve the exact public-release version and never reconstruct withheld or non-public source detail.

## Candidate classes

| Class | Disposition | Gate |
|---|---|---|
| Open Data Hub spatial dataset explicitly OGL | **CONDITIONAL — structured data** | Verify exact record-level licence, attribution, version and third-party components. |
| Open Data Hub dataset with no clear OGL notice or other restrictive terms | **HOLD** | Obtain exact licence/metadata; beta hub access is not a blanket grant. |
| Public-register authorisation data/documents expressly under OGL 3.0 | **CONDITIONAL** | Check each record/attachment for personal, commercial, legal and third-party exclusions. |
| Hydrometric time-series API data under OGL | **CONDITIONAL — high-priority structured data** | Preserve station/time/units/quality/revision metadata and attribution. |
| Downloadable SEPA flood hazard maps explicitly under OGL 3.0 | **CONDITIONAL** | Use the downloadable OGL product, not restricted viewer copying; preserve full third-party attribution. |
| Flood-map underlying models and licensed input datasets | **EXCLUDE/HOLD** | SEPA says these are not covered by the map OGL due to upstream provider licences. |
| Other flood datasets restricted to statutory bodies | **EXCLUDE under current project scope** | Access is limited by upstream provider terms. |
| General SEPA data under v3.1 non-commercial terms | **EXCLUDE under current commercial-capable policy** | Non-commercial only; non-transferable; no public distribution or commercial use. |
| General reports, web prose and publications without explicit OGL | **HOLD** | Copyright reproduction statement is not a clear commercial training licence. |
| Third-party datasets, images, basemaps and provider content | **EXCLUDE/HOLD by component** | SEPA's general terms grant no rights in third-party data; exact provider licence required. |

## Inventory and operational evidence

SEPA's current data page says the Open Data Hub has around 30 datasets, but this is a live beta catalogue and not a complete rights-cleared corpus inventory. The list of environmental data directs users to multiple platforms and says each data type has its own licence/attribution. The public-register and hydrometric services have explicit OGL evidence. No complete rights-tagged English full-text publication inventory, stable bulk export of narrative text, corpus size or token count was established.

For any future approved pilot, preserve dataset ID/title/provider/rights holder, exact OGL or other licence/version, attribution, source data and third-party contributors, format/schema, spatial/temporal extent, station IDs, units, quality flags, revision history, retrieval date, sensitivity assessment, and exact release product/version. For flood maps, preserve map version and all attribution contributors, and explicitly exclude underlying models and licensed inputs.

## Recommendation

Retain SEPA as a **CONDITIONAL structured-data source**, not a general approved text corpus:
1. Prioritise hydrometric time-series API data and exact public-register records with explicit OGL 3.0 notices.
2. Consider only exact Open Data Hub datasets with verified OGL metadata.
3. Consider downloadable flood-map products expressly licensed under OGL 3.0, preserving every required third-party attribution; exclude viewer copies, underlying models and restricted source data.
4. Exclude general data covered only by SEPA's v3.1 non-commercial terms, and hold narrative publications unless their own licence explicitly permits commercial reuse.
5. Do not infer that SEPA's OGL product notices license every upstream input, model or other data type.

This audit is preliminary rights screening, not legal advice or final clearance. OGL compatibility with model training, model weights/checkpoints and downstream distribution still requires qualified legal review.

## Official sources reviewed

- SEPA — List of environmental data: https://www.sepa.org.uk/data/list-of-environmental-data/
- SEPA — Data page/Open Data Hub (around 30 datasets): https://www.sepa.org.uk/data/
- SEPA — Open Data Hub public beta: https://opendata-scottishepa.hub.arcgis.com/
- SEPA — General Terms and Conditions of Use of Data v3.1 (February 2016): https://www.sepa.org.uk/media/219074/sepa-general-data-reuse-statement-v31.pdf
- SEPA — Terms and conditions of use of data: https://beta.sepa.scot/about-sepa/access-to-information/guide-to-information/terms-and-conditions-of-use-of-data/
- SEPA — Class 9: Our open data: https://www.sepa.org.uk/about-sepa/access-to-information/guide-to-information/class-9-our-open-data/
- SEPA — Access to information: https://www.sepa.org.uk/about-sepa/access-to-information/
- SEPA — Time Series Data Service: https://timeseriesdoc.sepa.org.uk/
- SEPA — A guide to our hydrometric data: https://www.sepa.org.uk/data/a-guide-to-our-hydrometric-data/
- SEPA — Flood maps FAQs: https://www.sepa.org.uk/flooding/flood-maps/flood-maps-faqs/
- SEPA — Flood Map Version 3.0 attribution statements (5 February 2025): https://www.sepa.org.uk/flooding/flood-maps/flood-maps-data-attribution-statements/

## Acquisition and processing status

No SEPA account, Open Data Hub search/export, API call, dataset/report/map download, sample, data request, contact, permission request, licence acceptance, acquisition, processing, approval or split assignment occurred. No training, evaluation, model, tokenizer, application or infrastructure changes were made.