# UK Met Office publications, data and archive rights audit — 2027-01-01

## Scope and disposition

**HOLD by default; CONDITIONAL only for exact Met Office-originated content expressly covered by the Met Office's OGL v3.0 grant.** The Met Office is a Crown copyright information provider with a delegated licensing framework, but it does not apply one licence to all material. Its current legal page distinguishes Open, Managed and Internal data; managed data can use separate research, standard, registered or chargeable licences. A site-wide OGL grant exists for licensed website content, but multiple categories are explicitly excluded, and the website terms prohibit automated copying except through provided or expressly authorised APIs. Do not treat the whole website, research catalogue, data service or digital archive as an OGL corpus.

This audit is preliminary rights screening. It does not establish that a particular model-training use is authorised, and it does not constitute legal advice.

## Website content and explicit OGL grant

The Met Office Website Terms of Use state that, except for excluded items, the Met Office grants a worldwide, royalty-free, perpetual, non-exclusive licence to use, copy and adapt Licensed Content under UK OGL v3.0. The required attribution is **“Contains public sector information licensed under the Open Government Licence v3.0”**, unless the Met Office provides a different attribution in writing.

The same terms exclude from this grant:
- underlying web services, software and materials that underpin them;
- content governed by different terms, including Registered Content Licence and Met Office DataPoint Reserved Content Licence;
- content for which payment is required;
- third-party advertisements/promotions;
- content identified as belonging to another party; and
- third-party-copyright content, including images and videos.

The terms also prohibit copying/reproducing/adapting/distributing content except as expressly permitted and state that, except for APIs provided or expressly authorised by the Met Office, robots, spiders, deep links, page scraping and other automated devices may not be used to monitor or copy site content. This operational restriction must be respected independently of the OGL grant; it is not permission to build an automated web crawler. No API was called and no content was copied or downloaded during this audit.

## Data licensing is a separate three-tier system

The Met Office's legal page says its data is categorised as **Open, Managed or Internal**, with different licensing arrangements:
- **Open:** assessed against its open-data criteria and made available under OGL.
- **Managed:** made available externally with access management; terms may include Met Office Standard Terms and Conditions, Research Licences or bespoke terms, and may be free or charged. Examples include UKCP09 climate projections and wholesale raw model data.
- **Internal:** operational data not distributed externally.

The Open Data Policy (updated 20 November 2024) says the Met Office owns or must be licensed to provide data under OGL. Its background data may include third-party material whose terms restrict profitable reuse. Data that does not qualify as Open may still be available under other terms or for a charge. Accordingly, a dataset's appearance on a Met Office page, public API or data catalogue is not evidence of OGL rights. Record the exact dataset classification, licence version, price/registration conditions, background-data rights, update vintage and attribution before any consideration.

The legal page separately identifies a Registered Public Sector Information Licence for some free registered content, and chargeable licences for other products/services. DataPoint Reserved Content Licence and registered-content terms are separate from the OGL website grant. No registration, API key, paid licence, account or permission was requested.

## National Meteorological Library and Archive

The Library & Archive acknowledgement page states that Met Office data and information supplied under its OGL can be reused, and provides distinct attribution formats:
- Published Crown material created within the last 50 years: **“© Crown Copyright [year of first publication]. Information provided by the National Meteorological Library and Archive – Met Office, UK.”**
- Unpublished Crown material created within the last 125 years: **“© Crown Copyright [year of creation]. Information provided by the National Meteorological Library and Archive – Met Office, UK.”**

The separate Library and Archive charges/copyright page says Met Office information supplied by the Library & Archive is Crown copyright and under OGL, but information drawn from any other publication is for private study or non-commercial research and requires a copyright form. It also limits copying of non-Crown published material to one article or chapter from a journal issue or book title.

The Digital Library and Archive is searchable by collection/file and supports viewing or downloading individual files. However, a guide to the digital archive states that its content is for the user's own private use and asks users to contact the Library for other terms. These statements do not establish a corpus-wide commercial-training grant. **HOLD the archive as a collection**; only individually verified Crown/OGL records may be considered, with exact rights notice and component lineage. Third-party periodicals, books, photographs, maps and unpublished records need independent rights review.

## Candidate classes

