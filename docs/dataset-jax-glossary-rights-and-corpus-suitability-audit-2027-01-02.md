# JAX Glossary of Terms — rights and corpus-suitability audit

**Audit date:** 2027-01-02  
**Source number:** 455  
**Scope:** The official JAX documentation glossary at `docs.jax.dev/en/latest/glossary.html`, its source file `docs/glossary.rst` in the `jax-ml/jax` repository, and the repository's Apache License 2.0. This audit excludes the broader JAX guides, notebooks, API reference, XLA documentation, external papers and third-party libraries.

## Executive disposition

**HIGH-PRIORITY CONDITIONAL candidate for English numerical-computing, automatic-differentiation, functional-programming, JIT-compilation, array-transformation and accelerator/distributed-computing terminology; HOLD acquisition/training pending exact-revision pinning, file-level provenance and legal review of model-training scope.**

The official JAX glossary defines a compact set of framework-specific and general systems terms: arrays, devices, CPU/GPU/TPU, functional programming, pure functions, JIT, jaxpr, primitives, pytrees, transformations, tracers, forward- and reverse-mode automatic differentiation (JVP/VJP), SPMD and XLA. These terms are useful for understanding how numerical functions are traced, transformed, compiled, differentiated, batched and executed across accelerators.

The JAX documentation is built from the official `jax-ml/jax` repository. The repository is licensed under Apache License 2.0, and the documentation configuration file carries an Apache 2.0 header. Apache 2.0 permits reproduction, derivative works and distribution subject to its conditions, including providing the licence, marking modified files, retaining notices and preserving applicable NOTICE material. The glossary page is maintained on a floating `latest` documentation route, so an exact source commit must be pinned before any future acquisition.

## Rights and provenance evidence

1. **Repository licence.** The official `jax-ml/jax` repository is identified as Apache-2.0 and contains the Apache License, Version 2.0. The glossary source file is part of the repository's `docs/` tree.
2. **Documentation source notice.** The JAX documentation configuration file `docs/conf.py` carries an Apache License 2.0 copyright header. This supports the repository licence as the baseline for the documentation source, subject to file-specific notices and third-party exclusions.
3. **Apache copyright grant.** Apache 2.0 grants a perpetual, worldwide, non-exclusive, no-charge, royalty-free, irrevocable copyright licence to reproduce, prepare derivative works, publicly display, publicly perform, sublicense and distribute the licensed work, subject to the licence conditions.
4. **Redistribution conditions.** Recipients must receive a copy of the licence; modified files must carry prominent notices stating that changes were made; applicable copyright, patent, trademark and attribution notices must be retained; and any required NOTICE attributions must be reproduced as specified.
5. **Third-party references.** Glossary entries link to external XLA documentation and other JAX materials. A link does not license the linked content. Exclude external OpenXLA/XLA documentation, papers, third-party packages and other linked resources unless independently reviewed and cleared.
6. **Branding and endorsement.** Apache 2.0 does not grant trademark rights to use JAX or Google marks to endorse a product. The JAX repository itself notes that JAX is a research project and not an official Google product. Exclude logos/branding and do not imply endorsement by JAX contributors or Google.
7. **Versioning and contribution provenance.** The documentation is continuously maintained and the `latest` URL can change. Pin the exact repository commit, source file path, documentation build/version and retrieval timestamp. Review any file-specific copyright or contributor notices at that revision.
8. **LLM-specific questions.** Apache 2.0 permits derivatives and distribution but does not expressly address LLM training, tokenisation, derived corpora or model-weight distribution. Legal review should confirm the intended use and notice requirements. No legal conclusion is made about model weights.

## Corpus suitability and quality

- The glossary is compact and highly focused on numerical computation and program transformation.
- It covers automatic differentiation, including forward-mode JVP and reverse-mode VJP; JIT compilation; function purity; tracing; jaxpr intermediate representation; primitives; pytrees; SPMD; device placement; CPU/GPU/TPU execution; and XLA.
- Several entries are explicitly JAX-specific. Preserve the framework namespace and avoid presenting JAX API meanings as universal definitions.
- Terms such as pure function, functional programming, device, GPU and TPU also have broader meanings. Preserve the source's own definition and distinguish generic meaning from JAX-specific semantics.
- The glossary is short, so its standalone token yield is likely modest. Its value is as a precision terminology supplement rather than a major text corpus.
- The page links to more detailed JAX guides for JVP/VJP, jaxpr, pytrees and XLA. Preserve those references as metadata, but do not ingest linked pages as part of this source audit.
- Pin the exact `docs/glossary.rst` revision; do not rely on a floating `latest` URL.
- Validate duplicate terms, cross-reference targets, version-specific API names and changes to JAX/XLA semantics.

