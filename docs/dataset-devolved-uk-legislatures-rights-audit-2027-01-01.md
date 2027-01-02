# UK devolved legislatures: Scottish Parliament, Senedd and Northern Ireland Assembly rights audit

**Date:** 2027-01-01  
**Phase:** 3 — dataset rights and provenance discovery  
**Scope:** Published parliamentary text and records from the Scottish Parliament, Senedd Cymru and Northern Ireland Assembly. This is a preliminary source-screening record, not legal advice or final legal clearance.

## Executive disposition

| Source | Preliminary disposition | Principal reason |
|---|---|---|
| Scottish Parliament / Scottish Parliamentary Corporate Body (SPCB) | **CONDITIONAL** | The Scottish Parliament Copyright Licence expressly permits commercial reuse and adaptation of covered information, subject to attribution, non-endorsement and exclusions. Exact document coverage and third-party content still require checks. |
| Senedd Commission websites and publications | **EXCLUDE under the current commercial-training policy** | The Commission's terms prohibit use of its copyright material for commercial purposes or financial gain. Third-party material is separately protected. |
| Northern Ireland Assembly | **HOLD; exclude unless express compatible permission is obtained** | Parliamentary copyright is reserved. Reproduction outside the specified statutory purposes requires Commission assent; the published rules do not grant a general commercial reuse or LLM-training licence. |

No source is approved for acquisition or training.

## 106. Scottish Parliament and SPCB published text

**Official rights evidence.** The Scottish Parliament's copyright page describes a worldwide, royalty-free, perpetual, non-exclusive licence for information expressly made available under the Scottish Parliament Copyright Licence. It permits copying, publishing, distributing, transmitting, adapting and commercial exploitation, and requires the attribution statement: “Contains information licensed under the Scottish Parliament Copyright Licence”. The licence is stated to be aligned with OGL v3.0.

**Disposition: CONDITIONAL.** This is a materially stronger commercial-reuse basis than a simple public-access notice. It is not blanket clearance for every item hosted on the parliamentary website. Before any future acquisition, record the exact source URL, document identifier, publication date/version, rights statement, retrieval date and content hash. Confirm that the specific item is SPCB-owned and expressly within the licence.

**Exclusions and operational controls:**
- Exclude personal data and any third-party rights the SPCB is not authorised to license.
- Exclude the SPCB corporate identity, badges, logos and other marks unless separately authorised.
- Treat images, video and other downloadable media as separately controlled; do not infer that the general text licence clears them.
- Preserve the required attribution and avoid any representation that the SPCB endorses the model, project or generated output.
- The licence also prohibits use of the material in connection with party-political purposes or advertising endorsement. Obtain legal review of how these restrictions apply to model training, model outputs and downstream distribution before approval.
- For Official Reports, committee reports, research briefings, questions, answers and other parliamentary records, inspect embedded submissions, quoted works, attachments and other third-party contributions individually.

The Parliament's document catalogue identifies Official Reports, committee reports, minutes, bills and related parliamentary records as published document classes. The existence of these records is a discovery lead, not independent evidence that every item is licensed.

## 107. Senedd Cymru / Welsh Parliament

**Official rights evidence.** The Senedd Commission's copyright terms say that Commission-owned material may generally be reproduced without charge, with source and copyright status acknowledged. The same terms explicitly distinguish third-party material submitted for Senedd business and state that the Commission's permission does not extend to those rights. The terms require accurate, non-misleading reproduction and prohibit use of Commission material for satirical purposes or for advertising, promotion, commercial sponsorship, or other publicity for commercial purposes or financial gain.

**Disposition: EXCLUDE under the current commercial-training policy.** The express commercial-purpose restriction is incompatible with the project's current requirement to screen for commercial-training-compatible rights. Do not treat free reproduction, public access, or the Commission's copyright ownership as permission for commercial LLM training. Reconsider only if the Commission provides a written grant that clearly covers automated acquisition, machine-learning/LLM training, the intended commercial status, transformations, and relevant model/checkpoint distribution.

