# U.S. Congressional Record rights and corpus-scope audit — 2027-01-01

## Scope

This audit covers the daily Congressional Record collection on GovInfo and its relationship to the bound edition. It distinguishes official proceedings from member-inserted or appended material, the Extension of Remarks, the Daily Digest, and embedded copyrighted articles. It does not clear committee hearing transcripts, Congressional reports, private submissions or other GovInfo collections.

## Rights and reproduction evidence

1. GovInfo's Congressional Record collection help page states: "With the exception of copyrighted articles, there are no restrictions on the republication of material from the Congressional Record." This is the most direct collection-specific reproduction statement reviewed.
2. GovInfo's general Public Domain and Copyright Notice says most GovInfo documents fall under 17 U.S.C. §105, which excludes copyright protection for U.S. Government works prepared by federal officers or employees as part of official duties. It also expressly warns that a government publication may contain third-party copyrighted material used with permission, and that publication does not authorise reuse of that material.
3. 17 U.S.C. §105 is a U.S. copyright rule, not a universal worldwide public-domain declaration. The statute's scope and foreign-territory treatment require separate legal review. Do not infer that a U.S. public-domain statement resolves every non-U.S. copyright issue for a project developed in the United Kingdom.
4. GovInfo explains that the Congressional Record is the official record of Congressional proceedings and debates and that public proceedings are reported by Official Reporters under Title 44. The publication is prepared by the Government Publishing Office under Joint Committee on Printing direction.

**Screening interpretation:** the collection-specific republication statement and federal-government-work basis make the Congressional Record a strong **CONDITIONAL** candidate for a narrowly filtered U.S. proceedings corpus. The explicit exception for copyrighted articles and GovInfo's general third-party warning prevent a blanket clearance of every item or embedded passage. Neither statement expressly discusses ML training, model weights or downstream model distribution. Legal review must assess those uses and the intended UK/international deployment before approval.

## Coverage, formats and access

- GovInfo's daily Congressional Record collection covers Volume 140 (1994) to the present. The Record itself began in 1873; pre-1873 proceedings are in separate historical series (Debates and Proceedings, Register of Debates and Congressional Globe).
- The daily collection is usually updated each day Congress is in session. GovInfo states the current-year database is usually updated by 11 a.m., with delays possible after late adjournments.
- Daily issues are available in ASCII text and PDF. The date is the date proceedings were recorded, not necessarily the date they were delivered.
- The daily issue has four sections: Daily Digest, House, Senate and Extension of Remarks. House and Senate sections contain both words spoken on the floor and words inserted/appended by Members. The Extension of Remarks contains tributes, statements and other supplemental material.
- GovInfo also exposes a separate Bound Congressional Record collection, with volumes 144 (1998) and prior digitised as bound volumes. The bound edition is repaginated, re-indexed and somewhat edited/revised/rearranged compared with daily editions; preserve it as a distinct edition, not a duplicate-equivalent copy.
- The daily collection's package and granule identifiers encode issue date, part, section/page prefix and sequence. The metadata includes government author, publication date, language, branch, volume, issue, Congress, session, section, type, record origin and other fields. Preserve the original identifiers and metadata.
- GovInfo's Developer Hub lists bulk XML collections, but Congressional Record is not included in its published bulk XML collection list. GovInfo's API provides package content and metadata access and requires an api.data.gov key. API credentials are not authorised for this research task. Do not describe the public ASCII/HTML/PDF service as a verified bulk XML training export.
- No authoritative corpus size, complete text count or token count was established.

## Content boundaries and exclusion rules

The collection help page is explicit that House and Senate sections include both spoken proceedings and words inserted or appended by Members. The Record also includes registered-lobbyist lists in the House section. These distinctions matter for both rights and representativeness.

For any future approved pilot:

