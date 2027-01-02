# Tatoeba CC0-only sentence subset readiness audit

**Research date:** 2027-01-01  
**Scope:** Tatoeba's public downloads page, CC0 contributor guidance and terms of use. Preliminary screening only; not legal advice or final rights clearance.

## 150. Tatoeba CC0-only export — CONDITIONAL, strongest bounded sentence-level candidate pending final checks

Tatoeba publishes a separate weekly export containing only sentences available under CC0 1.0. Its official downloads page distinguishes this file from the general sentence export, which is released under CC BY 2.0 FR. The CC0-only file contains sentence ID, language code, text and last-modified date. Weekly exports are updated on Saturdays. The CC0 section does not explicitly identify the standard used by its Lang field.

Tatoeba's contributor guidance says sentences are CC BY by default, while CC0 is an explicit contributor choice that requires access to the CC0 contribution feature. The same guidance limits CC0 to original sentences created by the contributor; translations are derivative works and cannot be independently marked CC0 under the current feature. Audio is separately licensed and is not included in the text-only CC0 subset.

The terms of use place responsibility for respecting each sentence's licence on the reuser and state that commercial reuse depends primarily on the individual contributor's choice. The CC0-only export provides a way to avoid mixing the default CC BY 2.0 FR sentence population with the explicitly CC0 subset. Do not use the general sentences export as if it were CC0, and do not add translations, audio, lists, tags or other associated files unless their separate rights are reviewed.

**Disposition: CONDITIONAL — high-priority, bounded candidate for later text-only acquisition review.** The official export and contributor rules support a distinct CC0 subset, but the exact current export, source records, privacy/quality risks and project-specific suitability still need verification before acquisition approval.

Before any acquisition:
- Pin the exact weekly export date, filename, retrieval date, file hash and official page/terms snapshot.
- Confirm that the selected file is specifically the CC0-only export, not the general CC BY 2.0 FR sentence file.
- Retain sentence ID, the raw `Lang` value and last-modified date in every derived record; validate the `Lang` code standard against an identified reference before normalising it, and preserve source-to-derived mapping and transformation history.
- Do not merge translated sentences or audio into the CC0 subset. Translations and audio require separate rights review.
- Review for personal data, names, contact details, sensitive material, spam, offensive text and other unsafe or low-quality records; CC0 does not waive privacy or safety obligations.
- Measure language distribution, sentence length, script coverage, duplicates, near-duplicates and malformed text. The export is sentence-level and context-poor, so it should be treated as a small supplementary source rather than a complete general-purpose pretraining corpus.
- Decide which language(s) the baseline is intended to model before selecting language subsets.
- Create project-controlled train/train-validation/dev/final-held-out manifests only after explicit source and scope approval. Keep sentence IDs and duplicate clusters grouped to prevent leakage.
- Record CC0 1.0 provenance in manifests and retain the exact export version so future removals or corrections can be traced.

## CC0 legal scope and residual rights

Creative Commons describes CC0 1.0 as a public-domain dedication, with a public licence fallback where a waiver is not effective. Its scope is copyright and related/neighboring rights held by the person applying CC0; it does **not** waive that person's patent or trademark rights, nor does it extinguish publicity/privacy rights or other rights belonging to third parties. The CC0 deed and legal code also disclaim warranties, including any guarantee that the affirmer has cleared all third-party rights. Consequently, a CC0 label is strong evidence about the contributor's intended copyright dedication, but it is not proof that every sentence is free of third-party claims or personal information.

Tatoeba's own Terms of Use state that contributors are responsible for the rights in their contributions and that the site cannot systematically check all content. The CC0 contributor feature is limited to original sentences created by the contributor, but that rule does not independently verify authorship or eliminate possible third-party rights. Retain the CONDITIONAL disposition and require privacy/safety review and a conservative rights-provenance gate before any acquisition.

