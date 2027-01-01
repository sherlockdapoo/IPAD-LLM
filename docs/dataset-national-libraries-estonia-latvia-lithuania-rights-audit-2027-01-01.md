# National-library rights audit: Estonia, Latvia and Lithuania

**Date:** 2027-01-01  
**Scope:** Sections 178–180 of the Phase 3 dataset-discovery review. Public institutional policies, dataset descriptions and statutory text only; no content acquisition.  
**Disposition vocabulary:** CONDITIONAL = potentially usable only within a precisely documented licence/rights scope; HOLD = no acquisition or training until clarification/permission; EXCLUDE = incompatible with the project's intended commercial-capable model and artefact lifecycle under the reviewed terms.

## Section 178 — National Library of Estonia (RaRa)

**Candidate classes**
- Estonian National Bibliography (ENB) and DIGAR descriptive metadata.
- DIGAR and Digitised Estonian Articles (DEA) full text, OCR and images.
- Digilab's public language corpus and source-specific items carrying public-domain, CC0, CC BY or CC BY-SA notices.
- Copyright-protected and partially protected periodicals, including DEA records labelled "Free access - restricted use" or "Restricted access".

**Evidence and rights analysis**
- RaRa's Digilab data-sharing principles say that ENB and DIGAR metadata are CC0; CC0/public-domain-marked materials can be copied, modified, distributed and used commercially. Attribution is encouraged, not required. [Digilab Data Sharing Principles](https://digilab.rara.ee/en/collaborations/data-sharing-principles-in-digilab/)
- The same principles distinguish copyright-protected works: use for research, including text and data mining, requires a signed contract. Partially protected DEA newspaper issues may be used only for private purposes or study/research unless the relevant copyright term has expired; restricted DEA full texts are available only on authorised workstations. [Digilab Data Sharing Principles](https://digilab.rara.ee/en/collaborations/data-sharing-principles-in-digilab/)
- The Digilab dataset catalogue says ENB metadata and DIGAR metadata are CC0, and DEA corpus metadata is CC0. It separately lists text licences including public domain/CC PDM, CC0, "no known copyright", CC BY and CC BY-SA. The text licence is therefore a per-record attribute, not a blanket corpus-wide grant. [Digilab Datasets](https://digilab.rara.ee/en/datasets/) · [Estonian National Bibliography dataset](https://digilab.rara.ee/en/datasets/estonian-national-bibliography/)
- The public corpus page describes a 526-million-token language corpus sourced from DIGAR books, newspapers, journals, standards and serials. It says metadata is CC0 while individual texts carry different licences, including CC BY-SA. The page's top-level "CC0 1.0" dataset label must not be interpreted as overriding the expressly stated item-level text licences. [Digilab Public Corpus](https://digilab.rara.ee/en/datasets/public-corpus/)
- The National Library of Estonia Act describes the Library's public functions, including digitisation and text/data mining, and makes certain digital items reusable under public-information rules where copyright or related rights belong to the Library by law or transaction. This is not a transfer of third-party rights in all collection items. [National Library of Estonia Act](https://www.riigiteataja.ee/en/tolge/pdf/504042019004)

**Disposition**
- ENB and DIGAR descriptive metadata explicitly CC0: **CONDITIONAL** metadata-only candidate; preserve stable identifiers, schema/version, provenance and privacy checks. Confirm the exact export fields and any embedded third-party elements.
- DIGAR/DEA text or images explicitly CC0 or public domain: **CONDITIONAL** item-level candidate after checking the exact record, edition, source-work term, territorial scope, personal data and third-party material.
- Explicit CC BY texts: **CONDITIONAL** with licence version, attribution, modification notice and source provenance retained.
- Explicit CC BY-SA texts: **HOLD** pending legal review of ShareAlike obligations and their interaction with training, model weights, checkpoints and downstream distribution; do not presume that the licence is automatically compatible or incompatible.
- "No known copyright" labels: **HOLD** until the rights basis is verified; absence of known rights information is not equivalent to a public-domain declaration.
- Copyright-protected works requiring a Digilab contract, partially protected newspapers, and restricted-access texts: **HOLD** pending an executed agreement and an item-specific grant expressly covering commercial model training and the intended model/checkpoint lifecycle. No agreement is requested or accepted in this audit.

## Section 179 — National Library of Latvia (NLL)

**Candidate classes**
- NLL open-access datasets intended for data mining and text mining.
- Digital collection objects, digitised publications, periodicals, books and web-archive text corpora.
- Copyright-protected collection data supplied through research agreements.
- Bibliographic metadata and other separately licensed structured data.

**Evidence and rights analysis**
- NLL rules distinguish open-access datasets intended for data mining/text mining, which are publicly accessible online, from datasets containing copyright-protected digital objects. The latter are available on the Library's internal network or research platforms that provide analysis results without full-text access. Individual agreements may provide additional access for research. [NLL Rules, section 6.2](https://lnb.gov.lv/en/rules/)
- The same rules say copyright in digital-collection works remains with the authors or successors; users must respect those rights, include a reference to the NLL collection and original holder when reproducing objects, and contact the original holder before commercial use. Download availability is limited to non-copyrighted objects or objects whose rightsholders have authorised public availability and reproduction. [NLL Rules, section 6.2](https://lnb.gov.lv/en/rules/)
- NLL's Digital Humanities Research page offers bibliographic datasets, text corpora from periodicals/books/web archive and image datasets. It says datasets are prepared free of charge, but a signed agreement is required to use copyrighted data. Free preparation is not a commercial-training licence. [NLL Digital Humanities Research](https://lnb.gov.lv/en/digital-humanities-research/)
- NLL digitisation guidance says digital copies may be used in accordance with Latvian law; digitisation on demand is a paid service. It does not state a blanket transfer of copyright or blanket commercial model-training permission. [NLL Digitisation](https://lnb.gov.lv/en/digitisation/)
- Latvia's Copyright Law section 21² provides a general text-and-data-mining provision for lawfully accessible works, subject to rightsholder reservation/opt-out communicated appropriately, including machine-readable form for online works. A separate research TDM provision applies to qualifying research organisations and cultural-heritage institutions, with specified security and retention safeguards. The statutory exception must be analysed for the actual actor, purpose, lawful access, opt-out status and workflow; it is not a blanket institutional licence or automatic permission to distribute source copies or trained model artefacts. [Latvian Copyright Law, sections 21¹ and 21²](https://likumi.lv/ta/en/en/id/5138)

**Disposition**
- Exact NLL open-access datasets with documented rights and no contrary item-level restrictions: **CONDITIONAL**; obtain the dataset's own licence, version, provenance and permitted-use statement before acquisition. Public accessibility alone is insufficient.
- Bibliographic metadata: **HOLD** pending a clear licence/database-rights statement for the exact fields and export; do not infer CC0 from availability.
- Copyright-protected full text, images and web-archive material: **HOLD** pending item-level rights and a compatible written agreement/permission. NLL's research agreement route is not presumed to authorise commercial use.
- Items expressly marked non-commercial, private-study-only, restricted-access or otherwise incompatible: **EXCLUDE** unless replaced by a new compatible rightsholder grant.
- Latvian statutory TDM: record as a separate legal-review pathway, not as an approved dataset source. No reliance on the research-institution exception is assumed for this project; no legal conclusion is made about the project's eligibility under the general exception or any rightsholder opt-out.

## Section 180 — Martynas Mažvydas National Library of Lithuania (LNB)

**Candidate classes**
- Digitised collection documents and reproductions.
- National Library virtual-exhibition text and media.
- Bibliographic/catalogue metadata and library-authored explanatory text.
- Subscribed electronic resources and e-books delivered through licensed portals.

**Evidence and rights analysis**
- The Library's 2026 Rules for Use permit users to reproduce documents or fragments for personal, non-commercial purposes in compliance with Lithuanian copyright law. They require users to follow copyright law when using information resources; access to subscribed databases and other digital resources is governed by each provider's licence. [LNB Rules for Use, 2026](https://www.lnb.lt/media/public/english/pdf/rules_for_the_use_of_national_library_of_lithuania_2026.pdf)
- The Library's virtual-exhibition terms prohibit using information obtained through those exhibitions on other websites or in mass media without Library permission, and require source acknowledgement if permission is granted. This is not a general open-content licence. [LNB Virtual Exhibitions — About](https://parodos.lnb.lt/en/about)
- The Library's FAQ describes e-books as being read through a portal reader with technical measures intended to prevent unauthorised copying or distribution. Subscription access and technical viewing access do not create a corpus-training or redistribution right. [LNB FAQ](https://www.lnb.lt/en/frequently-asked-questions)
- The Library's public pages distinguish open reading-room access from closed collections requiring registered-reader access. This access model does not grant bulk reproduction or commercial training rights. [Ordering and Collecting Orders](https://www.lnb.lt/en/services/for-visitor/ordering-and-collecting-orders)

**Disposition**
- Digitised collection documents and reproductions without an explicit compatible item-level licence: **HOLD** pending copyright-holder, donor/contract, privacy and reproduction-rights checks and a written grant for commercial training and model/checkpoint distribution.
- Personal/non-commercial copies and reading-room photography: **EXCLUDE** from this project's commercial-capable training corpus under the reviewed user rules unless separate compatible permission is obtained.
- Virtual-exhibition content: **HOLD** pending express Library permission and confirmation of underlying third-party rights; the published terms do not grant reuse by default.
- Subscribed e-books, licensed databases and portal-protected resources: **EXCLUDE** absent a specific supplier and rightsholder grant covering the proposed use.
- Catalogue metadata or exact LNB-authored explanatory material: **HOLD** until a clear open licence, database-rights position and exact scope are documented. No general CC0 or commercial-training grant was established in the reviewed sources.

## Cross-library conclusions and acquisition gates

1. Estonia provides the clearest conditional metadata route: ENB/DIGAR metadata is expressly CC0. Full-text rights remain item-specific, with CC0/public-domain, CC BY, CC BY-SA, "no known copyright" and restricted/protected categories kept distinct.
2. Latvia exposes open text/data-mining datasets and a research-agreement route, but collection copyright remains with rightsholders and commercial use requires separate rights review. Statutory TDM provisions are not a substitute for an item-level provenance and opt-out assessment.
3. Lithuania's reviewed user and exhibition terms do not establish a general open commercial-training corpus. Personal/non-commercial copying, public reading-room access and subscription access are not model-training licences.
4. For any future candidate, retain an immutable source snapshot, exact item/field inventory, source URL and access date, rights-holder/provenance record, licence text/version, attribution obligations, ShareAlike obligations, opt-outs, third-party exclusions, privacy review, deduplication and split-isolation plan.
5. Do not scrape, bulk-download, sample, process or train on any of these collections under this audit. Obtain legal review and all necessary written permissions before acquisition.

**Overall result:** Estonia ENB/DIGAR metadata = CONDITIONAL (CC0); Estonia full text = item-level CONDITIONAL/HOLD according to its exact licence; Latvia open data = HOLD pending exact dataset licence and rights, protected content requires agreement; Lithuania collection/exhibition/subscription material = HOLD/EXCLUDE according to the exact terms. No source is approved for acquisition or training. This is preliminary desk research, not legal advice.

## Official source register

- National Library of Estonia, Digilab Data Sharing Principles: https://digilab.rara.ee/en/collaborations/data-sharing-principles-in-digilab/
- National Library of Estonia, Digilab Datasets: https://digilab.rara.ee/en/datasets/
- National Library of Estonia, Estonian National Bibliography: https://digilab.rara.ee/en/datasets/estonian-national-bibliography/
- National Library of Estonia, Public Corpus: https://digilab.rara.ee/en/datasets/public-corpus/
- National Library of Estonia Act: https://www.riigiteataja.ee/en/tolge/pdf/504042019004
- National Library of Latvia, Rules: https://lnb.gov.lv/en/rules/
- National Library of Latvia, Digital Humanities Research: https://lnb.gov.lv/en/digital-humanities-research/
- National Library of Latvia, Digitisation: https://lnb.gov.lv/en/digitisation/
- Republic of Latvia, Copyright Law: https://likumi.lv/ta/en/en/id/5138
- Martynas Mažvydas National Library of Lithuania, Rules for Use (2026): https://www.lnb.lt/media/public/english/pdf/rules_for_the_use_of_national_library_of_lithuania_2026.pdf
- Martynas Mažvydas National Library of Lithuania, Virtual Exhibitions: https://parodos.lnb.lt/en/about
- Martynas Mažvydas National Library of Lithuania, FAQ: https://www.lnb.lt/en/frequently-asked-questions
- Martynas Mažvydas National Library of Lithuania, Ordering and Collecting Orders: https://www.lnb.lt/en/services/for-visitor/ordering-and-collecting-orders

**Research limitations:** This review is limited to the public institutional policies, dataset descriptions and statutory text cited above. It does not establish the status of every item, the rights in every underlying work or database, the applicability of statutory TDM exceptions to a particular training workflow, or rights in third-party/embedded materials.
