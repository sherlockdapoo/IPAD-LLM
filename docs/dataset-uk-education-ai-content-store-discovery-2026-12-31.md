# Dataset discovery addendum — UK Department for Education AI Content Store (2026-12-31)

**Scope:** Research-only review of the Department for Education (DfE) AI Content Store as a potential English educational-text source. Public documentation and licence pages were inspected; no API key was requested, no API endpoint was called, and no content or dataset archive was downloaded.

## 68. DfE AI Content Store

| Source | Coverage / provenance | Rights evidence and limitations | Disposition |
|---|---|---|---|
| [DfE AI Content Store](https://aicontentstore.education.gov.uk/) | An English education-content service intended for AI applications. The official overview describes teaching standards, guidelines, lesson plans, assessments and requirements from DfE, Ofsted, the Standards and Testing Agency (STA), Education Endowment Foundation (EEF), Department for Media, Culture and Sport / Incubator for AI (DCMS/i.AI), and Oak National Academy. Documents are ingested and processed into files, extracted elements, metadata and approximately 500-token chunks. The service also groups selected files into datasets and collections. | The current licence page (version 2, dated 24 September 2026) states that all Content Store content is under Open Government Licence v3.0 except where otherwise stated. It provides a mandatory attribution statement naming the contributing organisations, with a short-form option linking to the licence page. The service describes the listed Crown-copyright contributors and also identifies Oak National Academy as a content provider. Any item-level exception or different notice must take precedence. | **CONDITIONAL / highest-priority educational-text candidate identified in this research batch.** The explicit OGL v3.0 statement, required attribution and AI-application purpose make this more directly relevant than generic web-crawl corpora. Before any acquisition, verify the actual dataset/file inventory, source and item-level exceptions, English-only status, content dates, stable identifiers, chunk/file schema, source-document URLs, deduplication, and the intended licence attribution. Keep all source-level provenance when using pre-chunked text; chunks must not be treated as independent source works. |
| [AI Tutoring Tools Pioneer Programme Reading Room](https://aicontentstore.education.gov.uk/) | Separate Reading Room material associated with the DfE and Incubator for AI AI Tutoring Tools Pioneer Programme. | The licence page gives a separate attribution for Reading Room materials and says they originate from the programme. The Terms of Service state that programme findings are early evidence from a small number of organisations and schools, and that foreground IP created by prototype suppliers belongs to those suppliers and will not be widely shared. | **HOLD / separate from the main Content Store corpus.** Do not assume Reading Room access clears supplier foreground IP or that all programme outputs carry the main store's blanket OGL statement. Each asset requires its own rights and provenance check. |

### Access, acquisition and reproducibility constraints

- The service is explicitly in public beta/trial. Its Terms of Service permit use of the service to build tools and applications, require attribution and prohibit implying DfE endorsement.
- The official overview says API access requires an API key obtained through DfE's Find and Use an API process. No key was requested or used in this research-only task.
- The service documents a limit of 100 API requests per minute, prohibits excessive/aggressive scraping, and directs users who need a full export to contact the team rather than crawl the API. No export request or contact was made.
- The API endpoints, fields, rate limits and data structure may change without extensive notice; the service may be withdrawn. Record the API/schema version and an immutable content snapshot if an acquisition is later authorised.
- The service's documentation says original source files cannot be downloaded from the Content Store's file interface; original files should be obtained from the publisher. Dataset objects are described as downloadable ZIP files. Keep the distinction between original publications, Content Store extracted text/chunks, and downloadable dataset bundles.
- The overview says content was audited to remove withdrawn guidance and reflect updates available up to January 2026. This is a stated editorial cutoff, not a guarantee that every source item is current or that the beta store is frozen.
- No corpus-wide document count, dataset size, exact dataset release, full schema snapshot or token count was established from public documentation. Do not infer the size of the corpus from the number of API chunks.
- Preserve the required attribution exactly as published by the licence page, or link to that page where the short-form attribution is used. Also retain individual source organisation, title, URL, date, revision and any item-specific copyright notice.
- Content is education-domain specific and likely skewed toward England's school curriculum, teaching standards and policy. It should supplement, not replace, broad modern English, science, mathematics, literature and general-knowledge sources.
- Review age suitability, factual accuracy, curriculum version, duplicated chunks, missing context at chunk boundaries, document extraction errors, and overlap between source files and derived datasets. Keep withdrawn/replaced guidance identifiable rather than silently mixing historical and current versions.

## Primary evidence reviewed

- DfE, [AI Content Store overview and developer quickstart](https://aicontentstore.education.gov.uk/) — source organisations, intended AI use, API/SDK access, data model, approximate chunk size, dataset ZIPs and original-file limitation.
- DfE, [Licensing](https://aicontentstore.education.gov.uk/licence/) — OGL v3.0 default, contributor list and required attribution; version 2 dated 24 September 2026.
- DfE, [Terms of Service](https://aicontentstore.education.gov.uk/terms-of-service/) — beta status, 100 requests/minute, no aggressive scraping, full-export contact route, changing API and service-withdrawal caveats, and Reading Room supplier-IP distinction.
- DfE, [Generative artificial intelligence (AI) in education](https://www.gov.uk/government/publications/generative-artificial-intelligence-in-education/generative-artificial-intelligence-ai-in-education) — education-specific intellectual-property, privacy, accuracy and safety considerations.

**Disposition summary:** The main DfE AI Content Store is a strong CONDITIONAL candidate for English educational explanations and instruction-oriented text because its current licence page expressly applies OGL v3.0 to all store content except stated exceptions, and the service is designed for AI applications. Its beta status, dynamic API, absent public corpus inventory and required attribution prevent it from being marked APPROVED. Reading Room supplier outputs remain separately on HOLD. No API key was requested, no export was requested, and no data was downloaded or processed.

## 69. DfE AI Content Store — current licence, attribution and beta-operational recheck (2027-01-01)

**Disposition remains CONDITIONAL.** A fresh review of the live official homepage, licence page and Terms of Service found the same published version 2 notices dated 24 September 2026. The main Content Store page still says its content audit reflects updates available up to January 2026; that editorial cutoff is not a live guarantee that every linked source remains current.

### Attribution scope discrepancy

- The homepage's contributor summary names DfE, Ofsted, STA, EEF and Oak National Academy. The licence page's broader contributor description additionally names DCMS / Incubator for AI as Crown-copyright contributors, and separately identifies Oak National Academy.
- The required short-form attribution for the main AI Content Store specifically names DfE, Ofsted, STA, EEF and Oak National Academy; it does not name DCMS / Incubator for AI. The page permits a short-form link to the licence page instead.
- Preserve the exact required attribution as published and retain the licence-page version. For any specific file attributed to DCMS / Incubator for AI, flag the difference between the contributor description and required attribution for clarification rather than silently inventing an attribution variant. Do not apply the Reading Room attribution to main-store content or vice versa.

### Access and corpus reproducibility

- The current homepage says all users need a 32-character API key issued through DfE's Find and Use an API process; the subscription form requires a subscription name and reason and uses a GOV.UK One account. No key, account or API access was requested or created.
- The current Terms of Service remain version 2 (24 September 2026): beta/trial status, 100 requests per minute, no excessive/aggressive scraping, and a full-export route by contacting the team rather than crawling the API. No contact or export request was made.
- The homepage's example endpoint is the files endpoint. It distinguishes original files (not downloadable from the store), extracted elements, approximately 500-token chunks, downloadable ZIP datasets and collections. These are different representations; a future approved acquisition must identify which representation is being used and preserve the parent source-file identity for every element/chunk.
- The current public pages do not establish a complete immutable corpus inventory, snapshot ID, full dataset release, stable schema commitment or current token count. API fields/endpoints may change without extensive notice, and the service can be withdrawn. Treat any future snapshot as versioned, capture retrieval time and schema, and reconcile all records to the published file-level rights notices.

### Rights interpretation and next gate

The OGL v3.0 default remains conditional on stated exceptions and third-party rights. The service's AI-application purpose and general invitation to train an AI application do not replace a project-specific review of whether the intended base-model pretraining, transformations and downstream checkpoint distribution fit the exact grant and all exclusions. The Reading Room remains separate: the Terms of Service say prototype suppliers own foreground IP, so free access does not establish a training licence for those outputs.

Primary pages rechecked: https://aicontentstore.education.gov.uk/ ; https://aicontentstore.education.gov.uk/licence/ ; https://aicontentstore.education.gov.uk/terms-of-service/ ; https://aicontentstore.education.gov.uk/contact-us/ . No API request, account/key creation, email, export request, file download or content sampling occurred.
