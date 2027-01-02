# ACL Anthology — rights and corpus-suitability audit

**Audit date:** 2027-01-02  
**Source-register ID:** 426  
**Rights-triage ID:** 408  
**Scope:** Official ACL Anthology copyright FAQ, submitter guidance and bibliographic-export documentation. No paper search, full-text retrieval, API call, bulk export or sample was performed.

## Executive disposition

**HIGH-PRIORITY CONDITIONAL candidate for exact ACL-authored / ACL-licensed papers published in or after 2016 under CC BY 4.0; EXCLUDE pre-2016 ACL materials under CC BY-NC-SA 3.0 for the project's commercial-training-compatible policy; HOLD all third-party or venue-origin material until the exact paper's rights and licensor authority are established.** The ACL Anthology's official copyright FAQ distinguishes ACL materials by publication date: prior to 2016, CC BY-NC-SA 3.0; from 2016 onward, CC BY 4.0. The FAQ expressly limits those policies to ACL materials and says third-party materials are not covered. The Anthology hosts papers from ACL-operated and non-ACL venues, so the host platform and publication year alone cannot establish that every hosted paper is ACL-licensed.

The source is unusually relevant to English technical prose in computational linguistics, NLP and speech/language processing. It is not a blanket corpus licence and is not pre-cleared for bulk acquisition. Each candidate paper, supplementary attachment and embedded third-party component needs its own provenance and rights record.

## Official evidence reviewed

1. **ACL Anthology — What is the copyright for materials in the ACL Anthology?** The FAQ states that ACL materials published before 2016 use CC BY-NC-SA 3.0 and that materials published in or after 2016 use CC BY 4.0, explicitly including commercial and non-commercial use. It immediately limits these policies to ACL materials and excludes third-party materials. The page also states that ACL materials are copyright ACL while other materials are copyrighted by their respective holders.  
   https://aclanthology.org/faq/copyright/

2. **ACL Anthology — Information for Submitters** (dated 26 August 2025). The Anthology accepts proceedings in computational linguistics, speech and NLP from ACL and non-ACL venues. For new venues, organisers either transfer paper copyrights to ACL or sign an agreement allowing sharing under CC BY 4.0. The page notes that the Anthology may ingest older proceedings even where copyright-transfer forms are not on file. This makes venue-level acceptance and the presence/absence of a transfer form insufficient substitutes for checking the actual rights basis of a paper.  
   https://aclanthology.org/info/contrib/

3. **ACL Anthology — How do I cite papers?** The site offers bulk BibTeX exports, including a full export with abstracts and another without abstracts, per-paper citation downloads, and an XML paper feed. The documentation describes access and format, not a blanket licence for metadata or abstracts. Treat metadata/abstracts as a separate rights class; do not infer a licence from the availability of a bulk export.  
   https://aclanthology.org/faq/bib/

4. **ACL Anthology homepage and current site-build metadata.** The homepage describes the collection as a library of computational linguistics, speech and NLP publications and displayed a dynamic count of 138,796 papers at review time. The official FAQ and credits pages identify the site build as 2027-01-02 00:10 UTC, commit `52b150c`. This is useful provenance for the rendered website reviewed, but it is not an immutable paper-corpus manifest, a PDF-version pin or an acquisition count. The paper inventory and individual document versions still require separate pinning.  
   https://aclanthology.org/  
   https://aclanthology.org/faq/  
   https://aclanthology.org/info/credits/

## Rights analysis

