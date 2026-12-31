# Expanded English, scientific-text and corpus-rights audit — 2026-12-31

## Scope and method

This is a documentation-only screening addendum based on public first-party project, publisher and repository terms inspected on 2026-12-31. It does not constitute legal advice or final legal clearance. No dataset payloads were downloaded, no gated resources were accessed, no records were copied, and no source was approved for acquisition, processing or training.

The key distinction throughout is between (a) a corpus distributor's rights in packaging, annotations, metadata or software and (b) rights in the underlying text. An aggregate dataset-card licence does not automatically relicense crawled web pages, scholarly articles or contributed books.

## 1. OSCAR web corpus — HOLD

The OSCAR project describes its releases as multilingual web corpora derived from Common Crawl, with versioned releases, document-oriented data in newer versions, and language-labelled subcorpora. Its licensing page expressly states that OSCAR does not own the extracted text; CC0 applies to packaging and annotations, while the underlying web content remains subject to its own rights. The project also describes a notice-and-takedown process and says later releases may remove identified material.

**Disposition: HOLD for underlying text; packaging/annotation metadata may be separately evaluated.** The CC0 statement is not a blanket training licence for the crawled pages. The Common Crawl source-rights and privacy issues already recorded in the main audit therefore remain decisive. Version names such as OSCAR 2301 must be pinned exactly; the documentation describes several-terabyte scale and warns that language subcorpora can contain sentences in other languages. Document-level language validation, duplicate detection, source attribution, takedown propagation and UK rights review would be required before any future subset could be considered.

