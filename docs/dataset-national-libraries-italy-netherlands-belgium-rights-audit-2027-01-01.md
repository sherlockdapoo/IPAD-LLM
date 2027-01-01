# National-library rights audit: Italy, the Netherlands and Belgium (sections 172–174)

Date: 2027-01-01  
Scope: preliminary desk review of public terms and rights information for the Biblioteca nazionale centrale di Firenze (BNCF), Koninklijke Bibliotheek (KB; National Library of the Netherlands) and KBR (Royal Library of Belgium). This is not legal advice or permission to acquire or train on any material.

## 172. Italy — Biblioteca nazionale centrale di Firenze (BNCF)

### Evidence reviewed
- BNCF's digital-collections page says that the manuscripts and incunabula collection is available through TECA BNCF. It also states that the BNCF's Internet Archive collection consists of public-domain works, but that the reproductions may be used exclusively for non-commercial purposes under the cited Cultural Heritage Code framework; other uses require authorisation from the Library.
- BNCF's library regulation states that digital copies of documents no longer protected by copyright are freely accessible, while digital copies of copyright-protected documents are consultable only through the Library's internal network. Its reproduction rules distinguish personal study/research and non-profit activity from editorial/commercial uses; commercial editorial reproduction requires authorisation from the Library's Director.
- The BNCF's Nuovo soggettario page describes the thesaurus as a maintained semantic indexing resource. Its technical documentation identifies the thesaurus linked-open-data metadata as reusable under CC BY 4.0, with attribution. The accompanying 2021 guide itself is separately licensed CC BY-NC-ND 4.0; that guide licence must not be confused with the thesaurus data licence.
- BNCF online resources also include licensed databases and resources restricted to authenticated library users; their availability through the Library is not a general reuse grant.

### Disposition
- Exact Nuovo soggettario thesaurus linked-open-data records explicitly covered by CC BY 4.0: **CONDITIONAL** candidate, limited to the identified thesaurus metadata and exact licence scope, with attribution, version and source provenance retained.
- The Nuovo soggettario explanatory guide (CC BY-NC-ND 4.0): **EXCLUDE** from model-training reuse; the no-derivatives condition is incompatible with the intended corpus transformations and training workflow, and the non-commercial restriction also prevents treating it as an unrestricted commercial-capable source.
- BNCF Internet Archive collection reproductions: **EXCLUDE** for this project unless the Library gives specific written authorisation for the intended commercial-capable AI use. The Library's page expressly states non-commercial use only despite identifying the underlying works as public domain.
- TECA manuscripts/incunabula, other digitised collection objects and catalogue records: **HOLD** pending item-level rights, service terms and reuse permission review. Public access or copyright expiry does not by itself resolve the Library's stated reproduction conditions, third-party rights or cultural-property rules.
- Licensed databases and restricted resources: **EXCLUDE** absent a separate licence explicitly permitting the intended extraction, training, derived-model and distribution uses.

### Official sources
- BNCF digital collections: https://bncf.cultura.gov.it/collezioni-digitalizzate/
- BNCF library regulation (digital access and reproduction rules): https://bncf.cultura.gov.it/biblioteca/regolamento-della-biblioteca-nazionale-centrale-di-firenze/
- BNCF reproduction service: https://bncf.cultura.gov.it/servizi/riproduzioni/
- BNCF Nuovo soggettario: https://bncf.cultura.gov.it/biblioteca/nuovo-soggettario/
- BNCF Nuovo soggettario technical guide (thesaurus linked data and CC BY reference): https://bncf.cultura.gov.it/wp-content/uploads/2020/01/Nuovo-soggettario_Guida.pdf

## 173. The Netherlands — Koninklijke Bibliotheek (KB)

### Evidence reviewed
- The KB's data-services page says digital collections and metadata are supplied through linked data, bulk downloads, APIs and Wikimedia Commons. It permits free use where copyright law allows; copyrighted material may sometimes be made available for non-commercial scientific research, potentially under contract or within KB premises.
- The KB's commercial generative-AI statement explicitly says it has adapted its terms and implemented technical measures to restrict commercial AI parties from crawling Delpher and DBNL for model training. It separately states that academic research access remains supported.
- The KB's copyright page says general website content may be subject to copyright and database rights, and that large-scale copying requires permission. Item-specific licences take precedence; some individual material may be CC BY, while electronic-journal articles have stricter conditions.
- The KB distinguishes copyright-free/open material from non-open material, with access and permitted reuse varying by collection, file, metadata type and legal status.

