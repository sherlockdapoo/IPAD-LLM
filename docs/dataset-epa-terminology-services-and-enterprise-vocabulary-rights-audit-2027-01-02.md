# EPA Terminology Services and EPA Enterprise Vocabulary — rights and corpus-suitability audit

**Audit date:** 2027-01-02  
**Source number:** 436  
**Scope:** EPA-hosted terminology, glossary definitions, acronyms, scope notes and vocabulary relationships. This audit does not cover EPA's general website, publications archive, educational pages, geospatial datasets or third-party linked resources.

## Executive disposition

**CONDITIONAL discovery source for a narrowly filtered English environmental/scientific terminology supplement; HOLD acquisition and training pending record-level rights checks and legal review.**

EPA's Terminology Services help page describes term/acronym search, vocabulary catalogues and taxonomies. It describes the EPA Enterprise Vocabulary as scientific, technical and regulatory terminology with definitions, provenance and relationships. The same page expressly states that Terminology Services and the EPA Enterprise Vocabulary are U.S. Government works in the public domain within the United States, and that most terms have no copyright restrictions. It also says that copyright-restricted items will be noted and requires source acknowledgement. This is materially more specific than the general EPA website disclaimer, but it is not a blanket commercial-training grant or an assurance that every individual definition is EPA-authored.

The potential value is narrow: environmental, scientific and regulatory vocabulary, acronym expansion, definitions, preferred terms and semantic relationships. It is a supplemental lexical resource, not a general-purpose prose corpus and not a substitute for long-form training text.

## Rights evidence and limitations

1. **Specific terminology notice.** EPA's Terminology Services help page states that these terminology resources are U.S. Government works in the public domain within the United States; most terms have no copyright restrictions; any copyright is to be noted; and reproduced material should acknowledge Terminology Services and/or EPA Enterprise Vocabulary and the website.
2. **Definition-level provenance.** EPA says some definitions carry bracketed source citations and that these citations must not be removed or modified. A source citation is not itself a reuse licence. Definitions attributed to external standards bodies, publishers, agencies or other third parties must be excluded unless their own rights are independently cleared.
3. **Scope of legal effect.** The specific notice expressly describes public-domain status within the United States. It does not by itself resolve copyright or database rights in other jurisdictions, the treatment of model training/tokenisation, or rights in resulting model weights. The project must not infer a worldwide commercial training grant from U.S. public-domain status.
4. **General EPA disclaimer is more restrictive/ambiguous.** EPA's general website disclaimer says EPA-hosted documents may be used for non-commercial, scientific and educational purposes, while commercial use may be protected under U.S. and foreign copyright law; individual documents may have different conditions. It also states that the disclaimer catalogue applies to a particular work only where incorporated by direct reference or hyperlink. The specific terminology page is therefore the relevant item-level notice for this narrow source, but the general disclaimer reinforces the need not to generalise from the EPA domain to all EPA content.
5. **No official regulatory authority.** EPA says the definitions do not constitute the Agency's official use of terms for regulatory purposes and should not replace terminology in federal legal documents. Preserve this limitation as metadata where appropriate; do not train the corpus as if every definition were authoritative law.
6. **Attribution.** Preserve the vocabulary name, EPA attribution, original URL, term identifier/URI where available, definition text, scope note, preferred-term and relationship fields, source citations, and retrieval/version date. Do not remove bracketed citations.

## Corpus suitability and quality

- Prefer concise, well-formed English definitions and acronym expansions with clear EPA vocabulary ownership and no third-party source attribution.
- Retain term-to-definition and broader/narrower/related-term relationships as structured metadata; do not flatten hierarchy in a way that destroys semantic context.
- Keep separate vocabulary identifiers and provenance. Avoid treating identical labels from different vocabularies as duplicates without checking definition and context.
- Exclude terms with explicit copyright notices, third-party definitions, ambiguous source lineage, non-English content unless separately scoped, user comments, account-only material, external linked resources, images, logos and site chrome.
- Validate encoding, malformed markup, empty definitions, duplicate concepts, cyclic or broken relationships, stale terminology, and extraction fidelity before any future acquisition.
- The EPA help page says not all terms/acronyms have definitions; missing definitions must remain missing rather than being generated or inferred.
- This is a small terminology supplement. It is not expected to provide the volume, discourse diversity or long-context examples needed for core language-model pretraining.

## Candidate boundary

**Potential future candidate:** only individual English terminology records in Terminology Services / EPA Enterprise Vocabulary for which (a) the record is clearly part of the named EPA vocabulary, (b) no copyright restriction is noted, (c) no external source citation indicates third-party text requiring separate clearance, and (d) all required provenance and attribution can be preserved.

**Exclude:** EPA general web pages and educational lesson plans under the broad disclaimer absent a distinct compatible item-level licence; third-party definitions; externally sourced standards text; restricted vocabulary items; media/logos; user-generated content; linked non-EPA material; and records with unresolved rights.

## Operational and legal gates before any future acquisition

1. Obtain a record-level inventory through an explicitly permitted public interface; do not assume the help page itself grants bulk-export rights.
2. Record the vocabulary identifier, term identifier, exact definition, source citations, copyright flags, language, source URL, retrieval timestamp and available version metadata.
3. Preserve EPA attribution and all bracketed source citations exactly.
4. Exclude every record with an explicit restriction or uncleared third-party provenance.
5. Obtain legal review of the U.S.-only public-domain statement, international rights, database rights, commercial LLM training, transformations/tokenisation and model-weight distribution.
6. Measure the resulting eligible English-record count and quality before assigning any role in a dataset plan.

## Actions not taken

No terminology search, vocabulary query, API call, export, record retrieval, sample, download, account action, contact, permission request, licence acceptance, acquisition, processing, tokenisation, source approval or split assignment occurred. No training, model/tokenizer, evaluation, application or infrastructure work occurred.

## Official sources reviewed

- EPA Terminology Services help and Terms of Use / Citing Terms & Definitions: https://sor.epa.gov/sor_internet/registry/termreg/searchandretrieve/help/
- EPA Disclaimers — Copyright Status and applicability note: https://www.epa.gov/web-policies-and-procedures/epa-disclaimers
- EPA Learning and Teaching about the Environment (discovery context only; not rights clearance for linked educational resources): https://www.epa.gov/students

## Research conclusion

EPA Terminology Services is a **CONDITIONAL, narrow lexical-resource lead**, not approval to ingest EPA website content generally. The specific public-domain statement is useful for U.S. rights screening, but record-level third-party exclusions, international scope, commercial training and model-output questions remain unresolved. No source is approved for acquisition or training.
