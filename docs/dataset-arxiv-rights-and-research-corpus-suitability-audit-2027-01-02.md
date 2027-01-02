# arXiv rights and research-corpus suitability audit — 2027-01-02

## Scope and method

Documentation-only review of arXiv's official licence information, API Terms of Use, bulk-data access guidance, OAI-PMH documentation and S3 bulk-access notes. This evaluates arXiv as a scholarly preprint and metadata source. It does not treat all arXiv PDFs as openly licensed merely because they are free to read or downloadable.

## Source profile

arXiv is a major scholarly e-print repository, especially for physics, mathematics, computer science and adjacent technical disciplines. It provides article abstracts, authors, categories, identifiers, version history and full-text files. Its subject coverage is valuable for technical/scientific language and reasoning, but is not representative of general English prose. Many submissions are preprints and should not be presumed peer-reviewed.

## Rights and licensing findings

1. **Default arXiv licence is not a general reuse licence:** arXiv states that most submissions use its perpetual, non-exclusive distribution licence. This grants arXiv permission to host and distribute the work; it does not transfer copyright to arXiv or give arXiv authority to grant broad reuse rights to third parties. The licence itself limits reuse by others. Free viewing/download and the repository's right to distribute are not permission for a third party to ingest, reproduce or redistribute the full text for model training.
2. **Article licences are submitter-selected:** Submitters choose a licence and certify that they have the right to grant it. Except for CC0, the original copyright holder retains ownership. The chosen licence is irrevocable for that submitted version. arXiv explicitly warns that different versions of the same work may carry different licences, and that funder/journal policies can affect the author's rights.
3. **Candidate licence classes:** arXiv's current licence page describes CC BY 4.0 and CC BY-SA 4.0 as permitting commercial reuse; CC0 permits reuse without conditions. CC BY-NC-SA and CC BY-NC-ND are non-commercial-only and are excluded under current commercial-training-compatible policy. The default arXiv distribution licence is not a candidate. Other or bespoke licences require their own review.
4. **Conservative project triage:** CC0 and CC BY are the clearest candidates for later review. Hold CC BY-SA until legal review confirms that its ShareAlike obligations are compatible with training transformations, retained artifacts and intended model/checkpoint distribution. Exclude non-commercial licences. Hold the default arXiv licence, any version with no clear licence, custom terms, conflicting publisher notices or unresolved third-party content.
5. **Version-specific licensing and journal rights:** arXiv recommends checking funder and journal policies. A preprint may have a different licence from a later accepted manuscript or published version; publisher PDFs or proofs may be publisher-owned or licensed. arXiv says PDFs with copyright statements that impair its redistribution permission are rejected unless explicit open-redistribution permission is provided, but this does not create a general third-party training grant. Preserve exact arXiv version and licence, and do not transfer rights from one version or repository copy to another.
6. **Metadata is CC0:** arXiv's API Terms of Use state that descriptive metadata may be used under CC0 1.0. arXiv defines this to include title, abstract, authors, identifiers and classification terms. The licence documentation also states that CC0 applies to metadata. Metadata is a separate candidate corpus from article full text; it must not be mistaken for a full-text licence.
7. **API Terms and full-text use:** arXiv's API Terms say users may retrieve, store, transform and share descriptive metadata, and may retrieve, store and use e-print content for personal use or research purposes. However, users must not store and serve PDFs, source files or other e-print content from their own servers unless they have copyright-holder permission or the article's licence permits it. The Terms also state that redistribution requires permission from the author/publisher and arXiv is not the copyright holder. These service terms do not override the individual article licence or establish an unambiguous commercial model-training grant for default-licensed full text.
8. **Bulk retrieval constraints:** arXiv recommends OAI-PMH for bulk metadata, updated daily. It asks harvesters to use the dedicated export service, suggests a reasonable request rate, and explicitly says not to download the complete corpus programmatically. The S3 buckets are the accepted mechanism for complete-corpus downloads, but they are requester-pays. No S3 request, estimate, download or cloud resource was initiated; any future use requires separate approval and a cost assessment.
9. **OAI-PMH version behaviour:** arXiv's OAI-PMH service exposes metadata for all submissions; the arXiv metadata format includes the latest version's licence, and arXivRaw includes version history. Only the most recent version is exposed as the OAI item, so historical-version rights need explicit review if those versions are ever considered. Metadata records are updated daily; datestamps may reflect bulk/administrative metadata changes rather than original submission dates.
10. **Rate limits:** arXiv API Terms specify no more than one request every three seconds for legacy APIs, including OAI-PMH, RSS and the legacy arXiv API, using a single connection. The bulk-data page separately suggests a reasonable rate for dedicated export harvesting. Do not conflate those recommendations; check the current endpoint-specific terms before any authorised retrieval.
11. **Quality and duplication:** arXiv contains preprints and multiple versions; submission/moderation is not equivalent to peer review. A paper may also appear in institutional repositories, journal platforms, PMC, Zenodo or other services under different rights. Retain version, submission/update dates, category, journal reference, DOI, moderation status where available, and deduplicate related copies without transferring licences between them.
12. **Technical source format:** The bulk S3 documentation describes processed PDFs and source files, and provides manifests with file names, item ranges, checksums and sizes. Source TeX may contain embedded third-party figures, tables, code and bibliographies with separate rights. PDF/source availability does not change licence scope. The S3 documentation's published total-size figure is dated April 2025 and is not a current capacity estimate.

