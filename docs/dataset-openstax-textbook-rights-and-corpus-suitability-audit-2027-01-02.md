

## Governance and traceability correction — 2027-01-02

**Authoritative project disposition (supersedes any earlier CONDITIONAL or EXCLUDE summary in this document): HOLD — NOT APPROVED FOR ACQUISITION OR TRAINING.** The OpenStax access/terms scope deviation recorded in the companion decision record remains unresolved by the project owner. No legal conclusion is made about whether any agreement was formed. No further OpenStax access, acquisition, processing or training is permitted unless and until the owner records a decision and the exact use is separately authorised. The book-level licence observations below are retained as historical evidence only; a CC BY 4.0 label alone does not clear the separate AI-use question or resolve the access incident.

# OpenStax textbook rights and corpus-suitability audit — 2027-01-02

**Disposition: CONDITIONAL candidate family only; no blanket OpenStax corpus approval.** OpenStax is a catalogue of individually licensed works, not a single uniformly licensed dataset. A small subset of books carries CC BY 4.0 notices that may be worth further review for general knowledge, mathematics and science. Other books are CC BY-NC-SA 4.0, and at least some individual books explicitly prohibit LLM training without prior written permission. Each book and edition must be independently reviewed.

## 1. Catalogue-level terms

The current OpenStax Terms of Use state that each individual work is licensed by its author under the Creative Commons licence associated with that work. The same terms reserve all other service content—such as logos, taglines, book covers, general site text and website design—to Rice University, except for textbook content and content licensed from other entities. The terms also allow additional terms for particular parts of the service.

Consequences:

- Do not treat the OpenStax site, catalogue or all textbooks as one CC BY corpus.
- The licence must be captured from the exact book's own preface/citation-and-attribution notice, not inferred from a site-wide footer or another book.
- Exclude OpenStax/Rice branding, book covers, site copy, and any separately licensed third-party material unless independently cleared.
- Preserve each book's title, edition, authors, publication/revision date, book URL, licence URL, attribution instructions and any additional AI-specific notice.

## 2. Representative book-level findings

These examples demonstrate why the catalogue needs an item-level allowlist.

| Book | Published licence/notice | Preliminary disposition |
|---|---|---|
| Principles of Economics 3e | CC BY 4.0; the book front matter specifies attribution on each redistributed page and identifies a Lumen Learning-derived section under CC BY 4.0. | CONDITIONAL candidate; third-party lineage and LLM/model-weight implications still require review. |
| College Algebra with Corequisite Support | CC BY 4.0; its preface says original OpenStax art is openly licensed with attribution. | CONDITIONAL candidate; verify third-party text/art and exact edition. |
| Introduction to Business | CC BY 4.0 notice in the book front matter. | CONDITIONAL candidate; exact edition and third-party content review required. |
| Principles of Data Science | CC BY-NC-SA 4.0; the page says commercial entities should contact OpenStax about art reuse. | HOLD for the current commercial model project unless written permission and licence compatibility are established. |
| Foundations of Information Systems | CC BY-NC-SA 4.0. | HOLD for the current commercial model project unless written permission and licence compatibility are established. |
| Medical-Surgical Nursing | CC BY-NC-SA; its current reuse notice expressly says the book may not be used for LLM training or ingested into LLM/generative-AI offerings without prior written permission. | EXCLUDE absent prior written permission; do not rely on the general CC notice to override the explicit AI restriction. |
| World History Volume 1, to 1500 | CC BY-NC-SA; its current reuse notice expressly says the book may not be used for LLM training or ingested into LLM/generative-AI offerings without prior written permission. | EXCLUDE absent prior written permission. |

The OpenStax general Terms of Use and each book's individual notice must be read together. The individual AI restriction is a material source-specific condition. This audit does not attempt to resolve the legal enforceability or hierarchy of any possible conflict between a Creative Commons licence and additional contractual terms; qualified legal review is required.

## 3. Attribution, third-party material and distribution

For CC BY 4.0 examples, the inspected book notices require attribution to OpenStax and the book's contributors, identify the book in citations, and specify a page-level attribution string when redistributing textbook content in digital or print form. Preserve those instructions in the source manifest and any future redistribution analysis. Attribution requirements for a model-training pipeline and for distributing model weights need separate legal review; do not assume a training corpus can discard the source notices.

