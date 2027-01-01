# UK National Biodiversity Network (NBN) Atlas biodiversity records rights audit — 2027-01-01

## Scope and disposition

**CONDITIONAL — high-priority UK biodiversity occurrence-record discovery source, but only exact records from datasets explicitly licensed CC0, CC BY or OGL and whose Data Partner terms permit the intended reuse. Exclude CC BY-NC records. Hold ambiguous, unlicensed, mixed-rights, species-list and restricted-resolution material.** NBN Atlas is an aggregation platform: data partners retain ownership and control of their datasets. The licence must be checked at the dataset/record level, and one Atlas page may contain records from multiple datasets with different licences.

This is not a corpus-wide licence. NBN Atlas provides four public licence types for occurrence records and images: CC0, CC BY, CC BY-NC and OGL. Sensitive-species records may also be subject to a Restricted Re-use Licence when enhanced-resolution access is granted. The Atlas's terms and Data Partner Terms are binding alongside the licence.

## Licence classes and project disposition

| Licence/access class | NBN-stated scope | IPAD LLM disposition |
|---|---|---|
| CC0 | Provider waives applicable copyright/IP rights; reuse including commercial use is permitted. | **CONDITIONAL** — verify exact dataset/record, provider authority, metadata and any Data Partner Terms; preserve provenance even where attribution is not a CC0 condition. |
| CC BY | Share/adapt, including commercial use, with appropriate credit, licence link and indication of changes. | **CONDITIONAL** — retain exact provider attribution and source/record identifiers; verify database-rights scope and third-party components. |
| OGL | Copy, publish, distribute, transmit, adapt and exploit commercially/non-commercially, subject to provider attribution. | **CONDITIONAL** — retain exact OGL version and attribution statement; verify the provider is entitled to license all included rights. |
| CC BY-NC | Non-commercial use only; commercial use requires separate provider permission. NBN guidance treats indirect use and viewing for paid/commercial work as commercial in relevant circumstances. | **EXCLUDE under current commercial-capable corpus policy**, absent a separately approved commercial grant. |
| Restricted Re-use (sensitive species / enhanced resolution) | Access controlled by the Data Partner; licence is specific to an activity of demonstrable environmental benefit. | **EXCLUDE** from model corpus and tokenizer/training/evaluation inputs. Do not seek enhanced-resolution access. |
| Species lists with licence shown as “other” / no associated licence | NBN documentation says species lists do not have associated licences in the same way as species occurrence datasets. | **HOLD** — no acquisition until a separate rights basis is established. |
| Missing, unclear, conflicting or bespoke Data Partner terms | Terms may be supplied in dataset metadata or displayed with content; the provider's specific terms apply. | **HOLD** until the exact rights and intended-use permissions are unambiguous. |

## Data Partner ownership, database rights and aggregation

NBN states that Data Partners retain ownership and control of their data, and are acknowledged when their data are used. The Atlas terms say content is protected by database rights and other intellectual-property rights. Data users must preserve ownership identifiers, comply with licence conditions and Data Partner Terms, and include the required attribution and disclaimer in derived products or publications.

A single Atlas web page can aggregate many datasets under different licences. Do not infer a page-wide licence from the page, map, search result, portal or download endpoint. The licence appears in dataset metadata and in downloads; the Atlas also supports licence filtering. Any future corpus manifest must preserve dataset ID, provider, original recorder where supplied, record ID, licence URI/version, exact attribution, Data Partner Terms URL, retrieval/version metadata and any record-specific restrictions.

The NBN Atlas Terms of Use describe a default grant to the Atlas where a contributor has not identified specific terms: a non-exclusive, worldwide, free, perpetual and irrevocable licence to manage and distribute content for non-commercial Atlas purposes and make content/derivatives available under CC BY 4.0. This is a grant from the contributor to the Atlas, not a reason to assume that every record without an explicit record-level licence is independently cleared for this project's commercial-capable training. **Missing or “other” licence metadata remains HOLD** pending provider-level rights evidence.

