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
