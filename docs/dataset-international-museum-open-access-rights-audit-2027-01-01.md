# International museum open-access collection rights audit — 2027-01-01

**Scope:** preliminary rights and corpus-suitability screening for Smithsonian Open Access (United States), The Metropolitan Museum of Art (United States), and Rijksmuseum Data Services (Netherlands). This audit focuses on collection metadata and textual descriptions, while recording image rights separately.

**Status:** documentation-only research. No API response, collection record, CSV, JSON export, image, research file or repository clone was downloaded or processed. No API key was requested, no account created, no permission request submitted, no licence accepted and no fee paid. This is conservative desk screening, not legal advice or a final legal determination.

## 134. Smithsonian Open Access

### 134.1 CC0 scope and exclusions

The Smithsonian's Open Access FAQ states that assets explicitly designated CC0 may be used, transformed and shared for any purpose, including commercial use, without fee or permission from the Smithsonian. The programme can cover text, still images, sound recordings, research datasets, 3D models and collection data. Smithsonian says CC0 applies only to the copyright rights it can waive; third-party rights such as privacy, publicity and trademark may still apply.

The programme excludes or restricts items where rights are unclear or held by others, contractual restrictions apply, the item is culturally sensitive, the Smithsonian does not fully own it, or the content is a product sold/licensed for a fee. Assets marked “usage conditions apply” are limited to personal, educational and other non-commercial uses unless prior written commercial permission is obtained. Smithsonian's Terms of Use also reserve all rights not expressly granted for non-CC0 content.

The FAQ documents collection access through the public API, GitHub repository, Figshare and other routes. The GitHub collection data are refreshed weekly. Smithsonian recommends checking the CC0 icon and item metadata; “no known copyright restriction” is not equivalent to an express CC0 designation.

### 134.2 Disposition

- Individual Smithsonian assets explicitly designated CC0: **CONDITIONAL / high-priority candidate**, subject to record-level CC0 confirmation, third-party rights, privacy/publicity, trademark and cultural-sensitivity checks.
- Collection metadata associated with CC0 assets: **CONDITIONAL**, verifying each field and whether the specific object has only partial metadata available under CC0.
- Assets marked “usage conditions apply”, non-CC0, or no known copyright restriction without a clear CC0 grant: **EXCLUDE from commercial training absent prior written permission**.
- Culturally sensitive, donor/lender-restricted, third-party-owned, privacy/publicity-sensitive, trademarked or fee-licensed materials: **HOLD / EXCLUDE** until resolved by the relevant rights holder and responsible Smithsonian unit.
- Smithsonian name, museum names, logos and trademarks: **EXCLUDE from model branding or endorsement claims**; CC0 assets do not grant trademark rights.

### 134.3 Suitability and controls

Smithsonian collections span many museums, research centres, archives, libraries and a zoo. A portal-level label must not be applied to every unit's records. Keep the CC0 flag and rights metadata at item level, and record unit, accession number, source URL, dataset/API revision, retrieval date, exact fields and checksum. Use a reproducible snapshot because the GitHub collection repository is refreshed weekly. Exclude sensitive cultural and personal material even where copyright is marked CC0 unless its wider legal and ethical use has been separately reviewed.

## 135. The Metropolitan Museum of Art (The Met)

### 135.1 Open Access and collection data

The Met's Open Access programme makes images of public-domain artworks carrying its Open Access designation available under CC0 for any purpose, including commercial use. Its official policy also makes basic data about all accessioned collection works available under CC0, including records for works that may have other restrictions; the data export does not include digital images. The Met provides collection data through a weekly updated CSV and a public API.

The Met's image/data FAQ distinguishes CC0 from other rights: CC0 does not extinguish third-party trademark, privacy or publicity rights. Images are not designated Open Access where copyright is active or unclear, privacy/publicity issues exist, the Museum does not fully own the work, or contractual restrictions from artists, donors or lenders prevent release. Non-Open-Access content is governed by separate restrictions and is not a commercial-training candidate absent permission. The Met also provides a CC0 keyword/tag dataset.

### 135.2 Disposition

- Basic collection data explicitly released under CC0: **CONDITIONAL / high-priority metadata candidate**, with exact field mapping, provenance, source revision and third-party/privacy review.
- Subject keyword/tag dataset explicitly CC0: **CONDITIONAL candidate**, preserving the exact published version and field semantics.
- Images with the Met Open Access icon and CC0 designation: **CONDITIONAL**, but outside the text-only corpus; retain object-level rights evidence and screen for non-copyright rights and cultural sensitivity.
- Images or content without the Open Access designation, or with copyright/contractual/privacy restrictions: **EXCLUDE from commercial training absent prior compatible written permission**.
- Extended narrative catalogue text, editorial articles, educational materials, video/audio and other website content: **HOLD / CONDITIONAL by exact field or item**. Do not assume the basic-data CC0 grant extends to every prose field or publication.

### 135.3 Suitability and controls

