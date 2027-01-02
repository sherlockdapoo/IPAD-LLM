# Phase 3 dataset readiness and candidate-priority crosswalk — 2027-01-01

## Purpose and decision

This document reconciles the current Phase 3 research shortlist, provenance matrix, acquisition-readiness record and merged acquisition/audit tooling. It distinguishes a small engineering pilot from a long-form corpus candidate so that different uses of the word “priority 1” do not conflict.

**Decision: Phase 3 is not complete. No source is approved. No real dataset files have been acquired, processed, tokenised, counted or assigned to splits.** Public rights research and local tooling are substantial, but the remaining data-engineering gates have not been executed.

Research and candidate ranking are not legal clearance. A source marked CONDITIONAL remains blocked until its exact immutable release, rights, upstream provenance, privacy/safety, quality and intended use are reviewed and the project owner explicitly approves that exact subset.

## 1. Two separate priority tracks

### Track A — first bounded engineering pilot: Tatoeba CC0-only original sentences

**Priority 1 for pilot engineering; CONDITIONAL, not approved.** Tatoeba's separate CC0-only original-sentence export is the clearest bounded candidate for validating a sentence-level ingestion and manifest workflow. It is not a sufficient standalone general-purpose training corpus.

Required before proposal for approval:
- Pin the exact weekly CC0-only export snapshot, source URL, retrieval date and file hash.
- Preserve the raw `Lang` values; verify the language-code standard and approve an English allowlist before normalisation.
- Exclude the general sentence export, translations, sentence pairs, audio, tags and other files not covered by the CC0-only scope.
- Complete privacy, safety, language, malformed-record, duplicate and quality review under a separately approved bounded inspection plan.
- Measure compressed/uncompressed size, peak RAM, temporary disk and processing time on the local laptop only after acquisition is separately approved.
- Keep the pilot separate from any training decision; no training or tokenizer update follows automatically.

Existing specification: [Tatoeba CC0 pilot validation spec](dataset-tatoeba-cc0-pilot-validation-spec-2027-01-01.md). Existing rights and subset analysis: [Tatoeba CC0 subset readiness audit](dataset-tatoeba-cc0-subset-readiness-audit-2027-01-01.md).

### Track B — first long-form English corpus candidate: EEBO-TCP Phase I / II

**Priority 1 for long-form historical English; CONDITIONAL, not approved.** EEBO-TCP is the strongest current long-form candidate in the provenance matrix. The TCP public-release statement concerns released text transcriptions, not ProQuest page images. The project pipeline is deliberately scoped to the pinned TCP catalogue and rows whose status is exactly `Free`.

The merged acquisition design currently pins catalogue repository `textcreationpartnership/Texts` at commit `c8ff5cf9a08a7b003032bf63f6b91cabec4254bb` and expects 32,853 unique Free identifiers. It writes to a private data directory outside Git, streams files, validates UTF-8/TEI, records SHA-256 and response metadata, and distinguishes explicit English from other or unverified language evidence. This expected allowlist count is a code-level fail-closed invariant, not a verified count of English works or a claim that 32,853 files have been acquired.

Outstanding before any source approval:
- Reconcile the official released-file lists and production status against the pinned catalogue; verify exact identifiers and exclusions.
- Confirm English at document/section level; optional language tags and mixed-language divisions mean missing tags do not establish English.
- Preserve only released, completed/edited transcriptions; exclude unedited/partly edited records, unreleased/pipeline records, and all page images.
- Review upstream/third-party content, privacy, historical personal data, and downstream model-distribution rights.
- Create an immutable selected-file manifest and obtain qualified legal review of material rights questions.
- Obtain explicit project-owner approval before any download command is run.

Existing pipeline specification: [EEBO-TCP acquisition pipeline](eebo-tcp-acquisition.md). The command requires an explicit `--download --confirm-approved-source` flag. It must not be run merely because the code is merged or tests pass.

### Track C — subsequent expansion candidates

