# Dataset discovery addendum — institutional open-textbook collections and Pressbooks catalogue (2027-01-01)

**Scope:** A source-level review of BCcampus Open Education, Open Oregon Educational Resources and the Pressbooks Directory. This is a preliminary rights/provenance screen, not legal advice or final clearance. No textbooks, chapters, PDFs, book metadata exports or other source payloads were downloaded or processed.

## 89. BCcampus Open Education — CONDITIONAL, high-priority item-level CC BY candidate

BCcampus states that it uses CC BY 4.0 for most of its open educational resources, including many open textbooks. It also directs reusers to the Metadata and License sections on each individual book's landing page, where the relevant licence and suggested attribution are provided. The organisation's general statement is therefore a useful discovery lead, not a blanket licence for every item, image, embedded media file or third-party contribution.

**Disposition: CONDITIONAL — prioritise individually verified CC BY 4.0 book text; no collection-wide approval.**

Before any acquisition:
- Select exact book titles and immutable or dated versions; retain author, contributors, publisher, publication/update date, book URL, ISBN where available, and the exact licence/attribution statement.
- Inspect the book's own Metadata, License and copyright pages. Do not infer CC BY 4.0 from the BCcampus brand or from a collection-level description.
- Exclude or separately clear third-party figures, photos, diagrams, video, code, quoted extracts, external readings and other elements marked with different terms.
- Preserve CC BY 4.0 attribution, source links and modification notices in the source manifest and any downstream attribution record.
- Check whether a textbook was adapted from another source and preserve the upstream title/author/licence chain; do not flatten a multi-source adaptation into a single-author record.
- Review educational level, subject coverage, accuracy, outdated editions, errata, duplicate versions, references, exercises and answer keys. Separate textbook prose from instructor-only ancillaries or assessment materials where their rights/status differ.
- Record page-level exclusions and hashes so later editions do not silently replace the audited text.