The Met's basic data are primarily factual fields such as title, artist, date, medium and dimensions. These can support entity grounding and concise knowledge, but they are not a substitute for conversational or explanatory prose. Keep data and images separate, retain object IDs and rights flags, and pin each weekly CSV/API snapshot. Do not ingest non-OA assets simply because the associated basic metadata is CC0.

## 136. Rijksmuseum Data Services

### 136.1 Information and Data Policy

Rijksmuseum's Information and Data Policy says much of the information and data on its collection website and open-data services can be reused freely, including commercially, without permission. It distinguishes material carrying a Public Domain/CC0 notice from material under CC BY 4.0, which requires acknowledgement of Rijksmuseum as the source. The policy also states that some information and data are not freely available, including photographs of objects still under copyright; the rights holder is identified in the copyright notice.

The policy expressly includes protection of sensitive and confidential information, such as personal data, and says restrictions can apply because of privacy regulation or agreements with other parties. Rijksmuseum asks users to credit the Museum and, where possible, its staff even where attribution is not legally required.

### 136.2 Disposition

- Exact collection information/data marked Public Domain or CC0: **CONDITIONAL / candidate**, subject to record-level rights notice, privacy/sensitivity, third-party and source-owner review.
- Exact information/data marked CC BY 4.0: **CONDITIONAL / candidate**, subject to attribution, record ID, source URL, version and modification tracking.
- Photographs or other materials marked as still under copyright or identifying another rights holder: **EXCLUDE from commercial training absent permission from the relevant rights holder**.
- Material subject to privacy, confidentiality, contractual or third-party restrictions: **HOLD / EXCLUDE** until resolved.
- General Rijksmuseum website pages, editorial publications, audio/video or other content not clearly covered by the collection-data policy: **HOLD / CONDITIONAL by item**; do not extend collection-data licences to all website content.

### 136.3 Suitability and controls

The policy covers varied collection information, not a homogeneous prose corpus. Future candidates should be restricted to explicit text fields with compatible record-level notices. Preserve the exact rights label, author/contributor, source record, retrieval date, modifications and attribution. Avoid sensitive personal data and material restricted by agreements with lenders or other partners. Keep CC0, CC BY and restricted material in separate manifest classes.

## 137. Consolidated decision

| Institution / material | Screening disposition | Main reason |
|---|---|---|
| Smithsonian assets explicitly designated CC0 | CONDITIONAL | Broad commercial reuse allowed, but third-party, privacy, publicity, trademark and cultural-sensitivity restrictions remain. |
| Smithsonian non-CC0 / usage-conditions assets | EXCLUDE absent written permission | Terms limit use to non-commercial purposes unless commercial permission is obtained. |
| Met basic collection data and CC0 tags | CONDITIONAL | Explicit CC0 release; exact fields, provenance and snapshot must be preserved. |
| Met OA images with CC0 icon | CONDITIONAL, outside text corpus | CC0 image release, subject to third-party and other legal rights. |
| Met non-OA images and other restricted content | EXCLUDE absent permission | Copyright, privacy, publicity or contractual restrictions. |
| Rijksmuseum Public Domain/CC0 collection data | CONDITIONAL | Commercial reuse allowed for exact marked material; sensitive/confidential data remain excluded. |
| Rijksmuseum CC BY 4.0 data | CONDITIONAL | Commercial reuse subject to attribution and record-level rights. |
| Rijksmuseum still-copyrighted photos and restricted content | EXCLUDE / HOLD | Rights-holder, privacy, confidentiality or contractual restrictions. |

**No source in this audit is approved for acquisition or training.** The explicit CC0/CC BY classes are conditional candidates pending record-level validation, provenance, privacy and quality controls. No examples were assigned to train, validation, development or final held-out splits. No benchmark policy changed.

## Official sources reviewed

1. Smithsonian, [Open Access FAQ](https://www.si.edu/openaccess/faq) — CC0 programme scope, commercial use, excluded assets, third-party rights, non-CC0 restrictions, item identification, data/API routes and weekly refresh.
2. Smithsonian, [Terms of Use](https://www.si.edu/termsofuse) — CC0 versus usage-conditions content, third-party rights and commercial-use permission requirements.
3. Smithsonian, [Open Access Developer Tools](https://www.si.edu/openaccess/devtools) — official API and GitHub collection-data access descriptions.
4. The Metropolitan Museum of Art, [Open Access](https://www.metmuseum.org/hubs/open-access) — CC0 programme scope, collection-data and API/CSV routes, Open Access images and scale.
5. The Met, [Frequently Asked Questions: Image and Data Resources](https://www.metmuseum.org/policies/frequently-asked-questions-image-and-data-resources) — CC0 scope, third-party rights, OA image designation, restrictions, keyword dataset and citation guidance.
6. Rijksmuseum, [Introduction Information and Data Policy](https://acc.data.rijksmuseum.nl/policy) — commercial reuse, CC0/Public Domain and CC BY 4.0 distinctions, restricted photographs, privacy/confidentiality and attribution.

**Review date:** 2027-01-01. **Researcher status:** preliminary desk review only; no legal counsel review or rights-holder confirmation.
