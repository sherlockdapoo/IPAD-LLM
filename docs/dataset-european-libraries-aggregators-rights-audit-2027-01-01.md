# European libraries and cultural-heritage aggregator rights audit — 2027-01-01

**Scope:** preliminary rights and corpus-suitability screening for Europeana, the British Library (BL), and the Bibliothèque nationale de France (BnF), including Gallica and BnF API/data services. The audit separates aggregator metadata, underlying digital objects, library-authored text, OCR/transcriptions, and third-party or partner material.

**Status:** documentation-only research. No records, metadata exports, API responses, OCR/transcriptions, digital objects or research files were downloaded or processed. No API key was requested, no account created, no permission request submitted, no licence accepted and no fee paid. This is conservative desk screening, not legal advice or a final legal determination.

## 142. Europeana

### 142.1 Metadata, digital objects and editorial text

Europeana's Terms of Use state that all metadata available on europeana.eu is dedicated under CC0 1.0. Europeana's metadata includes textual information and hyperlinks used to identify, discover, interpret or manage digital objects. Its metadata is contributed by a large network of cultural institutions and may be enriched using additional sources. Europeana's metadata guidance asks reusers to attribute data providers and contributing aggregators and preserve links to the CC0 dedication; these are attribution and provenance best practices even though the metadata is CC0.

The underlying digital objects are a separate rights layer. The terms require reuse according to the rights information displayed with each object. If no rights statement is supplied, the user must consult the original data provider; API URLs for thumbnails and content are subject to the rights statement in the associated edm:rights field, or applicable copyright law if that field is absent. Europeana says it does not own the copyright in the metadata, digital objects or digitised heritage objects and cannot guarantee all provider-supplied rights information is correct.

Europeana blogs and exhibitions are CC BY-SA unless otherwise stated; images and media are individually marked. The rights framework uses Creative Commons licences/tools and Rights Statements Consortium statements. Europeana explains that Rights Statements are not licences: they describe a copyright situation and reuse conditions. Its list includes restrictive statuses such as No Copyright – non-commercial re-use only, as well as undetermined or other statuses that do not themselves grant permission.

### 142.2 Disposition

- Europeana metadata fields expressly covered by its CC0 dedication: **CONDITIONAL / high-priority metadata candidate**, preserving provider, aggregator, source-object link, record identifier, exact fields and snapshot/version.
- Digital objects with an explicit CC0 or Public Domain Mark statement: **CONDITIONAL**, after checking the provider record and non-copyright rights, privacy, cultural sensitivity and any applicable jurisdictional issue.
- Digital objects with CC BY or CC BY-SA: **HOLD / CONDITIONAL** pending exact licence version, attribution, share-alike compatibility and whether the intended model and derived artefacts can satisfy the licence obligations.
- NoC-NC, NoC-OKLR, InC, InC-EDU, InC-RUU, NoC-CR, NoC-US, Copyright Undetermined, Copyright Not Evaluated, No Known Copyright, or missing/invalid rights statements: **HOLD / EXCLUDE** absent a separately documented legal basis or rights-holder permission. A standardised rights statement is not automatically a licence.
- Europeana blogs and exhibitions: **HOLD / CONDITIONAL** under CC BY-SA; confirm the exact page's status, embedded third-party text, and share-alike implications before any use.
- Images, audio, video, thumbnails and linked files: **EXCLUDE from the text corpus**; a separate asset-level review would be required.
- Europeana trademarks, logos and implied endorsement: **EXCLUDE** absent permission.

### 142.3 Suitability and controls

Europeana is a useful cross-institutional discovery and metadata source, but not a blanket content licence. Keep the CC0 metadata table separate from every linked object and from editorial pages. Preserve Europeana record ID, provider institution, provider record URI, edm:rights URI and literal label, language, source field, enrichment provenance, API version, retrieval date and checksum. Do not assume that a metadata CC0 grant extends to object text, OCR, image or media URLs. API access is governed by the terms, requires confidential API-key handling where applicable, and may be rate-limited; technical access does not clear content rights.

## 143. British Library (BL)

