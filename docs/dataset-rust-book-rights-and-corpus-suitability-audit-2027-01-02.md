# The Rust Programming Language Book Rights and Corpus-Suitability Audit — 2027-01-02

## Scope
Research-only screening of the official Rust Book as a possible English programming-language and systems-engineering prose source. This audit covers the book repository's authored text, not Rust source code, third-party projects, external resources or community discussions.

## Source identity and provenance
- Official book: https://doc.rust-lang.org/book/
- Source repository: https://github.com/rust-lang/book
- The repository contains the book's source chapters and build materials.
- The repository's COPYRIGHT file states that the repository is licensed under Apache License 2.0 or MIT, at the user's option. It also notes contributor-retained copyright and that individual files may carry explicit notices.
- The Rust project's general licensing page says official projects are generally dual-licensed Apache 2.0 and MIT, while directing readers to each repository for specific licensing.
- Pin a stable book release or immutable commit; preserve chapter path, canonical URL, revision, hash, language, title, section hierarchy and retrieval date.

## Rights evidence
- The book repository's explicit dual-licence notice is strong evidence for repository-authored content, subject to per-file notices and third-party exclusions.
- Apache 2.0 and MIT permit broad reuse and modification subject to their respective notice, attribution and disclaimer conditions.
- The repository notes contributor-retained copyright. The exact contribution and file history remains relevant where content carries special notices.
- Rust's official licensing page warns that third-party logos may be separately copyrighted/trademarked and are not necessarily covered by the general project licence.
- Examples may discuss or reproduce external crates, specifications, quotations, code or assets. Do not assume those are cleared by the book's repository licence.
- Obtain legal review for commercial LLM training, resulting model/checkpoint distribution and applicable international rights before acquisition.

## Corpus suitability
The book provides coherent English explanations of ownership, borrowing, lifetimes, types, traits, generics, error handling, concurrency, testing, unsafe abstractions and systems programming. This is useful for programming and software-engineering terminology.

Controls:
- Pin exact book edition/revision; concepts and examples evolve between editions.
- Exclude code blocks, code listings, exercises, diagrams, screenshots, logos and externally sourced material unless separately cleared.
- Exclude community translations unless separately rights-reviewed; this candidate is English-only.
- Exclude linked external crate documentation, issue discussions, forum posts and user-generated content.
- Preserve chapter/section provenance and remove repeated navigation/build boilerplate under a documented transformation policy.
- Deduplicate shared concepts against Go, Python and other programming-language documentation.

## Operational gates
1. Obtain legal review of Apache-2.0/MIT use for commercial LLM training and model/checkpoint distribution.
2. Pin immutable book revision and exact English chapter allowlist.
3. Record per-chapter source path, hash, URL, licence evidence, copyright notices and retrieval date.
4. Review per-file notices, contributor history and third-party inclusions.
5. Preserve required licence/notice/disclaimer material and attribution.
6. Exclude code, exercises, diagrams, logos, translations and external linked works unless separately cleared.
7. Validate edition consistency, extraction, duplicates and technical accuracy.

## Disposition
**HIGH-PRIORITY CONDITIONAL candidate for a narrowly allowlisted English Rust Book prose subset; HOLD acquisition/training pending per-file provenance and legal review of commercial LLM-training/model-weight scope.**

No chapters were enumerated, downloaded, sampled, extracted or retained. No licence was accepted and no provider was contacted.

## Official references
- The Rust Programming Language: https://doc.rust-lang.org/book/
- Official book source repository: https://github.com/rust-lang/book
- Repository COPYRIGHT: https://github.com/rust-lang/book/blob/main/COPYRIGHT
- Rust licensing policy: https://rust-lang.org/policies/licenses/

Preliminary source screening only; not legal advice or final rights clearance.


## Official Rust licensing-policy clarification recheck — 2027-01-02

The current Rust licensing policy states that the Rust Programming Language and official projects, including the website, are generally dual-licensed under Apache 2.0 and MIT, and directs users to each project's GitHub repository for project-specific details. It explicitly warns that third-party logos may have separate copyright/trademark status; the policy page itself attributes its icons to Freepik under CC BY 3.0.

This is consistent with the book repository's own COPYRIGHT evidence, but the general policy is not a substitute for the exact book repository revision, file notices or third-party-content review. It also must not be generalized to every Rust documentation project: the Rust Reference, Rust Book, Cargo Book, rustdoc guide and standard-library documentation have distinct repositories/builds and need separate source pins. The Rust compiler repository's release tag does not pin the Book repository or its generated website.

**Disposition unchanged: HIGH-PRIORITY CONDITIONAL / acquisition and training HOLD.** The exact Book commit/build and per-chapter provenance remain to be pinned. No chapters, code, images or assets were downloaded or sampled.

Official reference: https://rust-lang.org/policies/licenses/ (general dual-licence policy and third-party-logo exception).
