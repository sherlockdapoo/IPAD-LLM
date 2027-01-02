# Tatoeba CC0-only pilot validation specification (pre-acquisition)

**Prepared:** 2027-01-01  
**Status:** Research and design only. This document does not approve the source, authorise a download, or authorise processing or split assignment.  
**Candidate disposition:** CONDITIONAL.

## 1. Purpose and boundary

Define the checks required before the Tatoeba CC0-only sentence export could be considered for a small, auditable supplementary-text pilot on the local development machine.

This is not a training-corpus proposal and does not establish that the source is suitable. Tatoeba itself describes the downloads as intended for language-tool/data processing, but also says it does not systematically verify sentence meaning or truth and cannot guarantee every contribution's correctness. Treat the source as community-contributed language material, not verified factual knowledge.

**In scope only:** the weekly export explicitly labelled **Sentences (CC0)** on Tatoeba's official Downloads page.

**Out of scope:** the general Sentences export (CC BY 2.0 FR), Detailed Sentences export, translations, sentence-pair/custom exports, audio, links, tags, user lists, comments, wall messages and all other Tatoeba material. Do not combine these files or infer that the CC0 label applies to them.

## 2. Source identity and rights evidence

The official Downloads page currently states that weekly exports are updated every Saturday at 06:30 UTC. Its CC0 section describes a file containing all sentences available under CC0 and lists these fields:

`Sentence id [tab] Lang [tab] Text [tab] Date last modified`

The page's general Sentences section explicitly describes its language field as ISO 639-3; the CC0 section lists the Lang field but does not separately specify its code standard. Tatoeba's language-request policy says newly supported corpus languages normally use individual-language ISO 639-3 codes, but it explicitly preserves legacy exceptions; its exceptions article documents codes for macrolanguages, collections of languages and entries outside ISO 639-3. The current CC0 language list includes names also shown in that exception list (Arabic, Berber and Odia), plus “Unknown language”; the export page does not expose their exact codes in its prose. Therefore, ISO 639-3 is the normal policy, not a guarantee that every CC0 Lang value is a valid current ISO 639-3 identifier. On a future, separately approved acquisition, preserve raw values and validate each against a pinned reference, recording standard codes, documented legacy exceptions, unknown/unresolved values and macrolanguage issues separately. Do not silently normalise or discard exceptions.

The official page renders the current CC0 filename dynamically. The exact filename, snapshot date, file size and checksum are therefore **not established by this research-only review**. Capture them from the page and downloaded file only if acquisition is separately approved. Never guess a filename or reuse a stale snapshot.

Tatoeba's CC0 contributor guidance says CC0 is an explicit contributor choice and is currently available only for original sentences created by the contributor; translations and audio are not eligible under that feature. The CC0-only export is distinct from the general CC BY 2.0 FR export. Keep the contributor guidance and terms snapshot with the source evidence.

Tatoeba's CC0 guide describes a permission gate for contributors who want to submit or change sentences under CC0. This is a contributor-side feature permission, not a stated prerequisite for downstream reuse of the public CC0 export. Do not request contributor access for IPAD LLM as part of this research. Tatoeba's community guidelines also prohibit copied copyrighted material, AI-generated sentences, references to non-public real people, hateful/antagonistic content, spam and intentionally confusing examples. These rules are not proof of per-record enforcement: the terms say content is not systematically checked. The four-field CC0 export contains no owner, moderation state, review result or contributor attestation. Treat the missing record-level provenance/moderation metadata as an explicit residual risk.

Tatoeba's Terms of Use also state that:
- contributors are responsible for the rights in their contributions, and Tatoeba cannot systematically check all content;
- the site focuses on sentence form and does not verify the truth or factual accuracy of sentence content;
- content may be perceived as offensive, problematic or erroneous;
- privacy information may be voluntarily included in contributions; and
- reuse is the reuser's responsibility, with the individual sentence's licence controlling the reuse choice.

CC0 status does not remove the need for privacy, safety, quality or provenance controls.

CC0's scope must also be stated precisely. Creative Commons describes CC0 1.0 as a public-domain dedication with a fallback public licence where a waiver is ineffective. It does not waive patent or trademark rights, nor does it remove publicity/privacy or other rights held by third parties. The CC0 legal code disclaims warranties and does not guarantee that the person applying CC0 has cleared every third-party right. Tatoeba's own Terms of Use similarly place responsibility for contributions and reuse on the relevant users and state that its content is not systematically checked. Therefore, the CC0-only export is a stronger rights-filtered candidate than the general export, but it is not a blanket privacy, provenance or third-party-rights clearance. Keep the CONDITIONAL disposition and apply the privacy/safety and provenance gates below.

