# Open Research Europe rights and corpus-suitability audit — 2027-01-02

## Scope and method

Documentation-only review of Open Research Europe's current Terms of Use, Editorial Policies, publication workflow, data/software/code guidelines and AI policy. This evaluates ORE's own article and peer-review content separately from linked research datasets, software, figures and third-party materials. No article or repository record was queried or downloaded.

## Source profile

Open Research Europe (ORE) is an open-access publishing platform for eligible research outputs across natural sciences, engineering, medical sciences, agriculture, social sciences and humanities. Its scope includes research articles, brief reports, method articles, data notes, software-tool articles, reviews, case studies and open letters. Articles receive DOIs and are permanently published, including articles that have not yet passed peer review. Authors can publish new versions, with earlier versions retained in the version history.

ORE applies pre-publication checks including plagiarism, image integrity, English-language/readability, research ethics, data availability and third-party reuse licensing. It is not a blanket certification that every article has passed peer review: peer review takes place after publication, and the outcome can vary by article/version.

## Rights and licensing findings

1. **Article text:** ORE states that its articles are published under a Creative Commons Attribution (CC BY) licence, with the specific CC BY version displayed below each article abstract and potentially changing as platform policies are updated. This supports candidate-level review of the exact article version and its displayed licence; do not assume a single CC BY version for all records.
2. **Platform terms and non-military use:** ORE Terms of Use limit platform use to lawful, non-military purposes. This is a material downstream-use restriction and must be assessed against the intended model use and deployment before any inclusion.
3. **Platform database/redistribution restriction:** The Terms prohibit redistributing platform content or creating a database in electronic form or manually by downloading and storing content unless the relevant content is licensed under the applicable OA Creative Commons licence or CERN has given prior written authorisation. The CC BY licence for the exact article is therefore essential; mere access, a DOI or a public webpage is not enough. Do not assume bulk downloading is authorised for non-OA or EC-owned/licensed platform content.
4. **Ownership and scope:** ORE distinguishes European Commission-owned content, content licensed to ORE, and OA content licensed under Creative Commons. The copyright in OA content remains with its licensors. The Terms state no other intellectual-property rights are granted unless expressly provided. Apply the article's own CC BY notice and exclude platform-owned or third-party content not covered by that notice.
5. **Third-party figures, tables and quotations:** Authors must obtain permission for figures, tables and extended quotations from earlier copyrighted publications. Material reused from prior CC works remains subject to its original licence. ORE's article-level CC BY notice must not be assumed to clear third-party components, which require separate credit-line and source-work checks.
6. **Peer-review reports:** Published peer-review reports are also available under CC BY. Their text is a separate potential corpus component, but it should be retained only when the report is publicly published and its own licence and article linkage are recorded. Do not include confidential/unpublished review material.
7. **Associated research data:** ORE requires underlying research data to be deposited openly under CC BY, CC0 or an equivalent licence where possible, subject to exceptions for legitimate interests (including commercial exploitation), privacy, confidentiality, security, intellectual-property rights, patents and trade secrets. The article's CC BY licence does not automatically clear associated datasets, software, instruments or external repository content; inspect each data object's own licence and exception status.
8. **AI editorial policy:** ORE's AI policy regulates author use and disclosure of AI in preparing manuscripts; it is not a licence granting or prohibiting external model training. It requires human verification/accountability and disclosure. Do not misinterpret editorial AI rules as the copyright licence.
9. **Versioning and peer-review state:** Articles are permanently published and earlier versions remain available when authors publish updates. Peer-review outcomes may occur after initial publication. Preserve DOI, exact version, publication date, review status and correction/amendment history; do not collapse distinct versions or treat pre-review content as peer-reviewed.
10. **Preprints and duplicate content:** ORE encourages preprint posting and permits prior preprints. The same work may therefore exist in arXiv, SSRN, bioRxiv, medRxiv, Zenodo or institutional repositories. Deduplicate by DOI, title/authors and source relationships, but verify the separate licence of each copy rather than transferring ORE's licence to the preprint.

## Suitability for IPAD LLM

**HIGH-PRIORITY CONDITIONAL candidate for exact ORE article versions carrying an explicit CC BY licence; published peer-review reports are a separate conditional candidate. No platform-wide approval.**

- ORE spans a broad range of research disciplines and its articles are natural-language scholarly prose, making it more directly useful for general knowledge and technical/scientific language than structured research-data repositories.
- The exact article version must show a CC BY licence. Preserve the displayed version and licence URI; exclude EC-owned/licensed platform content or material without an applicable OA grant.
- Third-party figures, tables, extended quotations and other embedded content must be separated and excluded unless their own rights are cleared. Text may be usable while some embedded components are not.
- Associated data, software and code need independent licence checks. CC0/CC BY data can be candidates, but exceptions and third-party rights remain.
- The non-military restriction in platform Terms is a hard gate for downstream use; resolve the project's intended use before inclusion.
- Research articles may be published before peer review and retain versions after review. Store review state at the version level; use only the peer-review status actually evidenced for each article.
- Deduplication against preprints and other repositories is important. No current article count, English-language inventory, licence distribution, duplicate rate, full-text extraction quality or token count was established.

## Decision and gates

**CONDITIONAL — exact ORE article versions displaying an explicit CC BY licence may proceed to candidate-level verification, subject to the lawful/non-military platform-use restriction, version-specific rights, third-party exclusions, provenance and deduplication. Published peer-review reports are separate conditional items under their own CC BY notice.** HOLD EC-owned/licensed platform content without a specific reuse grant, any content without an article-level licence, and all uncleared third-party components. Associated data/software must be screened independently.

Before any future acquisition approval:

1. Identify exact article DOI, version DOI or version identifier, publication date, article type and current peer-review state.
2. Capture the licence version/URI displayed below the article abstract for that exact version.
3. Review ORE Terms of Use and determine whether the intended use and downstream deployment comply with the lawful/non-military condition.
4. Separate article prose, third-party figures/tables/quotations, acknowledgements, appendices, peer-review reports, datasets, software and external links.
5. Check each third-party credit line and source licence; exclude unlicensed or incompatible components.
6. Preserve article DOI, authors, affiliations as needed for attribution, version history, publication date, review outcome, corrections and source hashes.
7. Deduplicate against permitted preprints and repository copies, retaining source-specific licences and provenance.
8. Obtain separate user approval before any article query, bulk retrieval, download, acquisition, processing, transformation, tokenisation or split assignment.

## Actions not taken

No ORE search, API query, article request, account creation, bulk download, page scrape, sample, provider contact, permission request, licence acceptance, acquisition, processing, tokenisation, source approval or split assignment occurred. No article, review report, dataset, figure or software was downloaded. No model, tokenizer, training, evaluation, application or infrastructure changes occurred.

## Official sources reviewed

- Open Research Europe, [Terms of Use](https://ore.eu/terms-of-use).
- Open Research Europe, [Editorial Policies](https://ore.eu/editorial-policies/).
- Open Research Europe, [How publishing works](https://ore.eu/how-publishing-works).
- Open Research Europe, [Open data, software and code guidelines](https://ore.eu/data-software-code).
- Open Research Europe, [FAQ](https://ore.eu/faq).
