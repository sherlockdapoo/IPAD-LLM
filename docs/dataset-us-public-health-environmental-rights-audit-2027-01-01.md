# U.S. public-health and environmental information rights audit — 2027-01-01

## Scope and method

This is a source-rights screening note for possible English-language pretraining material. It is not legal advice or a final legal determination. The review used the agencies' own current rights pages and distinguishes agency-authored federal works from contractor, grantee, journal, vendor and other third-party material. No corpus files, pages or records were downloaded, sampled or processed.

## 100. Centers for Disease Control and Prevention (CDC) and CDC Stacks

**Preliminary disposition: CONDITIONAL / HOLD pending transformation and compliance review.**

CDC states that most CDC and ATSDR website information is public domain, but explicitly identifies exceptions for contractor/grantee work, third-party licensed content and state/local government material. Its reuse conditions request agency attribution, a prominent non-endorsement disclaimer, a statement that the material is available from the agency without charge, and no substantive changes to the material. CDC also warns that many publications are updated over time. These conditions mean a broad crawl or a generic assumption that every page is cleared is not acceptable. The project's tokenisation, normalisation and training transformations, and the ability to preserve the agency's conditions in a trained model and downstream distribution, require legal review before any use.

CDC Stacks separately states that U.S.-government-created material in the repository is public domain and may be copied with CDC acknowledgement. Peer-reviewed articles hosted there remain protected and carry individual Creative Commons or similar licences; each article's own notice governs. The repository itself therefore does not confer one blanket licence on every document.

**Candidate boundary:** only individually verified CDC/ATSDR-authored English prose or CDC-government-created Stacks documents, with exact page/document URL, title, publication/update date, authoring body, rights notice, retrieval timestamp and content hash. Exclude contractor/grantee works, state/local contributions, third-party quotations or figures, journal articles unless independently cleared under their exact licence, logos/marks, images and other media. Preserve version history because agency guidance changes.

**Open blockers:** obtain legal review of the CDC reuse conditions for model training, transformations, model/checkpoint distribution and output behaviour; determine whether all required attribution, non-endorsement and free-availability notices can be met; verify international rights position; build a page-level exclusion and update process. Until resolved, do not acquire or train on this source.

Official sources:
- CDC, [Use of Agency Materials](https://www.cdc.gov/other/agencymaterials.html)
- CDC Stacks, [Content and Copyright](https://stacks.cdc.gov/Content%20and%20Copyright)

## 101. MedlinePlus / National Library of Medicine (NLM)

**Preliminary disposition: CONDITIONAL for enumerated public-domain text only; EXCLUDE copyrighted/vendor material and restricted feeds.**

NLM explicitly identifies certain MedlinePlus content as public domain: the homepage, summaries on health-topic pages, medical-test information, and summaries on Genetics pages, including the *Help Me Understand Genetics* handbook. The statement applies to English and Spanish. Other MedlinePlus content is copyrighted and licensed specifically for use on the service. NLM identifies A.D.A.M. Medical Encyclopedia content, ASHP drug monographs, Natural Medicines supplement monographs and many images as protected. Copyright holders' terms and permission govern those materials. MedlinePlus RSS feeds are for personal use only and may contain licensed material; they are not a bulk-training route.

**Candidate boundary:** only the expressly enumerated public-domain text categories, in English, after checking each page for third-party text, embedded media and page-level copyright notices. Record page URL, content category, update date, attribution and hash. Exclude all A.D.A.M. articles/videos, drug and supplement monographs, protected images/illustrations/photos, RSS feeds and any content whose ownership is unclear. Do not infer that the entire MedlinePlus site or its linked sources share the same status.

**Open blockers:** verify whether every proposed page belongs to an enumerated public-domain category and whether its complete text is government-produced; establish a reliable page inventory and version/update strategy. No bulk acquisition or training until those checks are complete.

Official sources:
- NLM, [Linking to and Using Content from MedlinePlus](https://medlineplus.gov/about/using/usingcontent/)
- NLM Customer Support, [May I use content or images from MedlinePlus?](https://support.nlm.nih.gov/knowledgebase/article/KA-04909/en-us)

## 102. U.S. Environmental Protection Agency (EPA)

**Preliminary disposition: HOLD for commercial model training unless an exact item has a compatible public-domain or express commercial-use basis.**

EPA's official copyright-status notice states that EPA website documents may be freely distributed and used for non-commercial, scientific and educational purposes, while commercial use may be protected under U.S. and foreign copyright laws. It further says individual documents may carry different copyright conditions. This does not provide a blanket commercial-training grant. EPA hosting is not evidence that the agency owns every work: contractor, grantee, external author and third-party rights must be checked at the document level.

**Candidate boundary:** no general EPA website crawl. An individual document could be reconsidered only if its own notice establishes a public-domain federal-government work or another explicit licence that permits commercial reproduction and the intended training use. Preserve the exact document version and rights notice. Exclude documents relying only on the site's non-commercial permission, documents with unclear ownership, and all third-party components without separate clearance.

**Open blockers:** identify an exact item-level rights basis for each candidate; resolve whether any transformations and downstream model/checkpoint distribution fall within that grant; and build document-level provenance and third-party exclusion. Until then, EPA is not an approved source.

Official source:
- EPA, [EPA Disclaimers — Copyright Status](https://www.epa.gov/web-policies-and-procedures/epa-disclaimers)

## Cross-source implementation gates

Before any future acquisition, the project must:
1. Record canonical URL, exact title, authoring institution, publication/update date, version, rights notice, licence URL and retrieval timestamp for every item.
2. Separate government-authored text from contractor, grantee, vendor, journal, state/local and other third-party material.
3. Preserve content hashes and a reproducible source manifest; do not rely on site-wide labels where the source itself requires item-level review.
4. Record attribution, non-endorsement and other conditions as structured obligations, not merely as free-text notes.
5. Obtain legal review of commercial LLM training, text transformations, model/checkpoint distribution and output implications before any source is approved.
6. Keep development, validation, dev and final held-out material separated; this rights audit does not authorise any split assignment.

## Decision summary

| Source | Screening result | Reason |
|---|---|---|
| CDC / ATSDR | CONDITIONAL / HOLD | Much agency content is public domain, but explicit attribution, disclaimer, no-substantive-change and item-level third-party checks require review. |
| CDC Stacks | CONDITIONAL | U.S.-government-created material is public domain; hosted peer-reviewed articles retain their individual licences. |
| MedlinePlus | CONDITIONAL, narrow scope | NLM enumerates specific public-domain text categories; other content and feeds are copyrighted or restricted. |
| EPA | HOLD | Site terms describe non-commercial permissions and warn commercial use may be protected; exact item-level rights are required. |

**No source is approved for acquisition or training by this audit. No data was downloaded, copied, sampled, processed or assigned to a split.**
