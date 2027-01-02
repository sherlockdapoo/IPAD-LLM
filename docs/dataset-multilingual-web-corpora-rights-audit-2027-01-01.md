# Multilingual web-corpus rights and provenance audit

**Research date:** 2027-01-01  
**Scope:** Preliminary rights and provenance screening of mC4, OSCAR, CulturaX and MADLAD-400. No web-corpus files, text records, metadata rows or samples were downloaded or processed.

## mC4 (multilingual C4)

**Disposition: HOLD pending source-page rights and provenance review.**

The AllenAI C4 dataset card identifies C4/mC4 as text extracted from public Common Crawl snapshots and labels the assembled dataset ODC-BY. The card says mC4 uses language identification across more than 100 languages and explicitly states that users are also bound by Common Crawl's terms of use for the content in the dataset. The TensorFlow Datasets catalogue describes 101 languages and a very large corpus; other mirrors/cards report different language totals, so exact counts must be pinned to a release rather than copied between mirrors.

ODC-BY can apply to the database/curation layer, but the dataset card does not grant the rights held by each original website or author. Common Crawl's own terms say crawled content may be subject to separate terms from the content owners. A future candidate would need source URL and crawl timestamp provenance, rights filtering at source/page level, removal handling, privacy review and a documented decision for pages whose licence cannot be established. No dataset-level ODC-BY label clears the underlying pages by itself.

Evidence:
- https://huggingface.co/datasets/allenai/c4
- https://github.com/tensorflow/datasets/blob/master/docs/catalog/c4.md
- https://www.commoncrawl.org/terms-of-use

## OSCAR multilingual corpora

**Disposition: HOLD pending source-work rights, notice/takedown and privacy controls.**

OSCAR describes itself as a multilingual corpus extracted from Common Crawl and reports language-specific original and deduplicated releases. Its official licence notice is unusually explicit: the project does not own the text from which the corpus was extracted; it licenses only the packaging and annotations under CC0; and it provides a notice-and-takedown route under which legitimate requests are removed from the next release.

The CC0 packaging notice therefore does not license the underlying web pages. The project itself acknowledges that distinction. The corpus is useful as a language-coverage and source-discovery lead, but cannot be treated as a blanket public-domain training corpus. Exact release, language subset, record-level URL/crawl metadata, source rights and removal state must be retained. Any future processing must also include privacy, personal-data, sensitive-content and source-quality screening.

Evidence:
- https://oscar-project.org/
- https://oscar-project.github.io/documentation/quickstart/
- https://commoncrawl.org/terms-of-use

## CulturaX

**Disposition: HOLD; not a practical acquisition target for the current local hardware.**

The official CulturaX card says the dataset combines mC4 version 3.1.0 with accessible OSCAR releases through 2023, including 20.19, 21.09, 22.01 and 23.01. It reports 167 languages, approximately 6.3 trillion tokens, 16 TB of Parquet data and approximately 27 TB unpacked. Its licence section says CulturaX follows the licences of mC4 and OSCAR rather than supplying an independent licence for the underlying source text.

The card also warns that personal and sensitive information may remain in the corpus. Cleaning, language identification and deduplication improve utility but do not establish source-work rights, remove every sensitive record or provide a source-owner permission grant. Since its rights chain inherits the mC4/OSCAR/Common Crawl distinctions, CulturaX remains HOLD. Its size is also far beyond the current laptop's available storage, before extraction, deduplication, tokenization or checkpoint space.

Evidence:
- https://huggingface.co/datasets/uonlp/CulturaX
- https://aclanthology.org/2024.lrec-main.377/
- https://www.commoncrawl.org/terms-of-use

## MADLAD-400

**Disposition: HOLD pending source-page rights and privacy review; impractical as a full local acquisition.**

The official AllenAI card describes MADLAD-400 as a document-level dataset based on Common Crawl, using snapshots available through 1 August 2022 and covering 419 languages. It provides clean and noisy variants and labels the dataset ODC-BY. The card's own description says that the corpus is built from Common Crawl. The ODC-BY label on the curated dataset does not grant the copyright or other rights in every underlying crawled document; Common Crawl's terms explicitly leave room for separate content-owner terms.

The current Hugging Face repository listing reports approximately 38.3 TB. This is not a viable full-corpus acquisition for the project's 512 GB laptop storage. A narrow language/source subset would still require immutable release pinning, source URL and crawl provenance, rights/opt-out checks, privacy and quality filters, and a documented deletion path. No data or subset is approved.

Evidence:
- https://huggingface.co/datasets/allenai/MADLAD-400
- https://arxiv.org/abs/2309.04662
- https://www.commoncrawl.org/terms-of-use

## Common Crawl terms — shared dependency

Common Crawl's terms, last updated 7 March 2024 in the reviewed page, govern access to its service and crawled content. They state that crawled content may also be subject to separate terms from the owners of that content. The terms do not purport to grant Common Crawl ownership of every page or a universal copyright licence to every downstream user. Public access to WARC/WET data and the ability to download a crawl therefore do not establish permission to reproduce or train on every embedded work.

The terms also prohibit harvesting personal information for use separately from the crawled content. This is not a substitute for the project's own privacy obligations: corpus processing must minimise personal data, exclude sensitive records and retain a response path for takedown or correction requests. Any future use of the Common Crawl service would require review of the then-current terms and explicit user approval before accepting them.

Evidence:
- https://www.commoncrawl.org/terms-of-use
- https://commoncrawl.org/get-started
- https://commoncrawl.org/overview

## Cross-source decision matrix

| Source | Packaging/database licence evidence | Underlying page rights | Preliminary disposition |
|---|---|---|---|
| mC4 | ODC-BY | Separate website-owner terms may apply | HOLD |
| OSCAR | CC0 for packaging/annotations only | OSCAR says it does not own source text | HOLD |
| CulturaX | Follows mC4 and OSCAR licences | Inherits Common Crawl source-page rights and privacy concerns | HOLD |
| MADLAD-400 | ODC-BY label | Common Crawl source-page rights remain separate | HOLD |

1. Do not equate a dataset/database licence with permission for the underlying web documents.
2. Preserve exact release, language subset, source URL, crawl timestamp, source dataset, record identifier and removal state.
3. Maintain per-record provenance through filtering, deduplication, tokenization and any later training manifest.
4. Apply language-identification validation, near-duplicate checks, privacy minimisation, sensitive-data filtering, security checks and source-quality controls.
5. Keep opt-out and takedown requests actionable across raw data, derived examples, caches and future checkpoints according to the project's approved governance policy.
6. Do not download, access gated data, accept terms or create a sample until the user explicitly authorises the acquisition plan.
7. No source is approved for acquisition or training by this audit. No data was downloaded, copied, sampled, processed or assigned to train, train-validation, dev or final-held-out manifests.
