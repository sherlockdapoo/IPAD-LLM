# Supreme Court of Canada judgments and reasons rights audit — 2027-01-01

## Scope

This audit separates the Supreme Court of Canada's judicial decisions and reasons from Court-produced editorial and public-information material, third-party material, and bulk datasets repackaged by external organisations. It covers the official SCC judgments website and the Court's published copyright terms. It does not clear all documents in a case file or the complete Canadian case-law ecosystem.

## Rights and licence evidence

1. The Supreme Court of Canada's current Terms and Conditions explicitly state that its decisions and reasons for decision fall within the Reproduction of Federal Law Order (SI/97-5). They may be reproduced in whole or in part, by any means, without charge or further permission, provided due diligence is exercised to ensure accuracy and the reproduction is not represented as an official version.
2. The same Terms expressly distinguish headnotes and other editorial features of reasons — including captions, paragraph numbers, and lists of cases, statutes, regulations and authors cited — from the Order. They also distinguish Cases in Brief, Bulletins of Proceedings and news releases. These materials do not receive the Order's broad reproduction permission; the Court's no-permission route for them is limited to personal use and other uses permitted under the Copyright Act. Commercial reproduction requires prior written permission.
3. The Court's Terms state that third-party material remains protected by its own rights holder and that page-level ownership information should be checked. Photographs from the Court's own collection have separate Court-held rights; photographs from other sources require permission from the relevant holder. Webcasts and audio recordings are subject to separate restrictions.
4. The federal Reproduction of Federal Law Order itself covers decisions and reasons of federally constituted courts and administrative tribunals, subject to accuracy and non-official-representation conditions. The Court's own Terms provide the most direct, source-specific confirmation that SCC decisions/reasons fall within it.

**Screening interpretation:** the pure judicial decisions and reasons are a strong, commercially promising legal-text source under the specific Order. This does not extend to the surrounding website material or separately authored editorial content. Preserve the exact Court terms and Order as rights evidence. The Order does not expressly discuss ML training or model-weight distribution; legal review of the intended technical workflow remains required before acquisition/approval.

## Corpus coverage and access

- The Court's judgments page distinguishes judgments on leave applications from judgments on appeals, and describes reasons as explaining the Court's disposition.
- The Court states that official versions of its decisions and reasons are published in the Canada Supreme Court Reports (S.C.R.). The publication process takes several months; interim digital versions in English and French may contain computer-generated errors or discrepancies compared with the later official S.C.R. version.
- The Court's registry page says decisions are made available electronically on the day of release and that the S.C.R. is published simultaneously in English and French. It describes three or four volumes per year, each with several parts.
- Historical coverage is not uniform. A 2015 Court announcement reported that all decisions published in the S.C.R. dating back to 1876 had been made available online, while a current legal-research guide describes all judgments since 1907 and selected earlier judgments. Do not infer that every SCC proceeding, leave decision, oral disposition or historical case is present in a single complete text corpus.
- Lexum's published case study describes accessible HTML/PDF judgments and search by case name, date, neutral citation, subject and S.C.R. volume. A 2013 Lexum announcement said programmatic bulk access to source documents and associated metadata could be arranged by contacting Lexum. No public, self-service bulk-training export was established in this audit. Do not contact Lexum or request bulk access without separate approval.
- The Refugee Law Lab's Supreme Court bulk dataset is a third-party repackaging, published under CC BY-NC 4.0 and subject to upstream source restrictions. It is **EXCLUDED** under the project's commercial-training-compatible source policy, notwithstanding that the underlying SCC decisions have a separate reproduction route.

No authoritative current count of all available judgments, language-pair completeness, total size or token count was established. Do not use the third-party bulk dataset's approximate count as an official SCC inventory.

## Material quality and provenance risks

