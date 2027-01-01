# Congressional Research Service (CRS) reports rights and provenance audit — 2027-01-01

## Scope

This audit covers CRS Reports published through the Library of Congress / Congress.gov public CRS Products collection, under 2 U.S.C. §166a. It distinguishes CRS Reports from the broader CRS Products collection, which also includes testimony, infographics and other product types. It does not clear all Library of Congress or Congress.gov material.

## Rights and statutory evidence

1. 2 U.S.C. §166a requires a public Library of Congress website containing CRS Reports and an index of all reports published on that website. Reports must be searchable, sortable and downloadable, including in bulk. The index must be comprehensive, contemporaneously updated, searchable, sortable, human-readable, structured, downloadable and include specified report metadata.
2. The statute requires a specific notice to appear with CRS Reports. It states that CRS Reports are works of the U.S. Government and are not subject to copyright protection in the United States; each report may be reproduced and distributed in its entirety without CRS permission. It expressly warns that reports may include copyrighted images or third-party material that may require separate permission.
3. The statutory notice also explains CRS's institutional role: reports are prepared for Congress, CRS serves as nonpartisan shared staff to congressional committees and Members, and information should be relied on only for public understanding of information provided to Congress in connection with CRS's institutional role.
4. 17 U.S.C. §105 generally excludes copyright protection for works prepared by U.S. Government officers/employees as part of official duties. The CRS-specific statute and mandatory notice provide stronger source-specific evidence than relying on §105 alone.
5. The statute's statement is expressly framed as U.S. copyright status. It does not establish worldwide public-domain status, and the permission statement does not expressly discuss machine-learning training, transformation pipelines, model weights or downstream model distribution.

**Screening interpretation:** CRS Reports are a high-priority, commercially promising long-form research-text candidate under an unusually explicit statutory republication statement. Keep the scope to reports actually published in the statutory CRS Reports collection and carrying the prescribed notice. Legal review is still required for ML training, downstream model/checkpoint distribution and UK/international copyright treatment. Third-party components must be excluded or independently cleared.

## Collection identity and access

- The Library of Congress announced public online availability of CRS reports in September 2018, implementing the Consolidated Appropriations Act of 2018. New and updated reports are to be added as they are made available.
- In March 2025, the Library of Congress announced a CRS Products collection searchable on Congress.gov, with web-friendly products, filters (topic, author, type, date and status), durable URLs and CRS product endpoints in the Congress.gov API.
- The statutory CRS Reports website and the broader CRS Products collection should not be treated as identical. The latter includes CRS reports, testimony by CRS analysts, infographics and other products. This audit's rights decision covers CRS Reports under §166a, not every product returned by a broad CRS Products search.
- Congress.gov API documentation lists `/crsreport` and `/crsreport/{reportNumber}` endpoints for CRS report data. Access requires an api.data.gov API key. This is a metadata/content discovery interface; do not assume that endpoint responses alone constitute the report-text archive or an unrestricted bulk file export.
- The statute requires the CRS Reports index to be downloadable in bulk and in structured form. The public API is a documented programmatic route for CRS report metadata, but the exact complete index export, report-text formats, historical coverage, pagination limits and API rate limits were not independently established in this audit.
- The Law Library of Congress states that recent CRS reports are on Congress.gov, while older reports not available there may be found through subscription services or other non-Library websites. Do not use third-party repositories as substitutes without separate item-level rights and provenance review.
- No authoritative current report count, total text size, token count, complete historical coverage or exact bulk report-text package size was established.

## Material quality and provenance risks

- **Report vs product type:** include only CRS Reports covered by §166a. Exclude or separately audit testimony, infographics, presentations, videos, product summaries, appropriations status tables and other CRS Products that are not clearly CRS Reports.
- **Third-party components:** the mandatory notice expressly warns that copyrighted images or third-party material may appear. Exclude images, maps, charts, tables, appendices, reproduced documents and quoted/embedded works where third-party ownership is indicated or cannot be resolved. The statutory report-level permission does not clear those components.
- **Report version and status:** preserve report number, title, authorship metadata where public, release date, update/archive status, Congress.gov URL, original CRS product URL, version and retrieval timestamp. Do not treat updated and archived versions as interchangeable. Preserve each revision and its relationship to prior editions.
- **Historical coverage:** public release of reports began in 2018, but reports may be older than their public release date. The current public collection's complete backfile boundaries are not established here. Older reports may be missing from Congress.gov and appear only through other repositories with distinct terms.
- **Metadata vs full text:** distinguish the downloadable structured index and API metadata from report documents. Verify whether the selected acquisition route returns the full report and whether the format preserves footnotes, tables and appendices.
- **Institutional framing:** CRS reports are written for Congress and carry an explicit caution against relying on them for purposes beyond public understanding of information provided to Congress. They are authoritative policy/legal research products, not necessarily current operational advice or neutral general-domain knowledge outside their stated role.
- **Citation and source leakage:** reports contain substantial references, quotations and bibliographies. Keep source citations and quoted third-party passages distinguishable from CRS-authored prose; exclude third-party full-text passages unless independently cleared.
- **Privacy and contact details:** the statute permits CRS, at its discretion, to remove employee names/contact details before publication. Verify each report version; do not infer that all versions have undergone identical personal-data treatment.
- **Jurisdiction:** the statutory notice says no copyright protection in the United States. This does not settle protection or exceptions in the United Kingdom or other territories.

## Proposed future screening boundary

If later approved, begin with a bounded, version-pinned set of CRS Reports returned by the official Congress.gov CRS report endpoints and cross-checked against the statutory CRS Reports collection and prescribed notice. Include only the report text; preserve the report's identity, version, dates, notice, metadata and original URL. Exclude all non-report product types and all third-party images/material. Keep updated and archived versions distinct. Verify the index export and report-text delivery route before designing any acquisition process. No such pilot or API access is authorised by this audit.

## Disposition

**CONDITIONAL — high-priority long-form research candidate.** 2 U.S.C. §166a establishes public access, bulk-downloadable structured index requirements and an explicit report-level reproduction statement. The statement is limited to U.S. copyright status and expressly excludes third-party images/material from automatic clearance. ML training, transformations, model/checkpoint distribution and UK/international rights treatment need legal review. No source is approved.

## Actions not taken

No Congress.gov API call, API key request, account creation, bulk index download, report download, sample, scrape, third-party repository access, permission request, licence acceptance, acquisition, processing, split assignment or training occurred. This is a documentation-only rights and provenance audit.

## Official and primary evidence

- 2 U.S.C. §166a — CRS public website, report reproduction notice and bulk-downloadable structured index: https://www.govinfo.gov/content/pkg/USCODE-2024-title2/html/USCODE-2024-title2-chap5-sec166a.htm
- Public Law 115-141, Division O, §155 — CRS public website provision: https://www.govinfo.gov/content/pkg/PLAW-115publ141/html/PLAW-115publ141.htm
- Congress.gov API documentation — CRS report endpoints: https://api.congress.gov/
- Library of Congress, Improved Public Access to CRS Reports on Congress.gov (10 March 2025): https://blogs.loc.gov/law/2025/03/improved-public-access-to-crs-reports-on-congress-gov/
- Library of Congress, CRS reports now available online (17 September 2018): https://blogs.loc.gov/loc/2018/09/trending-congressional-research-service-reports-now-available-online/
- Library of Congress Law Library FAQ — finding CRS reports: https://ask.loc.gov/law/faq/438559
- 17 U.S.C. §105 — U.S. Government works: https://www.govinfo.gov/content/pkg/USCODE-2024-title17/html/USCODE-2024-title17-chap1-sec105.htm
