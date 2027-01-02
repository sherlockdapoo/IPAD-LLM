# HEPData rights and structured-data suitability audit — 2027-01-02

## Scope and method

This is a documentation-only review of HEPData's official user/developer documentation, HEPData submission documentation, CERN Open Science Office guidance and repository metadata. The live HEPData Terms of Use page was not retrievable through the research browser in this session; the terms wording was independently surfaced in a Durham-hosted HEPData presentation, while current official HEPData library documentation directly confirms the default CC0 rule and the ability to specify different licences. Accordingly, treat the current live terms and exact record/table metadata as mandatory verification gates before any candidate is approved.

## Source profile and data structure

HEPData is a long-running repository for publication-related high-energy-physics data, including numerical points from plots and tables across thousands of publications, including LHC research. CERN's Open Science Office identifies HEPData as the repository for high-level machine-readable data associated with HEP publications and notes that submission is coordinated at experiment level.

The HEPData data model is structured rather than prose-first:
- A table contains independent and dependent variables.
- Variables contain numerical arrays and associated metadata such as units, uncertainties and qualifiers.
- Submissions are packaged using YAML files, with JSON table data also supported.
- Submission-level metadata includes publication information such as title, authors, abstract, journal reference and DOI, drawn from the corresponding INSPIRE record.
- Submissions can attach auxiliary files (including ROOT files, scripts and analysis resources) or link to external repositories.
- HEPData supports persistent identifiers at submission/table level and versioned table DOI patterns.

## Rights and licensing findings

1. **Default dataset licence:** Current official HEPData library documentation states that the default licence applied to all data uploaded to HEPData is CC0. The same documentation explains that a different data licence can be specified for an individual table (for example CC BY 4.0). HEPData's licence-handling documentation also describes default CC0 as the fallback when no licence identifier is stored.
2. **Record-specific exceptions:** HEPData's terms wording, as surfaced in a Durham-hosted HEPData presentation, says that metadata and datasets are CC0 unless specified otherwise for selected datasets and that submitters may specify another licence. This reinforces the need to inspect each record/table's current licence metadata; repository membership alone is not sufficient.
3. **Additional resources:** HEPData submissions can attach or link additional resources. The submission library supports a separate resource licence for an attached file, and allows links to externally hosted resources. A dataset's CC0 status does not automatically apply to an attached file, software package, external repository, paper, figure or other linked content.
4. **Publication metadata and abstracts:** HEPData documentation says publication information, including title, authors, abstract, journal reference and DOI, is drawn from the corresponding INSPIRE record and may be updated after a record is finalised. Do not assume the full linked article, its figures or supplementary files are licensed by HEPData's data licence. Preserve the bibliographic source and separate publication rights from table-data rights.
5. **Versioning and citation:** HEPData supports table-level DOIs that encode record ID, version and table number. Record and table version identity is therefore material; retain exact DOI, record ID, version, table DOI, publication DOI, authors, collaboration, date and licence snapshot.
6. **Submission/review workflow:** HEPData's developer documentation describes table data review-status records and review-status assignment. This is a useful quality signal, but it is not a substitute for verifying scientific validity, source rights or the status of the exact version.
7. **Software:** HEPData's web application is GPLv2-or-later. This software licence is separate from the CC0 default for submitted data; do not conflate the repository application's code with data records.

## Suitability for IPAD LLM

**CONDITIONAL candidate for exact CC0 table datasets; low-to-moderate direct value for a general text corpus, with potential future value for structured science knowledge or carefully designed numerical reasoning tasks.**

- HEPData tables provide curated numerical results, variable names, units, qualifiers and uncertainties. These are valuable scientific data but are not conventional natural-language training examples.
- Table titles, variable labels, comments and publication metadata may support compact scientific explanation or structured question-answer transformations, but these transformations should be treated as derived data and evaluated for scientific fidelity.
- The associated paper abstracts and full articles are separate publication content sourced from INSPIRE or external publishers; do not ingest article text, figures or supplementary files under the table's CC0 licence without checking their own rights.
- Table-level overrides, resource-file licences and external links mean an entire record may contain mixed rights. A record can be considered only after its tables and resources are separated and each licence is verified.
- HEPData is more promising than raw event-level CERN Open Data for machine-readable numerical science facts, but still not a high-volume general English corpus. No current record count, licensed-record count, language distribution, duplicate rate, data-quality score or token count was established.

## Decision and gates

**CONDITIONAL — exact HEPData table records whose current licence metadata confirms CC0 may proceed to candidate-level verification.** HOLD tables carrying a different or unclear licence, attached resources without their own explicit rights, linked papers/articles, figures, software and external resources until independently cleared.

Before any future acquisition approval:

1. Identify exact records and tables with immutable record IDs, table IDs, versioned table DOIs and linked publication DOI.
2. Capture the current HEPData Terms of Use and exact table-level licence metadata; verify no non-CC0 override.
3. Separate tabular data, publication metadata/abstract, attached resource files, software, figures and external links; record independent rights for each.
4. Verify submitter/rights-holder authority and third-party rights, especially for material derived from published articles.
5. Preserve YAML/JSON source files, record/table versions, units, uncertainties, qualifiers, collaboration, publication metadata, review status, DOI and checksums.
6. Assess whether a future structured-science or numerical-reasoning task justifies inclusion; do not treat numerical tables as prose.
7. Obtain separate user approval before any search/API query, download, acquisition, processing, transformation or split assignment.

## Actions not taken

No HEPData search, API query, record/table retrieval, account creation, download, sample, provider contact, permission request, licence acceptance, acquisition, processing, transformation, tokenisation, source approval or split assignment occurred. No paper, software or supplementary resource was downloaded. No model, tokenizer, training, evaluation, application or infrastructure changes occurred.

## Official sources reviewed

- HEPData, [Terms of Use](https://www.hepdata.net/terms) (live page could not be retrieved in this session; see the terms caveat above).
- HEPData, [hepdata_lib usage: tables, variables, resources and licences](https://hepdata-lib.readthedocs.io/en/latest/usage.html).
- HEPData, [submission format and INSPIRE metadata](https://hepdata-submission.readthedocs.io/en/latest/introduction.html).
- HEPData, [record API and review-status documentation](https://hepdata.readthedocs.io/en/latest/modules/records.html).
- HEPData, [licence handling and default CC0 fallback](https://hepdata.readthedocs.io/en/latest/modules/records.html).
- CERN Open Science Office, [Research data management and open data](https://openscience.cern/research-data-management-open-data).
- HEPData, [software repository and GPLv2 licence](https://github.com/HEPData/hepdata).
- Durham-hosted HEPData presentation, [HEPData licence summary](https://www.ippp.dur.ac.uk/~watt/byers_hepdata_feb2025.pdf#page=14) (secondary corroboration of the terms wording; not a substitute for the live terms page).
