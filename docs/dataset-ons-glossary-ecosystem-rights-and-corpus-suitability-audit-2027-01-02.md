# Office for National Statistics (ONS) Glossary Ecosystem — rights and corpus-suitability audit

**Audit date:** 2027-01-02  
**Source number:** 446  
**Scope:** English ONS glossary sections and glossary pages embedded in ONS bulletins, statistical articles, methodology publications, quality and methods information, and user guides. This audit excludes raw statistical datasets, microdata, personal data, images, external linked resources and non-ONS source material.

## Executive disposition

**HIGH-PRIORITY CONDITIONAL candidate for English official-statistics, demography, labour-market, economic, social, health, geography and statistical-methods terminology; HOLD acquisition/training pending page-level OGL marking, authorship/provenance, third-party exclusions, versioning and legal review.**

ONS does not present one single authoritative, comprehensive glossary hub. Its terminology is distributed across statistical publications and methodology products. The ONS Service Manual states that methodology pages can contain glossaries (concepts and definitions), and that topic-specific glossary pages can be linked from bulletins and articles. Bulletin guidance recommends short, plain-English glossary definitions for terms used in analysis. This creates a potentially useful corpus of definitions in context, but it is heterogeneous and requires record-level selection.

The ONS Terms and Conditions page, last updated 8 May 2026, says most ONS website content is Crown copyright and published under the Open Government Licence (OGL), subject to exemptions. ONS specifically excludes some photographs, illustrations and videos licensed from third parties. OGL 3.0 permits copying, distributing, adapting and commercial and non-commercial use of information expressly made available under the licence, subject to attribution and other conditions. The source should therefore be treated as a strong candidate only where each glossary section/page is clearly ONS content covered by OGL and has no conflicting notice or third-party contribution.

## Rights and provenance evidence

1. **ONS default reuse policy.** ONS Terms and Conditions (updated 8 May 2026) state that most website content is Crown copyright and published under OGL. The same page says most content is available under OGL but identifies exceptions. This is not a blanket grant for every component on every page.
2. **OGL 3.0 permissions.** The National Archives' OGL 3.0 states that information expressly made available under the licence may be copied, published, distributed, transmitted, adapted and exploited commercially or non-commercially. The licence is worldwide, royalty-free, perpetual and non-exclusive.
3. **Attribution and integrity.** OGL requires acknowledgement of the source and any attribution statement specified by the information provider, with a link to the licence where possible. Users must not use the information in a way that suggests official status or that the licensor endorses the user or their use; users must not mislead others or misrepresent the information. Where information is adapted, changes must be identified as required by the licence.
4. **Third-party visual material.** ONS explicitly states that some photographs, illustrations and videos are subject to third-party licences and are not covered by OGL. Exclude all visual/media assets and any separately credited third-party content unless independently licensed.
5. **Other OGL exclusions.** The National Archives' OGL guidance excludes personal data, third-party rights and other material not expressly made available under the licence. Exclude personal data and any material identified as third-party or otherwise outside OGL.
6. **External links.** ONS states that it does not control or endorse external websites linked from its site. External sources and definitions hosted elsewhere require separate terms and rights review.
7. **Distributed glossary authorship.** The ONS service manual describes page structures, not a universal author/rights grant for every glossary entry. A definition may refer to legislation, international statistical standards, another government department or a third-party source. Preserve the exact ONS page, author/publisher, topic, source references, visible copyright notice and OGL marking.
8. **No endorsement.** ONS requires permission if a site claims association with or endorsement by ONS. Dataset and model documentation must not imply ONS endorsement.
9. **LLM training and model distribution.** OGL 3.0 is a broad commercial reuse licence, but the reviewed ONS and OGL pages do not expressly discuss LLM training, text-and-data mining, tokenisation, derived training corpora or model-weight distribution. Legal review should confirm attribution, adaptation/change disclosure, database rights and downstream model distribution for the intended use.

## Corpus suitability and quality

- ONS glossary sections are designed to clarify technical terms used in statistical analysis and publications, often in plain English.
- Methodology pages can contain concept/definition glossaries, while user guides may include a glossary alongside methods, topic data, strengths and limitations.
- Bulletin guidance recommends concise definitions and encourages selecting terms most relevant to the analysis. This supports contextualised terminology but means definitions are scattered and topic-specific.
- The ONS Service Manual notes that some older bulletin/article content is being migrated to a new statistical-article content model. Page structures and glossary locations may therefore vary across legacy and transformed publications.
- Preserve the definition together with topic, statistical measure, population, unit, reference period, methodology and source article where these affect meaning.
- Distinguish current definitions from superseded terms, historical classifications and legacy methodology. Capture publication date, last-updated date, edition/version and retrieval timestamp.
- Avoid deduplicating terms based only on identical labels; definitions may differ across surveys, datasets, geographies or statistical methods.
- Exclude whole bulletin/article bodies unless separately audited. This candidate is specifically for glossary sections and definitions, not indiscriminate extraction of ONS publications.
- Exclude raw data tables, charts, images, maps, logos, navigation, personal data, contact details, third-party text and external links unless separately cleared.
- Validate source attribution, duplicates, stale definitions, broken cross-references, inconsistent units, encoding, missing context and version drift.

