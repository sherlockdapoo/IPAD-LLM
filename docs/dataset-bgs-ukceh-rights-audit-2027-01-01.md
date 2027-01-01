# British Geological Survey and UK Centre for Ecology & Hydrology rights audit — 2027-01-01

**Scope:** preliminary rights and suitability screening for British Geological Survey (BGS) and UK Centre for Ecology & Hydrology (UKCEH) environmental/geoscience material as potential sources for IPAD LLM's English-language corpus.

**Status:** documentation-only research. No dataset, map, report, image, sample or metadata export was downloaded or processed. No licence was accepted, application submitted, fee paid or permission requested. This is a conservative project screening, not legal advice or a final legal determination.

## 122. British Geological Survey (BGS)

### 122.1 Source and rights structure

BGS distinguishes environmental data from information products. Its licensing page says environmental data are supplied under the Open Government Licence (OGL) wherever possible, while information products are usually governed by a separate BGS digital-data licence and may be chargeable. The full catalogue includes both open and licensed products; therefore the BGS brand, catalogue or OpenGeoscience access route is not itself a blanket licence for every item.

BGS's OGL page gives a specific attribution requirement: “Contains British Geological Survey materials © UKRI [year]”. This supports a **CONDITIONAL** disposition for exact BGS items whose own record and delivery terms confirm OGL coverage, subject to OGL exclusions, third-party rights, personal data and the exact item-level notice.

### 122.2 Licensed data and explicit AI restriction

BGS's current digital-data licensing page is unusually explicit: a BGS digital-data licence does not authorise use of licensed datasets for AI purposes, including use as reference training material, unless the agreement expressly states otherwise or BGS provides separate written authorisation. The page directs prospective AI users to contact BGS IPR with details of intended use.

The general digital-data licence conditions also restrict use to specified internal users, public-task/statutory purposes and academic or other non-commercial research; they prohibit commercial product/service incorporation, transfer/sublicensing and placing licensed data on the internet. BGS offers data-exploration licences for internal evaluation and separate reseller arrangements for specified commercial products, but these are not training grants by implication.

**Disposition:**
- Exact OGL-labelled BGS environmental datasets: **CONDITIONAL**; retain item-level licence evidence and required UKRI/BGS attribution.
- BGS digital-data-licensed products, including datasets whose licence does not expressly authorise AI training: **EXCLUDE from the current training candidate pool** unless a separate signed agreement or written authorisation explicitly covers commercial LLM training and the intended model artefacts.
- BGS reports, books, maps, photographs, illustrations and website prose: **HOLD / CONDITIONAL by exact item**. Do not infer that a data-product OGL notice clears separately published material, images, maps, third-party contributions or site content.
- Data-exploration, academic, internal-business, charity/public-benefit or ordinary reseller permissions: **not sufficient by themselves** for commercial LLM training.

### 122.3 Suitability and acquisition gates

BGS's principal holdings are geoscience datasets, maps, borehole records, models and technical publications. Most geospatial and scientific data are structured or spatial rather than natural-language examples. They should not be silently converted into prose or treated as ordinary conversational training text. A future text-only candidate would need to be a clearly identified, rights-cleared BGS-authored report or explanatory text, with its own licence and third-party review.

Before any acquisition, record the canonical dataset/document identifier, exact version or publication date, owner and contributors, licence file/version, attribution text, source URL, retrieval date, checksum, format, geographic/time coverage, known third-party components and whether the intended use includes training, fine-tuning, embeddings, evaluation, derived text, model weights and checkpoint distribution. Keep maps, images, geospatial layers and third-party basemaps outside the text corpus unless separately authorised.

## 123. UK Centre for Ecology & Hydrology (UKCEH)

### 123.1 Source and licence structure

UKCEH describes a portfolio of information products and states that its licensing approach covers commercial, non-commercial and academic customers. Some products may be used within an organisation and in the development/sale of value-added products, while access is arranged through product-specific quote requests. This is not a blanket permission for machine-learning training.

The Environmental Information Data Centre (EIDC) publishes a standard click-through licence for UKCEH data. It states that UKCEH owns the data and associated rights unless otherwise stated, and grants a non-exclusive, non-transferable, royalty-free licence only for the enumerated permitted uses. Corporate licensees are limited to internal business use; the licence permits publications/reports based on the data and certain derived products, but restricts financial gain from access to derived products unless a value-added reseller agreement applies. It also prohibits making the data available on an internet site and prohibits sale, sublicensing or other distribution of the data.

The standard licence requires the data to be kept confidential and access controlled. It requires attribution and relevant metadata/DOI citation. On termination, the licensee must delete the data, including partial or modified versions and datasets derived from it. The terms do not expressly grant LLM training, retention of training examples, model-weight/checkpoint use, or distribution of derived model artefacts.

