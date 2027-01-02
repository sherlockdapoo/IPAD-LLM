# PostgreSQL Official Documentation Rights and Corpus-Suitability Audit — 2027-01-02

## Scope
Research-only screening of the official PostgreSQL manual as a possible English technical-text source covering relational databases, SQL, transactions, query planning, indexing, administration, concurrency, data types and client interfaces. This audit concerns the official manual only, not third-party extensions, mailing lists, forums, wiki content, external books or user submissions.

## Source identity and provenance
- Official documentation: https://www.postgresql.org/docs/
- Official legal notice: https://www.postgresql.org/docs/current/legalnotice.html
- Official project licence: https://www.postgresql.org/about/licence/
- The manual's preface describes it as official PostgreSQL documentation written by PostgreSQL developers and other volunteers in parallel with software development.
- The official documentation is versioned by PostgreSQL release. Pin a supported stable major/minor release and immutable source revision; do not mix current, development and historical manuals.
- Preserve exact version, section path, canonical URL, source revision, page hash, language, title, copyright/licence notice and retrieval date.

## Rights evidence
- PostgreSQL's official licence page states that the PostgreSQL License permits use, copying, modification and distribution of the software and its documentation for any purpose, without fee or written agreement, provided the copyright notice and licence paragraphs appear in all copies.
- The official manual legal notice identifies copyright portions held by the PostgreSQL Global Development Group and The Regents of the University of California and reproduces the conditions, disclaimer and warranty disclaimer.
- The Open Source Initiative identifies PostgreSQL as an approved permissive licence. The project describes it as similar to BSD and MIT.
- This is strong official evidence for reuse of PostgreSQL-authored documentation subject to preserving all required notices and disclaimers. It does not establish rights in every third-party quotation, linked work, external diagram, package documentation, trademark or embedded asset.
- Legal review remains necessary for the proposed commercial-capable LLM training use, derived-corpus handling and model/checkpoint distribution, including applicable jurisdictional questions.

## Corpus suitability
The manual provides coherent technical prose on SQL syntax and semantics, relational modelling, transactions, constraints, query planning, indexes, concurrency control, replication, backup, administration, extensions and client programming. It is potentially useful for database, data-engineering and software-development knowledge.

Controls:
- Use only a pinned supported release; label version-specific material and avoid mixing incompatible manuals.
- Prefer explanatory prose and conceptual descriptions. Treat SQL examples, command snippets, code, tables, diagrams and reference syntax as separate content classes; exclude them from a prose-only subset unless separately approved and processed with explicit provenance.
- Exclude externally linked standards, third-party extensions, external articles, user/community content and separately licensed assets unless independently cleared.
- Review embedded citations and quoted third-party material at page/section level.
- Deduplicate repeated content across PostgreSQL releases and overlapping SQL/database documentation sources.
- Preserve section hierarchy and version metadata so technical statements remain attributable to the correct release.

## Operational gates
1. Obtain legal review of the official PostgreSQL License for commercial LLM training, derived-corpus retention and downstream model/checkpoint distribution.
2. Pin one supported stable release and immutable source revision.
3. Build an exact English section allowlist; record canonical URLs, source paths, hashes, version, copyright notice and retrieval date.
4. Preserve all required copyright and licence paragraphs and disclaimers in the source manifest/attribution records.
5. Exclude third-party, trademarked, linked and user-generated content unless separately cleared.
6. Validate extraction, code/example treatment, version consistency, duplicates and technical accuracy.

## Disposition
**HIGH-PRIORITY CONDITIONAL candidate for a narrowly allowlisted English PostgreSQL-authored manual subset; HOLD acquisition/training pending exact-section provenance and legal review of commercial LLM-training/model-weight scope.** The official documentation licence is unusually clear and expressly covers documentation, but it is not a blanket clearance for embedded third-party material.

No documentation pages were enumerated, downloaded, sampled, extracted or retained. No licence was accepted and no provider was contacted.

## Official references
- PostgreSQL Documentation: https://www.postgresql.org/docs/
- PostgreSQL Legal Notice: https://www.postgresql.org/docs/current/legalnotice.html
- PostgreSQL Licence: https://www.postgresql.org/about/licence/
- PostgreSQL documentation preface and structure: https://www.postgresql.org/docs/current/preface.html
- Open Source Initiative — PostgreSQL License: https://opensource.org/license/postgresql

Preliminary source screening only; not legal advice or final rights clearance.


## PostgreSQL 19 legal-notice recheck — 2027-01-02

The versioned PostgreSQL 19 manual's own Legal Notice page was opened directly. It identifies copyright portions held by the PostgreSQL Global Development Group and The Regents of the University of California and expressly grants permission to use, copy, modify and distribute both the software and its documentation for any purpose, provided the copyright notice, licence paragraph and following disclaimer/warranty paragraphs are retained. The page is under the PostgreSQL 19 documentation tree and labels that version as current in the reviewed page.

This confirms that the PostgreSQL License is expressly intended to cover the manual, not merely the database software. It strengthens the official-documentation rights evidence for a carefully allowlisted PostgreSQL 19 manual subset. It does not clear embedded third-party quotations, linked standards, extensions, externally sourced assets or trademarks. The documentation source/build and page-to-SGML mapping still need to be pinned and checked before acquisition.

**Disposition unchanged: HIGH-PRIORITY CONDITIONAL / acquisition and training HOLD pending exact-section provenance and legal review of commercial training/model-weight scope.** No manual pages or assets were downloaded or sampled.

Official versioned reference: https://www.postgresql.org/docs/19/legalnotice.html
