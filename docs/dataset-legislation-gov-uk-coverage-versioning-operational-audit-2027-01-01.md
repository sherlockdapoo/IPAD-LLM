# legislation.gov.uk coverage, versioning and operational suitability audit

**Research date:** 2027-01-01  
**Related rights review:** [legislation.gov.uk UK legislation text rights and suitability audit](dataset-legislation-gov-uk-open-government-licence-audit-2027-01-01.md), section 155.  
**Disposition:** CONDITIONAL — research candidate only; no acquisition or processing approval.

## 158. Coverage is materially incomplete and heterogeneous

The National Archives' current data documentation explicitly says that legislation.gov.uk holds only a partial dataset of UK legislation and a partial dataset of EU-origin legislation. The headline description “official home of UK legislation” must not be mistaken for a complete machine-readable corpus.

Important coverage facts from the official inventory:

- It holds the text of almost all UK primary and secondary legislation published since 1988, plus some earlier UK material. Most post-1988 material is machine-readable XML.
- Most UK primary legislation before 1988 is only available as PDF; some revised pre-1988 Public General Acts survive as XML because they were rekeyed from the Statutes in Force volumes.
- Most UK secondary legislation made before 1987 is present in XML through Westlaw contributions, but those are original versions and do not show the law as currently in force.
- Some local and non-print statutory instruments are available only as PDFs, with different date coverage by jurisdiction. Some categories of old legislation are absent or incomplete.
- The EU-origin collection is bounded: the inventory describes EU legal acts in EUR-Lex sector 3, consolidated versions in sector 0, corrigenda and specified treaties/agreements. It is not a general mirror of all EUR-Lex content, and no further EU items are to be added following UK withdrawal, although EU Exit amendments continue to be applied to existing texts.

The official inventory lists more than 300,000 items and says the database combines collections from different sources. It also warns that some individual documents may exceed 10,000 pages. These figures make an indiscriminate crawl inappropriate for this laptop-first project.

**Project implication:** do not describe this as a complete UK statute-book dataset, or use catalogue counts as a proxy for usable text. A future pilot would need an explicit, bounded class and year range, plus a coverage report from the actual inventory. No coverage counts have been independently measured by IPAD LLM.

## 2. Currency and version semantics

Legislation.gov.uk distinguishes an item of legislation from its versions and file-format manifestations. A single work can have:
- an enacted or made version, representing the text as originally passed or made;
- one or more revised, dated “point in time” versions;
- a latest available revised version; and
- alternative representations such as CLML XML, HTML, AKN XML or PDF.

A revised version may vary by date, geographical extent and language. The same provision can have different versions for different UK jurisdictions. The XML model includes metadata about unapplied effects and status markers for prospective, repealed or otherwise inapplicable provisions. A document URI may therefore identify a different legal state from an item URI.

A new dated version is normally created when an amendment or commencement takes effect. However, some historical version histories do not exist before the applicable base dates (1 February 1991 for much UK legislation and 1 January 2006 for Northern Ireland legislation), and not all revised texts are current.

The official “What data we hold” page reports that typically over 95% of primary legislation on the site is up to date, and over 85% of the top 5,000 most-viewed documents (including secondary legislation) are up to date. These are aggregate estimates, not a guarantee for any individual record. The same documentation directs users to red “Changes to Legislation” banners and the XML ukm:UnappliedEffects element to identify unapplied amendments.

**Required handling if separately approved:**
1. Treat each item/version/extent/language as a distinct record with a stable relationship to its parent work.
2. Preserve the canonical item URI, exact version URI, source URL, item type/year/number, jurisdiction/extent, language, enacted/made date, point-in-time date, version status and retrieval timestamp.
3. Keep enacted and revised versions distinct. Do not concatenate them or silently select one.
4. Preserve prospective/repealed/status information and unapplied-effect flags as metadata; do not train on future or repealed provisions as if they were current law.
5. Choose one explicitly defined temporal view for a pilot. If the project later wants both enacted and current-revised language, measure and deduplicate them deliberately.
6. Retain the source XML and its checksum alongside any extracted text, subject to a separate acquisition approval.

