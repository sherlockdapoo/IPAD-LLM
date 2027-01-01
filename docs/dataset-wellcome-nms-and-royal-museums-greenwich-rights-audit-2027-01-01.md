# UK museum, library and maritime collection text rights audit — 2027-01-01

**Scope:** preliminary rights and corpus-suitability screening for Wellcome Collection, National Museums Scotland and Royal Museums Greenwich. This audit separates catalogue metadata, digitised collection items, institutional editorial text, research/e-resource holdings, images and API access.

**Status:** documentation-only desk research. No catalogue record, API response, digitised item, book, article, image, export or other collection content was downloaded, copied, sampled or processed. No API terms were accepted, account/key requested, permission sought, contract entered or fee paid. This is preliminary screening, not legal advice or final rights clearance.

## 142. Wellcome Collection

### 142.1 Mixed item-level rights and open APIs

Wellcome Collection states that digitised collection materials are made available under a variety of Creative Commons and Public Domain licences depending on the individual material. It provides catalogue data and digitised items through open APIs. Its website also explains that copyright status varies across the collection; some material remains in copyright, and the institution sometimes uses a risk-managed approach where the rights position is less clear. The collection's rights-clearance policy describes reasonable efforts to identify rights holders, but acknowledges that some historic rights holders cannot be identified or traced.

Wellcome says it applies permissive Creative Commons licences to collection information it creates wherever possible and does not seek to create new copyright in its digitisation of previously out-of-copyright works. This is not a universal CC BY/CC0 grant for every record, scan or text. Individual items can have Public Domain, CC BY, CC BY-NC or other terms. Subscription e-resources are governed by provider licences and Wellcome's electronic-resource guidance limits their use to non-commercial research or private study. Catalogue/API availability does not transfer rights in linked subscription content or the underlying digitised work.

Wellcome also identifies privacy and sensitivity controls, including redaction of names or ages in some records and further action where required. Its collections include material that may contain personal or sensitive information; copyright clearance alone does not resolve privacy, dignity, consent, cultural-sensitivity or takedown concerns.

### 142.2 Disposition

- Exact collection text or digitised material explicitly marked Public Domain/CC0: **CONDITIONAL / candidate**, subject to verifying the item-level notice, source-work status, third-party rights, privacy/sensitivity and exact version.
- Exact Wellcome-authored catalogue information or text explicitly released under CC BY 4.0: **CONDITIONAL**, subject to attribution, modification notices, field-level scope and third-party exclusions.
- Items under CC BY-NC or other non-commercial terms: **EXCLUDE under the current commercial-training-compatible policy** absent a separate compatible grant.
- Items with unclear rights, orphan/unknown rights holders, third-party ownership, takedown concerns or unresolved sensitive/personal information: **HOLD / EXCLUDE** until resolved.
- Subscription databases, e-journals, e-books and other provider-licensed resources: **EXCLUDE from acquisition through library access**; the stated non-commercial research/private-study permission is not commercial model-training permission.
- General website prose, API metadata and catalogue fields: **CONDITIONAL / HOLD by exact field and notice**; do not assume the rights status of a linked digitised object automatically applies to its catalogue description or vice versa.

### 142.3 Acquisition gates and suitability

For any later candidate, preserve item URI/identifier, creator, source-work publication and copyright status where known, exact licence notice, file-level rights, retrieval timestamp, API/schema version, modification history and takedown status. Apply privacy and sensitivity review before any use, even where copyright is marked Public Domain or CC0. Wellcome's collection is potentially useful for historical and scholarly prose, but it is not a uniform corpus and its e-resource subscriptions are not a training-data route.

## 143. National Museums Scotland (NMS)

### 143.1 Public access versus commercial reuse

NMS's Collections Information and Access Policy says its online Search our Collections service provides free access where no intellectual-property or other restrictions apply. It also states that arrangements to use collection information for commercial purposes can be made through National Museums Scotland Enterprises. Its Statement of Public Task says NMS permits commercial or non-commercial reuse of certain information created for its Public Task, and directs reuse enquiries to its information and knowledge contact.

The website terms state that images and other website content are copyright National Museums Scotland unless otherwise indicated; third-party-owned content is identified where possible. The policy also commits NMS to protecting sensitive or confidential collection information under applicable data-protection and information law. These statements establish that some information may be reusable, but do not identify a blanket open licence for the entire catalogue, all collection descriptions or every item. The public-task reuse route is a contact/request process, not itself an automatic licence grant.

### 143.2 Disposition

- Specific NMS-created Public Task information for which NMS provides an explicit compatible reuse licence or written grant: **CONDITIONAL**, subject to the exact grant, attribution, record/field scope, third-party exclusions and privacy review.
- Collection records and descriptive text with no clear licence or reuse grant: **HOLD** pending written confirmation of commercial AI/LLM training rights.
- Website text, images and other content covered by the general copyright notice: **EXCLUDE from commercial training absent a compatible licence or written permission**.
- Third-party-owned, confidential, sensitive or restricted collection information: **HOLD / EXCLUDE** until rights-holder and privacy requirements are resolved.
- Public access through Search our Collections: **not a training licence**; do not infer commercial reuse from free online viewing.

### 143.3 Acquisition gates and suitability

A future review must identify the exact records/fields created by NMS, distinguish Public Task information from third-party or contributed material, and obtain the applicable licence or written commercial grant before acquisition. Retain record identifiers, source URLs, creator/department, version date, licence evidence and any restrictions. Collection descriptions may provide useful factual and explanatory text, but catalogue access alone is insufficient evidence of reuse rights.

