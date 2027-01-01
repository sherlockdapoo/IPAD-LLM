# UK Food Standards Agency (FSA) publications, research and data rights audit — 2027-01-01

**Preliminary disposition: CONDITIONAL — high-priority UK public-sector explanatory and research-text candidate, restricted to individually verified FSA-authored/Crown-owned text with an applicable Open Government Licence (OGL) notice. No source is approved for acquisition or training.**

## Scope and source classes

This audit separates:
1. FSA-authored explanatory pages and official guidance on food.gov.uk;
2. individual FSA reports and publications carrying Crown copyright/OGL notices;
3. research outputs hosted by the FSA Research and Evidence platform;
4. third-party or jointly produced research hosted or commissioned by FSA;
5. FSA Data Catalog datasets and food-hygiene ratings information/services;
6. logos, stock photography, charts, illustrations and other embedded third-party material.

Hosting, cataloguing, funding or linking a work does not by itself establish that FSA owns all copyright in it.

## Rights findings

### FSA website and Crown material

The current food.gov.uk terms state that material featured on the FSA website is Crown copyright unless otherwise indicated. They separately identify food-hygiene ratings information and services as subject to OGL and reserve FSA branding and Food Hygiene Rating Scheme imagery/trademarks. The FSA's dedicated copyright page for FSA Link expressly permits reuse of website information under OGL, excluding logos and images, and warns that many stock photographs are not Crown-owned.

Individual FSA publications provide stronger item-level evidence. Reviewed examples from 2021–2025 display Crown copyright and expressly state that the publication is licensed under OGL v3.0 except where otherwise stated, with third-party copyright material requiring separate permission. The FSA's own Safer Food, Better Business reuse guidance also identifies OGL reuse conditions and excludes third-party photographs and FSA logos. Its separate adaptation/branding rules are specific to that resource and should not be generalised to every FSA publication.

**Disposition:** CONDITIONAL for exact FSA-authored/Crown-owned page or publication text where the page or work's applicable OGL notice is captured. Do not rely on the broad Crown-copyright statement alone where the intended use depends on a specific OGL grant; retain the exact item-level notice.

### Research and Evidence platform

The FSA Research and Evidence platform publishes research outputs and supporting evidence. Its author guidance describes publication and accessibility processes, but platform presence is not a blanket content licence. Individual report PDFs and article pages must be checked for their own copyright holder, licence, co-funders, publisher terms and third-party material.

Examples show why item-level checks matter:
- An FSA consumer-research report carries Crown copyright and an OGL v3.0 notice, excluding logos and third-party content.
- A 2024 FSA research report similarly carries Crown copyright/OGL v3.0 with third-party exclusions.
- A research article hosted on the platform identifies Fera Science Ltd. as copyright holder and states that reproduction is restricted. This is not cleared by FSA hosting or commissioning.

**Disposition:** CONDITIONAL for exact reports where the document itself confirms FSA/Crown ownership and an applicable OGL licence. HOLD or EXCLUDE third-party-owned, contractor-owned, publisher-owned, jointly authored or unclear-rights reports until their own licence expressly permits the intended use. An “open access” label or freely downloadable PDF is not enough.

### FSA Data Catalog and food-hygiene ratings

The FSA Data Catalog is a discovery catalogue of structured datasets, and individual dataset pages state a licence and downloadable file formats. The catalogue includes a mixture of CSV, spreadsheets, PDFs and explanatory documents; a dataset-level OGL label must not be treated as a licence for unrelated narrative pages or linked external content.

Food-hygiene ratings information and services have their own OGL terms and update/currency requirements. The associated imagery and FSA/FHRS marks are separately protected; the FSA warns against misleading presentation and requires current ratings or a clear update date. This operational ratings dataset is not a natural-language corpus and should remain separate from narrative text.

Survey microdata, complaints, incident notifications, staff/operational records, business/person identifiers and any other potentially identifying or sensitive records are **HOLD/EXCLUDE from the language-text corpus**. A public OGL label does not remove privacy, confidentiality, data-protection, re-identification or data-minimisation obligations. Structured datasets should be assessed under a separate data-use policy rather than folded into the prose corpus.

## Candidate taxonomy

