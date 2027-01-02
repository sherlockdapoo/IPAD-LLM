# EEBO-TCP released-manifest reconciliation design — 2027-01-02

**Status: design proposal only. No implementation is authorised or performed by this document.** The current acquisition path must remain blocked until the released-only metadata sources have been inspected, their schemas mapped, the reconciliation implemented and tested, and the exact source/subset separately approved.

## 1. Why this gate exists

The official TCP FAQ distinguishes three things that must not be treated as equivalent:

1. The pinned TCP catalogue's `Status = Free` records.
2. The extracted `EEBOdat` production list, which includes completed/released texts and also some texts never completed or never placed online but included in bulk downloads.
3. The separate `MARC for released EEBO-TCP files` list, which the FAQ says excludes unreleased pipeline files.

The FAQ also identifies a tranche of 4,080 unedited or partly edited EEBO-TCP files in the bulk folders, without bibliographic headers. The bulk folders therefore are not a release allowlist.

Primary source: [TCP FAQ](https://www.textpartnership.net/pages/faq.html), particularly questions 5 and 20. The linked metadata resources are:
- `EEBOdat`: https://textpartnership.net/code/eebodat.allreceived.sgm
- `MARC for released EEBO-TCP files`: https://textpartnership.net/code/eebo_MARC.mtxt

The linked resources could not be retrieved by the available web reader during this review. Their actual bytes, schemas and per-ID records remain uninspected. No list or corpus was downloaded.

## 2. Current implementation gap (read-only source inspection)

At the current PR head, `src/ipad_llm/eebo_acquisition.py`:
- pins `textcreationpartnership/Texts` at `c8ff5cf9a08a7b003032bf63f6b91cabec4254bb`;
- reads `TCP.csv` and accepts rows whose `Status` is exactly `Free` after case-folding;
- enforces `EXPECTED_FREE_COUNT = 32_853`;
- constructs one XML URL for every accepted ID; and
- `acquire_eebo_tcp()` calls `load_free_catalog()` directly before scheduling XML downloads.

The current acquisition state records the catalogue commit/hash and expected Free count, but no released-only MARC or EEBOdat manifest identity. `scripts/acquire_eebo_tcp.py --catalog-only` reports the Free-catalogue subset only. Existing unit tests cover the Free filter, ID syntax, URL construction and XML validation; they do not test released-file membership or production-state reconciliation.

Therefore the 32,853 count is only a pinned-catalogue filter invariant. It is not a verified count of completed, released texts and must not be reused as the expected count of the final release allowlist.

## 3. Required authoritative inputs and schema discovery

Before implementation, obtain and archive the following metadata only after separate project-owner approval to inspect those release manifests:

| Input | Required role | Unknowns that must be resolved from the actual source |
|---|---|---|
| Pinned `TCP.csv` | Existing catalogue eligibility and stable TCP identifiers | Exact catalogue schema/version and current Free-count invariant |
| Official `EEBOdat` | Production-history cross-check | DTD/record grammar, TCP-ID field, field order, controlled values and which field(s) prove completion and online release |
| Official released-only EEBO-TCP MARC list | Positive release membership | MARCedit record delimiters, identifier fields, repeated/alternate identifiers and duplicate handling |
| Official documentation/DTD for the `.dat` files | Interpret EEBOdat without guessing | Formal definitions for each production field and status value |

Do not infer field names, record positions, status strings, or release semantics from filenames or examples found in secondary sources. Read the official DTD/documentation and actual approved metadata snapshot first. If the DTD does not fully define a field, mark it unresolved and fail closed until authoritative clarification is available.

The current official links are HTTP resources rather than immutable Git revisions. For any later approved inspection, preserve the exact retrieved bytes privately with URL, UTC retrieval time, HTTP validators if supplied, byte size and SHA-256. A later change to either list creates a new manifest version; do not silently substitute it.

## 4. Proposed fail-closed reconciliation

After schema mapping is independently reviewed, construct three ID sets:

- **F** — unique, syntactically valid TCP IDs whose status is exactly Free in the pinned catalogue.
- **R** — unique TCP IDs represented by the official released-only MARC list.
- **P** — unique TCP IDs in EEBOdat whose documented production fields unambiguously establish that the transcription was completed. Record online-placement state separately; do not make online placement a prerequisite for eligibility unless the source's formal release policy explicitly requires it.

The eligible set is:

`E = F ∩ R ∩ P`

This intersection is intentionally conservative. It does not assume that presence in the general EEBOdat list or in a bulk folder proves release. Every candidate must have a positive record in all three sources. The MARC list is the positive released-file evidence; EEBOdat supplies the production-completion cross-check; the catalogue retains the existing Free-status restriction.

**Important distinction: not online does not necessarily mean unreleased.** TCP's current mission/history page says all four major projects' texts are now free of licensing or copyright restrictions, and separately notes that about 4,000 EEBO titles have yet to go online but are available as bulk downloads. Therefore an online-placement field, if present, must be retained as provenance/status information but must not automatically exclude a completed text that is positively present in the official released-only MARC list. The actual DTD and records must establish which field proves completion; the released-only MARC list remains the positive release-membership gate. Do not conflate `completed`, `released`, and `placed online` as interchangeable states. Source: [TCP: Mission and History](https://textpartnership.net/pages/about-the-tcp.html), especially the use/access and project-history sections.

For every ID, retain a reconciliation row containing:
- TCP ID exactly as represented by each source (do not silently normalise IDs);
- catalogue status and catalogue snapshot hash;
- released-MARC membership and source-record locator;
- EEBOdat production fields, interpreted state and source-record locator;
- final decision (`eligible` or `excluded`) and one or more stable reason codes;
- XML URL only for eligible IDs; and
- manifest-policy version.

Expected exclusion reasons include `not_free`, `not_in_released_marc`, `not_completed`, `not_released_online`, `unedited_or_partly_edited`, `missing_production_evidence`, `duplicate_identifier`, `malformed_identifier`, `conflicting_source_records` and `unknown_status_value`. The actual status mapping must be based on the official DTD and fields, not these proposed reason-code names.

Do not treat a missing MARC record, a missing EEBOdat record, an unknown production value, a duplicate, or a disagreement as a warning that can be overridden by the Free status. Each must block that ID; malformed source structure, unrecognised status values or unexplained duplicate records should block the entire manifest build.

The FAQ identifies a 4,080-file EEBO tranche in SGML/XML without bibliographic headers and explains that bulk folders can contain texts never edited or only partly edited. Do not assume that every file lacking an online record is unreleased, or that absence of a TEI header alone identifies an ineligible item. Use official released-list membership and documented production-completion fields. If the actual metadata cannot reliably distinguish completed/released texts from unreleased pipeline records, the reconciliation is not complete and no XML downloads may begin.

## 5. Manifest identity and acquisition integration

The output should be a deterministic, machine-readable release manifest with:
- schema and policy version;
- all three input URLs, pins/snapshot identifiers, retrieval timestamps, byte sizes and SHA-256 digests;
- parser versions and the official DTD/schema revision used;
- counts for raw records, unique IDs, duplicates, malformed records, unknown states, eligible IDs and every exclusion reason;
- the sorted eligible ID list and its own SHA-256 digest; and
- the complete per-ID reconciliation ledger, stored outside Git with the corpus.

A future metadata-only command (for example, `--release-manifest-only`) should be separate from the XML download command and must never fetch per-text XML. The download path should consume the already-built manifest, not independently reconstruct an allowlist from `TCP.csv`. It must verify the manifest digest and policy version before scheduling any XML request.

The acquisition state/resume journal must record the release-manifest digest and all input snapshot hashes. Resume must fail closed if any pin, digest, policy version or selected-ID list differs. Existing results from the old Free-only scope must not be silently carried into the new release-manifest scope; require a deliberate, auditable state migration or a clean new acquisition state.

Keep the existing out-of-repository data-root rule, bounded workers, response-size limit, TEI validation, SHA-256 integrity, atomic file publication and explicit owner confirmation. None of these controls replaces release-manifest eligibility.

## 6. Required tests before any implementation can be accepted

Use small synthetic fixtures derived from the documented schemas only after the real source formats are inspected. Tests must not contact TCP or download any corpus text.

Minimum unit and integration cases:
1. A record present in Free catalogue, released MARC and EEBOdat with documented completed/released state is eligible.
2. Free but absent from released MARC is excluded.
3. Free and present in EEBOdat but absent from released MARC is excluded, including unreleased pipeline records.
4. A released-MARC ID with missing or non-terminal EEBOdat evidence is excluded.
5. Explicit unedited/partly edited production states are excluded.
6. Unknown status values, missing required fields, malformed IDs, duplicate IDs and conflicting records fail closed.
7. IDs with punctuation/dotted suffixes are preserved exactly and joined without lossy normalisation.
8. A schema/DTD change or input digest mismatch invalidates the prior manifest.
9. The manifest output is deterministic for identical inputs and policy.
10. The manifest-only command makes no per-text XML requests.
11. The download path never requests an ID absent from the verified manifest, even if that ID is Free in the catalogue.
12. Resume refuses a state file built under the old Free-only policy or a different release-manifest digest.
13. The old 32,853 invariant remains explicitly named and tested as the Free-catalogue count only; it is not asserted as the new released allowlist size.

Add regression tests around the current public acquisition entry points so no call path can bypass manifest validation. Run the full supported Windows/Ubuntu and Python-version CI matrix after implementation. A passing parser test against invented field names is not sufficient; the real official schema and field semantics must first be evidenced.

## 7. Acceptance gates and current status

- [ ] Official EEBOdat and released-only MARC bytes obtained under separate approval.
- [ ] DTD/schema and field semantics documented from official sources.
- [ ] Every selected ID reconciled across F, R and P; completion, release membership and online-placement state are recorded as distinct facts.
- [ ] Unreleased pipeline IDs are demonstrably excluded; lack of online placement or a TEI header is not used as a stand-alone exclusion rule.
- [ ] Manifest schema, deterministic digest and exclusion ledger reviewed.
- [ ] Unit, regression and mocked integration tests pass.
- [ ] Download entry point requires the verified manifest and cannot fall back to the Free-only list.
- [ ] Resume state is bound to the manifest digest and policy version.
- [ ] Independent review confirms the exact candidate allowlist.
- [ ] Project owner separately approves the exact source/subset and any acquisition.

**Current result:** none of these implementation/approval gates is being claimed complete. This is a documentation-only design proposal. No official metadata lists or XML files were downloaded; no code or tests were changed or run. EEBO-TCP remains CONDITIONAL, not approved. Do not run `--download`.

## 8. Further official FAQ review — metadata relationships and unresolved evidence (2027-01-02)

A fresh review of the live TCP FAQ clarifies the metadata model and strengthens the release gate, but it does **not** resolve the underlying field-level schema questions.

### Additional facts established by the official FAQ

- The production-history `.dat` files are described as SGML-encoded, one record per line. The production process was recorded in separate fields as items were selected, keyed, proof-read, edited and placed online.
- The extracted `EEBOdat` list includes both records completed and released online **and** records never completed or never placed online that still appear in bulk downloads. Its mere membership is therefore not a positive release signal.
- The separate `MARC for released EEBO-TCP files` is explicitly described as excluding unreleased pipeline files. TCP stores these bibliographic records in MarcEdit text form (`.mrk` or `.mtxt`); the FAQ says they can be transformed to binary MARC or MARCXML using MarcEdit's MARCmaker.
- The P4 and P5 XML headers are derived from MARC records through an XSLT/MARCXML step. The FAQ explicitly warns that these headers are less comprehensive than the underlying MARC and that some information requires tracing from XML header back to MARC and then to the production `.dat` file.
- The bulk download folders contain some files absent from the online collection because they were never edited or only partly edited. The FAQ identifies a 4,080-file EEBO tranche in SGML and XML without bibliographic headers. Bulk-folder membership and presence of an XML file are not release evidence.
- TCP says the transcription texts themselves are public domain and unrestricted for reuse; that does not make every item in the bulk folder a completed/released text, nor does it grant rights to redistribute the underlying commercial page images. This project is considering transcript text only, not page images.

### Links and retrieval outcome

The current official FAQ links the following resources:
- EEBOdat: `https://textpartnership.net/code/eebodat.allreceived.sgm`
- Production-history DTD: `https://textpartnership.net/code/mdata4.dtd`
- Released-only EEBO-TCP MARC: `https://textpartnership.net/code/eebo_MARC.mtxt`

The FAQ page was readable, but all three linked metadata/DTD resources returned inaccessible responses to the web reader. Their contents were not inspected, downloaded, sampled or parsed. No field names, field order, controlled status values, record terminators, MARC identifier tags/subfields, or per-ID evidence may be inferred from this FAQ description.

### Revised implementation implications

1. Treat EEBOdat as a production-history ledger, not an allowlist. Its fields may provide completion/release corroboration only after the DTD and actual data prove exactly how to interpret them.
2. Treat the released-only MARC list as the primary positive release-membership source, but still inspect its real record grammar, TCP identifier field(s), alternate identifiers and duplicate behaviour.
3. Do not infer that every record in the released MARC list is present in the current pinned `TCP.csv` catalogue or that the exact same identifier appears in the same form in all three sources. The reconciliation must measure and explain unmatched records.
4. Do not use the XML TEI header as a substitute for the full MARC or `.dat` evidence; TCP states that the header is a reduced projection of those sources.
5. Preserve transcript-only scope. Never acquire or redistribute ProQuest page images as part of this dataset workflow.
6. The source URLs are mutable HTTP endpoints, not immutable revisions. Any future approved inspection must retain private byte-level snapshots, UTC retrieval metadata, response validators, sizes and SHA-256 digests.

The proposed intersection `E = F ∩ R ∩ P` remains a conservative design, not a validated schema mapping. The actual DTD and metadata bytes are still a hard blocker. No downloads, code changes, parser implementation, or dataset acquisition are authorised by this research update.

Official source: [TCP FAQ, questions 5 and 20](https://www.textpartnership.net/pages/faq.html), especially paragraphs on bulk contents (lines 45–70) and metadata provenance/format (lines 159–177).


## 9. Additional official release-list route discovered (2027-01-02)

A further official TCP page, [Human-readable lists of titles released by the Text Creation Partnership](https://www.textpartnership.net/docs/filelists/release_lists.html), states that its displayed lists are XML files rendered with CSS and remain machine-readable. It describes the displayed fields as author (MARC 100/110), title (MARC 245), uniform title (MARC 130/240), publication date, and several identifiers including TCP ID, Bib ID, VID and catalogue numbers. It offers separate lists for EEBO Phase 1, Phase 2 and combined phases, each with multiple sort orders.

This is a newly identified candidate route to positive released-title membership evidence, potentially useful as an independent cross-check or practical alternative if the raw .mtxt remains inaccessible. However, the browser reader could open the index page but not the linked XML files. No XML bytes, element names, identifier mappings, completeness guarantees, duplicate behaviour or exact relation to the released-only MARC export were inspected. The XML list must therefore **not** replace the released-only MARC gate or be used to infer a parser schema yet.

Required next investigation, still read-only and subject to the existing approval boundary:
1. Obtain the exact linked XML artefacts from the official TCP host through an approved, non-corpus metadata inspection route.
2. Record each phase/sort URL, retrieval timestamp, response headers, byte size and SHA-256; verify whether the differently sorted files are content-equivalent.
3. Inspect the actual XML structure and identify stable TCP IDs from observed fields, not assumptions based on the page's MARC field descriptions.
4. Compare IDs across phase 1, phase 2 and combined lists; quantify duplicates, missing IDs and whether the combined list equals the union of the phase lists.
5. Compare the resulting ID set with the released-only .mtxt once both are actually available. Any mismatch must be investigated, not silently unioned or intersected.
6. Keep the EEBOdat/DTD production-completion corroboration gate until the actual production fields are inspected and their semantics established.

This discovery improves the available metadata research path but does not clear the schema blocker. No metadata XML, MARC list, DTD, transcript, image or corpus content was downloaded or parsed; no implementation or acquisition is authorised.

Official source: https://www.textpartnership.net/docs/filelists/release_lists.html (index page; linked XML bodies inaccessible to this reader during this review).


## Read-only XML retrieval follow-up — 2027-01-02

A second retrieval attempt was made against both exact official combined-list XML URLs:

- `https://www.textpartnership.net/docs/filelists/eebolist_combined.stcSort.xml`
- `https://www.textpartnership.net/docs/filelists/eebolist_combined.titleSort.xml`

The web reader returned an inaccessible-resource error for both exact URLs. A direct read-only HTTPS retrieval attempt from the available execution environment also failed before receiving an HTTP response because DNS resolution was unavailable. No response headers, bytes, content length, checksum, XML nodes or identifiers were obtained. This is an environment/access limitation, not evidence that the official files are absent or malformed.

The XML route therefore remains unverified. Do not infer schema, completeness, list equality or identifier semantics; do not replace the released-only MARC membership gate. Revisit only when an approved read-only metadata retrieval route can obtain the exact official artefacts. No corpus payload was accessed and no implementation/acquisition is authorised.


## Release-list index recheck — 2027-01-02

The official release-list index was reopened successfully at `https://www.textpartnership.net/docs/filelists/release_lists.html`. Its page text explicitly says the human-readable title lists are XML files rendered with CSS and remain machine-readable. It describes author (MARC 100/110), title (245), uniform title (130/240), publication date and identifiers including TCP ID, Bib ID, VID and catalogue numbers. It exposes separate Phase 1, Phase 2 and combined-phase lists, each in four sort orders (STC/Wing/Thomason, publication year, title, and interfiled author/title).

The exact combined-list links were followed again:
- STC/Wing/Thomason-sorted XML: `https://www.textpartnership.net/docs/filelists/eebolist_combined.stcSort.xml`
- title-sorted XML: `https://www.textpartnership.net/docs/filelists/eebolist_combined.titleSort.xml`

Both link targets again returned an inaccessible-resource error in the web reader. This does not establish that the files are missing or invalid. No XML body, HTTP headers, byte count, checksum, element names, stable identifier fields, list completeness or equivalence between sort orders could be inspected. No direct runtime retrieval succeeded either; that earlier attempt failed before HTTP response due to unavailable DNS.

The index-page description makes this route more concrete as a potential released-membership cross-check, but does not change the reconciliation policy: do not replace the released-only MARC gate, do not assume combined equals Phase 1 ∪ Phase 2, and do not infer an XML parser schema from MARC field labels on the HTML index. Keep DTD-proven EEBOdat completion corroboration until its field semantics are actually inspected. No metadata or corpus file was downloaded or parsed.

## 10. Official FAQ release-count and metadata-route recheck — 2027-01-02

The official TCP FAQ was reopened and its relevant sections inspected.

### Public release and bulk-download boundaries

- The FAQ says Phase I produced 25,000 selected works and Phase II nearly 40,000; it gives an approximate combined total of about 65,000 works. Another FAQ section describes the searchable online collection as about 64,000 texts, with all but the last 4,000 searchable online. These are rounded project-level descriptions, not an exact release-ID manifest and not directly comparable with the acquisition tool's 32,853 Free-catalogue invariant.
- The bulk-download area is explicitly broader than the online released set. TCP says some files in bulk downloads are not present online because they were never edited or were only partly edited; it identifies a tranche of 4,080 unedited/partly edited EEBO-TCP files, in SGML and XML, without bibliographic headers.
- TCP's FAQ says all Phase I texts were released publicly on 2015-01-01 and all Phase II texts were opened publicly on 2020-08-01. It says the texts themselves are public domain, with no TCP-imposed restrictions or licence terms, and that attribution is suggested as courtesy rather than required. This is source-level rights evidence for TCP texts, not a substitute for proving that a particular bulk-file ID is a completed/released TCP text.
- TCP distinguishes its transcriptions from the underlying EEBO page images, which belong to ProQuest and are not redistributable by TCP. The candidate must remain transcript-only; never acquire page images.
- The FAQ distinguishes P4/TCP XML, SGML and P5 XML. P4 is the generally recommended UTF-8 form with TEI bibliographic headers based on MARC. The P5 version of EEBO-2 was not available on GitHub in the FAQ's description. Do not assume P4 and P5 have equivalent availability or identical content; preserve format and version as source metadata.

### Metadata sources and exact access result

The official release-list index is now accessible and identifies separate Phase 1, Phase 2 and combined-phase XML title lists, each in four sort orders. It describes author/title/uniform-title/publication-date fields and identifiers such as TCP ID, Bib ID, VID and catalogue numbers. However, the exact linked XML bodies remain inaccessible to the web reader.

The FAQ itself links to these metadata artefacts:
- EEBOdat: https://www.textpartnership.net/code/eebodat.allreceived.sgm
- DTD: https://www.textpartnership.net/code/mdata4.dtd
- Released-only MARC: https://www.textpartnership.net/code/eebo_MARC.mtxt

The web reader returned an inaccessible-resource error for all three exact linked targets in this recheck. No response bytes, headers, sizes, checksums, records, DTD declarations or field values were obtained. The FAQ explains their distinct roles: EEBOdat records production steps and includes both completed/released and never-completed/unreleased texts that appear in bulk downloads; the linked MARC list is specifically for released EEBO-TCP files and excludes unreleased pipeline files; XML headers are reduced projections of the underlying MARC and may omit information that must be traced back to the .dat file.

### Reconciliation decision

This strengthens the case for the proposed conservative intersection but does not permit its computation:

E = F ∩ R ∩ P

- F: Free-status catalogue IDs.
- R: IDs in the released-only MARC list.
- P: IDs whose observed EEBOdat/DTD production fields prove completion and release.

The FAQ's aggregate counts, the 32,853 Free-status count, the 4,080 unedited/partly edited bulk tranche and the roughly 64,000–65,000 overall descriptions are different measures and must not be substituted for one another. Keep the released-only MARC gate and DTD-proven production-completion corroboration. Unknown status values fail closed. Do not implement status mappings until the actual DTD and metadata records are available and their semantics have been observed.

No XML list, EEBOdat, MARC file, DTD, transcript, image or corpus content was downloaded or parsed. No code changed; --download remains prohibited pending implementation, independent verification and separate source/scope approval.


## 11. Read-only acquisition-code gate audit — 2027-01-02

The current main branch at `18507ea19e5125c1e0ca87d403cd44864e35bd89` was inspected read-only. Relevant blobs:
- `src/ipad_llm/eebo_acquisition.py`: `2f7f1d0778d9012666cefe343d328e86b5ec8add`
- `scripts/acquire_eebo_tcp.py`: `9d257851e5a385f7b64107939d290cef83503ff9`
- `tests/unit/test_eebo_acquisition.py`: `7b54e56f591f89fccf078e75b15fb67265bde70c`

Observed behaviour:

1. The catalogue loader selects rows whose Status value is exactly Free (case-insensitive after trimming) and enforces EXPECTED_FREE_COUNT = 32,853. It does not intersect the catalogue with the released-only MARC list or verify EEBOdat/DTD production completion.
2. The acquisition function refuses to proceed unless confirm_approved_source=True. The unit test verifies that the false value raises DatasetError before acquisition. This is a useful accidental-execution guard, but the flag is a caller-supplied boolean; it does not consult a signed/approved source register or independently verify that the specific source/release/subset has been approved.
3. The CLI has separate --catalog-only and --download paths. The catalog-only path calls load_free_catalog and prints catalogue count plus first/last IDs; its report says no XML records are downloaded. The --download path calls acquire_eebo_tcp and passes the confirmation flag.
4. If the confirmation flag is set, the current implementation schedules every record returned by the Free-only catalogue loader. It writes data outside the Git working tree and persists resumable state, but there is no R or P release gate before XML download.
5. The current tests cover the confirmation guard and TEI/XML validation cases, but no test can establish release-only MARC or DTD-proven production filtering because those inputs are not implemented.

**Readiness conclusion:** the current guard prevents a default/accidental download without an explicit flag, but it is not a release-eligibility gate. Running --download after setting the flag would still acquire the Free-status set, which the official TCP FAQ says can include never-edited or partly edited bulk files. Do not run --download. Before any separately approved acquisition, implementation must intersect F, R and P, fail closed on unknown statuses, persist the exact release manifest and source hashes, and add tests proving that unreleased/incomplete records cannot be scheduled. This is a documented blocker, not an authorised code-change request.

No command was run, no catalogue CSV or XML was downloaded, and no code or tests were changed in this review.


## 12. Reconciliation of FAQ release wording with the EEBO-TCP project page — 2027-01-02

A further read-only review of the two current official TCP pages identifies wording that must be handled conservatively rather than resolved by aggregate counts:

- The FAQ says Phase II produced nearly 40,000 texts and that all texts belonging to Phase II (both prospective texts and those already released) were opened to the public on 1 August 2020. It also says Phase I/II together comprise about 65,000 works.
- The dedicated “About EEBO-TCP” page says Phase II funded nearly 40,000 titles, of which about 35,000 had been released, with the remainder still in the production pipeline; it separately reports 34,963 available Phase II books since 2020 and says several thousand additional titles may or may not appear online, available “as is” for the asking. It also says the project is in hiatus rather than fully finished.
- The same FAQ explicitly warns that bulk folders contain files never edited or only partly edited, including a 4,080-file unedited/partly edited tranche without bibliographic headers. Its metadata section says EEBOdat includes both completed/released and never-completed/unreleased texts, while the separately linked “MARC for released EEBO-TCP files” excludes unreleased pipeline files.

These statements use different scopes and/or imprecise aggregate descriptions. The FAQ's public-release statement is strong evidence for the reuse status of actual released TCP transcriptions, but it is not safe to interpret it as making every Phase II planned, selected, prospective, pipeline or bulk-folder identifier eligible. The dedicated page's figures are also approximate and not a per-ID release manifest. Do not infer that all Phase II records are released, or that a bulk archive file is released merely because it has a TCP ID.

**Per-ID decision remains unchanged:** require membership in the pinned Free catalogue set F, the official released-only MARC set R, and an EEBOdat/DTD state P whose actual documented fields prove the record completed and released; E = F ∩ R ∩ P. Treat R as the primary positive release-membership evidence because TCP explicitly describes it as excluding unreleased pipeline files. Treat P as independent production-state corroboration; if actual DTD semantics cannot establish a reliable release predicate, stop and seek an authoritative interpretation rather than inventing a status mapping. Unknown or conflicting evidence fails closed. The machine-readable release-title XML index may be an additional cross-check only after exact XML bytes and schema are verified.

No page-image rights are conveyed: the FAQ says the underlying EEBO images belong to ProQuest and are not redistributable by TCP. Keep transcript-only scope. No metadata bytes, corpus files, page images or samples were downloaded or parsed; no code or tests changed.

Official pages reviewed:
- https://www.textpartnership.net/pages/faq.html (especially FAQ 5, 8, 10, 11 and 20)
- https://www.textpartnership.net/pages/eebo-tcp.html (Phase I/II production and release history)


## 13. Metadata-only inspection results — 2027-01-02

Project-owner approval was received in chat for read-only retrieval and inspection of EEBO-TCP release metadata only. Scope was limited to catalogue/index metadata, EEBOdat production metadata and DTD/schema material. No TEI corpus XML, transcript text, page images, bulk corpus archives or training data were retrieved.

### Sources actually inspected

1. **Official TCP FAQ and project page.** The FAQ links the current metadata targets as `eebodat.allreceived.sgm`, `mdata4.dtd`, and `eebo_MARC.mtxt`. The FAQ explains that EEBOdat includes completed/released and never-completed/unreleased records, while the released-only MARC list excludes unreleased pipeline records. The official page links themselves were attempted through the web reader but returned inaccessible-resource errors. No bytes were obtained from those exact current URLs.
2. **Official TCP GitHub repository `textcreationpartnership/TCPTools`, historical snapshot at commit `6f2cc9ab6d3744fbdbbbeb8e76bcef3bd06524f0` (2014-11-05).** Inspected only the metadata DTD `SGML/mdata3.dtd` and the first 20 lines of `SGML/eebodat0.sgm`. The repository tree contains `mdata3.dtd` and `eebodat0.sgm`, but not the currently linked `mdata4.dtd` or `eebodat.allreceived.sgm`. The historical EEBOdat file is 76,108,445 bytes; it was not downloaded as a whole.
3. **Official TCP GitHub repository `textcreationpartnership/Texts`.** Inspected repository metadata, its short README, CC0 repository licence, the CSV header and first nine data rows only, and file history. `TCP.csv` is described by the repository README as “The list of EEBO TCP texts, in CSV form”; its blob SHA is `ba29bea810ab67cf684fd3d6a700c9f0ecf63350`, size 29,286,409 bytes, and latest path commit is `738a553aa6102261bdae52267919da2a1b66fef9` dated 2015-01-04. The header fields are `TCP, EEBO, VID, STC, Status, Author, Date, Title, Terms, Pages`. The sampled `Status` values include `Free`; there is no dedicated released/pipeline field in this CSV schema. This is an old broad catalogue/index, not the separately linked released-only MARC allowlist and not a current per-ID release proof.

### DTD 3.0 schema facts observed

The historical `mdata3.dtd` declares an `mdata` root containing `E` records; each `E` represents a unique combination of VID, BIBNO and STC identifiers. Its `IDG` contains STC identifiers, a bibliographic record number, VID and an internal ID. The processing `revision` can contain `ADAT`, `KB`, `V`, `VDAT`, `PDAT`, `D`, `RDAT`, `DDAT`, `ODAT` and related fields.

The DTD's own usage comments define:
- `D` as a proofing/quality disposition (“Doom”, “decision” or “disposition”), with examples such as `3R` rejected, `3A` accepted and `3Y` pardoned under a proofing regime. It is not itself a public-release flag.
- `DDAT` as the delivery date for post-processing completion and delivery to ETS; its `TCP` attribute distinguishes project batches such as EEBO-1 and EEBO-2. Delivery is not the same event as online publication.
- `ODAT` as the date a file became available online.
- `IDG/@ID` as the arbitrary unique identifier used to name processed files and headers.

### Historical record observations

Only the first 20 lines of the historical `eebodat0.sgm` were inspected. They demonstrate why a simple presence check or a single field is unsafe: one record (`A00001`) has a `DDAT` value but no `D` or `ODAT`; another (`A00002`) has `D=3A`, `DDAT` and `ODAT`; another (`B07105`) has identifiers but no production workflow fields. Other sampled records contain both `D` and `ODAT`, including `3Y` dispositions. These are historical examples from the 2014 snapshot, not proof of current values or a validated current release predicate.

### Reconciliation consequences

- `Status=Free` in `TCP.csv` must not be interpreted as the same thing as “released online”; it is a broad catalogue status field, and the CSV lacks a dedicated release-state field.
- `D=3A`/`3Y` is a proofing disposition, not release membership. `DDAT` indicates delivery to ETS, not online availability. The historical DTD defines `ODAT` as online date, making it a candidate corroborating field, but it is not safe to code a current `P` predicate from DTD 3.0 without the currently linked DTD 4.0 and current EEBOdat file.
- The old `TCP.csv` is not a substitute for the released-only MARC list. The current official `eebo_MARC.mtxt` bytes and its actual MARC record structure remain unavailable in this inspection.
- The current official `mdata4.dtd`, `eebodat.allreceived.sgm`, `eebo_MARC.mtxt`, and machine-readable released-title XML body remain uninspected because their exact public resources were inaccessible through the available readers. The GitHub historical snapshot does not close that gap.
- Therefore the existing conservative `E = F ∩ R ∩ P` gate remains correct as a design, but `R` and the current version of `P` cannot yet be implemented from verified current metadata. No status mapping, field normalization or per-ID eligibility count is approved.

### Scope and stop conditions

No complete metadata list was downloaded; no metadata was committed to the IPAD-LLM repository; no corpus payload, TEI XML, page image or sample transcript was retrieved; no parsing/counting of the 76 MB historical EEBOdat file or 29 MB catalogue CSV was performed. No acquisition, processing, tokenisation, split assignment, training or model change occurred. Do not run `--download`.

**Next required evidence:** obtain the exact current official `mdata4.dtd`, `eebodat.allreceived.sgm`, released-only `eebo_MARC.mtxt`, and the machine-readable released-title XML bytes through a working official endpoint or direct project-owner-supplied files. If those cannot be obtained, request an authoritative TCP clarification of the current field semantics and release-list relationship. Only after those exact sources are available should a parser/schema mapping and tests be designed. This approval was read-only and does not authorise further retrieval outside the stated metadata scope, corpus acquisition, or processing.


## Refreshed official FAQ and metadata-link audit — 2027-01-02

The live official FAQ was reopened at https://www.textpartnership.net/pages/faq.html. Its current metadata section (question 20, page lines 159–178) provides a more precise description of the current linked sources:

- The production .dat file is described as SGML-encoded, with one record per line. Its fields record successive workflow events, including selection, keying, proof-reading, editing and placement online.
- The extracted EEBOdat file is explicitly described as listing texts actually transcribed, but it includes both texts completed and released online and texts never completed or never placed online that nevertheless appear in bulk downloads. This confirms that the extracted file is not an allowlist.
- The current FAQ links EEBOdat at https://www.textpartnership.net/code/eebodat.allreceived.sgm, its DTD at https://www.textpartnership.net/code/mdata4.dtd, and the released-only MARC export at https://www.textpartnership.net/code/eebo_MARC.mtxt. The MARC export is explicitly described as excluding unreleased pipeline files.
- The FAQ says P4/P5 XML headers are derived from MARC records and are less comprehensive than the MARC source. Some metadata must be traced back through MARC to the production .dat file.

The links were followed from the live FAQ. The web reader returned an inaccessible-resource response for each of the three exact target URLs. Therefore this refresh confirms the official link targets and their stated purpose, but still provides no bytes from the current DTD, EEBOdat or MARC export. No parser schema, status mapping, identifier field or per-ID result is established.

The separate official human-readable released-title lists index remains a useful discovery route, but the XML bodies have not been retrieved or inspected. It is not substituted for the released-only MARC export. The F ∩ R ∩ P gate remains unchanged; the current source remains HOLD/not approved, and acquisition remains prohibited.

Official evidence: [TCP FAQ, question 20](https://www.textpartnership.net/pages/faq.html#20), especially the production .dat and released-MARC descriptions (lines 159–178 in the page reader).


## Released-title XML endpoint follow-up — 2027-01-02

Re-opened the official TCP released-title index:
https://www.textpartnership.net/docs/filelists/release_lists.html

The index is readable and explicitly says the displayed lists are XML files rendered with CSS, hence machine-readable. It describes identifier fields including TCP ID, Bib ID and VID, alongside catalogue identifiers. It provides separate lists for EEBO Phase 1, Phase 2 and the combined phases, each in four sort orders.

Followed four official XML links from the index. The exact destinations resolved as:
- Phase 1, STC/Wing/Thomason sort: https://www.textpartnership.net/docs/filelists/eebolist_phase1.stcSort.xml
- Phase 2, STC/Wing/Thomason sort: https://www.textpartnership.net/docs/filelists/eebolist_phase2.stcSort.xml
- Combined phases, STC/Wing/Thomason sort: https://www.textpartnership.net/docs/filelists/eebolist_combined.stcSort.xml
- Combined phases, publication-date sort: https://www.textpartnership.net/docs/filelists/eebolist_combined.dateSort.xml

Each XML target returned an inaccessible-resource error when opened. Therefore this pass confirms exact official XML endpoint names and their relationship to the index, but does not retrieve any XML bytes. Element names, stable TCP-ID representation, list completeness, duplicate behaviour, phase overlap and equality between sort variants remain unverified. The XML lists cannot yet be used as an allowlist or as a substitute for the released-only MARC export.

The current official DTD 4.0, EEBOdat and released-only MARC targets remain inaccessible as recorded above. No corpus text or images were accessed. No parser, release mapping or per-ID eligibility calculation was implemented. EEBO-TCP remains HOLD / not approved; no acquisition is authorised.

Index evidence: [TCP human-readable released-title lists](https://www.textpartnership.net/docs/filelists/release_lists.html).