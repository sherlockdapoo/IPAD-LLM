# UK art-gallery and visual-arts collection rights audit — 2027-01-01

**Scope:** preliminary rights and corpus-suitability screening for Tate, the National Gallery (London), the National Portrait Gallery (NPG), and Art UK. The focus is collection metadata, catalogue descriptions, curatorial text and research outputs as potential English-language text sources. Images and artwork files are considered only to distinguish their separate rights.

**Status:** documentation-only research. No collection export, API response, repository clone, catalogue record, image, research paper or other content was downloaded or processed. No permission request, licence acceptance, paid order or contract was made. This is conservative desk screening, not legal advice or a final legal determination.

## 129. Tate Collection metadata and Tate Research Repository

### 129.1 Collection metadata

Tate's public tategallery/collection repository describes metadata for approximately 70,000 artworks owned or jointly owned by Tate and the National Galleries of Scotland as part of ARTIST ROOMS, plus approximately 3,500 associated artists. Its README states that the metadata is released under the Creative Commons CC0 Public Domain Dedication. Images are not included in the dataset and are governed by separate Tate copyright/permissions arrangements.

Tate's usage guidelines ask users to retain CC0/source links where possible, acknowledge Tate, preserve links to rights information, identify modifications, avoid implying Tate endorsement and avoid misleading representations. Tate also warns that the metadata is dynamic and may change daily as research and corrections are incorporated. The data.gov.uk catalogue entry currently displays “No Licence Provided” in its catalogue licence field while reproducing the repository's CC0 description. This discrepancy reinforces the need to pin and retain the actual repository revision and its LICENSE file rather than rely solely on catalogue metadata.

### 129.2 Tate Research Repository

The Tate Research Repository help page says repository outputs are made available on terms agreed with authors/depositors. Users may use items only under the licence or other terms shown; individual files may have different licences, and both record-level and file-level notices should be checked. Where no licence is displayed, the default stated by the repository is copyright with all rights reserved. Public availability or ability to download a full-text copy for research does not itself create a commercial training permission.

### 129.3 Disposition

- Tate Collection metadata in the official repository, under the repository's CC0 dedication: **CONDITIONAL / high-priority metadata candidate**, after pinning a specific commit and LICENSE file, confirming the exact fields, preserving provenance and checking for embedded third-party/personal information.
- Tate collection images: **EXCLUDE from this text-corpus track**; images are not included in the metadata dataset and have separate rights/permission arrangements.
- Tate Research Repository outputs: **CONDITIONAL only per item and file** where an explicit compatible licence is displayed; **HOLD / EXCLUDE** where no licence appears or terms are all-rights-reserved, embargoed or publisher-restricted.
- Tate website editorial text, stories and archive material: **HOLD / EXCLUDE absent a specific compatible licence**. The archive scan-and-send service is described as non-commercial research/private study, with onward publication or wider dissemination requiring express copyright clearance; this is not a commercial LLM-training grant.

### 129.4 Suitability and acquisition gates

The CC0 collection metadata is primarily structured facts and descriptive catalogue fields. It may support entity grounding, artist/work names, dates, medium, collection identifiers and carefully selected short descriptions, but should not be treated as a large conversational corpus. Retain the repository commit SHA, LICENSE file hash, source record IDs, extraction timestamp and all source links. Because Tate says records change frequently, define a reproducible snapshot and diff policy. Do not include image URLs as if they were licensed image payloads.

## 130. National Gallery (London)

### 130.1 Explicit field-level licence scheme

The National Gallery's collection-data licence page gives a clear three-part scheme:
- structured data, excluding narrative text: CC0;
- descriptions, notes and all other narrative text: CC BY 4.0;
- images: CC BY-NC-ND 4.0.

The Gallery says the collection data may be reused without seeking permission or notifying it, while welcoming contact from users. This is a useful separation between factual metadata, prose and images. CC BY 4.0 permits commercial reuse and adaptation subject to its attribution and other licence conditions; the NC-ND image licence is not compatible with this project's commercial-training candidate policy.

