# National-library rights audit: Germany, Austria and Switzerland (2027-01-01)

Preliminary Phase 3 rights and terms screening. This is not legal advice and does not authorise acquisition, scraping, automated extraction, copying, commercial LLM training, retention in checkpoints/model weights, or redistribution. Decisions below apply only to the described rights layer; exact records, works, licences, versions, access terms, third-party material, database rights, privacy and model-artefact obligations must be checked before any use.

## 160. German National Library (Deutsche Nationalbibliothek, DNB)

### Source and rights observations
- The DNB Linked Data/SPARQL service exposes semantic metadata for the German National Bibliography, the Integrated Authority File (GND), the German Union Catalogue of Serials (ZDB) and the German ISIL agency. The service states that all DNB metadata are released as open data under CC0 1.0.
- The SPARQL service's own terms/disclaimer separately warn that metadata and interfaces are supplied without guarantees of continuity, timeliness, error-free or complete operation, or freedom from third-party rights such as personality rights and copyright. The CC0 statement therefore does not eliminate the need to screen personal data, third-party supplied descriptions and records that may contain protected material.
- DNB digitisation documentation distinguishes bibliographic metadata from full-text data. It says copyright-free objects may be published under CC0 and can in some cases be commercially reused, while other digitised works are made available under their individual licensing conditions. Full text is made available to other information providers only where legally possible. This is a rights-by-object distinction, not a blanket licence for all OCR or digitised holdings.
- The current German National Library Act (DNBG) §16a authorises the Library to reproduce and transmit certain non-physical media works systematically and automatically for its own and external legal-deposit collections where the works are publicly accessible without restrictions or supplied to the Library. A separate provision permits certain copies on a user's behalf for non-commercial scientific research under specified conditions. These are statutory permissions for the Library and defined research activity; they are not a general downstream commercial-training licence granted to every user.
- DNB user conditions also distinguish access and copying from publication/reuse. The conditions reviewed state that permission to consult archival material does not itself authorise publication of texts, and copying remains subject to intellectual-property, personal and other rights. On-site access, library provision, legal deposit or the Library's own systematic collection activity should not be conflated with a user's commercial TDM rights.

### Disposition
- **CONDITIONAL:** exact DNB bibliographic/authority metadata covered by the explicit CC0 1.0 statement, after pinning the dataset/service and export version and screening personal data, third-party text and record-level exclusions. Preserve source identifiers, retrieval date, schema, licence evidence and provenance.
- **CONDITIONAL:** exact digitised works explicitly marked public domain/CC0, only after confirming that the licence applies to the full text/OCR and any associated images, and checking privacy, third-party and territorial rights.
- **HOLD:** DNB digitised full texts, OCR, sound recordings, archival texts and any item whose reuse licence is absent, unclear or limited to reading, research or another purpose. Obtain express permission compatible with commercial training, retention in model artefacts and distribution where the rights holder or terms require it.
- **EXCLUDE:** material whose item-level licence or access conditions prohibit commercial reuse, and any material carrying unresolved third-party, privacy or personality-right restrictions.

### Sources reviewed
- German National Library, DNB SPARQL Service / Linked Data service: service scope, disclaimer and explicit CC0 1.0 statement for DNB metadata (accessed 2027-01-01).
- German National Library Act (DNBG), §16a, official German federal legislation portal (current page accessed 2027-01-01).
- German National Library, *Digitisation Strategy 2017–2020* (historical policy document; used only to corroborate the metadata/full-text and item-specific licensing distinction, not treated as current blanket permission).
- German National Library, *Conditions of Use* (4 February 2025 PDF; copying, archive-use and publication restrictions reviewed).

## 161. Austrian National Library (Österreichische Nationalbibliothek, ÖNB)

### Source and rights observations
- The ÖNB's general use page states that the Library does not assert its own copyright exploitation rights over content or digital copies made available on its websites and expressly agrees to subsequent use at the web resolution provided. It immediately qualifies this permission: users must individually clarify any existing third-party rights before reuse.
- The general website permission has a specific exception for scans made by Google: those scans may be used only for non-commercial purposes during the stated limited period. The relevant end date is attached to the individual object. A general website reuse statement must not override this more specific restriction.
- Austrian Books Online (ABO) is a public-private digitisation partnership with Google. The Library says it digitises copyright-free historical works, provides searchable full text and PDF downloads, but expressly restricts the digitised material to non-commercial use and requires credit to the Austrian National Library. The fact that the underlying works are described as copyright-free does not erase the separate stated non-commercial use condition applicable to these digitised files.
- The Library's portals include newspapers, magazines, postcards, images, legal texts, web archives, manuscripts, music and other special collections. Their presence on ÖNB websites does not mean that all contributors, photographs, scans, OCR, metadata or associated objects share one licence. Each record and the applicable collection-specific terms must be inspected.
- The Library's digitisation and access functions, full-text search, downloadable PDFs and research portals establish technical availability, not a universal right to extract and use the material in commercial model training.

### Disposition
- **CONDITIONAL:** exact ÖNB-authored web content or digital objects only where the general subsequent-use permission clearly applies, the item is available at the permitted web resolution, and all third-party rights, privacy, personality and other restrictions are independently cleared. Keep the exact object permalink and evidence of the permission.
- **HOLD:** mixed-rights collection objects, OCR/full text, image collections, newspapers, manuscripts, web archives and other material where rights are not explicit at record level. Seek a written grant where needed that expressly covers commercial TDM/LLM training, model-weight/checkpoint retention and artefact distribution.
- **EXCLUDE:** Austrian Books Online scans and any Google-created scans while their specific non-commercial restriction applies; any item carrying an NC-only or other incompatible condition. Do not infer commercial training rights from the public-domain status of the underlying work or from free download availability.