## Sensitive species, location generalisation and environmental risk

NBN's Sensitive Species List controls publication resolution. Public occurrence records for listed species are generalised/blurred; the exact location is not publicly supplied. The publicly visible generalised record may be used under the Creative Commons licence selected by the Data Partner. Enhanced-resolution records are available only by request to the provider and are subject to a Restricted Re-use Licence with conditions tied to a specific activity of demonstrable environmental benefit.

Do not request, infer, reconstruct or incorporate enhanced-resolution sensitive-species locations. For any future approved public-record candidate, preserve only the publicly released/generalised representation, respect any set-public-resolution restrictions and exclude any location detail that could undermine species protection. The project's corpus should not contain sensitive location coordinates, restricted records or derived reconstructions.

## Commercial-use interpretation and CC BY-NC

NBN's current commercial-use guidance defines commercial use by reference to use primarily intended for or directed towards commercial advantage or monetary compensation. It warns that using information gained by viewing CC BY-NC records for commercial purposes can itself breach the licence; downloading is not the only relevant act. It also explains that paid/contracted work is generally treated as commercial and that a provider may offer a separate commercial licence.

Because IPAD LLM is intended to remain a commercial-capable model/corpus, **exclude CC BY-NC records from all project corpus, tokenizer-fitting, training and evaluation data** unless a separately documented commercial grant is obtained and explicitly approved. Do not rely on the non-commercial nature of a particular training run or on the Atlas being free to access as evidence that NC records are compatible.

## Download, account and technical route

NBN's documentation says occurrence records and species lists can be downloaded as CSV and that a user account/login is required for downloads. The download guide instructs users to establish entitlement before downloading and warns that CC BY-NC misuse can result in a fixed penalty. The Atlas provides occurrence-search and spatial-portal workflows, and supports filtering by licence type.

Technical availability and a free account do not establish permission. This audit did not create an account, query the Atlas, export metadata, download records, request restricted data or contact a provider. A future authorised pilot must first identify exact dataset IDs and licence classes from public documentation/metadata, and only then seek separate project approval for acquisition.

## Candidate classes

| Candidate | Disposition | Required gate |
|---|---|---|
| Public occurrence dataset with explicit CC0 | **CONDITIONAL** | Confirm dataset-level licence, Data Partner Terms, provider ownership/authority, provenance and privacy/sensitivity controls. |
| Public occurrence dataset with explicit CC BY | **CONDITIONAL** | Preserve provider/recorder attribution, licence link, change notice, dataset/record IDs and database-rights evidence. |
| Public occurrence dataset with explicit OGL | **CONDITIONAL** | Verify exact OGL version, provider authority and required attribution. |
| CC BY-NC dataset or records | **EXCLUDE** | Incompatible with commercial-capable corpus policy absent separate approved commercial grant. |
| Sensitive-species enhanced-resolution data | **EXCLUDE** | Restricted licence is tied to specific environmental-benefit activity; no access request authorised. |
| Publicly generalised sensitive-species records | **HOLD/CONDITIONAL by exact licence** | Retain only generalised public representation and apply additional ecological-sensitivity screening. |
| Species lists with “other”/no associated licence | **HOLD** | Establish separate provider rights before use. |
| Mixed page, mixed-provider or missing licence | **HOLD** | Split by dataset/record and resolve every provider licence; do not infer from page-level UI. |
| Images, media and third-party components | **HOLD/EXCLUDE by item** | Separate image rights, contributor rights, likeness/privacy and Data Partner terms. |

## Quality, provenance and data protection

NBN records may be verified or unverified; verification status must be retained and must not be interpreted as a guarantee of truth or completeness. Occurrence records can be duplicated across providers, vary in taxonomic identification, coordinate precision, date precision, recorder attribution and observation method. Dataset/provider coverage is not necessarily representative of all UK biodiversity, and citizen-science reporting may be spatially and taxonomically biased.