- **legislation.gov.uk:** CONDITIONAL formal UK statutory prose; exact item notices, third-party components, personal data and bulk route still need scope-specific review.
- **EUR-Lex:** CONDITIONAL multilingual legal text; per-document rights, versions, third-party content and access route remain.
- **Taskmaster-2:** HOLD until participant consent/privacy evidence and exact release provenance are obtained. CC BY 4.0 documentation alone does not establish all participant-related rights.
- **Dolly 15K / ShareAlike datasets:** remain conditional/held pending component provenance and qualified review of ShareAlike implications for training and model distribution.
- **Wikipedia/Wikimedia:** HOLD pending qualified review of CC BY-SA/GFDL, attribution, imported page-level content and model-distribution implications.

### Auxiliary structured-data sources

Recent NBN Atlas, GBIF, BODC, NERC EDS and CEDA audits concern biodiversity/environmental records and structured scientific data. These are useful potential future domain-specific resources, but they are **not first-priority English prose corpora** for the text-only language-model baseline. Keep them in a separate structured-data track; do not inflate the readiness of the primary text corpus because more structured-data rights audits have been completed.

## 2. Existing engineering capability (implemented, not exercised on real data)

| Capability | Repository evidence | Actual status |
|---|---|---|
| Corpus manifest and token audit | `scripts/audit_corpus.py`, `src/ipad_llm/corpus_audit.py`, unit tests; merged PR #9 | **Implemented and tested on fixtures.** Refuses unapproved sources, unverified language/rights, missing approval evidence, path traversal and tokenizer revision mismatch. No real corpus counted. |
| EEBO-TCP controlled acquisition | `scripts/acquire_eebo_tcp.py`, `src/ipad_llm/eebo_acquisition.py`, `docs/eebo-tcp-acquisition.md`; merged PR #10 | **Implemented and tested with mocked networking/fixtures.** No live catalogue reconciliation or corpus download performed. |
| EEBO-TCP retry/identifier fixes | merged PR #12 | **Implemented and tests passed** for interrupted-read retries and dotted identifiers. No live acquisition performed. |
| Provenance matrix and source shortlist | `docs/dataset-provenance-matrix.md`, `docs/dataset-priority-candidate-shortlist-2027-01-01.md` | **Documented.** Exact source-level approvals and file manifests remain absent. |
| Tatoeba pilot validation design | `docs/dataset-tatoeba-cc0-pilot-validation-spec-2027-01-01.md` | **Specified only.** No export inspected or measured. |

Workflow evidence on merged tooling PRs:
- PR #9 commit `f7bf39318574584ac0e6863dcaba46f8886cf7da`: push CI and Tests passed; PR Dataset scalability, CI and Tests passed.
- PR #10 commit `7bc9530faf0c7da8025d89cb807d49f685b3afd1`: push CI and Tests passed; PR Dataset scalability, CI and Tests passed.
- PR #12 commit `72c78be415cc0f36843af9368da3c1c161525014`: PR Dataset scalability, CI and Tests passed.

These checks validate code against fixtures and CI environments; they do not validate a real dataset, legal clearance, local laptop performance or training behaviour.

## 3. Phase 3 exit gates

| Gate | Required evidence | Current state |
|---|---|---|
| Source choice | One exact source, version, scope and intended use selected | **Not approved** |
| Rights and provenance | Licence/terms, upstream authority, attribution, third-party rights and legal review | **Public research substantial; source-level clearance outstanding** |
| Release identity | Immutable source revision, exact file list, checksums and language evidence | **Partial for EEBO catalogue; no selected corpus manifest** |
| Acquisition | Approved retrieval, private storage, resumability, checksums and reconciled counts | **Not started** |
| Parsing/normalisation | Versioned schema and deterministic transformations with source lineage | **Not started on real data** |
| Privacy/safety/quality | Documented screening plus measured error, duplicate, language and content reports | **Not started on real data** |
| Local resource profile | Actual disk/RAM/time measurements on the HP laptop | **Not measured** |
| Token accounting | Exact project tokenizer and canonical serialization, split/source counts | **No real counts** |
| Split isolation | Train, train-validation, dev and final-held-out manifests; duplicate-group isolation; protected held-out access | **Policy specified; no assignments** |
| Reproducibility | Immutable manifests, checksums, configuration, transformation lineage and recovery evidence | **Tooling exists; no real dataset run** |

Phase 3 should not be marked complete until at least one exact source has passed all applicable gates and the owner has explicitly approved the source and the completed processing/split evidence. Training is a later phase and is not authorised by Phase 3 completion.