### 123.2 Disposition

- UKCEH EIDC items governed by the standard click-through licence: **HOLD / EXCLUDE from training** pending explicit written permission that overrides or clarifies the restrictions and expressly covers commercial LLM training, retention of training-derived artefacts, model weights/checkpoints and downstream distribution. Internal business use or permission to publish reports is not sufficient.
- UKCEH information products offered under bespoke commercial licences: **HOLD** until the exact product licence is reviewed and expressly clears the intended training pipeline and model artefacts. Permission to build or sell a conventional value-added product does not automatically authorise training a general-purpose language model.
- A specific UKCEH dataset explicitly released under OGL, CC0 or another compatible commercial licence: **CONDITIONAL** only after verifying that the licence applies to the complete data item, all fields/components and the intended transformations; confirm third-party rights, personal data and attribution requirements.
- EDINA Environment Digimap educational-use access: **EXCLUDE** for the commercial-training candidate pool unless a separate compatible licence is obtained. Educational or non-commercial academic access is not a commercial AI-training grant.
- UKCEH publications and website text: **HOLD / CONDITIONAL by document**; the information-products page does not establish a blanket licence for narrative publications, photographs, figures, maps or third-party contributions.

### 123.3 Suitability and acquisition gates

UKCEH's land-cover maps, habitat layers, rainfall grids, hydrological models and river-network products are primarily structured geospatial data. They may be relevant to a future separately governed structured-data or domain-evaluation track, but they are not automatically suitable as plain-text language-model training examples. Do not turn map labels, raster values, coordinates or metadata into synthetic prose without an approved data specification and rights review.

For any future candidate, preserve the EIDC record identifier, DOI, version, dataset-specific licence and its version/date, owner and contributor statements, citation requirements, access conditions, permitted transformations, retention/deletion obligations, personal-data assessment, third-party components and checksum. Confirm whether the standard click-through licence is actually the licence shown for that dataset; do not assume all EIDC records share identical terms.

## 124. Consolidated decision

| Source class | Screening disposition | Reason |
|---|---|---|
| BGS exact OGL-covered environmental datasets | CONDITIONAL | OGL is available where explicitly applied; item-level coverage and attribution still need verification. |
| BGS digitally licensed datasets/products | EXCLUDE pending express authorisation | BGS expressly excludes AI/reference training unless the agreement or separate written authorisation says otherwise. |
| BGS reports, maps, images and web prose | HOLD / CONDITIONAL by item | Separate copyright, OGL scope, third-party and media rights must be established. |
| UKCEH standard EIDC click-through datasets | HOLD / EXCLUDE pending express permission | Internal-use, confidentiality, no-sublicensing, derived-product financial-gain and deletion restrictions do not clearly permit LLM training and model artefacts. |
| UKCEH bespoke commercial products | HOLD | Product development/resale permissions are product-specific and do not establish training rights. |
| UKCEH item expressly under a compatible open licence | CONDITIONAL | Verify the exact item, full component coverage, provenance, attribution and privacy. |
| EDINA educational-use access | EXCLUDE | Educational/non-commercial access is not a commercial-training licence. |

**No source in this audit is approved for acquisition or training.** No examples were assigned to train, validation, development or final held-out splits. These decisions do not alter the existing benchmark-protection policy.

## Official sources reviewed

1. BGS, [Digital data licensing and resellers](https://www.bgs.ac.uk/information-hub/licensing/) — distinction between OGL environmental data and separately licensed information products; standard licence scope; explicit AI/ML and reference-training restriction; written authorisation route.
2. BGS, [Open Government Licence](https://www.bgs.ac.uk/bgs-intellectual-property-rights/open-government-licence/) — OGL statement and required BGS/UKRI acknowledgement.
3. UKCEH, [Information products](https://www.ceh.ac.uk/data/information-products) — product-specific licensing and commercial/non-commercial/academic routes.
4. UKCEH Environmental Information Data Centre, [Click-Through Licence for Access to Data Available from UKCEH](https://eidc.ceh.ac.uk/licences/standard-click-through) — ownership, grant, permitted uses, restrictions, confidentiality, attribution and termination/deletion terms.
5. EDINA, [Environment Digimap EULA](https://digimap.edina.ac.uk/help/files/resource-hub/downloads/licences/environment-eula.pdf) — educational-use restrictions; reviewed as a separate access route, not a general UKCEH training licence.

**Review date:** 2027-01-01. **Researcher status:** preliminary desk review only; no legal counsel review or rights-holder confirmation.
