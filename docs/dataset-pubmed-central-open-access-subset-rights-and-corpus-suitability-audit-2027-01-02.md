# PubMed Central Open Access Subset rights and corpus-suitability audit — 2027-01-02

## Scope and method

Documentation-only review of the official PubMed Central (PMC) Article Datasets page, PMC Copyright Notice, OAI-PMH documentation, FAQ and NCBI's 2026 distribution-transition announcement. This evaluates PMC as a biomedical/life-sciences scholarly-text source. It does not treat the full PMC archive or the whole Open Access Subset as one uniformly licensed corpus.

## Source profile

PMC is the U.S. National Library of Medicine's free full-text archive of biomedical and life-sciences journal literature. Its archive contains publisher-deposited articles, author manuscripts and digitised historical material. The PMC Open Access (OA) Subset contains millions of full-text articles and preprints made available under Creative Commons or similar terms, sometimes by publisher permission. This is a substantial source of natural-language scientific prose, but the OA subset contains several licence classes and is not equivalent to a single blanket commercial training grant.

## Rights and licensing findings

1. **Article-level rights govern:** Articles are supplied by publishers or authors, not owned by PMC. The copyright and licence statement on each article record is authoritative. If no copyright statement or applicable licence is present, PMC instructs users to assume standard copyright protection. PMC users are responsible for complying with the rights-holder's terms; reuse outside the grant requires written permission.
2. **OA Subset licence classes:** PMC's current Article Datasets page explicitly classifies CC0, CC BY, CC BY-SA and CC BY-ND as permitting commercial use; CC BY-NC, CC BY-NC-SA and CC BY-NC-ND are classified as non-commercial-use-only. Records with no machine-readable CC licence, no licence tag or a custom licence form a separate “Other” class and must not be assumed eligible.
3. **Conservative project triage:** CC0 and CC BY are the clearest candidates for later rights review. Although PMC classifies CC BY-SA and CC BY-ND as allowing commercial use, their share-alike and no-derivatives conditions can raise questions for transformations, training copies, checkpoints and model distribution. Keep these on HOLD pending a specific compatibility review rather than automatically including them. Exclude NC licences under the current commercial-training-compatible policy. Hold all custom, untagged, missing or ambiguous licences.
4. **“Open access” is not enough:** PMC warns that free-to-read access does not itself establish reuse rights; some journals use “open access” to describe free availability while traditional copyright still applies. Use the OA Subset only as a discovery boundary, then verify the exact article licence and any conditions.
5. **Third-party components:** An article-level licence or public-domain status may not cover photographs, illustrations, figures or other material owned by third parties. PMC specifically warns that third-party photographs/illustrations may require separate permission. Exclude or separately clear each such component; do not assume the article licence clears it.
6. **Author Manuscript Dataset:** This is a separate collection of hundreds of thousands of author-accepted manuscripts deposited under funder policies. Its default statement permits text mining and use consistent with U.S. fair-use principles; it is not a blanket commercial redistribution or model-training licence. PMC says many author manuscripts lack copyright/licence statements and authors may have transferred some rights to publishers. HOLD these unless the exact manuscript carries a separate compatible CC licence, in which case assess it under the OA Subset rules.
7. **Historical OCR Dataset:** PMC describes this as OCR text of historical articles that have Creative Commons licences; reusable items are also part of the OA Subset. Treat each exact item under its stated licence and retain OCR quality/provenance information. Do not infer public-domain status merely from age or digitisation.
8. **Retractions and corrections:** The OA Subset includes retractions, corrections and expressions of concern. PMC exposes article-type markers in XML/text. Preserve status and linkage to the affected work; exclude retracted works from ordinary positive knowledge training unless there is a separately justified, clearly labelled use. Corrections and expressions of concern should be linked and represented accurately.
9. **Biomedical privacy and sensitivity:** Although the source is scholarly literature, case reports, images, supplementary files and narrative descriptions can contain sensitive or potentially identifying health information. Apply a separate privacy/sensitive-content review; exclude personal or identifiable patient material and any content whose consent, disclosure or rights status is unclear. Open copyright licensing does not remove privacy obligations.
10. **Automated retrieval restrictions:** PMC prohibits systematic/bulk retrieval from the main website or through arbitrary automated processes. Only PMC Cloud Service, PMC OAI-PMH, NCBI E-Utilities and BioC API are authorised automated retrieval routes. This is an operational restriction independent of the copyright licence; it does not itself grant reuse rights.
11. **Current distribution change:** PMC states that the 2026 transition completed on 26 August 2026 and legacy article-dataset files on FTP and Cloud Services were removed. The updated PMC Cloud Service is now the primary article-file route; the 2026 NCBI announcement describes individual files and no bulk/compressed packages. Do not build a workflow around legacy FTP directories or the retired OA Web Service API.
12. **OAI-PMH operating limits:** PMC OAI-PMH provides metadata for all PMC items and full text only where rights allow reuse. Its documentation specifies a 3 requests/second limit, no concurrent requests, and asks scripts making more than 100 requests to run outside U.S. Eastern weekday peak hours. It supports JATS XML and Dublin Core metadata. These limits must be respected if retrieval is later authorised.
13. **No corpus size estimate:** The page says “millions” of OA full-text files, but this audit did not enumerate records, languages, licences, text volume, duplicate rate, or token count. The count of the entire OA Subset must not be presented as the count of commercially usable or IPAD LLM eligible articles.