## 3. Updates and Publication Log limitations

The API documentation describes a Publication Log with entries for publications, republications and withdrawals of legislation, associated documents, impact assessments and changes/effects. The feed supports filters for date, content type, document category, format, language, event and other metadata. Each page currently contains 20 entries.

The Publication Log has a documented historical limitation: due to deficiencies in the earlier administrative log, some resources published before the Publication Log was introduced have no corresponding entry. A missing entry is therefore not proof that a resource was never published. The log's published date can also be absent or may not reflect the true original publication date in some cases.

**Required handling if separately approved:** use a pinned initial inventory/snapshot as the baseline, then use filtered publication-log feeds for later change detection. Do not treat the log as a complete historical catalogue or as the sole source of initial corpus membership. Preserve publication, republication and withdrawal events; reconcile them against the actual resource and its dc:modified metadata.

The official documentation recommends feeds such as New Legislation and Publication Log rather than repeated full-corpus crawling. No feed was queried and no resource was downloaded for this audit.

## 4. Rights scope and attribution precision

The current legislation.gov.uk reuse documentation states that all content on the site and its GitHub page is under OGL v3.0 except where otherwise stated. OGL permits commercial and non-commercial copying, adaptation and reuse, subject to attribution and exclusions.

The OGL itself does **not** cover:
- personal data in the information;
- third-party rights the provider is not authorised to license;
- patents, trade marks, design rights and other intellectual property rights;
- specified public-sector logos, crests, the Royal Arms and military insignia, subject to the licence's narrow integral-document exception; or
- information not published or disclosed under the specified information-access routes.

This matters for legislation because documents can contain named signatories, officials, private persons, embedded images, reproduced treaty text, referenced external documents and other material that is not automatically cleared by the page-level OGL notice. The project must not assume every name is personal data, but must screen personal information and avoid treating public availability as an OGL licence for that information.

### Source-specific distinctions

- **EUR-Lex-derived content:** legislation.gov.uk says the EU-origin legislation is subject to both the Commission Decision 2011/833/EU regime and OGL v3.0. The official reuse statement requires both Crown and EU copyright acknowledgement and prohibits claiming official endorsement. Certain documents have special conditions; identifiable private-person material and third-party works may require additional clearance. Keep EU-origin items out of an OGL-only subset unless their dual terms and content are separately reviewed.
- **Westlaw-derived content:** the official contributor statement identifies pre-1987 original versions of secondary legislation and says they can be reused under OGL, with the additional attribution “Westlaw UK derived from Crown Copyright material and contributed to legislation.gov.uk”. The XML metadata identifies the publisher as Westlaw in ukm:Metadata (dc:publisher); XHTML includes DC.publisher. These records are original versions, not necessarily current law. Retain the source flag and attribution.
- **British History Online-derived content:** the contributor statement identifies electronic versions of the Statutes of the Realm (Acts of the English Parliament from 1235–1713), as originally made, and says the text can be reused under OGL with the additional attribution “British History Online derived from Crown Copyright material and contributed to legislation.gov.uk”. These are historical originals and must not be represented as current law. Preserve the source attribution and historical status.
- **Associated documents:** explanatory notes, explanatory memoranda, impact assessments, policy notes, codes of practice, correction slips and other attachments are separate resources, not automatically interchangeable with the enacted legislative text. Their provenance, personal data, third-party material and item-level rights must be checked separately. Exclude them from an initial legislation-text pilot unless a separate review explicitly includes them.
- **Editorial annotations and amendments:** retain the distinction between legislative text and editorial/metadata structures. Do not flatten annotations, effects, explanatory text or linked resources into the body of the Act without recording their type and origin.

The current reuse documentation describes EUR-Lex and Westlaw as dual-licence cases. The Westlaw and British History Online contributor pages also specify source-specific attribution. Do not infer that the same licence or attribution model applies to all third-party-origin material.

## 5. Format, extraction and quality risks

