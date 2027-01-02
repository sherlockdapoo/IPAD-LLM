# UK Office for Budget Responsibility (OBR) publications — rights, provenance and corpus-suitability audit (2027-01-01)

## Scope

This audit covers OBR-authored publications and related material on the OBR website, with emphasis on Economic and Fiscal Outlook (EFO) reports, Fiscal Risks and Sustainability reports, Forecast Evaluation Reports, Welfare Trends reports, brief guides/explainers and the accompanying forecast datasets. It distinguishes narrative analysis from spreadsheets, charts, source data, presentation files and external material. It does not treat all files on the website as a single homogeneous corpus.

## Rights and licence evidence

The OBR's official [Copyright page](https://obr.uk/legal-pages/copyright/) states: "You may use and re-use the information featured on this website (not including logos) free of charge in any format or medium, under the terms of the Open Government Licence." This is an express site-level OGL statement and is the principal rights basis for OBR website material, subject to any item-specific notice and OGL exclusions.

Recent official report PDFs independently display Crown copyright and an explicit OGL v3.0 notice, with a warning that identified third-party copyright material requires permission. Examples include:
- [Economic and Fiscal Outlook — October 2026](https://obr.uk/economic-and-fiscal-outlooks/), whose report page links the full report, chapters, chart/table spreadsheets, detailed forecast tables, devolved forecasts and supplementary documents.
- [Fiscal Risks and Sustainability — July 2025](https://obr.uk/download/fiscal-risks-and-sustainability-report-july-2025/), whose report notice states Crown copyright 2025 and OGL v3.0 except where otherwise stated, with third-party rights reserved.
- [Forecast Evaluation Report — July 2025](https://obr.uk/download/forecast-evaluation-report-july-2025/), also carrying a Crown copyright/OGL v3.0 notice and third-party exclusion.

OGL v3.0 permits worldwide, royalty-free, perpetual, non-exclusive commercial and non-commercial reuse and adaptation of the information expressly covered by it, subject to attribution and exclusions. Preserve the OBR attribution and licence link, exact item-level notice, and any exceptions. OGL does not grant rights in third-party content that OBR cannot license, personal data, logos or other excluded material.

## Publication families, formats and access

The OBR's official publication taxonomy includes:
- Economic and Fiscal Outlooks (EFOs), with recurring forecast vintages;
- Fiscal Risks and Sustainability;
- Forecast Evaluation Reports;
- Welfare Trends Reports;
- Monthly Public Finance releases;
- Brief guides and explainers;
- box sets and other specialist publications.

The current EFO archive includes a sequence of forecast vintages extending back at least to 2010 in the indexed archive, with earlier material and other publications available through the publication catalogue. The October 2026 EFO page provides a substantial report with foreword, executive summary, economic outlook, policy measures, receipts, expenditure, fiscal aggregates, uncertainty and annex tables. It links chapter-level spreadsheets, a charts-and-tables ZIP, detailed forecast tables, supplementary updates and presentations. The OBR Data page separately lists datasets such as forecast revisions, policy risks and a historical public finances database covering 300 years of tax, spending, borrowing and debt.

This creates two distinct potential corpus classes:
1. **Narrative OBR-authored text** — reports, chapters, methodology, explanations, forecast commentary and policy-risk discussion.
2. **Structured forecast data** — spreadsheets, time series, chart data and historical public-finance tables, which require separate schema, provenance, temporal and data-quality controls.

The reviewed pages establish individual reports and downloadable structured files, but not a single comprehensive full-text bulk export, stable public API for the full narrative corpus, exact total publication count, complete machine-readable inventory, corpus byte size or token count. The publication search page is paginated and its displayed result count varies with the query, so search-result totals are not a whole-corpus count.

## Forecast-vintage and provenance controls

OBR forecasts are explicitly point-in-time assessments. A future candidate must not flatten different forecast vintages into an apparently current, internally consistent series:
1. Pin each report and associated tables to its exact forecast date, publication date, version, source URL and retrieval timestamp.
2. Keep March/October (or other) EFO vintages separate. Preserve the forecast's conditioning assumptions, data cut-off, policy baseline and stated horizon.
3. Link each chart/table workbook to the exact report vintage and chapter. Do not merge updated supplementary files into an earlier release without recording the later publication date and relationship.
4. Preserve whether each value is outturn, provisional outturn, estimate or forecast; the report itself distinguishes these categories and notes where values remain forecasts.
5. Keep OBR forecasts separate from ONS historical observations, HM Treasury policy costings, departmental forecasts and market-implied conditioning assumptions. Preserve the named source and date for each external input.
6. Do not treat OBR spreadsheets as plain prose. Preserve sheet names, table identifiers, units, frequency, financial/calendar-year basis, revisions, footnotes, suppressed cells and formula/value distinctions.
7. Screen charts and figures for embedded third-party material and preserve source notes. Exclude logos and any material with a separate copyright notice unless independently cleared.
8. Deduplicate report HTML/PDF, chapter PDFs, executive summaries, slide decks and spreadsheet copies using report-vintage and document lineage, not text similarity alone.
9. Preserve the OBR's uncertainty, sensitivities and scenario caveats. Avoid turning conditional forecasts into unconditional factual claims.
10. Evaluate extraction fidelity, table ordering, footnotes, long time series, repeated boilerplate, revisions and topic coverage before any bounded pilot.

## Screening decision

**CONDITIONAL — high-priority UK macroeconomic and public-finance text candidate.** The OBR explicitly makes website information reusable under OGL (excluding logos), and recent reports carry Crown copyright/OGL v3.0 notices. The EFO series provides substantial, recurring, analytically rich text on economic conditions, fiscal policy, forecasting methodology, public spending, receipts, debt, uncertainty and risk. Structured forecast tables and historical public-finance datasets are a separate high-value but technically distinct data class.

This is not approval for an indiscriminate full-site crawl or automatic inclusion of all attachments. The future candidate boundary is OBR-authored narrative text and structured data expressly covered by the OBR OGL notice, excluding logos, separately licensed third-party material, personal data and any item with a different rights notice. Preserve forecast vintages and source lineage. No complete bulk narrative export or corpus inventory was established. Legal review should confirm the intended ML-training, transformation and downstream model distribution scope before any acquisition or processing.

## Actions not taken

No OBR API, catalogue export, report, PDF, spreadsheet, ZIP, presentation or sample was downloaded; no account was created; no licence acceptance, permission request or contact was made; no source was acquired, processed, approved or assigned to a split. No model, tokenizer, application, training or infrastructure changes were made.
