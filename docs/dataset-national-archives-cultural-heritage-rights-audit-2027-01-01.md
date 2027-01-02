# National archives and cultural-heritage aggregation rights audit — 2027-01-01

**Scope:** preliminary rights and corpus-suitability screening for the U.S. National Archives and Records Administration (NARA), Library of Congress (LOC), National Archives of Australia (NAA), and Digital Public Library of America (DPLA). This audit distinguishes government-authored records, archival holdings, contributed text, catalogue metadata and aggregator content.

**Status:** documentation-only research. No collection records, metadata exports, API responses, OCR/transcriptions, digital objects or research files were downloaded or processed. No API key was requested, no account created, no permission request submitted, no licence accepted and no fee paid. This is conservative desk screening, not legal advice or a final legal determination.

## 138. U.S. National Archives and Records Administration (NARA)

### 138.1 Government works, archival holdings and catalogue data

NARA's public copyright notice says works produced by federal agencies are generally public domain and that works produced by NARA itself are available worldwide under CC0 1.0. It expressly warns that not all material on the site or in the holdings is public domain: some items were donated or obtained from individuals or organisations and may carry restrictions. The National Archives Catalog's Use Restriction(s) field must therefore be checked for each record; NARA's copyright FAQ says government records are generally public domain but donated and other materials may be copyrighted.

NARA's Catalog is broader than a text corpus. Its searchable content includes archival descriptions, digitised and electronic records, OCR text, authority records, and citizen-archivist tags, comments and transcriptions. The AWS Registry of Open Data snapshot described by NARA is a 261+ GB dataset dated 1 March 2026, containing archival descriptions and authority records, URLs for more than 148 million digital objects, and citizen-archivist contributions. The snapshot is not a licence grant for every linked object.

### 138.2 Disposition

- Exact text created by U.S. federal employees within official duties, and exact NARA-created works explicitly covered by its CC0 notice: **CONDITIONAL / high-priority candidate**, subject to provenance, item-level restriction and privacy review.
- Catalogue descriptive metadata and authority records: **CONDITIONAL**, with field-level provenance checks and exclusion of third-party quotations or restricted content.
- Donated/private papers, third-party material, records with a Use Restriction(s) notice, and records with unresolved copyright or deed-of-gift conditions: **HOLD / EXCLUDE** absent compatible permission or a documented public-domain determination.
- Citizen-archivist transcriptions, tags and comments: **HOLD** until contributor terms, authorship, privacy and content provenance are established; do not silently treat them as federal employee works.
- OCR text: **CONDITIONAL only where the underlying record is independently cleared**; OCR accuracy and association with the correct record must be validated.
- Sensitive personal information, restricted records, privacy/publicity material and special-media items with separate rights: **EXCLUDE / HOLD** pending review. Do not infer clearance from public catalogue visibility.

### 138.3 Suitability and controls

NARA is a potentially valuable source of formal administrative and historical English, but its catalogue mixes government works with privately authored and contributed material. Store record identifiers, record group, creator/agency, dates, exact rights fields, restriction flags, source URLs, snapshot date, text origin (native text/OCR/transcription), and checksums. Treat the 1 March 2026 AWS snapshot as a dated catalogue snapshot, not an approval to download its contents. Keep catalogue metadata and linked digital objects as separate rights units.

## 139. Library of Congress (LOC)

### 139.1 Rights advisory and government-authored publications

LOC states that it generally does not own rights to collection materials and cannot grant or deny permission to publish or distribute them. Its collection records may contain a Rights and Access or Rights Advisory statement, which is the best available item-level rights information, but LOC warns that records can be incomplete or inaccurate. Online availability is not permission to reuse. Donated, gifted or purchased items may also have gift-agreement, purchase-term or licence restrictions.

LOC says works produced by federal government employees in the course of employment, including LOC employees' official works, are generally public domain in the United States. Unless otherwise indicated, LOC has no objection to international reuse of these U.S. Government works on loc.gov and makes them available under CC0 1.0 Universal. Certain LOC publication collections, including Law Library of Congress publications, expressly identify the publications as U.S. Government works while warning that embedded third-party images or material remain separately protected.

LOC's Selected Datasets collection states that some datasets are public domain, some are provided under limited permissions, and some are presented for education and research under fair use. The rights information is included in catalog records where possible; users remain responsible for legal assessment and securing required permissions. LOC's Open Access Books collection likewise directs users to each title's Rights Advisory and accompanying licence.

### 139.2 Disposition

