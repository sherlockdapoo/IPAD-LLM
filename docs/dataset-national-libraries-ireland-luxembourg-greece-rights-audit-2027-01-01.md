# National-library rights audit: Ireland, Luxembourg and Greece

**Date:** 2027-01-01  
**Scope:** Sections 175–177 of the Phase 3 dataset-discovery review. Public institutional terms and collection guidance only; no content acquisition.  
**Disposition vocabulary:** CONDITIONAL = potentially usable only within a precisely documented licence/rights scope; HOLD = no acquisition or training until clarification/permission; EXCLUDE = incompatible with the project's intended commercial-capable model and artefact lifecycle under the reviewed terms.

## Section 175 — National Library of Ireland (NLI)

**Candidate classes**
- NLI-authored website guidance and institutional explanatory text.
- Digitised collection images, manuscripts, newspapers, photographs, maps and other collection objects.
- Born-digital and archived-web collections, including material with donor, publisher or third-party rights.

**Evidence and rights analysis**
- NLI's current permission page states that permission to reuse collection material must be secured in advance of publication, broadcast or exhibition. It defines reuse to include online posting/distribution and states that users must obtain the underlying copyright holder's permission where copyright is not held by NLI. Its fee schedule is for specified one-time publication uses; it is not a blanket corpus-training licence. [NLI Permission to Re-use](https://www.nli.ie/collections/using-our-collections/permission-re-use)
- NLI's copyright guidance distinguishes copyright ownership from permission to reproduce a supplied copy. It states that many collection items remain in copyright and that written permission from the rightsholder may also be required. Fair dealing for research/private study is a limited statutory context and should not be treated as a commercial LLM training grant. [NLI Copyright](https://www.nli.ie/collections/using-our-collections/copyright)
- NLI copying guidance says supplied copies are for private use and may not be reused, distributed or published without permission. The site-usage notice also prohibits unauthorised reproduction and extraction/storage of website content. [NLI Copying Services](https://www.nli.ie/collections/using-our-collections/copying-services) · [NLI Site Usage Notice](https://www.nli.ie/site-usage-policy)
- NLI explains that digital collections include digitised and born-digital material, and that rights/reuse permissions are recorded as part of collection metadata; collection access itself does not establish reuse rights. [NLI Digitisation](https://www.nli.ie/digitisation) · [NLI Digital Collecting](https://www.nli.ie/collections/our-work-collections/digital-collecting)

**Disposition**
- NLI collection images, scans, OCR, full text, manuscripts, newspapers, photographs and born-digital objects: **HOLD** pending exact item-level copyright, donor/contract, privacy and written reuse permission that expressly covers commercial model training and intended model/checkpoint distribution.
- Copies supplied for private study/research and reading-room photography: **EXCLUDE** from training under the reviewed private-use/reuse restrictions unless a separate written compatible grant is obtained.
- NLI website text: **HOLD** under the reviewed site-usage notice absent a clearly applicable open licence or written permission. Do not assume an institutional website statement overrides underlying third-party rights.
- Exact NLI-authored material with a separate explicit compatible open licence, if found later: **CONDITIONAL** only within that licence's scope, after provenance and third-party checks.

## Section 176 — National Library of Luxembourg (BnL)

**Candidate classes**
- eluxemburgensia digitised newspapers, journals, manuscripts, books, posters and postcards, including OCR/full-text search.
- BnL digital-library resources and the Luxembourg Web Archive.
- Separately identified metadata or individual objects with explicit licences, if present.

**Evidence and rights analysis**
- BnL's internal regulations state that, unless otherwise specified, digital-library resources are reserved for private, educational or scientific use; systematic downloading and distribution to unauthorised third parties are prohibited. Each resource may have its own conditions and data-protection rules. [BnL Internal Regulations, section 4.2](https://bnl.public.lu/en/support/reglements/ordre-interieur-pret.html)
- BnL's legal/reprographics guidance says the Library generally does not hold the rights in collection documents and cannot grant permission to publish them; users must check legal exceptions or obtain the necessary rightsholder permissions. Publication requires the Library to be credited and a supporting copy deposited, but that acknowledgement requirement is not itself a reuse licence. [BnL Reprographic Services](https://bnl.public.lu/en/services/reprographie.html)
- eluxemburgensia provides remote access and some downloadable PDFs/OCR, but BnL explicitly says use must comply with copyright law. Availability, OCR searchability and download functionality do not grant commercial training rights. [BnL eluxemburgensia](https://bnl.public.lu/en/offres-numeriques/eluxemburgensia.html)
- The Luxembourg Web Archive is restricted to on-site reading-room terminals because of copyright restrictions. [BnL Web Archive](https://bnl.public.lu/en/offres-numeriques/webarchive.html)

**Disposition**
- eluxemburgensia text, OCR, images and digitised publications: **HOLD** pending item-level rights and a compatible commercial-training grant; private/educational/scientific-use terms do not clear commercial-capable training.
- BnL digital-library resources with no explicit alternative licence: **EXCLUDE** under the default private/educational/scientific-use and anti-systematic-download terms.
- Luxembourg Web Archive: **EXCLUDE** from acquisition under current on-site-only access and copyright restrictions; no access or training grant established.
- Exact metadata/object records carrying an explicit open licence: **CONDITIONAL** only for the specific licensed fields/objects, subject to item rights, privacy, attribution and database-rights review.

## Section 177 — National Library of Greece (NLG)

**Candidate classes**
- Digital Collections Platform metadata.
- Platform databases and their structure/selection/arrangement.
- Digitised manuscripts, monographs, maps and other individual works, each with its own rights record or default NLG work licence.

**Evidence and rights analysis**
- NLG expressly makes Digital Collections Platform metadata available under CC0 1.0. This is a potentially useful metadata-only candidate, subject to confirming the exact exported fields, source provenance, personal-data status and any rights in third-party elements. [NLG Terms of Use and Policies](https://digitalcollections.nlg.gr/nlg-repo/dl/en/terms.html)
- The NLG database licence (ODbL-NLG) is explicitly non-commercial. It also requires attribution and share-alike licensing for derivative databases, and excludes commercial activity/use. It governs database rights and does not clear copyright in individual content items; repeated/systematic extraction of nominally insubstantial portions may amount to substantial extraction. [NLG ODbL-NLG](https://digitalcollections.nlg.gr/nlg-repo/dl/en/terms.html)
- The default NLG licence for individual works requires attribution, prohibits commercial use, prohibits derivative works and prohibits distribution. The platform states that each work's own open/other licence must be checked, and reproduction beyond the applicable licence framework requires prior written permission. [NLG licence summary and work licence](https://digitalcollections.nlg.gr/nlg-repo/dl/en/terms.html)
- NLG's FAQ says the platform provides online access to digitised manuscripts, monographs and maps; access and high-resolution viewing are not a separate commercial-training permission. [NLG FAQ](https://digitalcollections.nlg.gr/nlg-repo/dl/en/faq.html)

**Disposition**
- Exact NLG metadata explicitly covered by CC0 1.0: **CONDITIONAL** metadata-only candidate; retain source identifiers/provenance and check privacy, third-party fields and database extraction scope.
- NLG platform database as a whole or substantial/systematic extraction: **EXCLUDE** under ODbL-NLG's non-commercial restriction and share-alike obligations, absent a separately granted compatible licence.
- Individual works under the default NLG work licence: **EXCLUDE** for commercial-capable model training because of non-commercial, no-derivatives and no-distribution conditions.
- Individual works with a separately recorded open licence: **CONDITIONAL** only if the exact licence permits the intended training and model/checkpoint lifecycle; verify item-level rights, attribution, third-party material and privacy. Unlabelled/unclear works remain **HOLD** pending written permission.

## Cross-library conclusions and acquisition gates

1. None of these three institutions provides a blanket commercial LLM-training licence for its complete digitised collection.
2. Public access, searchable OCR, downloadable files, legal deposit, reading-room access and permission to make a private research copy do not establish permission for commercial-capable training or model/checkpoint distribution.
3. Metadata and database rights must be evaluated separately from rights in individual works. CC0 metadata does not clear embedded text, images, personal data or third-party material.
4. Any future candidate requires an immutable source snapshot, exact item/field inventory, source URL and access date, rights-holder/provenance record, licence text/version, attribution obligations, third-party exclusions, privacy review, deduplication and split-isolation plan.
5. Do not scrape, bulk-download, sample, process or train on any of these collections under this audit. Obtain legal review and any necessary written permissions before acquisition.

**Overall result:** NLI collection material = HOLD; Luxembourg BnL default digital resources = EXCLUDE/HOLD by exact resource; NLG CC0 metadata = CONDITIONAL, while ODbL-NLG database and default-NLG-licensed works = EXCLUDE. No source is approved for acquisition or training. This is preliminary desk research, not legal advice.

## Official source register

- National Library of Ireland, Permission to Re-use: https://www.nli.ie/collections/using-our-collections/permission-re-use
- National Library of Ireland, Copyright: https://www.nli.ie/collections/using-our-collections/copyright
- National Library of Ireland, Copying Services: https://www.nli.ie/collections/using-our-collections/copying-services
- National Library of Ireland, Site Usage Notice: https://www.nli.ie/site-usage-policy
- National Library of Ireland, Digitisation: https://www.nli.ie/digitisation
- National Library of Ireland, Digital Collecting: https://www.nli.ie/collections/our-work-collections/digital-collecting
- Bibliothèque nationale du Luxembourg, Internal regulations and lending rules: https://bnl.public.lu/en/support/reglements/ordre-interieur-pret.html
- Bibliothèque nationale du Luxembourg, Reprographic services: https://bnl.public.lu/en/services/reprographie.html
- Bibliothèque nationale du Luxembourg, eluxemburgensia: https://bnl.public.lu/en/offres-numeriques/eluxemburgensia.html
- Bibliothèque nationale du Luxembourg, Web Archive: https://bnl.public.lu/en/offres-numeriques/webarchive.html
- National Library of Greece, Terms of Use and Policies: https://digitalcollections.nlg.gr/nlg-repo/dl/en/terms.html
- National Library of Greece, FAQ: https://digitalcollections.nlg.gr/nlg-repo/dl/en/faq.html

**Research limitations:** This review is limited to the public institutional terms and guidance cited above. It does not establish the status of every item, the current content of every collection record, the scope of any statutory exception for a particular training workflow, or rights in third-party/embedded materials.
