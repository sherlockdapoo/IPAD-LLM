# National-library rights audit: Japan, South Korea and Singapore

Date: 2027-01-01  
Scope: preliminary source-rights and access review for Phase 3 dataset discovery. This is a desk audit, not legal advice or a final legal determination. No source is approved for acquisition or training.

## 163. Japan — National Diet Library (NDL)

### Source and rights evidence

The NDL website terms state that content on `ndl.go.jp` and `kodomo.go.jp` is generally reusable under Japan's Public Data License 1.0 (PDL1.0), except content subject to other usage rules. The terms expressly warn that third-party material may be embedded or identified only indirectly; the user is responsible for checking and clearing those rights. Certain NDL publications and digital exhibitions have separate rules or require an advance reproduction request.

The NDL's reuse guidance distinguishes its own copyright from third-party works. NDL-owned website content may be reused with source attribution, but third-party content generally requires permission unless public domain or a statutory exception applies. For Digital Collections, the individual item's Use status matters: material marked as public domain because its protection period has expired may be reused; items marked as licensed, adjudicated, or restricted to NDL/library/personal transmission require permission from the rightsholder. Status can differ between an aggregate title, volume/issue and individual image/frame, so the exact unit must be checked.

The NDL's copyright guidance explains that much of its collection remains protected even when out of print. Its photoduplication service is governed by library-copying provisions for an individual's own research, with quantity and single-user limits; receiving a research copy is not a general reproduction, bulk extraction or commercial model-training licence. Online publications collected under legal deposit are generally available for viewing at NDL facilities; online access depends on rightsholder permission, and the NDL states it does not provide a download service for the deposited electronic data.

### Preliminary disposition

- **CONDITIONAL:** NDL-authored website text and bibliographic content demonstrably within PDL1.0, after confirming the exact page's terms, attribution, version and third-party exclusions.
- **CONDITIONAL:** Individual Digital Collections objects explicitly marked as public domain due to expiry, only after checking the exact volume/item/frame, Japanese and relevant territorial copyright status, privacy, moral rights and embedded material.
- **HOLD:** Third-party works, licensed/adjudicated items, NDL publications under separate rules, and items with unclear or mixed rights, pending direct written permission compatible with commercial training and downstream model distribution.
- **EXCLUDE:** Research-only photoduplication copies, library/personal-transmission access, on-site-only or otherwise restricted materials, and content whose terms prohibit the intended reuse.

PDL1.0 is a reuse framework for NDL website content; it does not transform the underlying collection into a public-domain corpus. Japanese statutory library access and copying exceptions must not be treated as blanket external training rights.

### Sources