| Material | Preliminary disposition | Boundary |
|---|---|---|
| FSA-authored food.gov.uk explanatory pages and guidance | **CONDITIONAL** | Capture exact Crown/OGL notice; exclude third-party media, logos and page-specific exceptions. |
| FSA reports and publications carrying Crown copyright/OGL v3.0 | **CONDITIONAL — high priority** | Verify the exact PDF/document notice, authorship, edition, co-funders, third-party content and attribution. |
| FSA Research and Evidence platform outputs | **CONDITIONAL by work** | The platform is a publication channel, not a blanket licence. Verify copyright holder and licence on each work. |
| Contractor, university, publisher or third-party-owned reports | **HOLD / EXCLUDE** | Require a separate licence that covers the intended reuse; FSA hosting/funding is insufficient. |
| FSA Data Catalog metadata | **Separate metadata class** | Verify metadata terms; do not infer rights in linked datasets or documents. |
| Structured FSA datasets | **Not a prose-corpus default** | Review each dataset licence, provenance, privacy, confidentiality, granularity and permitted purpose separately. |
| Food Hygiene Rating Scheme ratings data | **Separate structured-data candidate** | OGL applies to ratings information/services; preserve freshness and avoid protected imagery/marks or misleading representation. |
| FSA/FHRS logos, trademarks, stock photographs and third-party images | **EXCLUDE** | Separate rights and trademark controls apply. |
| Survey microdata, complaint/incident records, staff/operational records or identifiable business/person data | **HOLD / EXCLUDE from language-text corpus** | Privacy, confidentiality, re-identification and purpose limitations need separate review even where an OGL label is displayed. |

## Discovery, formats and corpus readiness

- The FSA Data Catalog exposes a paginated catalogue with dataset descriptions, issue/modified dates, update periods, licence labels and downloadable resources. It is a structured-data discovery surface, not a complete full-text publication inventory.
- The FSA Research and Evidence site publishes report/article records, abstracts and downloadable resources. No comprehensive machine-readable inventory of all FSA-authored narrative text, stable bulk full-text export, complete English-only snapshot, total prose count or token count was established in this review.
- FSA publication PDFs commonly provide a document-level Crown copyright/OGL notice near the front or back matter. Preserve that page as rights evidence with the exact document hash.
- Retain report/project reference, title, authors, commissioning/funding bodies, copyright holder, publication/revision date, edition, DOI/ISBN where present, source URL, document format, exact licence/version, attribution text, third-party exclusions and links between HTML/PDF renditions.
- Keep revised guidance and successive annual/research reports versioned. Do not collapse materially different editions or duplicate an HTML page and its PDF rendition as independent training examples.
- Keep the UK-wide FSA remit distinct from Food Standards Scotland and devolved/partner bodies; a joint report's cover-page logos or shared subject matter do not establish one agency's ownership of every component.
- Research reports may contain tables, charts, photographs, quotations, commissioned analysis and appendices. Review components individually; the OGL notice does not clear third-party inclusions.

## Project decision and controls

1. Retain FSA-authored explanatory text and individually verified OGL reports as a **CONDITIONAL** candidate family, not an approved corpus.
2. Prioritise narrative reports/guidance only after exact work-level rights, provenance and version evidence are recorded.
3. Do not treat the Data Catalog's structured datasets as prose by default. Keep them in a separate future data track with independent privacy and licence screening.
4. Exclude FSA/FHRS branding, stock photographs, third-party media, contractor/publisher-owned text without a compatible item-level grant, and unclear co-authored works.
5. OGL v3.0 supports broad reuse subject to its terms, but this audit does not determine all legal questions concerning LLM training, model weights or downstream distribution. Those require qualified legal review for the project's precise workflow.
6. Apply the project's privacy, provenance, quality, deduplication, contamination and split-isolation controls before any future acquisition or inclusion decision.

No FSA account, API, catalogue export, dataset download, report/PDF/HTML download, sample, contact, permission request, licence acceptance, acquisition, processing, approval or split assignment was performed. No model, tokenizer, application, training, evaluation or infrastructure change occurred.

## Official evidence

- FSA website terms and conditions: https://www.food.gov.uk/print/pdf/node/416
- FSA Link copyright notice (last modified 21 July 2026): https://fsalink.food.gov.uk/article/1513/Copyright
- FSA Research and Evidence — For Authors: https://science.food.gov.uk/for-authors
- FSA Research and Evidence — Engage with our research: https://science.food.gov.uk/pages/1089-engage-with-our-research
- FSA Data Catalog: https://data.food.gov.uk/catalog
- Food Hygiene Ratings terms and conditions: https://ratings.food.gov.uk/terms-and-conditions
- Example FSA Crown/OGL publication (Our Food 2023): https://www.food.gov.uk/sites/default/files/media/document/Our%20Food%202023%20Report__Accessible_1.pdf
- Example FSA Research and Evidence report with Crown/OGL notice: https://science.food.gov.uk/article/126683.pdf
- Example FSA-hosted third-party-owned research item (Fera copyright notice): https://science.food.gov.uk/article/157504-turmeric-survey

Research performed from public official policy, catalogue and publication pages only. No FSA content or data was downloaded or copied.