## 4. Current verified state

- Source register contains 403 entries; rights-triage register contains 385 entries. These counts measure research records, not approved sources or corpus coverage.
- No source is approved.
- No dataset has been downloaded, acquired, sampled, processed or tokenised.
- No real token count, quality report, duplicate report, local RAM/disk/time benchmark or split manifest exists.
- No train, train-validation, dev or final-held-out assignment has been made.
- No training, model, tokenizer, application or infrastructure change has been made as part of the current documentation-only research batch.
- No access account, API key, permission request, licence acceptance, contract, paid service or external compute has been initiated.

## 5. Next authorised work

Continue read-only work to resolve the two priority tracks: (1) verify the exact Tatoeba CC0-only snapshot and its language/field semantics from public primary sources; (2) reconcile the EEBO-TCP official released-file lists, production status and English-language evidence against the pinned catalogue. Prepare a precise approval proposal for the user, but do not create accounts, contact providers, download, sample, process, assign splits or train without separate explicit approval.

## 6. Scope and authority

This document records readiness, not permission. Current work is documentation/research only. No dataset acquisition, processing, split assignment, training, model/tokenizer/application/infrastructure modification, paid compute, credential creation or legal agreement acceptance is authorised. PR #14 remains open and unmerged; merge requires explicit user approval.

## Source documents

- [Dataset research index](dataset-research.md)
- [Priority candidate shortlist](dataset-priority-candidate-shortlist-2027-01-01.md)
- [Provenance and licence matrix](dataset-provenance-matrix.md)
- [Acquisition readiness and corpus audit](dataset-acquisition-readiness.md)
- [Tatoeba pilot validation spec](dataset-tatoeba-cc0-pilot-validation-spec-2027-01-01.md)
- [EEBO-TCP acquisition pipeline](eebo-tcp-acquisition.md)


## 7. Dated research and register update — 2027-01-02

This addendum supersedes the historical source-register and rights-triage maximums stated in section 4 above; it does not change the Phase 3 completion decision.

### Current research-register boundary

- The dataset source register's latest numbered source is **462** (Official PostgreSQL Documentation). Recent additions include sources 460–462 (Go documentation, Rust Book, PostgreSQL documentation).
- The rights-triage register's latest numbered entry is **444**. The latest three entries 442–444 correspond to Go, Rust and PostgreSQL documentation.
- These are register sequence identifiers, not counts of cleared, acquired, processed or approved datasets. They must not be reported as a count of approved sources. **No source is approved.**
- The source register and rights-triage register have distinct numbering sequences; do not compare their IDs as if they were the same count.

### Rechecked primary-source facts for the two priority tracks

**Tatoeba CC0-only pilot:** the official Downloads page states that weekly exports update every Saturday at 06:30 UTC. It distinguishes the general sentence export (CC BY 2.0 FR) from a separate CC0 export. The CC0 file schema is sentence ID, Lang, text and last-modified date. Tatoeba's contributor guidance limits CC0 submission to original sentences created by the contributor; translations and audio are outside this CC0 feature. The current page does not pin a stable filename, snapshot checksum or a definitive language-code standard for every raw Lang value. Preserve raw values and retain the existing CONDITIONAL disposition. No export was downloaded or sampled.

**EEBO-TCP long-form candidate:** the official TCP FAQ states that Phase I texts were publicly released in 2015 and Phase II texts in 2020, and says TCP imposes no restrictions on reuse of its released texts. The official project page reports 25,368 Phase I texts and 34,963 Phase II texts, while also describing a residual production pipeline/availability nuance. These public project totals must not be equated with the pipeline's **32,853 unique Free catalogue identifiers**: the latter is a fail-closed expected count for a particular pinned catalogue snapshot and status filter, not a verified count of English works or proof that every public release record is represented. Reconcile the pinned catalogue, official released-file lists and production status before proposing an exact allowlist. The public reuse statement concerns TCP text transcriptions, not ProQuest page images, and does not by itself clear third-party content or privacy concerns. Keep the source CONDITIONAL. No catalogue, XML text or corpus was downloaded in this review.

