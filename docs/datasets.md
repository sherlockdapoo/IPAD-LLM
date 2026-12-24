# Dataset Governance

Copyright 2026 Sherlock

## Status

No dataset has been approved, downloaded, processed, or included in training by Phase 1. The sources below are research candidates only, not licence determinations or inclusion claims.

## Manifest classes

Maintain separate manifests for training, training validation, development benchmarks, and final held-out evaluation. The final held-out set must not be used for training or model selection.

## Candidate research areas

| Capability | Candidate sources | Required review |
|---|---|---|
| General text | FineWeb, Cosmopedia | Exact subset/revision, provenance, terms, personal-data risk, filtering |
| Conversation | OpenAssistant (OASST1), UltraChat | Exact release, source rights, user-content terms, safety and quality |
| Instructions | Tulu 3 SFT mixture, No Robots | Mixture composition, upstream licences, redistribution conditions |
| Reasoning | AI2 ARC, GSM8K | Dataset-specific licence, benchmark contamination, split integrity |
| Maths/science | OpenMathInstruct-2, SciQ | Source provenance, generated-content terms, attribution, quality |
| Coding | Stack v2, Common Pile Stack v2, CodeParrot | Per-source licence, repository terms, attribution, code safety |

Public accessibility does not establish permission to use a dataset. Composite datasets require review of their constituent sources and exact selected revision.

## Required manifest metadata

Record canonical name, publisher, URL, exact revision, subset, split, licence and terms reference, provenance, upstream constituents, download date, processing-code revision, manifest hash, raw/accepted/rejected example counts, token counts, deduplication statistics, PII screening, split assignment, restrictions, and approval status.

## Quality and leakage controls

Inspect provenance, licence, format, corruption, language, quality, duplicates, and safety risks before processing. Keep source records and processing logs. Detect exact and near-duplicates across splits. Check benchmark contamination and protect final held-out data from training, validation, prompt templates, and tuning.

## Licensing boundary

Apache-2.0 applies to project software only. It does not automatically apply to datasets, pretrained weights, generated corpora, or third-party assets. Review each asset independently before download, processing, training, or redistribution.

## Approval gate

A dataset is not authorised until its exact revision, licence, provenance, quality, safety, and split policy have been reviewed and explicitly approved. Phase 1 performs no dataset downloads or processing.
