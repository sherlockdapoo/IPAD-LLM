# NIST “The Language of Trustworthy AI” Glossary — rights and corpus-suitability audit

**Audit date:** 2027-01-02  
**Source number:** 452  
**Scope:** NIST's beta “The Language of Trustworthy AI: An In-Depth Glossary of Terms” spreadsheet, the NIST AI Resource Center glossary landing page, the NIST AI 100-3 development/methodology report (March 2023), and general NIST copyright/reuse policy. This is a rights-and-suitability audit only; no spreadsheet or glossary records were opened or retrieved.

## Executive disposition

**HIGH-PRIORITY CONDITIONAL candidate for English trustworthy-AI, responsible-AI, machine-learning, governance, risk, assurance and interdisciplinary terminology; HOLD acquisition/training pending item-level rights/provenance review and confirmation of the final glossary release.**

NIST describes the glossary as a non-sector-specific, use-case-agnostic vocabulary for trustworthy and responsible AI. The stated goal is not to impose one authoritative definition for every term, but to expose multiple meanings and definitions used across the interdisciplinary field. The landing page says the spreadsheet is currently in beta and that a final release will follow. The 2023 NIST AI 100-3 methodology report explains that the glossary was designed to support multiple definitions per term, synonyms, related terms and clarifying notes. It reports 511 terms with at least one definition, 218 terms with at least two definitions and 379 bibliography citations at the time of publication.

This is valuable as a multi-definition and source-lineage corpus for AI risk, trustworthiness and governance. It is not a single-definition authority and its entries draw from a wide variety of external sources, including standards, peer-reviewed papers, textbooks, arXiv, journalism, technical websites and other glossaries. The rights position cannot be determined from the landing page alone. NIST's general policy treats unmarked NIST web information as public information, but the development report includes an external co-author and the underlying definitions cite third-party works. Each definition must be reviewed independently before any training use.

## Rights and provenance evidence

1. **NIST general website policy.** NIST states that, except for material marked as copyrighted, information presented on NIST sites is public information and may be distributed or copied, with appropriate byline/photo/image credits. NIST also warns that particular materials may have their own disclaimers or licensing terms.
2. **NIST Technical Series policy.** NIST's technical-series policy says works authored by NIST employees are not subject to copyright protection within the United States, while foreign rights are reserved. To the extent NIST may assert rights outside the United States, it grants a non-exclusive, perpetual, paid-up, royalty-free, worldwide right to reprint works in all formats and derivative works. It also warns that some NIST publications may be written by third parties and may be subject to copyright.
3. **Mixed authorship in the development report.** NIST AI 100-3 lists authors affiliated with NIST and Daniel Atherton and Patrick Hall affiliated with BNH.AI. The general public-domain treatment for NIST employee works must not be assumed to clear third-party authorship or contributions.
4. **Extensive external source lineage.** The methodology report says definitions were drawn from NIST publications, IEEE/ISO/ANSI standards, peer-reviewed journals, conference proceedings, textbooks, arXiv preprints, journalism, technology websites, organisational glossaries and dictionaries. It notes that definitions may have multiple meanings and that each definition has a citation tag. Underlying source rights remain separate unless explicitly licensed onward.
5. **Beta spreadsheet and page-level notice.** The AIRC landing page describes the glossary as a beta spreadsheet and offers Google Sheets, PDF, Excel and CSV formats, but the reviewed landing page does not display a clear licence statement for every record or a complete item-level rights schedule. Do not infer that every spreadsheet entry has identical rights merely because it is hosted by NIST.
6. **Attribution.** NIST requests appropriate byline/photo/image credits and its technical-series policy recommends the credit line “Republished courtesy of the National Institute of Standards and Technology.” Preserve the exact source institution and full bibliographic citation for every definition; NIST attribution alone does not replace attribution to underlying rights holders.
7. **Third-party standards.** ISO, IEEE, ANSI and other standards may have their own copyright and licensing restrictions. A definition cited to a standard is not automatically public domain because it appears in a NIST-hosted glossary. Exclude or separately clear such definitions.
8. **LLM-specific and territorial questions.** The reviewed NIST policies do not expressly address commercial LLM training, tokenisation, database rights in the spreadsheet, derived corpus distribution or model-weight distribution. NIST employee works may be public domain in the United States, but foreign rights and third-party rights remain relevant. Legal review is required before acquisition or training.

