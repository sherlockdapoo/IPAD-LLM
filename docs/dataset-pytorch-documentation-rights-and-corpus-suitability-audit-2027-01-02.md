# PyTorch Documentation Rights and Corpus-Suitability Audit — 2027-01-02

## Scope
Research-only screening of the official PyTorch documentation as a possible English technical-prose source for IPAD LLM. This audit does not authorise access to bulk exports, downloading, acquisition, processing or training.

## Source identity and provenance
- Primary documentation site: https://docs.pytorch.org/docs/stable/
- Main project: https://github.com/pytorch/pytorch
- Documentation website source repository: https://github.com/pytorch/docs
- The official PyTorch documentation guide explains that Python documentation is generated from source in the main PyTorch repository and copied into the documentation site repository; the served documentation is versioned and distinguishes stable from unstable API material.
- Keep each release line and documentation snapshot separate. Do not silently combine stable, main/nightly, historical or archived pages. Preserve canonical page URL, release/version, retrieval timestamp, page title, section hierarchy and any page-level attribution or copyright notice.

## Rights evidence
- The PyTorch documentation website source repository has a repository-level BSD 3-Clause licence file. Its README states that the repository contains the generated website source for PyTorch documentation and that documentation is BSD licensed.
- PyTorch governance says contributions generally use the 3-Clause BSD project licence, but individual contributors retain copyright in their contributions and exceptions can be approved for alternative licences.
- The main PyTorch project identifies a BSD-style project licence, while its current package metadata lists a composite set of licences for bundled components. The package's dependency/licence inventory must not be mistaken for a blanket licence for every documentation page or embedded work.
- BSD 3-Clause conditions include retaining copyright/licence notices and disclaimer, and prohibiting use of copyright-holder or contributor names for endorsement without permission.
- The reviewed notices do not expressly address commercial LLM training, model weights, memorisation or dataset redistribution. Legal review is required before any acquisition or training decision, including the interaction between source licence permissions and applicable rights outside the United States.

## Corpus suitability
Potentially useful English prose includes stable conceptual documentation for tensors, autograd, modules, optimisers, neural-network layers, data loading, distributed training, compilation, serialization and reproducibility. This material is technically relevant to the project's PyTorch implementation and may provide precise framework terminology.

However:
- API reference pages are version-sensitive; preserve version labels and avoid mixing incompatible release semantics.
- Generated documentation may incorporate docstrings and material contributed by different authors. Confirm the source file's licence/provenance for any proposed page.
- Exclude or separately rights-review embedded third-party quotations, externally sourced diagrams, images, videos, logos, linked documents and examples copied from other projects.
- Exclude executable code blocks, notebooks, tutorial repositories and sample projects from this prose candidate unless separately assessed under their own file-level terms.
- Exclude forum posts, issue comments, user submissions and external linked content.
- Avoid unstable/nightly pages for a stable baseline corpus; if ever considered, preserve the exact revision and unstable status.

## Operational and quality gates
Before any future acquisition:
1. Obtain legal review of commercial LLM training and resulting model/checkpoint use under the exact licence and applicable jurisdiction.
2. Pin a stable PyTorch release and immutable documentation-source revision.
3. Build an allowlist of exact English pages and source files, with hashes, canonical URLs, copyright/licence evidence and contributor/third-party provenance.
4. Keep code, examples, tutorials, images, diagrams, notebooks and externally sourced material out of the prose corpus unless independently cleared.
5. Preserve attribution, licence notices, version, retrieval date and change history.
6. Check duplicates against Python, NumPy, JAX, scikit-learn and other already-screened technical documentation; do not assume repeated API definitions are independent training value.
7. Validate text extraction, navigation artefacts, generated boilerplate, stale API references and cross-release duplication before any dataset design.

## Disposition
**HIGH-PRIORITY CONDITIONAL candidate for a narrowly allowlisted English stable PyTorch conceptual-documentation subset; HOLD acquisition and training pending exact-page provenance and legal review of commercial LLM-training/model-weight scope.**

The repository-level BSD 3-Clause evidence is promising but is not blanket clearance for every generated page or embedded component. No pages were bulk-enumerated, downloaded, extracted, sampled or retained during this audit. No licence was accepted and no provider was contacted.

## Official references reviewed
- PyTorch stable documentation: https://docs.pytorch.org/docs/stable/
- PyTorch documentation contribution guide and documentation-source explanation: https://docs.pytorch.org/docs/main/community/contribution_guide.html
- PyTorch documentation site repository README: https://github.com/pytorch/docs/blob/site/README.md
- PyTorch documentation site repository licence: https://github.com/pytorch/docs/blob/site/LICENSE.md
- PyTorch governance and contributor copyright/licensing policy: https://docs.pytorch.org/docs/stable/community/governance

This is a preliminary source-screening record, not legal advice or final rights clearance.


## Stable release, source-of-truth and licence recheck — 2027-01-02

