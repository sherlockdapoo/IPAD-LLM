# The Carpentries Glosario — rights and corpus-suitability audit

**Audit date:** 2027-01-02  
**Source number:** 456  
**Scope:** The Carpentries Glosario repository, its structured `glossary.yml` master dataset, the repository-specific `LICENSE.md`, and The Carpentries' public description of Glosario. This audit excludes instructional lesson bodies, contributor videos, website assets, external linked sources and any third-party content not licensed by its rights holder.

## Executive disposition

**HIGH-PRIORITY CONDITIONAL candidate for English computing, data-science and data-engineering terminology, with a valuable multilingual extension; HOLD acquisition/training pending record-level source provenance, translation-quality and contributor-rights validation.**

Glosario is an open, multilingual glossary of computing and data-science terms maintained by The Carpentries. The repository identifies `glossary.yml` as the master copy and stores entries in a machine-readable structure. Each entry can have a unique slug, related-term references, and one or more language sections identified by ISO 639 language codes. A language section includes the term, optional acronym and definition; definitions may contain local cross-links and external source links. This structured format is useful for retaining term relationships and multilingual alignment without flattening the data.

The repository's own LICENSE.md states that the work is licensed under Creative Commons Attribution 4.0 International (CC BY 4.0), which permits sharing and adapting for any purpose, including commercial use, subject to attribution and change indication. The Carpentries' public project announcement also describes Glosario as available under a Creative Commons Attribution licence and highlights its machine-readable YAML format. The rights position is therefore promising, but the repository's community contributions, translations and external source links still require item-level provenance and quality review.

## Rights and provenance evidence

1. **Repository-specific licence.** The `carpentries/glosario` repository contains a dedicated `LICENSE.md` stating that the work is licensed under CC BY 4.0. It permits sharing and adaptation, including commercial use, provided appropriate attribution, a licence link and an indication of changes are supplied and no endorsement is implied.
2. **Carpentries website policy.** The Carpentries' own licence page states that, unless specified otherwise, its website text is CC BY 4.0 and that adaptation and commercial reuse are permitted with attribution. It separately states that images remain under their original creators' copyright unless otherwise specified.
3. **Project-specific confirmation.** The Carpentries' Glosario announcement describes the glossary itself as available under a Creative Commons Attribution licence and says its content is stored in structured plain-text YAML for machine readability. This supports treating the glossary data as distinct from the repository's software code and website assets.
4. **Contributor rights.** The repository is community-maintained and credits contributors for writing, reviewing, discussion and translation. The CC BY 4.0 repository licence is the project's published licence, but future acquisition should preserve the repository revision and check for any entry-level third-party attribution or rights notice.
5. **External-source definitions.** The repository schema allows definitions to link to outside sources. A contributor's inclusion of a link does not license the linked source text. Exclude any definition copied from a third-party source where the contributor/project does not have rights to license it under CC BY 4.0, unless the source's own licence permits the intended use.
6. **Translations.** Glosario accepts contributions in multiple languages, and translation contributions are credited. The CC BY 4.0 licence permits adaptations, but translation accuracy and source-language lineage are quality issues. Preserve the language code, source/target language relationship, contributor credit where available, and whether a translation is human-reviewed or otherwise labelled.
7. **Attribution and changes.** CC BY 4.0 requires appropriate credit, a licence link and indication of changes. Preserve The Carpentries attribution, the repository/version reference and any contributor/source attribution. Do not imply endorsement by The Carpentries or its contributors.
8. **Software and assets.** The Carpentries website licence page separately identifies MIT licensing for software and excludes trademarks/logos. The repository's glossary data is governed by its own CC BY 4.0 notice; do not assume that this grants rights to logos, contributor portraits, videos or other assets.
9. **LLM-specific questions.** CC BY 4.0 permits commercial reuse and adaptation, but the reviewed project policy does not expressly discuss LLM training, tokenisation, derived corpora or model-weight distribution. Legal review should confirm attribution and change-notice implementation in the training and model-release context.

## Corpus suitability and quality

- The glossary is directly relevant to computing, data science and data engineering education.
- Its machine-readable YAML structure separates unique slug, related-term references, language code, term, acronym and definition. Preserve these fields as structured metadata.
- The repository supports many languages, including English, Spanish, French, German, Japanese, Korean, Portuguese, Chinese and several African languages. Use English entries as the primary candidate and keep each additional language as a separate aligned subset.
- The schema permits multiple languages per entry and related-term references. This can support cross-language alignment and concept graph construction, provided translation provenance and quality are validated.
- The glossary is community-contributed and actively maintained. Pin a specific repository commit or Zenodo release/DOI snapshot; do not use a floating `main` branch as a reproducible dataset version.
- Definitions can include local links to other glossary entries and external source links. Preserve internal relations and external source metadata; do not automatically ingest external linked pages.
- The repository is an educational glossary, not a comprehensive technical specification. Definitions may be concise, simplified or context-dependent. Retain the original source scope and do not treat every entry as a normative definition.
- Validate spelling, duplicate slugs, language-code correctness, incomplete translations, stale terms, contradictory definitions, broken cross-links, markup extraction and missing source provenance.
- The GitHub contributor list includes a large community. Where contributor attribution is available, preserve it in source metadata rather than discarding it during normalisation.

## Candidate boundary

**Potential future candidate:** The English `glossary.yml` records and any explicitly reviewed language subsets from a pinned Glosario release, retaining slug, language, term, acronym, definition, related-term references, external source metadata, repository/DOI version and CC BY 4.0 attribution.