Primary evidence rechecked:
- Tatoeba Downloads: https://tatoeba.org/en/downloads
- Tatoeba CC0 contributor guidance: https://en.wiki.tatoeba.org/articles/show/cc0-contributions
- TCP FAQ: https://www.textpartnership.net/pages/faq.html
- TCP EEBO-TCP project page: https://textpartnership.net/pages/eebo-tcp.html

### Updated Phase 3 exit-gate status

| Gate | Status as of 2027-01-02 |
|---|---|
| Candidate research and public rights screening | **Substantial; still source-specific and not legal clearance** |
| Exact source/version/scope selected and owner-approved | **Not approved** |
| Legal rights and provenance clearance for a specific immutable subset | **Outstanding** |
| Acquisition | **Not started; no download authorised** |
| Real-data parsing, normalisation, privacy/safety and quality validation | **Not started** |
| Local laptop RAM/disk/time profile | **Not measured** |
| Real token accounting | **No real counts** |
| Train/train-validation/dev/final-held-out manifests | **No assignments** |
| Reproducible real-data run and recovery evidence | **Not exercised** |

**Decision remains: Phase 3 is not complete.** The next research task is to reconcile the pinned EEBO catalogue against official release/production evidence and to prepare (not execute) a precise Tatoeba snapshot/language-scope approval proposal. Any acquisition, sampling, processing, tokenisation, split assignment or training requires separate explicit project-owner approval.

### EEBO-TCP released-file reconciliation — additional blocker identified 2027-01-02

A closer read of the official TCP FAQ reveals a necessary gate that must be explicit in the acquisition specification:

- The EEBO bulk folder contains Phase I/II files plus an unedited tranche; some bulk files were never edited or only partly edited and are not present online.
- TCP identifies 4,080 unedited/partly edited EEBO-TCP files without bibliographic headers.
- The extracted EEBOdat list includes completed/released texts and also records never completed or never placed online but present in bulk downloads.
- TCP separately links a “MARC for released EEBO-TCP files” list and explicitly says unreleased pipeline files are not included there.

Consequently, the acquisition tool's current exact-Free catalogue filter and 32,853-ID count are not sufficient evidence that every candidate is a released, completed text. Before any download, selected TCP IDs must be reconciled against the released-only MARC list and the EEBOdat production fields. Explicitly exclude the unedited/partly edited tranche and unreleased/pipeline records. The source lists themselves were not downloaded in this review because they are not needed to establish the gate; their contents and exact per-ID reconciliation remain outstanding.

The existing acquisition code was not changed. The acquisition specification now records this as a required implementation/test gate. The EEBO-TCP candidate remains CONDITIONAL, not approved; no source files were acquired. The next practical research/engineering proposal should specify the release-manifest reconciliation and tests before any acquisition is considered.

## Taskmaster-2 rights/provenance screen — 2027-01-02

The official Google Research Datasets repository was inspected at pinned commit `d92cb6af3005f1dc09c39e75e7daf4a04905e00b`. The TM-2 README gives an explicit CC BY 4.0 dataset notice and reports 17,289 dialogues across seven domains. GitHub directory metadata identifies seven JSON files with a combined uncompressed object size of 122,107,554 bytes (about 116.45 MiB); these are API-reported file sizes, not a downloaded archive size or a local performance measurement. Git blob IDs are not SHA-256 checksums.

The README describes spoken Wizard-of-Oz collection with crowdsourced users and call-centre operators, user utterances transcribed from speech, assistant turns written then played via TTS, and two included annotation streams. It permits transcription corrections that may insert/delete turns or replace phrases. The reviewed release materials do not document participant consent/notice, ethics review, PII/privacy controls or withdrawal/removal terms. Therefore Taskmaster-2 is **CONDITIONAL as a research candidate, with acquisition/training on HOLD** pending independent privacy/participant-rights evidence and legal review of the exact licence scope for commercial training/model distribution. Treat it as supplementary, domain-specific dialogue, not general factual knowledge.

Full audit: [Taskmaster-2 rights, provenance and corpus-suitability audit](dataset-taskmaster-2-rights-and-corpus-suitability-audit-2027-01-02.md). Source register 463 and rights-triage entry 445 record the decision. No corpus file, sample or audio was downloaded; no processing or split assignment occurred.