### Disposition
- Exact KB data/metadata records for which the KB or relevant rightsholder clearly identifies an open licence or public-domain status permitting the proposed reuse: **CONDITIONAL** candidate, with item-level rights, licence version, source, provenance and personal-data screening.
- Delpher and DBNL content for commercial-capable model training: **EXCLUDE** from crawling or bulk acquisition under the KB's express commercial-AI restriction. Do not attempt to circumvent its terms or technical measures.
- Other copyrighted KB collection content: **HOLD**; the KB describes some access possibilities for non-commercial scientific research, not a general commercial AI-training licence. A research-access contract or on-site access does not automatically authorise training or model distribution.
- KB website, database and catalogue content: **HOLD** unless exact fields/records carry a compatible open licence or the KB grants permission. Do not infer an open licence from API, bulk-download or linked-data availability.
- Wikimedia Commons copies: assess each file's actual creator/rightsholder licence and provenance independently; the presence of a copy on Commons is not a blanket licence for the entire KB collection.

### Official sources
- KB data services: https://www.kb.nl/en/research-find/for-researchers/data-services-apis-and-downloads
- KB statement on commercial generative AI: https://www.kb.nl/en/ai-statement
- KB copyright and terms of use: https://www.kb.nl/en/contact/copyright

## 174. Belgium — KBR (Royal Library of Belgium)

### Evidence reviewed
- KBR states that digital collections include public-domain works, works for which it has rightsholder consent, and orphan works under the applicable statutory framework. Free access to an orphan work is not equivalent to a general commercial training licence.
- KBR applies a practical pre-1919 access threshold to digitised newspapers and periodicals. Later issues are access-restricted to its reading room/network or to users who request access under Belgian statutory exceptions for academic research or education. The threshold is an access policy, not a substitute for item-level rights clearance.
- Born-digital publications are generally protected and available only on-site via read-only terminals, with official documents treated separately.
- For digitised reproductions with a download button, KBR says most are under CC0 1.0, but some carry more restrictive licences such as CC BY-NC or CC BY-NC-ND. For other reproductions and associated metadata, prior KBR consent is required. KBR specifically requires contact for commercial use.
- KBR's reproduction regulations separately require prior permission for commercial publication and restrict transfer of supplied reproductions to third parties. The digital-collections page is the more specific source for downloaded collection objects and their item-level licence labels.

### Disposition
- Exact downloadable KBR reproductions explicitly labelled CC0 1.0: **CONDITIONAL** candidate, subject to confirming that the label applies to the exact file and that no underlying third-party rights, personal data or other restrictions remain.
- Items labelled CC BY-NC or CC BY-NC-ND: **EXCLUDE** for the project's commercial-capable training corpus.
- BelgicaPress/BelgicaPeriodicals content published after 1918 and protected born-digital publications: **EXCLUDE** from bulk acquisition or training absent express rights-holder and KBR permissions compatible with the intended use. Research/education access restrictions are not commercial model-training permissions.
- Other digital reproductions and associated metadata without a clear item-level open licence: **HOLD** pending written KBR permission. Public access, a download button, digitisation for preservation, or orphan-work status alone does not establish the required rights for model training and distribution.
- Newspaper rights are especially complex because KBR describes periodicals as collective works with potentially multiple contributors; apply item/issue/article-level checks rather than relying solely on publication date.

### Official sources
- KBR digital-collections copyright and reuse terms: https://www.kbr.be/en/digitisation/digital-collections-what-about-copyrights/
- KBR digital collections overview: https://www.kbr.be/en/collections/digital-collections/
- KBR reproduction and copyright regulations: https://www.kbr.be/en/reproduction-and-copyright-regulations/

## Cross-source conclusion and controls

This review identifies narrow, potentially reusable metadata or object subsets, not three corpus-wide licences. BNCF's Nuovo soggettario thesaurus data has a distinct CC BY 4.0 route, while its explanatory guide has a separate CC BY-NC-ND licence and its Internet Archive reproductions are stated to be non-commercial only. The Dutch KB expressly restricts commercial AI crawling of Delpher and DBNL; API/bulk availability and academic research access do not override that restriction. KBR's CC0 route applies to exact downloadable objects carrying that label; restrictive item licences, post-1918 newspaper access controls and born-digital read-only access must be kept separate.

All dispositions are preliminary desk-screening results. No data, metadata export, OCR, image, newspaper page, manuscript scan, API response or corpus payload was downloaded, copied, sampled or processed. No source was approved or assigned to train, training-validation, development or final held-out splits. No permission request, licence acceptance, contract or payment occurred. No model, tokenizer, application, training configuration, evaluation material or infrastructure was changed.