- **Potentially eligible:** identifiable verbatim floor proceedings and debate transcribed by Official Reporters, where the text can be distinguished from insertions and third-party content and where the collection-specific republication statement applies.
- **Exclude Extension of Remarks by default:** it includes tributes, statements and supplemental information; it can contain copyrighted articles or other third-party material. Only individually verified U.S.-government-authored material could be reconsidered under a separate item-level rule.
- **Exclude member-inserted/appended material by default:** the House and Senate sections explicitly contain insertions as well as spoken words. Unless the source structure reliably distinguishes them, the entire ambiguous document/granule must remain out of the candidate pool.
- **Exclude copyrighted articles and third-party works:** GovInfo expressly excepts copyrighted articles from its republication statement. Exclude quotations, images, tables, charts, submitted material and other third-party components where the rights status is not independently clear. Do not infer that a Member's act of inserting an article transfers copyright.
- **Exclude lobbyist lists and unrelated administrative content** from the language-model text candidate; they are not proceedings and introduce personal-data and relevance concerns.
- **Daily Digest:** this is a government-produced summary/table of contents, not verbatim debate. It may be considered separately only after confirming its authorship and utility; do not mix it into the proceedings stream.
- **Historical editions:** preserve daily versus bound-edition identity, correction/revision status, volume/page citation and publication date. Do not collapse the edited bound edition with the daily issue.
- **Political representativeness:** this is a highly institutional, political, formal and historically time-bound register. It is useful for public-policy, legislative and argumentation language but is not representative general conversation. Avoid treating speaker counts or speech volume as balanced demographic or ideological coverage.
- **Privacy and sensitivity:** public proceedings may contain personal information, allegations and sensitive topics. Apply content and privacy review; public availability does not eliminate all data-protection or safety concerns.

## Proposed future screening boundary

If later approved, restrict a small pilot to clearly identified House/Senate floor-proceeding documents with reliable section and document-type metadata, and only where inserted/appended material can be excluded. Exclude Extensions of Remarks, all ambiguous insertions, copyrighted articles, lobbyist lists, third-party content, and the Daily Digest unless separately justified. Pin exact issue/package IDs and edition; preserve hashes, language, speaker/member metadata where appropriate, citations and version/correction history. No such pilot or access is authorised by this audit.

## Disposition

**CONDITIONAL — promising specialist source, not general-purpose conversational data.** GovInfo's collection-specific terms expressly permit republication except for copyrighted articles. However, the daily Record mixes spoken floor proceedings with member insertions/appended words, Extensions of Remarks and other content. A rights-safe and useful corpus therefore requires document-level or finer segmentation, exclusion of third-party material, legal review of ML training/model distribution and non-U.S. territorial scope, and an authorised reproducible acquisition method. The published bulk XML list does not include CREC; no API key or data download was requested.

## Actions not taken

No GovInfo API call, API key request, account creation, scraping, bulk export, package download, sample, dataset acquisition, processing, split assignment, permission request, licence acceptance or training occurred. This is a documentation-only rights and provenance audit.

## Official and primary evidence

- GovInfo Congressional Record collection help (updated 16 October 2026): https://www.govinfo.gov/help/crec
- GovInfo Congressional Record collection: https://www.govinfo.gov/app/collection/CREC
- GovInfo Congressional Record Bound Edition help: https://www.govinfo.gov/help/crecb
- GovInfo Public Domain and Copyright Notice / About: https://www.govinfo.gov/about
- 17 U.S.C. §105 — U.S. Government works: https://www.govinfo.gov/content/pkg/USCODE-2024-title17/html/USCODE-2024-title17-chap1-sec105.htm
- 44 U.S.C. Chapter 9 — Congressional Record: https://www.govinfo.gov/content/pkg/USCODE-2024-title44/html/USCODE-2024-title44-chap9.htm
- GovInfo Developer Hub and published bulk XML collection list: https://www.govinfo.gov/developers
- GovInfo Congressional Record Index (1983 to present): https://www.govinfo.gov/help/cri