Sources:
- [OSCAR project licence and takedown policy](https://oscar-project.org/)
- [OSCAR documentation and corpus-version guidance](https://oscar-project.github.io/documentation/)
- [OSCAR quickstart and document-oriented format](https://oscar-project.github.io/documentation/quickstart/)

## 2. FineWeb-Edu — HOLD

The FineWeb-Edu dataset card reports a 1.3-trillion-token release and a later FineWeb-Edu-score-2 release described as 5.4 trillion tokens. The card says it is filtered from Common Crawl-derived FineWeb using an educational-quality classifier trained with model-generated annotations. Its observed ODC-By 1.0 dataset label does not settle the rights in source webpages; the card itself says use is also subject to Common Crawl terms. The project describes classifier scoring as a quality-selection mechanism, not proof of factual correctness or educational suitability.

**Disposition: HOLD.** This scale is not a practical acquisition candidate for the current laptop-first project. More importantly, ODC-By for the corpus/database does not establish permission for every source page or clear privacy, copyright, opt-out and takedown issues. If revisited, evaluate only a much smaller, explicitly rights-filtered subset with an immutable release, source-level provenance, measured English-only token count, quality sampling and deduplication. Do not infer that classifier-selected pages are accurate, age-appropriate or rights-cleared.

Sources:
- [Official FineWeb-Edu dataset card](https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu)
- [FineWeb-Edu README and release changelog](https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu/blob/main/README.md)

## 3. Semantic Scholar Open Research Corpus (S2ORC) — HOLD / EXCLUDE under current default policy

The S2ORC research paper describes an 81.1-million-paper metadata corpus and structured full text for 8.1 million open-access papers. The current S2ORC README says the API-era dataset is released under ODC-By 1.0, but it also distinguishes the original research release (non-commercial) from the current API implementation and directs users to check whether their intended use is permissible. Separately, the current Semantic Scholar API licence agreement limits the standard grant to internal, non-commercial research and educational use, including model training/evaluation and dataset transformation; commercial use requires an expanded licence arrangement.

**Disposition: HOLD, and EXCLUDE from the current commercial-training-compatible shortlist unless an explicit expanded licence is obtained and reviewed.** Do not conflate the current database licence label with the API access agreement or assume either clears the underlying papers. Each full-text article retains its own publisher/depositor rights. Abstracts, metadata and full text must be treated as distinct fields and rights classes. The very large source collection also makes this a poor first acquisition target for the present hardware.

Sources:
- [S2ORC project README and release distinction](https://github.com/allenai/s2orc)
- [S2ORC paper: corpus scope and full-text coverage](https://aclanthology.org/2020.acl-main.447/)
- [Semantic Scholar API licence agreement](https://api.semanticscholar.org/license/)

## 4. PubMed Central Open Access Subset — CONDITIONAL at article level

The National Library of Medicine states that PMC full text is not uniformly available for text mining or reuse. The authorised programmatic services expose metadata for all PMC items but full text only where the article's licence or usage rights allow reuse. PMC explicitly restricts systematic retrieval to its designated services and warns against bulk retrieval of articles outside the Open Access Subset.

**Disposition: CONDITIONAL, restricted to individually verified English articles whose exact licence permits the intended commercial training and transformations.** A PMC accession or presence in the archive is not sufficient. Record the article identifier, version, language, exact licence URI/text, author/publisher provenance, retrieval-service route, correction/retraction state, third-party figures/tables and source hash. Exclude non-commercial, no-derivatives where incompatible, all-rights-reserved and ambiguous records. Keep metadata-only records out of the text corpus.

Sources:
- [PMC OAI-PMH API and authorised retrieval rules](https://pmc.ncbi.nlm.nih.gov/tools/oai/)
- [NLM guidance on bulk full-text retrieval](https://support.nlm.nih.gov/knowledgebase/article/KA-03584/en-us)

## 5. Europe PMC Open Access Subset — CONDITIONAL at article level

Europe PMC states that articles in its Open Access Subset remain copyrighted and are made available under differing Creative Commons or similar licences. Its official download documentation instructs users to consult the licence statement attached to each article; the subset is not a single uniform licence. The service provides API and bulk-download routes, but access to a file is not itself a grant for every downstream use.

**Disposition: CONDITIONAL, potentially useful for a carefully filtered scientific-English subset.** Require machine-readable per-article licence checks and preserve the exact licence evidence with each record. Include only licences compatible with commercial model training, corpus transformation and the project's intended checkpoint distribution; exclude NC and unresolved terms. Separately exclude third-party figures, tables, supplementary files and embedded content unless their rights are independently clear. Deduplicate against PMC and other scholarly sources, and protect any benchmark/evaluation material from training.

Sources:
- [Europe PMC Open Access Subset: copyright and per-article terms](https://dev.europepmc.org/downloads/openaccess)
- [Europe PMC REST API documentation](https://europepmc.org/RestfulWebService)

## 6. Project Gutenberg — UK-specific restriction reaffirmed

Project Gutenberg explains that it is based in the United States and makes no representation about a work's copyright status outside the United States. It explicitly directs non-US users to check local law. Its collection also contains some copyrighted works distributed with permission, and the eBook header identifies those cases. Its website terms distinguish human browsing from automated bulk access and direct bulk users to mirrors rather than the main website.

**Disposition: HOLD / CONDITIONAL only after title-, edition- and jurisdiction-level review.** For this UK-based project, a US public-domain indication is not enough. Verify author death date, translator/editor/illustrator rights, publication and edition history, UK copyright term and any special notice in the exact ebook. Preserve the source's licence/trademark notice where applicable. Do not crawl or bulk-download from the main website; any future acquisition must follow the provider's designated distribution route and its current terms. The existing project-wide title-level UK rights requirement remains unchanged.

Sources:
- [Project Gutenberg licence and non-US copyright warning](https://www.gutenberg.org/policy/license)
- [Project Gutenberg permission guidance](https://www.gutenberg.org/policy/permission.html)
- [Project Gutenberg terms of use and automated-access policy](https://www.gutenberg.org/policy/terms_of_use)

## 7. OpenAlex — metadata-only distinction and scale note

OpenAlex states that its core data is CC0, with an exception for its MAG-format snapshot, which is ODC-By. Its snapshot documentation describes a very large periodically changing data release; the October 2026 snapshot is reported at roughly 2 TB across JSONL, Parquet and legacy formats. This is bibliographic/structured metadata, not a licence to retrieve or train on the underlying papers.

**Disposition: CONDITIONAL for CC0 metadata only; exclude linked paper text unless separately licensed.** The project should not download the full snapshot for this small baseline. If metadata later proves useful, select only required fields through the documented API or a narrow export, preserve the release date/schema, and keep metadata separate from text training records. Verify the MAG exception before using any MAG-derived fields.

Sources:
- [OpenAlex data licence](https://github.com/ourresearch/openalex-docs/blob/main/license.md)
- [OpenAlex snapshot download and size documentation](https://help.openalex.org/tutorials/download-the-snapshot/)

## Cross-source implications

1. **Rights layers must remain explicit.** Dataset packaging, annotations, database rights, API access terms and underlying works are separate legal objects. The register must record each independently.
2. **No aggregate licence shortcut.** OSCAR, FineWeb-Edu and S2ORC demonstrate why a top-level badge cannot clear every included document or API use.
3. **Article-level filtering is mandatory.** PMC and Europe PMC are useful only when the exact article licence and all embedded third-party material are handled.
4. **UK copyright checks remain mandatory.** Project Gutenberg's US status does not settle UK status for a title or translation.
5. **Hardware and scope matter.** Multi-terabyte web/scientific corpora are not reasonable first acquisition targets for the current 16 GB laptop. This is a practical deferral, not a statement that smaller legally cleared subsets are impossible.
6. **No benchmark leakage.** Any scientific QA, paper-derived evaluation questions or protected test partitions must remain outside training and tokenizer-fitting data unless a later evaluation protocol explicitly permits otherwise.

## Status

- OSCAR underlying text: HOLD.
- FineWeb-Edu: HOLD.
- S2ORC: HOLD / EXCLUDE under standard non-commercial API terms unless expanded permission is obtained.
- PMC Open Access Subset: CONDITIONAL, article-level only.
- Europe PMC Open Access Subset: CONDITIONAL, article-level only.
- Project Gutenberg: HOLD / CONDITIONAL with UK title-level review.
- OpenAlex: CONDITIONAL for CC0 metadata only; no linked full-text clearance.
- No dataset was downloaded, processed, assigned to a split or approved.
- No training, model/tokenizer modification, paid service, private-access request or contractual action was undertaken.