## Corpus suitability and quality

- The glossary is intentionally interdisciplinary and covers trustworthy AI, responsible AI, machine learning, statistics, computer science, psychology, behavioural science, social science and law.
- It is designed to preserve multiple definitions and meanings for terms, rather than declare one universal meaning. Preserve each term-definition pair as a separate record, with source citation, context, discipline, synonym, related term and clarifying note.
- The 2023 methodology report records 511 terms with at least one definition, 218 terms with two or more definitions and 379 bibliography citations. These are counts from the report's publication-era snapshot, not verified current spreadsheet counts.
- The methodology report says the glossary's underlying database was designed to keep a citation tag for each definition and a separate citation table. Preserve these relationships; do not flatten the glossary into a single term-to-definition mapping.
- The current landing page states that the spreadsheet remains in beta and that a final release will be issued later. Version and release status must therefore be explicit.
- Some definitions are legal-specific or standards-based; others are explanatory and drawn from technical or general sources. Keep the source type and context so a legal definition is not conflated with a general technical definition.
- Validate duplicate terms, conflicting definitions, source citation completeness, standards editions, superseded terms, missing relationships, encoding and spreadsheet schema changes.
- The glossary is a terminology supplement, not a substitute for the NIST AI RMF or the source standards and publications.

## Candidate boundary

**Potential future candidate:** English term-definition records from a final NIST AIRC “Language of Trustworthy AI” release, only where the exact definition's source, author and licence are known and permit the intended commercial LLM training, transformations and model distribution. Keep multiple definitions per term and preserve full citation lineage.

**Exclude:** standards-derived and third-party definitions without explicit rights clearance; any entry with a restrictive or unknown licence; logos/images/visuals; external source text; and beta records that cannot be pinned to a stable release and source citation.

## Operational and legal gates before any future acquisition

1. Wait for and inspect the final glossary release; do not acquire the beta spreadsheet during this audit.
2. Review the exact spreadsheet's licence, version, authorship and rights notices before any access or download.
3. Build a record-level provenance ledger mapping each term-definition pair to its source citation, author/institution, source version and licence.
4. Obtain separate legal review for standards-derived content, particularly ISO, IEEE and ANSI materials.
5. Exclude any definition whose source rights are unknown, non-commercial, no-derivatives or otherwise incompatible with the intended training and model distribution.
6. Preserve multiple definitions, synonyms, related terms, clarifying notes, disciplinary context and source references.
7. Preserve NIST attribution and the applicable attribution for each underlying source.
8. Obtain legal review of commercial LLM training, text-and-data mining, database rights, tokenisation, derived dataset distribution and model-weight use.
9. Measure eligible term counts and token yield only after separately approved acquisition and processing.

## Actions not taken

No Google Sheet was opened, no glossary record was retrieved, and no spreadsheet/PDF/Excel/CSV was downloaded. No API call, enumeration, export, sample retention, account action, licence acceptance, permission request, contact, acquisition, processing, tokenisation, source approval or split assignment occurred. Only the NIST AIRC landing page, the public NIST AI 100-3 methodology report and NIST copyright/reuse policy pages were reviewed. No training, model/tokenizer, evaluation, application or infrastructure work occurred.

## Official sources reviewed

- NIST AIRC Glossary landing page: https://airc.nist.gov/glossary/
- NIST AI 100-3, The Language of Trustworthy AI: An In-Depth Glossary of Terms: https://nvlpubs.nist.gov/nistpubs/ai/NIST.AI.100-3.pdf
- NIST Copyrights & Disclaimers: https://www.nist.gov/copyrights-disclaimers
- NIST Technical Series Publications: https://www.nist.gov/nist-research-library/nist-publications
- NIST Copyright, Fair Use, and Licensing Statements: https://www.nist.gov/open/license
- NIST Research Library FAQ: https://www.nist.gov/nist-research-library/library-faqs