- **Judicial reasons vs editorial content:** include only the decision/reasons text covered by the Order. Exclude headnotes, case captions and other editorial features, paragraph numbers, separately presented lists of authorities/authors cited, Case in Brief summaries, bulletins, news releases and editorial summaries unless a separate compatible grant is documented.
- **Judgment versions:** keep the immediate digital version separate from the later official S.C.R. version. Record the decision date, neutral citation, docket/case identifier, language, URL, version status, retrieval date and any correction/revision. Do not silently replace an earlier version.
- **Bilingual texts:** preserve English and French as distinct source records with shared case identifiers. Do not assume one is a word-for-word translation of the other or collapse language-specific legal expression.
- **Third-party content:** exclude separately copyrighted exhibits, images, photographs, appendices, quoted materials and other components where third-party ownership is indicated or cannot be resolved. The Order does not clear third-party material merely because it appears in a judgment webpage or record.
- **Court record files:** party-filed factums, affidavits, exhibits, case summaries and other record documents are not automatically judicial reasons. The Court's separate court-record access process and commercial-reproduction conditions apply; do not treat them as part of the judgment corpus.
- **Bulk route:** public HTML/PDF access is not evidence of permission for automated scraping or a self-service bulk export. The historic Lexum bulk-access description involved contacting the provider; no such contact or request is authorised.
- **Privacy and sensitive information:** apply item-level privacy screening and exclude sealed, restricted, anonymised inadequately, or otherwise protected material. Public availability alone is not a sufficient privacy clearance.
- **Citation apparatus:** the Court explicitly lists paragraph numbers and citation lists among editorial features outside the Order. Any extraction pipeline would need to distinguish these from the judicial prose and avoid retaining them as if they were covered by the decision/reasons grant.

## Proposed future screening boundary

If later approved, use only individually identified SCC decisions and reasons obtained from the official Court judgment service, with English/French and version lineage preserved. Start with a bounded set of final appeal reasons whose official S.C.R. version can be reconciled to the interim electronic version. Exclude editorial apparatus, Case in Brief, bulletins, news releases, third-party components and all other case-record documents. Do not use the Refugee Law Lab CC BY-NC dataset for the intended commercial-capable model. No acquisition or automated access is authorised by this audit.

## Disposition

**CONDITIONAL — high-priority, item-level judicial-reasons candidate.** The SCC Terms explicitly place decisions and reasons within the Reproduction of Federal Law Order, but expressly withhold that route from headnotes, paragraph numbers, citation lists, Case in Brief, bulletins and news releases. The Court's other site material has commercial-reproduction restrictions and third-party exclusions. Before approval, resolve legal interpretation of ML-training/downstream-weight scope, identify an authorised acquisition route, verify item/version/language coverage and implement strict editorial/third-party/privacy separation.

## Actions not taken

No court-record request, Lexum contact, bulk-access request, account creation, API call, scrape, document download, sample, dataset download, licence acceptance, permission request, acquisition, processing, split assignment or training occurred. This is a documentation-only rights and provenance audit.

## Official and primary evidence

- Supreme Court of Canada Terms and Conditions: https://scc-csc.ca/resources-ressources/terms-avis/
- Supreme Court of Canada Judgments: https://www.scc-csc.gc.ca/judgments-jugements/
- Supreme Court of Canada Registry and Records: https://www.scc-csc.gc.ca/about-apropos/registrar-registraire/admin/
- Supreme Court of Canada request for court records: https://www.scc-csc.gc.ca/cases-dossiers/records-documents/request-demande/
- Reproduction of Federal Law Order (SI/97-5): https://laws-lois.justice.gc.ca/eng/regulations/SI-97-5/FullText.html
- Canada.ca Crown Copyright Request — explanation of the Order and third-party exclusions: https://www.canada.ca/en/canadian-heritage/services/crown-copyright-request.html
- Supreme Court announcement on historical judgments (8 April 2015): https://decisions.scc-csc.ca/scc-csc/news/fr/4874/1/document.do
- Lexum case study of SCC judgment service: https://lexum.com/en/blog/case-studies/canadas-first-ever-legal-website
- Lexum bulk-access announcement (10 July 2013): https://lexum.com/en/blog/the-supreme-court-of-canada-and-lexum-enter-into-a-long-term-partnership
- Refugee Law Lab SCC bulk dataset (CC BY-NC 4.0): https://refugeelab.ca/bulk-data/scc/
