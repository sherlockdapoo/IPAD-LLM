# UK British Geological Survey (BGS) publications and geoscience data rights audit — 2027-01-01

## Scope and disposition

**HOLD by default for BGS publications and licensed information products; CONDITIONAL only for exact OpenGeoscience records carrying an explicit OGL or BGS Open Licence grant.** BGS is part of UK Research and Innovation (UKRI), and its copyright is vested in UKRI. BGS uses several distinct licensing routes; site availability, free viewing or download does not by itself grant commercial reuse or AI/ML rights.

This source has a particularly important AI/ML restriction: BGS says its digital data licences do not authorise use of licensed datasets for any AI purpose, including reference training material, unless the agreement expressly says so or BGS separately authorises it in writing. The BGS Non-Commercial Use Licence separately restricts model sharing and use in models accessible to third parties. Those restrictions are not to be bypassed or treated as cleared. This audit is preliminary screening only.

## Publications and general website copyright

BGS's website terms state that its site and published material are owned or licensed by BGS and that commercial use of site content is not permitted without a licence from BGS or the relevant licensor. The separate BGS copyright page is more explicit:
- BGS gives non-exclusive, free permission for non-commercial private study, research and educational activities, subject to acknowledgement and content-specific terms.
- This non-commercial permission applies to BGS copyright figures, sketches, illustrations, diagrams, photographs, map extracts and cross-sections appearing on the website (excluding BGS-hosted websites) and/or in BGS academic papers, books, reports, guides and maps.
- Commercial use includes direct monetary consideration and indirect monetary advantage from a product or service containing BGS material or derived material. It includes government organisations and contractors.
- Commercial reproduction requires prior written permission from the copyright holder, with specific permissions/licences available through BGS IPR.
- Required acknowledgement for permitted reproduction is: **“Reproduced with the permission of the British Geological Survey © UKRI [year]. All Rights Reserved.”**

Accordingly, ordinary BGS publication pages, reports, figures, maps, scans and photos are **not automatically commercial-capable training sources**. Non-commercial permission does not satisfy the project's commercial-capable corpus policy. Individual publications may have a separate OGL or other licence; verify the exact copyright page and every component before considering them.

## OpenGeoscience: product-level licensing, not one blanket licence

BGS describes OpenGeoscience as a free service providing access to maps, datasets, scans, photographs and other information. It includes the BGS Geology Viewer, more than one million borehole scans, GeoScenic photo archive, historical maps and publications, and the BGS ArcGIS Online Open Data Hub.

The OpenGeoscience terms page says materials are made available, wherever possible, under one of four different licences:
1. Open Government Licence — British Geological Survey.
2. BGS Open Licence.
3. BGS Non-Commercial Use Licence.
4. BGS Viewer Licence.

The required general acknowledgement is **“Contains British Geological Survey materials © UKRI [year]”**, together with the specific licence conditions. BGS says the applicable terms for each product are displayed at the top of the product page. The licence must therefore be recorded per exact dataset/product, not inferred from the OpenGeoscience brand or free access.

The BGS OGL page provides the UKRI attribution for materials expressly delivered under OGL. BGS also has an OpenGeoscience API exposing a selection of OGL data in machine-readable JSON. The API page says APIs are not intended for bulk download of entire datasets, may be rate-limited and can be blocked for excessive load. No API was called and no data were downloaded.

The BGS Open Licence URL was not readable in this review, so its detailed permissions and any AI/ML clauses remain unresolved. Do not assume it is identical to OGL or that it authorises model training. Obtain and inspect the exact licence before any future consideration.

## BGS Non-Commercial Use Licence and AI/ML conditions

The published BGS Non-Commercial Use Licence is explicit:
- It grants worldwide, royalty-free, perpetual, non-exclusive use for non-commercial purposes only.
- It does not permit commercial use.
- Onward licensing of combined information must remain non-commercial.
- AI/ML techniques, including fitting or training a model, may be used to analyse the information **for the user's interpretation only**.
- Without separate permission, the user must not share, sell, distribute or make available a model developed using the information; use the information to train, fine-tune, pre-train or otherwise develop an AI/ML model (including a generative AI system, LLM or foundation model) accessible to any third party; or submit the information to a hosted AI service that may retain it for model training/development.
- Uses beyond those conditions require express written permission from BGS.

This licence is **EXCLUDED under the current IPAD LLM commercial-capable training policy**. Do not use it as a workaround for the AI restrictions in the separate digital data licences.

## Licensed digital data and information products: explicit AI restriction

BGS says that environmental data is supplied under OGL wherever possible, while information products are usually supplied under BGS digital data licences and may be fee-bearing. Its full catalogue contains both open data and licensed products.

The BGS digital data licensing page states that licensed datasets are generally limited to internal use, a specified number of internal users, small extracts for certain external formats, public-task/statutory use, or academic/non-commercial research. The general terms prohibit commercial product/service use, transfer/sublicensing and placing licensed data on the internet, subject to the exact individual licence.

Most importantly, the page states that no authorisation for digitising/scanning licensed maps or other materials is granted and no authorisation is given for use of licensed datasets in any way for or in connection with AI purposes, including reference training material, unless expressly stated in the agreement or separately authorised in writing by BGS. It directs AI-related requests to the BGS IPR team. No application, enquiry or permission request was made.

