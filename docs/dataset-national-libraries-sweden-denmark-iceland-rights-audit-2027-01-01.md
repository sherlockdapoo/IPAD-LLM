# National-library rights audit: Sweden, Denmark and Iceland (2027-01-01)

Preliminary Phase 3 source-rights screening only. This document is not legal advice and does not authorise acquisition, extraction, copying, commercial LLM training, retention in checkpoints/model weights, or redistribution. Rights must be verified at the exact work, dataset, field, version and access-route level. Public access, legal deposit, searchability and availability for research are not treated as blanket commercial training permission.

## 157. National Library of Sweden (Kungliga biblioteket, KB)

### Source and rights observations
- The Library's KB Digitalt service distinguishes objects marked **FRITT** from those marked **BEGRÄNSAD ÅTKOMST**. FRITT is described as material without copyright that can be used freely. BEGRÄNSAD ÅTKOMST means the object may be viewed but is not free to reuse; the Library gives postcards as an example where a collective licensing agreement permits online display but does not grant downstream reuse.
- The Library's data.kb.se service exposes APIs for searching free material by metadata and retrieving high-resolution images, text files and other digital resources. It describes the object API as supporting automated access for large-scale research projects and notes usage limits and the possibility of API-key quota increases. API functionality and large-scale research access do not independently establish permission to use every returned object for commercial LLM training.
- Svenska tidningar contains nearly 400 years of press material. Its terms permit only one newspaper page at a time for personal use through the reader interface; copyrighted newspapers younger than 100 years are restricted to access in Sweden at KB or participating libraries. Newspapers 100–150 years old are described as almost entirely free of copyright, but individual articles may remain protected and the interface restricts access to search, reading and single-page personal-use printing.
- The Library states that newspapers older than 150 years are assessed as free of copyright and are available for searching and downloading through APIs for larger analysis. Because a newspaper page can contain contributions by many authors and photographs, KB warns that it cannot determine the expiry date of every individual article. The 150-year age category is therefore a useful discovery filter, not a substitute for record/article-level review.
- The National Library's own digital-collections page says digitisation has occurred for different reasons, including preservation, research projects and user-commissioned digitisation. Digitisation alone does not establish reuse rights. Sensitive, offensive or historically derogatory material may also occur in the collections and needs content review.
- The open-data API is described as exposing “free material”; no blanket licence for all metadata, text files, or all cultural-heritage objects was established by the pages reviewed. Pin the exact dataset/API response and rights label for any future candidate.

### Disposition
- **CONDITIONAL:** exact KB Digitalt objects marked FRITT and individually verified as public domain in relevant territories; exact Svenska tidningar newspaper/article material older than 150 years only after verifying article-level exceptions, contributor/photograph rights, provenance and territorial copyright. Retain identifiers, rights labels, source metadata, access method and retrieval/version records.
- **HOLD:** Svenska tidningar material aged 100–150 years, mixed/unknown-rights newspapers, and open-data API objects without a clear item-level reuse statement. The Library's research-oriented large-scale API does not itself establish commercial model-training rights.
- **EXCLUDE:** BEGRÄNSAD ÅTKOMST objects absent separate rights clearance; copyrighted newspapers accessed only under personal-use/single-page restrictions; any API or reader material whose terms do not permit the intended extraction and training.

### Sources reviewed
- National Library of Sweden, *About Svenska tidningar* and *Terms of use and copyright* (official service pages; Swedish/English versions; accessed 2027-01-01).
- National Library of Sweden, *KB Digitalt — About the service* (official object status definitions; accessed 2027-01-01).
- National Library of Sweden, *Use the Library's open data via API* (official API capabilities and rate-limit description; accessed 2027-01-01).

## 158. Royal Danish Library (Det Kgl. Bibliotek)

### Source and rights observations
- The Library states that it generally does not own copyright in the works in its collections. Rights usually remain with creators or assignees; in some cases authors have transferred or donated rights to the Library, which can then grant permission. It notes the general Danish copyright term as the author's life plus 70 years and that private-use copying is a distinct exception.
- The Library's LOAR page describes open datasets containing raw text from books, press writings and OCR from digitised newspapers. It says these datasets may be used for natural-language processing, text and data mining for **research and teaching**. This is a defined use description and is not evidence of permission for commercial LLM training.
- The Library's broader cultural-heritage data page says many datasets are available for research or study, while other data can be provided upon request for research use. It identifies a subset from the Archive of Danish Literature as free of copyright and suitable for digital analysis. The exact dataset subset is a potential public-domain candidate, but its constituent works, edition/transcription provenance and territorial status still need verification.
- The Library's research-data page includes Freedom of the Press Writings (1770–1773) and OCR from newspapers dated 1660–1877. The LOAR page frames the datasets as research/teaching resources; a dataset's historical age or OCR availability is not by itself proof that all embedded contributions are free of rights.
- The LOAR service's end-user terms (reviewed as additional context) describe LOAR as a non-commercial service and state that data remain protected by copyright unless an applicable CC licence is specified. Each dataset's own licence and contributor rights therefore control; repository hosting is not a general commercial training grant.
- The Library's private-user regulations state that commercial use of content is not allowed and systematic printing/downloading of large quantities is prohibited. They also direct users to check the access-point terms for digital material. These rules reinforce that personal library access is not a route for corpus-scale training.
- Digitisation and OCR/HTR may make collection material analytically accessible, but the Library itself advises a source-critical approach because digitisation has taken place for different reasons and only parts of some collections have been digitised.

