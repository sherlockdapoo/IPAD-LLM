# Internet Archive and Open Library — rights and corpus-suitability audit

**Audit date:** 2027-01-02  
**Source-register ID:** 425  
**Rights-triage ID:** 407  
**Scope:** Official Internet Archive rights guidance, Open Library borrowing documentation and the Internet Archive Terms of Use landing page. No catalogue search, item retrieval, download, borrowing or sampling was performed.

## Executive disposition

**HOLD as a general text-corpus source; CONDITIONAL only for individually identified public-domain or explicitly compatible openly licensed works whose rights and access conditions are independently verified.** Internet Archive is a hosting and preservation platform, not a blanket licensor of the materials it stores. The Archive expressly says it does not guarantee the copyright status or rights information attached to items; rights labels are often supplied by uploaders. Its collections must be used at the user's own risk and in compliance with applicable law. It also notes that many items are available only for non-commercial use and attribution.

Open Library's controlled digital lending is a lending mechanism, not a reuse licence. A book being readable online or borrowable for a limited period does not grant permission to copy it into a training corpus, redistribute it, or use it commercially. The copyright status of the underlying work and exact edition must be established separately.

## Official evidence reviewed

1. **Internet Archive Help Center — Rights** (updated 16 March 2021). The Archive says it makes no guarantee about copyright status or rights information on item/collection pages; users are responsible for ensuring use is non-infringing and lawful. It explains that uploaders often provide rights descriptions or select Creative Commons licences, and that the CC logo on an item page links to the specific licence selected by the uploader. It also states that millions of works are available only for non-commercial use and attribution.  
   https://archivesupport.zendesk.com/hc/en-us/articles/360014759692-Rights
2. **Open Library — Borrowing Books Through Open Library.** The FAQ describes books selected by the Internet Archive and participating libraries as available for lending to one patron at a time. Loans are time-limited; access may be through browser-based BookReader or authenticated ebook formats. The page describes borrowing and reading, not a corpus-reuse or AI-training licence.  
   https://openlibrary.org/help/faq/borrow
3. **Open Library — About Open Library.** The FAQ describes Open Library as a collaboratively edited book catalogue and links to digitised holdings hosted by the Internet Archive. Catalogue openness and user-editable records do not establish a blanket licence for the underlying book content or all catalogue metadata.  
   https://openlibrary.org/help/faq/about
4. **Internet Archive Terms of Use.** The official terms landing page was reachable, but its JavaScript-dependent page did not expose readable terms text in this review. The Rights help page itself summarises the relevant user responsibility: ensure use is lawful and non-infringing. The full terms therefore remain a follow-up verification item before any future interaction beyond this documentation review.  
   https://archive.org/about/terms

## Rights analysis

- **Public-domain works:** Potential candidates only when public-domain status is verified for the exact work, edition, jurisdiction and relevant components. A scan's presence in the Archive does not prove that the scan is public domain or that the uploader's status assertion is correct. For UK-oriented use, preserve the relevant jurisdictional analysis rather than assuming US public-domain status applies everywhere.
- **Explicit CC0 / CC BY works:** Potential candidates only where the item-level licence is visible, attributable to a rights holder with authority to grant it, and covers the exact edition and components. Preserve the uploader's identity/provenance where available, exact licence/version/URL, attribution, source item identifier, edition, publication data, retrieval date and checksum after any separately approved acquisition.
- **CC BY-NC / other non-commercial restrictions:** EXCLUDE under the project's commercial-training-compatible policy unless a separate compatible permission is documented. The Archive itself says many holdings are non-commercial only.
- **CC BY-ND and bespoke restrictions:** EXCLUDE or HOLD for legal review; do not infer adaptation, extraction, redistribution or training rights from availability.
- **Uploader-supplied labels:** Treat as evidence to investigate, not a warranty or conclusive chain of title. The Archive explicitly disclaims guarantees about the accuracy of rights information. A candidate must have independent provenance and rights-holder evidence where necessary.
- **Borrowed / controlled digital lending books:** EXCLUDE from acquisition and training based solely on lending access. A one-hour or 14-day loan permits the documented reading experience, not corpus copying, retention, redistribution or commercial training. Do not attempt to work around lending controls or access limitations.
- **Open Library catalogue metadata:** HOLD for separate terms/licensing review. The catalogue is collaboratively editable and described as open-source, but that description alone does not specify a blanket licence for every metadata record or field. Do not treat the book's licence as the metadata licence or vice versa.
- **Collections and compilations:** HOLD until every work and embedded component is individually rights-cleared. Collection-level membership, digitisation by a library, or hosting by the Archive does not confer rights in the underlying work.
- **Quality and provenance:** Internet Archive's role as a preservation/hosting platform does not imply editorial review, accuracy, completeness, educational quality or reliable authorship. Treat OCR quality, edition identity, scan completeness, source attribution and uploader authority as independent quality gates.
- **Privacy and personal data:** Exclude account-linked, patron, circulation, borrowing, donor and user-generated information. Do not use personal notes, reviews or profile data as training text without a distinct lawful basis and explicit approval.

## Candidate handling rules

1. Do not treat Internet Archive or Open Library as a pre-cleared corpus. They are discovery/hosting/catalogue services only.
2. If a future acquisition is separately authorised, restrict candidates to individually verified public-domain works or item-level CC0/compatible CC BY works with a documented rights-holder chain.
3. Reject borrow-only and controlled-lending editions as a basis for corpus acquisition; do not bypass DRM, loan periods, access controls or other technical restrictions.
4. Record exact work and edition, author, publisher, publication date, item identifier, uploader, rights-holder evidence, verbatim item-level rights notice, licence/version/URL, jurisdiction analysis, third-party components, source version and checksum.
5. Treat uploader-provided rights labels as unverified until supported; hold ambiguous or contradictory records.
6. Do not bulk-harvest catalogue metadata or content based on platform availability. Metadata requires its own terms and provenance review.
7. Re-check the current Terms of Use and any collection-specific restrictions before a future authorised acquisition. No licence acceptance, account use or rights-holder contact is implied by this audit.

## Final disposition

| Material class | Disposition | Reason |
|---|---|---|
| Individually verified public-domain work and edition | CONDITIONAL | Verify jurisdiction, edition, scan and component status |
| Exact item-level CC0 / compatible CC BY work | CONDITIONAL | Verify licensor authority, scope, attribution and components |
| Uploader-labelled rights without corroboration | HOLD | Archive disclaims guarantees about rights metadata |
| Non-commercial-only or incompatible restricted items | EXCLUDE | Does not meet current commercial-training-compatible policy |
| Borrow-only / controlled digital lending editions | EXCLUDE | Lending access is not a corpus-reuse licence |
| Open Library catalogue metadata | HOLD | No blanket metadata licence established in reviewed evidence |
| Mixed-rights collections and compilations | HOLD | Requires component-by-component clearance |
| Patron, donor, account and user-generated data | EXCLUDE | Privacy and provenance basis not established |

## Acquisition and processing status

No Internet Archive or Open Library search, catalogue query, API call, metadata harvest, item retrieval, borrowing, download, sample, account creation, contact, permission request, licence acceptance, acquisition, processing, tokenisation, source approval or split assignment occurred. No source has been approved for training.

No model, tokenizer, training, evaluation, application, infrastructure or paid-service changes were made. Documentation-only research; no local tests run.

## Sources
- https://archivesupport.zendesk.com/hc/en-us/articles/360014759692-Rights
- https://openlibrary.org/help/faq/borrow
- https://openlibrary.org/help/faq/about
- https://archive.org/about/terms