## Candidate boundary

**Potential future candidate:** English glossary sections and standalone glossary pages authored/published by ONS and expressly covered by OGL, with clear page-level attribution and no third-party or personal-data content. Keep each definition attached to its topic, methodology and source publication.

**Exclude:** pages/components with contrary rights notices; non-ONS and third-party definitions; third-party images/media; personal data; external linked content; logos; and any page where OGL applicability or contributor provenance cannot be established.

## Operational and legal gates before any future acquisition

1. Build an allowlist of exact ONS glossary pages and glossary sections; do not treat the entire ONS site as one corpus.
2. Verify that each selected page/component is expressly covered by OGL and has no conflicting individual copyright statement.
3. Record source page, exact glossary heading/section, title, definition, topic, publication type, author/publisher, date, last-updated date, retrieval timestamp, attribution and licence version.
4. Retain methodological context, survey/population/measure qualifiers, source references and cross-links.
5. Exclude third-party material, personal data, images/media, logos, external linked resources and non-ONS content.
6. Preserve the OGL attribution statement and licence link; record transformations and obtain legal review of change-disclosure requirements in a training/model-output context.
7. Obtain legal review of commercial LLM training, text-and-data mining, database rights, contributor rights, tokenisation, derived datasets and model-weight distribution.
8. Measure eligible English glossary-entry counts and token yield only after separately approved acquisition and provenance validation.

## Actions not taken

No ONS glossary enumeration, search interaction, API call, export, download, sample retention, account action, contact, permission request, licence acceptance, acquisition, processing, tokenisation, source approval or split assignment occurred. Official terms and service-manual pages were reviewed for rights and corpus structure only. No training, model/tokenizer, evaluation, application or infrastructure work occurred.

## Official sources reviewed

- ONS Terms and Conditions: https://www.ons.gov.uk/help/terms-conditions
- The National Archives Open Government Licence v3.0: https://www.nationalarchives.gov.uk/doc/open-government-licence/version/3/
- ONS Service Manual — Content types: Bulletins: https://service-manual.ons.gov.uk/content/content-types/bulletins
- ONS Service Manual — Content types: Methodology: https://service-manual.ons.gov.uk/content/content-types/methodology
- ONS guide to labour-market statistics (illustrative glossary content): https://www.ons.gov.uk/employmentandlabourmarket/peopleinwork/employmentandemployeetypes/methodologies/aguidetolabourmarketstatistics

## Research conclusion

The ONS glossary ecosystem is a **HIGH-PRIORITY CONDITIONAL** candidate for English official-statistics terminology. ONS's current terms say most site content is Crown copyright published under OGL, and OGL 3.0 permits commercial reuse and adaptation of information expressly covered by the licence. The source is distributed across publications and methodology pages, so each glossary component needs page-level OGL, authorship and provenance checks. Third-party assets/content, personal data, external links and contrary notices must be excluded. Legal review is still required for training transformations and model-weight distribution. No source is approved for acquisition or training.


## 2027-01-02 ONS glossary architecture and CMS-transition recheck

The current ONS Service Manual provides a more specific description of where definitions live:

- Bulletin guidance says a bulletin glossary should contain three to six relevant terms, with each definition up to 50 words. This is a short, publication-contextualised layer rather than a comprehensive terminology database.
- Methodology guidance explicitly lists glossaries (concepts and definitions) as a methodology page type. It says a glossary page is a collection of topic-specific definitions that can be linked from bulletins and articles to avoid repetition.
- New supporting methodology articles and quality/methods guides use a central ONS glossary in the Wagtail CMS, with definitions reused across publications. The guidance distinguishes older Florence-CMS content, where definitions must still be supplied within each publication, from the new centralised approach.
- The transformation programme is ongoing: new methodology publications have used the new content types since the end of April 2026, while transformed existing methodology publications are planned for publication in Wagtail during 2027. Older and newer publication structures will therefore coexist during migration.

This changes the future discovery boundary: treat central glossary entries and legacy page-embedded definitions as potentially duplicated representations, not independent examples. Preserve central term identity/key, source page, topic, definition revision, publication version and whether a definition is centrally sourced or locally supplied. Do not count repeated reuse of one central definition across several pages as independent unique definitions. The public guidance does not identify a standalone, versioned public export/API for the Wagtail glossary, so its inventory, schema, revision history and item-level attribution remain unverified.

The current ONS Terms and Conditions page still reports 8 May 2026 as its last update and says most ONS content is under OGL, with exemptions for specified third-party material. No glossary page, central glossary entry, export, API or data payload was accessed in this recheck.

**Disposition unchanged:** HIGH-PRIORITY CONDITIONAL / HOLD pending exact page/entry OGL applicability, central-versus-legacy lineage, source attribution, third-party exclusions and legal review. No source approved or acquired.
