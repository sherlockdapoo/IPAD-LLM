# UK British Geological Survey (BGS) publications, OpenGeoscience and AI/data licensing audit — 2027-01-02

## Disposition

**CONDITIONAL — exact OpenGeoscience records whose individual product terms explicitly grant OGL v3.0, with attribution and third-party screening. HOLD all records under BGS Open Licence until its exact current terms are reviewed. EXCLUDE BGS Non-Commercial Use Licence material from the standard commercial-capable training corpus; its AI clause permits model training only for the licensee's interpretation and prohibits making a model developed with the information available to any third party without separate permission. EXCLUDE/HOLD licensed datasets and the BGS Reports Collection unless explicit written terms authorise the intended AI training use.**

This is a preliminary source screen, not legal advice or a final rights determination. No source is approved for acquisition or training.

## Research and publication scope

BGS is part of UK Research and Innovation (UKRI). Its geoscience scope includes geological mapping, geochemistry, geophysics, mineral resources, environmental data, borehole records, geological hazards, ground stability, offshore data, 3D models and hydrogeology. OpenGeoscience describes a broad service containing map viewers, more than a million borehole scans, the GeoScenic geological photographic archive, paper maps and sections dating from 1832–2014, printed publications from 1835 onward, and the BGS ArcGIS Online Open Data Hub.

BGS also maintains a wider catalogue of open and licensed datasets and information products. The BGS Reports Collection on data.gov.uk describes unpublished reports of worldwide BGS and predecessor work dating from about 1950, covering scientific and technical disciplines. The record has **no licence specified** and says copies are supplied on demand subject to restrictions; its access-constraints metadata says reproduction or storage requires prior permission from the NERC copyright holder via the BGS IPR Manager. It is therefore not a default open-text corpus.

## General BGS copyright material is not a commercial training grant

The BGS copyright page says its free reproduction permission for BGS figures, illustrations, diagrams, photographs, map extracts and cross-sections is for non-commercial private study, research and educational activities, subject to acknowledgement and specific terms. BGS defines commercial use broadly to include direct or indirect monetary benefit from a service/product containing BGS material or derived material. It says commercial reproduction or storage in a retrieval system requires prior written permission unless specific permission is granted on the site.

The page's permissions for map extracts do not authorise reproduction of complete published map sheets. Separate restrictions apply to photographic material, borehole information, digital manipulation, promotional use, and Ordnance Survey topography embedded in BGS maps. BGS copyright in material derived from its work is vested in UKRI unless otherwise stated.

Accordingly, ordinary site access, free viewing, non-commercial research copying, or a copyright/scanning licence for flat extracts must not be treated as authorisation for an LLM training corpus. Third-party OS topography and other contributors' rights must be cleared separately.

## OpenGeoscience uses multiple licences — product-level terms control

BGS states that OpenGeoscience makes maps, data, scans, photos and other material freely viewable/downloadable, but uses four distinct licence families:
- Open Government Licence — British Geological Survey;
- BGS Open Licence;
- BGS Non-Commercial Use Licence; and
- BGS Viewer Licence.

The terms for every product are displayed at the top of its page. The fact that a product appears in OpenGeoscience, is free to view, or can be downloaded does not establish OGL. Record the exact product page, dataset identifier, licence/version, acknowledgement, data provider, third-party rights and access method.

The BGS OGL page requires the attribution: “Contains British Geological Survey materials © UKRI [year]”. Exact OGL products are conditional candidates subject to the licence, attribution, third-party and data-quality checks.

The BGS Non-Commercial Use Licence is worldwide, royalty-free and perpetual, but restricted to non-commercial purposes. Its AI/ML conditions distinguish:
- permitted use of AI/ML to analyse the information and train a model for the licensee's interpretation only; from
- prohibited use, without separate permission, of the information to train, fine-tune, pre-train or otherwise develop a model (including a generative AI, LLM or foundation model) that will be accessible to any third party; and
- prohibited submission to a hosted AI service where that third party may retain/use the information for its own model training.

It also requires non-commercial onward licensing. Therefore, this licence is **not suitable for the standard commercial-capable or third-party-accessible model corpus**. A separate private/non-commercial research-only use might be permitted by its terms, but is not approved here and must not be assumed to authorise public model distribution, hosted use, commercial use or third-party access.

The BGS Open Licence and Viewer Licence are separate terms. Their detailed current terms were not verified in this audit; do not infer that they match OGL or the Non-Commercial Use Licence. Hold those records until the exact licence is inspected.

## Explicit AI restrictions in BGS digital data licences

BGS's digital data licensing page states that no use of licensed datasets for or in connection with AI is authorised under a BGS digital data licence unless expressly stated in the agreement or separately authorised in writing by BGS. It explicitly includes using a dataset as reference training material. BGS asks users who intend to use licensable data for AI to contact its IPR team to discuss requirements.

The BGS Data Exploration Licence is not an AI-training workaround. Its standard terms provide a limited 12-month exploration period and prohibit use of Exploration Data for or in connection with machine learning or AI, including reference training material, unless BGS agrees otherwise. Downloading Exploration Data constitutes acceptance of the licence. No exploration licence was accepted.

The standard digital data licence conditions also restrict commercial products/services, sublicensing, transfer and internet publication. Academic and research licences are purpose-limited and are not assumed to grant LLM training rights.

