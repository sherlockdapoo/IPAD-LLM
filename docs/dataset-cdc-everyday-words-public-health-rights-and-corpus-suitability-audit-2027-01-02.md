# CDC Everyday Words for Public Health Communication — rights and corpus-suitability audit

**Audit date:** 2027-01-02  
**Source number:** 440  
**Scope:** CDC's Everyday Words for Public Health Communication tool and its documented 2016 PDF edition. This audit covers the term-to-everyday-alternative mapping and CDC-authored example/rewrite pairs only; it does not cover the wider CDC website or linked source pages.

## Executive disposition

**CONDITIONAL discovery source for English public-health jargon-to-plain-language alignment; HOLD acquisition and training pending legal review of CDC's no-substantive-change condition and the provenance of original example sentences.**

CDC describes Everyday Words as a tool listing public-health terms frequently used in agency materials, common everyday alternatives, original example sentences drawn from CDC.gov, and suggested plain-language rewrites. CDC says some rewrites do not use the listed everyday alternative, and warns that terms can have multiple meanings depending on context. The tool therefore has potential value for terminology mapping, audience-aware phrasing and paired plain-language examples.

The tool is not a complete medical/public-health glossary. CDC says it includes many but not all common terms, excludes most specialised diseases/conditions and anatomy/physiology terms, and may be periodically expanded. Its dynamic content must not be treated as a frozen corpus without a dated snapshot and provenance.

## Rights and provenance evidence

1. **CDC public-domain default and exceptions.** CDC's Use of Agency Materials page says most CDC/ATSDR website information is public domain, but federal websites can mix public-domain and protected material. Contractor/grantee works, licensed third-party content and state/local government contributions may have separate rights.
2. **Required reuse conditions.** CDC requires attribution to the developing agency, a prominent non-endorsement disclaimer, no substantive changes to public-domain material, and a statement that the material is otherwise available on the agency website at no charge.
3. **Training transformation uncertainty.** The no-substantive-change requirement creates a material legal question for tokenisation, normalisation, paired-example transformation, chunking, training and model-weight use. The policy does not expressly address TDM, LLM training or learned model representations. Do not assume the public-domain statement grants commercial model-training permission.
4. **Original example lineage.** CDC says original example sentences come from CDC.gov. The tool does not, on the reviewed About page, identify the exact originating page for each example. The underlying source page may have separate author, contractor, third-party or version history. Preserve source sentence and rewrite as distinct fields, and do not assume that a CDC-hosted example clears every upstream source.
5. **2016 edition provenance.** CDC's Stacks catalogue record identifies a May 2016 English booklet by the CDC Office of the Associate Director for Communication, with 40 numbered pages and a SHA-256 checksum for the main document. This provides a stable historical version reference, but does not establish that the current interactive tool is identical to the 2016 edition.
6. **International rights and marks.** CDC warns that U.S. federal public-domain status may not apply outside the United States. CDC/ATSDR/HHS logos and marks require express written permission and must be excluded.

## Corpus suitability and quality

- **Paired structure:** Preserve jargon term, everyday alternative(s), original example sentence, revised sentence, and any contextual notes as linked fields. Do not collapse the pairs into unlabelled prose.
- **Context sensitivity:** CDC explicitly warns that words and phrases may have multiple meanings. Keep domain/context tags and the original sentence alongside the proposed alternative.
- **Not exhaustive:** The tool omits terms without plain-language alternatives and most specialised disease/condition or anatomy/physiology terms. It should not be represented as a complete vocabulary.
- **Dynamic updates:** CDC says it may periodically add terms and examples. Capture a version date, retrieval date and content hash if a future approved snapshot is created.
- **Source lineage:** The original examples are drawn from CDC.gov; record the exact originating page and version wherever it can be identified. If upstream attribution or rights cannot be verified, exclude that pair.
- **Quality checks:** Check whether the everyday alternative preserves the original meaning, whether the suggested rewrite uses the alternative, and whether the rewrite introduces omissions, ambiguity or a context-specific change. Do not automatically treat CDC's suggestion as universally appropriate.
- **Language:** This audit is limited to English. Any other language edition requires a separate rights, provenance and linguistic-quality review.
- **Corpus role:** A small, specialised alignment resource for plain-language rewriting, not a broad conversational corpus or a general biomedical reference.

## Candidate boundary

**Potential future candidate:** only dated English records where the CDC-developed mapping and rewrite are identifiable, upstream example provenance is documented, all applicable rights are compatible, and the exact intended use is legally cleared.

**Hold:** all acquisition and LLM training until legal review resolves CDC's no-substantive-change condition, upstream example rights, commercial training, tokenisation/transformations and model-weight implications.

**Exclude:** logos/marks, third-party or contractor/grantee content without compatible rights, source sentences with unresolved upstream provenance, external linked pages, and dynamic records whose version cannot be pinned.

## Operational and legal gates before any future acquisition

1. Establish a dated and reproducible inventory of tool records without assuming that interactive search or display access grants bulk-retrieval permission.
2. Preserve each term, everyday alternative, original sentence, revised sentence, contextual note, source URL, version date and retrieval timestamp.
3. Resolve the original CDC.gov source page for each example and verify author/rights lineage.
4. Obtain legal review of CDC's no-substantive-change condition against the exact planned transformations and model-training process.
5. Preserve agency attribution, a prominent non-endorsement disclaimer and the free-availability statement; do not use CDC branding.
6. Keep the 2016 PDF edition distinct from the current interactive tool; do not merge their records without version reconciliation.
7. Apply a semantic review to ensure plain-language rewrites preserve the intended public-health meaning.

## Actions not taken

No interactive search, bulk enumeration, API call, export, PDF download, sample retained, account action, contact, permission request, terms acceptance, acquisition, processing, tokenisation, source approval or split assignment occurred. Public policy, tool-description and catalogue-metadata pages were viewed for rights and provenance research only. No training, model/tokenizer, evaluation, application or infrastructure work occurred.

## Official sources reviewed

- CDC Everyday Words for Public Health Communication: https://www.cdc.gov/ccindex/everydaywords/index.html
- About Everyday Words: https://www.cdc.gov/ccindex/everydaywords/about.html
- CDC Use of Agency Materials: https://www.cdc.gov/other/agencymaterials.html
- CDC Plain Writing at CDC: https://www.cdc.gov/other/plainwriting.html
- CDC Stacks catalogue record for the May 2016 edition: https://stacks.cdc.gov/view/cdc/40455/

## Research conclusion

Everyday Words is a **CONDITIONAL discovery lead** for English jargon-to-plain-language pairs. Its structured mappings are useful, but the CDC no-substantive-change condition and unresolved upstream example lineage prevent training approval. The 2016 PDF and current interactive tool must remain separate versions. No source is approved for acquisition or training.