## Candidate boundary

**Potential future candidate:** English glossary term labels and prose definitions from `jax-ml/jax/docs/glossary.rst`, pinned to an exact repository commit, with framework scope, cross-references, source path, commit SHA and retrieval timestamp retained.

**Exclude:** external XLA/OpenXLA pages, linked papers, third-party packages, images, logos, branding and any file-level content carrying a different licence.

## Operational and legal gates before any future acquisition

1. Pin the exact `jax-ml/jax` commit SHA and verify the glossary source file and its file-level notices at that revision.
2. Review the root Apache 2.0 licence and any applicable NOTICE or attribution files; preserve required notices and change records.
3. Extract only glossary prose and term labels; keep linked guides and external resources separate.
4. Preserve framework-specific scope, cross-references, exact source path, commit SHA, documentation version and retrieval timestamp.
5. Compare the pinned glossary against prior revisions and flag changes to API names and definitions.
6. Obtain legal review of commercial LLM training, text-and-data mining, transformations, derived dataset distribution and model-weight release under Apache 2.0.
7. Measure eligible term count and token yield only after separately approved acquisition and processing.

## Actions not taken

No repository clone, source-file retrieval, API call, bulk download, sample retention, account action, licence acceptance, permission request, acquisition, processing, tokenisation, source approval or split assignment occurred. The public glossary, repository directory listing, documentation configuration and repository licence pages were viewed for rights and suitability research only. No training, model/tokenizer, evaluation, application or infrastructure work occurred.

## Official sources reviewed

- JAX Glossary of Terms: https://docs.jax.dev/en/latest/glossary.html
- JAX glossary source: https://github.com/jax-ml/jax/blob/main/docs/glossary.rst
- JAX repository LICENSE: https://github.com/jax-ml/jax/blob/main/LICENSE
- JAX documentation configuration: https://github.com/jax-ml/jax/blob/main/docs/conf.py
- Apache License 2.0: https://www.apache.org/licenses/LICENSE-2.0
- JAX repository README: https://github.com/jax-ml/jax/blob/main/README.md

## Research conclusion

The official JAX Glossary is a **HIGH-PRIORITY CONDITIONAL** candidate for numerical-computing and ML-systems terminology. The documentation source is in a repository licensed under Apache 2.0, which permits derivative works and distribution subject to notice and attribution requirements. The glossary is concise, framework-specific and continuously updated; pin an exact revision and exclude linked third-party material and branding. Legal review remains necessary for model training and model-weight implications. No source is approved for acquisition or training.


## Source revision and provenance recheck — 2027-01-02

A read-only GitHub inspection identified candidate commit **`ab8adabb5f07b25d0aa2f0be1433efe4d2d1581c`**. At that commit:

- `docs/glossary.rst` has blob SHA **`0c36792ad1461f4824d0fe358cf12917ea8727a4`**. The same blob SHA was returned when the file was fetched from `main` during this review, so the inspected source content matched the floating branch at that time.
- Root `LICENSE` has blob SHA **`d645695673349e3947e8e5ae42332d0ac3164cd7`** and contains Apache License 2.0.
- `docs/conf.py` has blob SHA **`e9894072cb91a56560c2104d5260335c3a47ab67`** and carries an explicit Apache License 2.0 header.
- `README.md` has blob SHA **`bac7ffa43b5916a4df3960bc884d90083f3ba6fd`** and expressly describes JAX as a research project, not an official Google product. Do not imply Google endorsement or use branding for endorsement.
- A root `NOTICE` path lookup returned 404. This does not rule out nested or alternate attribution notices; the applicable repository tree and any NOTICE material still require inspection before redistribution.

The glossary source itself begins with the Sphinx glossary directive and term definitions; no explicit Apache header appears at the start of that file. The repository licence and documentation configuration provide the reviewed baseline, but retain the exact source path and check any file-level or contributor notices before any future use. The source file was retrieved read-only through GitHub to verify its blob identity and structure; it was not cloned, saved locally, transformed into a dataset or tokenised.