## EEBO-TCP reconciliation design proposal — 2027-01-02

Read-only inspection of `src/ipad_llm/eebo_acquisition.py`, `scripts/acquire_eebo_tcp.py` and `tests/unit/test_eebo_acquisition.py` confirmed that the current acquisition path filters only the pinned `TCP.csv` rows whose status is Free (expected 32,853), then constructs per-text XML URLs. Existing tests do not assert released-only MARC membership or EEBOdat completion/release state. The acquisition journal also has no release-manifest digest.

Added [EEBO-TCP released-manifest reconciliation design](eebo-tcp-release-manifest-reconciliation-design-2027-01-02.md). It specifies a fail-closed intersection of Free catalogue IDs, official released-only MARC IDs and EEBOdat IDs with documented completed/released state; explicit exclusion of the 4,080 unedited/partly edited tranche and unreleased pipeline records; deterministic manifest provenance; manifest-bound resume; and unit/regression/mock-integration acceptance tests. Actual metadata schemas and field semantics remain unknown because the official linked lists could not be retrieved in this review. No implementation or tests were changed/run. No metadata lists, XML files or corpus were downloaded. Do not run `--download` until all gates and separate owner approval are satisfied.

## Tatoeba CC0 export artifact identity — additional source-code verification, 2027-01-02

The pinned official Tatoeba source revision `0f5ef70a7aa1169e888a6f474d03cf3d2a36f74c` resolves the artifact naming convention: the all-language archive is `sentences_CC0.tar.bz2` (containing `sentences_CC0.csv`); the export pipeline also produces per-language `per_language/{code}/{code}_sentences_CC0.tsv.bz2` files. The per-language splitter routes both empty and MySQL `\\N` values to the `unknown` directory while retaining the original row. The pinned helper constructs the archive URL and discovers language files from the generated export directory.

This is a source-derived naming convention, not proof of a current live archive, current snapshot date or checksum. The public Downloads page says exports update Saturdays at 06:30 UTC but publishes no checksum or immutable snapshot identifier in the reviewed page. A future approved acquisition must record the exact bytes, retrieval time, HTTP validators if available, sizes and SHA-256. Preserve raw `Lang` values and distinguish null, empty, literal placeholders and valid codes. The SQL's `correctness > -1` predicate must not be interpreted as a substantive quality review because the pinned schema documents the field as currently unused.

Updated Tatoeba pilot spec and readiness audit. Source remains CONDITIONAL; no data downloaded, sampled or processed; acquisition and split assignment remain unauthorised.

## Tatoeba language-code validation — 2027-01-02

The pinned Tatoeba API schema allows lowercase alphabetic language codes of length 3–4 and explicitly describes ISO 639-3 codes **or exceptional Tatoeba codes**. The database stores language fields in nullable `varchar(4)` columns. The official policy page lists 22 legacy exceptions and warns the list may not be exhaustive: most are macrolanguages; `ber` and `nah` are ISO 639-2/5 collections; `cycl` is not in ISO 639-3. The export pipeline separately routes empty and MySQL `\\N` fields to an `unknown` folder while retaining raw rows.

The future validator must preserve raw values; pin an ISO 639-3 registry and Tatoeba exception-list snapshot separately; classify SQL NULL, empty, literal placeholders, valid ISO codes, documented exceptions and unresolved codes distinctly; and quarantine unrecognised non-ISO values. Regex shape alone is insufficient. Do not use a strict three-letter ISO-only filter, and do not treat `unknown` as a code. Actual export language frequencies and null/unknown counts remain unmeasured because no export has been acquired.

Detailed requirements and source blobs are in the updated Tatoeba pilot validation spec and subset readiness audit. Source remains CONDITIONAL; no data acquisition, sampling or split assignment authorised.

## ISO 639-3 reference-registry rights and provenance — 2027-01-02

SIL's ISO 639-3 code-table terms (found in an archived capture; live SIL page was inaccessible during this review) state that the identifiers may be incorporated into commercial or non-commercial software if attribution is given, identifiers are not modified/extended, and the product does not provide a means to redistribute the code set. ISO identifies SIL as the Set 3 Language Coding Agency and says ISO language codes are free to use; this does not eliminate the separate SIL code-table distribution conditions.

