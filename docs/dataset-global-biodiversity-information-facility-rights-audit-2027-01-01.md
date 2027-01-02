# Global Biodiversity Information Facility (GBIF) mediated biodiversity data rights audit — 2027-01-01

## Scope and disposition

**CONDITIONAL — high-priority international biodiversity occurrence and survey-data discovery network, but only exact publisher datasets carrying CC0 or CC BY and with clear source authority. Exclude CC BY-NC. Hold records with missing/ambiguous rights, incompatible upstream components, image/media rights or sensitive-location concerns.** GBIF is an infrastructure and aggregation network, not the owner or custodian of the biodiversity data it serves. Data publishers retain responsibility for having the rights and agreements needed to make datasets available.

GBIF's terms describe three standard Creative Commons licensing choices for occurrence datasets: CC0, CC BY and CC BY-NC. The exact publisher-selected licence and dataset metadata control. GBIF's Data User Agreement (last updated 15 September 2026) requires users to retain ownership identifiers with every record shared onward, publicly acknowledge Data Publishers and follow the publisher's licence; if the user agreement and publisher licence conflict, the publisher licence prevails.

## Licence classes and project disposition

| Licence | GBIF-stated conditions | IPAD LLM disposition |
|---|---|---|
| CC0 1.0 | Data available for any use without restriction or particular user requirements, subject to any rights outside the waiver and accurate scope. | **CONDITIONAL** — verify dataset provenance, publisher authority, third-party components and metadata; preserve identifiers and lineage. |
| CC BY (exact version in dataset metadata) | Any use, including commercial, with appropriate attribution as specified by the owner. | **CONDITIONAL** — retain exact attribution, licence URI/version, dataset DOI, publisher and source identifiers; record changes. |
| CC BY-NC (exact version in dataset metadata) | Reuse with attribution only for non-commercial purposes. | **EXCLUDE under current commercial-capable corpus policy**, unless a separate commercial grant is obtained and explicitly approved. |
| Missing, invalid, legacy or ambiguous licence metadata | GBIF's policy expects standard machine-readable licences on open-access occurrence datasets, but legacy and underlying component rights still require scrutiny. | **HOLD** until publisher-level licence and rights authority are verified. |
| Images, media and embedded third-party content | GBIF training guidance notes images are not necessarily subject to the same licence as the dataset. | **HOLD/EXCLUDE by item** pending separate media rights. |
| Sensitive or generalised location data | Dataset metadata may withhold or generalise sensitive information; the guide includes specific guidance for data generalisation and withheld information. | **EXCLUDE restricted data; retain only released public/generalised values where the exact licence and sensitivity screen permit.** |

## Publisher authority and underlying rights

GBIF's Data Publisher Agreement requires publishing institutions to warrant that they have made the necessary agreements with original owners and third parties to publish the data through GBIF. GBIF does not assert intellectual-property rights in the data and respects conditions set by affiliated data publishers. This publisher warranty is important provenance evidence, but it is not an independent audit of every upstream contributor, database right, image or personal-data issue.

GBIF's network includes data aggregated from many institutions, national nodes, research programmes and citizen-science projects. A GBIF download can therefore contain many publishers and datasets. Do not treat GBIF's network-wide standardisation as a blanket grant for every record or component. Keep each dataset's licence, publisher, DOI, source identifiers and original ownership information attached to every record. Split mixed downloads into independently screened source datasets before any future approval.

## Commercial use and CC BY-NC

GBIF's Terms of Use acknowledge that interpretations of commercial and non-commercial use vary and that broad grey areas exist. GBIF says it does not impose a universal definition and encourages good-faith communication between users and publishers where intended use is unclear. That discussion does not override the CC BY-NC licence or provide a blanket commercial-training exception.

Because IPAD LLM is intended to remain commercial-capable, **exclude CC BY-NC datasets and records from the corpus, tokenizer fitting, training and evaluation** unless the exact publisher separately grants commercial rights and the project owner approves the specific scope. Do not infer that model research, non-profit data publishers, free downloads or the absence of immediate revenue makes the intended use non-commercial.

## Attribution, identifiers and download DOI

The GBIF Data User Agreement requires the identifier of data ownership to be retained with every record shared onward. Users must publicly acknowledge Data Publishers, using dataset and/or download DOIs where appropriate, and comply with each publisher's licence. GBIF's citation guidance explains that downloads receive DOIs so that complex multi-dataset queries can be cited and traced.

For a future approved dataset, preserve at minimum: GBIF dataset key, publisher/organisation, original owner/recorder where supplied, occurrence ID, dataset DOI, download DOI, exact licence and version, licence URL, attribution text, source dataset identifiers, metadata snapshot, basis of record, taxon identifiers, event date, public location/generalisation, dataset version, retrieval date and all transformation lineage. Keep the download DOI and citation string alongside the source manifest rather than relying only on a single aggregate citation.

## Dataset classes and technical representation

GBIF supports occurrence, checklist, sampling-event and metadata dataset classes. Occurrence data are commonly distributed using Darwin Core and Darwin Core Archive (DwC-A), with `meta.xml` describing file/extension structure and `eml.xml` carrying resource metadata. Sampling-event datasets may contain nested event structures, survey effort, methods, sampling protocols, absences, abundance, measurements and occurrence records. A dataset's licence and its structure must be captured before any parsing or transformation.

