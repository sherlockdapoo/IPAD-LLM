# Phase 3 acquisition readiness and corpus audit

**Research snapshot:** 2027-01-01  
**Repository baseline:** `main` at `18507ea19e5125c1e0ca87d403cd44864e35bd89`.  
**Decision:** No source is approved for acquisition or ingestion.  
**Scope:** Public evidence review, unresolved evidence gates, and local audit tooling. No datasets downloaded, private access requested, agreements accepted, or training started.

This document closes the research checklist as far as public evidence permits. "Resolved" below means the question has been answered from public primary material; it does not mean the dataset is legally cleared or operationally ready.

## 1. Decision summary

| Workstream | Public research outcome | Remaining hard gate | Decision |
|---|---|---|---|
| EEBO-TCP | Official TCP reuse statement, release phases, P4 preference, unedited tranche and language-tag limitations recorded | Machine-reconcile official released-file lists, EEBOdat production status, and file hashes; exact English allowlist count | CONDITIONAL |
| DataHive | Publisher's consent/AI-training and commercial-use statements identified; public sample licence distinguished from full release | Obtain exact full-release terms and version; adult/guardian and qualified legal review for any contractual route; inspect transcript/PII quality | CONDITIONAL |
| CEDD | Pinned English CC BY-SA subset and component-source list recorded | Verify every component's exact licence scope, attribution and source release; assess ShareAlike implications | CONDITIONAL |
| Taskmaster-2 | 17,289 dialogues, seven domains, Wizard-of-Oz method, CC BY 4.0 and instruction-ID design recorded | Pin commit/files; locate full instruction artefacts; obtain participant consent/privacy evidence | HOLD |
| DeepMind Mathematics | TFDS release 1.0.0 and generator repository identified; generated module/split structure recorded | Pin source and generated file checksums; verify output/third-party terms; inspect quality and benchmark overlap | CONDITIONAL |
| GSM8K | Main/Socratic configurations and 7,473/1,319 split counts; contractor collection and adjudication process documented | Pin exact files; privacy/source provenance remains incomplete; protect validation/test material | CONDITIONAL |
| X-Coder | Dataset revision and overlapping subset counts; published generation pipeline inspected | Establish rights for upstream seed material; independently test duplicates and benchmark contamination | CONDITIONAL |
| NVIDIA Nemotron Science v2 | Four source groups and CC BY-SA 4.0 recorded; card totals 2,837,712 | Full immutable-file line count, JSON validation and per-source rights review; Viewer count is partial and not authoritative | HOLD |
| PMC OA | Official article-level licence model and retrieval services identified | Implement per-article licence allowlist, English, retraction, privacy and supplement filters | CONDITIONAL |
| Token accounting | Reproducible exact-token methodology specified and local audit utility added | Run only after a source has explicit approval and local files are acquired through an authorised route | TOOLING READY; NO DATA COUNTED |

## 2. Corrections and interpretation rules

### EEBO-TCP

TCP reports Phase I as 25,368 texts and Phase II as 34,963 books/texts in its respective descriptions; other TCP/partner pages use rounded totals around 64,000–65,000, while the University of Chicago describes 53,831 English works. These are different collection scopes and must not be summed or treated as a single reconciled file count. TCP's rough 1.6-billion-word estimate is derived from sampled file size per word, not a complete word count. The additional 4,080 unedited/partly edited files without bibliographic headers are excluded by default. Missing optional `LANG` tags do not establish English. Use official released lists, production logs, P4 XML, and document/section-level language review. The TCP reuse statement applies to released text transcriptions, not commercial page images.

### DataHive

The public 36-conversation/five-hour sample and the full 356-conversation/100-hour release are separate scopes. The sample's CC BY 4.0 label must not be silently applied to the full release. The publisher states participant consent includes AI training and advertises commercial use, but the exact full-release licence/terms need to be retained as evidence. Machine transcripts and automated PII masking require quality and privacy screening. Audio hours are not text-token counts.

### CEDD

The pinned `OpenLLM-France/Claire-Dialogue-English-CC-BY-SA` revision is distinct from the original Claire release carrying NC terms. The English subset is heterogeneous and retains component-source conditions. Its umbrella CC BY-SA label does not replace source-level provenance or resolve how ShareAlike applies to the intended training and model-distribution plan.

### Taskmaster-2

The README documents scenario instructions and `instruction_id` references; the released TM-2 directory does not include a complete set of individual instruction sheets. The collection is Wizard-of-Oz task dialogue, not spontaneous general conversation. CC BY 4.0 is not evidence by itself of participant consent, privacy handling or withdrawal arrangements.

### DeepMind Mathematics

Distinguish TFDS data release `1.0.0` from the generator package's software version. Record the exact generator commit, TFDS builder version, selected module, split and generated-file checksums. Apache-2.0 on generator software is not, alone, a full output provenance statement.

### GSM8K

The `main` and `socratic` configurations are alternative presentations of the same underlying problem set, not independent corpora. The card's MIT label is useful but its privacy/source metadata is incomplete. Keep the 1,319 evaluation examples protected and never use them for training, prompt selection or model selection.

### X-Coder

The dataset's subsets overlap: do not add their advertised row counts. The synthetic generation pipeline has upstream seed/source dependencies; "synthetic" does not remove the need to establish rights in inputs and benchmark decontamination. Use exact revision `06a0ef70fd7ce864b28ca059a1d92246df26613c` as the current research pin, not as ingestion approval.

### NVIDIA Nemotron Science v2