The API provides legislation content in Crown Legislation Markup Language (CLML) XML and, for supported resources, Akoma Ntoso XML, HTML/XHTML and PDF. The official documentation recommends XML as the easier format to parse. CLML includes Dublin Core metadata, XHTML tables and MathML formulae, and uses identifiers and links to represent structure and relationships.

A future parser must not treat the XML as plain text:
- preserve section/part/schedule boundaries, headings, paragraphs, tables and formulae;
- distinguish legislative body text from metadata, editorial annotations, notes and navigational labels;
- preserve internal cross-reference targets and document/version URIs;
- record language and geographical extent; and
- validate against the published schema, retaining source XML and parser version.

The accessibility statement documents uneven formats and digitisation:
- most legislation since 1988 and in-force EU-origin legislation are available in multiple formats;
- some older legislation exists only as PDF;
- some historical material has been scanned and OCRed, with possible transcription errors;
- some scanned PDFs have no plain-text representation;
- formulae, diagrams and embedded reproductions of separate documents may be image-only;
- some older third-party-contributed statutory instruments link to images that are no longer available; and
- some newly published or complex items may appear as PDF before XML is ready.

The data inventory separately warns that historical data may contain rekeying/OCR errors and that completeness and accuracy before the relevant base dates cannot be guaranteed.

**Required handling if separately approved:** make structured XML the initial format boundary. Exclude image-only scans, OCR-only text, image-embedded treaty/third-party material and records with unresolved extraction defects from the first pilot. Do not silently substitute OCR or generated PDF text for authoritative XML. Report malformed XML, missing sections, empty text, unresolved image references, duplicate versions and extraction failures by document class and year.

## 6. Responsible API access and rate-limit discrepancy

The current GitHub-hosted data documentation says API clients must use a legitimate, identifiable User-Agent, follow robots.txt, remain under 3,000 requests per five minutes, and use a different download method for a large one-off crawl or recurring bulk extraction. It recommends a conservative crawl rate of about 10 requests per 5–10 seconds when no crawl-delay is specified, and points users to New Legislation and Publication Log feeds.

However, the legacy https://www.legislation.gov.uk/fair-use-policy page still surfaced in the current search results with a 1,500-requests-per-five-minutes ceiling. The two official pages therefore conflict. Do not plan against the higher figure until The National Archives confirms which policy governs the intended access route. If a future acquisition is approved before that discrepancy is resolved, the conservative ceiling is the lower published figure, and the crawl-delay/robots rules still take precedence.

The policy can change and the service may reduce limits or block access to protect availability. The documentation recommends contacting The National Archives before activity that may affect service performance. This audit makes no contact and authorises no requests.

**Access decision (updated by section 159 below):** do not implement a crawler or initiate bulk access yet. A public bulk-download alpha route is referenced by the official CLML schema repository and described in an older National Archives technical PDF; its present availability, freshness, exact inventory and current operational terms have not been verified.

## 7. Narrow pilot candidate and acceptance gates

If the project later chooses to evaluate this source, the most defensible first pilot is a small, explicitly bounded set of modern UK primary legislation with structured CLML XML, restricted to an approved jurisdiction and year range. This is a proposed research boundary, not an approved corpus. Do not include EU-origin items, Westlaw/British History Online historical contributions, associated documents, private/personal Acts, OCR/PDF-only material, or non-legislative pages in that first pilot.

Before acquisition or processing, require separate approval for:
- exact document types, jurisdictions, date range and temporal view (enacted or revised);
- exact API/feed or bulk route and the applicable current fair-use limit;
- OGL evidence and exact item-level exclusions;
- exclusion of personal data and third-party material;
- attribution and source-origin metadata;
- version, extent, language and duplicate-handling policy;
- CLML schema/parser and extraction-validation plan;
- source snapshot, checksums, item counts and missingness report;
- local disk, RAM and processing-time measurement; and
- split-isolation policy, including deduplication before assignment and final-held-out protection.

Legislation is specialised, formal, repetitive and structurally unlike ordinary dialogue. Even if cleared, treat it as a small domain-specific supplement, not a primary general-language corpus for the 5.31M-parameter baseline.

## 8. Current project state