## Suitability for IPAD LLM

**HIGH-PRIORITY CONDITIONAL source for biomedical and life-sciences prose, restricted to exact article versions with verified compatible rights. No archive-wide approval.**

- Strong domain value: biomedical, clinical, public-health and life-sciences literature provides substantial scientific terminology, explanatory prose and evidence-oriented writing.
- Candidate set: exact OA Subset articles with explicit CC0 or CC BY licences, subject to third-party, privacy, quality and provenance checks.
- Hold CC BY-SA and CC BY-ND for compatibility review; exclude NC licences; hold untagged, custom or missing licences and Author Manuscript Dataset records without a separate grant.
- Separate article prose from third-party figures, tables, photographs, supplementary files and linked datasets; each may have independent rights.
- Retain retraction/correction/expression-of-concern status, publication version, PMCID/DOI, journal, authors, dates, licence statement, file checksums and source URL. Deduplicate preprints and journal versions.
- Biomedical domain imbalance is a risk: PMC is not a general-purpose language corpus and should be balanced with other domains if later approved.
- No record counts by licence, English-language inventory, quality assessment, extraction tests, deduplication results or token counts were established.

## Decision and gates

**CONDITIONAL — exact PMC OA Subset articles carrying CC0 or CC BY may proceed to candidate-level verification. HOLD CC BY-SA and CC BY-ND pending licence-compatibility review; EXCLUDE CC BY-NC variants under current policy; HOLD custom, untagged, missing or ambiguous licences and author manuscripts without a separate compatible grant.** This is not approval to acquire or train.

Before any future acquisition approval:

1. Identify exact PMCID, DOI, article/version, journal, publication date and article type.
2. Capture the complete article-level copyright/licence statement and a dated rights snapshot.
3. Confirm that the grant covers the planned copying, text extraction, training, retained training artifacts and intended checkpoint/model distribution; obtain legal review for SA/ND or custom terms.
4. Separate third-party figures, photos, tables, supplementary files and linked datasets; exclude uncleared components.
5. Review patient privacy, sensitive/identifiable information, consent and disclosure risk independently of copyright.
6. Preserve retraction/correction/expression-of-concern state and link all related versions.
7. Deduplicate preprints, accepted manuscripts and published versions without transferring licences between copies.
8. Use only the then-current PMC-authorised automated retrieval route and its rate limits if and only if the user separately approves retrieval.
9. Obtain separate user approval before any PMC query, API/OAI harvest, Cloud access, download, acquisition, processing, tokenisation or split assignment.

## Actions not taken

No PMC search, OAI-PMH request, E-Utilities call, BioC API call, Cloud Service request, metadata harvest, article retrieval, download, account creation, provider contact, permission request, licence acceptance, acquisition, processing, tokenisation, source approval or split assignment occurred. No article, manuscript, OCR file, image or supplementary material was accessed. No model, tokenizer, training, evaluation, application or infrastructure changes occurred.

## Official sources reviewed

- PMC, [Article Datasets](https://pmc.ncbi.nlm.nih.gov/tools/textmining/).
- PMC, [PMC Open Access Subset](https://pmc.ncbi.nlm.nih.gov/tools/openftlist/).
- PMC, [Copyright Notice](https://pmc.ncbi.nlm.nih.gov/about/copyright/).
- PMC, [OAI-PMH API](https://pmc.ncbi.nlm.nih.gov/tools/oai/).
- PMC, [For Developers](https://pmc.ncbi.nlm.nih.gov/tools/developers/).
- PMC, [FAQs](https://pmc.ncbi.nlm.nih.gov/about/faq/).
- NCBI Insights, [Changes to PMC Article Dataset Distribution Services Coming in 2026](https://ncbiinsights.ncbi.nlm.nih.gov/2026/02/12/pmc-article-dataset-distribution-services/).
