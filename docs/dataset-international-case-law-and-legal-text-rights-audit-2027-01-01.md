# International case-law and legal-text rights audit

**Research date:** 2027-01-01  
**Scope:** Preliminary source-rights screening for selected legal-information repositories and official court publications. This is not legal advice or final rights clearance. No case text, legislation, docket, personal data or dataset payload was downloaded or processed.

## CourtListener (United States)

**Disposition: CONDITIONAL for carefully scoped opinion-text candidates; HOLD for mixed docket/RECAP and third-party material pending item-level verification.**

Free Law Project's current CourtListener API documentation describes its data as free of known copyright restrictions and links a Public Domain Mark. Its bulk-data documentation describes periodic database snapshots covering multiple object classes, including case law, oral arguments, dockets and judges. This is a useful candidate for identifying and preserving primary U.S. legal opinions, but the blanket statement must not be extended automatically to every object type or embedded attachment.

A future source review must separate court-authored opinions from RECAP/PACER documents, exhibits, briefs, attachments, publisher headnotes, images and other third-party materials. Preserve court/jurisdiction, docket and opinion identifiers, source URLs, filed dates, revision dates and hashes. Public court records can contain personal information; public availability is not a reason to ingest all fields. Apply privacy minimisation and exclude sensitive personal data and non-opinion attachments unless independently justified and rights-cleared. Bulk access is not authorised by this audit.

Evidence:
- https://wiki.free.law/c/courtlistener/help/api/rest/v3/overview
- https://wiki.free.law/c/courtlistener/help/api/rest/v2/overview
- https://www.courtlistener.com/help/api/bulk-data/
- https://free.law/2026/05/12/courtlistener-is-now-available-inside-claude/

## CanLII (Canada)

**Disposition: EXCLUDE from bulk or systematic acquisition absent prior written permission and a separately reviewed licence.**

CanLII provides free public access to Canadian judicial decisions, tribunal decisions and legislative documents, but its official November 2024 announcement expressly states that its terms of use prohibit bulk or systematic downloading. The announcement also explains that CanLII analyses, curates and enhances documents before publication. Free page-by-page access is not a bulk training permission, and the curated database may contain protected editorial work in addition to source legal materials.

Do not crawl, scrape, bulk download, or arrange manual systematic collection. A future candidate would require an explicit written permission/licence covering the intended commercial-capable model-training and downstream uses, with separate review of secondary commentary, editorial enhancements, court-origin terms and privacy/anonymisation. The existence of public court decisions does not override CanLII's platform terms.

Evidence:
- https://blog.canlii.org/2024/11/04/an-update-concerning-unauthorized-collection-and-use-of-canlii-data/
- https://www.canlii.org/en/info/terms.html

## BAILII (United Kingdom and Ireland)

**Disposition: EXCLUDE from bulk acquisition under the reviewed terms; individual Crown-copyright items require separate analysis.**

BAILII's terms state that copyright in displayed legislation and judgments may belong to courts, government bodies, judges or commercial publishers, and BAILII cannot authorise copying on behalf of those owners. It identifies a limited route for accurate reproduction of qualifying Crown-copyright material with source and copyright acknowledgement, but that does not clear third-party content or BAILII's own HTML/presentation layer.

The published prohibited-use terms bar storing search results or HTML versions of judgments, unauthorised external indexing by robots/spiders and bulk downloading. BAILII's FAQ also says it does not provide an API because its terms prohibit bulk downloading. Consequently, BAILII is not an acquisition route for this project. Where a particular judgment or statute is independently available from an authoritative government/court source under compatible terms, assess that source directly rather than copying it from BAILII.

Evidence:
- https://www.bailii.org/bailii/copyright.html
- https://www.bailii.org/bailii/faq.html

## European Court of Human Rights / HUDOC

**Disposition: EXCLUDE for commercial training absent prior written permission; non-official translations are separately restricted.**

The European Court of Human Rights' official copyright notice permits reproduction of website information and texts only where the source is acknowledged, the use is private or for information/education connected with the Court's activities, and reproduction is free of charge. Other uses, particularly commercial use, require prior written permission. The notice also warns that some texts may be protected by intellectual-property rights.

The Court's case-law translation guidance states that non-official-language HUDOC translations may not be reproduced or republished in any form without prior approval from the copyright holder; the Registry does not produce or quality-check those translations. The Court also notes that electronic judgments may remain subject to editorial revision and that the signed archival text is authentic. A future permission would need to identify the exact document collection, language, translation status, version and commercial AI-training scope. Do not treat public access or an official database record as a licence.

Evidence:
- https://www.echr.coe.int/copyright-and-disclaimer
- https://www.echr.coe.int/en/case-law-translations
- https://hudoc.echr.coe.int/

## Supreme Court of Canada decisions and reasons

**Disposition: CONDITIONAL for the exact text of decisions/reasons only; exclude headnotes and editorial features unless separately cleared.**

The Supreme Court of Canada's current terms distinguish ordinary website material from decisions and reasons for decision. The Court states that decisions and reasons fall within the Reproduction of Federal Law Order and may be reproduced without charge or further permission, provided accuracy is checked and the reproduced text is not represented as an official version. The same express route does not cover headnotes and other editorial features, including captions, paragraph numbers and lists of cited authorities. The Court's general terms require prior written permission for commercial redistribution of other website material unless otherwise specified.

A candidate corpus must therefore contain only the precise decision/reasons text covered by the order. Exclude editorial headnotes, Cases in Brief, bulletins, photographs, webcasts, third-party factums and linked materials unless their separate terms are verified. Retain case identifier, decision date, source URL, language and source-version metadata; check later official Supreme Court Reports versions for discrepancies. The conditional disposition is limited to the text expressly covered by the order and is not a blanket licence for the entire website.

Evidence:
- https://scc-csc.ca/resources-ressources/terms-avis/
- https://laws-lois.justice.gc.ca/eng/regulations/SI-97-5/

## Cross-source controls and decision summary

| Source | Preliminary disposition | Main blocker or permitted scope |
|---|---|---|
| CourtListener | CONDITIONAL / HOLD | Opinion-text candidates only after source-class, third-party and privacy filtering; no bulk acquisition authorised |
| CanLII | EXCLUDE | Bulk/systematic downloading prohibited absent prior written consent |
| BAILII | EXCLUDE for bulk | Bulk download, storage and unauthorised indexing prohibited; third-party rights remain |
| ECHR / HUDOC | EXCLUDE absent permission | Commercial reuse requires prior written permission; non-official translations separately protected |
| Supreme Court of Canada | CONDITIONAL | Exact decisions/reasons only under the Reproduction of Federal Law Order; editorial features separately restricted |

1. Distinguish primary judgment text from database enhancements, headnotes, metadata, pleadings, exhibits, oral-argument recordings and third-party submissions.
2. Record the exact jurisdiction, court, case identifier, document type, language, version, source URL, publication/decision date, rights notice and hash.
3. Apply privacy minimisation, especially to names, addresses, medical information, minors and other sensitive personal data in court records.
4. Do not interpret public access, open-court principles, an API, or a repository's software licence as blanket permission to reproduce or train on the content.
5. Do not access restricted content, accept terms, submit permission requests or enter agreements without explicit user approval.
6. No source is approved for acquisition or training by this audit. No data was downloaded, copied, sampled, processed or assigned to train, train-validation, dev or final-held-out manifests.
