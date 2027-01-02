# EEBO-TCP public-release acquisition pipeline

**Scope:** records marked Free in the pinned TCP catalogue.  
**Catalogue repository:** textcreationpartnership/Texts  
**Catalogue commit:** c8ff5cf9a08a7b003032bf63f6b91cabec4254bb  
**Expected allowlist:** 32,853 unique TCP identifiers.  
**Data destination:** a private directory outside the Git checkout.

## Safety and rights boundary

The tool reads TCP.csv from the immutable catalogue commit and accepts only rows whose Status is exactly Free (case-insensitive). It rejects duplicate or malformed identifiers and fails closed if the allowlist count is not exactly 32,853. It constructs only the per-text public XML URLs. It does not run cloneall.sh or graball.sh, retrieve ProQuest page images, include the additional 4,080 unedited/partly edited bulk files, or access restricted records.

The TCP public-release statement applies to released transcriptions, not page images. The acquisition result is not a legal opinion or project training approval. The pipeline records integrity and language evidence; it does not decide copyright status, consent, privacy, model-distribution rights, or whether a text may enter training. Keep the source decision at CONDITIONAL until all project gates have been independently reviewed.

## Storage and output

Keep the corpus outside the repository, for example:

    C:\IPAD-LLM-data\EEBO-TCP

The tool refuses a data root inside the current Git working tree. It writes:

- xml\<TCP-ID>.xml — downloaded TEI XML files;
- eebo-tcp-acquisition.json — resumable state, per-file SHA-256, byte size, HTTP ETag/Last-Modified where available, validation status and errors;
- temporary .part files during transfers, removed after failed attempts.

Do not add corpus files, acquisition state, or reports to Git. The state file contains source IDs and integrity metadata; retain it privately with the corpus.

## Validation and status semantics

Each response is size-limited, streamed to a temporary file and atomically renamed only after validation. The downloader checks UTF-8, rejects DTD/entity declarations, parses XML, requires a TEI root, and looks for explicit xml:lang or TEI language/@ident evidence.

- valid_english: explicit language evidence is English (eng or en).
- language_hold: explicit evidence indicates another language or mixed language tags.
- language_unverified: no explicit language evidence was found.
- download_failed: retrieval failed after bounded retries.
- existing_file_invalid: a pre-existing file failed validation; it is preserved for diagnosis and not silently overwritten.

Only valid_english is a candidate for subsequent English-only review. It is not automatically approved for processing or training. The current audit is metadata-based and does not perform human review of language at section level, near-deduplication, or benchmark contamination checks.

The XML URL uses the per-text repository's master ref because TCP publishes each text as a separate repository. The state records ETag/Last-Modified when supplied and always records the downloaded content SHA-256. These validators and hashes preserve the exact acquired bytes, but they are not a cryptographic upstream commit pin; if the upstream repository changes, reacquisition must be treated as a new snapshot and compared, never silently substituted.

## Commands

First, inspect only the pinned catalogue. This does not download XML files:

    uv run python scripts/acquire_eebo_tcp.py --data-root C:\IPAD-LLM-data\EEBO-TCP --catalog-only

The download command is deliberately explicit and requires a confirmation flag:

    uv run python scripts/acquire_eebo_tcp.py --data-root C:\IPAD-LLM-data\EEBO-TCP --download --confirm-approved-source

Optional controls: --workers (1–8, default 4), --timeout (seconds), and --retries. The tool checkpoints its state periodically and resumes only when the existing file hash matches the saved result. Failed files are retried on a later run. A pre-existing corrupt file is never overwritten automatically; move it aside manually only after preserving it for diagnosis.

**Do not run the download command until the pull request has been reviewed and merged and the project owner separately confirms starting the local acquisition.** Preparing this pipeline is not permission to start the laptop download.

## Testing

Automated tests use small in-memory TEI fixtures and mocked networking. They do not contact TCP or download any corpus files. The existing Windows and Ubuntu CI matrix exercises Python 3.11, 3.12 and 3.13.

## Critical pre-acquisition release-manifest gate — 2027-01-02

The official TCP FAQ makes an important distinction that the current catalogue filter alone does not resolve:

- The public bulk-download folder contains EEBO Phase I/II files **and an unedited tranche**. TCP says some bulk files are not present online because they were never edited or were only partly edited.
- The FAQ identifies a 4,080-file EEBO-TCP unedited/partly edited tranche, supplied without bibliographic headers.
- The extracted EEBOdat production list includes both texts completed and released online **and** texts never completed/never placed online but included in bulk downloads.
- TCP separately links a **“MARC for released EEBO-TCP files”** list and explicitly describes it as excluding unreleased pipeline files.

Therefore, the current tool's exact Free catalogue-status filter and 32,853-ID fail-closed count are **not, by themselves, a sufficient released-corpus allowlist**. Before any download can be authorised, the acquisition design must reconcile each selected TCP ID against the official released-only MARC list and the EEBOdat production fields, and demonstrate that the selected record is completed/released. The 4,080 unedited/partly edited tranche and all unreleased/pipeline records must be excluded even if present in a bulk folder or a broad transcribed-text list.

The current pipeline code has not been changed in this documentation-only research batch. Treat this as an outstanding implementation and test gate; do not run the download command until the released-file reconciliation is implemented, independently verified and the exact source/scope is separately approved by the project owner.

Primary evidence: TCP FAQ, especially “Can I download the raw files?”, “Do the TCP files come with bibliographic metadata?”, and the linked released-only MARC description: https://www.textpartnership.net/pages/faq.html

## Released-manifest reconciliation design — 2027-01-02

The detailed fail-closed design is now recorded in [EEBO-TCP released-manifest reconciliation design](eebo-tcp-release-manifest-reconciliation-design-2027-01-02.md). The current implementation reads only the pinned catalogue's exact-Free rows and does not consult the released-only MARC list or EEBOdat production fields. The 32,853 count is therefore a Free-catalogue invariant only, not a released-text count. The proposed eligible set is the intersection of Free catalogue IDs, released-only MARC IDs and EEBOdat IDs whose documented production fields prove completion and release. Actual metadata schemas/status values must be inspected from official sources before implementation; unknowns fail closed. This remains a design proposal only: no code or tests changed, no metadata lists or corpus downloaded, and `--download` remains prohibited pending implementation, verification and separate owner approval.

## Official FAQ evidence refinement — 2027-01-02

The current official FAQ confirms that the public bulk-download folder is not a release allowlist: it includes files never edited or only partly edited, including a 4,080-file unedited/partly edited EEBO-TCP tranche without bibliographic headers. TCP describes the combined Phase I/II corpus in rounded terms (about 64,000 searchable texts/about 65,000 works), while separately identifying the unreleased bulk tranche. These figures are descriptive and must not replace per-ID release evidence or the existing 32,853 Free-catalogue invariant.

The FAQ distinguishes P4/TCP XML (the generally recommended UTF-8 format with MARC-derived TEI headers), SGML and P5 XML; it notes that the P5 EEBO-2 version was not available on GitHub in its description. Keep format/version provenance separate. The FAQ also says the TCP transcriptions are public domain with no TCP-imposed reuse restrictions, while the original page images belong to ProQuest and are not redistributable by TCP. The pipeline remains transcript-only.

