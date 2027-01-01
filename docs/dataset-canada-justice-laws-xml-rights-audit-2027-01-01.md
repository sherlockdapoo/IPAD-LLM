# Justice Laws Website and Canadian federal legislative XML rights audit — 2027-01-01

## Scope

This audit covers the Department of Justice Canada Justice Laws Website, the consolidated federal Acts and Regulations XML collections, their catalogue records, and the separate point-in-time archive. It does not clear provincial legislation, case-law databases generally, third-party commentary, or every file in the GitHub repository.

## Rights and licence evidence

1. The Justice Laws Website FAQ states that the Reproduction of Federal Law Order permits anyone, without charge or permission request, to reproduce Government of Canada enactments and consolidations, and decisions and reasons of federally constituted courts and administrative tribunals. The stated conditions are due diligence to ensure accuracy and not representing the reproduction as an official version. This is a specific statutory reproduction route, not a blanket grant for every item hosted by Justice Canada.
2. The official Order (SI/97-5) contains the same reproduction permission. The Department's Important Note says consolidations published since 1 June 2009 are official for evidentiary purposes, but if a consolidation conflicts with the original enactment or a subsequent amendment, the original/amendment prevails. The Department disclaims responsibility for reproductions derived from its legislative material.
3. The Open Government Portal records the consolidated federal Acts/regulations XML list and bulk XML resources under the Open Government Licence – Canada (version 2.0). That licence grants a worldwide, royalty-free, perpetual, non-exclusive right, including commercial use, and permits copying, modification, translation, adaptation and distribution for lawful purposes, subject to provider attribution and exclusions. The federal-law reproduction order remains an independent and important basis for the actual legislative texts.
4. The official GitHub repository `justicecanada/laws-lois-xml` links the current English/French consolidated legislation and related lookup/annual-statutes structures. Its public issue #12 contains a Justice Canada maintainer's clarification that the repository is under Open Government Licence 2.0. The repository does not make its own separate AI-training grant; retain the upstream official licence and Order rather than treating Git hosting as a rights grant.

**Screening interpretation:** the rights evidence is unusually strong for a commercial-capable, bounded federal-law text candidate. Neither the Order nor the catalogue metadata expressly discusses machine-learning training, model weights or outputs. Do not treat the word “reproduce” as a definitive legal opinion on all ML-training and downstream-weight questions. Keep the source CONDITIONAL pending legal review of the intended copying, transformation, training and distribution workflow, while preserving both independent rights instruments and their exact scope.

## Corpus scope and delivery

- The Justice Laws Website publishes consolidated federal Acts and Regulations, with English and French versions. The FAQ says the website is generally updated every two weeks; the current-to date is published on the instrument and is not the same as the last-amended date.
- The Open Government Portal's XML index describes a list of consolidated federal Acts and Regulations with each instrument's consolidation date and links to full text in XML and HTML. Its catalogue lists a two-week maintenance frequency.
- The official XML data dictionary describes an index containing Acts and Regulations, unique identifiers, language indicators (`eng` / `fra`), titles, current-to dates and direct XML/HTML links. The repository examples show document-level XML metadata including point-in-time/current dates, last-amended dates, in-force status and cross-language identifiers.
- The FAQ identifies a public GitHub repository as the bulk XML route. The repository includes English and French trees, annual-statute directories, lookup data, XSLT and DTD material. Do not assume every repository file is a legislative text suitable for training.
- Separate catalogue entries describe a bulk XML collection and a WEB XML variant. WEB XML adds presentation-oriented fragment IDs, date attributes, links and section-level last-amended metadata. The point-in-time XML collection is distinct and its catalogue description reports Acts from 1 January 2003 and Regulations from 22 March 2006. The point-in-time date coverage is not a complete historical archive.
- The official FAQ says the Justice Laws Website does not include Annual Statutes enacted before 2001; it points users to Canada Gazette Part III for annual statutes from 1998 onward. Appropriation Acts are not included in the consolidated federal legislation database. These are explicit coverage gaps, not grounds to infer completeness.

No authoritative current corpus count, token count, total size or complete point-in-time coverage was established in this audit. Do not invent one.

## Material quality and provenance risks