- Exact LOC-authored or other U.S. federal employee-authored text within official duties, with no contrary notice: **CONDITIONAL / high-priority candidate**, subject to third-party, privacy, publicity and item-level review.
- Law Library of Congress and other clearly identified federal-authorship publications: **CONDITIONAL**, excluding embedded third-party images, quotations or other protected content unless separately cleared.
- Collection items marked public domain with credible item-level evidence: **CONDITIONAL** after jurisdiction, donor/deed and other-rights review.
- “No known copyright restrictions” items: **HOLD / CONDITIONAL** for item-level legal assessment; do not treat the phrase as an affirmative blanket licence or as equivalent to LOC's CC0 grant for its own government works.
- Selected Datasets, Open Access Books and other curated collections: **CONDITIONAL by exact dataset/title and licence**. Educational/research-only permission or fair-use availability does not itself establish commercial model-training permission.
- Web archives, licensed electronic resources, donated collections and items with unclear or incomplete rights records: **HOLD / EXCLUDE** absent compatible permission.
- Third-party images, audio, film, privacy/publicity rights and other non-copyright restrictions: **EXCLUDE / HOLD** unless independently cleared.

### 139.3 Suitability and controls

LOC offers strong historical, legal and cultural text, but rights vary by collection and item. Preserve the exact Rights Advisory text, item identifier, creator, publication/creation dates, collection title, licence or public-domain basis, donor/deed restrictions, and snapshot date. Distinguish federal-authored publications from collection holdings. Keep images, audio/video, and text separate. Do not interpret LOC's public access, API availability or a fair-use basis for the Library's own display as a training licence.

## 140. National Archives of Australia (NAA)

### 140.1 Website material versus records held in the collection

NAA's general website copyright page applies CC BY 4.0 Australia to material produced by NAA, excluding third-party supplied content, the NAA logo and the Commonwealth Coat of Arms. It states that additional terms apply to collection material and directs users to separate collection copyright guidance.

The collection copyright guidance says the Commonwealth owns copyright in most official records created by Commonwealth agencies, but not in privately authored letters or documents supplied by other governments. A record can be Commonwealth property while its copyright remains with someone else. Copies supplied from the collection are provided for research or study, or to seek permission to publish. Even where the Commonwealth owns copyright, the stated general reuse permission is personal, non-commercial use in unaltered form. Publication or other reproduction generally requires permission, expired copyright or an applicable statutory exception.

NAA asks researchers to determine the copyright status, owner and permission requirements for each record. Its guidance includes different duration rules for Crown and non-Crown works; these must be applied to the exact creator, work type, date and publication history rather than inferred from the age of the archival file.

### 140.2 Disposition

- NAA-authored explanatory website text expressly covered by CC BY 4.0 Australia: **CONDITIONAL**, subject to attribution, third-party-content and excluded-mark checks.
- Commonwealth-authored archival records: **HOLD / EXCLUDE from commercial training under the general collection-copy terms**, unless an exact record is confirmed public domain, the copyright has expired, or a compatible written grant is obtained. The website's CC BY 4.0 notice does not override the separate collection terms.
- Private correspondence, records supplied by other governments, third-party photographs, films, sound recordings and other non-Commonwealth works: **HOLD / EXCLUDE** until the actual rights holder and status are established.
- Records whose copyright has expired under the applicable Australian term: **CONDITIONAL**, with a documented item-level calculation and checks for privacy, cultural, moral and other rights.
- Personal/non-commercial research copies: **EXCLUDE from commercial training** under the stated copy terms; fair-dealing research exceptions are not treated as a blanket commercial AI-training permission.
- NAA logo and Commonwealth Coat of Arms: **EXCLUDE** from corpus use and model branding absent separate permission.

### 140.3 Suitability and controls

NAA records can provide valuable Australian administrative and historical language, but its explicit research-copy terms are a significant blocker. Keep website text separate from collection records. For every proposed record, preserve creator, government/private status, record identifier, work type, date, publication status, copyright owner, term calculation, exact copy terms, permission evidence and third-party/cultural sensitivity flags. Do not infer that a public access decision or a research download grants commercial reproduction rights.

## 141. Digital Public Library of America (DPLA)

### 141.1 Metadata, curated content and source objects

DPLA's Terms and Conditions dedicate all DPLA Metadata to the public under CC0 1.0 and make it available through the Metadata API. DPLA's Metadata Application Profile explains that partners dedicate any potentially copyright-protected metadata they supply to CC0 and that DPLA waives rights it may have in the metadata database and its selection/arrangement. DPLA therefore offers a useful metadata discovery and entity-linking resource, not a blanket licence for the underlying books, articles, images, audio or archival documents.

DPLA distinguishes metadata from other content delivered through its curated Exhibitions and Primary Source Sets: content other than metadata and visual assets is licensed by DPLA under CC BY 3.0. Visual assets are governed by the rights granted in their associated metadata, if any; DPLA asks users not to scrape or copy those assets. DPLA's FAQ states that item copyright status varies and that the record's Rights field and the content provider's own page must be checked. Permissions for a specific item must be sought from the contributing institution, not DPLA.