The FAQ links to EEBOdat (https://www.textpartnership.net/code/eebodat.allreceived.sgm), the DTD (https://www.textpartnership.net/code/mdata4.dtd) and released-only MARC (https://www.textpartnership.net/code/eebo_MARC.mtxt). These exact metadata targets were attempted via the web reader and returned inaccessible-resource errors; no bytes or field values were obtained. The release-list HTML index is accessible, but its linked XML bodies remain inaccessible. No code or tests changed, and no acquisition was run.


## Read-only code-path gate review — 2027-01-02

At main commit 18507ea19e5125c1e0ca87d403cd44864e35bd89, the acquisition module filters only Status=Free and enforces an expected count of 32,853. It does not yet apply the released-only MARC set or DTD/EEBOdat production-completion gate. The CLI's --catalog-only path reads the catalogue and reports first/last IDs without downloading XML; the --download path requires --confirm-approved-source. The unit test confirms that acquisition refuses to start when that boolean is false.

The confirmation flag is only a caller-supplied boolean and is not linked to a verified source-approval register. If set, the current implementation schedules every Free-status record. Because the official FAQ says bulk availability includes never-edited/partly edited files, this is not sufficient for release eligibility. Do not execute --download. Before separately approved acquisition, implement and test the F ∩ R ∩ P eligibility gate and fail closed on unknown status. This was a read-only inspection; no command, catalogue fetch, XML download, code change or test run occurred.


## Official Phase II release-wording reconciliation — 2027-01-02

A fresh comparison of the official FAQ and the dedicated EEBO-TCP project page found that their aggregate Phase II wording should not be used as an ID-level allowlist. The FAQ says Phase II texts were opened publicly on 1 August 2020 and describes nearly 40,000 produced texts; the dedicated page says nearly 40,000 were funded, about 35,000 had been released, 34,963 were available since 2020, and several thousand more might not appear online and remained “as is” for the asking. The FAQ also expressly says bulk downloads include never-edited/partly edited files, and its metadata section distinguishes EEBOdat (completed/released plus never-completed/unreleased) from the released-only MARC list (unreleased pipeline excluded).

Interpret the public-domain/no-restrictions statement as applying to actual TCP transcription texts released by TCP, not every planned, selected, pipeline or bulk-folder record. Keep per-ID eligibility fail-closed at E = F ∩ R ∩ P. The released-only MARC is the primary release-membership evidence; inspect the real DTD/EEBOdat fields before defining P, and stop if the fields cannot prove completion/release. Do not substitute Phase I/II aggregate totals, the 32,853 Free catalogue count, XML title-list counts or archive membership. ProQuest page images remain excluded. No metadata/corpus files were downloaded, no code/tests changed and no acquisition was run.

Sources: https://www.textpartnership.net/pages/faq.html ; https://www.textpartnership.net/pages/eebo-tcp.html


## Metadata-only inspection outcome — 2027-01-02

Project-owner approval covered read-only inspection of official EEBO-TCP metadata only. The current official FAQ links `eebodat.allreceived.sgm`, `mdata4.dtd` and `eebo_MARC.mtxt`, but those exact files returned inaccessible-resource errors through the available web reader. No bytes were retrieved from those current URLs.

A historical official TCP GitHub snapshot (`textcreationpartnership/TCPTools`, commit `6f2cc9ab6d3744fbdbbbeb8e76bcef3bd06524f0`, 2014-11-05) exposes `mdata3.dtd` and `eebodat0.sgm`. The DTD says `D` is a proofing disposition (e.g. 3R/3A/3Y), `DDAT` is delivery to ETS, and `ODAT` is the date a file became available online. The first 20 lines of the historical EEBOdat show records with DDAT but no ODAT, and records with no production fields; this confirms that identifier presence, delivery, or proofing acceptance alone cannot establish online release. This is historical schema/data evidence only, not a validated mapping for the currently linked DTD 4.0 and EEBOdat file.

The official `textcreationpartnership/Texts` GitHub repository contains a broad `TCP.csv` index. Its README describes it as a list of EEBO-TCP texts. The CSV schema is `TCP, EEBO, VID, STC, Status, Author, Date, Title, Terms, Pages`; sampled rows include `Status=Free`, but the schema has no dedicated released/pipeline field. Its latest file commit is 2015-01-04 (`738a553aa6102261bdae52267919da2a1b66fef9`), so it is not a current released-only MARC manifest and cannot replace that official list.

**Gate decision unchanged:** Free catalogue membership alone is insufficient. Keep the designed F ∩ R ∩ P intersection, with the official released-only MARC list as primary release-membership evidence and current EEBOdat/DTD as corroboration. Do not treat D=3A/3Y or DDAT as release proof. The current MARC, DTD 4.0, EEBOdat allreceived file and released-title XML bytes remain unavailable; do not implement a current status mapping or run `--download` until those exact sources are obtained and inspected.

Scope was respected: no full metadata list, corpus XML, transcript text, page image, archive, or sample transcript was downloaded. No acquisition, processing, tokenisation, split assignment, training, code change or test run occurred. Detailed evidence and source identities are recorded in [the reconciliation design](eebo-tcp-release-manifest-reconciliation-design-2027-01-02.md).
