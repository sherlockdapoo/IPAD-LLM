# Dataset discovery addendum — open web and educational text (2026-12-31)

**Scope:** Research-only source assessment. No crawl, textbook or other dataset was downloaded, approved, processed, or assigned to a split.

## 23. Open web and educational text

| Source | Coverage and provenance | Rights evidence and limitations | Disposition |
|---|---|---|---|
| [Common Crawl](https://commoncrawl.org/) | Large recurring web archive with WARC records and crawl metadata. Useful as a *discovery/indexing substrate* for locating diverse English prose, not as a pre-cleared training corpus. | Common Crawl's Terms of Use explicitly warn that crawled content may be subject to separate website-owner terms and third-party rights. The terms place responsibility on users to respect those rights. The archive is multi-petabyte and each crawl contains billions of pages; the volume is far beyond this laptop project's practical acquisition and review capacity. | **HOLD for bulk training.** Do not treat access to WARC files or the AWS open-data listing as permission to train on every captured page. A future narrow pilot would require allowlisted domains, site-level terms review, robots/collection-policy review, URL-level provenance, personal-data filtering, exclusion/takedown handling, and a strict size budget. No bulk crawl acquisition proposed. |
| [Wikisource](https://en.wikisource.org/wiki/Main_Page) | Community-maintained transcriptions of historical and literary source texts across many languages; useful for literature and historical language variety. | Wikisource's official policy says user contributions are generally CC BY-SA 4.0 and GFDL, unless otherwise indicated. Imported source works may instead be public domain or carry specific source licences. Wikisource notes that copyright assessment is primarily based on US law; this does not establish public-domain status in the UK. Page-level source templates and underlying author/translator/publication dates are essential. | **CONDITIONAL, record-by-record.** Prefer clearly public-domain source works after UK title-level rights review. For contributor-transcribed text under CC BY-SA/GFDL, preserve attribution and evaluate ShareAlike/GFDL obligations separately. Exclude works with unclear source status, modern translations without clear permission, and imported content with incompatible terms. |
| [Open Textbook Library](https://open.umn.edu/opentextbooks/) | A referatory of complete higher-education textbooks, including science, mathematics, computing and general education. It is a useful discovery catalogue, not itself a single homogeneous corpus. | Its official criteria require content to be openly licensed and accept GNU and Creative Commons licences except CC-ND; CC BY is recommended. The Library's FAQ explains that each book's author/publisher grants the reuse permission through its open licence. This does not mean every listed title is CC BY or that all embedded figures and third-party components share the book's licence. | **CONDITIONAL, title-by-title.** Prioritise CC0/CC BY titles with explicit publisher and author attribution. Review CC BY-SA/GNU terms for compatibility before inclusion. Exclude CC BY-NC and any CC-ND content under the project's commercial-use/derivative requirements. Preserve per-title licence, version, attribution and third-party-content exclusions. |

### Key implications

- Common Crawl is not a rights-cleared dataset merely because the archive is freely accessible. Treat it as a discovery source; broad unfiltered ingestion is not recommended for this project's rights-first corpus.
- Wikisource's platform licence and the source work's copyright status are distinct layers. A transcription licence cannot make a still-protected underlying work public domain. UK public-domain review remains mandatory.
- Open Textbook Library offers a strong route to targeted science, mathematics and educational prose, but every textbook must be independently catalogued by exact edition, publisher, licence and third-party content.
- For any future selected title/page, retain source URL, immutable revision or edition, retrieval date, rights evidence, attribution, extraction recipe, SHA-256, language, quality status and deduplication status.
- No dataset size or token target is asserted here; measure only after a permitted, bounded sample has been acquired and processed under explicit approval.

### Primary evidence reviewed

- Common Crawl, [Terms of Use](https://www.commoncrawl.org/terms-of-use) and [Get Started / archive format and access](https://commoncrawl.org/get-started).
- Wikimedia, [Wikisource licensing policy](https://en.wikisource.org/wiki/Wikisource:Licensing) and [Foundation Terms of Use / attribution rules](https://foundation.wikimedia.org/wiki/Terms_of_Use).
- University of Minnesota, [Open Textbook Library criteria](https://open.umn.edu/opentextbooks/books) and [FAQ](https://open.umn.edu/opentextbooks/faq).

All three sources remain unapproved. This addendum records research only.