For IPAD LLM, any licensable BGS dataset is **HOLD/EXCLUDE** unless the exact signed agreement or separate written authorisation expressly covers the intended AI training, retention, derived model artefacts and any model access/distribution. Do not initiate a licence application or contact BGS without separate approval.

## API and bulk-acquisition constraints

BGS provides an OpenGeoscience API for a selection of data explicitly available under OGL in machine-readable JSON using OGC API standards. Its API policy asks developers to use open APIs considerately, reserves rate limiting and blocking for excessive load, and says APIs are not intended for bulk download of entire datasets.

This is a useful authorised technical access route for selected OGL records, but the existence of an API does not expand the licence or authorise wholesale extraction. A future acquisition plan must use the API only within its documented service limits and only for exact OGL records whose product terms and third-party rights are verified. No API was called and no bulk download was attempted.

## Data quality, provenance and scientific suitability

BGS says licensed data supplied externally goes through internal approval intended to ensure quality assurance, data-management standards and checks for third-party IP or confidentiality constraints. The BGS Reports Collection is more heterogeneous: reports were produced for different purposes and may contain material from disparate sources, including donated material. The catalogue record itself gives no reuse licence and disclaims a warranty as to quality/accuracy.

For any future eligible geoscience record, preserve:
- dataset/report identifier, title, creator, provider and rights-holder;
- exact product page, file/version, date, licence and acknowledgement;
- geographic extent, coordinate reference system, scale and resolution;
- observation/survey date, geological period, sampling method and units;
- borehole/site identifiers and any sensitivity/generalisation conditions;
- source and third-party data lineage, OS topography status and partner contributions;
- schema, metadata, quality flags, uncertainty, correction history and supersession;
- OCR/transcription confidence for scanned maps, logs and reports.

Keep observed measurements distinct from interpreted geological mapping, modelled surfaces, hazard classifications, forecasts and explanatory text. Check whether tables, maps, photographs, legends and appendices have separate rights or require geospatial extraction.

## Decision and next gates

**CONDITIONAL candidate:** exact OpenGeoscience items individually labelled OGL v3.0 and supported by machine-readable OGL product terms, after item-level rights and quality screening.

**HOLD:** products under BGS Open Licence or Viewer Licence until their full terms are checked; records with missing or mixed licence metadata; any dataset where rights-holder or third-party lineage is unclear.

**EXCLUDE from the standard training corpus:** BGS Non-Commercial Use Licence items, BGS digital-data-licence items without explicit AI authorisation, Data Exploration Licence material, BGS Reports Collection records with no licence/prior-permission requirement, and non-commercial-only/academic-only/flat-extract-only/third-party-restricted content.

Before any future acquisition approval:
1. Identify exact product IDs and verify the licence displayed on each product page.
2. Inspect the complete current text of BGS Open Licence and Viewer Licence before triage.
3. Confirm that any OGL product contains no unlicensed OS or other third-party data.
4. For any licensable item, obtain explicit written AI-training authorisation before access or download; do not rely on an ordinary digital or exploration licence.
5. Keep Non-Commercial Use Licence items out of any third-party-accessible or commercial-capable model corpus unless separately authorised.
6. Use documented API endpoints within their non-bulk and fair-use constraints.
7. Preserve geospatial provenance, coordinate systems, temporal metadata, measurement units, uncertainty and corrections.
8. Obtain separate user approval before contact, licence application, API use, downloads, acquisition, processing or split assignment.

## Actions not taken

No BGS account, data search, API call, dataset download, report request, sample, email, provider contact, licence application, permission request, licence acceptance, contract, payment, acquisition, processing, tokenisation, source approval or split assignment occurred. No Exploration Licence or Non-Commercial Use Licence was accepted. No model, tokenizer, training, evaluation, application or infrastructure changes occurred.

## Official sources reviewed

- BGS, [Using BGS copyright material](https://www.bgs.ac.uk/bgs-intellectual-property-rights/using-bgs-copyright-material/).
- BGS, [Terms of website use](https://www.bgs.ac.uk/legal-and-policy/terms-of-use/).
- BGS, [OpenGeoscience](https://www.bgs.ac.uk/geological-data/opengeoscience/).
- BGS, [Open Government Licence](https://www.bgs.ac.uk/bgs-intellectual-property-rights/open-government-licence/).
- BGS, [BGS Non-Commercial Use Licence](https://data.bgs.ac.uk/licences/bgs-non-commercial-licence/version/1/).
- BGS, [Digital data licensing and resellers](https://www.bgs.ac.uk/information-hub/licensing/), including AI/ML conditions.
- BGS, [Application programming interfaces](https://www.bgs.ac.uk/technologies/web-services/api/).
- BGS, [Data Exploration Licence](https://www.bgs.ac.uk/legal-and-policy/data-exploration-licence/).
- BGS, [BGS Reports Collection](https://www.data.gov.uk/dataset/78b1ed03-65e4-44cf-9baf-96079e2bea93/bgs-reports-collection), data.gov.uk record last updated 16 July 2026.
- BGS, [Digital data licensing and resellers](https://www.bgs.ac.uk/information-hub/licensing/) — licence distinctions, data-quality approval and separate AI/ML authorisation.