Do not commit SIL's raw code-table archive or extracted tables to the public repository. If acquisition is separately approved later, obtain it only from SIL's official distribution site, record exact artifact provenance and SHA-256 privately, keep it outside Git, and reconfirm the live terms. Keep Tatoeba's legacy exceptions as a separate policy layer; never relabel them as ISO codes. A validator must fail closed when its local registry snapshot lacks a recorded revision and checksum, and must not silently fetch/refresh it.

The live official SIL release filename/date/checksum and current terms remain unverified; the third-party package's reported 2026-10-15 data date is not an authoritative pin. No registry or corpus downloaded. Tatoeba remains CONDITIONAL; acquisition/processing unauthorised.

## EEBO-TCP release-manifest schema gate — 2027-01-02 follow-up

A fresh review of the official TCP FAQ confirms that EEBOdat is a line-oriented SGML production-history list whose records include separate workflow fields, and that its extracted list includes both completed/released and never-completed/never-online texts. The separate released-only EEBO MARC file explicitly excludes unreleased pipeline files. XML P4/P5 headers are generated from MARC and are less comprehensive than the source MARC. Bulk folders also contain unedited/partly edited files, including a 4,080-file EEBO tranche without bibliographic headers. Therefore neither bulk-folder membership, XML presence, TEI-header presence, nor EEBOdat membership alone proves release.

The FAQ's current links to EEBOdat, its DTD and released-only MARC were readable as links but the three resource bodies were inaccessible to the research reader. Actual field names, grammar, controlled values, MARC identifier tags/subfields and per-ID mappings remain unknown. Keep the existing fail-closed three-way reconciliation proposal (pinned Free catalogue ∩ released-only MARC ∩ DTD-proven completed/released EEBOdat state) as design only. No schema may be guessed; no acquisition or parser implementation may proceed until exact official metadata bytes and DTD are inspected under separate approval.

The TCP FAQ says transcript texts are public domain/unrestricted for reuse, but the commercial source page images remain separately restricted; IPAD LLM scope remains transcript-only. See the detailed [EEBO-TCP release-manifest reconciliation design](eebo-tcp-release-manifest-reconciliation-design-2027-01-02.md).

## EEBO-TCP released-title XML index — additional discovery, 2027-01-02

The official TCP [released-title lists index](https://www.textpartnership.net/docs/filelists/release_lists.html) says its human-readable lists are XML files rendered with CSS and are machine-readable. It provides EEBO Phase 1, Phase 2 and combined-phase lists in several sort orders, with displayed identifiers including TCP ID, Bib ID and VID. This creates another plausible route for verifying released-title membership and cross-checking the released-only MARC list.

The index is readable, but its linked XML files are inaccessible to the current research reader. Their actual XML schema, stable identifier field, coverage, duplicate behaviour and equivalence to the .mtxt export are unverified. Treat this as a research lead only—not as an allowlist, replacement release gate, or basis for parser implementation. Next step is approved read-only retrieval and inspection of the exact XML artefacts, followed by reconciliation against the official released-only MARC and DTD-proven EEBOdat completion evidence. No metadata or corpus was downloaded; EEBO acquisition remains blocked and unauthorised.


## Metadata verification blockers — 2027-01-02 follow-up

**EEBO-TCP:** The exact official combined released-title XML URLs were retried using the web reader and an available direct HTTPS retrieval route. The reader returned inaccessible-resource errors; the execution environment could not resolve DNS and received no HTTP response. No XML bytes, headers, size or checksum were obtained. Schema, stable ID field, completeness and equivalence to released-only MARC remain unknown. The XML index is still a research lead only; released-only MARC and DTD-proven production completion remain required gates.

**Tatoeba language validation:** The current Ethnologue Store Terms of Service now confirms that Language Code Download Tables may be subject to a separate annex, and that the annex controls over conflicting general terms. The specific annex and canonical SIL download page remain inaccessible. This does not establish the exact SIL code-table licence or a redistribution right. Keep registry acquisition and embedding blocked until the exact artifact and applicable current terms are verified. The validator remains separate from the training corpus.

No data was acquired or processed, no source was approved or assigned to splits, and no code/model/training/app/infrastructure changes were made.
