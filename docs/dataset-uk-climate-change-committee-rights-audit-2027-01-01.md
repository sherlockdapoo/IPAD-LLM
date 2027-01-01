# UK Climate Change Committee (CCC) publications — rights, provenance and corpus-suitability audit (2027-01-01)

## Scope

This audit covers the Climate Change Committee's own website publications, with emphasis on statutory progress reports, carbon-budget advice, adaptation reports and methodological frameworks. It distinguishes CCC website text from photography, images, third-party contributions, supporting research produced by external suppliers and separately published datasets. It does not treat every file linked from a CCC publication page as one rights-cleared corpus.

## Licence and rights evidence

The CCC's official [Copyright, terms and conditions](https://www.theccc.org.uk/copyright-terms-conditions/) page states that website material is licensed under the Open Government Licence v3.0 unless otherwise stated. It permits material (other than logos and photography) to be reproduced free of charge in any format or medium if reproduced accurately. The same page expressly excludes identified third-party material from CCC's permission, states that all photographs and images are copyright-protected with all rights reserved, and requires express permission for those images. The site terms are governed by the laws of England and Wales.

OGL v3.0 grants a worldwide, royalty-free, perpetual, non-exclusive right to use information expressly made available under it, including copying, distributing, adapting and commercial exploitation, subject to attribution and exclusions. The CCC's explicit website-level OGL statement is stronger evidence than assuming that every statutory/public-body report is Crown copyright. Preserve the exact CCC notice and the OGL version applicable at the time of the pinned snapshot. Do not assume that every linked attachment, commissioned research report, dataset or embedded asset is covered by the website default: each item may state a different rights holder or licence.

## Publication inventory and content characteristics

The CCC describes itself as the UK's independent statutory adviser on emissions reduction and climate adaptation. Its official website lists recurring publication families:
- annual progress reports on reducing emissions, published since 2009 under the Climate Change Act reporting cycle;
- progress reports on adapting to climate change (the website describes a biennial cycle);
- carbon-budget advice and associated methodology/technical reports;
- country-specific reports and advice for Scotland, Wales and Northern Ireland;
- monitoring frameworks, letters, supporting research and supplementary analysis.

Examples inspected:
- [Progress in reducing emissions — 2026 report to Parliament](https://www.theccc.org.uk/publication/progress-in-reducing-emissions-2026-report-to-parliament/) (published 24 June 2026), a statutory report with an online HTML version and downloadable PDF. The CCC says footnotes are removed from the online version and directs readers to the PDF for the footnoted version.
- [Progress in reducing emissions — 2025 report to Parliament](https://www.theccc.org.uk/publication/progress-in-reducing-emissions-2025-report-to-parliament/), with chapter structure, recommendations, policy assessments, endnotes and supporting documents. The web page also points to a separate charts/data file.
- [The Seventh Carbon Budget](https://www.theccc.org.uk/publication/the-seventh-carbon-budget/) (published 26 February 2025), statutory advice for the 2038–2042 budget period.
- [Supplementary analysis of the Seventh Carbon Budget](https://www.theccc.org.uk/publication/supplementary-analysis-of-the-seventh-carbon-budget/) (published 11 March 2026), which links a report and a separate charts/data download.

The inspected publication catalogue exposes a long-running, paginated archive and category pages, but the reviewed official pages did not establish a comprehensive bulk full-text export, stable public API, complete machine-readable inventory, total corpus count, byte size or token count. A list of publication links is not a rights-cleared bulk corpus.

## Rights-aware corpus boundary

A future candidate should be limited to original CCC-authored explanatory and analytical text explicitly covered by the website OGL notice, with item-level exceptions applied. Required controls:
1. Exclude all photography, images, logos and image-only charts/figures unless a separate explicit reusable licence is recorded. CCC's site statement reserves rights in all photographs and images.
2. Exclude third-party material identified in a report, including quoted text, commissioned research, external maps, data visualisations, photographs, tables, datasets and reproduced reports, unless the exact rights are independently established.
3. Treat supporting research separately from CCC-authored statutory reports. A report commissioned from an external consultancy or research group may carry the supplier's own copyright/licence even when linked from a CCC page.
4. Keep CCC narrative HTML and PDF as linked representations of the same report. The online HTML can omit footnotes/endnotes; use the PDF as the source of footnoted text only after extraction quality and image/table rights are checked. Do not ingest both renditions as separate examples.
5. Preserve report title, publication family, date, statutory purpose, country focus, authoring body, source URL, retrieval time, file version, exact licence notice and linked supporting-document lineage.
6. Keep reports, letters, monitoring frameworks, supplementary research, charts/data files and other datasets in separate data classes. Do not mix third-party raw data or contractor models into the narrative-text corpus.
7. For charts/data, retain provenance to the original data provider and its licence. A CCC-hosted spreadsheet is not automatically a grant of rights in every underlying dataset.
8. Preserve the evolving status of monitoring frameworks and updated pages. Pin a dated snapshot and record update dates rather than overwriting prior versions.
9. Screen for personal data and sensitive information in consultation submissions, case studies, stakeholder quotations and other embedded content. OGL does not itself license personal data.
10. Evaluate HTML/PDF extraction, footnote order, tables, appendices, OCR, repeated boilerplate, duplicated revisions, topical balance and temporal coverage before a future pilot.

## Screening decision

**CONDITIONAL — high-priority UK climate-policy and technical explanatory-text candidate.** The CCC explicitly licenses website material under OGL v3.0 unless otherwise stated, allowing commercial reuse and adaptation subject to attribution and the licence exclusions. The source has recurring, substantial statutory reports and a clear publication taxonomy. It is a promising bounded source for climate science, policy, energy, adaptation and public-sector analysis.

This is not approval for a full-site crawl or indiscriminate attachment download. The candidate boundary is CCC-authored textual content whose applicable OGL notice is verified, excluding all photography/images, logos, third-party contributions, supplier-owned supporting research and data without independent rights evidence. No bulk corpus route or complete inventory has been established. A later approved pilot should pin a small, well-provenanced set of reports and measure extraction quality before any wider acquisition.

## Actions not taken

No CCC API, catalogue export or bulk download was used; no report, PDF, HTML, chart, dataset or sample was downloaded; no account was created; no licence acceptance, permission request or rights-holder contact was made; no source was acquired, processed, approved or assigned to a split. No model, tokenizer, application, training or infrastructure changes were made.
