# NIST Technical Series — rights and corpus-suitability audit (2027-01-02)

## Scope and decision

This audit covers the NIST Technical Series and the separate NIST-authored/co-authored publications index. It is a public-source screening exercise only. No catalogue query, API call, report download, PDF sample, account, contact, permission request, acquisition or processing occurred.

**Disposition: HIGH-PRIORITY CONDITIONAL candidate for carefully selected English NIST-authored technical prose. HOLD each item until its authorship, rights notice, version and third-party components are verified.** The NIST notice is unusually useful because it expressly grants a worldwide, royalty-free right to reprint and prepare derivative works to the extent NIST may assert rights outside the United States, while also warning that some publications contain third-party-authored material. It is not a blanket grant for every item hosted or indexed by NIST.

## Source identity and scope

- Publisher: National Institute of Standards and Technology (NIST), U.S. Department of Commerce.
- The NIST Research Library describes the Technical Series as technical reports, recommendations, practice guides, industry handbooks and similar documents written by or for NIST for external distribution.
- NIST says all Technical Series publications receive DOIs and are deposited with the U.S. Government Publishing Office for preservation. The complete-list catalogue is described as containing final reports from 1901 to the present.
- A single publication can have distinct draft, final, errata and revised/edition versions. Each version receives a separate DOI; public-comment drafts are not deposited with GPO.
- NIST's separate general publications index is updated daily but is not an exhaustive historical archive. It can point to author-accepted manuscripts or external publisher pages, including subscription-only works. An index record or NIST co-authorship does not itself clear an external publisher's version.

## Rights findings

1. NIST states that works authored by NIST employees are not subject to copyright protection **within the United States**, while foreign rights are reserved.
2. To the extent NIST may assert rights outside the United States, NIST grants the public a non-exclusive, perpetual, paid-up, royalty-free, worldwide right to reprint the works in all formats, in subsequent editions, and to prepare derivative works. NIST requests the citation format followed by: “Republished courtesy of the National Institute of Standards and Technology.”
3. NIST expressly warns that some Technical Series publications may have been written by third parties and may be subject to copyright protection.
4. NIST's general website notice separately says information on NIST sites is public information and may be distributed or copied except for material marked copyrighted; appropriate byline/photo/image credits are requested. This general website statement must not replace the more specific publication notice or be extended to third-party works, external publisher pages, or separately licensed software/data.
5. The NIST publication index expressly notes that records can link to external publisher websites and that NIST cannot provide direct access to third-party copyright-protected works.

The NIST grant provides a materially stronger reuse basis than a bare U.S. federal-public-domain assumption. However, it does not make every co-authored report, contractor contribution, incorporated standard, figure, photograph, table, software excerpt or externally published manuscript automatically reusable. The U.S.-only public-domain statement must not be treated as a complete UK-law determination. The precise item-level NIST grant, authorship and any separate rights statement must be retained; qualified legal review is still required before acquisition or training.

## Suitability for IPAD LLM

- **Language:** Many reports are written in English, but the source is not declared to be a uniform English corpus. Language must be determined per document and, where needed, per section.
- **Useful content:** Strong technical and explanatory prose across information technology, cybersecurity, mathematics, metrology, physics, materials, engineering, buildings, manufacturing and measurement science. Practice guides and handbooks may provide more accessible exposition than highly specialised research reports.
- **Limitations:** Technical reports can contain equations, tables, standards quotations, mathematical notation, appendices, references, formula-heavy passages and domain-specific abbreviations. A decoder-only text model may benefit from the prose but can be degraded by unparsed tables, OCR artefacts and repeated boilerplate.
- **Scale:** The complete-list catalogue is described as covering final reports from 1901 onward, but no reliable count of eligible English documents, usable text bytes or tokens was established in this audit. Do not infer corpus size from catalogue coverage.
- **Quality:** Prefer born-digital, final, corrected versions. Keep draft, final, errata and revised editions linked by DOI/PubID; select one canonical version for training unless an explicit version-comparison task is intended. Measure PDF text extraction quality, table/equation noise, duplicates and document length.
- **Privacy and safety:** Review personal information, sensitive operational details, security-sensitive content, third-party material and any document-specific access/use restrictions. Exclude content that is not suitable for a general-purpose language-model corpus.
- **Attribution:** Preserve DOI, PubID, title, author list, issuing NIST unit, publication date, version/status, exact rights statement, source URL and required NIST attribution in per-document provenance.

## Recommended future screening procedure

1. Build a metadata-only candidate inventory from the official NIST Technical Series catalogue; do not treat this audit as permission to harvest.
2. Restrict the first candidate cohort to English final publications with clear NIST authorship and an item-level rights statement consistent with the Technical Series notice.
3. Record DOI, PubID, version, publication status, authorship/affiliation, source file URL, retrieval date and cryptographic hash before any future approved acquisition.
4. Exclude or hold external publisher copies, non-NIST/contractor material without a compatible grant, third-party figures/tables, incorporated standards and documents with unclear or conflicting notices.
5. Retain the full NIST attribution and licence/copyright notices. Separate narrative prose from code, tables, equations, figures and appendices.
6. Conduct document-level English, privacy, safety, OCR, duplicate and quality checks. Count usable text tokens only after a separately authorised processing stage.
7. Keep all evaluation/benchmark sources out of training and preserve the original source/version lineage.

## Official evidence reviewed

- NIST Research Library, [NIST Technical Series Publications](https://www.nist.gov/nist-research-library/nist-publications) — publication types, complete-list coverage, DOI/GPO preservation, copyright and version policy.
- NIST, [Copyright, Fair Use, and Licensing Statements](https://www.nist.gov/open/copyright-fair-use-and-licensing-statements-srd-data-software-and-technical-series-publications) — specific Technical Series grant, foreign-rights statement, third-party warning and recommended attribution.
- NIST, [Publications](https://www.nist.gov/publications) — daily but non-exhaustive index and external-publisher limitations.
- NIST Research Library, [Reference Format for NIST Publications](https://www.nist.gov/nist-research-library/reference-format-nist-publications) — citation metadata.

## Final disposition

**CONDITIONAL — high-priority technical-knowledge discovery source, not approved training data.** The specific NIST Technical Series reuse statement is promising, but only exact NIST-authored, English, final-version items with a verified compatible rights chain should advance. No documents were acquired, downloaded, processed, approved or assigned to splits.
