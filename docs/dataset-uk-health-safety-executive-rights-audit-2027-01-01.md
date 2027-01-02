# Health and Safety Executive (HSE) publications and research text rights audit — 2027-01-01

**Preliminary disposition: CONDITIONAL — high-priority UK public-sector technical and explanatory-text candidate, limited to exact HSE-authored/Crown-owned items carrying an applicable Open Government Licence (OGL) or item-specific compatible Creative Commons notice. No source is approved for acquisition or training.**

## Scope

This review covers HSE website text, official guidance and publication text, HSE Research Reports, Insight Research, and HSE-led peer-reviewed research papers. It does not clear every item hosted, sold, linked or catalogued by HSE or HSE Books. HSE publications are a mixed estate: HSE/Crown-owned text, publisher/co-publisher material, contractor/partner contributions, third-party media and separately licensed articles may appear together.

## Rights findings

HSE's official copyright page says website information is Crown-owned unless otherwise indicated and permits reuse of Crown material under the Open Government Licence. It provides a preferred acknowledgement: “Contains public sector information published by the Health and Safety Executive and licensed under the Open Government Licence”. The same page excludes the HSE logo and warns that some images, illustrations and multimedia are not Crown-owned and require separate permission.

For physical products, HSE says Crown-owned information may be reused under the OGL, but expressly excludes the “Health and Safety Law: what you need to know” poster suite. The HSE Books copyright page separately states that the majority of products on its website can be reused under Open Government Licensing, while identifying the Accident Book and the Law Poster as not licensable for third-party reuse. Some DVDs are owned by a consortium/film producer, not HSE; a small number of multimedia products have separate rights. Apply the exact item and component notices rather than assuming that every product on the HSE Books platform is OGL.

HSE's science and research FAQ states that the majority of HSE-authored publications are Crown copyright and their reuse is governed by OGL. It says HSE-led peer-reviewed journal papers and comparable conference proceedings have been made open access since 1 January 2014 wherever the publisher offers that option, and that open-access articles are distributed under a Creative Commons Attribution licence. HSE's 2025–26 research-integrity statement further says all HSE Research Reports and Insight Research published on the HSE website are open access, and that publications where HSE is sole or lead funder are Crown copyright. Jointly funded, contractor-produced and publisher-hosted works still need exact rights-chain verification.

OGL permits commercial reuse subject to its attribution, accuracy and other conditions. However, the licence does not grant rights in third-party content, and its general reuse terms do not themselves resolve every legal question about model training, transformed datasets, model weights or downstream distribution. Treat this as a candidate for further legal review, not blanket AI-training clearance.

## Candidate classes and boundaries

| Material class | Preliminary disposition | Required boundary |
|---|---|---|
| HSE-authored website explanatory text with applicable Crown/OGL notice | **CONDITIONAL** | Preserve exact page and notice; exclude third-party material, images, logos and personal data. |
| HSE Research Reports and Insight Research published on HSE's site | **CONDITIONAL — high priority** | Verify HSE/Crown ownership, exact report version and any contractor/partner/third-party contributions. |
| HSE official guidance and publication text | **CONDITIONAL by exact item** | Confirm the publication itself carries OGL/Crown notice; do not infer rights from the catalogue or hosting platform. |
| HSE-led peer-reviewed papers/conference proceedings | **CONDITIONAL by article** | Verify the publisher's actual CC BY licence and article-level third-party exclusions; “open access” alone is not a licence. |
| HSE Books product pages and catalogue metadata | **Not a substitute for the underlying work** | The TSO site wrapper has its own terms; the publication's own rights notice controls its text. |
| HSE Law Poster suite and Accident Book | **EXCLUDE** | HSE/HSE Books explicitly state these are not licensed for third-party reuse. |
| Third-party images, illustrations, multimedia, consortium films and non-Crown content | **EXCLUDE unless separately cleared** | OGL on surrounding text does not transfer rights in these components. |
| HSE logo and protected marks | **EXCLUDE** | Prior written permission is required for logo reuse; branding is not corpus text. |

## Discovery, format and provenance

- HSE provides topic-based explanatory pages and a publication catalogue. Its research pages link annual science/publication lists as PDF files, with listed years including 2015–2025 and a 2026 listing visible in current search results. These lists are discovery aids, not a verified bulk full-text export.
- HSE's “publications to help you interpret the law” page provides a sortable list of selected publications with title, reference, year and ISBN, and states that the list is updated as publications are withdrawn or revised. It is not a complete full-text corpus inventory.
- HSE Books exposes a paginated product catalogue and individual publication files. Its own copyright page says only the majority of products are reusable under OGL and records exceptions.
- The reviewed public pages do not establish a complete machine-readable full-text inventory, stable bulk text endpoint, complete English-only corpus snapshot, total text count or token count.
- Preserve the publication reference (for example, report series/code), title, authoring/funding bodies, publication and revision dates, edition, ISBN/DOI where present, canonical source URL, exact rights notice, OGL/CC BY version, source format and component-level exclusions.
- Treat HTML/PDF/ePub/print versions as related renditions, not separate training examples. Keep superseded editions and revised guidance distinct and versioned; do not silently merge revisions.
- HSE materials include legal/regulatory guidance and technical research. Any later text selection must be screened for currency, jurisdiction, source authority, safe educational context and non-operational scope; this audit does not select or reproduce technical instructions.

## Project decision and controls

1. Retain HSE as a **CONDITIONAL** source family, not an approved corpus.
2. Limit any future candidate to individually verified HSE-authored/Crown-owned text under an exact OGL notice, or article-level CC BY content with verified publisher terms.
3. Exclude third-party media, logos, non-Crown components, the explicitly excluded poster/Accident Book products, and any item with unclear authorship or rights.
4. Require qualified legal review of whether the precise OGL/CC BY rights support the project's ML training, processing, model-weight and downstream distribution workflow.
5. Keep research reports, guidance, peer-reviewed articles and catalogue metadata as separate source types. Protect evaluation material and apply the project's privacy, provenance, quality, deduplication and split-isolation gates before any later approval.

No HSE account, API, catalogue export, report/PDF/HTML download, sample, contact, permission request, licence acceptance, acquisition, processing, approval or split assignment was performed. No model, tokenizer, application, training, evaluation or infrastructure change occurred.

## Official evidence

- HSE Copyright: https://www.hse.gov.uk/help/copyright.htm
- HSE Science and Research FAQs: https://www.hse.gov.uk/research/faqs.htm
- HSE research-integrity statement 2025–2026: https://www.hse.gov.uk/research/statement-of-compliance.htm
- HSE Books Copyright: https://books.hse.gov.uk/copyright
- HSE science and research publications by year: https://www.hse.gov.uk/research/other-publications.htm
- HSE publications to help interpret the law: https://www.hse.gov.uk/legislation/legalpublications.htm
- Open Government Licence v3.0: https://www.nationalarchives.gov.uk/doc/open-government-licence/version/3/

Research performed from public official policy, catalogue and publication-information pages only. No HSE publication content was downloaded or copied.
