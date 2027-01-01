# Open Library and Internet Archive book-catalogue and digitised-text rights audit — 2027-01-01

**Scope:** Research-only distinction between Open Library catalogue metadata, community-contributed records, Internet Archive digitised books, and patron/community text uploads. No API calls, data dumps, book files, scans, OCR, reading logs, user records or other payloads were downloaded, sampled, copied or processed. This is a preliminary rights/provenance screen, not legal advice or final clearance.

## 1. Executive disposition

- **Open Library bibliographic catalogue metadata: CONDITIONAL, bounded metadata-only candidate.** Open Library's FAQ says the catalogue was built from library donations dedicated to the public domain and that contributions to Open Library are requested under CC0 1.0. However, its separate licensing page expressly warns that it asserts no new copyright over the database material and that existing rights issues may remain in contributions and jurisdictions. The CC0 contribution policy should not be treated as proof that every imported legacy field, record, annotation or third-party element has a clean and uniform rights chain.
- **Internet Archive digitised books, OCR, PDFs, EPUBs and BookReader text: HOLD / EXCLUDE absent item-specific reuse rights.** Open Library is a catalogue and discovery layer; Internet Archive hosts digitised book objects. Borrowing availability, controlled digital lending, a public item page, or an Open Library work/edition link does not itself grant a right to extract or use the underlying book text for model training.
- **Internet Archive Community Texts and user-uploaded files: HOLD, item-by-item.** A platform upload is not evidence that the uploader owns all rights or that the file is licensed for commercial-capable training. Require a reliable item-level rights grant and uploader authority before reconsideration.
- **Open Library APIs: not a bulk-ingestion route.** Current API guidance is for human-centred discovery and says APIs are not intended as bulk data backends. Open Library directs bulk users to its monthly data dumps. No API request or dump acquisition was made.

## 2. Catalogue metadata and contribution rights

Open Library describes itself as a community-edited universal book catalogue. Its current bulk-data page reports more than 20 million editions and around six million authors, with records sourced both from library data feeds and patron-created records. The FAQ says library donors dedicated catalogue data to the public domain and asks that all new contributions be made under CC0 1.0. These statements support a possible metadata-only route, not full-text rights.

The separate Developer Center licensing page is important qualification: Internet Archive says it does not assert new copyright or proprietary rights over material in the Open Library database, but also acknowledges existing rights issues in contributions and across jurisdictions. Therefore:
- preserve source/provider and record-level provenance where available; distinguish imported library records from community edits and later revisions;
- treat descriptive bibliographic facts separately from expressive annotations, summaries, jacket copy, user notes, reviews, lists and other free-text fields;
- do not assume that the CC0 contribution request retroactively resolves rights in every historical/imported field;
- retain record key, type, revision, last-modified timestamp, source identifiers, language and source snapshot;
- exclude user-generated reading activity, public reading logs, ratings, shelves, lists, profile-linked material and personal data from a language-model corpus unless independently justified and approved; they are not necessary bibliographic metadata;
- exclude cover images and other media unless their own rights are verified.

The project should treat the metadata candidate as **bibliographic metadata only**, with a conservative field allowlist to be defined after an approved snapshot is available. Do not include free-text fields simply because they appear in a CC0-labelled record.

## 3. Dumps, schema and operational route

The official dump documentation says dumps are generated monthly and records are tab-separated with type, key, revision, last-modified timestamp and a JSON record payload. It lists separate editions, works, authors, all-types and complete historical-revision dumps, plus ratings, reading logs, redirects, deletes, lists, other records, cover metadata and a Wikidata-related dump. The page's displayed sizes are approximate and are not a current measured transfer or storage commitment.

The current bulk-data page directs users who need complete data to dumps rather than the API. The API documentation, last edited 14 December 2026, says the APIs serve public-good, human-centred book discovery, are not intended as bulk data backends or high-traffic commercial infrastructure, and asks users not to use the APIs to bulk-download metadata. It describes a default rate of one request per second and three requests per second for identified clients; those limits are API service controls, not training rights.

If a metadata pilot is later approved:
1. Use a dated official monthly dump rather than crawling the API or HTML pages.
2. Record the exact dump filename, publication/snapshot date, source URL, record type, byte size and SHA-256 after authorised retrieval.
3. Begin with a narrow allowlist of bibliographic work/edition/author fields; do not ingest the complete dump by default.
4. Exclude ratings, reading logs, shelves, lists, personal activity, profiles, covers and unneeded historical revisions from the text corpus.
5. Preserve work-to-edition relationships, source IDs, revision and last-modified values; avoid treating duplicated edition descriptions as independent prose examples.
6. Validate field provenance, language, missingness, malformed records, duplicate keys, conflicting editions, source concentration and any free-text field before deciding whether it has value for language modelling.
7. Keep metadata separate from full text and do not infer a licence for linked Internet Archive objects.