DPLA's rights categories are based on RightsStatements.org and Creative Commons. Its “Unlimited Re-Use” category includes CC0 and Public Domain Mark but also Copyright Not Evaluated, Copyright Undetermined and records without a standardised statement. The latter categories are not affirmative licences and must not be treated as unrestricted reuse. DPLA's API supplies metadata and meta-metadata; access requires an API key.

### 141.2 Disposition

- DPLA Metadata API records and DPLA's own metadata database: **CONDITIONAL / high-priority metadata candidate** under CC0, with snapshot/version pinning, provenance, contributor/source attribution where practical, and field-level quality review.
- DPLA-authored non-visual text in Exhibitions and Primary Source Sets: **CONDITIONAL** under CC BY 3.0, subject to attribution and verification that the particular text is DPLA-licensed rather than third-party contributed material.
- Underlying source objects linked from DPLA records: **HOLD / CONDITIONAL by provider and item**. DPLA's CC0 metadata does not transfer rights in the linked work.
- Visual assets in curated sets: **EXCLUDE from this text corpus**; any separate use requires checking the associated rights statement and source-provider terms. Do not scrape/copy images contrary to DPLA's terms.
- Items marked CC0 or Public Domain Mark: **CONDITIONAL** after checking the contributing institution's record and any non-copyright rights.
- Copyright Not Evaluated, Copyright Undetermined, no standardised rights statement, Permission, Fair Use, or Unspecified Rights Status: **HOLD** pending rights-holder/provider review and a documented compatible basis. A DPLA filter category is not a licence.
- DPLA trademarks, logos, trade dress and service branding: **EXCLUDE** absent permission.

### 141.3 Suitability and controls

DPLA's metadata can support entity resolution, discovery and provenance, but its records are not themselves a general prose corpus. Keep metadata fields distinct from item descriptions and full-text objects supplied by partners. Store DPLA record ID, source provider, source-object URI, rights statement URI/text, licence, API version, retrieval date, field provenance and checksum. Require provider-level review before any underlying object is considered. The API key is an access credential only, not a rights grant; no key was requested during this audit.

## Cross-source controls and acquisition gate

1. A public-domain or CC0 status must attach to the exact work or field; a repository-level label cannot clear all linked content.
2. Separate catalogue metadata, government-authored explanatory text, archival holdings, OCR, volunteer transcriptions, curated editorial text and linked source objects.
3. Record provenance, creator, source identifier, version/snapshot date, rights statement, jurisdiction, attribution, third-party material and non-copyright restrictions for every candidate.
4. Exclude or hold personal, sensitive, culturally restricted, donor-restricted, privacy/publicity-sensitive and unverified contributed material even where a copyright label appears permissive.
5. Do not treat public access, API availability, research exceptions, fair use/fair dealing or non-commercial research permissions as a blanket commercial-training licence.
6. No source in this audit is approved for acquisition or training, and none has been assigned to train, validation, dev or final held-out splits.

## Official sources reviewed

- NARA, [Privacy and Use Policies — Copyright, Restrictions, and Permissions Notice](https://www.archives.gov/global-pages/privacy.html).
- NARA, [Frequently Asked Questions — Copyright](https://www.archives.gov/faqs).
- NARA, [Copyright and Permissions](https://www.archives.gov/research/still-pictures/permissions).
- NARA, [Using the National Archives Catalog](https://www.archives.gov/research/catalog/help/using).
- NARA, [National Archives Catalog on the AWS Registry of Open Data](https://www.archives.gov/developer/national-archives-catalog-dataset).
- LOC, [Using Items from the Library’s Website: Understanding Copyright](https://www.loc.gov/legal/security-copyright-and-privacy/understanding-copyright/).
- LOC, [Selected Datasets — Rights & Access](https://www.loc.gov/collections/selected-datasets/about-this-collection/rights-and-access/).
- LOC, [Open Access Books — Rights & Access](https://www.loc.gov/collections/open-access-books/about-this-collection/rights-and-access/).
- LOC, [Law Library of Congress Legal Reports — Rights and Access](https://www.loc.gov/collections/publications-of-the-law-library-of-congress/about-this-collection/rights-and-access/).
- NAA, [Copyright](https://www.naa.gov.au/help-your-research/using-collection/copyright).
- NAA, [National Archives Copyright](https://www.naa.gov.au/home/national-archives-copyright).
- DPLA, [Terms & Conditions](https://dp.la/about/terms-conditions).
- DPLA, [Frequently Asked Questions](https://dp.la/about/frequently-asked-questions).
- DPLA, [Metadata Application Profile](https://pro.dp.la/hubs/metadata-application-profile).
- DPLA, [Copyright Status Filter](https://dp.la/about/rights-categories).
- DPLA, [API Basics](https://pro.dp.la/developers/api-basics).

**Research date:** 2027-01-01. Rights pages and APIs can change; re-check exact terms and source records at any future acquisition date.
