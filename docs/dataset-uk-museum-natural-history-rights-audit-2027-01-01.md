# UK museum and natural-history collections rights audit — 2027-01-01

**Scope:** preliminary rights and corpus-suitability screening for the Natural History Museum (NHM), Royal Botanic Gardens, Kew (RBG Kew), and Science Museum Group (SMG) collection/data portals as potential sources of English-language text for IPAD LLM.

**Status:** documentation-only research. No bulk export, API response, image, specimen record, collection object, catalogue text or metadata was downloaded or processed. No licence was accepted, application submitted, fee paid or permission requested. This is conservative desk screening, not legal advice or a final legal determination.

## 125. Natural History Museum Data Portal

### 125.1 Licence architecture

NHM's Data Portal terms state that the licence field in each individual dataset record determines the terms applicable to that dataset. Dataset metadata published on the portal is CC0. Multimedia assets within datasets have separate licence restrictions; the default is CC BY with copyright attributed to The Trustees of the Natural History Museum, London. The portal permits use for any purpose only insofar as that use does not infringe the relevant licence and portal terms. It also asks users to contact the Museum when reusing data, disclaims warranties as to quality/accuracy, and prohibits implying Museum endorsement.

This is not a blanket CC0 grant for all portal contents. CC0 applies to dataset metadata; the data itself is governed by its record-level licence. Images and other multimedia need their own rights review. Portal access also has request-rate limits and may be suspended where clients exceed them.

### 125.2 Disposition

- Dataset catalogue metadata covered by the portal-wide CC0 statement: **CONDITIONAL / candidate**, subject to confirming the exact fields are metadata rather than embedded third-party material, and preserving source/version/provenance.
- Individual dataset records: **CONDITIONAL by exact record** only where the record's licence explicitly permits commercial reuse and the complete text fields/components are covered. Do not infer a dataset licence from the metadata licence.
- Multimedia assets: **CONDITIONAL by asset** under its stated licence; default CC BY does not override a different item-level notice or third-party ownership.
- Specimen, field-collection or contributor information containing personal data, sensitive locations or restricted conservation information: **HOLD / EXCLUDE** pending a separate privacy, conservation and rights assessment. Do not infer that public availability makes sensitive location data appropriate for a general-purpose text corpus.
- Portal-wide web pages, research articles and other NHM publications: **HOLD / CONDITIONAL by page or publication**; the Data Portal terms do not establish a blanket licence for every NHM web property.

### 125.3 Suitability and controls

The portal is principally research and collections data. Many records are structured taxonomic, occurrence, specimen or environmental metadata rather than coherent natural-language examples. For any future text candidate, define eligible text fields explicitly, retain the record's licence and source metadata, and exclude image binaries, embedded third-party text, personal data, sensitive geolocation and non-text values unless separately authorised and governed. Observe API rate limits; do not use bulk extraction as a substitute for a documented access method.

## 126. Royal Botanic Gardens, Kew

### 126.1 Separate website and science-data regimes

Kew's general website terms reserve copyright and prohibit commercial use of website content without a licence from Kew or its licensors. They also require acknowledgement of Kew and identified contributors, and state that separate notices can supersede the general terms.

Kew's dedicated Science Data & Resources terms are materially different: the licence field on each individual dataset record governs that dataset; dataset metadata is CC BY; multimedia assets, including images, have additional restrictions and are CC BY by default. Kew requires appropriate credit/citation for CC BY data and states that contributed scientific data remain subject to the data owner's terms, with no additional Kew restriction imposed on those contributions. Kew also sets API traffic limits and reserves the right to suspend access for excessive requests.

Kew's information-release policy says CC BY is its standard publication licence, except where otherwise stated, but it also lists exceptions for third-party-owned information, contractual restrictions, information with demonstrable commercial value, legal controls and conservation/security concerns. An open-by-default policy is not a substitute for the exact item-level licence record.

### 126.2 Disposition

- Kew Science Data & Resources dataset metadata under CC BY: **CONDITIONAL / candidate**, with attribution, source/version and field-level provenance.
- Individual scientific datasets: **CONDITIONAL by record** only where the record's licence and underlying owner rights permit commercial reuse and model training. A CC BY portal metadata statement does not license contributed source data by itself.
- Images and multimedia: **CONDITIONAL by asset** under the asset's actual rights field and any third-party conditions; do not assume the default CC BY covers every image.
- General Kew.org editorial, educational and other website content: **EXCLUDE from commercial training absent a specific licence**, because the general terms reserve rights and require a licence for commercial use.
- Restricted, commercially valuable, third-party, conservation-sensitive or contract-controlled material: **HOLD / EXCLUDE** unless the rights holder and Kew's conditions clearly authorise the proposed use.

### 126.3 Suitability and controls

Kew's botanical data can be valuable domain knowledge, but taxonomy tables, occurrence records, herbarium data and specimen measurements are not automatically suitable plain-text training examples. Prefer only rights-cleared authored descriptions or documentation fields that contain coherent prose. Exclude sensitive collection locations and any fields that could increase conservation risk. Preserve scientific contributor provenance and do not imply Kew endorsement. Respect documented API limits.

## 127. Science Museum Group (SMG) collections and bulk datasets

### 127.1 Distinct rights for metadata, text and images

SMG's dataset documentation distinguishes three rights layers:
- title, made, maker and details fields: CC0;
- descriptions and other text content: CC BY 4.0, with attribution to “© The Board of Trustees of the Science Museum” and a link to the Collection website;
- each image: individually licensed, with the documentation listing CC BY-NC-SA 4.0, CC BY-NC-ND 4.0 and OGL v3.0 as possible licences and requiring a check of every image's own rights record.