- **Stale or withdrawn items in repository:** public issue #10 documents a discrepancy in which 44 provincial criminal court-rule XML files remained in the GitHub repository after the live Justice Laws Website stopped publishing those consolidations. A Justice Canada maintainer acknowledged that the files were overlooked and should be removed. Exclude the affected `Court/` material unless each file is reconciled against the current official website and its current status. Repository presence alone is not evidence of current validity.
- **Current vs historical versions:** keep current consolidations separate from point-in-time snapshots, repealed instruments, superseded versions and annual statutes. Never silently replace or merge one version into another.
- **Accuracy:** preserve instrument identifiers, jurisdiction, title, language, source URL, source repository commit, retrieval date, current-to date, last-amended date, in-force status and version lineage. Validate English/French counterparts using the supplied identifiers; do not assume a translation is a perfect semantic alignment.
- **Legal status:** the official consolidation is evidentiary, but the original enactment and subsequent amending instrument prevail in the event of inconsistency. A training copy must not be presented as an official legal text.
- **Third-party and non-legislative material:** exclude repository software, XSLT, DTD, website interface text, logos/marks, external links, third-party material, personal information and any item not clearly within the federal-law reproduction scope. Do not ingest case-law or administrative decisions merely because the Order mentions them; conduct a separate item-level scope and privacy review.
- **Jurisdiction:** this candidate is federal only. Do not infer rights for provincial/territorial statutes, municipal bylaws, provincial court rules, foreign legislation or CanLII content.
- **Language and duplication:** English/French texts are separate language records. Preserve language metadata, cross-language IDs and amendment history; deduplicate exact duplicates without collapsing bilingual or legally distinct versions.

## Proposed future screening boundary

If later approved, limit an initial pilot to a small, pinned subset of current federal Acts and Regulations from the official English/French XML trees, with each document matched to the live Justice Laws index and the Open Government Portal licence record. Exclude the `Court/` directory, all ambiguous/stale files, point-in-time archives, repealed instruments, non-legislative repository assets and unverified annual-statute material. Preserve source XML, parsed text, metadata, checksums and parent-document lineage separately. No such pilot is authorised by this audit.

## Disposition

**CONDITIONAL — high-priority bounded federal legal-text candidate.** The Reproduction of Federal Law Order and Open Government Licence 2.0 provide strong reuse evidence for the covered federal enactments/consolidations and specified federal court/tribunal decisions. Final approval still requires legal interpretation of the intended ML workflow, exact file-scope verification, stale-file exclusion, privacy/third-party screening, version pinning, bilingual provenance and accuracy controls.

## Actions not taken

No repository clone, API call, XML download, FTP access, sample, corpus inventory, account action, permission request, licence acceptance, acquisition, processing, split assignment or training occurred. This is a documentation-only rights and provenance audit.

## Official and primary evidence

- Justice Laws Website FAQ: https://laws.justice.gc.ca/eng/FAQ/
- Reproduction of Federal Law Order (SI/97-5): https://laws-lois.justice.gc.ca/eng/regulations/SI-97-5/FullText.html
- Justice Canada Important Note — official status and reproduction: https://www.laws-lois.justice.gc.ca/eng/ImportantNote/
- Justice Laws XML data dictionary: https://laws-lois.justice.gc.ca/eng/XML/index.html
- Open Government Portal — XML index: https://open.canada.ca/data/en/dataset/eb0dee21-9123-4d0d-b11d-0763fa1fb403
- Open Government Portal — bulk XML: https://open.canada.ca/data/en/dataset/ff56de85-f8b9-4719-8dff-ecf362adf0af
- Open Government Portal — WEB XML: https://open.canada.ca/data/en/dataset/2f4bb174-b2e7-4fb2-a7a1-a313507acbc6
- Open Government Portal — point-in-time XML: https://open.canada.ca/data/en/dataset/4d277b82-c4af-4431-b31d-48fcece6dd8a
- Open Government Licence – Canada, version 2.0: https://open.canada.ca/en/open-government-licence-canada/
- Justice Canada XML repository: https://github.com/justicecanada/laws-lois-xml
- Repository issue #12 — maintainer confirms OGL 2.0: https://github.com/justicecanada/laws-lois-xml/issues/12
- Repository issue #10 — stale provincial court-rule files: https://github.com/justicecanada/laws-lois-xml/issues/10
