# BCcampus B.C. Open Collection rights and corpus-suitability audit — 2027-01-02

## Scope and method

Documentation-only review of BCcampus OpenEd's official Creative Commons guidance, per-book help page, and the current B.C. Open Collection overview and textbook quality criteria. This evaluates BCcampus as a curated source of educational textbooks and courses. It is not a legal opinion and does not approve acquisition.

## Source profile and curation

The B.C. Open Collection is a curated selection of open educational resources for educators in British Columbia and beyond. It contains textbooks and courses. Textbook inclusion criteria require textbook structure (including learning objectives and activities), an editable open licence or public-domain status, accessibility criteria, Canadian classroom relevance, editable source files, a PDF, copyright-compliant third-party content and consistent structure with independent copy-editing. Subject-matter review is preferred rather than universally required. The collection is educationally structured, not general conversational prose, and has a Canadian curricular orientation.

## Rights and licensing findings

1. **CC BY 4.0 is used for most BCcampus resources, not necessarily all.** BCcampus says it uses CC BY 4.0 for most of its open educational resources, including open textbooks it publishes. It explicitly warns that licences vary and directs users to the Metadata section of each individual book to confirm its exact licence and attribution.
2. **CC BY 4.0 permits commercial sharing and adaptation.** The BCcampus summary states that CC BY 4.0 allows sharing and adapting for any purpose, including commercial, subject to appropriate attribution, a licence link and indication of changes. The exact legal code applies; preserve creator/author, title, source URL, licence URI and change/processing notices where required.
3. **The book-level licence generally covers the whole textbook, except where otherwise noted.** BCcampus says the chosen licence applies to the entire textbook and all elements must fit it unless otherwise noted. This does not eliminate the need to inspect notices and attributions for exceptions.
4. **Third-party media requires item-level review.** BCcampus explicitly warns that textbook images may be covered by a different CC licence and instructs users to check each caption and attribution statement. Some stock images may have been licensed only for a specific use and cannot be redistributed merely because they appear in a CC BY book. BCcampus says the author is responsible for ensuring that text, pictures, graphs, diagrams and multimedia comply with the chosen licence; it also warns that attribution alone does not cure missing permission.
5. **The collection's curation supports quality, but not every title has the same review status.** Required criteria include copy-editing, consistent structure, accessibility and copyright compliance. Subject-matter review, classroom piloting, supplementary materials and current adoption are preferred criteria, not universal requirements. Preserve exact title-level evidence and do not claim all books have expert peer review.
6. **Textbook and course resources differ.** The collection includes full textbooks and courses. Course materials may include separate components, media and embedded resources. Do not assume a textbook licence applies to all course assets or supplementary files; each item must carry its own rights and provenance record.
7. **Availability and formats:** BCcampus help describes web-book metadata and citation/copyright information, and the collection's quality criteria require PDF and at least one editable file for textbooks. This is not a general bulk retrieval licence or permission to scrape the site. Use exact publisher-provided download formats only if separately approved.
8. **Copyright ownership and territorial variation:** BCcampus says copyright generally remains with the author or, in some cases, the author's institution. It notes copyright laws vary across countries. A CC licence is a permission grant subject to its terms, not transfer of ownership or a warranty that every other right (privacy, publicity, moral rights or third-party rights) is cleared.
9. **No corpus metrics were established.** This review did not enumerate book/course counts, title-level licences, subject/language distributions, page/word/token totals, duplicate rates or update frequency.

## Suitability for IPAD LLM

**HIGH-PRIORITY CONDITIONAL educational-text source.** BCcampus has stronger textbook curation and rights documentation than an uncurated web crawl, and its most common CC BY 4.0 licence is compatible with commercial reuse subject to attribution. Exact title and component review is still mandatory.

- **Exact title-level CC BY 4.0:** PRIORITY CONDITIONAL candidate after verifying book metadata, author/institution authority, third-party content, edition and attribution.
- **CC BY-SA:** HOLD pending compatibility review of ShareAlike conditions against training transformations, retained artefacts and intended model/checkpoint distribution.
- **CC BY-NC variants:** EXCLUDE under current commercial-training-compatible policy.
- **CC BY-ND:** EXCLUDE from training/transformative processing unless separately reviewed; do not infer that a book's overall licence clears separately marked ND material.
- **Public-domain content:** CONDITIONAL only after verifying public-domain status in relevant jurisdictions and preserving provenance.
- **Mixed/unclear licences or unmarked third-party content:** HOLD or exclude affected components.
- **Quality:** Prefer titles meeting required accessibility, copy-editing and copyright-compliance criteria; preserve subject review/pilot status and edition. Canadian context should be retained as a corpus attribute to avoid treating it as globally representative.

## Decision and gates

**CONDITIONAL — prioritise BCcampus for future title-level screening, with CC BY 4.0 books first. No collection-wide acquisition or approval.**

Before any future acquisition approval:

1. Identify exact title, authors, institution/publisher, edition/version, publication/update date, source URL, subject and textbook/course type.
2. Capture the book's Metadata-section licence and attribution statement; verify the exact legal code and any “except where otherwise noted” notices.
3. Review each figure, image, chart, diagram, video, quotation, code sample and supplementary resource for separate rights; exclude uncleared elements.
4. Verify that author/institution had authority to grant the stated licence; retain the title's rights notice and relevant provenance.
5. Preserve the required attribution (creator, title, source, licence URI, modification notice), and retain edition, checksum, accessibility/copy-edit/review status and errata.
6. Deduplicate adapted editions and cross-repository copies without transferring licences or provenance between them.
7. Keep textbooks, course materials and supplementary assets in separate manifest classes with per-item licences.
8. Obtain separate user approval before any title search, API/metadata request, download, acquisition, processing, tokenisation, source approval or split assignment.

## Actions not taken

No BCcampus search, catalogue/API query, metadata harvest, textbook/course retrieval, PDF/source download, sample, provider/author contact, permission request, licence acceptance, acquisition, processing, tokenisation, source approval or split assignment occurred. No model, tokenizer, training, evaluation, application or infrastructure changes occurred.

## Official sources reviewed

- BCcampus OpenEd, [Creative Commons Licences](https://open.bccampus.ca/create-open-textbooks/creative-commons-open-licences-for-authors/).
- BCcampus OpenEd, [Need help? — title-level licence and image attribution](https://open.bccampus.ca/help/).
- BCcampus, [About the B.C. Open Collection and textbook quality criteria](https://collection.bccampus.ca/about/).
- BCcampus OpenEd, [What are Creative Commons and Open Licences?](https://open.bccampus.ca/what-is-open-education/what-are-creative-commons-and-open-licences/).