### 143.1 Online collection content, public-domain labels and reader services

The British Library's website terms state that online text, images, audio and video may be third-party copyrighted, BL-owned, public domain or Creative Commons-licensed. For content marked public domain, BL says it believes the material is public domain in most territories, but expressly disclaims a warranty against third-party rights and makes the user responsible for checking copyright and other use conditions. For content marked Creative Commons, the terms describe reuse for non-commercial purposes with acknowledgement of BL or the relevant third-party owner; this is not a general commercial-training permission. Other content is governed by the relevant rights-holder licence.

The same website terms prohibit creating a database from material downloaded or otherwise obtained from the website unless expressly permitted on the website or in writing, and prohibit commercial use absent permission. These site-wide conditions must be read alongside the rights label on the exact object and any service-specific terms.

Separate Reader Services terms prohibit commercial reuse of content issued to a reader unless BL has expressly authorised it in writing. Remote-access e-resources cannot be systematically or programmatically downloaded; redistribution, repurposing, resale or republication requires prior written permission from the relevant provider. These reader terms and third-party e-resource licences are not suitable acquisition routes for a bulk training corpus.

### 143.2 Disposition

- Individual online items explicitly marked public domain: **CONDITIONAL**, with item-level confirmation, territorial review, third-party/privacy checks, and review of any applicable website/service conditions before use.
- Individual items carrying Creative Commons labels: **HOLD / EXCLUDE from commercial training** under the current general BL website terms unless the exact asset licence and any third-party grant independently and expressly authorise the intended commercial reuse.
- BL-authored text and metadata: **HOLD / CONDITIONAL** until the exact dataset, fields and applicable public-sector information licence or written reuse permission are identified. Do not infer that all BL-authored website text is open data.
- Licensed e-resources, subscription content, reader-issued materials and content supplied under non-commercial or research-only conditions: **EXCLUDE** from bulk training absent prior written permission from the relevant provider and BL where required.
- Systematic/programmatic e-resource extraction, website-derived database creation, and commercial reuse not expressly permitted: **EXCLUDE** under the reviewed terms.
- Third-party, donor-restricted, sensitive personal, privacy/publicity and other rights-restricted materials: **HOLD / EXCLUDE** until cleared.
- BL name, marks and branding: **EXCLUDE** from model branding or endorsement claims absent permission.

### 143.3 Suitability and controls

The BL holds broad and valuable literature, newspapers, manuscripts, research publications and other collections, but access and rights are fragmented across online item labels, service terms, donor/third-party rights and e-resource contracts. The general website terms create an additional obstacle to building a database from website content. Do not treat a public-domain badge as resolving all non-copyright restrictions. For any future candidate, retain item identifier, creator, source URL, collection, rights label and exact terms version, territorial status, provenance, third-party flags, and written permission if relied upon. Bulk e-resource acquisition is not approved by this audit.

## 144. Bibliothèque nationale de France (BnF) and Gallica

### 144.1 Metadata versus digitised documents and AI use

BnF's API and datasets portal distinguishes metadata from digitised library documents. Metadata are made available under the French Open Licence (Licence Ouverte / Etalab), free for all types of reuse, including commercial reuse, subject to source citation. The technical page for each API or dataset specifies the applicable licence; partner-supplied APIs or datasets can carry different terms.

Gallica's separate content terms state that most digitised documents are reproductions of public-domain works from BnF collections. Non-commercial reuse is free with source attribution. Commercial reuse of these digitised contents is paid and requires a licence. Third-party copyrighted documents and reproductions from partner libraries have separate rights-holder or partner terms.

Crucially, Gallica's current terms expressly address AI projects: use of Gallica documents and data, including OCR, metadata and digitised resources, for AI data processing (including data mining) or generative AI is free only for non-profit academic scientific research, subject to source attribution. Other AI uses are paid and require authorisation and a licence. This is directly relevant to model training and must not be bypassed by relying on a general public-domain label or API availability.

Gallica's API catalogue exposes metadata, document structure, full text and OCR (including ALTO XML), images and IIIF manifests. The API documentation explicitly warns that technical access does not determine legal reuse rights. The BnF API portal says large corpus projects may use datasets or harvesting services, but the rights conditions remain separate.

