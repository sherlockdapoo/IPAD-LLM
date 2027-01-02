

## Governance and traceability correction — 2027-01-02

**Authoritative project disposition (supersedes any earlier CONDITIONAL or EXCLUDE summary in this document): HOLD — NOT APPROVED FOR ACQUISITION OR TRAINING.** The OpenStax access/terms scope deviation recorded in the companion decision record remains unresolved by the project owner. No legal conclusion is made about whether any agreement was formed. No further OpenStax access, acquisition, processing or training is permitted unless and until the owner records a decision and the exact use is separately authorised. The book-level licence observations below are retained as historical evidence only; a CC BY 4.0 label alone does not clear the separate AI-use question or resolve the access incident.

# Public-domain book collections and OpenStax rights/suitability audit

**Research date:** 2027-01-01  
**Scope:** Standard Ebooks, Project Gutenberg, OpenStax and UK copyright guidance. Preliminary screening only; not legal advice or final rights clearance.

## 151. Standard Ebooks — CONDITIONAL per-work candidate; US public-domain status is not enough for UK use

Standard Ebooks states that it works only on books believed to have entered the United States public domain, generally because of copyright expiration, and explicitly warns that a book public-domain in the US may not be public-domain in other countries. Its editions are carefully proofread and semantically structured, with source maintained in Git repositories. The project says it releases its own production work into the public domain, while the underlying book text is selected because it is already believed to be public domain in the US.

This creates two separate rights layers:
1. Standard Ebooks' editorial/production contribution, which the project says it dedicates to the public domain.
2. The underlying literary work, whose copyright status must be established separately in each relevant territory.

For an IPAD LLM project operated from the UK, US public-domain status alone is insufficient. UK literary copyright generally lasts until 70 years after the end of the calendar year in which the author dies, subject to statutory exceptions and transitional rules. Authorship, co-authorship, translations, introductions, annotations, illustrations, editorial additions and first-publication circumstances can change the analysis. A modern translation of an old work may remain protected even where the original is public domain.

**Disposition: CONDITIONAL — promising quality-controlled source, but only per-work after UK rights verification.** Do not ingest an entire collection based on the Standard Ebooks public-domain statement or the CC0 dedication of its production work.

Before reconsideration:
- Select individual works and verify author death dates, co-authors, translator/editor contributions, first publication and UK copyright status.
- Exclude modern translations, introductions, annotations, illustrations and other separately protected contributions unless individually cleared.
- Preserve each ebook's canonical identifier, source repository commit, metadata, authorship/translator credits and licence notices.
- Verify the exact per-work source and licence files at a pinned commit; preserve the original text and a provenance manifest.
- Review language, OCR/transcription quality, archaic spelling, duplicate editions, boilerplate and suitability for the intended training objective.
- Create split assignments only after explicit source approval; group editions and near-duplicates to prevent train/evaluation leakage.

## 152. Project Gutenberg — HOLD pending UK per-work rights and access-route review

Project Gutenberg states that most of its ebooks are unrestricted by US copyright law, but explicitly warns non-US users to check local copyright law and gives no assurance that material is free to use outside the United States. Its ebook package combines the underlying text with Project Gutenberg trademark/licence material. For US public-domain works, the underlying text may be reused broadly in the US, but the trademark and collection terms impose separate conditions when the Project Gutenberg name or branded electronic work is retained.

The website terms say the main website is intended for human users and that automated access to it may result in blocking. They direct bulk downloaders to mirrors rather than the main site. This research-only audit does not access or download any files.

**Disposition: HOLD — no blanket approval for a UK-based training corpus.** The US public-domain label does not establish UK public-domain status, and the project's trademark, package and automated-access terms must be handled separately.

Before reconsideration:
- Verify UK copyright status for every individual work and every translation/edition component.
- Separate the underlying text from Project Gutenberg trademark, header/footer and package licence material; do not imply Project Gutenberg endorsement.
- Review the exact ebook's copyright notice, source notes, author/translator credits and any third-party content.
- Use only an authorised bulk-download route after checking current terms; do not automate collection from the main website.
- Pin ebook IDs, edition/release dates, source hashes and provenance; preserve removal/correction mappings.
- Apply text-quality, duplicate, language and content-suitability checks before any split assignment.

## 153. OpenStax textbooks — EXCLUDE under current project rights policy unless a separate commercial grant is obtained

OpenStax's current licensing guidance says its textbook content is licensed under CC BY-NC-SA 4.0. The licence permits reuse and adaptation for non-commercial purposes, requires attribution, and applies ShareAlike to adaptations. OpenStax explicitly says its content may not be used for commercial purposes and directs users to request separate permission for commercial reuse.

**Disposition: EXCLUDE from the current candidate pool unless OpenStax provides a separate written grant that clearly covers the intended model training, use and distribution.** Free access and educational purpose do not remove the NonCommercial restriction. The fact that an individual book is available as HTML/PDF or in a structured online format does not change the licence.

No permission request has been submitted and no permission is assumed.

## Comparative decision

| Source | Current decision | Principal gate |
|---|---|---|
| Standard Ebooks | CONDITIONAL per-work | Verify UK public-domain status and separate rights in translations, annotations, illustrations and editorial contributions. |
| Project Gutenberg | HOLD | US public-domain status does not settle UK rights; review per-work rights, trademark/package terms and authorised access route. |
| OpenStax | EXCLUDE unless separate grant | CC BY-NC-SA 4.0 is non-commercial; written commercial permission would be needed under current project policy. |

## Primary evidence

- Standard Ebooks, [Collections Policy](https://standardebooks.org/contribute/collections-policy) — US public-domain selection and territorial warning.
- Standard Ebooks, [project overview](https://standardebooks.org/) — editorial quality, structured source and public-domain dedication of production work.
- Standard Ebooks, [GitHub organisation](https://github.com/standardebooks) — source repositories and version history.
- Project Gutenberg, [Terms of Use](https://www.gutenberg.org/policy/terms_of_use) — non-US copyright warning and automated access restrictions.
- Project Gutenberg, [License](https://www.gutenberg.org/policy/license.html) — distinction between underlying US-unrestricted text and trademark/package terms.
- UK Intellectual Property Office, [Copyright duration guidance](https://www.gov.uk/government/publications/copyright-notice-duration-of-copyright-term/copyright-notice-duration-of-copyright-term) — general UK term and exceptions.
- OpenStax, [Licensing information](https://help.openstax.org/s/article/Licensing-information-of-OpenStax-textbooks) and [commercial-use guidance](https://help.openstax.org/s/article/Commercial-use-under-the-Creative-Commons-License) — CC BY-NC-SA 4.0 and separate permission route.

**No book files, ebook archives, samples or OpenStax content were downloaded, copied, sampled or processed. No permission request, licence acceptance, access agreement, contract or payment was made. No source is approved or assigned to train, train-validation, dev or final-held-out.**
