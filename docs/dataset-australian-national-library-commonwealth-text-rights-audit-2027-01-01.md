# Australian national-library and Commonwealth text rights audit

**Date:** 2027-01-01  
**Scope:** Preliminary source-rights screening for Phase 3 dataset discovery.  
**Sections:** 148–150  
**Status:** Research only. No source is approved for acquisition or training. This is not legal advice or a final legal determination.

## 148. Trove — aggregated cultural-heritage discovery service

**Source class:** Aggregated collection records and links to partner-held digital objects, including digitised newspapers.

**Official evidence reviewed**
- National Library of Australia's (NLA) current Terms and Conditions for Online Services.
- NLA's Trove Strategy 2025–2030.
- NLA's “Using Trove” and “Online access” guidance.
- NLA copyright guidance for library collections and digitised material.

**Rights and access findings**
- Trove aggregates material from hundreds of partner organisations. NLA's strategy describes Trove as a platform connecting partner collections, with partners retaining ownership and responsibility for collection records, access permissions and licence conditions.
- Trove access is not a single blanket licence for every record. Rights, viewing permissions and licence conditions are associated with individual items and their content stewards. A Trove search result or open viewer does not itself establish a right to reproduce the underlying work.
- The NLA's current general Online Services Terms state that the services are provided solely for non-commercial purposes, prohibit use of automated tools to access/copy/extract content without prior written consent, prohibit selling/renting/offering content without prior written consent, and require permission for uses not outlined in the terms. The terms may be changed by the Library.
- The same terms require attribution when reproducing content. They are not a general commercial dataset or LLM-training grant.
- The NLA's copyright guidance says the copyright status shown in Trove is a computer-generated estimate and not legal advice. Multiple copyrights may exist in one item, for example text plus separately protected illustrations or photographs.
- Trove includes partner-provided material and content made available under negotiated permissions. A publication being viewable online does not mean that the NLA or Trove can authorise commercial training reuse.
- The current NLA terms and partner/item-specific rights must be distinguished from older secondary descriptions of API access or historical API arrangements. Do not rely on archived API documentation, old research reports or third-party accounts as proof of present permission.

**Disposition:** **HOLD** for commercial LLM training and bulk automated extraction under the general service terms. **CONDITIONAL** as a human-led discovery catalogue only. Reconsider a specific record only where the content steward's current item-level licence or written permission expressly covers the intended copying, text-mining/training, model artefacts and downstream use, and where automated access is separately authorised.

**Acquisition gate**
1. No API key, automated access or bulk extraction in this research-only phase.
2. For any future candidate, preserve the Trove identifier, content steward, item URL, displayed rights/access status, underlying source URL and retrieval date.
3. Verify the actual source-work licence with the responsible content steward; do not infer a licence from Trove availability or an estimated copyright label.
4. Obtain written permission for automated access and any commercial/model-training use not expressly covered.
5. Exclude restricted, non-commercial, unclear-rights, partner-controlled or third-party content unless a compatible grant is documented.

## 149. National Library of Australia digitised collection material

**Source class:** Digitised books, photographs, diaries, letters, manuscripts, oral-history recordings and other collection items.

**Official evidence reviewed**
- NLA “Copyright permissions”.
- NLA “Copyright in Library collections”.
- NLA “About copyright”.
- NLA website copyright statement.
- NLA general Online Services Terms and Conditions.

**Rights and access findings**
- The NLA states that digitisation does not change a work's copyright status. A digitised public-domain photograph remains public domain; digitised in-copyright material retains the copyright duration of the original.
- The NLA says out-of-copyright collection material may be freely used, provided the Library and creator are acknowledged, subject to any special requirements and restrictions. Use of in-copyright digital copies may require permission; a copy being online may reflect a library exception or permission limited to research/study and not transferable to the public.
- The Library's catalogue offers a Copyright Status tab, but the Library places responsibility on the reuser to determine whether permission is needed. The Library warns that its copyright-status tool and guidance are not legal advice and that multiple copyrights can subsist in one item.
- Collection items may carry access restrictions or donor agreements. Rare, unique or culturally sensitive material may have special requirements beyond ordinary copyright.
- The NLA's Indigenous Cultural and Intellectual Property (ICIP) Protocol recognises First Nations peoples as primary guardians, interpreters and decision-makers of their heritage. The Library says access/use of items containing ICIP may be determined by the wishes of ICIP holders or the need for consultation and consent. A copyright-only clearance is therefore insufficient for such material.
- The NLA website copyright statement permits website content for personal or non-commercial use in unaltered form; it does not grant commercial training rights in website text. Its general online-services terms also impose non-commercial and automated-extraction restrictions.
- The Library's general copyright guidance notes that where copying occurs outside Australia, the law of the user's country of residence applies. The intended UK-based development and later distribution context therefore requires a jurisdiction-specific review, not just an Australian public-domain assumption.

**Disposition:** **CONDITIONAL** only for exact, individually verified public-domain or explicitly compatible licensed works, with creator/Library attribution and donor, third-party, privacy and cultural-rights review. **HOLD/EXCLUDE** in-copyright material, research-only copies, restricted items, unclear donor-rights items and culturally sensitive material lacking appropriate consultation/consent. NLA website text itself is not a commercial-training candidate under the general website terms.