### Sources reviewed
- Austrian National Library, *Use* (official English page; web-resolution subsequent-use permission, third-party rights and Google scan exception; accessed 2027-01-01).
- Austrian National Library, *Austrian Books Online* (official English page; digitisation scope, full-text/PDF access and non-commercial-use restriction; accessed 2027-01-01).
- Austrian National Library, *Digital collections* and linked portal descriptions (collection breadth and object-level discovery; accessed 2027-01-01).

## 162. Swiss National Library (Schweizerische Nationalbibliothek / Bibliothèque nationale suisse)

### Source and rights observations
- The Swiss National Library's digital collections include newspapers, periodicals, books, dissertations, websites, image documents, literary archives and sound collections. Bibliographic descriptions are also available through Helveticat. The Library states that documents protected by copyright can be consulted on public-room PC workstations at the Library; free online access to a portal therefore does not imply that every underlying document is free to reuse.
- The Library's digitisation principles say that documents are digitised when they are not protected by copyright or, if protected, when an agreement with the publisher permits their use. Some digitised collections can be consulted only on the Library's premises because of copyright. A digitisation decision or an access agreement between the Library and a publisher does not itself establish that a third party may extract and train on the work.
- The Library's reproduction guidance states that copies made by users from the General Collection are strictly for personal use. Whole newspaper issues may be copied only when out of copyright; otherwise only extracts may be copied. The Library's reproduction order form also says payment for a reproduction authorises one use for the stated purpose, does not transfer intellectual-property rights, and requires users to obtain rights-holder permission for uses beyond those legally permitted.
- The Regulations on the Use of the Swiss National Library (1 May 2023) place responsibility on users to comply with copyright and personality rights. They state that public-domain documents are not subject to copyright, personality-right or data-protection restrictions under those rules, while reproductions of General Collection documents are for personal use and any other use requires written consent from the copyright holder. This does not remove independent privacy, personality, confidentiality or third-party considerations in any particular record.
- The Swiss Literary Archives and Prints and Drawings Department have separate access and use provisions, archive agreements and rights-holder authorisation requirements. Literary estate material may remain protected until 70 years after the author's death, and unpublished documents may require specific written consent. These collections must not be treated as equivalent to ordinary public-domain books.
- The Library's free catalogue/database access and the existence of open-data routes do not themselves establish a blanket CC0 licence for all catalogue records, OCR, scans or full-text collections. Any metadata dataset must have its own explicit licence and be screened for personal data and third-party content.

### Disposition
- **CONDITIONAL:** exact works independently verified as public domain in all relevant territories, with privacy, personality, confidentiality, third-party and database checks complete. Retain the record-level evidence and distinguish the work's rights from any separate digitisation, OCR or database conditions.
- **HOLD:** Helveticat and other catalogue metadata exports unless an explicit compatible licence is established; e-Helvetica, e-newspaperarchives.ch, E-Periodica, born-digital web archives, OCR/full text, sound collections, literary archives and special collections absent item-level clearance. Written consent must cover the proposed commercial training and model-artefact lifecycle where required.
- **EXCLUDE:** reproductions supplied for personal use or one stated purpose only, copyrighted documents available solely through on-site access, and any item whose access, reproduction or archive agreement prohibits the intended bulk extraction or commercial training.

### Sources reviewed
- Swiss National Library, *Digital collections: access* (official access and collection overview; accessed 2027-01-01).
- Swiss National Library, *Principles of digitisation* (official criteria and publisher-agreement distinction; accessed 2027-01-01).
- Swiss National Library, *Reproductions* and digital reproduction order terms (personal-use restrictions, one-use scope and no transfer of intellectual-property rights; accessed 2027-01-01).
- Swiss National Library, *Regulations on the Use of the Swiss National Library* (1 May 2023; official PDF, copyright, personality and reproduction rules).
- Swiss National Library, *Range and access* for the Swiss Literary Archives (archive-specific access and rights-holder permission; accessed 2027-01-01).

## Cross-source decision record
- Metadata CC0 does not clear the underlying works, digitised reproductions, OCR, images, personal data or third-party contributions.
- Library statutory authority to preserve, copy or systematically process legal-deposit works is not a transferable commercial LLM-training licence for external users.
- Free access, full-text search, downloadable PDFs, research portals, on-site consultation and paid reproduction services do not by themselves authorise commercial training or distribution of model artefacts.
- For every candidate, retain the exact item identifier, creator/rightsholder, source URL, acquisition route, licence version, licence evidence, rights exclusions, retrieval date, content hash, language, privacy review and intended split. Do not assign anything to train, validation, dev or final held-out splits until these checks and provenance controls are complete.
- No DNB, ÖNB or Swiss National Library content, metadata export, OCR, scan, digital object, API response or full text was downloaded or processed for this audit. No permission was requested, licence accepted, contract made or fee paid. No source was approved or assigned to any dataset split. No model, tokenizer, application, training configuration, evaluation material or infrastructure changed.


## Governance and traceability correction — 2027-01-02

**Current disposition: HOLD — NOT APPROVED FOR ACQUISITION OR TRAINING for all source classes in sections 160–162.** The audit names the German National Library, Austrian National Library and Swiss National Library and describes rights policies, but it does not provide direct URLs to the primary institutional sources or exact traceable policy references. The descriptions below are retained as historical screening notes, not verified permission. The former CC0, subsequent-use and other source dispositions must not be relied upon until the exact official source, licence/policy version, date and scope are linked. No further source access or acquisition is authorised by this correction.
