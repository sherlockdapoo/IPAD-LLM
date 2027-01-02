# UK legislation and EUR-Lex rights/corpus-suitability audit — 2027-01-02

**Disposition: CONDITIONAL research candidates only; no legal corpus is approved for acquisition or training.** Both sites contain multiple content types and source-specific exceptions. A website-level reuse notice is not a substitute for a document-level source manifest.

## Source 461 — legislation.gov.uk

### Current reuse notice

The current legislation.gov.uk pages inspected display the Open Government Licence v3.0 notice, with the qualification "except where otherwise stated." The site also states that it contains material derived from EUR-Lex and reused under Commission Decision 2011/833/EU. This means the site is not a single-licence corpus even though OGL v3.0 is the default.

The official contributors page identifies two additional provenance cases:

- Westlaw UK contributed material enabling pre-1987 secondary legislation to be made available. Reusers of Westlaw-derived text from the HTML site or API are asked to include the specific Westlaw attribution.
- British History Online contributed original versions of statutes from 1235–1713. These are historical enactments as originally made and may not represent current law. Reusers of this material are asked to include the specific British History Online attribution.

The contributor page says the text of legislation may be reused under OGL. However, the exact contributor attribution must still be retained where the source is derived from Westlaw or British History Online. Logos are excluded from OGL notices. Some pages, explanatory notes, correction slips, historical texts and derived EU content may have distinct authorship or source conditions.

### Corpus boundary

A future allowlist must distinguish:

1. enacted statutory text and instruments;
2. amended/revised/consolidated text and its effective date;
3. explanatory notes (which are not themselves part of the Act and may have separate authorship);
4. correction slips and editorial notes;
5. historical original enactments (including British History Online-derived material);
6. Westlaw-derived pre-1987 secondary legislation;
7. EUR-Lex-derived content;
8. logos, images and third-party material.

For each item, preserve jurisdiction, document type, title, chapter/instrument number, publication/assent date, version/effective date, current/repealed status, language, contributor/source lineage and exact licence/attribution. Do not combine original enactments, consolidated text and explanatory notes as if they were the same legal record. Do not infer that a consolidated version is the authoritative version for a historical date without recording its consolidation date.

**Status: CONDITIONAL / NOT APPROVED.** OGL v3.0 is positive reuse evidence for the text of legislation, but exact acts/versions, explanatory-note rights, contributor attribution, third-party assets and legal-status metadata remain to be selected and audited. No acts or notes were downloaded.

## Source 462 — EUR-Lex

### Current legal notice

The EUR-Lex legal notice states that the Commission's document-reuse policy is based on Decision 2011/833/EU. Unless otherwise specified, legal documents published in EUR-Lex may be reused for commercial or non-commercial purposes.

It separately identifies three important content categories:

- **Legal documents:** generally reusable under the Commission document-reuse policy unless a document states special conditions. International Accounting Standards are named as an example of material with special conditions.
- **Editorial content, summaries and consolidated texts:** the EUR-Lex notice states that this EU-owned editorial content is licensed under CC BY 4.0, requiring source acknowledgement and indication of changes.
- **Metadata:** EUR-Lex metadata is dedicated to the public domain under CC0 1.0.

The notice warns that third-party works and identifiable private individuals may require additional rights clearance. Trademarks, logos, names and other industrial-property material are excluded from the general reuse policy. The EUR-Lex logo requires prior consent.

### Corpus boundary

Do not flatten the whole EUR-Lex site into one licence bucket. A future allowlist must separately record:

1. the original legal act/Official Journal version and its CELEX/ELI identifier;
2. language and translation version;
3. corrigenda, amendments and consolidated text date;
4. editorial summaries and explanatory material (CC BY 4.0);
5. metadata (CC0);
6. special-condition documents such as International Accounting Standards;
7. third-party material, images, logos and industrial-property content.

For legal acts, preserve the official source identifier, Official Journal citation, act type, date, language and any corrigenda/amendments. A consolidated text is a convenience view with a particular consolidation date; it must not replace the underlying legal act and amendment history. If training examples are generated from consolidated texts, record the exact date and source chain. Keep third-party and special-condition material out unless independently cleared.

**Status: CONDITIONAL / NOT APPROVED.** The legal notice provides a strong reuse basis for ordinary legal documents and separates CC BY 4.0 editorial content from CC0 metadata, but no exact act list, language subset or version set has been approved. International Accounting Standards and third-party content require exclusion or separate rights clearance. No EUR-Lex records or bulk files were retrieved.

## Common requirements before acquisition

- Select exact documents, languages, versions and subsets; do not approve either website as a whole.
- Preserve source identifiers (CELEX/ELI for EUR-Lex; jurisdiction/document number/version/effective date for UK legislation).
- Retain attribution and indicate changes where required.
- Keep original legal text, consolidated text, explanatory/editorial material and metadata as distinct record types.
- Exclude logos, images, third-party material and special-condition documents unless separately cleared.
- Record the legal status/effective date of each text to avoid training on superseded law without provenance.
- Obtain qualified legal review for the intended LLM training and model-weight distribution.
- No source is approved by this audit.

## Primary official references

- [legislation.gov.uk](https://www.legislation.gov.uk/) — current OGL v3.0 notice.
- [legislation.gov.uk contributors](https://www.legislation.gov.uk/contributors) — Westlaw and British History Online provenance and attribution.
- [EUR-Lex legal notice](https://eur-lex.europa.eu/content/legal-notice/legal-notice.html?locale=en) — legal documents, CC BY 4.0 editorial content, CC0 metadata and exceptions.
- [Commission Decision 2011/833/EU](https://data.europa.eu/eli/dec/2011/833/oj) — Commission document reuse policy.