This pins a reproducible candidate source file but does not clear the linked OpenXLA/XLA documentation, papers, external guides or third-party libraries. Those remain outside the glossary boundary. The candidate remains **HIGH-PRIORITY CONDITIONAL**; Apache 2.0's permissions and conditions do not resolve LLM training or model-weight distribution. No acquisition or training approval is implied.

Pinned references:
- [JAX glossary source at inspected commit](https://github.com/jax-ml/jax/blob/ab8adabb5f07b25d0aa2f0be1433efe4d2d1581c/docs/glossary.rst)
- [JAX LICENSE at inspected commit](https://github.com/jax-ml/jax/blob/ab8adabb5f07b25d0aa2f0be1433efe4d2d1581c/LICENSE)
- [JAX documentation configuration at inspected commit](https://github.com/jax-ml/jax/blob/ab8adabb5f07b25d0aa2f0be1433efe4d2d1581c/docs/conf.py)
- [JAX README at inspected commit](https://github.com/jax-ml/jax/blob/ab8adabb5f07b25d0aa2f0be1433efe4d2d1581c/README.md)


## 2027-01-02 JAX glossary release-tag and tree-metadata reconciliation

The existing candidate main commit `ab8adabb5f07b25d0aa2f0be1433efe4d2d1581c` is confirmed as the current `main` head at this check (2027-01-02T08:05:55Z). Its commit message updates the pinned OpenXLA dependency to XLA commit `39bb7fba399237e5c6ab9b74945a8f5a98399a43`; this reinforces that external XLA/OpenXLA material remains a separate source and must not be pulled into the glossary corpus.

A versioned repository tag `jax-v0.9.0` resolves to commit `2de5b8b070b3cfb31c0cca5b8107d62574bddbd1` (2026-01-20T17:45:40Z). Git tree metadata comparison shows:

- `docs/glossary.rst` has the same blob SHA at the tag and current main: `0c36792ad1461f4824d0fe358cf12917ea8727a4` (4,587 bytes).
- Root `LICENSE` is also identical at both revisions: `d645695673349e3947e8e5ae42332d0ac3164cd7`.
- `docs/conf.py` differs between the tag and current main, so the documentation build configuration is not identical even though the glossary source file is.
- The complete current-main Git tree contains no path named `NOTICE` or `NOTICE.txt`. It does contain nested licence files at `jax/_src/third_party/scipy/LICENSE.txt`, `jaxlib/tools/LICENSE.txt` and `tests/third_party/scipy/LICENSE`. Their contents were not inspected and they are not presumed to apply to the glossary; they signal that the wider repository includes separately licensed components.

This provides a reproducible versioned candidate for the glossary file itself: the `jax-v0.9.0` tag and exact blob SHA. It is not asserted to be the latest stable JAX release because a complete tag/release inventory was not established. If the source is later approved, use the tag-pinned glossary blob, record the separate documentation build identity, and exclude XLA/OpenXLA and other linked or nested third-party content unless separately cleared.

Only Git ref, commit and tree metadata were inspected in this recheck; no source file or glossary content was retrieved. The candidate remains HIGH-PRIORITY CONDITIONAL / HOLD pending legal review of Apache 2.0 use for LLM training/model weights and source/third-party attribution.


## 2027-01-02 pinned JAX glossary history and AI-assistance metadata check

A read-only GitHub path-history query was run against `docs/glossary.rst` at the pinned JAX release commit `2de5b8b070b3cfb31c0cca5b8107d62574bddbd1`. The API returned 15 path-history records. None of the returned commit messages contained explicit AI-assistant/co-author markers matching Claude, Copilot, OpenAI, ChatGPT, Gemini, GPT or Anthropic. The visible history includes the initial glossary addition and subsequent documentation refactors, terminology additions and reference/heading corrections.

This is limited metadata evidence only. It does not prove AI tools were never used or establish complete contributor, translation or third-party provenance. The source remains an evolving documentation file with links to external XLA/OpenXLA and other materials; those linked sources are not covered merely because the glossary links to them. Retain the pinned glossary blob and release/build identity separately, and exclude external XLA/OpenXLA text, linked pages, logos, images and uncleared examples from any future text-only candidate.

**Disposition unchanged:** HIGH-PRIORITY CONDITIONAL / HOLD. Apache 2.0 remains the repository-level starting point subject to file-level and third-party notices; legal review is still needed for LLM training, tokenisation, derived-corpus and model-weight implications. No source approval or acquisition is implied. No glossary payload was acquired or processed.
