# HPLT multilingual web-corpus rights and suitability audit

**Research date:** 2027-01-01  
**Scope:** Public HPLT release pages, the HPLT v3.0 dataset card and published release documentation. This is preliminary screening, not legal advice or final rights clearance.

## 146. HPLT Monolingual Datasets 3.0 — HOLD pending underlying-text rights clarification

HPLT v3.0 is a substantial multilingual web-crawl corpus. The official release page describes 198 language/script combinations and approximately 50 TB of compressed data. Its English portion alone is listed at approximately 32.58 TB and 16.28 trillion estimated tokens. The project describes the source material as Internet Archive and Common Crawl crawls spanning 2012–2024.

The release has useful engineering metadata: crawl identifiers and timestamps, source URLs and WARC offsets, language predictions/probabilities, document/segment text, document-quality scores, deduplication metadata, register labels for some languages, and PII annotations. The project reports improved robots.txt opt-out, adult-content and credential filtering, but the release page also displays a language-specific warning where human inspection found an unusually high proportion of adult content. These are valuable screening signals, not proof that every record is safe, rights-cleared or free of sensitive information.

**Critical rights distinction:** HPLT's terms say that HPLT does not own the underlying extracted text and that it licenses the *packaging* of the corpus under CC0. The Hugging Face repository metadata and individual language cards also display CC0 labels. Those labels must not be interpreted as a blanket CC0 grant over the original web pages, books, articles or other source works. A CC0 grant over the database/package does not itself clear copyright, database rights, privacy or other rights in the underlying documents.

**Disposition: HOLD — do not approve v3.0 for training under the current evidence.** The release may be retained as a research lead, but the underlying source-work rights and the legal basis for commercial model training remain unresolved. A source crawl being publicly downloadable, a corpus package being CC0, or a language card displaying CC0 is not sufficient to establish rights in each extracted work.

Before reconsideration:
- Obtain authoritative written clarification from HPLT on exactly what the CC0 grant covers and whether any source-level rights screening or permissions were obtained.
- Require record-level source provenance, including original URL/domain, crawl ID/date, WARC location, document ID/hash, and any available source licence or rights signal.
- Define a conservative allowlist for exact source works with a compatible rights basis; exclude unknown, restrictive, non-commercial, no-derivatives and all-rights-reserved material.
- Preserve the original rights and provenance fields through extraction, filtering, deduplication and any derived corpus.
- Evaluate PII annotations and false-negative risk; remove personal/sensitive records and establish deletion/takedown propagation.
- Verify robots.txt opt-out, adult-content and credential filtering behaviour and residual false negatives; exclude flagged or uncertain records.
- Use quality bins and language confidence cautiously; inspect document samples and domain distributions only after explicit acquisition approval.
- Preserve source-level removal identifiers so future takedown notices can be applied to all derived shards and manifests.
- Keep all benchmark and evaluation material out of training and tokenizer fitting.

## 147. HPLT Pool 4.0 — HOLD; raw processing pool, not a training-ready corpus

The official HPLT v4.0 page describes the HPLT Pool as close to 440 TiB of compressed documents and metadata across 194 languages, assembled from Internet Archive, Common Crawl and ArchiveBot crawls. Its published description says the pool is intended for replication and follow-up research such as language identification, enrichment, filtering and alignment, and explicitly says it is not directly suitable for language engineering. The page describes HTML and PDF source material and a three-file layout that separates text, markup and metadata. A subsequent cleaned/filtered monolingual release is described as forthcoming.

The HPLT project deliverable describes v4 processing as involving early robots.txt filtering, language identification, global deduplication, PII/adult-content annotations and quality scoring. The pool page itself does not provide a sufficiently clear underlying-text licence grant in the reviewed material. The v3 packaging-only CC0 terms must not be assumed to apply to v4.

**Disposition: HOLD — not a training candidate at this stage.** It is a very large raw research pool, with unresolved underlying-text rights and no reviewed final cleaned release. Its scale also makes it unsuitable as an acquisition target for the current local-first laptop workflow.

Before reconsideration:
- Wait for the final cleaned/filtered v4 language datasets and inspect their exact release-specific terms; do not transfer v3 terms to v4.
- Require clear documentation of source-level rights, filtering, provenance, removal and privacy controls.
- Assess actual storage, memory, compute and quality requirements before considering any subset; the 440 TiB pool is far beyond the project's local storage capacity.
- Do not download or access the pool as part of this research-only task.

## Project relevance and recommendation

HPLT is an important multilingual data-engineering reference, particularly for provenance-rich web-crawl processing and language coverage. It is **not currently an approved or practical training source** for IPAD LLM. The v3 CC0 packaging statement does not resolve underlying text rights, while v4 is an intermediate-scale raw pool and its reviewed page does not establish a training licence.

For the current 5.31M-parameter baseline and local-first laptop, the next useful step is to finish rights screening and shortlist small, explicitly licensed, source-verifiable text collections. Do not plan around multi-terabyte or petabyte-scale web corpora.

## Primary evidence

- HPLT, [Monolingual Datasets 3.0](https://hplt-project.org/datasets/v3.0) — release scale, processing, metadata, per-language catalogue and terms/takedown.
- HPLT, [HPLT Pool / v4.0](https://hplt-project.org/datasets/v4.0) — raw pool scope, scale, file layout and stated research purpose.
- HPLT, [Data release 3 download catalogue](https://data.hplt-project.org/three/) — 198 languages, 50 TB compressed, CC0 packaging statement and takedown policy.
- Hugging Face, [HPLT/HPLT3.0 dataset card](https://huggingface.co/datasets/HPLT/HPLT3.0) — metadata licence tag, repository notice that data are not hosted on Hugging Face, release description and full source/terms text.
- HPLT, [Deliverable D3.2: Clean and filtered datasets augmented with metadata](https://hplt-project.org/HPLT_D3_2_Clean_and_filtered_data_sets_augmented_with_metadata.pdf) — v4 pool/release processing context.

**No HPLT data, sample, metadata file or crawl record was downloaded, copied, sampled or processed. No licence, access agreement or terms were accepted. No HPLT source is approved or assigned to any split.**