| Class | Disposition | Gate |
|---|---|---|
| Met Office-authored explanatory website content expressly covered by OGL v3.0 | **CONDITIONAL** | Confirm the exact page is Licensed Content, not excluded or subject to separate terms; preserve OGL attribution; no automated site copying absent an expressly authorised API. |
| Met Office reports, scientific publications and research papers | **HOLD pending item-level rights** | Check exact copyright page, author/employer, publisher, co-authors, commissioned research and third-party figures. Website OGL may apply to some but not all. |
| Open data products expressly classified Open under OGL | **Separate structured-data candidate; CONDITIONAL** | Verify exact product licence, dataset version, attribution, source/background data, geographic/temporal scope and reuse limits. |
| Managed data, UKCP products, wholesale model/observation data, DataPoint reserved content | **HOLD/EXCLUDE absent compatible separate grant** | Separate research, registered, bespoke or chargeable terms may apply; no commercial-training rights should be inferred. |
| Internal data and operational source data not released externally | **EXCLUDE** | Not made available for external reuse. |
| Library/Archive Crown material with exact OGL evidence | **CONDITIONAL by record** | Preserve the appropriate published/unpublished Crown attribution, date, catalogue identifier and record-level rights evidence. |
| Third-party publications, journal/book chapters and archive records | **EXCLUDE/HOLD** | Library conditions limit other-publication material to private study/non-commercial research and one article/chapter; separate rights-holder grant required. |
| Digital Library and Archive collection as a whole | **HOLD** | Collection guide says content is for private use; item-level OGL/rights exceptions need to be reconciled before reuse. |
| Weather widgets, gadgets and associated non-RSS feeds | **EXCLUDE from commercial-capable corpus** | Terms describe these services as personal and non-commercial; RSS has separate terms and may be discontinued. |

## Inventory and operational evidence

The online catalogue and Digital Library and Archive provide search/browse access to collections and files. The Digital Library guide describes individual file download and notes that some files are large, but no complete bulk full-text export, machine-readable rights inventory, complete English-only snapshot, or reliable corpus/token count was established. The Open Data Policy describes very large and frequently updated operational datasets, but those data volumes do not represent an available rights-cleared text corpus.

For any later approved item-level review, preserve: source system; collection/catalogue identifier; record/file identifier; exact title and creator; Crown/third-party rights holder; creation/publication date; published/unpublished status; exact licence and version; required attribution; separate terms or payment/registration requirement; content classification (Open/Managed/Internal); API authorisation basis; publisher/third-party component credits; format and rendition lineage; update/supersession status; and privacy/confidentiality screening.

## Recommendation

Do not add the Met Office as a general approved source. Keep the organisation **HOLD by default**, with a narrow conditional pathway for exact website content or archive records expressly covered by OGL v3.0 and whose use is permitted by the relevant terms. Keep Open data products on a separate structured-data track. Exclude managed, internal, reserved, registered, chargeable, private-use-only and third-party content unless an independently verified compatible grant is established. Any interpretation of OGL coverage for model training, weights/checkpoints and downstream distribution requires qualified legal review.

## Official sources reviewed

- Met Office Legal — policies and procedures: https://www.metoffice.gov.uk/policies/legal
- Met Office Website Terms of Use: https://www.metoffice.gov.uk/policies/tandc
- Met Office Open Data Policy (updated 20 November 2024): https://www.metoffice.gov.uk/policies/open-data-policy
- Met Office Library & Archive OGL acknowledgement statement: https://www.metoffice.gov.uk/research/library-and-archive/ogl-acknowledgement
- Met Office Library and archive charges and copyright information: https://www.metoffice.gov.uk/research/library-and-archive/library/charges-copyright
- Met Office Digital Library and Archive information: https://www.metoffice.gov.uk/research/library-and-archive/about-our-digital-library-and-archive
- Met Office National Meteorological Library and Archive: https://www.metoffice.gov.uk/research/library-and-archive
- The National Archives — exceptions to OGL: https://www.nationalarchives.gov.uk/information-management/re-using-public-sector-information/uk-government-licensing-framework/open-government-licence/exceptions-to-ogl/

## Acquisition and processing status

No Met Office account, API key, API call, archive visit, catalogue export, publication/PDF/HTML/archive download, dataset download, sample, contact, permission request, licence acceptance, registration, paid licence, acquisition, processing, approval or split assignment occurred. No training, evaluation, model, tokenizer, application or infrastructure changes were made.
