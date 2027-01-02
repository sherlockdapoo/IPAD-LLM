# U.S. Government Accountability Office (GAO) reports — rights, provenance and corpus-suitability audit (2027-01-01)

## Scope

This audit covers publicly released, unclassified **GAO-authored report text** published by the U.S. Government Accountability Office. It does not treat every GAO product as one corpus. Testimony, correspondence, Comptroller General decisions, podcasts, web pages, recommendations databases, spreadsheets and other products require separate genre and rights review. Restricted/classified products are outside scope.

## Rights evidence and limits

GAO's current [Copyright & Terms of Use](https://www.gao.gov/copyright) page states that GAO products and information on its website are not protected by copyright law in the United States and may be copied and distributed in their entirety without GAO permission. GAO requests attribution to GAO and warns that reports and website materials may contain copyrighted images or other third-party material. Its [contact and copyright guidance](https://www.gao.gov/form/contact-us) similarly describes GAO reports, data and outputs as U.S. Government works while expressly preserving third-party rights in material included within them.

This is useful affirmative U.S.-law evidence, but it is not a worldwide public-domain determination. It does not independently settle UK or other territorial treatment, the legal treatment of machine-learning ingestion and transformations, or downstream model/checkpoint distribution. Those questions require legal review before acquisition or training approval. GAO also prohibits use of its products or materials in a way that states or implies GAO endorsement of a commercial product, service or activity, or otherwise misleads.

The GAO notice is not a blanket clearance for:
- third-party photographs, illustrations, maps, charts, tables, reproduced documents or other embedded works;
- identifiable-person imagery, which may raise privacy or publicity rights even where the surrounding report is a U.S. Government work;
- quoted or reproduced third-party material whose ownership or licence is not established;
- external linked resources, which remain subject to their own terms.

A future candidate would need page-/component-level exclusion of uncleared material, preservation of GAO attribution and a documented non-endorsement safeguard.

## Publication scope, access and formats

GAO says all unclassified reports are publicly available free of charge on its website. Its reports-and-testimonies guidance notes that congressional requesters may restrict release for up to 30 days, so report issue date, public-release date and retrieval date should not be conflated. The public catalogue also covers product types beyond long-form reports; the intended corpus should select report products by explicit product type and public-release status rather than ingesting every search result.

Official discovery/access evidence:
- [GAO Reports and Testimonies](https://www.gao.gov/about/what-gao-does/reports-testimonies) describes public availability of unclassified reports and the report-release process.
- [GAO Reports](https://www.gao.gov/for-congress/reports) distinguishes audit reports from quick-read reports, technology assessments and other product types.
- GAO provides an XML-based [RSS feed for reports](https://www.gao.gov/about/stay-connected), described as summaries linking to reports and testimonies. A feed is discovery/update metadata, not evidence of a complete bulk full-text export.
- GAO's public site exposes report-level PDF and accessible HTML/text representations for some products. For example, the official [accessible HTML report format](https://www.gao.gov/assets/a124554.html) explains that it is formatted for accessibility and may differ in presentation from the exact PDF replica. These are distinct representations; they should not be silently concatenated as separate documents.
- The [GovInfo GAO Reports and Comptroller General Decisions collection](https://www.govinfo.gov/help/gaoreports) is an archival source: it contains all publicly released GAO reports from FY1995 through September 2008, approximately 85% of FY1994 and 3% of FY1993. It offers ASCII text and PDF. GovInfo states the collection is an archive of content as it existed when the partnership was signed on 19 September 2008; it is not a current complete feed. The archive also includes testimony, correspondence, special publications and Comptroller General decisions, which must be separated by product type.

The reviewed official pages do not establish a current comprehensive bulk full-text download, stable public API, complete machine-readable report inventory, corpus count, byte size or token count. RSS, annual indices, search pages and individual report pages do not establish bulk completeness. Do not infer that a full-text bulk route exists merely because GovInfo has a historical archive.

## Provenance, versioning and quality controls

If this source is reconsidered after legal approval:
1. Pin a retrieval snapshot and record source URL, GAO report number, title, product type, publication date, public-release date, retrieval timestamp and any revised/corrected status visible on the official record.
2. Keep accessible HTML, PDF and any GovInfo ASCII representation as linked renditions of one report, not independent training examples. Select a canonical text representation and retain source-to-extraction lineage.
3. Preserve the report's cover/highlights, main text, appendices, agency comment letters and end matter as identifiable components. Review quoted/reproduced documents and all third-party components separately; do not assume that a GAO byline clears every embedded item.
4. Exclude restricted/classified products, personal data, identifiable-person imagery, third-party media and any content with unclear authorship or rights.
5. Keep reports separate from testimony, correspondence, Comptroller General decisions, podcasts, short-form spotlights and recommendation/spreadsheet datasets. Do not mix structured recommendation records into a prose corpus.
6. Deduplicate by stable report identifier and version, not title alone. Preserve superseded and revised versions as distinct provenance states; do not silently replace an earlier publication.
7. Evaluate accessible-text structural fidelity, table/footnote ordering, OCR errors in legacy material, duplicated boilerplate, report length distribution, topical skew and temporal coverage. Report-level counts and token totals must be measured only after a future approved inventory.

## Screening decision

**CONDITIONAL — high-priority long-form government-research candidate, not approved for acquisition or training.**

The GAO's explicit U.S. copyright statement is stronger than a generic government-site reuse assumption, and the reports offer substantive audit, evaluation, policy and technical prose. However, this project is UK-based; international rights and ML/downstream-weight scope remain unresolved. Embedded third-party material and identifiable-person imagery require component-level filtering. Current comprehensive bulk access and a complete inventory have not been established. A bounded future pilot would need to use only publicly released, unclassified, GAO-authored report text with documented provenance and excluded third-party components, after legal review.

## Actions not taken

No GAO API or RSS feed was accessed; no account, request or contact was made; no report, PDF, HTML, archive or sample was downloaded; no dataset was acquired, processed, approved or assigned to a split. No training, model, tokenizer, application or infrastructure change was made.
