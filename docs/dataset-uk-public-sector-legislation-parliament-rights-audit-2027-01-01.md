# UK public-sector, legislation and parliamentary text rights audit — 2027-01-01

## Scope and method

This is a rights-screening record for possible English-language pretraining text, not legal advice or a final approval. The review distinguishes the licence framework from the exact content made available under it. A website's public accessibility or the general prevalence of OGL/OPL does not clear every embedded or third-party work. No source files, corpus data or individual records were downloaded, sampled or processed.

## 103. UK Crown and public-sector information under the Open Government Licence (OGL) v3.0

**Preliminary disposition: CONDITIONAL — high-priority candidate class, but only for material expressly offered under OGL v3.0 or another individually verified compatible licence.**

The National Archives' OGL v3.0 grants worldwide, royalty-free, perpetual, non-exclusive rights to copy, distribute, adapt and exploit licensed information commercially and non-commercially. It requires source acknowledgement, including any provider-specific attribution statement and, where possible, a link to the licence. The OGL's scope is limited to information the provider has authority to license; the presence of an OGL notice on a page or dataset does not license third-party rights that the provider cannot grant.

The National Archives' guidance describes OGL as the default for most Crown copyright and Crown database-right material, but also documents exceptions and alternative licensing arrangements. Non-Crown public-sector bodies may use other terms, including non-commercial licences. Personal data is not licensable under OGL. Therefore, a blanket crawl of GOV.UK or all public-sector sites is not cleared.

**Candidate boundary:** individually identified English-language text documents whose exact page or download carries OGL v3.0, or for which Crown ownership and the applicable OGL grant are otherwise explicitly evidenced. Record provider, canonical URL, exact item/version, publication and update dates, attribution wording, licence URL, third-party notices, retrieval timestamp and content hash. Exclude personal data, third-party material, non-OGL items, logos/trademarks, images/media and any material subject to bespoke or non-commercial terms. Preserve provider attribution in a machine-readable provenance manifest and review how attribution obligations can be met in any product/checkpoint distribution.

**Open blockers:** legal review must determine how the OGL's adaptation and attribution terms apply to tokenisation, corpus transformation, model training and distribution of trained weights/checkpoints. Confirm that the exact source content is actually offered under OGL and that no third-party or personal data is embedded. Do not treat Crown status alone as a licence: identify the relevant OGL or other grant for each item.

