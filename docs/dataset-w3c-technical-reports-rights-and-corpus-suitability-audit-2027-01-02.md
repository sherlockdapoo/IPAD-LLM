# W3C technical reports — document rights and corpus-suitability audit

**Audit date:** 2027-01-02  
**Source-register ID:** 429  
**Rights-triage ID:** 411  
**Scope:** Official W3C document licensing, intellectual-rights guidance, publication process and Web Accessibility Initiative reuse guidance. No technical report, specification, test suite, dataset or software package was downloaded or sampled.

## Executive disposition

**HIGH-PRIORITY CONDITIONAL discovery source for English technical standards prose; HOLD full-text training acquisition until the exact document's notice and the interaction between the broad copy/distribution grant and the no-derivatives restriction are resolved for the proposed training pipeline.** The W3C Document License (2023 version, effective 1 January 2023) grants permission to copy and distribute covered documents in any medium, for any purpose and without fee or royalty, subject to preserving the original URL, copyright notice and document status. However, it expressly grants no general right to create modifications or derivatives, with narrow exceptions for implementation materials and software documentation. It also places clearly marked code components under the separate W3C Software License.

This is a materially different rights structure from a standard permissive text licence. The broad "any purpose" copying language is relevant, but the training pipeline may involve transformations and derived artifacts; the licence does not expressly discuss text/data mining, machine-learning training, tokenisation or model weights. Do not assume that a broad copy/distribution grant resolves the no-derivatives clause or that model weights are legally non-derivative. Hold until qualified legal review confirms that the exact planned ingestion, preprocessing, training and model distribution are covered. This audit does not seek permission or legal advice.

## Official evidence reviewed

1. **W3C — Document License, 2023 version.** In effect since 1 January 2023. The licence grants copying and distribution of the covered document in any medium for any purpose, without fee or royalty, if copies retain the original URL, pre-existing copyright notice (or prescribed notice) and document status. It says no general right to create modifications or derivatives is granted, except for derivative works/portions used in software, software-supporting materials and software documentation to facilitate implementation; publication of derivative technical specifications is prohibited. Clearly marked Web IDL, W3C markup and code examples are separately licensed under the W3C Software License.  
   https://www.w3.org/copyright/document-license-2023/

2. **W3C — Intellectual Rights FAQ.** W3C says that, unless otherwise stated, documents on the W3C site use the W3C Document License; original authors retain copyright, and non-W3C copyright owners who publish on the site agree to the W3C licence for redistribution from that site. It also says W3C generally does not permit derivative works from specifications to avoid interoperability problems.  
   https://www.w3.org/copyright/intellectual-rights/

3. **W3C — Copyright framework.** W3C distinguishes Document, Software and Test Suite licences. It notes that Community and Business Group draft specifications are governed by a Community Contributor License Agreement and may involve a Final Specification Agreement. Therefore, the site cannot be treated as a single uniform rights pool.  
   https://www.w3.org/copyright/

4. **W3C — Policies and legal information.** The general site terms say material may be copied/downloaded only subject to the applicable terms or document-specific copyright/proprietary notice, and copies must retain copyright/proprietary notices. W3C trademarks and logos are governed separately.  
   https://www.w3.org/policies/

5. **W3C — WAI permission to use WAI material.** Most WAI standards and guidelines use the Document License, with attribution and no modification/derivative rights; some specific resources are separately provided under Creative Commons licences for adaptation. This is a concrete example of why the exact resource notice must be retained and checked.  
   https://www.w3.org/WAI/about/using-wai-material/

6. **W3C — Process Document.** Technical reports have explicit maturity/status information and are published through a process with version and change history expectations. The publication process also distinguishes Technical Reports from Member Submissions. Preserve document status and exact version rather than treating all content at a stable URL as a single immutable edition.  
   https://www.w3.org/policies/process/

7. **W3C — 2015 document licence update announcement.** W3C explains that its revised general document licence was intended to permit certain derivative uses while avoiding competing or divergent technical specifications. This historical explanation reinforces the importance of the no-derivative restriction; the 2023 licence is the operative version reviewed here.  
   https://www.w3.org/blog/2015/w3c-updates-general-document-license/

## Rights analysis