### Rights decision gate

Before any download:
1. Re-open the official Downloads page, CC0 contributor guidance and current Terms of Use. Obtain and review the current French Terms of Use because Tatoeba states that the latest French version prevails over translations; the English page currently states an effective date of 24 April 2022.
2. Record retrieval time in UTC, page URLs, page/version evidence where available, and local copies or hashes of the rights evidence where permitted.
3. Confirm that the chosen link is the **Sentences (CC0)** export, not the general Sentences file.
4. Record the exact export filename and displayed snapshot/update date.
5. Obtain an explicit project decision for the exact source, snapshot, language scope and intended use.

No account, contributor permission, registration, terms acceptance or contact with Tatoeba is required or authorised by this specification.

## 3. Language scope

No project language scope has yet been approved. Do not ingest every language by default.

Before acquisition, the project owner must choose an explicit language allowlist and explain its relationship to the model's intended use. The official page currently lists English among the CC0 export's available languages, but that does not establish that English-only is the right project scope.

For an approved snapshot:
- preserve the original `Lang` value exactly, including null/empty distinctions where the file format exposes them;
- classify the raw MySQL `\\N` null marker, an empty field, literal placeholder values and non-empty codes separately; the source `sentences.lang` column is nullable and the CC0 SQL does not filter nulls;
- do not infer a missing language from sentence text or silently convert null/empty values to an `unknown` code;
- because the source helper only documents field order and does not prove SQL-NULL serialisation, verify this behaviour against an approved export fixture before defining parser semantics;
- validate each value against a pinned ISO 639-3 registry and a separately versioned Tatoeba exception mapping;
- recognise that Tatoeba's API schema permits ISO 639-3 or exceptional codes, 3–4 lowercase alphabetic characters, and that the database stores codes in `varchar(4)`; do not treat a regex or length check as proof of standards membership;
- classify standard ISO 639-3 codes, documented Tatoeba exceptions (including legacy macrolanguage/collection cases), syntactically valid but unmapped values, malformed values and unknown-language placeholders separately;
- do not assume the published exception list is exhaustive; keep unlisted values unresolved rather than guessing;
- report row counts and text-quality metrics by language;
- quarantine unknown or ambiguous codes rather than silently relabelling them;
- measure script coverage and character distribution; and
- keep all excluded languages out of the pilot manifest, while retaining aggregate exclusion counts.

Do not translate, transliterate or infer a language from the sentence text as a substitute for the source language field. The Downloads page's simplified “ISO 639-3” description is qualified by the API schema's explicit allowance for Tatoeba exceptional codes.

## 4. Schema and integrity validation

The parser must validate the documented four-column, tab-separated CC0 schema. It must not fall back to another Tatoeba export format. The source sentence table stores text as `varbinary(1500) NOT NULL`, so treat the limit as bytes, decode UTF-8 strictly and report invalid encodings; do not silently replace malformed byte sequences. The source table's `(text(767), lang)` dedup index is non-unique, so duplicate records are possible and must be measured rather than assumed removed. The CC0 export omits the source hash, owner and creation timestamp.

Required checks:
- file is readable and its compression/container format matches the approved filename and source description;
- every accepted record has exactly four fields;
- sentence ID is present, parseable and unique within the snapshot;
- language value is present and passes the approved code validation;
- text is valid Unicode and is not empty or whitespace-only;
- last-modified value is present and is parseable under a documented date policy; preserve the raw source value even if a normalised timestamp is also produced;
- malformed records are counted and quarantined by reason, not silently dropped;
- the parser reports total input records, accepted records, rejected records and duplicate-ID counts, with totals reconciling exactly.

Preserve raw text. If normalisation is later approved, store it as a separate derived field with a versioned transformation description; never overwrite the source text. Do not silently remove punctuation, diacritics, casing or script-specific marks.

The source page does not publish numeric sentence-length limits or a quality score. Do not invent thresholds before seeing an approved sample. First report the length distribution by language, then propose thresholds for explicit review.

## 5. Privacy and content-safety screening

A CC0 label is not a privacy clearance. The text field may contain personal information even though the CC0 export does not list a username field.

After separate acquisition approval, screen for:
- personal contact details, account identifiers, credentials or other private information;
- references that identify non-public real people, even when the statement is positive or neutral;
- highly identifying personal details or sensitive personal information;
- spam, malformed text, copied fragments and obvious data corruption;
- abusive, harassing or hateful material, including content targeting protected or other groups;
- spam, intentionally confusing examples, unnecessary annotations, and text that appears copied or AI-generated (as screening signals, not proof of provenance);
- explicit or otherwise age-inappropriate material; and
- content that is unsafe or unsuitable for the project's intended audience.