The official PyTorch install selector identifies **2.16.0** as the stable release and says the latest stable release requires Python **3.11 or later**, matching IPAD LLM's Python 3.11 minimum. The versioned 2.16 contribution guide explains that Python documentation is generated from Python source using Sphinx; generated HTML is copied into the documentation website repository and served from there. The website repository README explicitly says it is automatically generated and directs documentation changes to the source code, not the generated site repository. Therefore, the website's `site` branch is a rendered output, not the authoritative source revision for a future corpus.

The generated documentation repository (`pytorch/docs`, `site` branch) states that its documentation is BSD licensed. Its `LICENSE.md` has blob SHA **`673979d2603334305cf4e308a63ac485555492ca`** and contains BSD 3-Clause, with copyright attribution to Facebook Inc (2018). Its README has blob SHA **`f304eb5237fa36764ab85cf2881ceea3dddeb026`** and explicitly describes the repository as automatically generated website source. The 2.16 contribution guide's footer attributes the documentation to PyTorch Contributors.

At the PyTorch source tag `v2.16.0`, read-only metadata inspection returned:

- `pyproject.toml` blob SHA **`31c8b33a17b17d06038f2afa089912485bd634de`**; it declares `requires-python = ">=3.11"` and a composite licence expression for the package and bundled components.
- Root `LICENSE` blob SHA **`c23172f7aff0254e4f0f163fb2e6e355cbaec5f4`**.
- Root `NOTICE` blob SHA **`6effb8b5d70709f90835f2f5d646352fd77b6943`**; the file begins with third-party software attribution sections. Its individual entries have not been reconciled against documentation pages.

The PyTorch governance page says contributors retain copyright in their contributions as independent works, that code contributions are generally made under the 3-Clause BSD Project License, and that maintainers may approve alternative open licences by exception. Consequently, the generated site's BSD 3-Clause licence is promising but not a blanket clearance for every generated page, docstring, example or embedded work. The root package's composite licence expression and NOTICE must not be misrepresented as the documentation licence; they relate to the package's source/bundled components and need separate scope analysis.

**Boundary refinement:** any future candidate must be a narrowly allowlisted set of stable 2.16.0 conceptual pages, traced back to exact Python source/docstring locations at the `v2.16.0` source revision. Exclude unstable/nightly APIs, tutorials/notebooks, executable code, images, diagrams, videos, external links, forum content and third-party material unless separately cleared. Preserve page title, release, source file/symbol, contributor/file notices, docs build identity, canonical URL and retrieval timestamp. The tag is recorded here, but the exact source commit SHA and per-page source-file hashes have not yet been assembled; no page is approved.

This is metadata/provenance research only. No PyTorch documentation pages were bulk-enumerated, downloaded, extracted, sampled or retained; no source file was acquired for training. No licence was accepted and no provider was contacted. The candidate remains **HIGH-PRIORITY CONDITIONAL**, with page-level provenance and LLM training/model-weight legal review still open.

Additional official evidence:
- [PyTorch stable install selector](https://docs.pytorch.org/get-started/) — stable 2.16.0 and Python >=3.11.
- [PyTorch 2.16 contribution guide](https://docs.pytorch.org/docs/2.16/community/contribution_guide.html), especially its documentation-generation explanation.
- [Generated documentation repository README](https://github.com/pytorch/docs/blob/site/README.md) and [site BSD 3-Clause licence](https://github.com/pytorch/docs/blob/site/LICENSE.md).
- [PyTorch governance](https://docs.pytorch.org/docs/stable/community/governance) — contributor copyright retained; BSD 3-Clause generally used for code contributions; alternative licences possible by exception.
- [PyTorch source `pyproject.toml` at v2.16.0](https://github.com/pytorch/pytorch/blob/v2.16.0/pyproject.toml), plus [LICENSE](https://github.com/pytorch/pytorch/blob/v2.16.0/LICENSE) and [NOTICE](https://github.com/pytorch/pytorch/blob/v2.16.0/NOTICE).


## 2027-01-02 PyTorch v2.16.0 source-tag pin

A read-only Git reference lookup now resolves the official PyTorch source tag `v2.16.0` directly to commit **`27e20e8715c941909a0fabc8d9efb408936a04b1`**. The commit is dated 2026-12-11T19:31:21Z and has tree SHA `ce6ce77aab9f54f6975b4449b434bca1fdc40ecf`. This closes the previously open top-level source-tag SHA question for the 2.16.0 release.

This does **not** complete the page-to-source provenance work. Exact Python source/docstring paths and hashes for each candidate documentation page remain unassembled, and contributor/third-party notices still require page-level review. The generated `pytorch/docs` site branch remains output rather than the source of truth; the source release tag must be used as the immutable anchor, with the corresponding generated documentation build identity recorded separately.

No source files or documentation pages were retrieved in this tag-pin step; only Git reference and commit metadata were inspected. No candidate page is approved. Disposition remains HIGH-PRIORITY CONDITIONAL / HOLD pending per-page source mapping, notices and legal review of LLM training/model-weight scope.