### 144.2 Disposition

- BnF catalogue/API metadata expressly covered by the French Open Licence / Etalab: **CONDITIONAL / high-priority metadata candidate**, preserving source attribution and exact dataset/API-specific licence. Partner-supplied datasets require their own licence check.
- Gallica digitised documents, full text and OCR used for AI training, data mining or generative AI: **HOLD / EXCLUDE from commercial or non-academic training absent a specific paid licence and authorisation from BnF and any other rights holders**. The free AI-use route is expressly limited to non-profit academic scientific research.
- Public-domain Gallica documents outside an AI-training use case: **CONDITIONAL only within the stated reuse terms**; the public-domain status of the underlying work does not override Gallica's separate conditions for its digital content and AI uses.
- Third-party copyrighted documents and partner-library reproductions: **EXCLUDE / HOLD** pending rights-holder or partner permission; BnF cannot grant rights it does not own.
- Partner-provided APIs, datasets, sound recordings and other special categories: **HOLD / CONDITIONAL by exact dataset and licence**. Some partner-supplied sound-recording data are expressly excluded from substantial commercial exploitation.
- BnF/Gallica names, logos and marks: **EXCLUDE** from model branding absent written permission.

### 144.3 Suitability and controls

BnF's open metadata is a useful candidate for bibliographic and entity grounding, while Gallica's OCR and digitised text are potentially rich historical French-language material but are not cleared for commercial AI training by the general public-domain status. Keep the metadata and document/OCR layers separate. Record BnF dataset/API identifier, version, exact licence, source citation, partner provenance, Gallica ARK, document-level rights label, OCR/text origin, retrieval date and checksum. Follow the current API quotas and technical guidance; do not interpret access to OCR, IIIF or OAI-PMH as a reuse permission.

## Cross-source controls and acquisition gate

1. Separate aggregator metadata from linked cultural objects, editorial pages, digitised documents, OCR/transcriptions, images and media.
2. Preserve exact item-level rights statements, licence URI/version, source institution, provenance and original record link; do not promote a portal-level statement to all records.
3. Treat Rights Statements Consortium labels as descriptive rights information, not licences; determine whether the underlying label affirmatively grants reuse.
4. For BL and BnF, do not use non-commercial, academic-only or research-only permissions as commercial model-training permission.
5. Record database rights and website/service terms separately from copyright in each underlying work.
6. Exclude or hold personal, sensitive, culturally restricted, donor-restricted, third-party and partner-supplied content until its status is resolved.
7. No source in this audit is approved for acquisition or training, and none has been assigned to train, validation, dev or final held-out splits.

## Official sources reviewed

- Europeana, [Terms of Use](https://www.europeana.eu/en/rights/terms-of-use).
- Europeana, [Usage Guidelines for Metadata](https://www.europeana.eu/en/rights/usage-guidelines-for-metadata).
- Europeana PRO, [Understanding the rights statements used by Europeana](https://pro.europeana.eu/page/available-rights-statements).
- Europeana PRO, [How to select an accurate rights statement](https://pro.europeana.eu/page/selecting-a-rights-statement).
- British Library, [Terms and Conditions](https://www.bl.uk/terms).
- British Library, [On Demand](https://www.bl.uk/services/on-demand).
- BnF, [Portail BnF API et jeux de données](https://www.bnf.fr/fr/portail-bnf-api-et-jeux-de-donnees).
- BnF, [Conditions d'utilisation de Gallica](https://gallica.bnf.fr/accueil/fr/html/conditions-dutilisation-de-gallica).
- BnF, [Catalogue des API de Gallica](https://api.bnf.fr/fr/catalogue-des-api-de-gallica).
- BnF, [Conditions d'utilisation et quotas des API Gallica](https://api.bnf.fr/fr/conditions-dutilisation-et-quotas-des-api-gallica).

**Research date:** 2027-01-01. Rights pages, terms and API specifications can change; re-check the exact source, item and licence at any future acquisition date.