Use automated detection as a first-pass filter, not as proof that a record is safe. Define a conservative review and exclusion policy before processing. Human review should use a bounded, documented sample and avoid reproducing sensitive text in logs, reports or issue comments.

For rejected records, retain only the minimum audit metadata needed (source sentence ID, reason code, rule/version and decision timestamp). Do not place rejected raw text in logs or Git. If a record is ambiguous, quarantine it pending review rather than accepting it by default.

The pinned Tatoeba application source currently documents the CC0 export SQL predicate `correctness > -1`; its schema comments that the `correctness` field is currently unused. Do not interpret the predicate as an approved/reviewed/quality-checked status. The project must run its own quality assessment if acquisition is later approved. See the [pinned weekly export SQL](https://github.com/Tatoeba/tatoeba2/blob/0f5ef70a7aa1169e888a6f474d03cf3d2a36f74c/docs/database/scripts/weekly_exports.sql) and [sentence table schema](https://github.com/Tatoeba/tatoeba2/blob/0f5ef70a7aa1169e888a6f474d03cf3d2a36f74c/docs/database/tables/sentences.sql).

## 6. Quality, duplicates and representativeness

A sentence collection is context-poor and should be treated only as a possible supplementary source. It cannot establish broad factual coverage or replace a diverse, rights-cleared corpus. Tatoeba's community guidelines specify natural, complete sentences and prohibit AI-generated sentences, copied copyrighted sources, spam and intentionally confusing examples, but these community rules are not a per-record quality warranty. Tatoeba states that it cannot systematically verify all content and does not guarantee factual correctness.

For an approved pilot, report:
- record counts by language;
- unique sentence-ID counts;
- empty/malformed record counts;
- character and token-length distributions by language;
- script and Unicode-category coverage;
- exact duplicate text counts, preserving source IDs;
- normalised duplicate counts, with the normalisation method versioned;
- byte-length distribution and strict UTF-8 decoding failures;
- near-duplicate cluster counts, with the similarity method and threshold documented;
- repeated boilerplate, spam and low-information sentence rates; and
- a stratified human-reviewed quality sample per included language.

Keep exact source IDs and duplicate-cluster IDs. Do not merge records solely because their text is similar. Any filtering threshold must be documented and reproducible.

The CC0 export's documented fields do not include the separate `sentences_base` original/translation relation file. Do not join in other exports merely to enrich the pilot. The CC0 contributor guidance is the current basis for the original-sentence boundary; any future requirement for record-level independent verification needs a separate rights and schema review. The CC0 export also omits owner usernames, contributor attestations, the raw correctness field and review outcomes. Tatoeba's official weekly-export SQL selects `id, lang, text, modified` where `correctness > -1` and `license = 'CC0 1.0'`; however, the same repository's sentence-table schema comments that `correctness` is currently not used. This filter is not evidence of a substantive quality review. The separate Detailed Sentences and experimental Users' sentence reviews exports contain usernames and are outside this scope; the CC0 export query does not join them. Do not join them or treat experimental review values as ground truth without separate privacy, rights and schema approval.

## 7. Provenance manifest

If acquisition is separately approved, create a machine-readable manifest before transformation. At minimum record:

- stable project source key and source name;
- official Downloads page URL, CC0 contributor-guidance URL, community-guidelines URL, English and French terms URLs, and the applicable terms revision/effective date;
- exact export filename and snapshot/update date;
- retrieval timestamp in UTC;
- source licence identifier (CC0 1.0) and rights-evidence retrieval date;
- original file size and SHA-256 checksum;
- compression/container type;
- documented source schema and parser version;
- selected language allowlist and language-code reference/version;
- input, accepted, rejected and duplicate record counts;
- per-language counts;
- privacy/safety rule-set version and aggregate exclusion counts;
- explicit note that the source export has no owner, raw correctness or review metadata; the export SQL applies a `correctness > -1` filter, but the source schema marks that field as currently unused, so it is not a quality label;
- text-normalisation and deduplication method versions, if used;
- source sentence ID retained for every derived record;
- dated rights-evidence snapshot and a documented later-snapshot comparison/removal-correction process; and
- transformation code revision and output checksums.

The manifest must distinguish source facts from project-derived decisions. Never write a licence conclusion such as “all records legally cleared” merely because the export is labelled CC0.

### Snapshot and rights-change monitoring

The source is updated weekly. For any separately approved use, compare each newly published official CC0 export with the pinned source snapshot by sentence ID and relevant source fields. Report additions, removals, text/date changes and language changes separately; do not silently overwrite the pinned source. If a sentence disappears or is later identified as mislicensed, copied, privacy-invasive or otherwise problematic, quarantine it from future processing and apply the project's documented correction/removal policy to derived data. Preserve the evidence needed to explain which snapshot and source IDs entered each dataset revision. Tatoeba's Terms of Use say licence changes may not be retroactive and that administrators may correct licences in abuse cases; do not make a legal assumption about retroactivity without review. Recheck the latest French Terms of Use, which Tatoeba says prevails over translations, before source approval and on each material terms update.

## 8. Split isolation and leakage controls

No split assignment is authorised now. If a later project decision approves the source and processing:
- keep the source inventory separate from train, train-validation, dev and final-held-out manifests;
- group exact duplicates and near-duplicate clusters before any split assignment;
- keep every member of a duplicate cluster in one split;
- prevent final-held-out records and their derived forms from entering training or tokenizer fitting;
- record the split-policy version and assignment seed in the manifest; and
- ensure the final-held-out manifest is access-controlled and excluded from all training-data discovery paths.

Do not use Tatoeba's own translation links, sentence pairs or other exports to build parallel examples under this CC0-only decision.

## 9. Local resource assessment

No export size, record count, token count, RAM use, disk use or processing speed has been measured by IPAD LLM. Do not claim that the dataset is small or fits the laptop until these are measured from an approved snapshot.

After acquisition approval, first record compressed size and estimate decompressed size from file metadata or a bounded, approved inspection. Prefer streaming parsing and bounded batches over loading the full corpus into memory. Measure peak RAM, temporary disk use and elapsed time on the HP laptop before proposing any larger source or processing run.

This work does not authorise training, tokenizer changes, benchmark use, cloud compute or infrastructure changes.

## 10. Pilot acceptance checklist

A future pilot can be proposed for approval only when all of the following are evidenced:

- [ ] Exact CC0-only export and snapshot identified; no general CC BY export mixed in.
- [ ] Current rights pages reviewed and evidence retained.
- [ ] Exact language allowlist approved.
- [ ] Schema and file-integrity checks pass with reconciled counts.
- [ ] Language-code and date-format policies are documented, with raw Lang values preserved and exceptions reported.
- [ ] Privacy and age-appropriate safety filters are documented and reviewed.
- [ ] Quality, duplicate and representativeness reports are available.
- [ ] Source IDs and provenance manifest are complete.
- [ ] Local disk/RAM/time requirements are measured.
- [ ] Duplicate-cluster and held-out leakage controls are specified.
- [ ] Project owner separately approves acquisition and processing.
- [ ] Project owner separately approves any split assignment.

Until those gates are met, disposition remains **CONDITIONAL — research candidate only**.

## Primary sources

- Tatoeba, [Downloads](https://tatoeba.org/en/downloads) — weekly schedule, export distinction and documented CC0 schema.
- Tatoeba, [Language requests](https://en.wiki.tatoeba.org/articles/show/new-language-request) — normal ISO 639-3 policy for newly supported individual languages, with legacy exceptions.
- Tatoeba, [Language exceptions](https://en.wiki.tatoeba.org/articles/show/tatoeba-supported-languages-exceptions) — legacy exceptions and policy history.
- Tatoeba, [How to contribute under CC0](https://en.wiki.tatoeba.org/articles/show/cc0-contributions) — explicit CC0 choice and original-sentence restriction.
- Tatoeba, [Terms of Use](https://tatoeba.org/en/terms_of_use) — contributor responsibility, content-quality limitations, privacy and reuse terms.

**Current project state:** no Tatoeba data downloaded, copied, sampled or processed; no source approved; no split assignment; no model/tokenizer/app/training/evaluation/infrastructure change. Documentation only.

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


## SIL language-table terms follow-up — 2027-01-02

A current Ethnologue Store terms-of-service page was accessible during this review: [Ethnologue Terms of Service](https://shop.ethnologue.com/policies/terms-of-service). Its general terms state that Ethnologue website content may not be republished, reproduced or reused without an express exception or separate licence, and that use in products/services or commercial/production purposes requires an appropriate licence. The same page expressly says that access to Language Code Download Tables may be subject to an additional annex, and that the annex governs where it conflicts with the general terms.

This is relevant current publisher-level evidence, but it does **not** expose the specific Language Code Download Tables annex and does not by itself establish the exact terms for the SIL ISO 639-3 code-table download. The earlier archived code-table conditions remain secondary evidence only. The official SIL download page and the applicable annex could not be retrieved in this review. Do not treat ISO's free-of-charge statement as permission to copy or redistribute the registry file; do not acquire or embed a registry snapshot until the exact applicable terms, artifact identity and release checksum are verified.

The validator remains validation-only and separate from training data. No registry or Tatoeba export was downloaded, copied, committed or processed. Tatoeba remains CONDITIONAL; acquisition and processing remain unauthorised.

Additional current terms reference:
- Ethnologue, [Terms of Service](https://shop.ethnologue.com/policies/terms-of-service) — general terms and explicit reference to a separate Language Code Download Tables annex; the annex itself was not inspected.


## Current Ethnologue general terms scope clarification — 2027-01-02

The current Ethnologue Store [Terms of Service](https://shop.ethnologue.com/policies/terms-of-service) was opened and its operative sections inspected. The general terms identify SIL International as the contracting party for the Ethnologue platform (lines 283–288), state that content may not be republished, reproduced or reused without an express exception or separate licence (line 290), and restrict republication/mirroring/scraping/copying and derivative works absent written consent (lines 294–297). The page also says commercial or production use of Ethnologue content requires an appropriate licence (line 297).

Crucially, section 5 (line 302) explicitly identifies “Language Code Download Tables” as a platform area that may have an additional annex, and says that where the annex conflicts with the general terms, the annex governs the covered content. The specific annex was not linked or retrieved in this review. Therefore the general terms alone cannot be treated as the final terms for the ISO 639-3 code-table files. Nor should the historical table-use permission found in old archived captures be assumed to remain current without the annex.

This clarifies the legal research state but does not authorize acquisition. Keep the registry snapshot outside the training corpus and outside public Git until the exact current annex, exact current table artifact/release identity, and checksum are obtained and reviewed. The Tatoeba validator can remain a design-only validation component; do not embed a copied table or package containing it until terms are resolved. No registry or Tatoeba export was downloaded or processed, and no licence was accepted.


## Current French Terms of Use and language-table annex recheck — 2027-01-02

### Tatoeba's authoritative French terms

The English Terms of Use page was reopened and still reports that the terms entered into force on **24 April 2022**. Tatoeba states that where translated versions differ, the most recently updated French version prevails. A search-indexed Tatoeba language-fallback route exposed the original French Conditions Générales d'Utilisation, also reporting an effective date of 24 April 2022 and the same rule that the latest French version prevails. The direct `/fr/terms_of_use` route could not be opened by the web reader; the French original was surfaced through an untranslated-language fallback page instead. No newer effective date or amendment was found in this recheck, but this does not prove that no unindexed update exists.

The French text reinforces the existing safeguards: contributors are responsible for rights in their sentences; Tatoeba cannot systematically verify all content; it does not guarantee factual truth or translation accuracy; and content can be offensive, erroneous or problematic. It also says that terms changes take effect on publication and are not retroactive. Keep the French original as the authoritative legal text in any later rights review; the English page is a translation/reference only. Before any source-specific approval, preserve the exact French text and its retrieval date, and have the project owner/legal reviewer assess the applicable wording. No terms were accepted.

### Current Ethnologue language-table annex status

The current Ethnologue Store Terms of Service was reopened. The page's product terms say individual digital downloads are individually licensed and may not be redistributed, including by ingesting them into a shared database or posting them online. Its general terms prohibit republishing, reproducing or reusing platform content without an express exception or separate licence; restrict mirroring, scraping, copying, modification, derivative works and distribution without written consent; and require an appropriate licence for use in products, services or commercial/production purposes. The general fair-use section limits research/educational copying to 1,000 words per project.

Section 5 explicitly says that access to Language Code Download Tables may require an additional annex and that the annex governs if it conflicts with the general terms. The current page does not expose or link the specific annex. The annex and current official SIL download artifact remain unavailable in this review. This confirms that the general terms alone cannot clear the ISO 639-3 table for copying, embedding, redistribution or use in IPAD LLM.

**Required handling unchanged:** do not acquire, copy, commit, embed or redistribute the SIL/ISO table; do not accept any Ethnologue/SIL terms or contact the provider. Keep the language validator design-only and dependent on a separately approved, privately supplied registry snapshot after the exact current annex, release identity and checksum are reviewed. Keep Tatoeba's legacy exception mapping as a separate project-owned policy record, not merged into the ISO registry.

**Status:** no Tatoeba corpus or ISO/SIL registry downloaded, sampled, copied, committed or processed; no account or terms acceptance; no source approval; no split assignment. Tatoeba remains CONDITIONAL.