### 130.2 Disposition

- Structured collection data explicitly covered by CC0: **CONDITIONAL / candidate**, subject to exact field mapping, provenance and personal-data review.
- Descriptions, notes and other narrative text explicitly covered by CC BY 4.0: **CONDITIONAL / high-priority English prose candidate**, subject to attribution, source/version capture, third-party-content checks and field-level validation.
- Images under CC BY-NC-ND 4.0: **EXCLUDE** from commercial training and from the text-only corpus.
- General National Gallery website pages, publications, audio/video, learning resources and embedded third-party material: **HOLD / CONDITIONAL by item**; do not automatically extend the collection-data licence scheme to every site page or publication.

### 130.3 Suitability and controls

Collection descriptions and curatorial notes may provide concise explanatory prose but are not necessarily conversational or instructional examples. Keep text fields separate from image records and structured facts. Retain the precise licence notice, record identifier, artist/work attribution, source URL, retrieval date and snapshot/version. Exclude third-party quotations, captions or embedded content unless separately cleared.

## 131. National Portrait Gallery (NPG)

### 131.1 Explicit TDM and AI permission requirement

NPG's copyright and re-use page states that website content may be accessed, downloaded or printed for non-commercial research and private study, and that other uses require separate permission. It provides commercial and non-commercial image licensing routes, and directs users to contact the Gallery to license text.

Crucially, NPG explicitly states that uses of its content for text and data mining and/or AI purposes require contact and permission, and that permission must be sought for all uses. It also warns that the website contains third-party content for which the relevant rights holders must separately be approached. The Gallery notes that some images are orphan works and that rights/attribution may change as its research is updated.

The NPG non-commercial image licence is even more specific: it limits images to a one-time specified use and expressly prohibits text and data mining and AI purposes. A free non-commercial image licence is therefore not a route to model training.

### 131.2 Disposition

- NPG collection text, catalogue descriptions, editorial pages and research content: **HOLD / EXCLUDE from acquisition and training absent prior written permission explicitly covering commercial LLM training, the intended copying/processing, retention and model artefacts**.
- NPG images under commercial licensing: **HOLD**; a commercial reproduction licence does not itself grant TDM/AI-training permission. Seek a distinct written grant if ever considered.
- NPG non-commercial/Creative Commons image licences: **EXCLUDE** from commercial training; the non-commercial licence expressly prohibits TDM/AI use.
- Third-party and orphan-work material: **EXCLUDE absent direct rights-holder clearance**. NPG's own permission cannot be assumed to clear other owners' rights.

### 131.3 Suitability and controls

Although the collection and biographies may contain useful English prose, the explicit permission requirement is a hard acquisition gate. Do not download, crawl or bulk-extract NPG content while permission is unresolved. Any future written permission must define the precise content, commercial training purpose, permitted transformations, storage/retention, checkpoints/weights, derivative outputs and onward distribution. Preserve the separate third-party clearance requirements.

## 132. Art UK

### 132.1 Rights evidence and unresolved scope

The Art UK Shop copyright notice says Art UK works with museums, galleries and public collections to respect rights in images and accompanying information, and that shop images are made available for print-on-demand with authorisation from relevant artwork rights holders/collections. The Shop terms state that shop content is protected, that commercial use requires a licence unless an applicable Creative Commons licence permits it, and that artwork-level CC notices are shown on the relevant page.

However, these are Shop-domain terms and do not establish the rights in the main Art UK collection website, its catalogue descriptions, image records or any bulk/API dataset. The Shop's own terms distinguish its site from the separate artuk.org website. The canonical main-site rights policy and field-level licence evidence were not established in this review.

### 132.2 Disposition