GBIF's current survey and monitoring guide (v2.0, published 4 December 2026) recommends preserving survey structure, spatial/temporal/taxonomic scope, sampling protocols, effort and event hierarchy. These fields are essential for interpretation: an isolated occurrence row can lose context about how, where, when and why a survey was performed. For any future approved source, retain raw DwC-A files and metadata, then build a versioned normalised representation without discarding event relationships or original field values.

## Quality, sensitivity and representativeness

GBIF explicitly does not guarantee the accuracy or completeness of data served through its portal and web services. The 2026 survey guide also warns that standardised aggregated data can still be difficult to interpret because source datasets differ in methodology and metadata quality. Verification and standardisation should not be confused with scientific validation.

Screen for taxonomic-name and synonym changes, duplicate occurrences, invalid coordinates, coordinate uncertainty, impossible dates, missing basis-of-record values, inconsistent event/occurrence relationships, data generalisation, withheld fields, sampling effort and survey scope. Preserve original values and flag quality issues rather than silently correcting them. Biodiversity data are unevenly distributed across regions, taxa, institutions and observation methods; occurrence frequency is not a direct measure of abundance or ecological importance.

Do not attempt to reconstruct protected-species locations or combine external information to reverse-engineer withheld coordinates. Screen for personal data and sensitive recorder details, precise private-site locations, commercially confidential source data, disease-vector/pathogen information and any dataset-specific restrictions. The current guide has dedicated treatment of sensitive data generalisation and withheld information.

## Candidate classes

| Candidate | Disposition | Gate |
|---|---|---|
| Exact dataset explicitly CC0 | **CONDITIONAL — high-priority** | Verify publisher authority, upstream rights, metadata, data class and sensitive-data controls. |
| Exact dataset explicitly CC BY | **CONDITIONAL — high-priority** | Preserve publisher attribution, licence link, change notice, dataset/download DOI and ownership IDs per record. |
| Dataset explicitly CC BY-NC | **EXCLUDE** | Non-commercial only; not compatible with the commercial-capable project without separate commercial grant. |
| Mixed publisher or multi-dataset download | **HOLD pending decomposition** | Split by dataset and licence; retain original ownership ID for each record. |
| Dataset with missing/legacy/unclear rights | **HOLD** | Obtain exact publisher licence and rights evidence before use. |
| Images/media attached to occurrence records | **HOLD/EXCLUDE by item** | Image rights may differ from dataset licence. |
| Sensitive, generalised or withheld records | **EXCLUDE restricted; conditional public form** | Keep only the released representation and preserve location uncertainty; no reconstruction. |
| Checklist, sampling-event or metadata dataset | **CONDITIONAL by exact dataset** | Verify dataset-specific licence and preserve event/survey structure and all provenance. |

## Recommendation

Retain GBIF as a **CONDITIONAL high-priority international discovery source**, not a pre-approved corpus:
1. Consider only exact datasets carrying CC0 or CC BY and with publisher rights authority and complete metadata.
2. Exclude CC BY-NC datasets from all project corpus, tokenizer, training and evaluation inputs unless separate commercial permission is obtained and approved.
3. Do not treat a GBIF aggregate download as one rights unit. Preserve each publisher, dataset key, record ownership identifier, licence and DOI.
4. Keep images/media separate; the occurrence dataset licence may not cover them.
5. Preserve Darwin Core / event structure, raw metadata and source files; validate taxonomic, temporal, spatial, duplicate and survey-context quality.
6. Respect sensitive-species and withheld-location policies; do not reconstruct or infer restricted locations.

This is preliminary rights screening, not legal advice or final clearance. Compatibility of CC0/CC BY data and attribution obligations with model training, model weights/checkpoints and downstream distribution should be reviewed by qualified counsel before acquisition.

## Official sources reviewed

- GBIF — [Terms of use](https://www.gbif.org/terms) (CC0, CC BY and CC BY-NC policy; quality disclaimer; commercial-use interpretation).
- GBIF — [Data user agreement](https://www.gbif.org/terms/data-user), last updated 15 September 2026 (ownership identifiers, publisher acknowledgement, publisher licence precedence).
- GBIF — [Data publisher agreement](https://www.gbif.org/terms/data-publisher) (publisher warranty of rights and authority; GBIF does not claim IPR).
- GBIF — [Quick guide to publishing data](https://www.gbif.org/publishing-data) (dataset classes and licence selection).
- GBIF — [Citation guidelines](https://www.gbif.org/citation-guidelines) (download DOIs and source citations).
- GBIF — [Guide for publishing biological survey and monitoring data to GBIF, v2.0, 4 December 2026](https://docs.gbif.org/guide-publishing-survey-data/en/) (Darwin Core, DwC-A, survey context, sensitive data and quality limitations).
- GBIF — [Principles of GBIF-mediated data](https://training.gbif.org/en/data-use/gbif-mediated-data-principles) (licence classes, provenance and image-rights caveat).

## Acquisition and processing status

No GBIF account, data-user agreement acceptance, portal query, API call, export, download, sample, dataset request, publisher contact, permission request, licence acceptance, acquisition, processing, approval or split assignment occurred. No training, evaluation, model, tokenizer, application or infrastructure changes were made.