No registration, API call, data-dump download, account action or contact with Open Library was made.

## 4. Internet Archive books are a separate rights layer

Open Library's own explanation says it contains book information and links to Internet Archive collections where digitised books may be discovered, borrowed and read. Internet Archive's lending help describes one-hour and 14-day loan options, with browser reading and encrypted PDF/EPUB downloads depending on the loan. These are access mechanics; they are not a content licence for corpus extraction or model training.

The U.S. Copyright Office's summary of *Hachette Book Group, Inc. v. Internet Archive*, 115 F.4th 163 (2d Cir. 2024), records the Second Circuit's decision rejecting the fair-use defence for the challenged full-book digitisation and online lending in that case. That U.S. appellate ruling is not a UK copyright determination and does not decide every Internet Archive item. It does reinforce that controlled lending or nonprofit access should not be casually treated as blanket permission to reproduce entire copyrighted books. For this project, do not rely on controlled digital lending, item availability, OCR access, or a lending copy as a training licence.

A future book-text candidate must be assessed independently by item and component:
- establish author, original publication, edition, translator/editor and applicable UK copyright status;
- preserve the exact item-level rights statement and evidence of the rightsholder's authority;
- distinguish public-domain works from works licensed only for reading, lending, accessibility or non-commercial use;
- exclude third-party introductions, illustrations, annotations, cover art, inserts and separately copyrighted translations unless cleared;
- retain item identifier, edition identifier, source file lineage and page/OCR provenance;
- do not infer that the metadata licence extends to the book's text or scans.

## 5. Recommended project treatment

| Material | Disposition | Boundary |
|---|---|---|
| Open Library factual bibliographic metadata | **CONDITIONAL** | Metadata-only, source-aware allowlist; review provenance and imported/community fields. |
| Open Library expressive descriptions, annotations, reviews and user contributions | **HOLD** | Require field-level provenance and rights evidence; exclude personal/user activity. |
| Open Library monthly dumps | **CONDITIONAL access route** | Official bulk route only if metadata acquisition is separately approved; dump availability is not blanket content clearance. |
| Internet Archive controlled-digital-lending books and OCR | **HOLD / EXCLUDE** | No extraction or training based on borrowing/read access; item-specific rights required. |
| Internet Archive Community Texts and uploads | **HOLD** | Uploader authority and item-specific training rights must be established. |
| Covers, scans, images and other media | **HOLD** | Separate rights and component review. |

**No source is approved for acquisition or training.** The pre-existing Open Library catalogue-metadata disposition remains conditional; this audit does not broaden it to Internet Archive full text. No data was downloaded, sampled, processed or assigned to train/train-validation/dev/final-held-out. No licence was accepted, account registered, rights-holder contacted, or permission requested. No model, tokenizer, application, training, evaluation or infrastructure change was made.

## Primary evidence reviewed

- Open Library, [Using Open Library Data](https://openlibrary.org/help/faq/using) — library-donated catalogue data and CC0 contribution policy.
- Open Library, [Developer Center / Licensing](https://openlibrary.org/developers/licensing) — explicit caveat about existing rights issues in database contributions and jurisdictions.
- Open Library, [Data Dumps](https://openlibrary.org/developers/dumps) — monthly dump structure, record types and approximate published sizes.
- Open Library, [Developer Center / Bulk Data](https://openlibrary.org/data) — current bulk-download route and catalogue scale.
- Open Library, [API usage guidelines](https://openlibrary.org/developers/api) — human-centred use, no bulk API harvesting, current rate guidance.
- Internet Archive Help Center, [Borrowing From The Lending Library](https://archivesupport.zendesk.com/hc/en-us/articles/360016554912-Borrowing-From-The-Lending-Library) — lending/access mechanics.
- U.S. Copyright Office, [Hachette Book Group, Inc. v. Internet Archive, 115 F.4th 163 (2d Cir. 2024)](https://www.copyright.gov/fair-use/summaries/Hachette%20Book%20Grp.,%20Inc.%20v.%20Internet%20Archive,%20115%20F.%204th%20163%20%282d%20Cir.%202024%29.pdf) — summary of the U.S. appellate decision; not a UK legal opinion.
