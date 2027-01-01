# UK Natural England publications and evidence-catalogue rights audit — 2027-01-01

## Scope and disposition

**CONDITIONAL — high-priority UK environmental-science and policy-text candidate, limited to exact Natural England publications that carry an applicable OGL v3.0 notice and whose text/components are owned or licensed for reuse.** Natural England's publication scheme and Access to Evidence catalogue are useful discovery surfaces, but neither establishes that every linked item is covered by one blanket licence. The Access to Evidence catalogue explicitly includes studies commissioned by Natural England and its founding organisations, alongside site-specific material; commissioning, hosting or cataloguing alone does not establish that Natural England owns every contributor's text.

## Publication rights and evidence

- Natural England publications can carry an explicit OGL v3.0 statement. For example, the 2020 publication *Building Partnerships for Nature's Recovery* states that the publication is issued under OGL v3.0, while separately warning that Natural England photographs are only available for non-commercial purposes and that maps/data are governed by separate guidance.
- A 2024 Natural England evidence report (NECR570) similarly states that the publication is under OGL v3.0, but its notice separately restricts Natural England images/photographs to non-commercial use and directs readers to separate map/data guidance.
- These examples support a **per-publication** route, not an assumption that all catalogue records or all embedded content inherit OGL. Capture the complete copyright page and every separate credit/rights statement for each candidate.
- Natural England's publication scheme lists the evidence register, geographic datasets, image library and Access to Evidence catalogue as distinct information classes. The image library is expressly described as non-commercial only. Keep image and media rights separate from the surrounding publication prose.

## Access to Evidence catalogue

The Access to Evidence catalogue says it provides access to evidence used by Natural England, including studies commissioned by Natural England and its founding organisations, as well as site-specific information. Other publications (guidance, consultations, forms and corporate reports) are available through GOV.UK. It exposes recent records and an RSS feed; reviewed records include publication identifiers such as NE810 and separate PDF downloads (including a separate bibliography). The reviewed catalogue landing page did not establish a complete downloadable English full-text corpus, a stable bulk export, corpus size or token count.

For a later approved pilot, treat catalogue records as discovery metadata only until each linked publication is individually rights-screened. Keep a parent publication record linked to each PDF, bibliography, annex, supplementary dataset, map and image. Do not assume that the bibliography or appendices share the main report's licence.

## Maps, geographic datasets and imagery — separate classes

Natural England's maps/data guidance, last updated 23 October 2026, states that it publishes data under OGL where possible, with source acknowledgement from metadata. Where third-party intellectual-property rights prevent OGL, data may instead be published under the Non-Commercial Government Licence or a bespoke licence; those alternatives may restrict commercial use or access to certain users. The guidance also says the former Natural England Terms of Use has been discontinued and that records still referring to it should now use the Non-Commercial Government Licence.

Consequently:
- **OGL geographic datasets:** conditional only at exact dataset-record level, with metadata attribution, provenance and third-party rights checked.
- **Non-Commercial Government Licence / bespoke datasets:** exclude from the project's commercial-capable corpus policy unless a separately verified compatible grant exists.
- **OS, NERC/UKCEH, partner, contractor and other third-party data:** not cleared merely because Natural England hosts or displays the map. Preserve each provider's attribution and licence boundary.
- **Natural England photographs and image-library assets:** exclude from commercial training unless a separate compatible licence is evidenced; the reviewed publication notices expressly reserve non-commercial-only image use.
- **Logos, marks and branding:** exclude from corpus payloads.

## Candidate classes

| Class | Disposition | Gate |
|---|---|---|
| Natural England-authored narrative publications, evidence reports, guidance and corporate reports | **CONDITIONAL** | Exact document-level OGL v3.0 notice, rights-holder/authorship, attribution, version/date and third-party exclusions. |
| Commissioned research and catalogue records | **HOLD pending rights-chain evidence** | Identify authors, contractors, funders, co-authors and any publisher rights. Catalogue presence or commissioning does not alone establish reusable copyright. |
| Bibliographies, appendices, annexes and supplementary files | **CONDITIONAL by component** | Verify whether each file is covered by the main notice and whether cited abstracts, maps, images or third-party extracts have separate rights. |
| Geographic datasets and maps | **Separate structured/geospatial track** | Dataset-level OGL, Non-Commercial Government Licence or bespoke licence must be recorded exactly. Do not infer rights from a report's OGL notice. |
| Natural England photo library and photographs | **EXCLUDE from commercial-capable corpus absent separate grant** | Official scheme and publication notices say image use is non-commercial only. |
| Third-party/partner material and visual assets | **HOLD/EXCLUDE by component** | Verify rights-holder and exact licence; exclude uncleared material. |

## Required provenance fields

Preserve issuing body; publication identifier/catalogue code; title; author/editor and contributor list; contractor/funder/commissioning status; publication/revision date; exact copyright holder; full OGL version and notice text; required attribution; source URL; PDF/HTML/bibliography/annex relationships; language; third-party page/figure/table/image credits; map/data licence and provider; supersession/correction status; and privacy/confidentiality screening. Maintain a separate asset-level ledger for images, maps, datasets and supplementary files.

## Recommendation

Keep Natural England as a **CONDITIONAL high-priority source for individually verified OGL narrative publications**. Start any future pilot with self-contained reports whose copyright page expressly names Natural England and OGL v3.0, then apply third-party and personal-data checks. Do not ingest the evidence catalogue wholesale, commissioned studies without rights-chain evidence, Natural England photographs, or non-commercial/bespoke geospatial datasets. The OGL's suitability for model training, checkpoints/weights and downstream distribution still requires qualified legal review; this is preliminary screening, not legal advice or final clearance.

## Official sources reviewed

- Natural England Publication Scheme: https://www.gov.uk/government/organisations/natural-england/about/publication-scheme
- Natural England Access to Evidence catalogue: https://publications.naturalengland.org.uk/
- Example 2020 OGL v3.0 publication, *Building Partnerships for Nature's Recovery*: https://assets.publishing.service.gov.uk/media/5f7c9ba4d3bf7f2d4df83af9/Natural-England-building-partnerships-for-natures-recovery.pdf
- Example 2024 OGL v3.0 publication, NECR570: https://nsip-documents.planninginspectorate.gov.uk/published-documents/EN070009-001397-H2T%20DCO%208.17%20Applicant%27s%20Responses%20to%20D2%20submission.pdf
- How to access Natural England's maps and data (last updated 23 October 2026): https://www.gov.uk/guidance/how-to-access-natural-englands-maps-and-data
- Natural England social media use / Flickr photo-library terms: https://www.gov.uk/government/organisations/natural-england/about/social-media-use
- Example current catalogue record NE810 (published 11 December 2026): https://publications.naturalengland.org.uk/publication/4674097102192640

## Acquisition and processing status

No Natural England account, API call, catalogue export, publication/PDF/HTML download, map/data download, sample, contact, permission request, licence acceptance, acquisition, processing, approval or split assignment occurred. No training, evaluation, model, tokenizer, application or infrastructure changes were made.