**Exclude:** third-party source text without compatible rights, unreviewed or machine-translated definitions where quality is unknown, logos, images, contributor portraits, videos, website assets, lesson bodies and all external linked content unless separately cleared.

## Operational and legal gates before any future acquisition

1. Pin a release using an exact repository commit and, where available, the DOI/Zenodo snapshot linked by the project.
2. Verify the `glossary.yml` file and repository-specific CC BY 4.0 notice at the pinned revision.
3. Build a record-level provenance ledger for term, definition, language, contributor/translator credit, external source link, source licence and last-updated revision.
4. Exclude definitions copied from third-party sources unless the source licence independently permits commercial training and adaptation.
5. Keep English and other languages as distinct aligned subsets; preserve language codes and translation lineage.
6. Retain the CC BY 4.0 attribution, licence link and change notice in dataset documentation and any distributed derivative corpus as applicable.
7. Validate translation quality, terminology consistency, duplicates, cross-links and version drift before assigning any training role.
8. Obtain legal review of commercial LLM training, text-and-data mining, database rights, tokenisation, derived corpus distribution and model-weight implications.
9. Measure eligible term counts and token yield only after separately approved acquisition and processing.

## Actions not taken

No repository clone, `glossary.yml` retrieval, API call, DOI/Zenodo download, export, sample retention, account action, licence acceptance, permission request, acquisition, processing, tokenisation, source approval or split assignment occurred. The public repository README/schema description, repository-specific licence page, Carpentries licence page and public project announcement were reviewed for rights and suitability only. No training, model/tokenizer, evaluation, application or infrastructure work occurred.

## Official sources reviewed

- The Carpentries Glosario repository: https://github.com/carpentries/glosario
- Glosario structured master data file (not retrieved): https://github.com/carpentries/glosario/blob/main/glossary.yml
- Glosario repository-specific CC BY 4.0 licence: https://github.com/carpentries/glosario/blob/main/LICENSE.md
- The Carpentries licence policy: https://carpentries.org/license/
- The Carpentries Glosario project announcement: https://www.carpentries.org/blog/2024/01/mellon-foundation/

## Research conclusion

The Carpentries Glosario is a **HIGH-PRIORITY CONDITIONAL** candidate for structured English computing/data-science terminology and a possible multilingual extension. The repository-specific licence is CC BY 4.0 and the master data is machine-readable YAML with term, acronym, definition, language and related-term fields. The main remaining gates are third-party definition lineage, translation quality, contributor attribution, version pinning and legal review of LLM training/model-weight use. No source is approved for acquisition or training.


## 2027-01-02 repository revision and archival-snapshot recheck

A metadata-only recheck establishes a more precise version boundary:

- GitHub API reports current repository `main` at commit `7211b30b130948974159893cc880130ee37be495`, dated 2026-10-05. Its merge message records a Spanish translation change covering four Glosario terms. This is a reproducible repository revision for a future proposal, not proof that the Zenodo archive is identical to it.
- At that current repository revision, `LICENSE.md` states CC BY 4.0 and reproduces the attribution/change-indication conditions. The repository README identifies `glossary.yml` as the master structured file and describes unique slugs, optional related-term references, language sections, terms, optional acronyms and definitions that may link to local or external sources. The live help page independently confirms that contributions may be new definitions or translations, and are accepted in any language.
- Zenodo exposes record `10.5281/zenodo.19327267`, version v6, published 2026-03-30. Its listed file is `glossary_2026-03-20.yml`, 514.1 kB, MD5 `6fe8e30d64a7a2ecdf06833af85d678d`. The archived snapshot therefore predates the current repository commit and must not be treated as the 2026-10-05 repository state. The available rendered record shows a Rights / License heading without a populated licence value; the record API could not be independently retrieved in this review. Treat the archive's own licence metadata and its exact source commit as UNVERIFIED. Do not assume that the repository's current LICENSE.md automatically supplies missing metadata for an older separately deposited archive.
- The repository contributor listing provides project-level credit, but the YAML schema described by the README does not establish per-definition authorship or translation review. Future provenance would need a record/term-to-commit or contribution-history mapping, language-specific reviewer evidence where available, and explicit separation of original definitions from translations and third-party-derived material.
- The master glossary is a community-maintained, evolving file. Its external links are references, not permission to copy linked material. Translation availability is not proof of translation accuracy, completeness or human review. Keep each language as a distinct subset and retain language/translation lineage; do not treat ISO-like language keys as a quality certification.

### Scope-deviation correction

During a GitHub Contents API metadata query, the endpoint unexpectedly returned the `glossary.yml` file body rather than metadata alone. The connector response included the file content; only its initial 5,000 characters were surfaced in the tool output. This payload retrieval was not authorised under the metadata-only research boundary. No local file was created, no copy was added to IPAD LLM, and no corpus parsing, transformation, tokenisation, quality sampling, training or split assignment was performed. Further access to the glossary payload has stopped. This is recorded as an accidental scope deviation, not as acquisition approval.

### Updated disposition

Keep Glosario **HIGH-PRIORITY CONDITIONAL / HOLD for acquisition and training**. The repository's current CC BY 4.0 notice is useful evidence, but the Zenodo v6 licence metadata/source-revision link, per-entry provenance, third-party lineage, translation quality and LLM/model-distribution legal analysis remain unresolved. No source is approved.