Primary evidence:
- [BCcampus — Creative Commons licences for authors](https://open.bccampus.ca/create-open-textbooks/creative-commons-open-licences-for-authors/)
- [BCcampus — reuse and item-level textbook metadata guidance](https://open.bccampus.ca/help/)
- [BCcampus — example textbook with book-level CC BY 4.0 metadata](https://opentextbc.ca/gettingstarted/)

## 90. Open Oregon Educational Resources — CONDITIONAL only for exact CC BY books; exclude NC and mixed-rights items

Open Oregon publishes and supports Pressbooks-based educational materials, but the collection is not uniformly licensed. Inspected examples show materially different item-level terms:
- *Environmental Biology* identifies CC BY 4.0 for the book and lists upstream sources, including OpenStax material under CC BY 3.0 and other separately credited contributions. This is a potential candidate only after chapter/asset-level provenance review.
- *How to Learn Like a Pro!* identifies CC BY 4.0 and is a possible item-level candidate subject to the book's own exceptions and asset credits.
- *SOU-CCJ230: Introduction to the American Criminal Justice System* identifies CC BY-SA 4.0, so it is conditional only after ShareAlike/attribution implications are reviewed.
- *Psychology of Human Relations*, *Technical Writing* and *Foundations of Education* identify CC BY-NC-SA 4.0. They are **EXCLUDED** under the current commercial-training-compatible source policy.

**Disposition: CONDITIONAL / EXCLUDE by exact book licence.** Open Oregon is a discovery collection, not a corpus-level rights grant. The fact that a title is hosted on an open textbook platform or funded by an OER programme does not establish commercial reuse permission.

Before any acquisition:
- Inspect the title page, book information, copyright page, metadata, each chapter's notices and all third-party credit statements.
- Include only items with a clearly stated commercial-compatible licence (for example, exact CC BY 4.0); keep CC BY-SA items separate for copyleft review.
- Exclude CC BY-NC, CC BY-NC-SA, CC BY-NC-ND and other non-commercial items under current policy. Do not infer that a book can be used commercially because its web page is free to read.
- For adapted books, preserve each upstream source and licence. A book-level CC BY notice may coexist with separately licensed content; inspect the exceptions carefully.
- Exclude third-party images, diagrams, embedded media, quoted works and ancillary resources unless separately cleared.
- Keep textbook content, activities, exercises, quizzes, answer keys and instructor materials separately classified and reviewed.
- Audit factual accuracy, subject level, citation quality, stale links, duplicated source chapters, text extraction quality and edition drift.

Primary evidence:
- [Open Oregon — Environmental Biology, CC BY 4.0 and upstream source credits](https://openoregon.pressbooks.pub/envirobiology/)
- [Open Oregon — How to Learn Like a Pro!, CC BY 4.0](https://openoregon.pressbooks.pub/collegereading/)
- [Open Oregon — SOU-CCJ230, CC BY-SA 4.0](https://openoregon.pressbooks.pub/ccj230/front-matter/introduction/)
- [Open Oregon — Psychology of Human Relations, CC BY-NC-SA 4.0](https://openoregon.pressbooks.pub/psychologyofhumanrelations/front-matter/title-page/)
- [Open Oregon — Technical Writing, CC BY-NC-SA 4.0](https://openoregon.pressbooks.pub/technicalwriting/)

## 91. Pressbooks Directory — CONDITIONAL for discovery metadata only; not a training corpus or licence

The Pressbooks Directory is a searchable catalogue of open-access books hosted across many institutions and publishing networks. Its catalogue exposes licence filters, including CC BY, CC BY-SA, CC BY-NC, CC BY-NC-SA, CC BY-NC-ND and All Rights Reserved. This makes it useful for discovering candidate titles, but the directory is not the licensor of every listed book and its filter metadata is not a replacement for the publisher's item-level licence statement.

**Disposition: CONDITIONAL — use as a discovery index only. Do not ingest directory listings as a text-training dataset.**

Before any title is considered:
- Follow the listing to the publisher's canonical book page and verify the exact licence, author, publisher, publication date and copyright/metadata pages.
- Confirm that the licence filter matches the current title-level notice; exclude All Rights Reserved and all non-commercial licences under current policy.
- Treat CC BY and CC BY-SA titles separately. CC BY-SA requires attribution and ShareAlike review; do not assume it is interchangeable with CC BY.
- Review book-level and chapter-level exceptions, third-party content, images, embedded H5P activities, code, videos and linked resources.
- Avoid relying on mutable directory result counts or search ranking as corpus-size evidence. Record a dated catalogue snapshot and exact source URLs for candidates, then pin the actual book revision/files separately.
- Deduplicate titles appearing in multiple catalogues and editions, and preserve original institutional source identifiers.

Primary evidence:
- [Pressbooks Directory — catalogue and licence filters](https://pressbooks.directory/)
- [Pressbooks Directory — institutional network filter example](https://pressbooks.directory/?net=BCcampus+Open+Publishing)

## 92. Comparative decision and controls

| Source | Current decision | Reconsideration boundary |
|---|---|---|
| BCcampus Open Education | **CONDITIONAL** | Exact book-level CC BY 4.0 text, with third-party assets and adapted-source lineage separately cleared. |
| Open Oregon Educational Resources | **CONDITIONAL / EXCLUDE by item** | CC BY 4.0 books may be considered; CC BY-SA requires separate review; NC-licensed books are excluded. |
| Pressbooks Directory | **CONDITIONAL for discovery only** | Catalogue metadata may help locate candidate books; every title must be cleared at its canonical source. |

No source in this addendum is approved for acquisition or training. Any future acquisition must preserve item-level licence/provenance, revision pins, file hashes, attribution, third-party exclusions and train/train-validation/dev/final-held-out separation. No textbooks or source files were downloaded, copied or processed; no model, tokenizer, training configuration or infrastructure was changed.
