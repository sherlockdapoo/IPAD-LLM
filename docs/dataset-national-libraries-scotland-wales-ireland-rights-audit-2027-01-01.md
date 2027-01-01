# National Library of Scotland, National Library of Wales and National Library of Ireland rights audit

**Audit date:** 2027-01-01  
**Scope:** Preliminary public-source rights and reuse screening for text-oriented dataset discovery.  
**Status:** Research only; not legal advice, legal clearance, permission, or approval to acquire or train.

## 151. National Library of Scotland (NLS): digitised collections, Data Foundry and institutional text

### Sources reviewed
- NLS, [Copyright guide](https://www.nls.uk/tools-for-research/copyright/) (last updated 17 February 2026).
- NLS, [Text and Data Mining platform project](https://data.nls.uk/projects/text-and-data-mining-platform/).
- NLS, [Freedom of Information and corporate-information copyright guidance](https://www.nls.uk/about-us/plans-and-policies/foi/).
- NLS, [Guide to using personal data from collections](https://www.nls.uk/tools-for-research/guide-to-using-personal-data-from-our-collections/).

### Findings
1. NLS distinguishes original collection works, digitisation layers, metadata/enrichments, non-collection institutional material and website content. Rights statements accompany digitised collection items, datasets, interpretive content and NLS publications; original collection catalogue records do not necessarily carry item-level copyright statements.
2. NLS says faithful digital reproductions retain the copyright status of the underlying work and waives any copyright or related rights subsisting in the digitisation layer through CC0. That CC0 statement does not clear the underlying text, third-party material, privacy restrictions or contractual conditions.
3. NLS normally licenses metadata and enrichments under CC0 or CC BY, and publishes metadata datasets through Data Foundry with dataset-specific copyright information. This is a **CONDITIONAL metadata candidate** only after pinning the exact dataset, version, licence and provenance. Metadata rights do not grant rights in linked full text or scans.
4. NLS says its own non-collection material (including reports, policies and guides) is normally CC BY 4.0, excluding images, logos and branding. Its corporate-information guidance separately permits accurate reproduction of corporate information where NLS owns copyright, with source identification and no misleading context. Exact NLS-authored institutional prose is therefore a **CONDITIONAL higher-priority text candidate**, subject to checking the page-specific notice and excluding embedded third-party content.
5. For collection works, NLS expressly describes the UK text-and-data-analysis exception as computational analysis for **non-commercial research** where the user has lawful access. It does not establish a commercial-training permission. Research/private-study exceptions are also non-commercial. These exceptions must not be treated as blanket permission to copy a corpus for commercial model training.
6. NLS identifies Public Domain Mark material as reusable, including commercially, but distinguishes it from contractual-restriction, non-commercial-only and unknown-rights statuses. “No Known Copyright” and “Copyright Not Evaluated/Undetermined” are not equivalent to a verified public-domain grant.
7. NLS warns that older microsites and digitised records can carry outdated or incorrect rights statements. It also says it cannot guarantee all collection rights assessments are correct. A bulk ingest therefore needs current item-level rights evidence, not merely a portal-wide assumption.
8. NLS's TDM platform project demonstrates that selected Data Foundry collections have been made available for research-oriented text and data mining. The existence of a TDM platform or participation by businesses does not itself establish a licence for commercial LLM training, checkpoint retention or model-artefact distribution. The exact dataset-specific rights and project conditions must be examined independently.
9. NLS places responsibility for lawful processing of personal data on users who copy, manipulate, publish or otherwise process collection material. Historical texts can still contain personal or sensitive information.

### Disposition
- **CONDITIONAL:** Exact NLS-authored non-collection reports, policies, guides and explanatory prose expressly covered by CC BY 4.0; exact metadata/enrichment datasets with CC0 or CC BY notices; exact Public Domain Mark text items after verifying territorial copyright status, provenance and privacy.
- **HOLD:** Bulk digitised collections, TDM-platform materials without dataset-level terms, works with ambiguous/outdated rights labels, and any collection where the underlying work or personal-data basis is unresolved.
- **EXCLUDE under current policy:** CC BY-NC-SA, other non-commercial-only material, and contractual-restriction items unless a separate compatible commercial-training grant is obtained.
- **Not cleared:** Maps, images, audiovisual material, third-party content, eResources under separate provider terms, and linked scans/full text merely because metadata is open.

### Acquisition gates
Pin the Data Foundry dataset identifier and version; archive the exact licence and rights metadata; establish underlying work and contributor provenance; separate metadata from full text; check personal/sensitive data and any cultural restrictions; verify attribution; and obtain express written permission where the intended commercial training and model-artefact uses are not covered.

## 152. National Library of Wales (NLW): digital collections, metadata and Welsh-language text

### Sources reviewed
- NLW, [Copyright and digital collections](https://www.library.wales/copyright).
- NLW, [Intellectual Property Rights Policy](https://www.library.wales/copyright/intellectual-property-rights-policy) (revised April 2023).
- NLW, [Copyright information for Digitisation on Demand](https://www.library.wales/enquiries/copyright-information).
- NLW, [List of information assets under PSI Regulations](https://www.library.wales/about-nlw/about-us/governance/information-management/psi-regulations/list-of-information-assets).
- NLW, [Licensing](https://www.library.wales/commercial-services/media/licensing).

### Findings
1. NLW labels digital-collection items across several distinct categories, including Copyright, Public Domain Mark, Unknown Copyright, CC BY-NC-SA and CC BY-NC-ND. The displayed rights label is item/collection-specific; the existence of a public digital collection does not mean the whole collection is openly reusable.
2. NLW states that collection metadata and other website text **written by the Library** are CC0. It also explicitly warns that not all metadata or textual information was written by NLW and that third-party rights may apply. The CC0 candidate is therefore limited to verified NLW-authored metadata/text, not every field, description or contributed record.
3. NLW's intellectual-property policy states that the Library does not claim copyright in digital reproductions and that access reproductions remain subject to the same rights as the original work. The digitisation itself does not clear the underlying literary work, manuscript, photograph, map or other item.
4. NLW's policy says it aims to make metadata it generates widely available, but it may assert database rights where substantial investment has been made in obtaining, verifying or presenting a database. It advises prospective users of data collections to contact the Library for clarification, particularly where commercial use is contemplated. The public-facing CC0 metadata notice and database-right question must therefore be reconciled for any substantial bulk extraction.
5. NLW's PSI information-asset register distinguishes digital and physical collections, which may be supplied under a standard licence and/or charge, from catalogue information and metadata. It also warns that information may not be reusable because of third-party copyright, personal information or other exemptions and that requests are assessed individually.
6. NLW's Digitisation on Demand guidance says copies may be supplied for private study or research for a non-commercial purpose under specific terms and conditions. It notes that works created within the previous 130 years may still be in copyright as a screening indicator and that unpublished works should be treated as in copyright. These are not commercial-training permissions or definitive copyright-duration rules.
7. The Library's digital-collection rights labels include non-commercial licences (CC BY-NC-SA and CC BY-NC-ND), which are incompatible with the project's commercial-training policy absent a separate grant. Unknown Copyright material is not cleared. A Public Domain Mark is a stronger candidate but still requires provenance, territorial, privacy and other-rights review.
8. NLW offers separate licensing for restricted commercial uses and high-resolution copies; the applicant must identify the item, intended product, format, term and territory, and may also need permission from the underlying rights holder. Fees and a licence for a particular publication/image use do not automatically cover machine-learning training or model artefacts.

### Disposition
- **CONDITIONAL:** NLW-authored metadata and other NLW-written website text expressly covered by CC0, after confirming authorship and database rights; exact Public Domain Mark text items after rights/provenance/privacy review.
- **HOLD:** Bulk catalogue/database extraction pending written clarification of database rights and the scope of the CC0 notice; digital collection items with unclear, unknown or mixed rights; contributed metadata and descriptions with uncertain authorship.
- **EXCLUDE under current policy:** CC BY-NC-SA and CC BY-NC-ND content, and material supplied only for private study/non-commercial research, unless a separate compatible permission is granted.
- **Not cleared:** Third-party manuscripts, books, newspapers, photographs, maps, audio/video, unpublished works, personal data and other protected collection material.

### Welsh-language and data-quality implications
NLW is a potentially useful discovery route for Welsh-language and bilingual material, but language value does not alter rights status. If any exact items later pass legal clearance, record original language, item identifier, publication/creation date, OCR/transcription method, edition and correction history. Do not silently translate, normalise or deduplicate away Welsh orthography or dialect evidence. Treat personal names, community records and culturally sensitive material as separate safeguards.

### Acquisition gates
For each proposed record, capture the exact item identifier, displayed rights label, underlying rights holder, author of metadata/text, licence version, relevant database terms, source language, provenance and privacy review. Seek written clarification before bulk extraction or commercial training where database rights or the scope of the CC0 notice are uncertain.

## 153. National Library of Ireland (NLI): digitised collections, copyright and reuse permissions

### Sources reviewed
- NLI, [Copyright](https://www.nli.ie/collections/using-our-collections/copyright).
- NLI, [Permission to Re-use](https://www.nli.ie/collections/using-our-collections/permission-re-use).
- NLI, [Digital Collecting](https://www.nli.ie/collections/our-work-collections/digital-collecting).
- NLI, [Terms and Conditions](https://www.nli.ie/visit/terms-and-conditions).

### Findings
1. NLI states that copyright protects original literary, musical and artistic works, films, sound recordings and original databases. The copyright owner controls copying, performance and adaptation; the duration depends on the type of material and Irish copyright legislation.
2. NLI describes fair dealing for research/private study, criticism/review and current-events reporting. Its guidance limits copying to a reasonable proportion in relevant cases and says the user remains responsible for compliance. This is not an express commercial LLM-training licence and does not clear bulk copying.
3. NLI says copies of collection images and other materials are supplied on the understanding that they will not be reproduced without NLI's written permission. Where the underlying work remains in copyright, the user must also obtain permission from the copyright holder. Permission to obtain a copy and permission to reuse it are distinct.
4. NLI requires advance permission for reuse of collection material in publication, broadcast, exhibition and online distribution. Its published fee schedule describes per-image fees for specified publication and broadcast uses; these are framed as one-time uses and do not establish rights for corpus-scale machine learning, commercial training, model weights or redistribution.
5. NLI's digital-collecting description explains that its web archive preserves Irish websites but that Irish legislation does not currently allow the Library to systematically collect and make available all Irish websites. This confirms the archive is selective and does not imply that archived websites are open for extraction or training.
6. NLI's reading-room terms require users to seek staff permission before copying collection material and place responsibility on the user to ensure that any reuse complies with copyright law. Access to an online catalogue, surrogate or reading-room item is not a reuse grant.
7. NLI's general public copyright guidance is introductory and expressly says it is not an authoritative interpretation of law. Any later rights determination must use the exact item, current law and a rights-holder or legal review where needed.

### Disposition
- **HOLD:** Bulk NLI digitised collections, manuscripts, newspapers, photographs, recordings, web-archive captures and OCR/transcriptions pending explicit written permission that covers automated extraction, commercial LLM training, retention in model weights/checkpoints and distribution of model artefacts.
- **CONDITIONAL:** Exact works independently verified to be public domain in the relevant territory, with rights in the digital copy, metadata/database, privacy and any third-party contributions separately checked. No broad NLI collection licence has been established by this desk review.
- **EXCLUDE under current policy:** Any item for which the only identified basis is research/private-study fair dealing, a one-time publication/image permission, or access through the reading room/catalogue. Third-party works without rights-holder permission remain excluded.

### Acquisition gates
Do not infer a blanket licence from the catalogue or archive. For every candidate, establish the underlying author/rightsholder, publication status and date, Irish and intended-use territorial status, digital-copy and database rights, privacy considerations, and any third-party contributions. Obtain express written permission for commercial training and the intended model-artefact lifecycle before acquisition.

## Cross-source conclusion
- The strongest near-term candidates in this three-library group are **institution-authored text and metadata** under explicit CC0/CC BY terms, but only at exact item/dataset scope and after authorship, database, privacy and attribution checks.
- The underlying digitised collection works are not cleared by digitisation, catalogue access, public-sector status, research exceptions or a library's role as custodian.
- Non-commercial TDM/research exceptions, private-study supply, one-time image permissions and open-access viewing must not be treated as commercial LLM-training rights.
- No source in this audit is approved for acquisition or training. These are preliminary screening dispositions, not legal advice or final legal determinations.