- NDL, [Terms of Use of the National Diet Library's website](https://www.ndl.go.jp/en/sitepolicy/terms).
- NDL, [Utilizing content from the National Diet Library website](https://www.ndl.go.jp/en/use/reproduction).
- NDL, [Information about Copyright](https://www.ndl.go.jp/en/copy/copyright).
- NDL, [E-Legal Deposit System for Online Publications](https://www.ndl.go.jp/en/collect/online).
- NDL Search, [About NDL Search](https://ndlsearch.ndl.go.jp/en/help/about).

## 164. South Korea — National Library of Korea (NLK)

### Source and rights evidence

The NLK's English Digitized Resource page states that full texts digitised by the Library may be used free of charge when copyright has expired or use has been approved. Other copyrighted material is subject to the Korean Copyright Act's library-reproduction framework, and fees may be charged under policies of partner libraries. This access and fee structure does not itself grant bulk commercial training rights.

The page lists materially different classes, including old books and manuscripts, maps, textbooks, monographs, official gazettes, government publications, newspapers, academic books, dissertations, novels and music scores. A limited subset is identified as Korea Open Government License (KOGL) Type 1 (the page specifically notes old newspapers); that label must not be generalised to the entire digitised collection. Government publications also require item-level confirmation of authorship, KOGL type and exclusions rather than an assumption that every government-issued item is unrestricted.

The NLK's downloadable viewer guidance identifies a full-text viewer for copyrighted files restricted to designated computers at the NLK or libraries with copyright agreements. Such controlled viewing is not a download or training permission. The Library's digitised-resource descriptions also include selected works whose copyright issues have been cleared, but the public page does not establish a reusable bulk corpus, a complete item inventory, a licence grant for every item, or permission for model/checkpoint distribution.

### Preliminary disposition

- **CONDITIONAL:** Exact old-newspaper items expressly identified as KOGL Type 1, after retrieving and preserving the item-level licence notice, provenance, version, authorship and third-party/privacy review.
- **CONDITIONAL:** Exact digitised works with documented public-domain status or an explicit rightsholder approval whose scope covers commercial computational training and intended model artefacts.
- **HOLD:** Government publications, textbooks, dissertations, monographs, novels, maps, music scores and other digitised classes until exact item-level licence and rights evidence is available.
- **EXCLUDE:** Copyrighted full texts accessible only through controlled library viewers or partner-library agreements where no compatible external reuse grant exists; any item whose licence is non-commercial, personal-use-only or otherwise incompatible.

The NLK's digitisation, viewing and library-reproduction services are access mechanisms, not general dataset licences. No full-text bulk endpoint, reproducible release snapshot or corpus-wide commercial training grant was established by the reviewed public guidance.

### Sources

- NLK, [Digitized resource and restrictions on use](https://www.nl.go.kr/EN/contents/EN50200000000.do).
- NLK, [Downloadable Viewer Program](https://www.nl.go.kr/EN/contents/EN50500000000.do).
- NLK, [Search Guide](https://www.nl.go.kr/EN/contents/EN50600000000.do).

## 165. Singapore — National Library Board (NLB) and computational data analysis exception

### Source and rights evidence

The NLB Digital Library Reference Guides terms state that site content, data compilations and software are owned by NLB Digital Library or its content suppliers unless otherwise noted. The default website permission allows downloading and printing for personal, non-commercial use only; reproduction, distribution, adaptation, republishing or storage in an information-retrieval system otherwise requires prior written permission. The terms further warn that repository data largely originates elsewhere and that some collections have additional restrictions on repackaging and commercial use.

Separately, Singapore's Intellectual Property Office (IPOS) explains that the Copyright Act 2021 introduced an exception for copying works specifically for computational data analysis, including text/data mining and machine-learning training. The stated safeguards include lawful access, not sharing copies except for limited verification or collaborative research/study, not using the copies for another purpose, and restrictions concerning infringing source copies. The exception is a statutory permitted use, not an NLB licence, a source-provenance guarantee or a general right to redistribute source copies. Its interaction with the proposed model's training, retention, deployment and distribution lifecycle, including whether trained artefacts could communicate protected expression, requires jurisdiction-specific legal review before relying on it.

### Preliminary disposition

- **HOLD:** NLB Digital Library repository content and collections as a bulk corpus, because the default terms are personal/non-commercial and require prior written permission for other reuse; supplier rights and collection-specific restrictions remain.
- **CONDITIONAL:** Exact NLB or third-party works only where a clear item-level licence permits the intended use, or where counsel confirms that a specific statutory exception applies to the complete planned activity and model-artefact lifecycle.
- **CONDITIONAL:** Independently sourced, lawfully accessible Singapore materials may be separately assessed under the computational data analysis exception, but this is not a blanket approval for NLB material, and source copies must remain subject to the statutory safeguards.
- **EXCLUDE:** NLB content expressly limited to personal/non-commercial use, restricted collections, and any material for which lawful access or the required rights basis cannot be established.

For IPAD LLM's current rights policy, the conservative route is not to treat the Singapore exception as a substitute for an explicit reusable source licence. Any future reliance on it requires legal review of lawful access, copy handling, retention/deletion, non-sharing, provenance, third-party rights and model/checkpoint distribution. No legal conclusion is made here.

### Sources

- NLB Digital Library, [Terms of Use](https://reference.nlb.gov.sg/terms-of-use/).
- IPOS, [Can I use copyright works for text and data mining and machine learning?](https://ask.gov.sg/ipos/questions/clglxzrrv00f8l4082ur0u5to).
- IPOS, [Copyright Act 2021 factsheet — computational data analysis](https://www.ipos.gov.sg/docs/default-source/resources-library/copyright/copyright-act-factsheet.pdf).
- IPOS, [Commencement of the Copyright Act](https://www.ipos.gov.sg/news/news-collection/commencement-of-the-copyright-act/).

## Cross-source controls and next gate

1. Preserve the institution, collection, exact item identifier, creator, publication/death dates where relevant, source URL, access date, rights label, licence version, attribution text, exclusions and source snapshot/hash.
2. Separate metadata, library-authored explanatory text, digitised works, OCR/transcriptions, third-party inserts and user-contributed material; do not inherit one layer's rights for another.
3. Check territory-specific copyright, moral rights, privacy/personality rights, database rights and contractual access conditions.
4. Require explicit evidence that the rights basis covers commercial model training and the planned distribution of model weights/checkpoints and associated outputs. A statutory exception or personal research copy must not be silently promoted into a general licence.
5. Keep dev and final held-out benchmark material isolated; do not ingest protected evaluation material into training.
6. No source in this audit is approved, acquired, downloaded, processed or assigned to a train, validation, dev or final held-out split.

