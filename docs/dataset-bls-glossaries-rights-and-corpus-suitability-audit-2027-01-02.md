# U.S. Bureau of Labor Statistics (BLS) Glossaries — rights and corpus-suitability audit

**Audit date:** 2027-01-02  
**Source number:** 442  
**Scope:** The BLS general glossary, the BLS Handbook of Methods glossary and directly linked BLS programme-specific concepts/definitions pages. This audit excludes photographs, illustrations, the BLS emblem, external websites and non-BLS source material.

## Executive disposition

**HIGH-PRIORITY CONDITIONAL candidate for an English labor-market, economics, productivity, prices, employment and statistical-methods terminology supplement; HOLD acquisition and training pending provenance, international-rights and LLM-training legal review.**

BLS publishes a general alphabetical glossary and a separate Handbook of Methods glossary, as well as programme-specific concepts and definitions pages. Entries often include a term, explanatory definition, survey/programme context, methodological notes and links to further information. These fields are useful for learning statistical concepts and distinguishing definitions that vary by survey or programme.

BLS's copyright policy is unusually clear: it states that everything BLS publishes, in print or electronically, is in the public domain except previously copyrighted photographs and illustrations, and asks users to cite BLS as the source. This supports a strong U.S. reuse basis for BLS-published text, subject to the stated exclusions and separate legal review of international rights and model-training questions.

## Rights and provenance evidence

1. **Explicit BLS public-domain statement.** BLS says everything it publishes, in hard copy and electronically, is in the public domain except previously copyrighted photographs and illustrations. It states that public-domain material may be used without specific permission and requests citation of the Bureau of Labor Statistics as the source.
2. **Separate trademark restriction.** The BLS emblem and variations are federally registered trademarks; unauthorised use is prohibited. Exclude the emblem and branding from any corpus.
3. **Third-party and linked material.** The reviewed copyright page identifies previously copyrighted photographs and illustrations as exceptions. BLS pages may also link to external sites or source documents. Do not include external content or embedded material unless its own rights are independently cleared.
4. **Territorial scope.** The BLS statement establishes the agency's public-domain position but does not itself analyse foreign copyright/database rights. U.S. public-domain treatment under 17 U.S.C. §105 does not automatically resolve all international rights questions.
5. **Attribution.** BLS asks users to cite the Bureau of Labor Statistics as the source. Preserve the exact page title, programme/handbook, URL, retrieval date, any visible revision date, and the programme context attached to each entry.
6. **LLM-training scope.** The reviewed BLS policy does not expressly discuss text-and-data mining, commercial LLM training, tokenisation, derived datasets or model-weight distribution. The public-domain statement is strong evidence for U.S. text reuse, but legal review should still confirm the project's intended transformations and international distribution.

## Corpus suitability and quality

- The general BLS glossary covers concepts across employment, unemployment, wages, benefits, prices, productivity, occupations, time use and related statistical programmes.
- The Handbook of Methods glossary is more specialised and supports terminology used in BLS statistical methodology.
- Some definitions are explicitly scoped to a survey or programme, such as CPS, NCS, ATUS or a particular BLS statistical series. Preserve those context labels and notes; do not merge definitions that share a term but differ by programme.
- Definitions can change as statistical programmes, classifications, survey methods and reference periods evolve. Capture page revision metadata where available and use retrieval timestamps where no revision date is shown.
- Preserve cross-references, notes, examples and links to the originating BLS methodology page as separate structured fields.
- Validate duplicates, obsolete terms, outdated programme names, broken links, inconsistent definitions, encoding and extraction of headings/notes.
- Exclude photographs, illustrations, the BLS emblem, page navigation, interface elements, external websites and third-party material.
- This is a specialist definitions corpus, not a long-form prose source. Its best role is as a supplementary statistics/economics vocabulary resource.

## Candidate boundary

**Potential future candidate:** English text entries and notes published by BLS on the general glossary and Handbook of Methods glossary pages, with programme context, cross-references, source URL and retrieval/version metadata retained.

**Exclude:** previously copyrighted photographs/illustrations, BLS emblem, external linked material, and any component whose third-party provenance or rights cannot be established.

## Operational and legal gates before any future acquisition

1. Identify the exact BLS glossary pages and programme-specific sources to include; do not treat every BLS-hosted page as an undifferentiated corpus.
2. Preserve the term, definition, programme/survey context, methodological notes, cross-references, canonical URL, retrieval timestamp and visible revision date.
3. Exclude images, illustrations, emblem, external material and any separately restricted component.
4. Obtain legal review of international rights, database rights, commercial LLM training, text-and-data mining, tokenisation/transformations and model-weight distribution.
5. Record the BLS attribution consistently in dataset metadata and downstream documentation.
6. Measure eligible English record counts and token yield only after separately approved acquisition.

## Actions not taken

No glossary bulk extraction, API call, export, download, sample retained, account action, contact, permission request, acquisition, processing, tokenisation, source approval or split assignment occurred. Public policy and glossary pages were viewed for rights/scope research only. No training, model/tokenizer, evaluation, application or infrastructure work occurred.

## Official sources reviewed

- BLS General Glossary: https://www.bls.gov/bls/glossary.htm
- BLS Handbook of Methods Glossary: https://www.bls.gov/opub/hom/glossary.htm
- BLS Copyright Information: https://www.bls.gov/opub/copyright-information.htm
- BLS Concepts and Definitions (Current Population Survey): https://www.bls.gov/cps/definitions.htm
- U.S. Copyright Office, 17 U.S.C. §105: https://www.copyright.gov/title17/92chap1.html

## Research conclusion

BLS glossaries are a **HIGH-PRIORITY CONDITIONAL** candidate for English labor-market and statistical terminology. BLS explicitly states that its published material is public domain except previously copyrighted photographs and illustrations, and requests attribution. The remaining gates concern component-level exclusions, context/version preservation, international rights and legal review of LLM training and model-weight use. No source is approved for acquisition or training.