### Disposition
- **CONDITIONAL:** the exact Archive of Danish Literature dataset subset described by the Library as free of copyright, after obtaining its dataset manifest, verifying every included work/edition/transcription, and confirming that the precise export carries no additional restriction. Public-domain text only; images and third-party editorial matter are separate.
- **HOLD:** LOAR research/teaching datasets, Freedom of the Press Writings, newspaper OCR, research-request collections and general digital-library objects pending written permission expressly covering commercial LLM training, bulk extraction, retention in model artefacts and redistribution. The Library's research/teaching language is not treated as commercial permission.
- **EXCLUDE:** licensed material whose item terms or library user regulations prohibit commercial use or systematic downloads; private-use copying and research-only access are not compatible grants.

### Sources reviewed
- Royal Danish Library, *Copyright and use of our materials* (official page; accessed 2027-01-01).
- Royal Danish Library, *LOAR* and *Cultural heritage as data and datasets* (official research-data descriptions; accessed 2027-01-01).
- Royal Danish Library, *User regulations* (official private-user terms; accessed 2027-01-01).
- LOAR, *Terms of service for end users* (repository terms; older PDF reviewed as contextual evidence, with dataset-specific current terms still required).

## 159. National and University Library of Iceland (Landsbókasafn Íslands — Háskólabókasafn)

### Source and rights observations
- Iceland's legal-deposit framework requires publishers and producers to deposit books, journals, newspapers, music, posters, brochures and other published material, including electronic publications and websites. The Library describes legal deposit as a preservation responsibility so that material remains accessible for study and research.
- Electronic legal-deposit material is preserved in Rafhlaðan and Tímarit.is. The deposit process requires the publisher/producer to specify whether each deposited item is to have open or closed access indefinitely. This access designation does not itself grant copyright permission to third parties for commercial text/data mining or model training.
- The Library's legal-deposit pages explain what material is collected and how it is deposited, but the pages reviewed do not establish a blanket licence for commercial reuse, automated extraction, or model artefact distribution. The underlying publisher/author rights and the specific open/closed access conditions remain decisive.
- The Árni Magnússon Institute for Icelandic Studies is a separate institution, not the National and University Library. Its 2020 Open Access & Open Data policy is relevant only to material generated or published by that Institute. It says licensing decisions involving copyright must be made with relevant rights holders and recognises that rights may attach to individual database entries, manuscript portions or the compilation. It encourages Creative Commons licensing and explains that CC BY allows commercial reuse with attribution, while BY-SA and NC variants impose additional obligations or restrictions.
- The Institute's policy also describes its own journal and book-publication practices, but does not establish a blanket CC licence for its entire corpus or for National Library holdings. Any future candidate must be checked against the exact journal/article/book notice and third-party components.

### Disposition
- **HOLD:** National Library legal-deposit material, Rafhlaðan, Tímarit.is and archived websites unless the exact item is independently public domain or carries a licence/written permission expressly covering commercial LLM training and the complete model-artefact lifecycle. Open access status is not sufficient by itself.
- **CONDITIONAL:** exact Institute-authored text or datasets from the Árni Magnússon Institute only where the specific item carries a compatible licence such as CC BY 4.0 and rights-holder, database, attribution, privacy and third-party checks are complete. This is a separate institutional source lead, not a National Library licence.
- **EXCLUDE:** items with NC restrictions or any research-only/closed-access or rights-holder terms incompatible with commercial training; BY-SA and BY-ND items remain on hold for licence-compatibility review rather than being presumed usable.

### Sources reviewed
- National and University Library of Iceland, *Legal deposit* and *Electronic material* (official collection and deposit pages; accessed 2027-01-01).
- Árni Magnússon Institute for Icelandic Studies, *Policy on Open Access & Open Data* (policy amended in 2019/2020 and approved 9 June 2020; reviewed only as a separate institutional source; accessed 2027-01-01).

## Cross-source decision record
- Research/teaching permissions, private-use access, public online access, legal deposit, digitisation and OCR do not by themselves establish commercial model-training permission.
- Sweden's explicitly free/public-domain material is a candidate only at the item level; KB's BEGRÄNSAD ÅTKOMST and reader-only newspaper routes are not treated as training permissions.
- Denmark's Archive of Danish Literature subset is a narrowly described public-domain lead. LOAR's research/teaching purpose is not broadened to commercial training without a separate grant.
- Icelandic legal deposit preserves works; it does not transfer copyright to the Library or grant downstream training rights. The Árni Magnússon Institute is assessed separately and only under exact work-level licences.
- No content, metadata export, OCR, scan, digital object, API response or full text was downloaded or processed for this audit. No source was approved or assigned to train, validation, dev or final held-out splits. No permission was requested, licence accepted, contract made or fee paid. No model, tokenizer, application, training configuration, evaluation material or infrastructure changed.