- **ACL materials published in or after 2016:** CONDITIONAL candidate under the FAQ's CC BY 4.0 statement, provided the paper is genuinely ACL material and the grant covers the exact version and components. Preserve the paper ID, venue, publication date, version, authors, displayed copyright/licence notice and attribution information. Confirm whether later corrections, supplements or attachments have separate notices.
- **ACL materials published before 2016:** EXCLUDE under the project's current commercial-training-compatible source policy because the FAQ identifies CC BY-NC-SA 3.0. The FAQ's separate allowance for teaching/research copies does not establish commercial model-training permission. ShareAlike implications are an additional incompatibility concern.
- **Non-ACL venues hosted by the Anthology:** HOLD until the exact venue/paper rights are established. The Anthology hosts non-ACL proceedings, and the FAQ says its ACL-material policy does not cover third-party material. The submitter guidance says new venues may transfer copyright to ACL or authorise CC BY 4.0 sharing, but it also says older proceedings may be ingested without transfer forms on file. Do not infer a uniform grant from the hosting location, venue year or presence in the Anthology.
- **Third-party content inside papers:** EXCLUDE or HOLD individual figures, photographs, tables, substantial quotations, datasets, screenshots, maps, logos and other embedded content where the paper's licence does not cover them or permission is unclear. The FAQ expressly excludes third-party materials from the ACL policy.
- **Author/rights-holder authority:** Retain evidence that ACL or the named licensor has authority to grant the stated licence. A displayed licence notice is evidence to record, but conflicts between venue, paper and component notices require HOLD pending resolution.
- **Abstracts and bibliographic metadata:** HOLD as a separate class. Bulk BibTeX exports and XML feeds are documented as access formats, but the reviewed documentation does not assign a blanket reuse licence to all metadata or abstracts. Do not include abstracts simply because they appear in the export. If metadata is later considered, assess its rights and provenance independently from the paper PDF.
- **Supplementary files and attachments:** HOLD pending file-specific rights review. A paper's licence should not automatically be extended to code, data, audio, video, appendices or third-party attachments.
- **Quality and provenance:** Peer-reviewed proceedings are potentially useful for domain-specific technical English, but venue standards and review processes vary. Record venue and review status; deduplicate versions; identify errata, withdrawn papers, retracted/corrected versions, OCR or PDF extraction errors, references and boilerplate. Avoid treating citations, bibliography fragments, equations or tables as ordinary prose without appropriate parsing.
- **Privacy and personal information:** Do not ingest reviewer identities, confidential submissions, correspondence, account data or private peer-review material. Use only the publicly published version and its documented rights basis.

## Candidate handling rules

1. Treat the Anthology as a discovery and hosting service, not a blanket corpus licence.
2. Prioritise exact ACL materials dated 2016 or later only after confirming paper-level ACL provenance and the applicable CC BY 4.0 notice.
3. Exclude pre-2016 ACL materials under CC BY-NC-SA 3.0 unless a separate compatible rights grant is independently documented.
4. Hold non-ACL venue papers until their exact paper-level licence, copyright transfer or other rights-holder authority is evidenced.
5. Exclude or hold third-party embedded components and supplementary files unless separately cleared.
6. Keep metadata and abstracts separate from full text; a bulk export is not itself a reuse licence.
7. For any future separately authorised acquisition, preserve Anthology ID, venue, year, version, authors, exact notice, licence/version/URL, licensor evidence, third-party exclusions, retrieval timestamp and content checksum.
8. Do not access private submissions, reviewer materials or non-public attachments. No acquisition, account action, permission request or licence acceptance is implied by this audit.

## Final disposition

| Material class | Disposition | Reason |
|---|---|---|
| Exact ACL paper, 2016 onward, with verified CC BY 4.0 basis | HIGH-PRIORITY CONDITIONAL | Strong domain relevance; verify ACL provenance, scope and components |
| ACL paper before 2016 under CC BY-NC-SA 3.0 | EXCLUDE | Non-commercial restriction conflicts with current project policy |
| Non-ACL venue paper hosted by ACL Anthology | HOLD | Hosting does not prove ACL licence; exact venue/paper grant required |
| Third-party figures, tables, quotations and media | EXCLUDE / HOLD | Not covered by ACL's general materials policy |
| Supplementary files and attachments | HOLD | Separate rights and provenance required |
| Bulk BibTeX/XML metadata and abstracts | HOLD | Access/export documentation does not establish blanket reuse rights |
| Publicly published, rights-cleared paper versions | CONDITIONAL | Deduplication, version, correction and extraction QA required |
| Private submissions, reviewer data or correspondence | EXCLUDE | Not public corpus material; privacy/confidentiality basis absent |

## Acquisition and processing status

No ACL Anthology search, paper-page retrieval, PDF download, bulk BibTeX/XML export, API call, sample, account creation, contact, permission request, licence acceptance, acquisition, processing, tokenisation, source approval or split assignment occurred. No source has been approved for training.

No model, tokenizer, training, evaluation, application, infrastructure or paid-service changes were made. Documentation-only research; no local tests run.

## Sources

- https://aclanthology.org/faq/copyright/
- https://aclanthology.org/info/contrib/
- https://aclanthology.org/faq/bib/
- https://aclanthology.org/