## 144. Royal Museums Greenwich (RMG)

### 144.1 Non-commercial collection and API terms

The reviewed RMG terms state that, where the National Maritime Museum has the right to do so and where indicated, collection records and images are made available for non-commercial reuse under CC BY-NC-ND. The terms identify private study, non-commercial research and student theses as permitted purposes, and state that the collection images are for non-commercial use. The API is intended to make collection records and images available for public sharing; the terms impose rate guidance and say that API access/use is subject to the terms, which may be updated.

The terms also distinguish items carrying more restrictive licences and direct users to the item/API documentation to exclude those assets. The NC condition is incompatible with the project's current commercial-training-compatible source policy; the ND condition also restricts adaptation of licensed material. No inference should be made that a general API endpoint, record display or availability of a text field removes those conditions.

### 144.2 Disposition

- Collection records and images expressly marked CC BY-NC-ND: **EXCLUDE under the current commercial-training-compatible policy**; non-commercial and no-derivatives conditions are not suitable for this project.
- Items with more restrictive item-level terms: **EXCLUDE** unless the relevant rights holder grants a compatible licence.
- RMG website editorial text and other content not expressly covered by an applicable item licence: **HOLD / EXCLUDE absent a compatible item-specific grant**.
- API access: **HOLD pending explicit review and approval of the current API terms**; API availability is not a commercial training licence, and use of the API is subject to acceptance of its terms.
- Third-party, lender-owned, donor-restricted or otherwise rights-limited material: **EXCLUDE absent direct rights-holder clearance**.

### 144.3 Acquisition gates and suitability

Do not call the API or download records until the current terms have been reviewed and expressly approved. A future rights review would need to distinguish collection-record prose from images, identify each item's rights notice and underlying owner, and establish an express commercial training grant. Even if a text field appears reusable for non-commercial study, it is not thereby eligible for commercial model training.

## 145. Consolidated decision

| Institution / material | Screening disposition | Main reason |
|---|---|---|
| Wellcome Public Domain/CC0 items and CC BY-authored text | CONDITIONAL by item/field | Mixed licences and uncertain historic rights; verify source-work rights, privacy/sensitivity and takedown status. |
| Wellcome CC BY-NC items and subscription e-resources | EXCLUDE | Non-commercial terms; subscription access limited to non-commercial research/private study. |
| Wellcome catalogue/API data | CONDITIONAL / HOLD by field | Open API does not clear linked item rights or all metadata fields. |
| NMS Public Task information with explicit compatible grant | CONDITIONAL | Certain Public Task information may be commercially reusable, but exact licence/grant and record scope must be established. |
| NMS collection text without a clear reuse grant | HOLD | Free online access is not a blanket commercial training licence. |
| NMS website content and third-party material | EXCLUDE / HOLD absent permission | Copyright notice and separate third-party rights apply. |
| RMG collection records/images marked CC BY-NC-ND | EXCLUDE | Non-commercial and no-derivatives conditions conflict with current project policy. |
| RMG API and other unclassified website text | HOLD / EXCLUDE pending terms and rights | API access is governed by terms; item-level rights and third-party restrictions remain. |

**No source in this audit is approved for acquisition or training.** Wellcome's item-level Public Domain/CC0 and CC BY material and specific NMS Public Task information are conditional leads, not approved datasets. Wellcome non-commercial items/subscriptions and RMG's CC BY-NC-ND collection content are excluded under the current policy. No content was downloaded or processed, and no examples were assigned to any split.

## Official sources reviewed

1. Wellcome Collection, [Accessing our collections](https://wellcomecollection.org/collections/accessing-our-collections) — mixed item-level Creative Commons/Public Domain terms and open APIs.
2. Wellcome, [Privacy and terms](https://wellcome.org/about-us/our-people/governance/privacy-and-terms) — variable copyright status, risk-managed publication, redactions and privacy/takedown context.
3. Wellcome Collection, [Use of electronic resources](https://wellcomecollection.org/use-of-electronic-resources) — provider-licensed e-resources and non-commercial research/private-study limits.
4. Wellcome Collection, [Copyright clearance and takedown guidelines](https://wellcomecollection.org/copyright-clearance-and-takedown-guidelines-for-digitised-content) — reasonable-efforts rights clearance and unresolved historic rights holders.
5. National Museums Scotland, [Collections Information and Access Policy](https://files.nms.ac.uk/production/Documents/Policies-strategies-reports/Collections-Information-Access-Policy.pdf) — online collection access, commercial reuse arrangements and sensitive information safeguards.
6. National Museums Scotland, [Statement of Public Task](https://www.nms.ac.uk/about-us/policies-and-reports/statement-of-public-task) — commercial/non-commercial reuse of certain Public Task information and enquiry route.
7. National Museums Scotland, [Website terms of use](https://www.nms.ac.uk/website-terms-of-use) — website copyright and third-party content.
8. Royal Museums Greenwich, [Terms and Conditions](https://www.rmg.co.uk/policies/terms-conditions) — non-commercial uses, CC BY-NC-ND collection records/images, API terms and rate guidance. The reviewed copy was surfaced through an archived UK Government Web Archive mirror; confirm the current live terms before any later access.

**Review date:** 2027-01-01. **Researcher status:** preliminary desk review only; no legal counsel review or rights-holder confirmation.
