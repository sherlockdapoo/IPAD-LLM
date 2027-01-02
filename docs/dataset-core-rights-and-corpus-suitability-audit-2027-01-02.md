# CORE — open-access research aggregation, dataset rights and corpus-suitability audit

**Audit date:** 2027-01-02  
**Source-register ID:** 427  
**Rights-triage ID:** 409  
**Scope:** CORE's official harvesting guidelines and open-infrastructure statements, plus its 2023 peer-reviewed description of the CORE dataset. The current dataset-licence and service-terms pages could not be inspected in this review. No CORE search, API call, dataset retrieval, registration or sample was performed.

## Executive disposition

**HIGH-PRIORITY CONDITIONAL discovery/metadata infrastructure; HOLD aggregated full text as a training corpus until each underlying work's licence, rights-holder authority and provider restrictions are verified.** CORE's 2023 description states that its processed/aggregated data dumps are released under the Open Data Commons Attribution licence (ODC-BY), while also stating that CORE claims no rights in the aggregated content itself and that its rights in the collection concern the sui generis database. This distinction is decisive: an ODC-BY licence for CORE's database does not itself license the underlying articles, theses, reports, abstracts or other provider content. CORE aggregates from thousands of repositories, publishers and other providers, so underlying item-level rights vary.

The platform is a high-value discovery and provenance layer for scholarly text, but not a pre-cleared content corpus. Exact paper-level licences and provider provenance must be resolved before any future acquisition. The current dataset documentation page and service terms were not readable in this audit, so the 2023 paper and older CORE statements are historical evidence, not proof of current release terms or current API entitlement.

## Official evidence reviewed

1. **CORE — Harvesting Guidelines** (modified 4 October 2021). CORE says it harvests many providers and recognises that local laws, regulations and repository practices complicate harvesting. It requires providers to expose OAI-PMH or ResourceSync metadata, recommends direct full-text links, supports PDF/DOC/DOCX with extractable text, and requires full-text hosting to be on the repository domain or an approved related domain. The guidance describes technical harvesting eligibility and data quality, not a licence granting downstream reuse of every harvested work.  
   https://support.core.ac.uk/support/solutions/articles/80000945283-harvesting-guidelines

2. **CORE — The CORE Dataset 2023**, *Scientific Data* 10, 366 (2023), DOI: 10.1038/s41597-023-02208-w. The paper describes CORE as aggregating content from institutional and subject repositories, open-access and hybrid journals, publishers and other databases. It reports that, as of February 2023, the service had 291 million metadata records and 32.8 million full-text records; these are historical scale figures, not a current manifest. It explains that the collection contains duplicate/versioned works, withdrawn/deleted records are treated separately, and full-text records are extracted into plain text. In its data-availability section, the paper says CORE data dumps use ODC-BY, but also says CORE claims no rights in the aggregated content itself and that its rights relate to the sui generis database. It further describes API access as free for individuals acting personally and public research organisations conducting unfunded research, with commercial service licences available for commercial organisations.  
   https://doi.org/10.1038/s41597-023-02208-w

3. **CORE — Commitment to the Principles of Open Scholarly Infrastructure** (23 May 2022). CORE states that it provides processed/aggregated data dumps under ODC-BY and makes data available subject to privacy-law constraints. This is a CORE statement about its dataset/database service; it does not state that CORE owns or licenses all underlying scholarly works.  
   https://blog.core.ac.uk/2022/05/23/core-our-commitment-to-the-principles-of-open-scholarly-infrastructure/

4. **CORE — Dataset documentation and API documentation.** The official dataset documentation URL is referenced by CORE as the location for dataset terms/licence details, but the page could not be opened in this review. The API documentation and current service terms were not independently verified here. These are required follow-up checks before any future separately authorised interaction.  
   https://core.ac.uk/documentation/dataset  
   https://api.core.ac.uk/docs/v3  
   https://core.ac.uk/about/terms

## Rights analysis