Therefore:
- **EXCLUDE** ordinary licensed digital data from AI/ML training unless an executed agreement expressly authorises the exact AI/ML use.
- Do not assume a fee-free academic licence, data exploration licence, internal business-use licence, data reseller licence, or Letter of Undertaking permits model training. Their stated purposes and restrictions differ.
- Keep licensed data separate from OGL data and preserve the exact executed terms if a future user-approved legal review ever occurs.

## Ordnance Survey and third-party rights

BGS products may include Ordnance Survey base maps and other third-party materials. The BGS Maps Portal states that maps containing in-copyright OS material may carry a separate non-exclusive, revocable, non-commercial viewing licence, with no permission to copy, distribute, sublicense, sell or otherwise make the licensed OS data available to third parties. The portal also notes that purchased map copies may have separate terms.

BGS-hosted scans, photos, maps and historical publications may include third-party copyright, contributor material or other rights. BGS's general copyright permission does not automatically clear these components. Preserve page/figure-level rights, OS copyright date, source provider, licence and any separate attribution. Exclude unresolved third-party components.

## Candidate classes

| Class | Disposition | Gate |
|---|---|---|
| Exact BGS OpenGeoscience products carrying OGL | **CONDITIONAL** | Verify exact product page, licence, UKRI attribution, third-party rights and any data-specific restrictions. Do not bulk-download through APIs; API terms say not intended for whole-dataset bulk download. |
| Exact BGS OpenGeoscience products carrying BGS Open Licence | **HOLD pending full licence review** | The licence URL was inaccessible in this review; verify all terms and AI/ML scope before considering. |
| BGS Non-Commercial Use Licence products | **EXCLUDE under current project policy** | Non-commercial only; AI/ML analysis is limited to user's interpretation, and third-party-accessible models/training are prohibited without separate permission. |
| BGS Viewer Licence products | **HOLD/EXCLUDE** | Viewing permission is not evidence of copying, extraction, training or commercial reuse rights. |
| BGS publications, reports, figures, maps, photos and scans under general copyright terms | **EXCLUDE from commercial-capable corpus absent prior written permission or separate explicit open licence** | General permission is non-commercial; commercial use requires prior written permission. |
| BGS licensed digital data/information products | **EXCLUDE from AI/ML absent express agreement or separate written authorisation** | BGS expressly disclaims AI/ML authorisation under ordinary digital data licences; no scanning/digitisation permission either. |
| Products containing OS or other third-party material | **HOLD/EXCLUDE by component** | Exact third-party licence, copyright date, attribution and non-commercial restrictions must be resolved independently. |

## Inventory and operational evidence

BGS states that it holds more than 400 datasets and has a data search service covering open data and licensed data products. OpenGeoscience exposes many data types and services; the OpenGeoscience API exposes only a selection of OGL data. The BGS API policy says services are not intended for bulk download of entire datasets and may be rate-limited. BGS released over 8,000 technical reports from 1950–2000 through the National Geoscience Data Centre in June 2024, but the reviewed sources do not establish that these reports are all under the same licence or commercially reusable.

No complete machine-readable rights-tagged inventory of BGS publications, complete English-only text snapshot, stable bulk text export, or reliable corpus/token counts were established.

For any future approved item-level review, preserve: BGS/UKRI product or report ID; title; creator and rights holder; publication/revision date; exact licence name/version and complete terms; product-page evidence; required attribution; third-party/OS components and dates; map/scan/photo/figure permissions; AI/ML restrictions; API or download conditions; format; provenance and version; and privacy/confidentiality screening.

## Recommendation

Do not treat BGS as a general approved source. Keep the organisation **HOLD by default**:
- Only exact OGL products may be considered as conditional candidates, after third-party and provenance review.
- Keep BGS Open Licence products on hold until the complete licence and AI/ML terms are verified.
- Exclude Non-Commercial Use Licence products from the current commercial-capable training plan.
- Exclude licensed digital data from AI/ML absent explicit written authorisation.
- Exclude general publications/material under non-commercial-only reproduction permissions unless a separate compatible open licence or permission is evidenced.
- Do not infer training rights from free viewing, open API access, free downloads, or public availability.

This audit is preliminary rights screening, not legal advice or final clearance.

## Official sources reviewed

- BGS Terms of Website Use: https://www.bgs.ac.uk/legal-and-policy/terms-of-use/
- BGS Intellectual Property Rights: https://www.bgs.ac.uk/bgs-intellectual-property-rights/
- Using BGS copyright material: https://www.bgs.ac.uk/bgs-intellectual-property-rights/using-bgs-copyright-material/
- OpenGeoscience: https://www.bgs.ac.uk/geological-data/opengeoscience/
- BGS OGL: https://www.bgs.ac.uk/bgs-intellectual-property-rights/open-government-licence/
- BGS Non-Commercial Use Licence: https://data.bgs.ac.uk/licences/bgs-non-commercial-licence/version/1/
- Digital data licensing and resellers, including AI/ML conditions: https://www.bgs.ac.uk/information-hub/licensing/
- BGS OpenGeoscience APIs and fair-use policy: https://www.bgs.ac.uk/technologies/web-services/api/
- BGS Maps Portal third-party OS conditions: https://webapps.bgs.ac.uk/data/MapsPortal/home.html
- BGS announcement of 8,000+ technical reports released in 2024: https://www.bgs.ac.uk/geological-data/opengeoscience/

## Acquisition and processing status

No BGS account, API call, data search, catalogue export, publication/PDF/HTML download, map/scan/photo/data download, sample, contact, permission request, licence acceptance, registration, paid licence, acquisition, processing, approval or split assignment occurred. No training, evaluation, model, tokenizer, application or infrastructure changes were made.