The Economics 3e front matter identifies a section derived from a Lumen Learning work under CC BY 4.0. This demonstrates that individual source lineage can exist inside an otherwise OpenStax-authored book. Other books may contain third-party images, figures, excerpts, tables or assessment materials. Do not ingest these as part of a broad book scrape. A future allowlist would need section/asset-level provenance and an exclusion policy for material whose licence or source is not verified.

## 4. Corpus suitability

Potential value is introductory and intermediate educational exposition, including mathematics and economics. It is not a substitute for current technical documentation or a balanced general-knowledge corpus. Book content can contain dated examples, pedagogical exercises, assessment questions, figures and third-party materials. Any future selection should focus on explanatory prose and worked examples only where their specific licence and provenance are clear; exclude covers, images, answer keys, assessments and external content unless separately cleared.

OpenStax pages are web-based and may be updated with errata. A stable acquisition proposal must pin the exact book edition/revision and preserve the page-level citation and licence snapshot. Do not mix editions silently.

## 5. Required gates before any acquisition

1. Select exact book titles and editions individually; do not approve the OpenStax catalogue as a whole.
2. Capture the exact current licence and AI-specific notice for every selected book and relevant section.
3. Identify third-party-derived passages, figures, images, tables and assessments; exclude anything without compatible documented rights.
4. Review CC BY 4.0 attribution/change-indication obligations and any model-weight distribution implications.
5. Exclude CC BY-NC-SA books from the current commercial model project unless written permission and legal clearance are obtained.
6. Exclude books with explicit LLM-training prohibitions unless prior written permission is obtained.
7. Define a narrow prose-only scope and verify version, page/section identity and provenance before any separately approved processing.
8. Obtain project-owner approval for each exact book/edition and subset. No source is approved by this audit.

## 6. Non-actions and status

- No full textbook, chapter, bulk export or textbook corpus was downloaded or processed.
- Only the official Terms of Use, individual book page-level citation/reuse notices and one book's front-matter licence page were reviewed; no book text was systematically sampled or extracted.
- No account, separate licence agreement, permission form or download was used; no provider was contacted and no permission was requested. However, the current Terms of Use state that access/use of the service constitutes acceptance of the agreement. OpenStax pages were accessed during this audit without separate user approval. This may constitute acceptance under the posted terms and is recorded as a scope deviation; no further OpenStax access will occur until the user decides how to proceed.
- No dataset was approved, acquired, sampled, tokenised, split or used for training.

**Final disposition:** OpenStax CC BY 4.0 books are a potentially useful but conditional source family. CC BY-NC-SA and explicit no-LLM books are excluded/held under current project policy. No blanket catalogue reuse is authorised.

## Primary official evidence

- OpenStax [Terms of Use](https://openstax.org/tos).
- [Principles of Economics 3e](https://openstax.org/books/principles-economics-3e/pages/preface) and its [official PDF front matter](https://assets.openstax.org/oscms-prodcms/media/documents/Economics3e-WEB_AObkTqf.pdf).
- [College Algebra with Corequisite Support](https://openstax.org/books/college-algebra-corequisite-support/pages/preface).
- [Principles of Data Science](https://openstax.org/books/principles-data-science/pages/preface).
- [Foundations of Information Systems](https://openstax.org/books/foundations-information-systems/pages/preface).
- [Medical-Surgical Nursing reuse notice](https://openstax.org/books/medical-surgical-nursing/pages/15-introduction).
- [World History Volume 1 reuse notice](https://openstax.org/books/world-history-volume-1/pages/11-introduction).


## Scope-deviation correction — 2027-01-02

The Terms of Use reviewed above state that accessing or using the OpenStax service constitutes acceptance of the agreement. OpenStax Terms, book preface pages, book-specific citation/reuse notices and an official PDF front-matter page were accessed during this audit without separate project-owner approval. Under the wording displayed by OpenStax, this may constitute acceptance of its general Terms of Use. No OpenStax account was created, no separate permission or licensing form was submitted, no book was downloaded, and no corpus content was systematically collected or processed. This was not authorised under the project's no-terms-acceptance boundary. Stop further access to OpenStax pending user review; do not attempt to reverse, evade or reinterpret the posted terms. No source acquisition or training approval follows from this incident.