Official sources:
- The National Archives, [Open Government Licence v3.0](https://www.nationalarchives.gov.uk/doc/open-government-licence/version/3/)
- The National Archives, [Exceptions to OGL](https://www.nationalarchives.gov.uk/information-management/re-using-public-sector-information/uk-government-licensing-framework/open-government-licence/exceptions-to-ogl/)
- The National Archives, [Open Government Licence guidance](https://www.nationalarchives.gov.uk/information-management/re-using-public-sector-information/uk-government-licensing-framework/open-government-licence/)
- The National Archives, [Crown copyright](https://www.nationalarchives.gov.uk/information-management/re-using-public-sector-information/uk-government-licensing-framework/crown-copyright/)

## 104. Legislation.gov.uk and its legislative data

**Preliminary disposition: CONDITIONAL — strong candidate for carefully bounded statutory text, subject to source-lineage and attribution controls.**

The legislation.gov.uk reuse documentation states that its content and associated GitHub data are available under OGL v3.0, permitting commercial reuse and adaptation with required attribution. However, it identifies dual-licensed content originating from EUR-Lex and content contributed by Westlaw UK. EUR-Lex-derived material is subject to both the EU reuse policy and OGL v3.0; the required attribution must acknowledge both Crown and EU copyright and avoid implying official endorsement. The documentation identifies Westlaw-contributed historical versions and supplies a distinct attribution requirement. Its XML metadata identifies Westlaw contributions with publisher value `Westlaw` (the XHTML page uses a corresponding metadata field).

**Candidate boundary:** exact legislative text and official explanatory or editorial content only where the relevant item is covered by the stated reuse policy and any additional licence is recorded. Store the legislation identifier, jurisdiction, document type, version/as-at date, enactment and amendment provenance, source URL, publisher/origin metadata, licence(s), attribution strings and content hash. Keep EUR-Lex-origin content in a distinct lineage class with both licence records. Keep Westlaw-origin records explicitly tagged and carry the additional Westlaw attribution. Exclude logos, trademarks, personal data, third-party attachments and any content with unresolved rights.

**Important quality controls:** legislation is versioned and amended. Do not collapse original, revised, prospective, repealed and point-in-time versions into a single unlabelled text. Preserve section-level identifiers and temporal status so the model's training material cannot silently conflate historical and current law. Statutory text is a specialised domain corpus, not a substitute for broad conversational language.

**Open blockers:** legal review of OGL/EU dual-licence conditions for training and model distribution; implement metadata parsing for EUR-Lex and Westlaw provenance; verify attribution feasibility; decide whether historical and current versions should be separately represented or excluded from the general-purpose baseline. No records are approved for acquisition yet.

Official sources:
- Legislation.gov.uk, [Licensing and copyright: re-using data](https://legislation.github.io/data-documentation/reuse-licence.html)
- The National Archives, [OGL v3.0](https://www.nationalarchives.gov.uk/doc/open-government-licence/version/3/)

## 105. UK Parliament material under the Open Parliament Licence (OPL) v3.0

**Preliminary disposition: CONDITIONAL — candidate for exact Parliamentary text, with personal-data and third-party exclusions.**

The UK Parliament's OPL v3.0 grants worldwide, royalty-free, perpetual, non-exclusive rights to copy, distribute, adapt and exploit covered information commercially and non-commercially. It requires the attribution statement: `Contains Parliamentary information licensed under the Open Parliament Licence v3.0.` The licence excludes personal data, third-party rights Parliament cannot license, the Royal Arms and Crowned Portcullis, and material subject to other intellectual-property rights. It prohibits implying official status or endorsement.

Parliament's separate copyright page expressly excludes the Crowned Portcullis, objects in the Heritage Collections, Parliamentary Archives, parliamentary photographic images, and live/archive video or audio broadcasts from OPL. These exclusions matter for any mixed-media page or transcript source.

**Candidate boundary:** only exact Parliamentary text demonstrably offered under OPL v3.0, such as eligible official written material. Apply strict personal-data minimisation and third-party rights screening. Do not infer that Commons Library/Lords Library research briefings, member-submitted documents, petitions, external evidence, images or embedded media are all covered merely because they appear on a Parliament domain; inspect the specific item's notice and ownership. Audio, video, photographs, archive and heritage material are excluded from this candidate class.

**Open blockers:** item-level review of Hansard and written committee/Parliamentary records is still needed and must be reconciled with the separate Hansard audit. Determine whether the OPL's attribution and non-endorsement conditions can be met in model/checkpoint distribution and outputs. Assess personal data in member, witness and public-submission material before any acquisition.

Official sources:
- UK Parliament, [Open Parliament Licence v3.0](https://www.parliament.uk/site-information/copyright-parliament/open-parliament-licence/)
- UK Parliament, [Parliamentary copyright and exclusions](https://www.parliament.uk/site-information/copyright-parliament/)

## Cross-source implementation gates

1. Keep OGL, OPL, EU reuse policy and any item-specific licence as separate, versioned rights records; do not reduce them to a generic "government open" label.
2. Preserve source-specific attribution text and licence links in structured manifests, including the additional EUR-Lex and Westlaw lineage requirements.
3. Exclude personal data and third-party content unless a separate documented rights basis and privacy review permits the exact item.
4. Maintain immutable source versions and content hashes. For legislation, preserve temporal/legal status and amendment lineage.
5. Obtain legal review of training transformations, model/checkpoint distribution and attribution obligations before acquisition or training.
6. Do not place material into train, validation, dev or final held-out splits until rights, provenance, quality and leakage controls are independently cleared.

## Decision summary

| Source | Screening result | Principal conditions |
|---|---|---|
| UK public-sector OGL material | CONDITIONAL | Exact item must be offered under OGL/compatible licence; attribution; exclude personal data, third-party and bespoke/non-commercial content. |
| Legislation.gov.uk | CONDITIONAL | OGL v3.0 plus separate EUR-Lex dual-licence or Westlaw provenance/attribution handling where applicable; preserve version status. |
| UK Parliament OPL material | CONDITIONAL | Exact OPL coverage, attribution, personal-data and third-party exclusions; no archive, photo, audio or video material. |

**No source is approved for acquisition or training by this audit. No content was downloaded, copied, sampled, processed or assigned to a split.**
