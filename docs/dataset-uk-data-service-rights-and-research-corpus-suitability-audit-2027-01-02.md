# UK Data Service rights and research-corpus suitability audit — 2027-01-02

## Scope and method

Documentation-only review of the UK Data Service's current website terms, data-use guidance, access-policy pages and in-house repository licensing framework. This evaluates the UK Data Service as a discovery/access intermediary for social-science and humanities research data. It does not treat the whole catalogue as one corpus or infer training rights from the Service's role as repository/access provider.

## Source profile

The UK Data Service describes itself as the UK's largest repository for quantitative and qualitative digital social-science and humanities research data. Its catalogue spans data collections with different data owners, access levels, formats, sensitivity and use conditions. Some records are numerical/tabular or microdata rather than natural-language documents; associated documentation and qualitative materials may contain prose but can have separate rights and privacy issues.

The Service distinguishes three access tiers:
- **Open:** no registration required; exact collection licence may be OGL, a Creative Commons licence or an exception.
- **Safeguarded:** registration and acceptance of an End User Licence (EUL) required; additional conditions or depositor permission may apply.
- **Controlled:** access through SecureLab or other secure research arrangements, with application, accreditation, training and data-owner approval.

The access level is agreed with the data owner; the Service explicitly says it does not own the data it provides access to.

## Rights and licensing findings

1. **Website content is not a blanket open corpus:** Unless stated otherwise, website material is copyright of the UK Data Service and may be used for personal research or educational purposes. Any other use, including commercial use or redistribution, requires permission. This is not a general commercial LLM-training grant.
2. **Guidance and training materials:** Some clearly identified guidance documents, templates, training and user-support materials use CC BY-NC-SA 4.0. The NonCommercial condition makes these incompatible with the project's current commercial-training-compatible source policy; exclude unless a separate compatible rights basis is established.
3. **Catalogue metadata:** The Service may publish and share collection metadata under its deposit agreements, but copyright in original material remains with rights holders and catalogue metadata has shared copyright between the Service and original rights holders due to its enhancements. Do not treat all metadata as CC0 or as a freely reusable commercial corpus. Each metadata field and source lineage needs review.
4. **Open data collections:** Open collections are made available under open licences. The Service says OGL is preferred for Crown-copyright collections and CC BY 4.0 where available for collections copyrighted by others, with exceptions. This makes exact open-collection records potentially eligible for candidate-level review, not automatic approval. Capture the specific collection's actual licence, owner, attribution, version and exclusions.
5. **Safeguarded data and EUL:** Safeguarded data require registration and EUL acceptance; some require depositor permission or special conditions. The Service's EUL guidance includes restrictions on sharing with unregistered users, commercial use without permission and confidentiality. Do not accept an EUL or treat an access entitlement as permission to reproduce, redistribute or train a model. Hold these collections unless the precise EUL and rights-holder grant expressly cover the intended processing and downstream model use.
6. **Commercial classification is not an automatic training permission:** The Service says commercial use is subject to licensing and administrative fees, and only safeguarded EUL datasets can be used for its commercial project classification; Special Licence, Secure Access and Safe Room datasets are not available for commercial use. This project classification is an access/use framework, not proof that an AI training and model-distribution workflow is licensed. Written, dataset-specific rights clearance would still be required.
7. **Special Licence and controlled data:** Special Licence, Secure Access and Safe Room datasets are unavailable for commercial use. Controlled datasets can include personal data and detailed sensitive information, and are only available through secure environments with accreditation and data-owner approval. Exclude from the model corpus under current scope.
8. **Privacy and disclosure risk:** The Service distinguishes open data (no residual disclosure risk) from safeguarded data (residual disclosure risk) and controlled data (personal data/high disclosure risk). The distinction is important even when data are de-identified. Do not ingest respondent-level data, qualitative interview transcripts or linked variables merely because a record is accessible; privacy, consent, disclosure and third-party rights require separate assessment.
9. **Citation and provenance:** Each collection has its own recommended citation and copyright/access information. Preserve study/series identifier, data owner, depositor, collection version/date, access classification, licence/EUL version, citation, source DOI/URL and all file-level rights. The Service requires acknowledgement/citation in research outputs based on its collections; exact collection instructions should be retained.
10. **No blanket text-mining or AI permission identified:** The reviewed public terms and guidance do not grant a general right to bulk-reuse catalogue descriptions, documentation or collection contents for commercial LLM training. Do not infer such permission from public access, no-login download, or a broad “open data” label without checking the exact licence and rights chain.

