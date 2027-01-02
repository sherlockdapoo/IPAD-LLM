# OER Commons — rights and corpus-suitability audit

**Audit date:** 2027-01-02  
**Source-register ID:** 424  
**Rights-triage ID:** 406  
**Scope:** Official OER Commons Help Center, Collection Policy and AI-use guidance only. No resource search, download or sampling was performed.

## Executive disposition

**HIGH-PRIORITY CONDITIONAL discovery index, not a blanket corpus licence.** OER Commons is a curated digital library whose resources carry individual usage-rights labels and specific licence/terms. Its collection policy permits resources with open licences or express permissions for educational reuse, but educational-use permission is not automatically a commercial AI-training grant. The candidate pool must therefore be screened at the exact resource and component level.

## Official evidence reviewed

1. **Usage Rights for Materials on OER Commons** (modified 20 November 2026). The Help Center says each resource has a condition-of-use/copyright label and a specific licence or terms. It groups public-domain, CC BY and CC0 as “No Strings Attached”; CC BY-SA, CC BY-NC-SA, CC BY-NC and GFDL as “Remix and Share”; and CC BY-ND / CC BY-NC-ND as “Share Only”. It warns that untagged or “Read the Fine Print” resources require review of the actual resource and its terms.  
   https://help.oercommons.org/support/solutions/articles/42000120234-usage-rights
2. **What Is OER?** (modified 20 November 2026). The Help Center distinguishes free-to-view from open licensing, says a resource must be clearly tagged/marked as public domain or openly licensed, and notes that ND materials are not considered OER by its definition.  
   https://help.oercommons.org/support/solutions/articles/42000120235-what-is-oer-
3. **OER Commons Collection Policy** (modified 24 July 2026). OER Commons is operated as a digital library by the Institute for the Study of Knowledge Management in Education (ISKME). Resources are selected against educational-use, openness and quality criteria. The policy allows public-domain, CC or other open licences and expressly permitted educational reuse; requires free access with minimal barriers and attribution to source works; and describes staff librarian review of submissions and metadata. The collection is dynamic and items may be removed or become unavailable.  
   https://help.oercommons.org/support/solutions/articles/42000107074-oer-commons-collection-policy
4. **Guidance on AI Use for OER Creation** (effective 1 August 2026). OER Commons expects submitters to disclose AI use, avoid wholesale AI-generated submissions lacking meaningful/verifiable human attribution, and thoroughly review AI-created content. This guidance concerns the creation and curation of resources submitted to OER Commons; it is not a licence authorising third parties to train models on those resources.  
   https://help.oercommons.org/support/solutions/articles/42000118367

## Rights analysis

- **Public-domain / CC0 items:** Strongest candidates, subject to verifying that the label covers the exact text and all embedded components. Preserve the legal basis and attribution/provenance where available.
- **CC BY items:** Strong candidates where the exact item-level notice identifies the licensor and the licence version; retain title, author, source, licence, licence URL, modification statement and version/date.
- **CC BY-SA and GFDL:** HOLD for compatibility review. The OER Commons help page describes CC BY-SA as permitting commercial reuse subject to ShareAlike, but the project's conservative source policy requires separate review of downstream model/checkpoint distribution and attribution obligations.
- **NC licences:** EXCLUDE under the current commercial-training-compatible policy.
- **ND licences:** EXCLUDE under the conservative policy because adaptation/derivative-use permissions are not granted; OER Commons itself does not classify ND materials as OER.
- **“Read the Fine Print” / custom educational permissions / untagged resources:** HOLD. The platform explicitly says a free resource may not be open, and specific terms may permit only educational use or impose other restrictions. Educational permission alone does not establish commercial model-training or checkpoint-distribution rights.
- **Composite resources and embedded material:** A resource-level label is an initial signal, not proof that every image, chart, video, quotation, dataset, code sample or linked work is covered. Inspect the original work and all embedded third-party components. Exclude or separate uncleared components.
- **Metadata and platform content:** The reviewed pages do not establish a blanket CC0 or other reuse licence for OER Commons catalogue metadata, platform UI, descriptions or help content. Do not harvest metadata as a training corpus or infer its licence from the resource licence; metadata reuse requires separate terms/rights review.
- **Quality and provenance:** The Collection Policy evaluates factuality, honesty, timeliness, authority, inclusivity, accessibility, design quality and portability. Librarians review user-submitted resources and may amend metadata. These are useful quality controls, not a guarantee that every resource is peer-reviewed, accurate, current or suitable for model training.
- **AI provenance:** Since 1 August 2026, submitters are expected to disclose AI assistance, provide verifiable human attribution and review generated content. Preserve any AI-use disclosure and human author/editor attribution. Absence of disclosure should be recorded as unknown, not proof that a resource is wholly human-authored.
- **Collection changes:** OER Commons may deaccession resources when they become unavailable, obsolete or no longer meet policy. Any future acquisition must pin the exact item version, source file, retrieval date and checksum; do not rely on a live catalogue record alone.
- **Privacy:** Exclude learner submissions, account/profile data, grades, forum content and other personal information. The reviewed collection policy does not grant a basis to use personal or learner-generated content for training.

## Candidate handling rules

1. Use OER Commons as a discovery/indexing layer only; do not treat platform membership as a rights grant.
2. For each candidate, capture the exact resource ID/URL, title, author/owner, publisher, version/date, file URL, item-level label, verbatim licence/terms, licence version/URL, attribution, AI-use disclosure, third-party components, and current availability.
3. Include only exact CC0/public-domain or CC BY items with compatible item-level terms and cleared components. Hold ShareAlike/GFDL for compatibility review; exclude NC/ND; hold custom educational permissions and all ambiguous labels.
4. Do not infer rights in the resource from catalogue metadata, or rights in metadata from the resource's licence.
5. Preserve quality, provenance and deaccession history. Separate assessment material and protect all validation/test material from training.
6. No bulk harvest, crawl, download or sample is authorised by this audit.

## Final disposition

| Material class | Disposition | Reason |
|---|---|---|
| Exact item-level CC0/public-domain resources | CONDITIONAL | Verify exact text/component scope and provenance |
| Exact item-level CC BY resources | HIGH-PRIORITY CONDITIONAL | Commercial reuse possible with attribution, subject to exact notice and third-party review |
| CC BY-SA / GFDL | HOLD | ShareAlike and downstream model/checkpoint compatibility review |
| NC licences | EXCLUDE | Non-commercial restriction |
| ND licences | EXCLUDE | No adaptation permission; not OER under OER Commons guidance |
| “Read the Fine Print”, custom educational permission, untagged items | HOLD | Educational permission does not establish commercial AI-training rights |
| Catalogue metadata / platform content | HOLD | No blanket metadata/platform licence established by reviewed sources |
| Learner/account-linked content | EXCLUDE | Privacy and provenance basis not established |

## Acquisition and processing status

No OER Commons search, resource-page query, metadata harvest, API request, download, sample, account creation, contact, permission request, licence acceptance, acquisition, processing, tokenisation, source approval or split assignment occurred. No source has been approved for training.

No model, tokenizer, training, evaluation, application, infrastructure or paid-service changes were made. Documentation-only research; no local tests run.

## Sources
- https://help.oercommons.org/support/solutions/articles/42000120234-usage-rights
- https://help.oercommons.org/support/solutions/articles/42000120235-what-is-oer-
- https://help.oercommons.org/support/solutions/articles/42000107074-oer-commons-collection-policy
- https://help.oercommons.org/support/solutions/articles/42000118367