- **Underlying full-text works:** HOLD until each item has a compatible licence or verified public-domain status and the licensor has authority over the exact version. Open access, free-to-read status, repository deposit, inclusion in CORE, or a successful harvest is not by itself proof of permission for commercial model training.
- **CORE database / data dump:** The ODC-BY statement applies to CORE's processed and aggregated database. It may govern reuse of the database structure/selection/arrangement and associated database rights, subject to the exact current licence and attribution. It does not grant copyright permission in the individual full-text works or override repository/publisher restrictions. Preserve CORE attribution if a separately authorised database extract is ever used.
- **Metadata and abstracts:** Keep these separate from full text. CORE's data dumps include metadata records and abstracts, but the 2023 paper's database-right statement does not establish that every record field, abstract or imported description is independently licensed for reuse. Assess record-level source and terms; hold ambiguous abstracts and provider-supplied descriptions.
- **Provider terms and harvesting:** CORE's harvesting guidelines describe how repositories expose metadata and full text to CORE. Technical harvestability is not a downstream licence. Provider-level restrictions, embargoes, rights-retention policies, repository terms and item-level licences must be checked at source.
- **API and commercial access:** The 2023 paper describes different access conditions for personal/unfunded research and commercial organisations, including commercial service licences. Do not assume that a free personal/research API entitlement permits commercial use, bulk acquisition or training. The current API terms and access tiers were not verified; no API key or account was requested.
- **Version and duplicate control:** CORE identifies multiple versions of the same work across repositories as a material issue and describes work/version matching. Any later candidate would need DOI/identifier matching, source/version lineage, publication-versus-preprint distinction, deduplication, correction/retraction status and checksums. Do not treat CORE's historical aggregate counts as a stable corpus manifest.
- **Withdrawn, retracted and corrected works:** Preserve provider withdrawal and update status. Exclude retracted or withdrawn items from general knowledge training unless a separately defined research task requires them; never silently mix superseded and corrected versions.
- **Language and domain:** CORE spans disciplines, countries and languages. The 2023 paper's reported counts are dated and vary by table/definition; do not use them as current English-language counts. An English subset would need verified language labels and measured quality rather than assumptions from venue or abstract.
- **Text extraction and quality:** CORE documents text extraction from PDF/DOC/DOCX and notes that scanned documents require OCR. Extraction can introduce reading-order, equation, table, citation, header/footer and OCR errors. Record extraction method and quality; filter low-quality scans and malformed text.
- **Privacy and sensitive content:** CORE's 2022 statement explicitly qualifies open-data availability by privacy laws. Exclude personal data, confidential repository records, restricted theses, sensitive case narratives, unpublished manuscripts and private peer-review material unless a distinct lawful basis and approval are established.
- **Current documentation gap:** The current dataset documentation and service terms could not be inspected. Do not rely on historical ODC-BY/API descriptions as current contractual terms. Re-check the current official licence, dataset release notes, terms and access conditions before any separately authorised acquisition.

## Candidate handling rules

1. Use CORE as a discovery and provenance index, not as a blanket content licence.
2. Hold full-text acquisition until the original provider, exact item, version, rights-holder authority, item-level licence and provider restrictions are recorded.
3. Treat ODC-BY as applying to the CORE database rights described by CORE, not as a substitute for each work's copyright licence.
4. Keep database metadata, abstracts and full text as separate rights classes; do not assume an abstract is covered by a metadata-database licence.
5. Re-check current CORE dataset documentation, API terms and service terms before any future separately authorised acquisition. Historical service descriptions are not current entitlement.
6. Preserve CORE record ID, provider/repository ID, original landing page, DOI/other identifiers, authors, title, version, publication date, item licence, licensor evidence, source URL, retrieval timestamp, checksum and withdrawal/correction status.
7. Deduplicate versions and near-duplicates, retain provenance, and validate text extraction/OCR and language labels before any later corpus-quality assessment.
8. Exclude embargoed, withdrawn, retracted, confidential, private-review and incompatible-restricted material; do not bypass provider restrictions or access controls.

## Final disposition

| Material class | Disposition | Reason |
|---|---|---|
| CORE as scholarly discovery/provenance index | HIGH-PRIORITY CONDITIONAL | Broad scholarly coverage; provider-level rights and metadata quality still vary |
| CORE processed/aggregated database dump | CONDITIONAL / HOLD | ODC-BY described for database rights; re-check current terms and attribution |
| Underlying full-text works | HOLD | CORE does not claim rights in aggregated content; exact work licence required |
| Exact work with compatible item-level CC0 / CC BY or verified public-domain status | CONDITIONAL | Verify licensor authority, version, provider restrictions and components |
| Open-access / free-to-read works without compatible reuse terms | HOLD | Access status alone is not a commercial training licence |
| Metadata records and abstracts | HOLD pending field/provider review | Database licence does not automatically settle underlying text rights |
| API and FastSync access | HOLD pending current terms and entitlement | Historical paper describes distinct personal/research and commercial access |
| Withdrawn, retracted, embargoed, confidential or privacy-restricted items | EXCLUDE / HOLD | Currency, access, confidentiality and lawful-basis concerns |
| Low-quality OCR / ambiguous versions / duplicate records | HOLD | Requires text QA, deduplication and provenance resolution |

## Acquisition and processing status

No CORE search, API call, API-key request, dataset download, bulk dump, FastSync subscription, provider query, full-text retrieval, metadata harvest, sample, account creation, contact, permission request, licence acceptance, acquisition, processing, tokenisation, source approval or split assignment occurred. No source has been approved for training.

No model, tokenizer, training, evaluation, application, infrastructure or paid-service changes were made. Documentation-only research; no local tests run.

## Sources

- https://support.core.ac.uk/support/solutions/articles/80000945283-harvesting-guidelines
- https://doi.org/10.1038/s41597-023-02208-w
- https://blog.core.ac.uk/2022/05/23/core-our-commitment-to-the-principles-of-open-scholarly-infrastructure/
- https://core.ac.uk/documentation/dataset
- https://api.core.ac.uk/docs/v3
- https://core.ac.uk/about/terms
