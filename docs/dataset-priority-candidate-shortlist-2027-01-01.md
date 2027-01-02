# Phase 3 dataset candidate priority shortlist

**Prepared:** 2027-01-01  
**Purpose:** Compare the best documented candidates for a future, tightly scoped acquisition proposal. This is a research prioritisation document, not source approval, legal clearance or authority to download data.

## Decision summary

No source is approved. The order below prioritises candidates for the next *rights and engineering readiness step*, not for immediate training.

| Priority | Candidate | Current disposition | Why it ranks here | Main blocker |
|---:|---|---|---|---|
| 1 | Tatoeba CC0-only original-sentence export | CONDITIONAL | Explicit separate CC0 1.0 subset; bounded sentence-level export with IDs, language codes, text and modified dates. Best candidate for a small, auditable first ingestion pilot. | Confirm exact snapshot and export terms; privacy/safety, quality, duplicates and language coverage remain untested. Translations/audio/general sentence export are out of scope. |
| 2 | legislation.gov.uk statutory text | CONDITIONAL | Official UK legislation, OGL v3.0 reuse statement, structured XML/RDF/XML and API routes; strong UK English/formal prose source. | Per-item exceptions, Westlaw/British History Online attributions, EUR-Lex-derived material, third-party content, personal data and bulk-access method. |
| 3 | EUR-Lex legal documents | CONDITIONAL | Official EU legal documents with commercial reuse generally permitted unless otherwise specified; separate CC BY 4.0 editorial content and CC0 metadata; multilingual structured access. | Per-document rights and institution scope, special conditions, third-party/personal data, version control and EU Login for the in-force bulk dump. |
| 4 | UK Parliament OPL-labelled records / contemporary Hansard | HOLD | OPL v3.0 permits commercial adaptation with attribution and could provide UK public-affairs language. | OPL excludes personal data and third-party rights Parliament cannot license; record-level coverage and privacy screening. Historic Hansard archive has a separate reserved-copyright notice. |
| 5 | Wikipedia / Wikimedia text dumps | HOLD | Broad encyclopaedic subject coverage and monthly public dumps. | CC BY-SA 4.0/GFDL attribution and ShareAlike obligations; model-training/weights/output treatment unresolved; page-level imported licences and January 2027 dump transition. Requires qualified legal review before reconsideration. |

## Priority-track reconciliation

The shortlist's **Priority 1** means the first *bounded engineering pilot*: Tatoeba's separate CC0-only original-sentence export. The provenance matrix's EEBO-TCP **priority 1** means the leading *long-form historical-English corpus candidate*. These are separate tracks, not competing rankings:
- **Tatoeba CC0:** bounded sentence-level pipeline-validation pilot; exact snapshot, language allowlist and safety/quality checks remain outstanding.
- **EEBO-TCP Phase I/II:** long-form historical-English candidate; official release-file/production-status reconciliation and document/section-level English verification remain outstanding.

Neither source is approved. Do not download either source or run the EEBO download command without separate explicit project-owner approval. The comparison below ranks readiness work, not permission to train.

## Recommended next research sequence

### A. Prepare a Tatoeba-only pilot specification — no download yet

Define:
- Exact CC0-only weekly export and snapshot date.
- Sentence-level schema: sentence ID, language code, text, last-modified date.
- Language scope and minimum quality checks.
- Privacy/safety exclusions, duplicate handling and malformed-record policy.
- Reproducible manifest fields, source URL, retrieval date, file hash and licence evidence.
- A bounded sample-validation protocol that can be run only after separate acquisition approval.

Do not mix in the general sentence export (CC BY 2.0 FR), translations, audio, lists, tags or other related files. The CC0-only export is a distinct source subset; the rest needs separate rights review.

### B. Prepare a narrow legislation.gov.uk scope proposal

Prefer a clearly defined jurisdiction/document-type/date range. Preserve document identifiers and versions. Exclude or separately clear content with different notices, third-party contributions and personal data. Confirm the current official feed/bulk route and fair-use requirements before any download.

### C. Keep EUR-Lex as a later multilingual extension

Separate legal acts, CC BY 4.0 editorial summaries/consolidated texts and CC0 metadata into distinct manifest categories. A full in-force legal-acts bulk dump requires EU Login; no registration is authorised. Start only after a per-document rights policy is written.

## Why this order

1. **Rights clarity:** Tatoeba's explicit CC0-only export is the clearest bounded subset in this group. The other candidates require more granular licence or exception handling.
2. **Engineering tractability:** A sentence-level export should be simpler to validate and stream than large legal-document dumps. This is a structural expectation, not a measured benchmark.
3. **Complementary text:** Tatoeba supplies short, varied sentences; legislation.gov.uk and EUR-Lex supply formal legal prose. They are not interchangeable and should not be blended without source-aware sampling.
4. **Risk containment:** Parliamentary text and Wikimedia are held back because personal-data/third-party or ShareAlike questions remain material.
5. **Hardware realism:** No candidate's size, token count, RAM footprint or processing speed has been measured. Any future pilot must first establish compressed/uncompressed size and streaming feasibility on the local laptop before expanding scope.

## Required gates before any source becomes approved

- Written project decision for the exact source, version, scope and intended use.
- Licence and provenance evidence captured per source and, where needed, per record.
- Data protection, personal-data and safety screening plan.
- Schema, language, quality, duplicate and corruption validation plan.
- Train/train-validation/dev/final-held-out isolation policy; final-held-out remains inaccessible to training and tokenizer fitting.
- Reproducible manifest, checksums, counts and transformation lineage.
- Local storage/RAM/time estimate based on a non-sensitive metadata inventory or approved bounded pilot.
- Explicit user approval before download, processing, or any split assignment.

## Evidence base

This shortlist is derived from the individual audits:
- [Tatoeba CC0-only subset](dataset-tatoeba-cc0-subset-readiness-audit-2027-01-01.md)
- [legislation.gov.uk](dataset-legislation-gov-uk-open-government-licence-audit-2027-01-01.md)
- [EUR-Lex](dataset-eur-lex-eu-legal-documents-reuse-audit-2027-01-01.md)
- [UK Parliament / OPL](dataset-uk-parliamentary-records-open-parliament-licence-audit-2027-01-01.md)
- [Wikimedia / Wikipedia](dataset-wikimedia-wikipedia-dumps-rights-audit-2027-01-01.md)

**Current state:** zero approved sources; zero downloads; zero processed examples; zero tokenised examples; zero split assignments; zero training updates. This shortlist does not authorise any of those actions.
