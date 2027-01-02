# Zenodo rights and research-corpus suitability audit — 2027-01-02

## Scope and method

This is a documentation-only review of Zenodo's current Terms of Use, General Policies, licence guidance, record/versioning help, developer documentation and AI Usage Notice. It assesses Zenodo as a repository-discovery route, not as one uniformly licensed dataset.

## Source profile

Zenodo is a general-purpose research repository for datasets, publications, software, posters, presentations and other research artefacts across fields and languages. A record consists of metadata, files and a persistent DOI. Depositors retain ownership; Zenodo does not acquire the content's intellectual property merely by hosting it. Any user may deposit material for which they possess the appropriate rights, so repository membership is not evidence that content is independently rights-cleared or scientifically validated.

## Rights and licensing findings

1. **Metadata:** Zenodo's Terms of Use and General Policies state that metadata is reusable under CC0, except email addresses. The metadata includes descriptive fields such as titles, creators and descriptions. Exclude email addresses and other personal contact details from any metadata corpus even though the broader metadata is CC0.
2. **Files and record licences:** Zenodo's licence guidance states that the default record licence is CC BY 4.0. Depositors can choose other standard or custom licences. General Policies require a licence for all publicly available files, and state that reuse of data objects is subject to the licence under which they were deposited. The default is not a repository-wide grant: inspect the actual rights field and licence URL for every record and every file.
3. **Mixed-licence records:** Zenodo expressly supports records whose files have different licences (for example, software under MIT and documentation under CC BY). A record-level summary can therefore be insufficient. Keep each file and its own licence, copyright notice, creator and provenance separate; exclude ambiguous, custom, NC, ND, non-commercial-only or otherwise incompatible components.
4. **Uploader responsibility and rights chain:** The uploader is exclusively responsible for ensuring that deposited content is suitable for open dissemination and complies with privacy, data-protection and intellectual-property requirements. Zenodo does not transfer IP rights to users, does not endorse content and provides material “as is”. An uploader's licence declaration is evidence to preserve, but it does not eliminate the need to inspect third-party material, source works, embedded images, publisher content, human-subject data and depositor authority.
5. **Access restrictions:** Files may be open, closed/restricted or embargoed; metadata remains public. Restricted files are not public and may be shared only with depositor approval. Embargoed files become public at the specified date. Public metadata must not be mistaken for public access or reuse rights in the underlying files.
6. **Versioning and withdrawals:** Published record metadata can be modified, but files and their persistent identifier cannot be modified in place. File changes create a new version with separate metadata, files and a version-specific DOI. Withdrawn objects may be represented by tombstones; Zenodo retains the DOI and URL, and the metadata dump includes a deleted-records export. Preserve the exact version DOI, record DOI, file checksums and withdrawal/deletion status; revalidate records before later use.
7. **Non-military use restriction:** Zenodo Terms of Use state that access to its content is for non-military purposes only. This is a material use restriction and must be treated as a hard eligibility gate for any proposed use and downstream model deployment. Do not include a record in the candidate corpus unless the project's intended use is demonstrably within that restriction.
8. **AI Usage Notice:** Zenodo's AI Usage Notice (last revised 31 July 2026) describes Zenodo's own internal AI practices. It says uploaded files are not used to train Zenodo's models; its internal classification models are trained using published metadata such as titles, descriptions and keywords. This notice is not a licence for external reuse and does not replace the Terms of Use or record-level licences.
9. **Bulk metadata and API operations:** Zenodo recommends OAI-PMH harvesting or monthly metadata dumps for large metadata subsets rather than repeated search API calls. The latest three metadata-dump snapshots include timestamps, version IDs, sizes, checksums and download links; a separate deleted-records CSV is provided. API and OAI-PMH rate limits apply, and identifiable User-Agent headers are requested. Metadata dumps are metadata exports, not a blanket licence or full-text dataset download route.

## Suitability for IPAD LLM

**CONDITIONAL discovery source; potentially high breadth, but no repository-wide corpus approval.**

- Zenodo may contain relevant English research reports, educational resources, technical documentation and scientific publications. Its broad disciplinary and language coverage also means large volumes of irrelevant or structured/non-text content.
- Metadata is a separate CC0 candidate after excluding email addresses and personal contact details. Metadata alone is not a substitute for full-text training data.
- File content may be CC BY 4.0, CC0, another compatible licence, or a restrictive/custom licence. Rights must be assessed at file level, not inferred from the repository, record title, DOI or abstract.
- Records may include preprints, published articles, software, datasets, supplementary materials, theses, posters and presentations. Scientific quality, peer-review status, version, source-work rights, privacy, third-party material and duplication need separate checks.
- The repository's depositor-led model and “as-is” policy make provenance and quality heterogeneity substantial. No record counts by licence, English-language count, full-text availability, duplicate rate, corpus size or token count were established.
- The non-military restriction applies to use of Zenodo content and must be resolved before any inclusion or downstream deployment. No assumption is made that a general-purpose model automatically satisfies it.

## Decision and gates

**CONDITIONAL — metadata only under CC0, excluding email addresses and personal contact details. For files, CONDITIONAL only at exact file-level licence scope and only after the non-military-use restriction is confirmed to be satisfied.** HOLD files with missing/ambiguous/custom restrictive rights, closed/restricted access, embargoes not yet expired, unresolved third-party content, personal/sensitive data, or incompatible NC/ND terms.

Before any future acquisition approval:

1. Define the exact non-military intended use and downstream deployment scope required by Zenodo's Terms of Use.
2. Build an immutable record/file manifest containing record ID, concept ID, version DOI, file name, checksum, creator, publication date, access status and exact file licence.
3. Separate metadata from each file; exclude metadata email addresses and personal contact fields.
4. Inspect every file's licence and rights-holder authority, including mixed licences, custom terms, third-party assets, publisher content and source datasets.
5. Exclude closed/restricted files and embargoed files until their access status changes lawfully; do not use metadata visibility as a proxy for file access.
6. Preserve the metadata-dump snapshot ID/checksum, record and file version, withdrawal/deletion state, and all attribution requirements.
7. Apply privacy, personal-data, sensitive-data, provenance, scientific-quality, deduplication and text-extraction checks.
8. Obtain separate user approval before any metadata harvesting, API query, file download, acquisition, processing, tokenisation or split assignment.

## Actions not taken

No Zenodo search, OAI-PMH harvest, metadata-dump request, API query, record/file retrieval, account creation, download, sample, provider contact, permission request, licence acceptance, acquisition, processing, tokenisation, source approval or split assignment occurred. No dataset files or metadata dumps were accessed. No model, tokenizer, training, evaluation, application or infrastructure changes occurred.

## Official sources reviewed

- Zenodo, [Terms of Use v1.3](https://about.zenodo.org/terms/).
- Zenodo, [General Policies v1.0](https://about.zenodo.org/policies/).
- Zenodo, [Licences and rights](https://help.zenodo.org/docs/deposit/describe-records/licenses/).
- Zenodo, [About records, access and versions](https://help.zenodo.org/docs/deposit/about-records/).
- Zenodo, [Manage versions](https://help.zenodo.org/docs/deposit/manage-versions/).
- Zenodo, [Developer documentation: REST API, OAI-PMH, metadata dumps and rate limits](https://developers.zenodo.org/).
- Zenodo, [AI Usage Notice v1.0, last revised 31 July 2026](https://about.zenodo.org/ai-usage-notice/).
