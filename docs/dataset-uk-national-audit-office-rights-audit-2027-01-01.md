# UK National Audit Office (NAO) publications — rights, provenance and corpus-suitability audit (2027-01-01)

## Scope

This audit examines whether publicly available National Audit Office publications can be treated as a reusable long-form text source. It distinguishes NAO-owned copyright from Crown copyright material and item-specific third-party content. It does not assume all reports share the same licence.

## Rights findings: a mixed-rights publication estate

The NAO's current [Copyright statement](https://www.nao.org.uk/about-us/copyright-statement/) says material featured on its site is generally subject to NAO copyright. NAO-owned material may be copied for the specified non-commercial purposes (research, private study or limited internal organisational review), subject to accurate reproduction, acknowledgement and non-misleading context. For any other use, including commercial use, the NAO requires express and direct permission. The same statement separately says Crown copyright material on the site may be reused under the Open Government Licence (OGL), excluding logos; Parliamentary copyright may require a Click-Use licence; and third-party material is not covered by NAO's permission.

The NAO's [Freedom of Information and copyright page](https://www.nao.org.uk/about-us/foi/) provides a broader default for publication-scheme material: unless otherwise stated, the NAO holds copyright, and material may be copied/reproduced without specific permission subject to accuracy, non-derogatory/non-misleading use and acknowledgement. It separately directs users to observe explicit copyright statements where publications contain Crown copyright. This general statement must be read alongside the more specific copyright statement and the notice printed in each publication. It is not a safe basis for assuming commercial AI-training rights.

The item-level notices demonstrate why publication-by-publication classification is mandatory:
- A recent report, [Investigation into the government's intervention in British Steel's Scunthorpe site](https://www.nao.org.uk/wp-content/uploads/2026/03/investigation-into-the-governments-intervention-in-british-steels-Scunthorpe-site.pdf), carries an explicit NAO copyright notice. It allows the specified non-commercial uses only and requires express permission for other/commercial use.
- An earlier [Main Supply Estimate 2021-22](https://www.nao.org.uk/wp-content/uploads/2021/05/Main-Supply-Estimate-2021-2022.Accessible.pdf) is expressly marked Crown copyright and licensed under OGL v3.0 except where otherwise stated, with separate permission required for identified third-party material.
- A further 2024 NAO Main Supply Estimate likewise carries a Crown copyright/OGL v3.0 notice. That does not convert the broader NAO report estate into OGL content.

OGL v3.0 is worldwide, royalty-free, perpetual and non-exclusive, and permits commercial and non-commercial reuse and adaptation of information expressly made available under it, subject to attribution and exclusions. OGL does not clear personal data, third-party rights or other excluded material. Therefore an item carrying an explicit OGL notice is a possible conditional candidate, but only for the licensed Crown-owned portions and after component-level screening.

## Publication scope and access

The NAO publishes reports, investigations, insights, departmental overviews, annual reports/accounts, data trackers and other material. The official FOI page points users to its Publication Scheme for proactively released information and explains that some archived-copy retrievals may incur charges. The current website exposes individual publication pages and downloadable report files (PDF and, for some publications, ePub or accessible formats). The reviewed official material does not establish a comprehensive bulk full-text export, complete machine-readable inventory, public bulk API, corpus size or stable snapshot mechanism.

A public report page or downloadable PDF establishes access to that item, not a licence for every component or a corpus-wide acquisition route. No inference should be made from search indexing or the presence of downloadable files that automated collection is authorised.

## Rights-aware screening rules

Any future OGL-based candidate must:
1. Retain the exact report-level copyright notice and OGL version; store the notice as evidence linked to the exact file/version.
2. Separate OGL Crown-copyright text from NAO-copyright, Parliamentary-copyright and third-party components.
3. Exclude NAO-owned content where only the non-commercial notice applies, unless a separate express written grant is obtained for the intended commercial/ML uses. No such request or grant is authorised or has been obtained.
4. Exclude third-party images, maps, photographs, charts, tables, quoted works and embedded datasets unless their own rights are independently established. Do not infer clearance from the surrounding report's OGL notice.
5. Exclude personal data and identifiable-person content unless a separate lawful basis and rights assessment supports the proposed processing; OGL itself does not license personal data.
6. Preserve publication title, report number/HC number, publication date, publisher/authoring body, file URL, retrieval timestamp, edition/revision, format and exact rights-notice text.
7. Keep PDF, accessible PDF, HTML, ePub and any extracted text as linked representations of one publication. Do not count them as separate independent training examples.
8. Check whether the report incorporates material produced by departments, contractors, consultants, Parliament, external organisations or interviewees; distinguish original NAO analysis from reproduced evidence.
9. Keep publication types separate (audit reports, investigations, insights, overviews, annual accounts, trackers and datasets). Assess tables, appendices, recommendations and structured data separately from narrative text.
10. Validate extraction quality, reading order, footnotes, tables, OCR, duplicate versions, repeated boilerplate and topical/temporal coverage before any future pilot.

## Screening decision

**HOLD — no NAO corpus approved.** The broad NAO-authored publication estate is not a general OGL corpus: the NAO's specific copyright notice restricts its own material to defined non-commercial purposes and requires express permission for other use. Individual documents explicitly marked Crown copyright/OGL v3.0 may be **CONDITIONAL item-level candidates**, but only for the licensed portions, with third-party and personal-data exclusions and exact notice preservation. Given the project has not obtained a separate commercial/ML grant, do not include ordinary NAO-copyright reports in a commercial-capable training corpus.

The item-level examples show both regimes exist. A bounded OGL-only document pilot could be considered only after the exact files, notices, components, provenance, intended ML workflow and downstream model distribution have been legally reviewed. The current review did not establish a comprehensive bulk route or inventory.

## Actions not taken

No NAO API, feed, publication catalogue export or FOI request was used; no NAO contact or permission request was made; no report/PDF/ePub/HTML or sample was downloaded; no account was created; no licence was accepted; no source was acquired, processed, approved or assigned to a split. No model, tokenizer, application, training or infrastructure changes were made.
