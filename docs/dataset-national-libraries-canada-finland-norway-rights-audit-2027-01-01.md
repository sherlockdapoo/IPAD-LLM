# National-library rights audit: Canada, Finland and Norway (2027-01-01)

This is a preliminary source-rights and terms audit for IPAD LLM's dataset discovery phase. It is not legal advice and does not itself authorise acquisition, scraping, extraction, copying, training, retention, model release or redistribution. A source is only a candidate after the exact item, creator, rights statement, licence version, access route, database rights, third-party content, privacy and intended model-artefact lifecycle have been checked. No source below has been approved for a dataset split.

## 154. Library and Archives Canada (LAC)

### Source and rights observations
- LAC's general website terms distinguish material produced or compiled by LAC from third-party material. Website content may be subject to copyright, trademark and other restrictions; some content is licensed from third parties. The page warns that even an image whose copyright has expired in Canada may remain protected in another country.
- The general Government of Canada materials terms state that, unless otherwise specified, reproduction for non-commercial or cost-recovery purposes is permitted subject to accuracy, no revision/translation, attribution and source-URL conditions. Commercial reproduction of all or part of those materials for commercial redistribution requires prior written permission from the copyright administrator, unless otherwise specified.
- Access-to-information release packages follow the Government of Canada materials terms and may contain third-party content requiring further permission.
- LAC's collection-platform terms explicitly warn that records may include third-party-generated information, including Co-Lab transcriptions, tags, translations and descriptions, and user-created Public Research Lists. LAC does not review all third-party contributions and marks such content where possible. These contributions must not be silently treated as LAC-authored or LAC-cleared.
- The public terms describe access to collection records, not a blanket licence for bulk automated extraction, commercial LLM training, training-copy retention, checkpoint/model weights, or distribution of trained artefacts. Collection access, public display, and permission to reproduce are separate questions.
- The terms page links separate restrictions on viewing and copying material. Those item-level and collection-specific restrictions must be checked before any future use. Privacy, donor restrictions, archival access conditions, Crown copyright, third-party rights, official symbols and territorial copyright differences remain relevant.

### Disposition
- **CONDITIONAL:** exact LAC-authored Government of Canada materials only where the relevant item is expressly covered by a compatible licence or written permission that covers commercial machine-learning training and the full model-artefact lifecycle. The general commercial-reproduction permission requirement means that an item cannot be cleared merely because it is publicly accessible.
- **HOLD:** LAC collection objects, digitised books, archival records, ATI packages, OCR/transcriptions, crowdsourced annotations and bulk collection extraction pending exact item-level rights and express compatible permissions. Separate clearance is required for third-party material.
- **EXCLUDE:** Government of Canada official symbols and any material whose terms, donor conditions, privacy status or third-party rights prohibit the intended use.

### Sources reviewed
- Library and Archives Canada, *Terms and conditions*, especially “Ownership and use of content provided on this site”, “Use of Government of Canada materials” and “Accessing LAC collections online” (official Canada.ca page; accessed 2027-01-01).
- Copyright Act (Canada), current Justice Laws consolidation, reviewed as legal background only; no broad training permission inferred from collection-maintenance provisions.
- Canadian Federation of Library Associations, *AI Copyright Guidance 2026*, used as sector context: its discussion emphasises reviewing resource licences and donor contracts for TDM/AI-specific clauses. This is not an LAC licence and does not replace legal advice.

## 155. National Library of Finland

### Source and rights observations
- The National Library's Open Data page states that the Fennica National Bibliography database is available under CC0, permitting use for any purpose. It describes machine-readable access (including JSON-LD, Turtle and RDF/XML), SPARQL and Linked Data Fragments, and full RDF and MARC downloads.
- That CC0 statement is specifically about the Fennica National Bibliography database. It must not be extended to the underlying books, articles, digitised images, OCR/full text, or other collection objects linked from catalogue records.
- The Library's rules, confirmed by its Director on 3 December 2024, state that digitised material still protected by copyright can be consulted only on legal-deposit workstations and that no digital copies may be made of it. Electronic legal-deposit material is similarly restricted to designated workstations, with no digital copies.
- The same rules say private archive material is governed by each archive's assignment agreement. Licensed electronic material is governed by its own terms; commercial use is forbidden, systematic distribution, modification and software harvesting are forbidden. National Collection and historical/archive material is subject to reading-room and research-purpose conditions.
- The Library's publication of AI principles or its use of AI in its own services is not permission for third parties to train on its collection content.

### Disposition
- **CONDITIONAL:** Fennica National Bibliography metadata/database only, pinned to the exact dataset version and CC0 notice, after confirming that the exported fields do not incorporate uncleared third-party expressive content or personal data. Retain source URL, retrieval date, version/snapshot, field scope and CC0 evidence.
- **HOLD:** linked digitised works, OCR/full text, images, electronic legal-deposit material, private-archive material and licensed electronic resources unless separate written permission expressly permits commercial TDM/LLM training, retention and model-artefact distribution.
- **EXCLUDE:** licensed electronic material whose terms forbid commercial use, software harvesting or systematic distribution; do not use workstation-only access as a route to bulk extraction.