## Suitability for IPAD LLM

**CONDITIONAL discovery source, but low-priority for general text pretraining and strongly gated by item-level rights and privacy.**

- The repository is valuable for social-science data discovery and may expose some openly licensed reports, documentation or qualitative text. Most research collections are not ordinary prose corpora and may consist of tabular, survey, longitudinal, administrative or other structured data.
- A narrow candidate set could include independently authored, genuinely open-licensed narrative documentation or publications whose exact rights permit the intended training and downstream use. This must be established per item, not inferred from the repository.
- Website guidance carrying CC BY-NC-SA 4.0 is excluded under current policy. Generic website content is also excluded from acquisition absent permission for non-personal-educational reuse.
- Catalogue metadata is not a blanket CC0 resource: shared copyright and underlying rights-holder interests must be respected.
- Safeguarded, Special Licence, Secure Access, Safe Room and Controlled datasets are not corpus candidates under this audit. Their access arrangements, non-commercial restrictions, confidentiality and personal-data risks are incompatible with bulk model-corpus ingestion without a separate, explicit rights and governance process.
- No catalogue counts, English-prose inventory, full-text availability, corpus size, quality score, duplication rate or token count was established. No claim is made that the Service provides a large language corpus.

## Decision and gates

**CONDITIONAL — exact open collections only where the collection record provides an explicit OGL, CC BY 4.0 or other separately verified licence compatible with the intended use. HOLD generic website content, shared-rights catalogue metadata, safeguarded/EUL, Special Licence, Secure Access, Safe Room and Controlled materials. EXCLUDE clearly marked CC BY-NC-SA 4.0 training/guidance materials under current commercial-training policy.**

Before any future acquisition approval:

1. Identify exact study/series ID, data owner, depositor, collection version and every file intended for reuse.
2. Verify the Access tab and exact licence text/URI, including exceptions, third-party components, attribution and adaptation conditions.
3. Distinguish open licence from access permission; do not accept EULs, special agreements or depositor conditions without explicit user approval and separate legal review.
4. Confirm that the licence permits commercial-capable model training, retention of training copies, derived transformations, checkpoint/model distribution and intended downstream uses.
5. Exclude personal/respondent-level data, sensitive qualitative text, direct identifiers, residual-disclosure-risk data and materials with unclear consent or provenance.
6. Preserve the collection citation, owner/depositor, version, access level, licence snapshot, source URL, file hashes and any withdrawal/update information.
7. Assess whether narrative materials have meaningful value for the language corpus; keep numeric microdata separate from prose.
8. Obtain separate user approval before any catalogue query, API call, registration, EUL acceptance, download, acquisition, processing, transformation, tokenisation or split assignment.

## Actions not taken

No catalogue search, record query, API request, account creation, registration, EUL acceptance, depositor-permission request, download, sample, provider contact, licence acceptance, acquisition, processing, tokenisation, source approval or split assignment occurred. No personal or research data were accessed. No model, tokenizer, training, evaluation, application or infrastructure changes occurred.

## Official sources reviewed

- UK Data Service, [Terms and conditions](https://ukdataservice.ac.uk/terms-and-conditions/).
- UK Data Service, [How can I use data from the UK Data Service for my project?](https://ukdataservice.ac.uk/help/access-policy/how-can-i-use-your-data-for-my-project/).
- UK Data Service, [Types of data access](https://ukdataservice.ac.uk/help/access-policy/types-of-data-access/).
- UK Data Service, [Access levels and conditions](https://ukdataservice.ac.uk/find-data/access-conditions/).
- UK Data Service, [Open access](https://ukdataservice.ac.uk/find-data/access-conditions/open-access/).
- UK Data Service, [In-house curated repository: licensing and access framework](https://ukdataservice.ac.uk/help/deposit-data/deposit-in-the-inhouse-curated-data-repository/inhouse-curated-data-repository-licensing-and-access-framework/).
- UK Data Service, [How to download and order your data](https://ukdataservice.ac.uk/help/access-policy/how-to-download-and-order-your-data/) (workflow reference only; no account or download action taken).
