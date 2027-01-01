# UK Environment Agency publications, research and environmental information rights audit — 2027-01-01

## Scope and disposition

**CONDITIONAL — high-priority UK environmental-policy and technical-text candidate, but only for individually verified Environment Agency-authored or Crown-owned narrative items with an applicable Open Government Licence (OGL) notice.** The Environment Agency publication scheme is a discovery and access description, not a blanket grant for every linked publication or record. Its GOV.UK publication scheme links to the publications catalogue, research, and Defra environmental data services, but the exact rights basis must be established for each item.

Do not treat the whole Defra Data Services Platform, public registers, consultation attachments, permit records, or linked third-party reports as one OGL corpus. Structured environmental data is a separate candidate class and is outside the proposed prose corpus unless independently approved.

## Official rights evidence

1. The Environment Agency publication scheme identifies publication categories and routes to the publications catalogue, research, and the Defra Data Services Platform. It describes where information may be found and does not itself state that every linked item has one common licence. Information not online may be supplied on request; no request was made.
2. The Defra Data Services Platform terms say site content and data are published under OGL unless otherwise indicated, while logos/trademarks are excluded and some services have separate terms. The platform is owned by Defra and managed by the Environment Agency; it may change or remove content without notice. This is a platform-level default, not proof that every linked or embedded component is licensable by the Agency.
3. The platform's Environment Agency reuse FAQ, created 17 December 2026, says many low-risk datasets are published under OGL, while the Environment Agency Conditional Licence is used where risks or third-party rights require additional conditions. The FAQ says OGL permits commercial reuse subject to its terms; the Conditional Licence must be checked with the dataset's supporting information. It also states that OGL excludes personal data and that some records may contain personal data which the Agency is legally required to publish. That statutory publication basis does not itself authorise downstream corpus reuse.
4. Public Registers Online explicitly separates registers offered under the Environment Agency Conditional Licence from a smaller list offered under OGL. It warns that supporting information must be checked to establish whether conditional terms are suitable; otherwise the information may be read-only. Some listed special conditions restrict use to internal/personal purposes, impose a one-year permitted-use period, or confine use to work under a contract. Those classes are **HOLD/EXCLUDE** from a persistent commercial-capable text corpus unless a separate compatible grant is evidenced.
5. Example dataset metadata shows why item-level lineage matters: the Water Quality Explorer is marked OGL with Environment Agency copyright/database-right attribution, but describes measurements and samples rather than authored prose. It is a structured-data resource, not a text-corpus source. Other metadata can disclose third-party components, such as Ordnance Survey material, which is not automatically covered by the Environment Agency's OGL notice.

## Candidate classes

| Class | Disposition | Gate |
|---|---|---|
| Environment Agency-authored policy, guidance, research reports and explanatory narrative | **CONDITIONAL** | Verify exact item author/copyright holder, explicit OGL notice or other compatible grant, attribution, publication/version date, and third-party content. The publication scheme alone is insufficient. |
| Agency-funded or commissioned research authored by universities, consultants or contractors | **HOLD pending item-level rights chain** | Funding, commissioning, hosting or Agency contribution does not by itself prove the Agency owns all text. Check contract/publisher rights, named authors, acknowledgements, and each report's copyright page. |
| Defra Data Services Platform datasets | **Separate structured-data track; conditional by dataset** | Read the exact dataset metadata, licence, supporting information, lineage, update frequency and restrictions. Do not mix tabular, geospatial, measurement or observation data into the prose corpus by default. |
| Environment Agency Conditional Licence datasets and public-register records | **HOLD by default** | Conditions may impose use-purpose, sharing, term, refresh or third-party limitations. Do not assume the licence is compatible with persistent model training, derived corpora, weights or downstream distribution. |
| Public-register material with personal or commercially confidential information | **EXCLUDE unless a lawful and compatible basis is independently established** | Public availability or a statutory publication duty is not a general training permission. OGL expressly excludes personal data; perform privacy, confidentiality and disclosure screening. |
| Maps, aerial imagery, geospatial basemaps, logos, photographs and third-party attachments | **EXCLUDE/HOLD by component** | Ordnance Survey, Natural England, UKCEH, consultants and other providers may retain separate rights. An Environment Agency attribution line is not proof that all embedded components are OGL. |

## Corpus and operational evidence

The publication scheme links a publications catalogue and research pages, but the reviewed material did not establish a complete machine-readable inventory of English narrative full text, a stable bulk export, a comprehensive snapshot, or reliable total document/token counts. The Data Services Platform has APIs and dataset-specific downloads, but those are data services and do not establish a bulk narrative publication route. No API was called, account created, dataset downloaded, catalogue exported, or sample inspected.

For any later approved pilot, preserve at minimum: issuing organisation; exact item title and canonical URL; named authors and contributors; copyright holder; funding/commissioning relationship; publication and revision dates; document/report identifier; exact licence text/version and evidence URL; mandatory attribution; third-party credits and excluded page/figure ranges; source language; document format; HTML/PDF rendition lineage; update/supersession status; and privacy/confidentiality review outcome.

For structured data considered separately, preserve dataset identifier, publisher, exact licence and conditions, attribution statement, lineage, temporal/geographic coverage, update frequency, revision timestamp, schema/version, third-party rights, personal-data warning, and any licence renewal or retention term.

## Recommendation

Retain the Environment Agency as a **CONDITIONAL candidate**, prioritising individually evidenced OGL narrative guidance and research reports only after provenance and rights checks. Keep all structured environmental data separate. Do not ingest Conditional Licence/public-register content, personal data, OS-backed mapping, or third-party/commissioned material merely because it is accessible through an Agency platform. OGL suitability for machine-learning training, checkpoint/weight distribution and downstream use still requires qualified legal review; this audit is preliminary screening, not legal advice or final clearance.

## Official sources reviewed

- Environment Agency Publication Scheme: https://www.gov.uk/government/organisations/environment-agency/about/publication-scheme
- Defra Data Services Platform terms and conditions: https://environment.data.gov.uk/help/terms-and-conditions
- Reusing Environment Agency data: licences and permissions (created 17 December 2026): https://environment.data.gov.uk/support/faqs/275874594/2106753025
- Defra Data Services Platform: Overview of Licences: https://environment.data.gov.uk/support/faqs/275874594/275874729
- Public Registers Online — data licence information: https://environment.data.gov.uk/public-register/view/data-licence
- Example Water Quality Explorer dataset metadata: https://environment.data.gov.uk/dataset/8034d47a-ba8a-4978-aca0-bd5d6e870536
- Example dataset with Ordnance Survey lineage: https://environment.data.gov.uk/dataset/7804bf80-d465-11e4-aa9b-f0def148f590

## Acquisition and processing status

No Environment Agency or Defra account, API call, catalogue export, report/PDF/HTML download, dataset download, sample, contact, permission request, licence acceptance, acquisition, processing, approval or split assignment occurred. No training, evaluation, model, tokenizer, application or infrastructure changes were made.
