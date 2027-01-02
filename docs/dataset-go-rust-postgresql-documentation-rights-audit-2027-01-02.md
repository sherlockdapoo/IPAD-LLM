# Go, Rust and PostgreSQL documentation source audit — 2027-01-02

This audit pins current release-source metadata for three technical-documentation candidates. It is metadata-only; no documentation page, code example, package payload or corpus text was retrieved. All three candidates remain CONDITIONAL and NOT APPROVED.

## Source 458 — Go documentation (go1.27.5)

Official Go Release History identifies Go 1.27.5 as the latest stable patch release at this review date, released 2026-12-08. Go 1.28 is still a draft and is expected in February 2027.

- Repository: `golang/go`
- Tag: `go1.27.5`
- Commit: `f5502b774a978526436e7e00b1ddcdd37467d183`
- Commit date: 2026-12-08T16:43:44Z
- Root LICENSE blob: `2a7cf70da6e498df9c11ab6a5eaa2ddd7af34da4` (1,453 bytes)
- `doc/go_spec.html`: blob `1234e9aa3748798273e06b66eca9174fcfebbf1d` (296,253 bytes)
- `doc/go_mem.html`: blob `8db7d65e7342a81a6127b4519ad77d5b6fa666a5` (27,268 bytes)
- `doc/asm.html`: blob `5db13905e3e50e3cb0913fdfa36ddf242b1341de` (37,346 bytes)

The release repository tree contains numerous separately licensed vendored components and third-party files. A repository-wide scrape is not acceptable. A future candidate should be limited to explicitly allowlisted official Go language/specification prose and selected standard-library documentation after page-to-source mapping. Exclude vendored source, examples/code unless separately approved, images, external links and third-party content. The root LICENSE blob is pinned but its exact scope over every generated/site page and vendored component has not been independently reconciled here.

**Status: CONDITIONAL / NOT APPROVED.** Remaining work: verify exact licence scope for the selected documentation files, trace contributors and third-party excerpts, pin the Go website build separately from the source repository, and obtain legal review for LLM training/model-weight distribution.

## Source 459 — Rust documentation (1.101.0)

The official Rust Release Announcements page lists Rust 1.101.0 as released 2026-12-24.

- Repository: `rust-lang/rust`
- Tag: `1.101.0`
- Annotated tag object: `cfbec056cdf4b17b769577b37d38d1d6be234a55`
- Tagger date: 2026-12-24T14:03:28Z
- Target commit: `4fe83d837d4fb63f0c49e9bf5c74ea07cb8ced25`
- Commit date: 2026-12-22T21:43:38Z
- Root COPYRIGHT blob: `4dad74f234eaaaa3c311ca031216e16fc9c4e940` (1,571 bytes)
- Example rustdoc guide source: `src/doc/rustdoc/src/how-to-write-documentation.md`, blob `8994c01f82486c319aaae9a5e1210389e25ab9e3` (10,101 bytes)
- The tree also lists separately licensed components, including compiler-builtins and rust-analyzer assets. The recursive tree response was truncated, so the displayed nested licence list is not exhaustive.

The Rust documentation site is a multi-repository product. The `rust-lang/rust` tag pins rustdoc guide and standard-library source, but does not by itself pin the separate Rust Reference, Rust Book, Cargo Book or other independently maintained documentation repositories. Do not treat the single Rust compiler tag as a complete Rust documentation snapshot. Each separate repository/build requires its own source commit and licence audit.

**Status: CONDITIONAL / NOT APPROVED.** Remaining work: select exact sub-projects (rustdoc, Reference, Book, Cargo Book or standard library) separately; pin each repository/build; trace third-party content and examples; reconcile root COPYRIGHT and nested licences; legal review for training/model-weight distribution.

## Source 460 — PostgreSQL documentation (19.0)

The official PostgreSQL documentation site lists version 19 as current, released 2026-11-19. The official press FAQ identifies the PostgreSQL License and says commercial use is permitted without a fee.

- Repository: `postgres/postgres`
- Tag: `REL_19_0`
- Commit: `5c839a2a08b9b87a349be97371fac6c5a2873b10`
- Commit date: 2026-11-16T20:02:58Z
- Root COPYRIGHT blob: `0a397648dcd3c2177acc58bd7daecd11ad64be62` (1,198 bytes)
- Documentation source tree: `doc/src/sgml/`
- Example source file `doc/src/sgml/acronyms.sgml`: blob `2f906e9f018d9f098e6ab0ff0e6fea318f26e4bd` (21,022 bytes)

The documentation source is versioned with the server repository, but the generated manual build, translations, images and externally referenced material require separate provenance. Do not include third-party images or linked documentation by default. Code samples and command output should be a separate allowlist rather than silently mixed with prose.

**Status: CONDITIONAL / NOT APPROVED.** Remaining work: pin the generated documentation build and any translations; map proposed pages to SGML sources; inspect page-level/third-party notices and image provenance; preserve PostgreSQL attribution and licence notices; legal review for training/model-weight distribution.

## Common constraints

- These are documentation candidates, not permission to acquire or train.
- No source pages, examples, package contents, manuals or datasets were downloaded or sampled in this audit.
- No source-specific subset or page allowlist has been approved.
- Do not scrape entire repositories or documentation sites. Exclude code, images, logos, external links and third-party content unless separately reviewed.
- Preserve exact version, source commit, documentation build, file blobs, attribution, licence and third-party provenance in any later source manifest.
- No source is approved for acquisition or training.


## Primary official references

- Go [release history](https://go.dev/doc/devel/release), [Go 1.27 release notes](https://go.dev/doc/go1.27), and [go1.27.5 source tag](https://github.com/golang/go/tree/go1.27.5).
- Rust [official release announcements](https://blog.rust-lang.org/releases/) and [1.101.0 source tag](https://github.com/rust-lang/rust/tree/1.101.0).
- PostgreSQL [current documentation versions](https://www.postgresql.org/docs/), [PostgreSQL 19 release announcement](https://www.postgresql.org/about/news/postgresql-19-released-3449/), [licence/version FAQ](https://www.postgresql.org/about/press/faq/) and [REL_19_0 source tag](https://github.com/postgres/postgres/tree/REL_19_0).