## Suitability for IPAD LLM

**HIGH-PRIORITY CONDITIONAL for technical/scientific metadata; CONDITIONAL for full text only at exact version-level CC0 or CC BY rights. No archive-wide full-text approval.**

- arXiv is a valuable source for mathematics, physics, computer science and engineering/scientific writing, but it is domain-skewed and dominated by research preprints rather than general conversational prose.
- CC0 metadata, including abstracts as defined by arXiv's API Terms, is a distinct potential text source. Preserve attribution and provenance even where the metadata licence does not require it.
- Full text should be considered only for exact versions with CC0 or CC BY and after third-party components and publisher/funder conditions are checked. Hold CC BY-SA pending compatibility review; exclude NC; exclude the default arXiv distribution licence absent separate author/publisher permission.
- Preprint status and version history are critical quality metadata. Do not label a preprint peer-reviewed without evidence.
- arXiv's bulk full-text files are very large and requester-pays via S3. This is not a practical first acquisition target for the current local-first project without a narrowly defined subset, cost approval and exact rights manifest.
- No counts by licence, language, full-text eligibility, quality, duplicate rate or token volume were established.

## Decision and gates

**CONDITIONAL — CC0 metadata may proceed to later metadata-candidate review. Full text is CONDITIONAL only for exact versions with CC0 or CC BY and a verified rights chain. HOLD CC BY-SA pending compatibility review; EXCLUDE non-commercial licences; HOLD default arXiv distribution licence, custom/unclear licences and versions with conflicting publisher/third-party notices.** No acquisition or training is approved.

Before any future acquisition approval:

1. Identify exact arXiv ID, version, submission/update date, title, authors, category, DOI/journal reference and preprint/review status.
2. Capture the version-specific licence URI from arXiv metadata and the article page; inspect arXivRaw version history where older versions matter.
3. Confirm author/submitting-party authority and check publisher/funder conditions and any first-page copyright notice.
4. Separate article text from third-party figures, tables, images, code and supplementary files; exclude uncleared components.
5. Preserve licence snapshot, DOI, PMCID or other cross-repository identifiers, version history, file checksum, source URL and attribution.
6. Deduplicate arXiv preprints against later published or repository versions while keeping each copy's independent licence.
7. Keep metadata and full text in separate manifest classes; do not infer full-text rights from CC0 metadata.
8. Use only current arXiv-authorised services and rate limits if the user separately approves metadata harvesting or retrieval.
9. Obtain separate user approval before any OAI/API query, S3 cost assessment or access, full-text download, acquisition, processing, tokenisation or split assignment.

## Actions not taken

No arXiv search, OAI-PMH request, API query, export-site harvest, S3 request, Kaggle access, download, sample, account creation, provider contact, permission request, licence acceptance, acquisition, processing, tokenisation, source approval or split assignment occurred. No model, tokenizer, training, evaluation, application or infrastructure changes occurred.

## Official sources reviewed

- arXiv, [License Information](https://arxiv.org/help/license).
- arXiv, [Submission Agreement](https://info.arxiv.org/help/policies/submission_agreement.html).
- arXiv, [Terms of Use for arXiv APIs](https://info.arxiv.org/help/api/tou.html).
- arXiv, [Bulk Data Access](https://info.arxiv.org/help/bulk_data.html).
- arXiv, [Bulk Data Access — Amazon S3](https://info.arxiv.org/help/bulk_data_s3.html).
- arXiv, [Open Archives Initiative / OAI-PMH](https://info.arxiv.org/help/oa/index.html).
- arXiv, [Permissions and Reuse](https://info.arxiv.org/help/license/reuse.html).
