# Go Documentation Rights and Corpus-Suitability Audit — 2027-01-02

## Scope
Research-only screening of official Go language documentation for English technical prose. This covers Go-authored documentation in the official Go source repository, not third-party packages, external sites, discussion forums or user submissions.

## Source identity and provenance
- Official documentation: https://go.dev/doc/
- Canonical source repository: https://go.googlesource.com/go
- The repository contains documentation source under `doc/` and related documentation assets.
- The Go project states that it is distributed under a BSD-style licence. The repository README says source files are distributed under the BSD-style licence in `LICENSE`, unless otherwise noted.
- The repository's contributor guidance specifies copyright headers and notes that files carry their own copyright year and licence reference.
- Pin a stable Go release tag or immutable source revision. Preserve page URL, source path, language, title, section hierarchy, revision, file hash and retrieval date. Do not combine tip documentation with stable release material.

## Rights evidence
- The official Go project identifies a BSD-style project licence; exact documentation source files must still be checked for exceptions and notices.
- BSD-style terms generally permit redistribution and modification subject to retaining notices, conditions and disclaimers, and prohibiting unauthorised endorsement.
- The Go README explicitly identifies the Gopher artwork as separately licensed under Creative Commons Attribution 4.0. This demonstrates that repository-wide licence assumptions do not cover every asset.
- Documentation may contain third-party examples, quotations, diagrams, logos, package references or links. Those components require separate rights review.
- Legal review is required before acquisition/training, including commercial LLM-training and model/checkpoint distribution in applicable jurisdictions.

## Corpus suitability
Potentially useful English prose includes Go language concepts, package/module management, concurrency, memory model, testing, toolchain behaviour, compiler/runtime concepts, security and compatibility guidance.

Controls:
- Prefer stable conceptual prose and stable release documentation; avoid rapidly changing tip material unless revision-pinned and labelled.
- Exclude code examples, test fixtures, generated source, images, logos, diagrams and externally linked content unless separately cleared.
- Exclude issue trackers, code reviews, mailing lists, forums and user-generated material.
- Preserve distinctions between Go specification text, Go project documentation and third-party standards or specifications linked from pages.
- Deduplicate repeated material across Go releases and against Rust/Python technical documentation.

## Operational gates
1. Obtain legal review of exact documentation-file rights for commercial LLM training and downstream model/checkpoint use.
2. Pin immutable stable source revision and allowlist exact English prose pages.
3. Record file hashes, canonical URLs, source paths, notices, licence evidence and retrieval timestamps.
4. Exclude separately licensed artwork and third-party content.
5. Preserve BSD notices, disclaimers and attribution as required.
6. Validate extraction, code-block removal, version consistency and duplicate overlap.

## Disposition
**HIGH-PRIORITY CONDITIONAL candidate for a narrowly allowlisted English Go-authored conceptual-documentation subset; HOLD acquisition/training pending file-level licence/provenance checks and legal review of commercial LLM-training/model-weight scope.**

No pages were enumerated, downloaded, sampled, extracted or retained. No licence was accepted and no provider was contacted.

## Official references
- Go documentation: https://go.dev/doc/
- Go project: https://go.dev/project
- Canonical source repository README: https://go.googlesource.com/go/+/refs/heads/master/README.md
- Contributor guidance: https://go.dev/doc/contribute

Preliminary source screening only; not legal advice or final rights clearance.


## Official website licence clarification recheck — 2027-01-02

The current official Go copyright page makes the website-level distinction explicit: except where otherwise noted, Go site contents are licensed CC BY 4.0, while code is licensed under a BSD licence. This is more precise than relying only on the Go source repository's root BSD-style licence. It supports a potential CC BY 4.0 basis for Go-authored explanatory website prose, but the phrase "except as noted" and the separate code rule still require page/element-level checks. It does not automatically clear the Gopher image, diagrams, embedded third-party material, linked package documentation or external standards.

For any future subset, retain two separate provenance paths: (1) the rendered go.dev page and its site-level CC BY 4.0 notice; and (2) the exact source file/revision and any file-level notice. Do not treat a source-repository commit alone as a snapshot of the generated website. Exclude code and the Gopher image unless their separate licence and attribution requirements are deliberately handled.

**Disposition unchanged: HIGH-PRIORITY CONDITIONAL / acquisition and training HOLD.** No pages, source files, examples or assets were downloaded or sampled.

Official reference: https://go.dev/copyright (current page states CC BY 4.0 for site contents except as noted and BSD for code).
