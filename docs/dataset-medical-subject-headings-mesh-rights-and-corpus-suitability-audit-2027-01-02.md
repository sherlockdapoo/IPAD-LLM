# Medical Subject Headings (MeSH) — rights and corpus-suitability audit

**Audit date:** 2027-01-02  
**Source number:** 438  
**Scope:** National Library of Medicine (NLM) Medical Subject Headings (MeSH): descriptors, qualifiers, entry terms, tree structures, scope notes and Supplementary Concept Records (SCRs). This audit does not cover PubMed article text, UMLS source vocabularies other than MeSH, or other NLM datasets.

## Executive disposition

**HIGH-PRIORITY CONDITIONAL candidate for a structured English biomedical terminology supplement; HOLD all acquisition pending legal review and explicit project approval before accepting NLM download terms.**

MeSH is an NLM-maintained controlled vocabulary used to index and catalogue biomedical information in PubMed and other NLM databases. It provides preferred descriptors, entry terms/synonyms, qualifiers, hierarchical tree placement, scope notes and supplementary records for chemicals, drugs, diseases, organisms and other concepts. The structure is useful for biomedical vocabulary and semantic relationships, but most records are labels or indexing metadata rather than long-form explanatory prose.

NLM's web policies state that works produced by the U.S. Government are not protected by copyright in the United States and may be reused there without permission, with NLM attribution. Non-government contributions and licensed material may be protected by U.S. and international copyright. The source-specific NLM data-distribution terms add operational conditions: downloading data from NLM FTP servers indicates acceptance of those terms. No download or acceptance was performed.

## Rights and terms evidence

1. **Government-work copyright policy.** NLM's current Web Policies page says U.S. Government-produced works are not protected by copyright in the United States and may be freely used or reproduced there. It requests the attribution “Courtesy of the National Library of Medicine” or “Source: National Library of Medicine.”
2. **Third-party exclusions.** NLM warns that its sites can contain content contributed or licensed by private individuals, companies or organisations, potentially protected under U.S. and international law. NLM says the user is responsible for determining and satisfying restrictions; a missing copyright notice does not prove that content is unrestricted.
3. **MeSH-specific download terms.** NLM's MeSH download page links to the NLM Terms and Conditions. Those terms state that downloading data from NLM FTP servers indicates acceptance. They require conspicuous NLM acknowledgement, prohibit implying NLM endorsement, and require redistributors either to maintain the most current version or clearly disclose that their product/service/application is not current. They include warranty/liability disclaimers and reserve NLM's ability to change machine-readable formats.
4. **No acceptance occurred.** The project has not accepted these terms. Any future FTP download must be separately approved by the user after reviewing the terms and their implications; this audit is not acceptance on the user's behalf. The public policy page and metadata review do not themselves trigger the download acceptance clause.
5. **Territorial scope.** NLM's public-domain statement is expressly framed for the United States. It does not establish worldwide public-domain status, resolve foreign database rights, or expressly grant rights in model weights or commercial LLM training. Obtain legal review before approval.
6. **Attribution and currency.** Preserve the required NLM credit, source URI, MeSH Unique Identifier, record type, production year, version/revision dates, and any record-level source/rights notes. Do not imply NLM endorsement.

## Data structure, versioning and suitability

- **Record classes:** descriptors, qualifiers and Supplementary Concept Records (SCRs). Descriptors provide main headings and are generally arranged in a numbered hierarchy; qualifiers are used with descriptors; SCRs cover selected chemicals, drugs, diseases, organisms and other concepts.
- **Entry vocabulary:** synonyms or closely related terms cross-reference preferred descriptors. Preserve the direction and record identity of each cross-reference rather than collapsing all labels into one flat synonym set.
- **Relationships:** tree numbers, broader/narrower hierarchy, descriptor-qualifier combinations, heading mappings and related-term fields are important semantic structure and should be retained.
- **Scale:** NLM's record-types page reports more than 230,000 SCR records and more than 505,000 SCR terms. These figures describe SCRs and terms, not the total count of all MeSH records or a verified count of reusable English prose.
- **Version cadence:** descriptors and qualifiers are released annually; SCRs are updated on weekdays. NLM's download page identifies 2027 production-year DTDs. XML descriptors/qualifiers are updated annually while XML SCRs are updated daily; RDF files are posted daily; MARC 21 files annually.
- **Format changes:** ASCII serialization was discontinued in January 2026, with archives available through 2025. A future pipeline should use a supported current format and pin the corresponding production-year DTD/schema.
- **Language:** MeSH terminology is primarily English, and NLM says new descriptor expressions are generally selected from common usage in English-language biomedical literature. Verify each field's language rather than assuming all labels/notes are English.
- **Corpus role:** use as a structured terminology/metadata supplement, not as a replacement for natural-language biomedical explanations. Avoid treating indexing labels as complete definitions or clinical advice.
- **Quality checks:** validate identifiers, duplicate labels, obsolete/replaced descriptors, tree membership, entry-term links, qualifier compatibility, heading mappings, missing scope notes, encoding, schema version and changes between production years. Keep historical versions distinct to prevent contradictory terminology from being merged.

## Candidate boundary

**Potential future candidate:** MeSH records and fields that are clearly NLM-produced government work, with no third-party or record-specific rights flag, using the current supported data format and preserving identifiers, hierarchy, synonyms, provenance, production year and required NLM attribution.

**Exclude:** third-party content and separately licensed UMLS source vocabularies; records with unclear provenance or restrictions; non-MeSH content bundled in other NLM products; and any data obtained through a download route before the project's explicit review and acceptance of the applicable terms.

## Operational and legal gates before any future acquisition

1. Obtain explicit user approval to review and, if approved, accept the NLM download terms before using the FTP download route.
2. Confirm the intended retrieval route and its applicable terms; do not assume the browser, API, RDF endpoint and FTP route have identical conditions.
3. Pin the 2027 production year (or another approved year), format, DTD/schema, retrieval date and exact source revision.
4. Preserve “Courtesy of the U.S. National Library of Medicine” conspicuously and retain all identifiers, version and provenance metadata.
5. Establish a refresh or staleness-disclosure policy consistent with the redistribution condition.
6. Exclude third-party material and obtain legal review of international rights, database rights, commercial LLM training, tokenisation, derivative transformations and model-weight distribution.
7. Measure the actual eligible English records and token yield; do not use SCR headline counts as an estimate of explanatory prose volume.

## Actions not taken

No MeSH browser search, RDF/SPARQL/API query, FTP access, file download, data export, sample, account action, contact, terms acceptance, permission request, acquisition, processing, tokenisation, source approval or split assignment occurred. No training, model/tokenizer, evaluation, application or infrastructure work occurred.

## Official sources reviewed

- NLM MeSH download page and supported formats/production-year DTDs: https://www.nlm.nih.gov/databases/download/mesh.html
- NLM Terms and Conditions for data downloads: https://www.nlm.nih.gov/databases/download/terms_and_conditions.html
- NLM Web Policies — copyright and attribution: https://www.nlm.nih.gov/web_policies.html
- MeSH Record Types and hierarchy: https://www.nlm.nih.gov/mesh/intro_record_types.html
- Introduction to MeSH and version cadence: https://www.nlm.nih.gov/mesh/introduction.html
- MeSH RDF resource: https://id.nlm.nih.gov/mesh/

## Research conclusion

MeSH is a **HIGH-PRIORITY CONDITIONAL** source for structured biomedical terminology, but the NLM FTP terms create an explicit acceptance gate. The project's no-acceptance/no-acquisition rule remains in force. Do not download or query the service as part of this audit. No source is approved for acquisition or training.
