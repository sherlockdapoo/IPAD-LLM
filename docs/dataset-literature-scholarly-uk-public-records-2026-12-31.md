# Dataset discovery addendum — literature, open scholarly publishing and public records (2026-12-31)

**Scope:** Research-only assessment of source terms, provenance and corpus suitability. No books, papers, scans, datasets or public-record files were downloaded, processed, approved or assigned to splits.

## 27. Literature and historical English

| Source | Coverage / provenance | Rights evidence and limitations | Disposition |
|---|---|---|---|
| [Project Gutenberg](https://www.gutenberg.org/) | Volunteer-produced digital editions of books and other literary works. It is a potentially useful discovery catalogue for historical English, but its holdings include both works considered unrestricted under US copyright law and a smaller set distributed with rightsholder permission. Texts can derive from different print editions; the site's own guidance says it does not necessarily follow one particular print edition. | Project Gutenberg explicitly applies US copyright analysis and says users outside the US must check their own jurisdiction. Its permission guidance states that its US public-domain determination is not a determination for other countries, and that some included copyrighted works have permission only for Project Gutenberg's distribution. Its Terms of Use state the website is intended for human users and automated access to the main site may be blocked; bulk retrieval guidance points to mirrors, but that is not a licence grant. The trademark and collection compilation terms are separate from rights in each underlying text. | **HOLD pending UK title-level rights review.** Do not infer UK public-domain status from the catalogue or US header. Require author death date, original publication date, edition/translator/editor status, item-specific header/licence and UK rights conclusion. Exclude permission-only copyrighted works absent a licence covering this project's intended use. Do not automate access to the human-facing website. Historical language, OCR/transcription quality, spelling variants and edition mixing require quality checks. |
| [Library of Congress — Selected Digitized Books](https://www.loc.gov/collections/selected-digitized-books/) | A defined collection of digitised books with bibliographic records and page images/OCR. Its collection-level rights page states that books in this collection are public domain and free to use and reuse under the Library's US rights assessment. | Collection-level US public-domain statement is useful evidence, but it is not a universal UK copyright determination. Verify item identity, author/translator/editor, publication and edition dates, and any separately supplied inserts or third-party content. OCR text is derived from page images and may contain recognition errors, page headers, footnotes and layout artefacts. | **CONDITIONAL, item-level UK review.** Stronger provenance than a generic web crawl because the collection has a defined scope and item records. Prioritise works whose UK status is independently established; keep OCR linked to page/item IDs and assess extraction quality before use. |
| [Wikisource](https://en.wikisource.org/wiki/Main_Page) | Community transcriptions of literary and historical works. Already assessed in the open-web addendum; included here as a cross-reference rather than a new approval. | Platform contribution licensing does not clear the underlying source work or modern translations. Its policy describes CC BY-SA/GFDL contributions in general, with source-specific exceptions. | **CONDITIONAL, work-by-work.** See the open-web addendum; do not count this repeated reference as a separately reviewed corpus. |

## 28. Open scholarly publishing and article discovery

| Source | Coverage / provenance | Rights evidence and limitations | Disposition |
|---|---|---|---|
| [Directory of Open Access Journals (DOAJ)](https://doaj.org/) | Journal and article discovery metadata, with links to publisher-hosted full text. DOAJ's terms distinguish journal-level and article-level metadata. | DOAJ states that its metadata is made available under CC0. This applies to DOAJ metadata, not automatically to the articles linked from those records. DOAJ's journal records include licence and copyright information, but journals may allow multiple licence types and may use publisher-specific terms; article-level licence must be verified on the actual article/version. A journal's inclusion in DOAJ is not itself a full-text training licence. | **CONDITIONAL for metadata; article-by-article for full text.** Metadata could support source discovery and bibliographic knowledge, but is not a substitute for prose. For any future article candidate, verify the exact version, author-retained rights, full-text licence, third-party figures/tables, corrections/retractions and privacy. Prefer clearly applicable CC0/CC BY material; exclude NC/ND or unclear terms under the project's policy. |
| [Directory of Open Access Books (DOAB)](https://www.doabooks.org/) | Discovery and metadata for scholarly open-access books from academic publishers. It provides metadata feeds and APIs; the directory is a discovery index, not one uniform book-text licence. | DOAB states that its metadata feeds are CC0. The full text of each listed book remains governed by the specific publisher/book licence. Open access status alone does not prove permission for every use or clear embedded third-party content. | **CONDITIONAL for CC0 metadata; book-by-book for text.** Preserve DOI/ISBN, publisher, edition, book-level licence URL and attribution. Review each chapter/figure/appendix for third-party rights. Prefer CC0/CC BY books; assess ShareAlike separately and exclude NC/ND or unknown licences under project policy. |
| [Europeana](https://www.europeana.eu/) | Aggregated cultural-heritage metadata and links to digitised objects supplied by museums, libraries, archives and other institutions. Useful for identifying historical text objects and institutional provenance. | Europeana's terms say metadata on its portal is CC0, while digital objects must be used according to the rights statement displayed for each object or the supplying institution's terms. No rights badge means users must consult the provider. Metadata rights do not transfer to the underlying text/image/audio object. | **CONDITIONAL for metadata; object-by-object for content.** Retain provider, object identifier, displayed rights statement and provider URL. Only consider objects with an explicit compatible rights statement and verified underlying work status. Exclude unknown/no-rights-statement objects pending provider evidence. |
| [Directory of Open Access Books](https://www.doabooks.org/) and DOAJ | Cross-reference: both are discovery services whose metadata licensing is clearer than the heterogeneous rights of the full texts they index. | CC0 metadata should not be misrepresented as a CC0 licence on indexed books or articles. | Keep metadata and full-text approval as separate fields in the source register. |

## 29. UK public-sector information

| Source | Coverage / provenance | Rights evidence and limitations | Disposition |
|---|---|---|---|
| [UK Open Government Licence (OGL) v3.0](https://www.nationalarchives.gov.uk/doc/open-government-licence/version/3/) | A licence framework used by UK public-sector information providers. It can cover government reports, statistics, guidance and other text when the information provider explicitly makes that material available under OGL. | OGL v3.0 grants a worldwide, royalty-free, perpetual, non-exclusive licence for commercial and non-commercial reuse, adaptation and distribution, subject to attribution and other stated conditions. The licence does not automatically apply to every item on a public-sector website. Excluded rights include third-party rights, personal data, logos/insignia and other listed exclusions; the provider must actually identify the information as OGL-covered. | **CONDITIONAL, item-level.** Potentially useful for clear, high-quality UK English across science, education, policy and general knowledge. Only ingest specific records with an explicit OGL statement and source attribution. Exclude third-party material, personal data, logos and records whose rights statement is absent or ambiguous. Review sensitive subject matter and dated/obsolete guidance for quality and safety. |

### Acquisition and corpus-design implications

- Project Gutenberg and the Library of Congress collection are discovery routes, not blanket UK public-domain approvals. UK title-level rights work is mandatory; translations and later editions can have separate rights.
- DOAJ and DOAB metadata is CC0, but the articles and books they index retain their own licences. Store metadata rights and content rights in separate fields.
- Europeana makes the same distinction between CC0 metadata and rights-labelled digital objects. The supplying institution's rights statement is essential.
- OGL v3.0 can support commercially reusable UK public-sector text, but only when a provider explicitly applies it to the record and third-party exclusions are respected.
- For every future candidate, retain canonical item URL, provider, author/creator, title, edition/version, dates, immutable identifier, licence text/version, rights statement snapshot, attribution, third-party exclusions, retrieval date, SHA-256, extraction version, language, OCR/format quality, deduplication and split status.
- Do not infer training suitability from a licence alone. Quality, privacy, source diversity, benchmark contamination, duplication and model-context fit remain independent gates.
- No corpus-size or token target is asserted here. A size estimate requires a permitted sample and measured tokenisation using the project's actual tokenizer; no sample was acquired in this research pass.

## Primary evidence reviewed

- Project Gutenberg, [License](https://www.gutenberg.org/policy/license), [Permission How-to](https://www.gutenberg.org/policy/permission) and [Terms of Use](https://www.gutenberg.org/policy/terms_of_use).
- Library of Congress, [Selected Digitized Books — Rights and Access](https://www.loc.gov/collections/selected-digitized-books/about-this-collection/rights-and-access/).
- DOAJ, [Terms and conditions](https://doaj.org/terms/) and [OAI-PMH metadata update explanation](https://blog.doaj.org/2024/11/15/a-significant-enhancement-to-our-oai-pmh-feed/).
- DOAB, [Metadata feeds and CC0 metadata statement](https://doabooks.org/en/librarians/doab-metadata).
- Europeana, [Terms of Use — metadata and digital objects](https://www.europeana.eu/en/rights/terms-of-use).
- The National Archives, [Open Government Licence v3.0](https://www.nationalarchives.gov.uk/doc/open-government-licence/version/3/).

**No source in this addendum is approved.** Project Gutenberg and Library of Congress book texts require item-level UK rights review; DOAJ/DOAB/Europeana metadata is distinct from underlying content rights; OGL is conditional on explicit item-level application. No files were downloaded or processed.

## 30. Library of Congress Selected Digitized Books, loc.gov API and MARC Open Access — rights and corpus-readiness recheck (2027-01-01)

### 30.1 Selected Digitized Books full-text package

**Disposition: CONDITIONAL candidate for a bounded, item-verified text subset; not a blanket approval for the entire Library of Congress website or all LoC datasets.** The collection's own Rights and Access page says books in Selected Digitized Books are public domain and free to use and reuse, and the LC Labs package README repeats that collection-level statement. This is materially stronger than the generic LoC digital-collections position, which warns that online availability is not reuse permission and that individual rights records can be incomplete or inaccurate. The collection-level statement should therefore be retained as primary evidence, but each item still needs identity, provenance, jurisdiction and component checks before it enters a UK-based commercial-capable model corpus.

The published LC Labs data-package README v1.1 (last updated 17 April 2024) describes a growing collection and an exploratory snapshot containing full text for 90,414 selected books in 166,218 TXT/JSON files, plus metadata JSON/CSV, an image manifest and a 1,000-item sample. Its underlying metadata snapshot was gathered on 26 August 2022; the README states that 1,894 metadata items had no corresponding text extract at that point, and that the package may not contain all text now available because the collection continues to grow. Do not present those historical counts as current collection totals or assume that the package is a continuously refreshed complete dump.

The collection is explicitly curated rather than a random sample of US publishing: the README describes selection shaped by digitisation priorities and subject areas, with a historical emphasis on children's and young-adult literature. It covers fiction, nonfiction and poetry, with most material US-published and English-language but some foreign-language works and works published outside the United States. This selection bias matters for dataset balance and must be recorded rather than treated as a representative English-language sample.

### 30.2 Rights, territory and components

- The collection-level public-domain statement is a positive rights signal for the books in this named collection. Do not extend it to other LoC collections, event recordings, photographs, maps, manuscripts, third-party resources, or the wider Selected Datasets portal. LoC's general rights guidance says the Library often does not own collection-item copyright, and item-level Rights and Access / Rights Advisory records may be incomplete or inaccurate.
- For this project, preserve the collection's exact rights notice and the item's rights advisory, original publication date/place, creator, edition/translation status, source collection, canonical item ID and any third-party component notes. Foreign-published works, translations, later editions, unpublished material and embedded illustrations need separate territorial and component review. A US public-domain conclusion alone does not automatically settle UK protection or other applicable rights.
- LoC says works produced by its employees in the course of official duties are available worldwide under CC0 1.0 unless otherwise indicated. That statement concerns LoC U.S. Government works, not the whole collection.
- The package's historical content advisory warns that older source texts and catalogue descriptions may contain terminology and stereotypes that are offensive to communities represented. A future quality review should preserve historical context while applying the project's content-quality and age-appropriate safety filters; this is independent of copyright status.
- The text is OCR generated from page images. Preserve page/book alignment and source image identifiers; measure OCR corruption, missing pages, duplicated pages, reading-order errors, encoding, language and extraction completeness before any training decision. The manifest records image IDs, MD5 hashes and image locations; MD5 is not sufficient as the project's integrity hash, so independently compute SHA-256 only after an acquisition is explicitly approved.

### 30.3 API and MARC metadata are separate

The loc.gov JSON/YAML API exposes item, collection, image and descriptive/bibliographic metadata, requires no API key, enforces rate limiting and does not support search pagination beyond the 100,000th result. It is a discovery and metadata access route, not a blanket right to reuse the linked digital object. Follow item-level rights fields and collection-specific notices; do not treat an API response or image URL as a licence.

The separate MARC Open Access / MDSConnect service advertises nearly 25 million retrospective 2016 MARC records, distributed as zipped UTF-8 and XML files, and describes them as made available primarily for research and development usage. The page does not state a CC0 or other explicit commercial-training licence for those MARC records. Therefore, **MARC Open Access metadata remains HOLD for inclusion in a commercial-capable training corpus** until an applicable reuse grant is established. Do not confuse the words 'open-access' in the product name with a public-domain dedication or training licence.

### 30.4 Proposed future gate

If the user later authorises a bounded pilot, begin with a named subcollection and an immutable package/version rather than crawling loc.gov. Confirm the exact collection-level and item-level rights statements, UK territorial treatment, package provenance, snapshot date, file counts and checksums; retain source ID, title, author, dates, language, edition, rights advisory, page segmentation and OCR lineage. Exclude unclear foreign works, third-party components, personal/sensitive material and items with incomplete or conflicting rights evidence. The 2022 package is a historical snapshot with known coverage gaps, not a current full export. No download, sample, API call, MARC retrieval, rights enquiry or licence acceptance is authorised by this audit.

### Official sources

- Library of Congress, [Selected Digitized Books — Rights and Access](https://www.loc.gov/collections/selected-digitized-books/about-this-collection/rights-and-access/).
- LC Labs, [Selected Digitized Books data package README](https://data.labs.loc.gov/digitized-books/README.html).
- Library of Congress, [Understanding Copyright](https://www.loc.gov/legal/understanding-copyright/).
- Library of Congress, [JSON/YAML API](https://www.loc.gov/apis/json-and-yaml).
- Library of Congress, [MARC Distribution Services / MARC Open Access](https://www.loc.gov/cds/products/marcDist.php).
- Library of Congress, [Selected Datasets — Rights and Access](https://www.loc.gov/collections/selected-datasets/about-this-collection/rights-and-access/).

Desk research only: no LoC package, text, image, metadata, MARC file or API response was downloaded or sampled. No source was approved, processed or split-assigned; no rights-holder contact, account, licence acceptance or permission request occurred.

## 31. Europeana current rights-statement taxonomy and metadata reuse recheck (2027-01-01)

**Disposition unchanged: CONDITIONAL for Europeana metadata; digital objects only by exact rights statement and provider evidence.** This update checked the current Terms of Use and Europeana Knowledge Base's accepted-rights list (page updated 18 August 2026). It sharpens the implementation gate rather than approving the aggregator or any underlying collection.

### 31.1 Metadata is CC0, but the reuse guidelines add attribution and update expectations

Europeana's Terms of Use state that all metadata available on europeana.eu is under CC0 1.0. The separate metadata Usage Guidelines explicitly say they are goodwill guidelines rather than a legal contract, but request attribution to both the supplying institution and all contributing aggregators, including Europeana; preservation of CC0 links; disclosure of metadata modifications; and making metadata plus improvements available under the same unrestricted terms. They also warn that metadata is dynamic and recommend using the API or implementing an update mechanism. The project should therefore preserve source/provider/aggregator provenance, CC0 URI, retrieval timestamp, source record link and transformation history, and should not imply institutional endorsement or claim exclusive rights over the metadata.

### 31.2 The 14 accepted object rights values are not interchangeable

Europeana's accepted-rights page (updated 18 August 2026) lists 14 standardised values: six Creative Commons licences, two Creative Commons public-domain tools and six Rights Statements Consortium (RSC) statements. The distinction is critical:

- **CC0 1.0:** the clearest reuse route where validly applied by the rights holder/authorised provider to the exact digital object. Preserve the URI and provider attribution.
- **Public Domain Mark (PDM):** indicates the work is believed to be out of copyright worldwide; it is a status mark, not a licence grant. Independently verify territorial status and any non-copyright restrictions.
- **CC BY:** commercial reuse and adaptation are allowed subject to attribution and licence conditions; retain creator, provider, source URL and exact licence version.
- **CC BY-SA:** commercial reuse/adaptation is allowed but adaptations must be shared under the same licence. Do not assume the relationship between model training, model weights and ShareAlike is settled; keep on HOLD pending legal interpretation of the intended training and checkpoint-distribution use.
- **CC BY-ND:** permits redistribution, including commercial redistribution, only without alterations. Do not treat it as a training-text permission for a pipeline that normalises, segments, tokenises or otherwise transforms the work; exclude unless counsel establishes that the precise proposed acts are permitted.
- **CC BY-NC and NC variants:** non-commercial restrictions conflict with the project's commercial-capable downstream policy; exclude.
- **RSC rights statements are not licences.** They describe rights status and constraints; they do not themselves grant a general reuse permission. InC requires additional rights-holder permission; InC-EDU is education-only; NoC-NC records a contractual non-commercial restriction on a public-domain work; NoC-OKLR records another known legal restriction; orphan-work and unknown-status labels do not independently grant reuse. Treat all RSC statements as HOLD unless a separate applicable legal basis or permission is established.

### 31.3 Operational controls

Europeana's Terms say it is not the copyright owner of metadata, digital objects or digitised heritage objects supplied by partners and cannot guarantee that the provider-supplied rights information is always correct. API object URLs and thumbnails must be used according to the `edm:rights` value associated with the object; if that field is missing, the terms direct users to applicable copyright law or the provider's website. The terms also allow Europeana to remove metadata/thumbnails and require users to cease use on request. For any future approved metadata-only use, retain the exact record and provider identifiers, `edm:rights` URI and label, provider rights page, aggregator provenance, metadata snapshot date and update strategy. Never infer object rights from a CC0 metadata record.

Europeana blog and exhibition texts are separately licensed CC BY-SA unless stated otherwise, while images/media are marked individually. They are not part of the general CC0 metadata grant and should not be folded into a metadata extraction.

### Official sources rechecked

- Europeana, [Terms of Use](https://www.europeana.eu/en/rights/terms-of-use), especially metadata/digital objects, provider responsibility and API object URLs.
- Europeana, [Usage Guidelines for Metadata](https://www.europeana.eu/en/rights/usage-guidelines-for-metadata), including source attribution, dynamic metadata and same-terms sharing of improvements.
- Europeana Knowledge Base, [Accepted rights statements and URIs](https://europeana.atlassian.net/wiki/spaces/EF/pages/1503756289), updated 18 August 2026.
- Europeana PRO, [Guidelines for sharing content online](https://pro.europeana.eu/post/recommendations-about-sharing-content-online-for-professionals), updated 22 April 2026.

No Europeana API request, account/key creation, metadata export, object download, scrape or sample occurred. No source was approved or split-assigned; no permission request or licence acceptance was made.