## Research conclusion

The NIST “Language of Trustworthy AI” glossary is a **HIGH-PRIORITY CONDITIONAL** candidate for multi-definition trustworthy-AI and responsible-AI terminology. NIST's general policy supports reuse of unmarked NIST web information, but the development report has mixed NIST/external authorship and the definitions draw extensively on third-party standards and publications. The spreadsheet remains beta and the landing page does not provide a complete item-level licence schedule. Do not acquire or train on it until a final release is available and every definition's source rights are established. No source is approved for acquisition or training.


## 2027-01-02 current beta-status and NIST publication-policy recheck

The live NIST AIRC glossary landing page was reopened on 2027-01-02. It still explicitly describes the spreadsheet as **beta** and says a final glossary release will be launched at a later date. It continues to state that the purpose is to expose multiple meanings of commonly used trustworthy/responsible-AI terms rather than impose one authoritative definition. The page lists Google Sheets, PDF, Excel and CSV access routes; none of those spreadsheet/download links was opened during this recheck. The final-release gate therefore remains unresolved.

The NIST publication catalogue identifies the separate development/methodology report as NIST AI 100-3, published 2023-03-29, with authors Daniel Atherton, Reva Schwartz, Peter Fontana and Patrick Hall. Keep this report distinct from the beta spreadsheet. Its NIST publication-series identity does not itself prove that every definition in the separate spreadsheet is covered by the report's rights treatment.

The NIST Technical Series Author Instructions page was also rechecked; it states that an active DOI identifies the official version of record and that revisions/errata use a new DOI. The page was updated 2026-11-06. Its guidance also recommends monitoring deprecated terminology and nomenclature, while cautioning that plain-language substitutions can be inappropriate where agreed technical terminology is necessary. These are useful future QA/versioning principles, not a licence for the beta spreadsheet.

The current NIST rights policy distinguishes NIST employee works from third-party contributions and states that NIST may hold copyright in non-NIST-created material where rights are assigned to NIST; it also warns that some NIST publications may be third-party-authored and protected. For AI 100-3, the listed authors include both NIST-affiliated and external contributors. No assignment instrument or record-level spreadsheet licence was established in this recheck. Continue to require exact author/source/rights mapping for each definition, especially standards-derived and externally sourced text.

**Disposition unchanged:** HIGH-PRIORITY CONDITIONAL / HOLD. Do not access the beta spreadsheet or any download format under the current no-acquisition boundary. Wait for a final release and a record-level rights/provenance schedule; preserve multiple definitions and their source citations. No glossary records were opened, retrieved, sampled or processed.


## 2027-01-02 independent AIRC technical-reports catalogue cross-check

A second official NIST page was checked after the glossary landing-page recheck. The AIRC Technical Reports catalogue still lists NIST AI 100-3 under the NISTIR section and explicitly says that a final glossary release will be published at a later date. The separate glossary landing page continues to identify the spreadsheet as beta and lists Google Sheets, PDF, Excel and CSV formats. This independent catalogue cross-check confirms that no final release is presently announced in the official pages reviewed; it does not establish the rights or contents of any spreadsheet/download file.

The NIST publication record independently confirms AI 100-3's publication date (2023-03-29), report number and four named authors. Keep this methodology/development report separate from the spreadsheet. No spreadsheet, PDF, Excel or CSV link was opened; no rows, definitions or metadata were retrieved. No new rights evidence, item-level author/source mapping or licence schedule was found.

**Disposition unchanged:** HIGH-PRIORITY CONDITIONAL / HOLD. Continue to wait for a final glossary release and record-level source/author/rights mapping. No source approval, acquisition or processing.

Official pages rechecked: https://airc.nist.gov/glossary/ ; https://airc.nist.gov/technical-reports/ ; https://www.nist.gov/publications/language-trustworthy-ai-depth-glossary-terms .
