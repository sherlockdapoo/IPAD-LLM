# NCI Dictionary of Cancer Terms — rights and corpus-suitability audit

**Audit date:** 2027-01-02  
**Source number:** 437  
**Scope:** English text entries in the National Cancer Institute (NCI) Dictionary of Cancer Terms. This audit does not cover NCI graphics, audio pronunciations, logos, trademarks, linked external websites, or the broader cancer.gov website as a whole.

## Executive disposition

**HIGH-PRIORITY CONDITIONAL candidate for a narrow English biomedical terminology and explanatory-definition supplement; HOLD acquisition and training pending record-level rights, provenance and currency checks plus legal review.**

The NCI Dictionary landing page states that it contains 9,416 cancer- and medicine-related terms. Entries include a term, sometimes a pronunciation guide, a definition and alternate names. The dictionary is potentially useful for biomedical vocabulary, acronym expansion, concept descriptions and synonym relationships. NCI's reuse policy states that, unless otherwise indicated, all text within NCI products is free of copyright and may be reused without permission, with credit to the National Cancer Institute. That is substantially clearer than a generic website disclaimer, but the “unless otherwise indicated” qualification and NCI's separate rules for graphics and trademarks still require component-level filtering.

This is a specialised terminology supplement, not a general biomedical textbook or clinical decision resource. It should not be used to imply that definitions are current clinical guidance or personalised medical advice.

## Rights and provenance evidence

1. **Text reuse policy.** NCI states that text within NCI products is free of copyright and may be reused without permission unless otherwise indicated. NCI requires source credit and, for digital reproduction, asks users to link to the original product using its title.
2. **Separate graphics rights.** NCI graphics are a mixture of copyright-free and privately copyrighted material. Private-sector designer credits indicate that permission must be obtained directly from the rights holder. NCI-credited graphics are copyright-free, but this audit excludes graphics entirely.
3. **Logo and trademark restrictions.** The NCI logo and PDQ trademark may be used only in reproductions of original, wholly unchanged NCI products. They must not be included in extracted text or used to imply endorsement.
4. **External links.** NCI says it cannot authorise reuse of copyrighted materials on linked external websites. Any external source linked or named by a dictionary entry remains separately rights-controlled.
5. **Attribution and versioning.** Preserve the dictionary title, NCI as publisher/source, canonical entry URL, term heading, alternate names, definition, any applicable “also called” relationships, retrieval date and visible update/version metadata. The policy's example attribution pattern should be followed, linking the original NCI product by title.
6. **Commercial training and international rights.** The reviewed NCI policy grants broad text reuse but does not expressly discuss LLM training, tokenisation, model weights or international database rights. Legal review is still required before corpus approval, particularly for transformations and downstream distribution.

## Corpus suitability and quality

- The dictionary page reports 9,416 terms, making this a meaningful but specialised vocabulary source.
- Entries are structured around a canonical term and explanatory definition, with optional pronunciation guides and alternate names. This is useful for term-to-definition and synonym learning.
- Preserve entry boundaries and alternate-name links; do not merge adjacent entries or detach synonyms from their canonical concepts.
- Exclude audio, images, graphics, logos, site navigation and other non-text page elements.
- Exclude any entry or embedded component carrying a separate rights notice or unclear third-party provenance.
- Apply a medical-content currency review. Definitions may describe investigational substances, brand-name products, historical terminology or treatment indications that can change. Preserve retrieval/version dates and do not treat the dictionary as a current clinical guideline.
- Check for duplicate entries, spelling/encoding anomalies, stale names, broken links, inconsistent alternate-name relationships and accidental page-navigation text.
- Retain the source's own uncertainty and temporal wording; do not silently rewrite definitions or convert them into treatment recommendations.
- A dictionary of this size is a supplementary lexical resource. It cannot replace broad, rights-cleared scientific prose, and its specialist domain coverage should be explicitly represented in corpus metadata.

## Candidate boundary

**Potential future candidate:** English text-only dictionary entries demonstrably published as NCI text, with no contrary item-level notice, preserved NCI attribution and original entry URL. Keep canonical terms, definitions and alternate names together.

**Exclude:** graphics, audio, NCI logo, PDQ trademark, third-party linked content, entries/components with contrary rights notices, and any material whose provenance cannot be established. Do not automatically include every cancer.gov page merely because it is hosted on the NCI domain.

## Operational and legal gates before any future acquisition

1. Establish an authorised, documented method for enumerating dictionary entries; the public page and widget do not by themselves establish bulk-export permission.
2. Capture exact entry URLs, titles, retrieval timestamps, visible version/update metadata and any item-specific rights statements.
3. Preserve attribution and original-product links as corpus metadata.
4. Exclude graphics/audio and any third-party or separately restricted material.
5. Run medical-content currency and factual-quality review, with special attention to investigational agents, brand names and changing treatment descriptions.
6. Obtain legal review of commercial LLM training, tokenisation/transformations, model weights, international rights and database rights before final approval.
7. Measure the actual eligible English text count and token yield; the 9,416-term headline count is not a verified count of independently reusable records.

## Actions not taken

No dictionary widget interaction, entry enumeration, API call, export, sample, download, account action, contact, permission request, licence acceptance, acquisition, processing, tokenisation, source approval or split assignment occurred. No training, model/tokenizer, evaluation, application or infrastructure work occurred.

## Official sources reviewed

- NCI Dictionary of Cancer Terms: https://www.cancer.gov/publications/dictionaries/cancer-terms
- NCI Reuse of Information Policy: https://www.cancer.gov/policies/copyright-reuse
- NCI Disclaimer of Endorsement and Liability: https://www.cancer.gov/policies/disclaimer

## Research conclusion

The NCI Dictionary is a **HIGH-PRIORITY CONDITIONAL** source for a narrow biomedical terminology supplement because NCI's explicit text-reuse policy is broad and the dictionary has a defined term/definition structure. The candidate remains subject to “unless otherwise indicated” item-level checks, text-only extraction, attribution, currency review, international rights analysis and legal review of commercial LLM training and model weights. No source is approved for acquisition or training.
