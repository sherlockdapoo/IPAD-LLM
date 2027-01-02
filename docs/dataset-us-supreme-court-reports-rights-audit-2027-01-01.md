# U.S. Supreme Court United States Reports rights and provenance audit — 2027-01-01

## Scope

This audit covers the official United States Reports, the bound opinions of the Supreme Court of the United States, as distributed by GovInfo and the Supreme Court website. It distinguishes judicial opinions from reporter-prepared syllabi and editorial apparatus, early nominative reporter volumes, other courts' opinions in early volumes, and the separate FLITE bulk dataset. It does not clear briefs, exhibits, oral-argument recordings, lower-court opinions or all material on SupremeCourt.gov.

## Rights and reproduction evidence

1. The United States Reports are the official publication of Supreme Court cases. The Supreme Court states that opinions are published officially in the United States Reports and that the Reporter of Decisions compiles the volumes for the Court.
2. GovInfo's general Public Domain and Copyright Notice says that works prepared by U.S. Government officers/employees as part of official duties generally fall under 17 U.S.C. §105 and may generally be reprinted, but warns that a government publication may contain third-party copyrighted material which is not cleared by publication.
3. 17 U.S.C. §105 is limited to U.S. copyright law and does not establish that all included material is public domain in the United Kingdom or other territories. The official volumes also contain editorial and compilation material beyond the judicial opinions.
4. GovInfo notes that early volumes were privately published by the reporter, and that volumes 2–4 contain opinions from Pennsylvania, the U.S. Court of Appeals and U.S. Circuit Court as well as Supreme Court cases. These features make an undifferentiated full-volume extraction unsuitable for rights clearance.
5. The Supreme Court's description says each opinion may include the majority/principal opinion and concurring or dissenting opinions, and that a prefatory syllabus is prepared by the Reporter of Decisions. The syllabus and other editorial material should be kept separate from the judicial opinion text pending item-level rights review.

**Screening interpretation:** official judicial opinions are a high-priority legal-text candidate, but the entire volume is not automatically cleared as a single homogeneous work. Restrict any future screening to identifiable Supreme Court opinion text, separately preserving concurrences and dissents, and exclude reporter syllabi, headnotes, tables, indices, memorials, reprinted rules and other editorial/compilation material unless separately reviewed. Legal review is required for ML training, transformation, model/checkpoint distribution and UK/international scope.

## Coverage, versions and access

- The Supreme Court says its opinions are published officially in the United States Reports. Slip opinions are posted at release and remain until replaced with versions edited to reflect the usual publication style; updated PDFs and preliminary prints are posted during the publication process. A preliminary print later becomes part of a bound volume.
- The Court's live U.S. Reports page currently lists preliminary prints through Volume 609 (2025 Term) and bound volumes through Volume 587 (2018 Term), with free downloads. Preserve preliminary-print, slip-opinion and bound-volume states as distinct versions.
- GovInfo's United States Reports help page says its collection runs from Volume 2 (1790) through Volume 586 (2018), with PDFs for volumes/individual sections and text files for full volumes. The GPO feature announcing the July 2025 historic digitisation release separately describes GovInfo's historic range as Volumes 2–501 (1790–1991), and points to the Supreme Court website for Volume 502 onward. These official descriptions conflict on the GovInfo boundary and overlap with the Court's own volume listing. Do not infer a single complete coverage boundary without reconciling actual package inventory and canonical publication source.
- GPO's July 2025 release says more than 28,430 individual Supreme Court cases were published in the newly digitised historical volumes. That count is specific to the 1790–1991 release, not the complete current corpus.
- GovInfo supports full-text and metadata search and provides predictable package/granule identifiers, citation search and report-level downloads. Full-volume text is available in addition to PDF. The Supreme Court site provides downloadable preliminary prints and bound volumes.
- Early volumes were privately published by the reporter (the "nominative" reporter volumes); volumes 2–4 contain non-Supreme-Court opinions. Preserve reporter name, volume, citation and court identity, and exclude other-court decisions from an SCC-only corpus.
- The FLITE Supreme Court Decisions dataset contains 7,407 decisions from volumes 300–422 (1937–1975), but GovInfo explicitly says it is a finding aid, not an official version, and cannot guarantee authenticity or completeness. Do not use it as the canonical opinion text where official United States Reports are available.

