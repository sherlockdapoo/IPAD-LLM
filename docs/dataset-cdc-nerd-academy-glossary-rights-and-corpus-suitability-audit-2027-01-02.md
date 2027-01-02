# CDC NERD Academy Glossary — rights and corpus-suitability audit

**Audit date:** 2027-01-02  
**Source number:** 439  
**Scope:** The English glossary on CDC's NERD Academy curriculum site. The Spanish glossary, course modules, graphics, videos, interactive activities and linked external material are outside this narrow audit.

## Executive disposition

**CONDITIONAL discovery source for English public-health educational terminology; HOLD any corpus acquisition or LLM training pending legal review of CDC's no-substantive-change condition, commercial training and international rights.**

The CDC NERD Academy glossary page is dated August 15, 2024. CDC describes it as a compilation of public-health vocabulary used throughout the NERD Academy modules, with additional terms to support student comprehension. CDC explicitly says definitions are specific to the context in which terms are used in the curriculum. The page presents English and Spanish glossaries separately.

This is a useful, bounded educational glossary for epidemiology, public-health surveillance, disease transmission, data interpretation and related classroom terminology. Its context-specific definitions should not be treated as universal definitions or as current clinical guidance.

## Rights evidence and limitations

1. **CDC public-domain default.** CDC's Use of Agency Materials page says most CDC and ATSDR website information is public domain and may be reused without copyright permission. It also says the websites can mix public-domain and protected content, including works created by contractors/grantees or licensed from third parties.
2. **Required conditions for public-domain content.** CDC requires attribution to the agency that developed the material, a prominent non-endorsement disclaimer, no substantive changes to the material, and a statement that the material is otherwise available on the agency website at no charge.
3. **No-substantive-change restriction.** The prohibition on changing substantive content creates a material uncertainty for language-model training. Tokenisation, normalisation, chunking, transformation into training examples and the learned model representation may raise questions about whether the source material has been changed or adapted. The reviewed policy does not expressly address TDM, LLM training, training transformations or model weights. Do not infer permission for those uses.
4. **Third-party and international rights.** CDC warns that contractor/grantee works, licensed content and state/local government material may be protected. It also states that U.S. federal public-domain treatment may not apply outside the United States and that works may remain protected under foreign laws. A missing copyright statement is not conclusive proof of unrestricted rights.
5. **Logos and marks.** CDC, ATSDR and HHS logos/marks may not be used without express written permission. Exclude logos and branding from any text corpus.
6. **Currency.** CDC notes that many online publications are continually updated and warns that reposted copies can become outdated. Preserve page date, retrieval date and source URL; future reuse would need a documented refresh or staleness policy.

## Corpus suitability and quality

- The glossary has a clear educational purpose and an explicitly described curriculum context.
- It includes canonical terms, cross-references to other glossary entries, module labels and explanatory definitions. Preserve cross-reference targets and module context rather than flattening the glossary into disconnected sentences.
- The page has separate English and Spanish sections. This audit considers only English; language identification and exact record boundaries would be required before any future corpus work.
- The page date is August 15, 2024. The exact number of entries and token yield were not verified and must not be inferred from the visible page.
- Definitions are tied to the NERD Academy curriculum. Do not silently generalise them beyond their stated context.
- Validate duplicate terms, cross-reference loops or missing targets, inconsistent spelling, extraction errors and outdated epidemiological terminology.
- Exclude graphics, videos, interactive elements, page navigation, third-party links and the separate Spanish section unless separately scoped and reviewed.
- This is a small educational glossary, not a broad conversational or long-form prose corpus.

## Candidate boundary

**Potential future candidate:** English glossary text and its entry-level cross-references only, where the exact material is confirmed as CDC-developed public-domain content and the applicable reuse conditions can be met.

**Hold:** all training use until legal review determines whether the no-substantive-change condition permits the proposed tokenisation, transformations, training process and model-weight use. The general public-domain statement is not, by itself, a commercial LLM-training licence.

**Exclude:** third-party/contractor/grantee material without clear rights, state/local government contributions without compatible terms, logos/marks, graphics, videos, external resources and content with unclear authorship or rights.

## Operational and legal gates before any future acquisition

1. Establish item-level authorship and rights evidence for the glossary, including contractor/grantee involvement and any third-party contributions.
2. Obtain legal review of CDC's no-substantive-change condition against the exact intended training pipeline, tokenisation, transformations and model-weight distribution.
3. Confirm territorial scope, commercial use and international rights before approval.
4. Preserve the source URL, page date, retrieval date, English language label, term, definition, cross-reference target and module context.
5. If reuse is ever approved, meet CDC's attribution, prominent non-endorsement and free-availability statements; do not use CDC/ATSDR/HHS logos.
6. Set up a source refresh/staleness process and validate the glossary's currentness before each approved use.

## Actions not taken

No bulk extraction, corpus download, API call, export, sample retained, account action, contact, permission request, terms acceptance, acquisition, processing, tokenisation, source approval or split assignment occurred. The public glossary and policy pages were viewed for this rights/suitability audit only. No training, model/tokenizer, evaluation, application or infrastructure work occurred.

## Official sources reviewed

- CDC NERD Academy Glossary: https://www.cdc.gov/nerd-academy/about/glossary.html
- CDC Use of Agency Materials: https://www.cdc.gov/other/agencymaterials.html
- CDC Epidemiology Glossary (discovery context only; not included in this audit's candidate scope): https://www.cdc.gov/reproductive-health/glossary/

## Research conclusion

The NERD Academy glossary is a **CONDITIONAL discovery lead** for a small English public-health terminology resource. CDC's explicit no-substantive-change condition means training compatibility is unresolved and must remain on HOLD pending legal review. No source is approved for acquisition or training.