A record may contain multiple images with different rights. The presence of one openly licensed image does not clear the remaining images. SMG expressly prohibits harvesting images from IIIF and Zoom endpoints and warns that aggressive crawling has led to rate limiting.

There is an important access-scope ambiguity: the bulk-export page describes its datasets as being made available for “academic or personal research use”, while separately identifying CC0 and CC BY 4.0 licences for particular metadata/text fields. The public page does not clearly reconcile that bulk-export access description with commercial LLM training and retention of trained model artefacts. This audit therefore does not treat the bulk-export route as cleared for commercial training without written clarification.

### 127.2 Disposition

- Exact title/made/maker/details fields under CC0: **CONDITIONAL / candidate**, subject to checking the exact field mapping and third-party material.
- Description and other text fields expressly under CC BY 4.0: **CONDITIONAL / candidate**, subject to attribution, provenance, third-party and historical-content screening; obtain clarification on the bulk-export page's academic/personal-research access description before using bulk exports for commercial model training.
- Images under CC BY-NC-SA or CC BY-NC-ND: **EXCLUDE** from the commercial-training candidate pool. Non-commercial restrictions are incompatible with the current commercial-training policy.
- Images under OGL v3.0: **CONDITIONAL by individual image**, subject to OGL exclusions, third-party rights and attribution.
- Images with unknown, untraceable, third-party, Crown or other rights not explicitly cleared for the intended use: **HOLD / EXCLUDE** pending item-level evidence.
- Bulk dataset acquisition for commercial LLM training: **HOLD** until SMG confirms in writing that the bulk-export access description does not limit the intended commercial training use and model artefacts.

### 127.3 Suitability, provenance and content-quality controls

The catalogue contains object, archive, document, person and company records. SMG itself warns that some historic descriptions and illustrations reflect offensive or outdated ideas and may preserve historic racist characterisations. Any future candidate pipeline therefore needs a documented content-quality and harm-screening policy, context preservation, and an exclusion/review route for demeaning historic descriptions. Do not silently reproduce or normalise harmful historical labels.

The export documentation also warns of duplicate/overlapping people and company records and recommends checking source identifiers when deduplicating. Preserve canonical record IDs, record-level source, field-level licence, source version/date, image rights separately, and any correction/context status. Do not infer that the 2025 export snapshot is current.

## 128. Consolidated decision

| Institution / material | Screening disposition | Main reason |
|---|---|---|
| NHM portal-wide dataset metadata | CONDITIONAL | CC0 applies to metadata; actual dataset contents use record-level licences. |
| NHM individual datasets | CONDITIONAL by record | Commercial training only where exact record licence covers the complete text and intended use. |
| NHM multimedia | CONDITIONAL by asset | Default CC BY is subject to individual asset and third-party rights. |
| Kew Science Data & Resources metadata | CONDITIONAL | CC BY metadata; individual dataset licence and contributor rights still govern underlying data. |
| Kew scientific datasets | CONDITIONAL by record | Contributed data retain their owner's terms; sensitive/restricted information requires separate review. |
| General Kew.org website content | EXCLUDE absent specific licence | General terms reserve rights and require a licence for commercial use. |
| SMG CC0 catalogue fields | CONDITIONAL | Exact field coverage and source provenance required. |
| SMG CC BY 4.0 descriptions/text | CONDITIONAL; bulk access HOLD | CC BY permits reuse subject to attribution, but bulk export is described as academic/personal research use and needs clarification for commercial training. |
| SMG NC-SA / NC-ND images | EXCLUDE | Non-commercial restrictions. |
| SMG OGL images | CONDITIONAL by image | Individual rights, third-party exclusions and attribution. |
| SMG unknown/third-party images | HOLD / EXCLUDE | No blanket image clearance. |

**No source in this audit is approved for acquisition or training.** No records were downloaded, no examples assigned to train/validation/development/final-held-out splits, and no benchmark or held-out protection policy was changed. No rights-holder clarification request was sent.

## Official sources reviewed

1. NHM, [Data Portal terms and conditions](https://data.nhm.ac.uk/en/terms-conditions) — dataset-record licence field, CC0 metadata, default CC BY multimedia, use conditions, attribution/non-endorsement, accuracy disclaimer and API traffic limits.
2. RBG Kew, [Kew.org terms of use](https://www.kew.org/terms-of-use) — general website copyright reservation and requirement for a licence for commercial use; separate terms for science data.
3. RBG Kew, [Kew Science Data & Resources terms of use](https://www.kew.org/science/collections-and-resources/data-and-digital/terms-of-use) — record-level licence, CC BY metadata, multimedia default, contributor rights, attribution and API limits.
4. RBG Kew, [Access to information policy](https://www.kew.org/about-us/reports-and-policies/access-to-information) — CC BY as standard publication licence and exceptions for third-party, contractual, commercially valuable, legal and conservation-sensitive information.
5. SMG, [Science Museum Group Datasets](https://coimages.sciencemuseumgroup.org.uk/datasets/index.html) — exact metadata/text/image rights distinctions, bulk-export access description, individual image licensing, endpoint restrictions, historical-content warning, duplicate records and export inventory.
6. SMG, [Collection website — About](https://collection.sciencemuseumgroup.org.uk/about) — collection access, data/image licensing policy and commercial image licensing route.

**Review date:** 2027-01-01. **Researcher status:** preliminary desk review only; no legal counsel review or rights-holder confirmation.