Before any separately approved acquisition, define checks for schema, encoding, nulls, malformed coordinates, impossible dates, duplicate/near-duplicate observations, taxonomic synonymy and version changes. Keep source records immutable; any normalisation must be versioned and reversible. Preserve record IDs, dataset IDs, provider, original recorder where supplied, verification status, licence, attribution, event/observation dates, taxon identifiers, public coordinate uncertainty/generalisation, method and update date. Do not infer exact locations from blurred coordinates or combine external sources to re-identify sensitive sites.

Personal data and privacy should be screened, including named recorders, contact details, sensitive personal locations and any data-partner restrictions. Do not assume that the fact of a species sighting being publicly visible removes all privacy or database-rights obligations.

## Recommendation

Retain NBN Atlas as a **CONDITIONAL, record-level biodiversity source**, not a blanket approved corpus:
1. If a future acquisition phase is separately authorised, prioritise a small, well-documented set of public occurrence datasets explicitly marked CC0, CC BY or OGL.
2. Exclude all CC BY-NC records from commercial-capable corpus, tokenizer fitting, training and evaluation unless a separate commercial licence is secured and approved.
3. Exclude enhanced-resolution sensitive-species records; use only generalised public representations where the exact provider licence allows it and the ecological-sensitivity screen passes.
4. Hold species lists, missing/“other” licences, mixed-provider pages and bespoke Data Partner Terms until rights are independently established.
5. Keep images, maps, spatial layers and derived products separate from occurrence-record text/data and review each component's rights independently.
6. Preserve provider, recorder, dataset/record identifiers, licence/version, exact attribution, provenance, verification status, data precision and source snapshot.

This is preliminary rights screening, not legal advice or final clearance. The effect of database rights, licence obligations and model training/weights distribution should be reviewed by qualified counsel before any acquisition or use.

## Official sources reviewed

- NBN Atlas — [Guidance for using data](https://docs.nbnatlas.org/guidance-for-using-data/) (licence classes, Data Partner ownership, sensitive species, public-resolution rules).
- NBN Atlas — [Data licences](https://docs.nbnatlas.org/data-licenses/) (OGL, CC0, CC BY, CC BY-NC and Restricted Re-use).
- NBN Atlas — [Terms of Use](https://docs.nbnatlas.org/nbn-atlas-terms-of-use/) (database rights, provider terms, attribution, sensitive data and contributor grant).
- NBN Atlas — [Commercial and non-commercial use](https://nbnatlas.freshdesk.com/support/solutions/articles/201000131302) (commercial-use guidance for CC BY-NC).
- NBN Atlas — [Data licences, current support article](https://nbnatlas.freshdesk.com/support/solutions/articles/201000131300) (modified 27 August 2026).
- NBN Atlas — [Downloading occurrence records and species lists](https://docs.nbnatlas.org/nbn-atlas-downloading-data/) (CSV download and account requirement).
- NBN Atlas — [FAQs](https://docs.nbnatlas.org/faqs/) (commercial download depends on dataset licence; verification status).
- NBN Atlas — [About the NBN Atlas](https://nbnatlas.org/about-nbn-atlas/) (open-access model and sensitive-species exception).
- NBN Atlas — [How to filter records by licence type](https://docs.nbnatlas.org/how-to-filter-records-by-licence-type/) (exclude CC BY-NC at query/filter stage).
- NBN Atlas — [Share data with the NBN Atlas](https://docs.nbnatlas.org/share-data-with-the-nbn-atlas/) (Data Partner Agreement and ownership).

## Acquisition and processing status

No NBN Atlas account, login, catalogue query, API call, export, download, sample, data request, enhanced-resolution access request, provider contact, permission request, licence acceptance, acquisition, processing, approval or split assignment occurred. No training, evaluation, model, tokenizer, application or infrastructure changes were made.