### Sources reviewed
- National Library of Finland, *Open Data* (Fennica CC0 description and access formats; official page; accessed 2027-01-01).
- National Library of Finland, *Rules of the National Library of Finland* (confirmed 3 December 2024; official page; accessed 2027-01-01).
- National Library of Finland, *Principles of AI use at the National Library of Finland* (reviewed to distinguish institutional AI use from third-party reuse permission; accessed 2027-01-01).

## 156. National Library of Norway (Nasjonalbiblioteket)

### Source and rights observations
- The National Library's digitisation description explains that its collection spans books, newspapers, photographs, sound, film, manuscripts, magazines, parliamentary reports and born-digital deposits. It uses OCR and post-processing to make text searchable. The Library says material not protected by copyright is available online, while copyright-protected material is made available under agreements with rights organisations, often with Norwegian-IP restrictions; the entire digital collection, including protected material, is available for research/documentation on the Library's premises.
- The Library's digital-access page also describes geographic, researcher and purpose restrictions for many works. Being searchable, viewable in Norway, available on-site, or legally deposited does not itself confer commercial reuse or bulk-training rights.
- A significant, narrowly scoped exception exists: the Norwegian government entered an agreement in December 2025 through the National Library and Kopinor, on behalf of the Norwegian Media Businesses' Association, for use of copyright-protected Norwegian press material to train, develop, maintain and publicly release Norwegian-language models. The National Library's AI-lab describes the coverage as press publications published in Norway up to one year before the model's publication date.
- The published agreement summary excludes specified opted-out publications/articles, illustrations, photographs, audio, moving images and other visual material, and specialised press publications, magazines and weekly press. The agreement is not a general grant over the National Library's whole collection.
- Models trained under that programme must be released under the NB-License, an Apache-2.0 adaptation with additional use-based restrictions. The Library's licence summary prohibits intentional recreation of protected training material or personal data, and restricts using the model or outputs primarily to replace access services for the licensed press publications without a separate agreement. The Library explicitly states that the additional restrictions mean NB-License is not OSI open source.
- The separate Bookshelf/Bokhylla agreement permits online reading of Norwegian books published through 2005 for users with Norwegian IP addresses; it does not permit downloading or printing unless separately allowed. It is distinct from the press-training agreement.

### Disposition
- **HOLD:** all National Library of Norway collection content by default, including digitised books, newspapers, OCR, web archives, images, sound and video, unless the exact item is public domain or a written licence expressly covers this project's intended use.
- **CONDITIONAL, but not currently cleared for this project:** the exact press corpus covered by the 2025 agreement may be a legally authorised training source for the National Library's programme and its NB-License-governed models. That agreement does not establish that IPAD LLM or another external developer can access or use the corpus. Do not assume transferability, sublicense rights or compatibility with IPAD LLM's Apache-2.0 model distribution. Any participation would require direct written confirmation of eligibility, corpus access, all rights and obligations, permitted retention, output/model release terms and compatibility before acquisition.
- **HOLD:** Bokhylla material and any content available only through Norwegian IP access, on-site research access or other restricted channels; access terms do not establish training permission.
- **EXCLUDE:** visual/audio material and other categories expressly outside the press-training agreement, unless independently cleared under a separate licence.

### Sources reviewed
- National Library of Norway, *Digitizing at the National Library* and *Access to the National Library's digital library* (official access and collection descriptions; accessed 2027-01-01).
- National Library of Norway AI-lab, *License* (NB-License summary; page identifies the June 2026 licence and December 2025 agreement; accessed 2027-01-01).
- Kopinor, *Agreements with the National Library of Norway* and linked agreement summary (rights-holder organisation's description of the press-training and Bookshelf agreements; accessed 2027-01-01).

## Cross-source decision record
- Public access, catalogue discoverability, OCR availability, legal deposit, institutional AI use, or research/private-study access is not equivalent to permission for commercial model training.
- CC0 metadata clearance is limited to the expressly identified metadata/database layer; it does not clear the linked underlying works.
- A narrow collective or institutional training agreement is not presumed transferable to external developers. Its corpus scope, exclusions, permitted model release, output restrictions and licensing obligations must be checked independently.
- No LAC, Finnish National Library or Norwegian National Library content, metadata export, OCR, scan, digital object, catalogue export or full text was downloaded or processed for this audit. No source was approved or assigned to train, validation, dev or final held-out splits. No permission was requested, licence accepted, contract made or fee paid. This desk review does not change the approved model, tokenizer, application, training configuration, evaluation materials or infrastructure.


## Governance and traceability correction — 2027-01-02

**Current disposition: HOLD — NOT APPROVED FOR ACQUISITION OR TRAINING for all source classes in sections 154–156.** The audit names official pages and policies but provides no direct URL to the primary institutional evidence. Those descriptions are retained as historical screening notes only; the former CONDITIONAL / HOLD / EXCLUDE labels are not treated as verified rights conclusions. In particular, Fennica CC0 metadata must not be extended to underlying works, and LAC or Norwegian/Finland collection access must not be treated as a reuse grant. Reinstatement requires direct official URLs, exact licence/policy references, dates and item-level scope. No additional access, copying or provider contact is authorised.