- Main Art UK collection metadata and catalogue descriptions: **HOLD** until the canonical artuk.org copyright notice, collection-data terms and any record-level licences are verified.
- Art UK images: **HOLD / EXCLUDE** pending direct evidence of the rights for each image and underlying artwork; rights may belong to Art UK, partner collections or artwork copyright holders.
- Art UK Shop content and print-on-demand image files: **EXCLUDE from this training candidate pool absent specific written permission**; Shop terms reserve rights and require a licence for commercial use unless a relevant CC licence is displayed.
- Third-party collection content: **EXCLUDE unless the underlying owner has granted a compatible licence**.

### 132.3 Suitability and controls

Do not infer reuse permission from public display, a print-on-demand arrangement, a shop copyright notice or a partner institution's participation. A future review must obtain the main site's exact current terms, a representative sample of record-level rights notices and a clear explanation of any API/bulk-export licence scope before classifying text or metadata as a candidate.

## 133. Consolidated decision

| Institution / material | Screening disposition | Main reason |
|---|---|---|
| Tate official Collection metadata | CONDITIONAL | CC0 repository licence; pin exact commit/LICENCE and preserve dynamic-source provenance. |
| Tate Research Repository files | CONDITIONAL by item/file; otherwise HOLD | Depositor/file-level licences govern; unlicensed files are all rights reserved. |
| Tate images and general website/archive text | HOLD / EXCLUDE absent specific grant | Separate image rights; archive scan service is non-commercial and onward use needs clearance. |
| National Gallery structured data | CONDITIONAL | Explicit CC0 field-level licence. |
| National Gallery narrative descriptions/notes | CONDITIONAL | Explicit CC BY 4.0 field-level licence and attribution required. |
| National Gallery images | EXCLUDE | CC BY-NC-ND 4.0. |
| NPG collection text and research content | HOLD / EXCLUDE pending express written permission | NPG explicitly requires permission for TDM/AI purposes and all uses. |
| NPG non-commercial images | EXCLUDE | NPG licence expressly prohibits TDM/AI use and is non-commercial. |
| Art UK main collection website | HOLD | Canonical main-site rights policy and field-level licence scope not established. |
| Art UK Shop and third-party images | HOLD / EXCLUDE | Shop rights are separate; commercial use requires a licence unless an applicable CC notice permits it. |

**No source in this audit is approved for acquisition or training.** Tate's CC0 metadata and the National Gallery's CC0/CC BY collection fields are conditional candidates, not approved datasets. No content was downloaded, no examples assigned to train/validation/development/final-held-out splits, and no benchmark protection policy changed. No permission request or paid licensing action was made.

## Official sources reviewed

1. Tate, [Collection metadata repository](https://github.com/tategallery/collection) — CC0 licence statement, no images in dataset, usage guidance, dynamic metadata and attribution/non-endorsement recommendations.
2. Tate, [Research Repository help](https://tate.iro.bl.uk/info/help) — depositor-agreed terms, record/file-level licence checks and all-rights-reserved default where no licence is shown.
3. Tate, [Archive FAQs](https://archive.tate.org.uk/FAQs.aspx) — scan-and-send service restricted to non-commercial research/private study and onward use requiring express clearance.
4. National Gallery, [Collection data licences](https://www.nationalgallery.org.uk/documentation/ngacuk/licences) — CC0 structured fields, CC BY 4.0 narrative text and CC BY-NC-ND 4.0 images.
5. National Portrait Gallery, [Copyright and re-use](https://www.npg.org.uk/business/images) — non-commercial website access, commercial image/text licensing, explicit TDM/AI permission requirement and third-party rights.
6. National Portrait Gallery, [Non-commercial image licence](https://www.npg.org.uk/collections/search/use-this-image/academic-licence-details.php) — one-time non-commercial scope and explicit prohibition on TDM/AI use.
7. Art UK, [Shop copyright notice](https://shop.artuk.org/copyright-notice) and [Shop terms of use](https://shop.artuk.org/terms-use) — Shop-domain copyright and licensing rules; not treated as the main Art UK collection site's rights policy.

**Review date:** 2027-01-01. **Researcher status:** preliminary desk review only; no legal counsel review or rights-holder confirmation.
