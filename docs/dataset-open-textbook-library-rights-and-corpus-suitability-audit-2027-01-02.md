# Open Textbook Library rights and corpus-suitability audit — 2027-01-02

## Scope and method

Documentation-only review of the University of Minnesota Open Textbook Library (OTL) official FAQ, inclusion criteria and discovery/metadata documentation, plus the Creative Commons CC BY 4.0 licence deed. This evaluates OTL as a discovery index for structured educational prose. OTL is a referatory pointing to textbooks by independent authors and publishers, not a single publisher or blanket corpus licensor.

## Source profile and curation

1. **Referatory, not content owner:** OTL describes itself as a comprehensive referatory that points to open textbooks by a variety of authors and publishers. Permission is provided by the authors/publishers through each textbook's own open licence; OTL itself is not granting one uniform licence to all book text.
2. **Inclusion criteria:** OTL's published criteria require all content to be openly licensed; accept GNU and Creative Commons licences except the CC NoDerivatives component; recommend CC BY; require a complete textbook in a portable format such as PDF or EPUB; require use at multiple higher-education institutions or affiliation with an institution, scholarly society or professional organisation; and require an original textbook rather than an ordinary derivative.
3. **Licence variation remains book-specific:** OTL's FAQ says most books use Creative Commons licences, and the vast majority permit editing/adaptation, but users must follow the specific book licence. The fact that OTL accepts a book does not make every book CC BY or confer additional rights beyond the licence chosen by the author/publisher.
4. **Potential candidate licences:** Exact book-level CC BY 4.0 is the clearest candidate for the project's commercial-training-compatible policy: CC BY permits sharing and adaptation for any purpose, including commercial, subject to attribution and other licence terms. CC BY-SA is commercially usable but should be held for legal compatibility review of ShareAlike obligations against preprocessing, retained artifacts and intended model/checkpoint distribution. CC BY-NC variants are excluded. ND licences are generally excluded from OTL's new submissions and should not be used for training/transformative processing; any legacy record requires exact review. GNU/text-specific or bespoke licences are held for individual legal review rather than assumed equivalent to CC BY.
5. **Third-party material:** OTL's criteria say all content must be openly licensed. Nevertheless, the source audit must inspect each selected book's own attribution statements and embedded material. A book-level CC licence cannot be assumed to cover separately credited figures, photographs, charts, extracts, software, data or other third-party items if the book marks them as separately licensed or used with permission. Exclude or separately clear components whose rights are not established.
6. **Metadata is separately CC0:** OTL states that its bibliographic records are public domain and available under CC0. It provides cumulative MARC records, a CSV file, and a JSON API for textbook and subject resources. This metadata licence does not apply to the underlying textbook text; preserve this separation in any future manifests.
7. **Retrieval and access:** OTL says books are available for free download/adoption and requires at least one complete portable format, with the author/publisher deciding which formats are provided. This establishes discovery and availability, not a central bulk licence for content. The published discovery page documents MARC/CSV files and JSON API; no API call, metadata batch download or book download was made.
8. **Quality evidence is not universal:** OTL says faculty review is offered through institutions/consortia in the Open Education Network and estimates around 70% of books have been reviewed; most are also reviewed during production under publisher/author processes. Do not label every title faculty-reviewed. Preserve review metadata, edition and publisher quality statements per title.
9. **Currency and editions:** OTL's goal is to connect users to the most recent edition; authors/publishers may archive older versions. Preserve edition/version, publication and update dates, errata, source URL, and checksum. Do not assume the library's record update date equals the textbook's publication or revision date.
10. **Coverage and corpus balance:** The collection spans subjects including computer science, engineering, mathematics, natural sciences, humanities, social sciences, education, medicine and business. Its higher-education textbook format is structured and pedagogical, not a representative sample of general dialogue. No title count, language distribution, book-level licence breakdown, page/word/token totals, duplicate rate or subject coverage proportions were established in this audit.

## Suitability for IPAD LLM

**HIGH-PRIORITY CONDITIONAL discovery source.** OTL is potentially valuable for structured, edited educational prose and technical explanations. Candidate text must be selected at the individual book/edition level, not ingested as an undifferentiated OTL corpus.

- **CC BY 4.0:** PRIORITY CONDITIONAL candidate, subject to exact rights and third-party review, attribution retention, provenance and edition verification.
- **CC BY-SA:** HOLD pending compatibility review of ShareAlike implications for transformations and intended model/checkpoint distribution.
- **CC BY-NC variants:** EXCLUDE under the current commercial-training-compatible policy.
- **CC BY-ND / CC BY-NC-ND:** EXCLUDE from training/transformative processing; OTL no longer accepts new ND submissions, but any legacy listing must be checked.
- **GNU, bespoke, mixed or unclear licences:** HOLD for individual licence review; do not infer that software-oriented GNU terms grant rights for textbook prose or all embedded media.
- **Bibliographic metadata:** CONDITIONAL candidate under CC0, separate from full text.
- **Quality:** Preserve whether faculty-reviewed, production-reviewed, publisher, edition, errata and adoption evidence; review status is not universal.

## Decision and gates

**CONDITIONAL — OTL may be used as a discovery index for future title-level screening. No OTL book or metadata batch is approved for acquisition yet.** Exact CC BY books are the clearest full-text candidates; book-level CC BY-SA remains on hold; NC/ND and unresolved/mixed rights are excluded or held. OTL's CC0 metadata can be considered separately.

Before any later acquisition approval:

1. Identify exact title, authors, publisher, edition/version, publication/update date, source URL and subject.
2. Capture the book's own licence URI and legal code; do not infer licence from the OTL collection or adjacent titles.
3. Check the complete book for third-party figures, images, tables, quotations, software, data and “used with permission” notices; exclude uncleared material.
4. Verify CC BY attribution requirements and retain title, authors, source, licence URL, copyright notices and modification status.
5. For CC BY-SA, obtain a separate compatibility review before any inclusion.
6. Preserve review status, edition, errata, source checksum and bibliographic record; deduplicate against other repositories without transferring licences.
7. Keep CC0 OTL catalogue metadata and licensed textbook full text in separate manifest classes.
8. Obtain separate user approval before any API request, metadata harvest, book download, acquisition, processing, tokenisation, source approval or split assignment.

## Actions not taken

No OTL search, catalogue/API query, metadata harvest, MARC/CSV download, textbook retrieval, sample, provider/author contact, permission request, licence acceptance, acquisition, processing, tokenisation, source approval or split assignment occurred. No model, tokenizer, training, evaluation, application or infrastructure changes occurred.

## Official sources reviewed

- University of Minnesota Open Textbook Library, [FAQ](https://open.umn.edu/opentextbooks/faq).
- University of Minnesota Open Textbook Library, [Open Textbook Criteria](https://open.umn.edu/opentextbooks/uki/books).
- University of Minnesota Open Textbook Library, [Discovery and MARC Records](https://open.umn.edu/opentextbooks/discovery).
- Creative Commons, [Attribution 4.0 International (CC BY 4.0)](https://creativecommons.org/licenses/by/4.0/).