- Disposition remains **CONDITIONAL — candidate only**.
- No legislation text, API response, bulk archive, record, sample or metadata has been downloaded, copied, sampled or processed.
- No API account, credential, access request, licence acceptance, permission request, contract or payment has been made.
- No source has been approved or assigned to train, train-validation, dev or final-held-out.
- No model, tokenizer, application, training, evaluation or infrastructure changes have been made.
- Documentation/research only; no local tests run.

## Primary sources

- The National Archives, [What data we hold on legislation.gov.uk](https://legislation.github.io/data-documentation/what-we-have.html) — corpus coverage, missingness, revisions, currency and historical accuracy limitations.
- The National Archives, [Licensing and copyright: re-using data](https://legislation.github.io/data-documentation/reuse-licence.html) — OGL v3.0, dual-licence EUR-Lex/Westlaw cases and attribution.
- legislation.gov.uk, [Contributors and reuse statement](https://www.legislation.gov.uk/contributors) — Westlaw and British History Online source attribution and EUR-Lex provenance.
- The National Archives, [Legislation document data model](https://legislation.github.io/data-documentation/model/legislation.html) — item/version/manifestation, point-in-time and jurisdiction semantics.
- The National Archives, [Legislation API overview](https://legislation.github.io/data-documentation/api/overview.html) — formats, metadata, feeds, pagination and API access.
- The official [legislation/clml-schema repository](https://github.com/legislation/clml-schema) — current README reference to the bulk-download site and schema compatibility.
- The National Archives, [Legislation Data Access, Formats & Completeness](https://cdn.nationalarchives.gov.uk/documents/cas-82049-legislation-date.pdf) — historical description of the public bulk-download alpha, dataset families, formats and the missing outstanding-effects metadata in bulk document versions.
- The National Archives, [Publication Log](https://legislation.github.io/data-documentation/api/publication-log.html) — update/withdrawal events, filters, paging and historical log limitations.
- The National Archives, [Fair Use Policy documentation](https://legislation.github.io/data-documentation/fair-use.html) and legacy [legislation.gov.uk Fair Use Policy](https://www.legislation.gov.uk/fair-use-policy) — User-Agent, robots, rate-limit discrepancy and bulk-access guidance.
- The National Archives, [Accessibility statement](https://www.legislation.gov.uk/accessibility) — HTML/XML/PDF coverage, image-only elements and OCR/scanned historical material.
- The National Archives, [Open Government Licence v3.0](https://www.nationalarchives.gov.uk/doc/open-government-licence/version/3/) — attribution and personal-data/third-party/IP exclusions.
- The National Archives, [Legislation Publishing overview](https://publishing.legislation.gov.uk/aboutus) — publisher and UK jurisdictional coverage.

**No data was acquired or processed. This document does not approve acquisition, processing, split assignment, training or any infrastructure change.**


## 159. Bulk-download route discovered; current operational state remains unverified

A bulk route does exist in the official technical record, so the earlier statement that no specific route had been identified is superseded. The evidence has important age and completeness caveats:

- The official legislation/clml-schema GitHub repository's README identifies a public Amazon S3 website endpoint for the bulk-download site and says the main legislation.xsd schema applies to UK primary/secondary datasets available from both legislation.gov.uk and that site.
- A National Archives technical PDF, “Legislation Data Access, Formats & Completeness”, describes the bulk site as a publicly accessible **alpha**. At the time of that document, the site was said to be recently updated but still under testing, with possible missing links and periodic updates until the service became fully live. This is historical evidence, not proof of the site's current operational status.
- The PDF's hostname spelling differs from the spelling in the current CLML-schema README (the PDF text contains an additional “u”). The exact canonical endpoint therefore needs to be confirmed before any future access. The endpoint was not opened or tested in this research pass.

The historical technical PDF describes these UK bulk dataset families:
- Enacted — original electronically published text, not reflecting later amendments.
- Revised, latest version only — the latest revised version available for each item.
- Revised, all historical versions — available revised point-in-time versions.
- Legislative amendments — structured amendment/effect data, downloadable by affected document class and year.

It lists CLML XML, XHTML, Akoma Ntoso XML, HTML5, complete plaintext, operative-only plaintext and print PDFs. The PDF states that the bulk site covers UK data; the website API also serves EU-origin content, but EU data is not included in the described bulk-download site. It also says EU-origin effects are not included in the UK bulk amendment datasets.

### Critical bulk/API semantic difference

The technical PDF explicitly warns that outstanding/unapplied-effects metadata is present in CLML XML from the website API but **not included in the bulk-download document versions** described there. This means a bulk “revised latest” file alone may not be sufficient to determine whether a text fully reflects every amendment that should apply. Any future current-law-oriented pipeline would need a separately approved reconciliation strategy using the Changes to Legislation/Publication Log data, or it must explicitly accept and report this limitation. Do not assume the bulk dataset and API representations are semantically interchangeable.

The plaintext formats also trade away structure: “complete” plaintext removes XML tagging and semantic markup; “operative” plaintext additionally removes material such as headings and preambles. For IPAD LLM, structured CLML should remain the preferred source representation. Plaintext may be useful as a derived view only if its transformation is documented and the source XML/metadata are preserved.

### Current acquisition decision

The existence of a bulk route improves the technical feasibility assessment, but it does not approve use. Before any acquisition, the project would still need to verify the canonical endpoint, whether the alpha site is currently maintained, its latest snapshot date, exact directory/index inventory, completeness by type/year, file sizes/checksums, update cadence, licensing notices, and whether the current fair-use rules apply to the bulk host. No endpoint, index, archive or API resource was fetched in this audit.

For a future small pilot, a bounded UK Public General Acts year/type subset in CLML may be more manageable than the full collection, but the exact scope and version family must be approved first. Avoid the bulk plaintext-operative dataset as the sole training source because it intentionally removes non-operative language and structural context.


## 160. Current bulk endpoint reference, live-status limits and API reconciliation evidence — 2027-01-01

### Canonical endpoint spelling

The current public `main` README of the official `legislation/clml-schema` repository explicitly identifies the bulk-download host as:

`http://leggovuk.s3-website-eu-west-1.amazonaws.com`

This confirms the spelling used in the schema repository and resolves the earlier uncertainty about the extra “u” appearing in extracted text from the older National Archives PDF. The README says the main `legislation.xsd` schema applies to UK primary/secondary datasets available from both legislation.gov.uk and this bulk-download site.

The exact URL is an Amazon S3 **website endpoint** using HTTP. AWS documentation confirms that S3 website endpoints do not support HTTPS. The research browser could not retrieve it because its open attempt upgraded the URL to HTTPS, which failed; AWS confirms this protocol is unsupported for S3 website endpoints. A separate direct-HTTP retrieval attempt from the research runtime failed during DNS resolution (`Temporary failure in name resolution`), before an HTTP response was received. The container download attempt also failed without returning an HTTP status. These are research-environment access failures, not evidence that the bucket is offline. No successful bucket-listing, index, archive or dataset-file retrieval occurred.

### What current evidence does and does not establish

- The official schema README is current repository documentation and confirms the canonical hostname, but it does not state a last bulk-data refresh date, publish an inventory, describe a current directory layout, or confirm that the alpha is still operational.
- A 2017 National Archives staff post describes the site as a publicly accessible alpha that was regularly updated while testing was still being completed. That is historical evidence only; it cannot establish 2027 availability, freshness or completeness.
- The current official legislation data-reuse documentation describes the live API, its XML/CLML representations, search/list feeds and metadata. It does not currently document the S3 bulk site as a maintained, production-grade download service.
- Therefore, the canonical endpoint spelling is **confirmed**, but live operational status, current inventory, latest snapshot date, object counts, checksums, update cadence and completeness remain **unverified**. Do not describe the site as either live or retired on this evidence.

### Current API evidence and safer inventory/reconciliation design

The current official API guide says the API exposes legislation content and metadata and recommends XML/CLML for structured legislation. It documents search/list feeds, which are paginated (20 entries by default) and ordered by last modification date. The guide also documents the Changes to Legislation/effects API.

The current Publication Log documentation says the feed records publication, republication and withdrawal events for legislation, associated documents, impact assessments and effects. It supports filtering by date, content type, category, document type, year, number, language and event; the documentation recommends filtered feeds rather than requesting the full feed. Crucially, the documentation explicitly warns that pre-5 July 2023 administrative-log deficiencies mean some resources were published without a Publication Log entry. The log is therefore useful for monitoring later changes, but it is not a complete historical inventory by itself.

The current effects documentation describes effect records containing effect type, affecting and affected provisions, commencement/in-force dates, extent/territorial application, applied/requires-applied statuses, Welsh equivalents and notes. However, an effect record **does not contain the amending text and is not a machine-readable instruction for applying the amendment**. The API can expose outstanding/unapplied effects in CLML metadata, but a pipeline must not assume that the effects feed can mechanically reconstruct a legally current text from a bulk XML file. Any future reconciliation requires a separately designed and approved method, with editorial/legal semantics preserved; otherwise the dataset must retain and disclose the source's unapplied-effects limitation.

The official data inventory continues to describe the corpus as partial and multi-source. It reports that it holds almost all UK primary and secondary legislation published since 1988, but also documents missing categories, PDF-only items, historical base-date gaps, uneven amendment recording and currency that is not guaranteed per item. An API-based baseline catalogue would therefore need explicit type/year/jurisdiction scope and pinned query parameters, response timestamps, pagination state and item/version identifiers; it must not be represented as a complete catalogue of UK law.

### Rate-limit discrepancy remains unresolved

The current API guide states 3,000 requests per five minutes per IP address. The legacy legislation.gov.uk Fair Use Policy states 1,500 requests per five-minute period, measured per user across IP addresses, and recommends a conservative crawl rate. These statements differ both in ceiling and in measurement unit. Until The National Archives clarifies which policy governs the intended access route, retain the stricter 1,500 ceiling as a planning constraint and do not initiate API or bulk access.

### Updated assessment

The bulk endpoint is now identified with high confidence, but its current service status and data inventory are not verified. The current official API documentation provides a better-documented alternative for structured retrieval and change monitoring, but its feeds have historical gaps and its effects records are not executable amendment instructions. This improves the design evidence but does not clear rights, completeness, current-law accuracy, privacy, third-party provenance or acquisition.

- Disposition remains **CONDITIONAL — candidate only**.
- No source is approved; no dataset, index, bucket listing, API response, metadata record or sample was downloaded or processed.
- No API/bucket request, account, permission request, licence acceptance, contact, contract or payment was made.
- No source has been assigned to train, train-validation, dev or final-held-out.
- No model, tokenizer, application, training, evaluation or infrastructure changes were made.

### Additional primary sources

- Official [legislation/clml-schema README](https://github.com/legislation/clml-schema) — canonical S3 website hostname and CLML schema scope.
- The National Archives, [Legislation API overview](https://legislation.github.io/data-documentation/api/overview.html) — current API capabilities, CLML, search/list feeds and rate statement.
- The National Archives, [Publication Log](https://legislation.github.io/data-documentation/api/publication-log.html) — publication/republication/withdrawal events, filters, pagination and pre-5 July 2023 administrative-log gaps.
- The National Archives, [Effects (amendments and commencements)](https://legislation.github.io/data-documentation/model/effects.html) — effect semantics and explicit limitations on automated application.
- The National Archives, [What data we hold on legislation.gov.uk](https://legislation.github.io/data-documentation/what-we-have.html) — partial coverage, missingness, amendment-recording limitations and currency.
- National Archives staff post, [National Laws in Great Britain: availability for Bulk Download](https://discuss.okfn.org/t/national-laws-in-great-britain-availability-for-bulk-download/5379) (2017) — historical alpha announcement only, not evidence of current operation.
- AWS, [Website endpoints](https://docs.aws.amazon.com/AmazonS3/latest/userguide/WebsiteEndpoints.html) — S3 website endpoint URL form and explicit no-HTTPS limitation.
