# CERN Open Data Portal rights and corpus-suitability audit — 2027-01-02

## Scope and method

This is a documentation-only review of CERN's public Open Data Portal terms, portal documentation, ATLAS experiment page and CERN Open Science Office guidance. It assesses whether portal materials are potentially suitable for a text-language-model corpus. It does not treat public availability, a DOI, or an open-data label as a substitute for the portal's stated licence or the licence attached to other content.

## Source profile

The portal preserves research outputs from CERN experiments and provides datasets, accompanying software, documentation and analysis resources. LHC event data are commonly described in four levels: Level 1 supplementary information for publications; Level 2 simplified formats for outreach and analysis training; Level 3 reconstructed collision and simulated data plus experiment-specific analysis software; and Level 4 raw data with reconstruction/simulation software. The portal focuses principally on Levels 2 and 3, with small Level 4 samples from collaborations.

The portal's main experiment collections include ALICE, ATLAS, CMS and LHCb, alongside legacy and smaller-experiment material. The ATLAS Open Data initiative explicitly targets education, training and outreach, including secondary-school, undergraduate and postgraduate learners. ATLAS describes releases of real and simulated proton-proton data, software and step-by-step educational resources.

## Rights and licensing findings

1. **Portal-wide metadata and datasets:** CERN's current Terms of Use state that all metadata and datasets in the CERN Open Data Portal are made available under the CC0 waiver. This is a strong reuse signal for the exact metadata and dataset objects within the portal's defined scope. Preserve the record identifier, DOI, record URL, date/revision and the exact terms snapshot with any later candidate manifest.
2. **Other portal content:** The same Terms of Use distinguish all other content and say it is available under the applicable licence conditions specified on the relevant web pages. Software packages are usually GPL-licensed; portal access does not itself transfer intellectual property unless the applicable conditions expressly say so. Therefore, do not infer CC0 for software, documentation, educational exercises, images, virtual machines or linked external resources merely because the associated dataset is CC0.
3. **ATLAS:** The ATLAS page expressly states that ATLAS Open Data are released under CC0 and requests citation of each dataset's unique DOI. It describes the project as education/training/outreach and supplies associated software, tools and educational documentation. The CC0 statement is useful corroboration for the data, not a blanket grant for every linked asset.
4. **CMS:** CERN's CMS overview also states that the released open data are CC0 and requests citation of dataset DOIs. CMS notes that high-level primary datasets are complex, require particle-physics and detector knowledge, and are not generally simple spreadsheet tables. This affects practical text-corpus utility, not the stated licence.
5. **Access and experiment policies:** CERN says LHC data publication is coordinated at experiment level and governed by approved experiment data-preservation/access policies, including embargo periods and different data-level access arrangements. Public availability after release does not eliminate the need to record the exact experiment, release, data level and record-level status.
6. **Citation and provenance:** CERN assigns persistent DOIs and provides citation recommendations. Cite each reused dataset as requested and preserve DOI, collaboration, release/data level, source URL, record metadata, file checksums, release date, and any experiment-specific documentation needed to interpret the data.
7. **Operational terms:** The portal is free of charge and content is provided “as is”. CERN reserves the right to restrict access where use interferes with operations, violates terms or applicable law. The terms specifically prohibit bulk downloading of email addresses from the portal. No blanket prohibition on dataset bulk download or automated access was found in the reviewed terms; do not invent one. Any future retrieval must still follow current portal/API guidance and access controls.

## Suitability for IPAD LLM

**CONDITIONAL candidate, with high confidence for the stated CC0 status of exact portal metadata and dataset objects; low direct value as general language-model pretraining text.**

- Structured event-level physics data, simulated data and binary analysis files are not ordinary prose. They should not be added to a text corpus as if they were natural-language documents.
- The highest potential text value is in separately licensed explanatory documentation, educational guides, glossary material and analysis exercises. These are “other content” and require their own page-level licence checks; dataset CC0 does not automatically clear them.
- ATLAS educational materials are relevant to science education and may support carefully scoped science-instruction examples, but their associated software, diagrams, external links and third-party components require separate rights review.
- CMS and other experiment data may be valuable for structured scientific or multimodal work, but they are not a priority for the current text-only corpus without a concrete, technically justified task and a separate data pipeline.
- No quality, quantity, language distribution, deduplication, extraction, or token-count assessment was performed. No claim is made that the portal provides a large text corpus.

## Decision and gates

**CONDITIONAL — exact portal metadata and dataset records within CERN's CC0 statement may proceed to candidate-level verification only.** Do not approve the portal as one undifferentiated corpus. **HOLD** software, documentation, educational resources, figures, images, linked material and external resources until their own licences and third-party rights are recorded.

Before any future acquisition approval:

1. Define exact experiment, collection, record DOI, release, data level and intended training task.
2. Capture the current Terms of Use and the exact record's licence/rights metadata; confirm the object is a portal dataset or metadata object covered by the CC0 statement.
3. Separate dataset payloads from software, documentation, figures, images, virtual machines and external links; verify each separate component's licence.
4. Review experiment-specific access policy, embargo status, record availability and any operational retrieval guidance.
5. Preserve DOI citation, collaboration, provenance, release/version, source hashes, metadata snapshot and checksums.
6. Assess whether structured physics data have a legitimate use in the planned model and whether text extraction would be technically meaningful; otherwise exclude from the text corpus.
7. Obtain separate user approval before any API query, download, acquisition, processing, tokenisation or split assignment.

## Actions not taken

No portal search, API call, record query, account creation, download, sample, bulk retrieval, provider contact, permission request, licence acceptance, acquisition, processing, tokenisation, source approval or split assignment occurred. No software or linked resource was downloaded. No model, tokenizer, training, evaluation, application or infrastructure changes occurred.

## Official sources reviewed

- CERN Open Data Portal, [Terms of Use](https://opendata.cern/docs/terms-of-use).
- CERN Open Data Portal, [About the portal and data levels](https://opendata.cern.ch/docs/about).
- CERN Open Data Portal, [About ATLAS](https://opendata.cern.ch/docs/about-atlas).
- CERN Open Data Portal, [About CMS](https://opendata.cern.ch/docs/about-cms).
- CERN Open Science Office, [Research data management and open data](https://openscience.cern/research-data-management-open-data).
- CERN Open Data Portal, [CERN Open Data Policy for the LHC Experiments](https://opendata.cern.ch/record/cms-416) (portal record; policy publication is 2020).
