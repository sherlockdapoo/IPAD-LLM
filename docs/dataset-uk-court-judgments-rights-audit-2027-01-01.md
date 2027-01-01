# UK court judgments and legal-information corpus rights audit

**Date:** 2027-01-01  
**Phase:** 3 — dataset rights and provenance discovery  
**Scope:** The National Archives' Find Case Law service, UK Supreme Court website material, and the British and Irish Legal Information Institute (BAILII). This is a preliminary source-screening record, not legal advice or final legal clearance.

## Executive disposition

| Source | Preliminary disposition | Reason |
|---|---|---|
| Find Case Law (The National Archives) | **HOLD — apply for and obtain a specific computational-analysis licence before any bulk/ML use** | Open Justice Licence v2.0 expressly excludes computational analysis. The National Archives explicitly classifies machine-learning and LLM training as computational analysis and requires an additional licence. |
| UK Supreme Court website text | **CONDITIONAL for exact Crown-copyright material under OGL; HOLD for any dataset-scale training interpretation not expressly cleared** | The Court's terms allow Crown-copyright website material under OGL v3.0, but exclude third-party material, logos and video. The separate Open Supreme Court Licence must not be assumed to cover every judgment or all website content. |
| BAILII | **HOLD; do not bulk-download or scrape** | BAILII prohibits bulk downloading and automated abusive access, and cannot grant rights in judgment text owned by courts, government bodies, judges or publishers. |

No source is approved for acquisition or training.

## 109. Find Case Law — The National Archives

**Official rights evidence.** The Open Justice Licence (OJL) v2.0 permits copying, publishing, distributing, transmitting and commercial exploitation of licensed information, subject to attribution and conditions concerning current versions, personal-data restrictions, non-endorsement, court dignity and the proper administration of justice. The required attribution is: “Contains information licensed under the Open Justice - Licence v2.0.”

Crucially, OJL v2.0 expressly excludes computational analysis. The National Archives' current guidance defines this to include systematic automated processing of large numbers of judgments, text mining, NLP, bulk extraction, machine learning and AI/LLM training. A separate licence is required before carrying out those activities. The permission boundary is not equivalent to ordinary commercial reuse: a commercial product may incorporate judgments in some circumstances, while model training and large-scale programmatic analysis are specifically routed to the additional licensing process.

**Disposition: HOLD pending a granted licence specific to the intended computational use.** The National Archives says applications are free to submit, assessed individually, and licences are specific to the declared reuse. It describes Research and Development licences as typically one year and Transactional licences as typically up to five years for eligible non-high-risk commercial products or services. The authority assesses applications against the Five Safes Framework and nine Ministry of Justice principles, including dignity of the court, independence, anti-discriminatory harm, bias, privacy, algorithmic transparency and accurate representation. This is not a guarantee that an LLM-training proposal will be approved.

The National Archives also identifies high-risk uses including fully automated legal advice, prediction of legal decisions for clients/consumers, and systems directly influencing whether a person pursues justice or legal action. A training-only model proposal would still need to be described accurately; no assumption is made about the licensing outcome.

**Important source-page nuance.** The National Archives' “Using Find Case Law records” page distinguishes ordinary free use from bulk commercial incorporation and computational analysis. Its examples should be read alongside the explicit “When you need permission” page and binding OJL v2.0 terms. The latter expressly excludes computational analysis, and the dedicated guidance expressly names ML/LLM training. Therefore, this project must not rely on general commercial-reuse wording as training permission.

**Exclusions and engineering controls:**
- Do not collect or process Find Case Law records at scale unless and until a written computational-analysis licence is granted and its scope has been checked against the intended model, commercial status, data retention, transformations and checkpoint/output distribution.
- OJL is not a data-sharing agreement or personal-data processing agreement. A separate lawful basis and purpose are required for personal-data processing. Respect any judicial decision restricting personal-data use.
- Preserve case name, neutral citation, court, judgment date, paragraph numbering, source URL, retrieval time, record identifier, source version and licence evidence.
- Use the current version. OJL requires removal from publication of documents no longer published by the Keeper or replaced by a revised court/tribunal version. Build revision/supersession handling into any future manifest and dataset refresh process.
- OJL specifies a maximum two-year retention for Courts and Tribunals hearings data provided under the licence for administration-of-justice purposes, subject to data-protection exemptions. Do not conflate this hearings-data condition with judgment text; record data type and applicable provider conditions separately.
- Exclude court/tribunal emblems, insignia, third-party rights not licensed by the Keeper, and any material outside the exact authorised scope.
- Maintain safeguards against misleading representations, undermining court dignity or jeopardising the proper administration of justice.
- No application has been submitted and no permission has been granted.

## 110. UK Supreme Court website material

**Official rights evidence.** The Supreme Court's website terms state that Crown-copyright material on the website, other than the Royal Arms and departmental logos, may be reused under OGL v3.0 if reproduced accurately and not misleadingly. Material identified as third-party copyright and video footage of past proceedings are outside that permission and require rights-holder authorisation. The Court separately describes its video footage as subject to the Open Supreme Court Licence and specific terms, including a stated purpose of fair and accurate reporting of judicial proceedings.

