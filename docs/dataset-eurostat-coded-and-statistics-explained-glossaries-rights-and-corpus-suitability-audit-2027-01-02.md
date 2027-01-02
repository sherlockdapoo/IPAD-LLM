# Eurostat CODED and Statistics Explained Glossaries — rights and corpus-suitability audit

**Audit date:** 2027-01-02  
**Source number:** 445  
**Scope:** Eurostat's Concepts and Definitions Database (CODED), the English Statistics Explained glossary and its thematic glossaries, and the related official Eurostat copyright/reuse policy. This is a policy-and-catalogue audit only. It does not cover Eurostat statistical observations, microdata, external glossaries, non-Eurostat source definitions, or any downloadable records.

## Executive disposition

**HIGH-PRIORITY CONDITIONAL candidate for an English official-statistics, statistical-methods, economic, social, environmental and sectoral terminology supplement; HOLD acquisition and training pending record-level provenance, individual-document rights checks, version/schema review and legal review of LLM-training/model-weight use.**

Eurostat's CODED database is described as a repository of comprehensive variable, concept and terminology definitions used within the European Statistical System (ESS). Its stated purposes include consistent interpretation, standardisation, harmonisation and identification of definitional inconsistencies. Eurostat says CODED is available for download through the Euro SDMX Registry to all users. The separate Statistics Explained glossary contains short definitions for statistical and general terms used in its articles, with thematic sub-glossaries covering areas such as national accounts, prices, balance of payments, environment, energy, population, transport, industry, agriculture and services.

This offers strong potential coverage and a useful distinction between formal ESS concepts/metadata and reader-oriented explanatory definitions. The source boundary must keep those two layers separate. Eurostat's current reuse policy provides a clear route for much EU-owned editorial content and statistical metadata, but it also sets important exceptions for third-party material, non-Eurostat-origin content, co-publications and some country/trade data. The Statistics Explained service was temporarily unavailable during this audit window (announced 23 December through 4 January), so individual glossary entries and current page-level notices could not be inspected. This audit therefore does not establish item-level rights or current record counts.

## Rights and provenance evidence

1. **EU-owned editorial content.** Eurostat's current copyright notice says editorial content on the website owned by the EU is licensed under Creative Commons Attribution 4.0 International (CC BY 4.0). Reuse requires acknowledgement of the source and an indication of changes. Additional rights may be needed where material depicts identifiable private individuals or includes third-party works.
2. **Statistical data, metadata and publications.** Eurostat authorises commercial and non-commercial reuse of statistical data, metadata, publications and other dissemination tools published on its website, provided the source is acknowledged. The policy implements European Commission Decision 2011/833/EU.
3. **Individual notices take precedence.** Eurostat says the general principles may be subject to conditions in individual copyright notices and advises users to inspect the copyright information on each document. The general site policy must not be treated as a blanket clearance of every record or component.
4. **Third-party material.** The general permission does not extend to identifiable third-party copyright material, including photographs and illustrations. Such rights must be cleared from the relevant holder. Exclude third-party prose, figures, illustrations, images and embedded content unless independently licensed.
5. **Logos and trademarks.** Logos and trademarks are excluded from the general reuse permission, except when included as an integral part of an unchanged Eurostat publication. Exclude logos, insignia and branding from any training corpus.
6. **Changes and transformations.** For translations or modifications to data/text, Eurostat requires changes to be clearly disclosed to end users and a disclaimer that Eurostat is not responsible for the modified material. The legal implications of dataset transformation, tokenisation, training and model-weight distribution should be reviewed rather than assuming these policy conditions are automatically satisfied by model training.
7. **Commercial-use exceptions.** The policy identifies categories that may be reused non-commercially but not commercially, including data identified as originating from sources other than Eurostat; publications/documents whose copyright belongs partly or fully to other organisations; and data for countries outside EU Member States, EFTA Member States and official EU acceding/candidate countries. It also identifies specific trade-data exceptions concerning Liechtenstein, Switzerland and Austria. These exceptions matter if glossary entries reproduce data-derived tables or examples; exclude such components from a commercial candidate unless separately cleared.
8. **CODED authorship and contribution lineage.** The CODED description establishes its role and access route but does not, on the reviewed page, establish that every definition was authored solely by Eurostat or carries identical rights. Record-level originating institution, source standard, contributor and licence must be retained and checked.
9. **LLM-specific and territorial questions.** The reviewed policy authorises broad reuse of covered EU-owned editorial material and metadata, but does not expressly discuss commercial LLM training, text-and-data mining, tokenisation, derived training corpora or model-weight distribution. CC BY 4.0 is an international licence, but any database-right, contributor-right and downstream distribution questions still require legal review for the exact material and intended use.

## Corpus suitability and quality

### CODED

- CODED is intended to hold definitions of key terminology and concepts used within the ESS, including variables, concepts and terminology.
- Its goals explicitly include harmonisation, standardisation, consistent interpretation and surfacing definitional inconsistencies.
- The database is available through the Euro SDMX Registry. No registry search, API call, download or record retrieval was performed in this audit.
- Preserve stable concept/variable identifiers, labels, definitions, context, originating statistical domain, source institution, relationships, version/release metadata, language and any SDMX structure/schema identifiers.
- Do not collapse definitions that share a label but differ by statistical domain, population, unit, reference period, methodology or legal basis.
- Distinguish normative or regulatory definitions from explanatory definitions and from locally maintained metadata.
- Validate source lineage, duplicate concepts, deprecated identifiers, changed definitions, missing relationships, language status, encoding and schema evolution.

### Statistics Explained glossary