No authoritative current total count, complete coverage map, token count or deduplicated corpus size was established for all versions and access points.

## Material quality and provenance risks

- **Opinion vs syllabus:** the Supreme Court says the prefatory syllabus is prepared by the Reporter of Decisions. Exclude the syllabus from the opinion-text pool unless its authorship/rights basis is separately established. Keep majority, concurring, dissenting and per curiam opinions identifiable.
- **Reporter/editorial material:** exclude headnotes, summaries, tables of cases, topical indexes, lists of Justices, memorial proceedings, statistical tables, editorial notes and compilation material by default.
- **Early nominative volumes:** preserve reporter attribution and investigate any reporter-authored additions separately. Do not treat the entire historic volume as a single federal-government-authored text.
- **Volumes 2–4:** exclude Pennsylvania, federal appellate and circuit-court opinions from a Supreme Court-only corpus. Volume 1 contains only Pennsylvania cases and is not in the GovInfo collection.
- **Versioning:** retain slip opinion, preliminary print and bound United States Reports version as separate records, with citations, dates and source lineage. Avoid duplicate training exposure where the same opinion appears in multiple states; retain provenance and use a deliberate canonical-version policy.
- **Third-party quoted content:** judicial opinions may quote copyrighted works, reproduce images or contain appendices/exhibits. GovInfo's general policy says third-party content in a government publication is not automatically cleared. Exclude or separately review substantial third-party components.
- **Historical OCR/text extraction:** older scanned volumes and text conversions may have OCR defects, typographic conventions and inconsistent metadata. The source page does not establish OCR accuracy. Quality validation and comparison to page images are required before any future use.
- **Jurisdiction and model scope:** the U.S. public-domain position is not a global copyright determination. UK and other territorial treatment and the legal status of model training and downstream weights remain open.
- **Specialist distribution:** opinions are formal legal reasoning, not general conversational language. Criminal, constitutional, procedural and other topics may be overrepresented relative to ordinary language; keep this as a specialist legal-domain source.

## Proposed future screening boundary

If later approved, select a bounded set of official Supreme Court opinions with a canonical bound or final published version, excluding syllabi and editorial matter. For early volumes, verify reporter-era authorship and court identity; exclude non-Supreme-Court decisions in volumes 2–4. Preserve citations, volume, docket, decision date, authoring Justice, opinion type, source URL, edition state, version lineage and checksums. Exclude FLITE text as canonical content and do not merge preliminary/slip/bound versions without an explicit deduplication policy. No acquisition or processing is authorised by this audit.

## Disposition

**CONDITIONAL — high-priority legal-text candidate, with historical and editorial boundaries.** Official Supreme Court opinions are the relevant target, not the whole United States Reports volume. The collection contains reporter-created and other editorial content, early privately published reporter volumes, non-Supreme-Court opinions in volumes 2–4, and multiple publication states. Resolve the conflicting GovInfo coverage descriptions, pin exact items/versions, screen third-party content and obtain legal review for ML training, model distribution and UK/international scope. No source is approved.

## Actions not taken

No opinion, PDF, text file, bulk dataset or sample was downloaded; no API call, scrape, rights request, licence acceptance, acquisition, processing, split assignment or training occurred. This is a documentation-only rights and provenance audit.

## Official and primary evidence

- U.S. Supreme Court, U.S. Reports: https://www.supremecourt.gov/opinions/usreports.aspx
- U.S. Supreme Court, Opinions: https://www.supremecourt.gov/opinions/opinions.aspx
- GovInfo, United States Reports help: https://www.govinfo.gov/help/usreports
- GovInfo, United States Reports collection: https://www.govinfo.gov/app/collection/USREPORTS
- GPO, Supreme Court Cases in the United States Reports Collection (9 July 2025): https://www.govinfo.gov/features/united-states-reports-release
- GovInfo, Public Domain and Copyright Notice: https://www.govinfo.gov/about
- 17 U.S.C. §105: https://www.govinfo.gov/content/pkg/USCODE-2024-title17/html/USCODE-2024-title17-chap1-sec105.htm
- GovInfo, Supreme Court Decisions 1937–1975 (FLITE) limitations: https://www.govinfo.gov/help/scd
- 28 U.S.C. §411 — United States Reports: https://www.govinfo.gov/content/pkg/USCODE-2024-title28/html/USCODE-2024-title28-partI-chap3-sec411.htm