**Exclusions and operational controls:**
- Exclude third-party submissions, evidence, attachments, quotations and other content unless the underlying rights holder grants compatible permission.
- Exclude Senedd names, logos and other proprietary marks unless separately authorised.
- Do not ingest Senedd.tv audio/video clips under the website's limited download licence: the terms describe a terminable, non-transferable and non-assignable licence to download/store clips, and restrict adaptation beyond format/accessibility changes.
- Treat Welsh- and English-language material as separate language/provenance records; retain original language, document version and source metadata if the rights position is ever reconsidered.
- The terms were last updated 1 December 2025 according to the page reviewed; re-check the live terms before any future rights decision.

## 108. Northern Ireland Assembly

**Official rights evidence.** The Assembly's copyright guidelines state that work made by or under its direction or control is subject to Parliamentary copyright owned by the Northern Ireland Assembly Commission, unless otherwise indicated. For “other published material”, Parliamentary copyrights are reserved. Reproduction without formal permission is described only for purposes set out in Chapter III of the Copyright, Designs and Patents Act 1988, provided the material is accurate and not misleading and the source/copyright status is acknowledged. Any other proposed reproduction requires the assent of the Commission's Communications Office.

**Disposition: HOLD; exclude from acquisition and commercial training unless express compatible permission is obtained.** The published guideline is not a general open licence and does not establish permission for bulk collection, commercial LLM training, or model/checkpoint distribution. A statutory exception should not be treated as a substitute for a clear commercial training licence.

**Exclusions and operational controls:**
- The Assembly Official Report (Hansard) is described as the authoritative, substantially verbatim record of plenary proceedings and certain committee meetings. That establishes its documentary role, not a separate training licence.
- Committee evidence, deposited papers, research publications and other material submitted by third parties require independent rights review.
- Photographic-image reuse is expressly limited to non-commercial use and is excluded from this project's commercial-training candidate pool.
- Live and archived Assembly/committee broadcast audio and video may not be directly linked, reproduced, copied or downloaded without formal agreement from the Commission's Communications Office. Exclude these media.
- Other Assembly-produced audio/video is also described as non-commercial reuse only, with attribution and other restrictions; exclude.
- Any future permission request would need to specify the exact corpus, acquisition method, commercial/non-commercial purpose, training transformations, retention, attribution and intended model/checkpoint distribution. No request has been made.

## Cross-source dataset engineering gates

If any source is reconsidered after legal review, preserve document-level provenance rather than relying on a domain-wide allowlist. At minimum, each record should retain:
- canonical source URL and stable document identifier;
- publisher/rights holder and authorship basis;
- exact licence/terms version and the item-level evidence URL;
- publication date, revision/version and retrieval timestamp;
- original language and document type;
- third-party-content and personal-data review outcome;
- required attribution text and any use restrictions;
- content hash and acquisition manifest identifier.

Do not merge parliamentary records into a training corpus until source-level rights are cleared and duplicate, privacy, quality, language and split-leakage checks are designed. Keep validation and final held-out benchmark material protected.

## Official sources reviewed

1. Scottish Parliament, [Copyright and Scottish Parliament Copyright Licence](https://www.parliament.scot/about/copyright) — licence permissions, attribution, exclusions and non-endorsement.
2. Scottish Parliament, [Documents](https://www.parliament.scot/documents) — published parliamentary document classes, including Official Reports and committee reports.
3. Senedd Commission, [Copyright](https://senedd.wales/commission/access-to-information/copyright/) — Commission copyright, third-party exclusions, commercial-purpose restrictions and Senedd.tv terms.
4. Northern Ireland Assembly, [Copyright Guidelines](https://www.niassembly.gov.uk/about-the-assembly/corporate-information/copyright-guidelines/) — Parliamentary copyright, statutory reproduction limits, assent requirement and media restrictions.
5. Northern Ireland Assembly, [How we make decisions / Publication Scheme](https://www.niassembly.gov.uk/about-the-assembly/corporate-information/publications/the-information-we-publish/publication-scheme/assembly-publication-scheme/how-we-make-decisions/) — Official Report and committee/publication record descriptions.

## Research boundary

This addendum records public rights research only. No parliamentary corpus, transcript, document, image, audio or video was downloaded, copied, sampled, processed, approved or assigned to a dataset split. No model, tokenizer, training configuration, application code or infrastructure was changed. No legal permission request was made.