- Eurostat describes the glossary as containing short definitions of statistical and other terms used in Statistics Explained articles.
- Thematic glossaries include multiple statistical areas and are intended to clarify terms used in the articles. This can provide broad explanatory coverage alongside CODED's structured metadata.
- The tutorial describes an English “mother” version and language-specific derived versions; keep English original records separate from translations and machine translations.
- Statistics Explained is an editorial resource and glossary entries may be linked to articles, statistical indicators, external sources or legal definitions. Preserve each entry's canonical URL, source article, topic, cross-references and revision/retrieval dates.
- The tutorial and glossary pages could not be inspected live during this audit because Eurostat announced a temporary Statistics Explained service interruption from 23 December until 4 January. Search-indexed catalogue evidence was used only to identify the resource structure; it is not a substitute for a fresh page-level review after service restoration.
- Do not assume all glossary definitions are formal ESS definitions. Eurostat's tutorial describes the ESS glossary as user-oriented and intended to help readers understand articles, rather than as a repository of official/legal definitions.
- Exclude article body text, data tables, charts, images, maps, navigation, external linked content and third-party material unless those components are separately assessed and cleared.

## Candidate boundary

**Potential future candidate:** English CODED records and English Statistics Explained glossary entries that have clear Eurostat/ESS provenance, an identifiable source institution, no conflicting item-level rights notice, and a versioned/traceable definition. Keep CODED structured records and Statistics Explained editorial definitions as separate corpus families.

**Exclude:** third-party definitions or illustrations; records with unresolved source/licence lineage; non-Eurostat-origin or co-published material subject to commercial-use restrictions; logo/trademark content; restricted country/trade data or examples; unverified translations; and any item whose individual notice conflicts with the general reuse policy.

## Operational and legal gates before any future acquisition

1. Revisit the Statistics Explained site after its announced service interruption ends; verify the current glossary/tutorial, thematic index, entry pages and page-level copyright notices.
2. Inspect the Euro SDMX Registry's CODED catalogue metadata without accepting any additional terms; identify the exact release, file format, schema, version and record-level provenance before any download is considered.
3. Confirm whether each CODED record is authored/maintained by Eurostat or another ESS institution, and record the originating institution and source licence.
4. Keep CODED records and Statistics Explained glossary entries separate, with distinct source identifiers and versioning.
5. Preserve stable identifiers, labels, definitions, context, relationships, source institution, exact URLs, language, version and retrieval timestamp.
6. Exclude third-party content, logos, externally sourced definitions, co-publication content and any commercially restricted country/trade data or examples.
7. Retain Eurostat attribution and record all modifications as required by the applicable notice; obtain legal review of how attribution/change-disclosure requirements apply to a training corpus and model outputs.
8. Obtain legal review of commercial LLM training, text-and-data mining, database rights, contributor rights, tokenisation/transformations and model-weight distribution.
9. Measure eligible English record counts and token yield only after separately approved acquisition and provenance validation.

## Actions not taken

No CODED registry search, API call, record enumeration, export, download, sample retention, glossary interaction, account action, contact, permission request, licence acceptance, acquisition, processing, tokenisation, source approval or split assignment occurred. Only official policy/catalogue pages and search-indexed official descriptions were reviewed for rights and scope. No training, model/tokenizer, evaluation, application or infrastructure work occurred.

## Official sources reviewed

- Eurostat Copyright notice and free re-use of data: https://ec.europa.eu/eurostat/help/copyright-notice
- Eurostat Concepts and definitions (CODED): https://ec.europa.eu/eurostat/en/web/metadata/concepts-definitions
- Statistics Explained: About: https://ec.europa.eu/eurostat/statistics-explained/index.php?title=Statistics_Explained:About
- Statistics Explained Tutorial: ESS glossary: https://ec.europa.eu/eurostat/statistics-explained/index.php?title=Tutorial:ESS_glossary
- Statistics Explained Thematic glossaries: https://ec.europa.eu/eurostat/statistics-explained/index.php?title=Thematic_glossaries
- European Commission Decision 2011/833/EU on the reuse of Commission documents: https://eur-lex.europa.eu/eli/dec/2011/833/oj

## Research conclusion

Eurostat CODED and Statistics Explained glossaries are a **HIGH-PRIORITY CONDITIONAL** candidate for broad English official-statistics and statistical-methods terminology. The current Eurostat policy expressly provides CC BY 4.0 for EU-owned editorial content and commercial/non-commercial reuse for covered statistical data and metadata with attribution, while listing important third-party, non-Eurostat, co-publication, country and trade exceptions. CODED's record-level lineage must be verified, and Statistics Explained page-level review must be repeated after the temporary outage. Legal review is still required for LLM training, transformations, database/contributor rights and model-weight distribution. No source is approved for acquisition or training.


## 2027-01-02 Eurostat service-availability recheck

The official Eurostat CODED concepts-and-definitions page remains available and continues to describe CODED as the ESS repository for variable, concept and terminology definitions, with the Euro SDMX Registry as the public download route. However, opening the official registry concept-scheme endpoint during this recheck redirected to Eurostat's temporary-shutdown notice, which states that the affected service is unavailable from 23 December through 4 January. Eurostat's current maintenance/help notices separately confirm that Statistics Explained and Census Hub are unavailable over the same period.

A search-indexed registry page had previously displayed a CODED2 concept scheme entry, but that cached result was not treated as a current registry response or as evidence of the current CODED release/schema. No current CODED2 version, record count, export schema, or record-level rights/provenance was verified. No registry interaction beyond opening the landing endpoint occurred; no search, export, API request, record retrieval or download was performed.

**Disposition unchanged:** CODED remains HIGH-PRIORITY CONDITIONAL pending a current registry release/schema and record-level originating-institution/source-rights review. Statistics Explained remains HOLD for page-level review until service restoration; recheck after 4 January rather than relying on cached search snippets.