Primary CC0 evidence: [CC0 1.0 deed](https://creativecommons.org/publicdomain/zero/1.0/deed.en), [CC0 1.0 legal code](https://creativecommons.org/publicdomain/zero/1.0/legalcode.en), and [Creative Commons CC0 FAQ](https://wiki.creativecommons.org/CC0_FAQ).



### Language-code policy clarification

Tatoeba's own language-request guidance says newly supported corpus languages should use three-letter ISO 639-3 identifiers and be individual languages rather than macrolanguages. However, the same guidance explicitly allows legacy exceptions, and Tatoeba's language-exceptions article documents historical exceptions (including entries such as CycL, Berber and Nahuatl, plus a number of ISO 639-3 macrolanguage codes) and explains that earlier language codes were not always assigned under the current policy. The current CC0 export's language list includes names that also appear in Tatoeba's exceptions list, including Arabic, Berber and Odia, as well as “Unknown language”. The export page does not publish the underlying code for each displayed language name in its prose, so exact code-to-name matches must be verified from a separately approved snapshot.

This establishes ISO 639-3 as Tatoeba's normal policy for newly supported languages, but it does **not** establish that every value in the CC0 export is a valid, current ISO 639-3 code. Preserve the raw Lang value. For any separately approved snapshot, build a versioned per-value mapping/validation report that distinguishes standard ISO 639-3 identifiers, documented legacy exceptions, unknown/unresolved values and any macrolanguage/individual-language issues. Do not silently normalise, discard or relabel exceptional values. The candidate remains CONDITIONAL.

The pinned application source provides a more precise schema contract than the Downloads page's simplified description:
- The public API's `LanguageCode` schema describes a value as an ISO 639-3 code **or a Tatoeba exceptional code**, with lowercase alphabetic syntax and a length of 3–4 characters.
- The `languages` database table stores the code in a unique `varchar(4)` field.
- The Downloads template describes the export field as an ISO 639-3 code, but that prose omits the exceptional-code qualification explicitly documented by the API.
- The application's language library contains a curated language-code/name list and an ISO 639-3-to-ISO 639-1 mapping; it should not be treated as a complete external standards registry.

Therefore, a future validator must not assume that a three-letter regex proves ISO 639-3 membership, nor reject a four-character value solely because it is not three characters. Preserve the raw field and validate against a pinned ISO 639-3 registry plus a separately versioned Tatoeba exception mapping. Keep standard identifiers, documented exceptions, syntactically valid but unmapped values, malformed values and unknown-language placeholders as distinct outcomes. A Tatoeba exception article explicitly says its list may not be exhaustive, so any unlisted value remains unresolved rather than being guessed.

Pinned implementation evidence: [API LanguageCode schema](https://github.com/Tatoeba/tatoeba2/blob/0f5ef70a7aa1169e888a6f474d03cf3d2a36f74c/src/Controller/VHosts/Api/ApiController.php), [languages table schema](https://github.com/Tatoeba/tatoeba2/blob/0f5ef70a7aa1169e888a6f474d03cf3d2a36f74c/docs/database/tables/languages.sql), [language library](https://github.com/Tatoeba/tatoeba2/blob/0f5ef70a7aa1169e888a6f474d03cf3d2a36f74c/src/Lib/LanguagesLib.php), and [Downloads template](https://github.com/Tatoeba/tatoeba2/blob/0f5ef70a7aa1169e888a6f474d03cf3d2a36f74c/templates/Pages/downloads.php).



### Community governance, provenance and quality limits

Tatoeba's published community guidelines add useful screening criteria beyond the CC0 licence boundary:

- Contributors are instructed to add natural, complete sentences, use normal spelling/capitalisation/punctuation, avoid copied copyrighted sources and not submit AI-generated sentences.
- The guidelines prohibit sentences referring to non-public real people, including positive or neutral references, to protect contributor and reader privacy.
- The guidelines prohibit abusive or antagonistic content targeting protected or other groups, spam, intentionally confusing/bad examples and unnecessary annotations.
- Tatoeba's CC0 contributor guide says CC0 is available only for original sentences created by the contributor; translations and audio are derivative works and are not eligible for independent CC0 assignment under the current feature.
- Access permission described by the CC0 guide concerns the ability to **contribute** under CC0. It is not evidence that a downstream user needs that contributor permission to use the separately published CC0 export; the export's own terms and licence still govern reuse.

These are community rules and contributor assertions, not evidence that every record was checked or that violations are absent. Tatoeba's terms separately say the site cannot systematically verify all content. The CC0 export schema contains only sentence ID, raw language value, text and last-modified date; it does not include the owner username, review outcome, contributor attestation record, moderation state or a source citation for each sentence. The separate detailed-sentences export contains usernames, and the experimental user-sentence-review file contains usernames and review values, but both are outside this CC0-only scope and must not be joined into the pilot without a separate privacy/rights/schema review.

For a future separately approved pilot:
- Treat community guidelines as screening rules, not as a quality warranty or a verified per-record moderation label.
- Exclude sentences that identify non-public real people or expose private information; do not retain raw rejected text in logs.
- Add targeted screening for AI-generated-looking text, copied material, spam, abusive/hateful text, annotations and unnatural/ambiguous examples, while recognising automated classifiers cannot establish authorship or policy compliance.
- Do not use Tatoeba's experimental user-review file as a quality ground truth or import its usernames. If review metadata is ever considered, it requires separate approval and privacy review.
- Preserve the limitation that contributor-level provenance and moderation state cannot be reconstructed from the four-field CC0 export alone. Keep the source CONDITIONAL until the project accepts this limitation and the rights/privacy review is complete.

Primary evidence: [Tatoeba Rules and Guidelines](https://en.wiki.tatoeba.org/articles/show/guidelines), [How to contribute under CC0](https://en.wiki.tatoeba.org/articles/show/cc0-contributions), [Downloads](https://tatoeba.org/en/downloads), and [Terms of Use](https://tatoeba.org/en/terms_of_use).



### Terms-versioning, licence-correction and deletion implications

The current English Terms of Use page states that it took effect on 24 April 2022 and that, where translations differ, the most recent French version prevails. The French-language terms page confirms this precedence rule. The research browser could not open the French page directly, so the exact current French text and revision date must be rechecked before any acquisition or legal sign-off.

The terms have several operational consequences for a version-pinned CC0 candidate:

- Tatoeba says contributors remain responsible for their contributions, that it cannot perform exhaustive/systematic content or licence checks, and that volunteer contributor skills are not verified.
- Tatoeba focuses on sentence form, not factual substance; it does not professionally validate grammar/translation quality or judge the truth of sentence claims. Sentences may be erroneous, offensive or problematic.
- Tatoeba's terms describe changing a sentence's licence only toward a more restrictive licence; the implications of a change may not be retroactive. Administrators may correct a sentence's licence when abuse is found.
- Deleting a contributor profile does not remove their contributions; Tatoeba says contributions remain and the username is changed to be more anonymous.
- The terms themselves may be updated, and Tatoeba says changes take effect upon publication rather than retroactively.

This means the export is a snapshot of the CC0 subset as published at a particular time, not a permanent assertion that each record will always remain in the CC0 export or that no later rights/privacy correction will occur. For any future approved use, preserve dated copies/hashes of the applicable French terms, English translation, CC0 guide and export; retain sentence IDs and snapshot provenance; compare later official CC0 snapshots for removals, modifications and membership changes; and define a documented process to quarantine or remove affected records from future datasets/checkpoints where appropriate. Do not infer that a later licence correction is retroactive or non-retroactive for every legal purpose: the terms themselves qualify the point, and legal review is required.

The candidate remains CONDITIONAL. No terms acceptance or legal sign-off has occurred.



### Implementation-level verification of the weekly CC0 export

The official Tatoeba application repository's `dev` branch was inspected at commit `0f5ef70a7aa1169e888a6f474d03cf3d2a36f74c`. Its `docs/database/scripts/weekly_exports.sql` defines the CC0 export as the fields `id, lang, text, modified` from `sentences`, filtered by `correctness > -1` and `license = 'CC0 1.0'`. This independently confirms that the weekly CC0 export is selected by the sentence-level CC0 licence field, rather than being a general sentence export relabelled as CC0.

Important limitation: the same repository's `docs/database/tables/sentences.sql` comments that the `correctness` column is “currently not used”. The SQL predicate therefore confirms that rows with a stored value of `-1` are excluded, but it does **not** establish that the remaining sentences passed a substantive quality review, nor does it mean the separate experimental `users_sentences` review table was consulted. The export query does not join usernames, reviews, tags, translations or other auxiliary tables.

The implementation confirms the published four-column schema and CC0 licence filter, but it cannot prove that a contributor correctly held all rights or that a sentence was genuinely original. It is a description of Tatoeba's export implementation at the pinned source revision, not an independent audit of the live database or a guarantee that the production export currently matches that code. Before any separately approved acquisition, recheck the source revision and compare the exact downloaded file's schema and licence scope against the current official page. Keep the source CONDITIONAL.


Official implementation references (pinned to Tatoeba `dev` commit `0f5ef70a7aa1169e888a6f474d03cf3d2a36f74c`):
- [Weekly export SQL](https://github.com/Tatoeba/tatoeba2/blob/0f5ef70a7aa1169e888a6f474d03cf3d2a36f74c/docs/database/scripts/weekly_exports.sql) — CC0 filter and four selected columns.
- [Sentence table schema](https://github.com/Tatoeba/tatoeba2/blob/0f5ef70a7aa1169e888a6f474d03cf3d2a36f74c/docs/database/tables/sentences.sql) — `correctness` field comment and licence enum.
- [Sentences table model](https://github.com/Tatoeba/tatoeba2/blob/0f5ef70a7aa1169e888a6f474d03cf3d2a36f74c/src/Model/Table/SentencesTable.php) — correctness bounds and licence validation.
- [Downloads template](https://github.com/Tatoeba/tatoeba2/blob/0f5ef70a7aa1169e888a6f474d03cf3d2a36f74c/templates/Pages/downloads.php) — public CC0 export description and field layout.




### Source-level language-code schema verification

The pinned application source at `0f5ef70a7aa1169e888a6f474d03cf3d2a36f74c` confirms that the export's language field is not guaranteed to be a pure ISO 639-3 namespace. The API schema explicitly permits ISO 639-3 **or exceptional Tatoeba codes**, with lowercase alphabetic syntax and 3–4 characters; the database's unique language-code column is `varchar(4)`. This is more precise than the Downloads template's short description, which calls the value an ISO 639-3 code without spelling out the exception. The official exception article states that its list may not be exhaustive and includes both macrolanguage legacy entries and codes outside ISO 639-3 (for example, Berber and CycL). Accordingly, regex validation alone is insufficient, and a strict three-character filter would be incorrect. Preserve raw values and validate them against pinned ISO 639-3 data plus a versioned Tatoeba exception list. Unmapped values must remain unresolved, not inferred from sentence text or silently discarded.

Pinned evidence: [API LanguageCode schema](https://github.com/Tatoeba/tatoeba2/blob/0f5ef70a7aa1169e888a6f474d03cf3d2a36f74c/src/Controller/VHosts/Api/ApiController.php), [language table schema](https://github.com/Tatoeba/tatoeba2/blob/0f5ef70a7aa1169e888a6f474d03cf3d2a36f74c/docs/database/tables/languages.sql), [language library](https://github.com/Tatoeba/tatoeba2/blob/0f5ef70a7aa1169e888a6f474d03cf3d2a36f74c/src/Lib/LanguagesLib.php), and [official Tatoeba language exceptions article](https://en.wiki.tatoeba.org/articles/show/tatoeba-supported-languages-exceptions).



### Nullable language-field and unsupported-language handling

A further source-level edge case affects the raw CC0 `Lang` field. At the pinned application revision, the `sentences.lang` database column is nullable (`varchar(4) DEFAULT NULL)). The weekly CC0 export query selects `s.lang` directly and does not include a `lang IS NOT NULL` predicate. Separately, the API schema documents that a sentence's language can be `null` when a language has been assigned an ISO 639-3 code but is not yet supported on Tatoeba. Therefore, the published export query does not itself exclude rows with a null language value.

This is not merely an “unknown code” case: SQL NULL is distinct from a literal placeholder or an empty string. The exact TSV serialisation of SQL NULL was not established by the inspected helper, which only documents the field layout; it must be checked against an approved export file if acquisition is later authorised. Until then, the validator must be designed to preserve the raw field representation and separately report null, empty, placeholder and non-empty code values. Do not infer a missing language from sentence text, map null to “unknown”, or count it as a valid ISO/Tatoeba code.

Pinned evidence: [sentence table schema](https://github.com/Tatoeba/tatoeba2/blob/0f5ef70a7aa1169e888a6f474d03cf3d2a36f74c/docs/database/tables/sentences.sql), [weekly CC0 export SQL](https://github.com/Tatoeba/tatoeba2/blob/0f5ef70a7aa1169e888a6f474d03cf3d2a36f74c/docs/database/scripts/weekly_exports.sql), and [API sentence schema](https://github.com/Tatoeba/tatoeba2/blob/0f5ef70a7aa1169e888a6f474d03cf3d2a36f74c/src/Model/Behavior/ExposedOnApiBehavior.php).



### Export-pipeline handling of null language values

The pinned official `docs/cron/export.sh` adds an implementation detail that narrows the earlier TSV uncertainty. Its `split_file` function routes rows whose second tab-separated field is the MySQL null marker `\\N` or an empty string into the per-language `unknown` directory. It writes the original row unchanged, so the script does not replace the raw field with the word `unknown`; “unknown” is the per-language output directory name. The same script applies this split to `sentences_CC0.csv` and compresses the resulting per-language TSV files.

This supports that the export pipeline explicitly anticipates both a null marker and an empty language field. It does not prove that every current snapshot contains such rows, nor does it independently verify the production export's exact file bytes. For a future approved snapshot, the validator should recognise MySQL's `\\N` null marker and empty field as distinct raw representations, preserve the original bytes/field, and report counts separately. Do not treat the per-language directory name as a source language value.

Pinned evidence: [export pipeline](https://github.com/Tatoeba/tatoeba2/blob/0f5ef70a7aa1169e888a6f474d03cf3d2a36f74c/docs/cron/export.sh).



### Sentence storage and duplicate-integrity implications

The pinned `sentences` schema stores `text` as `varbinary(1500) NOT NULL`, specifically noting support for UTF-8 characters encoded on four bytes. It also has a binary hash field and a non-unique `KEY dedup_idx (text(767), lang)`; this is an index, not a uniqueness constraint. The table's unique key is the sentence ID. Consequently, the schema does not guarantee one unique text per language, and the existence of a “dedup” index must not be mistaken for enforced duplicate elimination. The 1,500 limit is a byte limit for the binary field, not a promise of 1,500 Unicode characters.

For a future approved pilot, preserve source text bytes and decode strictly as UTF-8; report invalid encodings rather than silently replacing bytes. Measure exact and normalised duplicates independently, preserve source IDs, and make any Unicode normalisation/case-folding policy explicit and versioned. Avoid destructive deduplication: duplicate sentences can have distinct source IDs and may carry separate provenance histories that are absent from the CC0 export. The export's four fields do not expose the source hash, owner or creation timestamp, so those properties cannot be reconstructed from the CC0 file alone.

Pinned evidence: [sentence table schema](https://github.com/Tatoeba/tatoeba2/blob/0f5ef70a7aa1169e888a6f474d03cf3d2a36f74c/docs/database/tables/sentences.sql) and [weekly CC0 export SQL](https://github.com/Tatoeba/tatoeba2/blob/0f5ef70a7aa1169e888a6f474d03cf3d2a36f74c/docs/database/scripts/weekly_exports.sql).

## Project relevance

This is a more practical bounded candidate than multi-terabyte web crawls: the official export is a sentence-level text file with stable sentence IDs, language codes and modification dates. It may provide a small supplementary text source after privacy, quality and language-distribution checks. It is not sufficient by itself to establish a diverse general-purpose training corpus, and its size/token count has not been measured by IPAD LLM.

## Primary evidence

- Tatoeba, [Downloads — sentence exports and CC0-only export](https://tatoeba.org/en/downloads).
- Tatoeba, [Language requests](https://en.wiki.tatoeba.org/articles/show/new-language-request) — normal ISO 639-3 policy for newly supported individual languages, with explicit legacy exceptions.
- Tatoeba, [Language exceptions](https://en.wiki.tatoeba.org/articles/show/tatoeba-supported-languages-exceptions) — historical exceptions include macrolanguage codes, collection-of-languages codes and codes outside ISO 639-3; the list says it may not be exhaustive.
- Tatoeba, [How to contribute under CC0](https://en.wiki.tatoeba.org/articles/show/cc0-contributions).
- Tatoeba, [Terms of Use — reusing website content](https://tatoeba.org/en/terms_of_use).

**No Tatoeba export or sentence was downloaded, copied, sampled or processed. No source was approved or assigned to any split. No contributor access request, licence acceptance, permission request, contract or payment was made.**

## Tatoeba CC0 export artifact naming and snapshot provenance — 2027-01-02

A source-code recheck at the pinned official Tatoeba application revision `0f5ef70a7aa1169e888a6f474d03cf3d2a36f74c` resolves the artifact naming pattern, but **does not identify a particular current weekly snapshot or checksum**.

- The official Downloads page says weekly exports update every Saturday at 06:30 UTC and describes the CC0-only export as a separate archive with fields `Sentence id [tab] Lang [tab] Text [tab] Date last modified`.
- At the pinned source revision, `docs/cron/export.sh` creates the all-language archive as `sentences_CC0.tar.bz2`, containing `sentences_CC0.csv`. It then splits the same CC0 rows by raw language field into `per_language/{code}/{code}_sentences_CC0.tsv.bz2`; rows with an empty or MySQL `\\N` language field are routed to the `unknown` directory. The `DownloadsHelper` constructs the all-language archive URL from `sentences_CC0.tar.bz2` and discovers the per-language filenames from the export directory.
- These are source-derived naming conventions at an immutable historical code revision, not confirmation that a particular archive is currently present or unchanged on the live server. The Downloads page does not publish a cryptographic checksum or immutable snapshot ID in the reviewed content. Do not invent a snapshot date, ETag, byte size, SHA-256, or current URL availability.
- The code uses a weekly export script; the public page's stated Saturday 06:30 UTC schedule is the user-facing update schedule. Pin the actual downloaded bytes, retrieval timestamp, HTTP validators (if any), compressed and decompressed byte sizes and SHA-256 only after separately approved acquisition. A later weekly export is a new snapshot, not an in-place update to the prior manifest.
- The per-language export uses the raw second TSV field as its directory key. This confirms why the validator must preserve raw `Lang` values and treat SQL NULL (`\\N`), empty strings, literal `unknown` and actual language codes as distinct cases. The `unknown` directory name is an export routing convention, not a valid language code.
- The pinned source also confirms that the CC0 export is built from the sentence table with `correctness > -1` and `license = 'CC0 1.0'`; prior schema inspection found that the `correctness` column is documented as currently unused. Do not treat this predicate as a substantive human-quality rating.

**Current status:** filename pattern and export-generation logic are now source-backed; exact current weekly snapshot, checksum, row counts and language distribution remain unknown. No export, archive, per-language file or sentence was downloaded, sampled or processed. The source remains CONDITIONAL and acquisition remains unauthorised.

Pinned official source files:
- [Downloads template](https://github.com/Tatoeba/tatoeba2/blob/0f5ef70a7aa1169e888a6f474d03cf3d2a36f74c/templates/Pages/downloads.php) (blob `412a202f64cdf16bf482ed9499b001234cea8515`).
- [Per-language file template](https://github.com/Tatoeba/tatoeba2/blob/0f5ef70a7aa1169e888a6f474d03cf3d2a36f74c/templates/element/per_language_files.php) (blob `a8963cbf2a27214c5ddf2b6f134491000f9ad5f7`).
- [Downloads helper](https://github.com/Tatoeba/tatoeba2/blob/0f5ef70a7aa1169e888a6f474d03cf3d2a36f74c/src/View/Helper/DownloadsHelper.php) (blob `487b9158af58b972295c7023e3a00167d6cb060a`).
- [Weekly export pipeline](https://github.com/Tatoeba/tatoeba2/blob/0f5ef70a7aa1169e888a6f474d03cf3d2a36f74c/docs/cron/export.sh) (blob `a2dd67b19833f34f95bdaba98ea7e8683c3c48ff`).
- [Weekly export SQL](https://github.com/Tatoeba/tatoeba2/blob/0f5ef70a7aa1169e888a6f474d03cf3d2a36f74c/docs/database/scripts/weekly_exports.sql) (blob `44ca5b9164e8b74d2ac2f1b1ffa628fd06f3919a`).

## Tatoeba language-code validation: pinned schema and legacy exceptions — 2027-01-02

A further review of Tatoeba's official language-policy page and the pinned application source confirms that the raw `Lang` field must not be validated using a simple three-letter ISO-only regular expression.

### Evidence

- Tatoeba's API schema describes `LanguageCode` as an ISO 639-3 code **or an exceptional Tatoeba code**, with `minLength=3`, `maxLength=4` and lowercase alphabetic syntax `[a-z]+`. This is a shape constraint, not a complete membership allowlist.
- At the same pinned revision, the database stores `languages.code` and `sentences.lang` in nullable `varchar(4)` columns. SQL NULL is therefore a real schema state, not a language code.
- Tatoeba's current policy page says it relies on ISO 639-3 and normally accepts individual languages, while preserving legacy exceptions. The page explicitly warns that its exception list may not be exhaustive and says it will not create more exceptions under the current rules.
- The page lists these 22 legacy codes: `ara`, `aym`, `aze`, `bal`, `ber`, `bua`, `cycl`, `est`, `grn`, `mlg`, `mon`, `nah`, `oji`, `ori`, `pus`, `que`, `rom`, `sqi`, `srd`, `uzb`, `yid`, and `zza`. The page describes most as macrolanguage exceptions; `ber` and `nah` as collection codes present in ISO 639-2/5 rather than ISO 639-3; and `cycl` as not defined in ISO 639-3. Because the page says the list may not be exhaustive, this list must not be treated as proof that every other non-ISO code is invalid or that all historic rows are enumerated.
- The pinned export script sends both empty and MySQL `\\N` values in the second TSV field to the `unknown` per-language folder while preserving the original row. The folder name `unknown` is not itself a value that should be mapped into a language code.

### Required future validator behaviour

1. Preserve the exact raw field bytes and parsed raw string; do not trim, case-fold, transliterate or infer a language from the sentence text before recording the source value.
2. Parse SQL NULL marker `\\N`, an empty field, a literal string such as `unknown`, a recognised ISO code, a documented Tatoeba exception and an unrecognised non-empty code as distinct categories.
3. Validate normal three-letter codes against a pinned, versioned ISO 639-3 registry snapshot. Record the registry revision/date and checksum.
4. Validate documented legacy exceptions against a separately pinned Tatoeba exception-list snapshot. Preserve the reason/category for each exception. The current wiki page's non-exhaustiveness warning means a non-ISO code not in the pinned list must be quarantined for review, not silently normalised or discarded.
5. Apply syntax checks only as an additional structural check: lowercase alphabetic, length 3–4, consistent with the API schema. Syntax alone never proves code membership.
6. Keep `unknown`/null/empty records out of any language-specific allowlist until an explicit policy decision. Report their counts separately if an approved snapshot is later processed.
7. Do not impose a strict ISO 639-3-only filter that would silently drop Tatoeba's documented legacy exceptions. Do not treat the legacy exception list as a universal language taxonomy or as a quality assessment.

### Outstanding evidence

The actual weekly CC0 export has not been acquired, so no observed raw `Lang` values, per-language frequencies, unknown-row counts or coverage claims can be made. The current wiki exception page does not expose an immutable revision in the reviewed page; its current content and retrieval date must be captured in a future approved provenance manifest. An exact ISO 639-3 registry release/checksum has also not yet been pinned.

**Status:** language-code schema and exception policy are better specified, but snapshot-level language validation remains unperformed. No Tatoeba data downloaded, sampled or processed; source remains CONDITIONAL and acquisition unauthorised.

Pinned official evidence:
- [Tatoeba API LanguageCode schema](https://github.com/Tatoeba/tatoeba2/blob/0f5ef70a7aa1169e888a6f474d03cf3d2a36f74c/src/Controller/VHosts/Api/ApiController.php) (blob `daea918d1a374102edfebb6be040a5b2e66c9228`).
- [Tatoeba languages table](https://github.com/Tatoeba/tatoeba2/blob/0f5ef70a7aa1169e888a6f474d03cf3d2a36f74c/docs/database/tables/languages.sql) (blob `c2194fabe1b8587e652716712cd9f19feaf322d8`).
- [Tatoeba sentences table](https://github.com/Tatoeba/tatoeba2/blob/0f5ef70a7aa1169e888a6f474d03cf3d2a36f74c/docs/database/tables/sentences.sql) (blob `c71e87f6c2bcc59da2df4b3cc21471eede940418`).
- [Tatoeba language exceptions](https://en.wiki.tatoeba.org/articles/show/tatoeba-supported-languages-exceptions) and [language requests](https://en.wiki.tatoeba.org/articles/show/new-language-request).

## ISO 639-3 registry source, terms and non-redistribution control — 2027-01-02

The language-code validator depends on an external reference registry. A further rights and provenance check found an important distribution constraint.

### What is established

- ISO identifies SIL International as the Language Coding Agency responsible for Set 3, which covers individual languages, including living, extinct and ancient languages. The ISO overview says the language-code sets are free to use, but that statement should not be stretched into a blanket permission to redistribute SIL's downloadable code-table files.
- SIL's published ISO 639-3 code-table terms state that the code set may be incorporated into commercial or non-commercial software, web systems and devices when the source is attributed to `www.iso639-3.sil.org`, identifiers are not modified or extended (except the tightly restricted private-use arrangement), and the product does not provide a means to redistribute the code set. The terms also identify SIL's site as the authorised distribution site.
- The SIL download page and its current downloadable artifact could not be retrieved in this research pass. The terms text was surfaced in an archived capture of SIL's download page, not freshly verified from the live official page. Accordingly, treat the above as a strong lead requiring a fresh official-page confirmation before acquisition or product distribution decisions, not as final legal clearance.
- A third-party `python-iso639` package page reports its bundled SIL data as last updated 2026-10-15, but this is not the official SIL release artifact or an immutable source pin. Do not use that package metadata as proof of the current official registry revision or checksum.

### IPAD LLM controls

1. Do not commit SIL's raw code-table archive or extracted tables to this public repository; doing so could redistribute the code set contrary to the stated terms.
2. If later separately approved, retrieve the exact archive from SIL's official distribution site, record the retrieval time, exact URL, archive filename, release date if stated, byte size and SHA-256 in a private provenance record, and keep the archive outside Git.
3. Reconfirm the live SIL terms and record the exact terms version/capture before use. Preserve required attribution in any application or documentation that incorporates the identifiers.
4. Do not modify or extend the official identifiers. Keep Tatoeba's legacy exceptions in a separate project-owned policy file, with their independent source, date and rationale; do not merge exceptions into or relabel them as ISO identifiers.
5. A local validator may consume a separately supplied registry snapshot, but must fail closed if the snapshot's provenance/revision/checksum is absent. Do not silently fetch or refresh a registry during validation.
6. Keep the ISO registry's legal status separate from the Tatoeba corpus rights decision. A permissive language-code reference does not clear sentence text, contributor rights, privacy or training use.

**Unresolved:** exact current official SIL release filename/date/checksum, fresh confirmation of live SIL terms, and an immutable revision of Tatoeba's exception page. No registry or corpus was downloaded. No code tables were committed. Tatoeba remains CONDITIONAL; acquisition and processing remain unauthorised.

Primary references:
- ISO, [ISO 639 — Language code](https://www.iso.org/iso-639-language-code) — identifies SIL as the Set 3 Language Coding Agency and describes free-of-charge use of ISO language codes.
- SIL, [ISO 639-3 code tables and downloads](https://iso639-3.sil.org/code_tables/download_tables) — official distribution endpoint; inaccessible to the web reader during this review.
- SIL terms surfaced in an archived capture of the download page: [archived page](https://archive.ph/XAALL). This is secondary archival evidence pending fresh official-page verification.
- Tatoeba, [Language requests](https://en.wiki.tatoeba.org/articles/show/new-language-request) — normal policy for newly supported languages.
- Tatoeba, [Language exceptions](https://en.wiki.tatoeba.org/articles/show/tatoeba-supported-languages-exceptions) — historical exceptions and explicit non-exhaustiveness warning.


## Current SIL terms follow-up — 2027-01-02

The current [Ethnologue Terms of Service](https://shop.ethnologue.com/policies/terms-of-service) says website content requires an express exception or separate licence for reuse and that commercial/production uses require an appropriate licence. It also identifies Language Code Download Tables as an area that may carry a separate annex, with the annex controlling in case of conflict. The specific annex and the official SIL ISO 639-3 download page were not retrievable, so this does not establish the precise licence for the SIL code-table artefact. The archived code-table terms remain secondary evidence and must not be treated as current official confirmation.

Keep the ISO/SIL reference snapshot gate closed: no acquisition, redistribution, public-Git inclusion or training-data use until the exact artifact, release revision, checksum and applicable current terms are verified. No registry or Tatoeba export was downloaded or processed; Tatoeba remains CONDITIONAL.


## Current Ethnologue terms section-level recheck — 2027-01-02

The current Ethnologue Store Terms of Service was inspected directly. Its general terms prohibit reuse/republication of Ethnologue content without an express exception or separate licence and state that commercial/production use requires an appropriate licence. Section 5 expressly identifies Language Code Download Tables as a category that may be governed by an additional annex, with the annex taking precedence for covered content if inconsistent with the general terms. The actual annex and the official SIL download page remain inaccessible in this review. This means neither the restrictive general terms nor the older permissive archived table terms can be treated as a complete statement of the current table-specific licence. Keep the registry artifact gate closed pending the exact annex, current release identity and checksum. No registry or Tatoeba corpus was downloaded or processed; no acquisition or training approval is implied.