The Open Supreme Court Licence v1.0 is a distinct licence for the Supreme Court information that is actually made available under it. It grants commercial reuse and adaptation of covered information with attribution and non-endorsement conditions. The Court's website terms do not establish that all judgments, all linked content, or all website media are covered by that separate licence. The OSL must be checked against the exact item and its displayed reuse restriction.

**Disposition: CONDITIONAL for exact Crown-copyright text demonstrably covered by OGL v3.0; HOLD for model-training acquisition until exact judgment coverage, source restrictions and computational-analysis implications are confirmed.** Do not infer from the existence of the OGL or OSL that every judgment is covered, or that the OSL's media-specific references confer a general licence for all court materials.

**Exclusions and operational controls:**
- Exclude Royal Arms, Court logos and third-party marks.
- Exclude video footage and past proceedings media unless a specific licence expressly covers the intended use; do not treat reporting-only terms as training permission.
- Exclude third-party material embedded in judgments, annexes, exhibits, images or linked publications unless separately cleared.
- Retain exact item URL, document/case identifier, publication/version date, copyright statement, licence version, retrieval date and content hash.
- Preserve judgment revisions, corrections, neutral citations, paragraph numbers and court/date metadata.
- Obtain written clarification from the Court or National Archives before treating any large-scale computational training use as authorised where the item-level terms do not explicitly settle it.

## 111. BAILII

**Official rights evidence.** BAILII's published terms state that copyright in judgment and legislation text displayed on its service may belong to courts, government bodies, judges or commercial publishers, and that BAILII cannot authorise copying of those underlying materials. It separately reserves rights in its website presentation, HTML markup, search/navigation design and value-added features. Its terms prohibit incorporating or storing HTML judgment versions in external software/programs and prohibit abusive automated access, particularly bulk downloading. Its FAQ states that bulk downloading is not permitted and that BAILII does not provide an API for bulk access.

**Disposition: HOLD; exclude BAILII as a bulk corpus source.** Public access and permission to read or link to individual records do not authorise bulk extraction, scraping or LLM training. The underlying judgment rights must be established from the original rights holder, independently of BAILII's service terms.

**Exclusions and operational controls:**
- Do not scrape, crawl, bulk-download or systematically copy BAILII HTML or search results.
- Do not use BAILII presentation, added hyperlinks, annotations, markup, search results or database structure as model data.
- Do not assume a judgment is Crown copyright merely because it appears on BAILII; check the exact court, judgment, publisher and any law-report transcript rights.
- Do not assume a BAILII RTF/PDF download is automatically cleared for bulk or training reuse. Its underlying rights and the permitted access route require independent verification.
- Prefer an authorised primary publisher or a source that expressly licenses the intended computational activity, subject to the specific source's terms.
- Individual linking or ordinary reading is not a substitute for a dataset acquisition licence.

## Cross-source controls and project decision

Before any legal-corpus source is reconsidered, require:
1. A written, item- or collection-specific rights basis that explicitly covers automated acquisition, computational analysis and LLM training.
2. A clear statement on commercial status, model/checkpoint distribution, derived outputs, retention, updates and deletion/supersession obligations.
3. Separate review of personal data, sensitive case information, third-party submissions, exhibits, protected identities and judicial reporting restrictions.
4. Versioned provenance and integrity metadata, including neutral citation, court, date, paragraph structure, source URL, licence version and content hash.
5. A documented quality and safety review to avoid duplicate versions, obsolete or overturned text being presented as current, and train/validation/final-held-out leakage.

**Project decision:** Do not acquire or train on Find Case Law, UK Supreme Court or BAILII corpora at this stage. Find Case Law is the clearest potential future route, but only after its specific computational-analysis licence is granted. This audit does not request or submit that licence.

## Official sources reviewed

1. The National Archives, [Open Justice Licence v2.0](https://caselaw.nationalarchives.gov.uk/open-justice-licence/version/2).
2. The National Archives, [When you need permission](https://caselaw.nationalarchives.gov.uk/when-you-need-permission).
3. The National Archives, [Licence application process](https://caselaw.nationalarchives.gov.uk/licence-application-process).
4. The National Archives, [Apply for a licence](https://caselaw.nationalarchives.gov.uk/apply-for-a-licence).
5. The National Archives, [Using Find Case Law records](https://caselaw.nationalarchives.gov.uk/using-find-case-law-records).
6. The National Archives, [Other licences — UK Government Licensing Framework](https://www.nationalarchives.gov.uk/information-management/re-using-public-sector-information/uk-government-licensing-framework/open-government-licence/other-licences/).
7. UK Supreme Court, [Terms and conditions](https://www.supremecourt.uk/about/terms-and-conditions).
8. The National Archives, [Open Supreme Court Licence v1.0](https://www.nationalarchives.gov.uk/doc/open-supreme-court-licence/version/1/open-supreme-court-licence-version-1.0.pdf).
9. BAILII, [Terms of Service: Reproduction, Copyright and Prohibited Uses](https://www.bailii.org/bailii/copyright.html).
10. BAILII, [Frequently Asked Questions](https://www.bailii.org/bailii/faq.html).

## Research boundary

This addendum records public rights research only. No court judgment, transcript, legal database record, video or audio was downloaded, copied, sampled, processed, approved or assigned to a dataset split. No licence application or permission request was made. No model, tokenizer, training configuration, application code or infrastructure was changed.