- **Covered public W3C documents:** CONDITIONAL for copying/distribution under the exact linked W3C Document License, provided attribution, URL, copyright and status are retained. The licence is not a blanket CC BY grant and does not provide general permission to modify or create derivatives.
- **LLM training and text/data mining:** HOLD. The 2023 document licence does not expressly mention TDM, machine-learning training, tokenisation, embeddings, checkpoints or model weights. The grant to copy/distribute "for any purpose" is relevant, but does not resolve whether training transformations or resulting artifacts engage the no-derivatives clause. Do not infer permission from the absence of a NonCommercial term.
- **Preprocessing and dataset transformations:** HOLD pending legal interpretation. Format conversion, segmentation, normalization, de-duplication, removal of page furniture and tokenisation may involve reproductions or transformations. Retain source-preserving originals and document all processing steps if a future authorised use is established.
- **Model weights and downstream distribution:** HOLD. The reviewed licence does not expressly state whether a model trained on W3C text or resulting weights are derivatives, nor does it define an AI-training exception. Do not assume the resulting model is outside the licence or that a model can be distributed without further analysis.
- **Clearly marked code components:** Separate class under the W3C Software License. Do not mix code examples, Web IDL or markup into the prose-text pool. Any code inclusion requires a separate software-licence audit and code-specific handling.
- **Test suites and test cases:** Separate W3C Test Suite Licences may apply. Exclude from the general language corpus unless their exact test-suite licence and any modification conditions are reviewed.
- **Community and Business Group drafts:** Separate CCLA/Final Specification Agreement framework may apply. HOLD until exact agreement, author/participant rights and document notice are identified.
- **Third-party material:** The copyright owner may be an original author or third party even when the document is hosted on W3C. W3C says external copyright owners agree to the document licence for redistribution from its site, but retain ownership. Check embedded figures, images, datasets, long quotations and separately credited content; exclude or hold items whose grant is unclear or whose notice differs.
- **Other W3C site content:** News, blog posts, event pages, logos, trademarks, media, and site design are not automatically covered by the technical-report document licence. Apply the exact notice and separate brand rules.
- **Translations and alternate versions:** Record language, translation author, source version, publication status and any translation-specific copyright notice. Do not combine translations or drafts with the final Recommendation without lineage tracking.
- **Version and quality:** W3C documents have maturity stages such as Working Draft, Candidate Recommendation, Recommendation and Note, with version histories and status sections. Pin exact document URI, publication date, status, editor/authors and supersession/errata relationships. Avoid mixing obsolete drafts and current specifications without labels.
- **Attribution:** For covered documents, retain the original URL, copyright notice, status, author/editor attribution and any required W3C notice in source manifests. Attribution is mandatory but does not settle the training/derivative question.
- **Privacy and security:** Exclude private group material, member-only resources, personal information not necessary for the corpus, security-sensitive submissions and non-public discussions. Use only public documents with an identified licence.

## Candidate handling rules

1. Use W3C as a high-value discovery source for English web-platform, accessibility, internationalisation and technical standards prose.
2. Before considering any item, record its exact URI, publication type, status, date, authors/editors, copyright notice and linked licence version.
3. Hold full-text training until legal review confirms whether the document licence's copy/distribution grant covers the intended acquisition and training pipeline despite its no-general-derivatives restriction.
4. Keep W3C prose separate from clearly marked code components, test suites, Community/Business Group drafts, translations, third-party assets and general website material.
5. Preserve original URL, copyright, document status, attribution and version lineage in a per-document manifest.
6. Exclude member-only, private, draft-internal, confidential and otherwise non-public materials.
7. Do not treat W3C software licensing as a grant for prose, or the W3C Document License as a grant for software, tests, logos or every page on w3.org.
8. No permission request, contact, account action, licence acceptance, download or content acquisition is implied by this audit.

## Final disposition

| Material class | Disposition | Reason |
|---|---|---|
| Public W3C technical reports under linked 2023 Document License | HIGH-PRIORITY CONDITIONAL discovery; HOLD training ingestion | Broad copy/distribution grant with attribution, but no general derivative right and no express TDM/AI-training language |
| W3C technical-report text for LLM training | HOLD | Legal interpretation needed for training transformations and model/weight status |
| Clearly marked Web IDL, markup and code examples | HOLD as separate software corpus | Separate W3C Software License applies |
| W3C test suites and test cases | HOLD / EXCLUDE from prose pool | Separate Test Suite Licences |
| Community/Business Group drafts and submissions | HOLD | CCLA/Final Specification Agreement may apply |
| Third-party figures, data and credited components | EXCLUDE / HOLD | Rights may differ from main document notice |
| WAI material explicitly under Document License | CONDITIONAL discovery; HOLD training | Attribution and no-modification conditions; specific CC resources are separate |
| News, blogs, logos, trademarks and site design | EXCLUDE unless separately licensed | Not automatically covered by technical-report document licence |
| Member-only/private discussions or drafts | EXCLUDE | Not public, no acquisition basis |

## Acquisition and processing status

No W3C technical report, specification, test suite, software package, dataset or sample was downloaded, queried or processed. No account creation, contact, permission request, licence acceptance, acquisition, tokenisation, source approval or split assignment occurred. No source has been approved for training.

No model, tokenizer, training, evaluation, application, infrastructure or paid-service changes were made. Documentation-only research; no local tests run.

## Sources

- https://www.w3.org/copyright/document-license-2023/
- https://www.w3.org/copyright/intellectual-rights/
- https://www.w3.org/copyright/
- https://www.w3.org/policies/
- https://www.w3.org/WAI/about/using-wai-material/
- https://www.w3.org/policies/process/
- https://www.w3.org/blog/2015/w3c-updates-general-document-license/