The card advertises 2,837,712 records across four files/subsets. Viewer rows are partial and not a complete census. A local streamed line count, JSON validation and checksum audit against the exact immutable revision are required. Stack Exchange-derived material has separate contribution-level licence history. The release is CC BY-SA 4.0; assess attribution and ShareAlike implications before considering model distribution.

### PMC Open Access

Use article-level licence metadata, not the repository's general accessibility. PMC categorises CC0, CC BY, CC BY-SA and CC BY-ND as commercial-use licences, while NC variants are non-commercial. CC BY-SA and CC BY-ND still require separate review of their conditions and the proposed use. Custom or missing licences remain HOLD. Use current official PMC retrieval services; do not rely on retired FTP/cloud distribution paths. Filter English, article status, personal/sensitive data and supplements separately.

## 3. Local acquisition gate

A source may move to APPROVED only when all of these are true:

1. Exact immutable release, configuration, split and files are identified.
2. Original publisher and upstream provenance are recorded.
3. Exact licence text/notice and source URI are archived with SHA-256.
4. Commercial training and intended model distribution rights are explicitly reviewed.
5. Attribution, ShareAlike, deletion, withdrawal and downstream obligations are understood.
6. Participant consent/privacy basis is adequate for the intended use.
7. English-only filtering is verified at document or segment level.
8. Evaluation and benchmark contamination controls are documented.
9. File integrity and schema validation pass.
10. Project owner explicitly approves that exact subset and processing plan.

Public evidence alone cannot satisfy missing private full-release terms or participant-consent records. Do not contact a gated provider, accept a DUA, purchase a corpus, or make a contractual commitment on the user's behalf. Any contractual route requires an adult/guardian and qualified legal review.

## 4. Token-counting definition

Use the exact IPAD LLM byte-level BPE artefact (8,192 vocabulary entries), pinned by its tokenizer revision. Do not use `cl100k_base`, word-to-token multipliers, source-card estimates, file sizes or speech-duration multipliers.

For each retained record:

1. Verify the source manifest and file SHA-256.
2. Verify source approval, commercial-training status, English review and exact upstream split.
3. Convert the record to the project's canonical serialized text format, retaining role boundaries and content needed by the model.
4. Deduplicate exact normalized serialized text within a split.
5. Fail if an identical text fingerprint or group/conversation ID appears in different splits.
6. Encode using the pinned project tokenizer and the manifest's explicit BOS/EOS settings. Pin a serialization revision as well; the eventual trainer must use the same serializer. Until the trainer is implemented, these are reproducible record-text counts, not measured optimiser input tokens.
7. Count training, training-validation, development and final-held-out separately.
8. Record raw/unique/duplicate records, file bytes, content tokens and serialized tokens by source and split.

The new `scripts/audit_corpus.py` utility verifies approved JSONL file hashes and produces these split/source token counts. It refuses unapproved sources, unverified language, unapproved rights, missing approval evidence, path traversal and tokenizer revision mismatch. It does not download data. It counts only exact duplicate text, not semantic paraphrases; the existing dataset pipeline's separate near-duplicate checks remain necessary.

**No counts are reported in this document because no source has passed the acquisition gate and no real corpus files were acquired.**

## 5. Audit manifest contract

The CLI expects a UTF-8 JSON manifest with this shape:

```json
{
  "format_version": 1,
  "approval_status": "approved",
  "commercial_training": true,
  "approval_evidence": "docs/source-approval-record.md#source-id",
  "tokenizer_revision": "byte-bpe-v1",
  "serialization_revision": "record-text-v1",
  "add_bos": false,
  "add_eos": false,
  "files": [
    {
      "path": "source/train.jsonl",
      "sha256": "64-lowercase-hex-characters",
      "source_id": "publisher/dataset",
      "subset": "exact-subset",
      "split": "training",
      "language_verified": true,
      "rights_status": "approved",
      "source_approved": true
    }
  ]
}
```

The example serialization revision describes the current record-to-text normalisation. BOS/EOS settings are not a project-wide decision. When the training serializer is implemented, it must share the same versioned serialization function; until then, reports are reproducible record-text token counts, not verified optimiser-input totals. The manifest itself and referenced approval evidence must be retained with the processing run. Keep raw corpus files, manifests containing sensitive identifiers, and reports with personal data out of Git.

## 6. Run the local audit

After an exact source has been approved, acquired through an authorised route, and placed in a private local data directory:

```powershell
uv sync --locked --extra model
uv run python scripts/audit_corpus.py --manifest C:\IPAD-LLM\private\manifest.json --data-root C:\IPAD-LLM\private\data --tokenizer C:\IPAD-LLM\artifacts\tokenizer --output C:\IPAD-LLM\private\reports\corpus-audit.json
```

The command is not to be run against unapproved or gated sources. It writes the report to the specified local path; do not commit that output.

## 7. Current state

- Public-source research: broad and ongoing; rights evidence remains source-specific and legal clearance is outstanding.
- Private DataHive full-release terms: not obtained.
- Taskmaster participant consent evidence: not obtained.
- EEBO official release-file reconciliation: not run against local files.
- NVIDIA full line count: not run against local files.
- PMC article-level corpus filtering: specified, not executed.
- Token audit utility: implemented, tests added; no real data counted.
- Dataset approvals: zero.
- Dataset downloads/processing: zero.
- Tatoeba CC0 is the first bounded engineering-pilot candidate; EEBO-TCP is the first long-form historical-English candidate. These are separate priority tracks, not contradictory rankings. Neither is approved.
- Model training: not started.