**Acquisition gate**
1. No collection downloads, scans, copies or bulk harvesting in this research phase.
2. Pin exact catalogue record and item-level copyright/access statement; retain creator, date, donor, source URL, and any third-party notices.
3. Check the full work for separately protected text, illustrations, photographs, annotations, recordings and contributions.
4. For First Nations cultural material, require appropriate ICIP consultation and consent independent of copyright status; exclude where conditions are unclear or consultation is not appropriate.
5. Check territorial copyright and the intended model-artefact/downstream uses before any acquisition proposal.

## 150. Australian Commonwealth departmental explanatory and policy text under CC BY 4.0

**Source class:** Department-authored explanatory website prose and official guidance, not every document hosted on a Commonwealth website.

**Official evidence reviewed**
- Attorney-General's Department copyright statement.
- Australian Government Department of Education copyright page.
- Australian Government general copyright-user guidance.

**Rights and access findings**
- The Attorney-General's Department states that material presented on its website is licensed under Creative Commons Attribution 4.0 International (CC BY 4.0), except the Commonwealth Coat of Arms, department logo and third-party-supplied content. Its attribution notice specifies © Commonwealth of Australia and the year.
- The Department of Education similarly states that, except for third-party content, its logo, the Commonwealth Coat of Arms, trade-mark-protected material, images/photographs and otherwise indicated material, its website material is CC BY 4.0. Its stated attribution is © Commonwealth of Australia.
- CC BY 4.0 permits reuse and adaptation, including commercial reuse, subject to its conditions such as appropriate attribution, licence identification/linking, indication of changes and no additional restrictions. The exact licence notice and exceptions on the individual page remain controlling.
- The Attorney-General's Department says third-party copyright remains with the third party and permission may be required. The Department of Education lists broad categories excluded from its website licence, including images and photographs.
- The Australian Government's copyright-user guidance explains that reuse requires permission, an applicable licence/statutory exception or expiry of copyright. The presence of a Commonwealth department logo or page on a government domain is not by itself a licence for all embedded material.
- This is a more explicit reuse pathway than the NLA/Trove general service terms, but it is limited to the specific departmental-authored material covered by the published CC BY 4.0 notice. It does not automatically cover attachments, external links, commissioned works, embedded figures, datasets, media, personal information or third-party quotations.
- The CC BY notice does not itself settle privacy, confidentiality, Crown insignia, trademarks, or other non-copyright restrictions. Nor does this desk review establish that any particular page is suitable training data or free of sensitive personal information.

**Disposition:** **CONDITIONAL — high-priority candidate class** for exact department-authored prose on the named official sites where the page's CC BY 4.0 notice applies. Exclude third-party material, logos/Coat of Arms, photographs/images and any page/attachment with a different or absent rights notice. Retain attribution and modification records. Require item-level privacy, provenance, quality and licence-scope review before any acquisition decision.

**Acquisition gate**
1. No website crawl or download in this research-only phase.
2. Later candidate records must pin the exact URL, page title, department, capture date, licence notice/version and content snapshot/hash.
3. Separate page prose from third-party quotations, images, attachments, linked sources, tables and embedded content; include only components demonstrably covered by CC BY 4.0.
4. Preserve required attribution, licence link and change indication in the dataset manifest and item metadata.
5. Screen personal data, confidential material, sensitive content, accuracy, duplication and stale policy text before any proposed training split.

## Cross-cutting decision and next steps

- Trove is an aggregator, not a universal rights-clearing licence. Its current general service terms are non-commercial and restrict automated extraction absent prior written consent. Bulk/commercial training remains **HOLD**.
- NLA collection digitisation does not remove underlying copyright. A computer-generated copyright estimate or online viewer is not permission. Cultural and Indigenous Cultural and Intellectual Property considerations require separate attention.
- Exact Commonwealth departmental prose expressly covered by CC BY 4.0 is the strongest candidate class in this batch, but only after component-level exclusions, attribution, privacy and provenance checks.
- No source is approved, acquired, processed or assigned to train, validation, development or final held-out splits.
- No dataset, API response, OCR, scan, page content or collection object was downloaded or processed. No API key was requested, no automated-access permission sought, no licence accepted, no permission request or contract made, and no fee paid.
- No model, tokenizer, application code, training configuration, evaluation material or infrastructure changed. No local tests were run.

**Research limitation:** This is a preliminary desk review of the official pages listed above. No Trove API terms/key application, individual partner record, collection object, or page-level departmental content inventory was inspected. Re-check current live terms and exact record/page notices before any future acquisition decision.


## Governance and traceability correction — 2027-01-02

**Current disposition: HOLD — NOT APPROVED FOR ACQUISITION OR TRAINING.** This audit does not contain direct, traceable official URLs for the material National Library of Australia/Trove or Commonwealth-text rights claims. The source descriptions and prior interpretations below are retained as historical research notes, not independently verifiable permissions. No licence wording, date or URL is reconstructed from memory. Before any source-specific candidate status can be restored, each material claim must be tied to a direct official institutional source and its exact scope; third-party, partner, donor, privacy and cultural-rights conditions must be addressed. Until then, Trove, NLA collection text and the Commonwealth-text claims in this audit remain on HOLD. This correction does not authorise further access, extraction or acquisition.
