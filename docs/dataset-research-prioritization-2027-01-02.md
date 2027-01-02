# Dataset Research Prioritisation — Glossary Sources 445–456

**Prepared:** 2027-01-02  
**Purpose:** Rank the latest audited glossary sources for the next *rights-review and technical-validation stage*. This is not dataset approval, acquisition approval, a legal opinion or a training-data selection decision.

## Executive decision

No source in this document is approved for acquisition, processing, tokenisation, split assignment or training. The ranking below orders where the project should spend its next review effort if those activities are separately authorised.

The most practical next review set is the small, versioned technical-documentation group: official Python documentation, Hugging Face Transformers, NumPy, JAX and scikit-learn. These have comparatively clear permissive licence frameworks and strong technical relevance. The Carpentries Glosario is a promising structured/multilingual supplement, but needs careful record-level source and translation checks. Broad government statistics sources can add domain coverage but have more item-level exceptions. NHS and OECD sources have restrictions that make them poor near-term training candidates under the evidence currently available.

## Prioritised review tiers

### Tier A — first candidates for detailed legal and technical validation

| Source | Rights basis found | Main remaining gate | Review priority |
|---|---|---|---|
| 449 — Python Documentation Glossary (3.11–3.13) | PSF License Version 2; documentation licence permits reproduction, derivatives and distribution subject to notices and change summaries | Confirm training/model-weight interpretation; pin each version; exclude external/third-party material | Very high |
| 450 — Hugging Face Transformers Glossary | Apache 2.0 repository licence | Pin exact commit; check file-level/contributor notices; exclude code/media/third-party links unless separately cleared | Very high |
| 454 — NumPy Glossary | BSD 3-Clause documentation licence | Pin 1.26 and 2.x versions; check file-level notices and third-party examples | Very high |
| 455 — JAX Glossary | Apache 2.0 repository licence; documentation configuration carries Apache header | Pin exact commit; check file-level notices and external XLA references | High |
| 453 — scikit-learn Glossary | BSD 3-Clause notice on documentation; repository licence | Pin release/source revision; preserve API/version context and contributor notices | High |
| 456 — The Carpentries Glosario | Repository-specific CC BY 4.0; structured YAML | Check each definition's external-source lineage, translations, contributor credits and DOI/commit version | High |

**Why this tier comes first:** the material is focused on programming, numerical computing, ML engineering and data science. The licences provide a clearer starting framework than sources with no-derivatives, non-commercial or item-level restrictions. That does not settle whether a particular training and model-release workflow satisfies every licence condition.

### Tier B — valuable domain coverage, but more rights/provenance work

| Source | Rights basis found | Main remaining gate | Review priority |
|---|---|---|---|
| 445 — Eurostat CODED and Statistics Explained | EU-owned editorial content CC BY 4.0; covered statistical metadata reusable with attribution | CODED record-level originating institution/licence; third-party, non-Eurostat and co-publication exclusions; Statistics Explained page review after outage | High |
| 446 — ONS Glossary Ecosystem | Most ONS site content under OGL, subject to exceptions | Exact page/component must be OGL-covered; identify author/contributor; exclude third-party and personal data | High |
| 451 — Google Machine Learning Glossary | Current page footer says CC BY 4.0; code samples Apache 2.0 | Resolve conflicting Google ML Help FAQ stating CC BY 3.0; exclude third-party media and linked content | High |
| 452 — NIST “Language of Trustworthy AI” | General NIST reuse policy supports unmarked NIST content; technical-series policy has separate author/territorial rules | Wait for final release; map each definition to its source and licence; mixed authorship and standards rights | Medium-high |

**Why this tier is second:** the sources could add substantial statistics, responsible-AI and broad ML vocabulary, but the rights are heterogeneous at page or record level. No bulk acquisition should be considered until those exceptions are resolved.

### Tier C — restricted; do not acquire or train under current evidence

| Source | Finding | Current handling |
|---|---|---|
| 447 — NHS Data Model and Dictionary | Information Standards are expressly excluded from OGL; copying/reuse is permitted but adaptation, amendment or decompilation is prohibited without prior consent. Terminology Server access requires agreement acceptance, including public read-only access. | Do not access the Terminology Server or accept terms. Hold training pending legal review and any required separately authorised consent. |

### Tier D — excluded from current training-candidate pool

| Source | Finding | Current handling |
|---|---|---|
| 448 — OECD Glossary of Statistical Terms (2008) | Publication-specific notice directs public/commercial use and translation requests to OECD; many definitions are quoted from third-party standards/publications; print edition is a spring-2007 snapshot. | Historical reference only. Do not acquire or train under current evidence. |

## Common technical validation gates

For any future approved source, the dataset pipeline should preserve, where available:

- Exact source title, canonical URL and publisher/author.
- Immutable repository commit, release number, DOI or version identifier.
- Exact licence version and the applicable notice at the source/file/record level.
- Term, definition, language, domain/framework scope and definition type.
- Related terms, cross-references, source citations and external-source lineage.
- Publication date, last-updated date, retrieval timestamp and retired/deprecated status.
- Contributor/translator attribution and translation lineage.
- Transformation history, exclusions and deduplication decisions.

The eventual processing pipeline must not flatten multiple definitions into one, erase framework/version qualifiers, mix translations without language metadata, or ingest linked third-party content merely because it appears in an open-licensed glossary.

## Common rights gates

Before any source is approved:

1. Legal review must confirm the exact source components and licence version.
2. Verify that third-party material is either excluded or separately cleared.
3. Confirm attribution, change-disclosure, notice, non-endorsement and database-right obligations.
4. Review commercial LLM training, text-and-data mining, tokenisation, derived dataset distribution and model-weight release.
5. Record any restrictions as machine-enforceable source/record filters rather than relying only on prose notes.
6. Obtain explicit user approval before any download, account/terms acceptance, provider contact, permission request, acquisition, processing or training.

## What this document does not authorise

This prioritisation does not authorise dataset download, bulk extraction, API access, account registration, licence/terms acceptance, provider contact, permission requests, paid services, processing, tokenisation, training, evaluation or split assignment. No dataset has been acquired or approved by this review. No model, tokenizer, training, application or infrastructure work was performed.

## Conclusion

The next sensible stage is a separate, explicitly authorised pre-acquisition review of Tier A, followed by Tier B where its added coverage justifies the extra rights work. Tier C remains blocked and Tier D remains excluded. Dataset approval must be a separate evidence-backed decision; a permissive-looking licence or a high-priority label is not itself approval to train.
