# CC-100 and OPUS-100 multilingual corpus rights audit

**Research date:** 2027-01-01  
**Scope:** Official corpus pages, Hugging Face dataset cards, Common Crawl terms, and the OPUS-100 preparation repository. Preliminary screening only; not legal advice or final rights clearance.

## 148. CC-100 — HOLD pending underlying web-content rights and privacy clearance

CC-100 is a monolingual web-crawl corpus intended for language-model pretraining. Its official description says it was assembled from URLs and paragraph indices supplied by CC-Net, using Common Crawl snapshots from January–December 2018. It covers more than 100 language/script variants, including romanised subsets. The current Hugging Face card identifies the dataset licence as **unknown**, not MIT or CC0.

The dataset card says the University of Edinburgh preparation work makes no intellectual-property claim over the corpus preparation and expressly binds users to Common Crawl's Terms of Use for the content. It also warns that personal and sensitive information may be present and must be considered before use in text-generation training. The card's source-data, curation-rationale, bias and limitations fields are incomplete.

Common Crawl's Terms of Use state that crawled content remains the responsibility of the originating publisher/site and may be subject to separate source-site terms. They require users to respect third-party rights. The terms also include broad indemnification language covering use of crawled content in AI/ML systems, including development, training and deployment. Public download availability is not a licence from each source publisher.

**Disposition: HOLD — not approved for training.** There is no standalone compatible dataset-content licence in the reviewed official materials; the underlying pages have heterogeneous rights, and the card explicitly flags privacy/sensitive-information risk.

Before reconsideration:
- Require a source-level rights allowlist and evidence that the exact underlying work permits the intended training and distribution use.
- Do not treat the MIT licence on CC-Net's processing code as a licence for CC-100 text.
- Preserve source URL/domain, crawl snapshot, paragraph/document boundaries and provenance identifiers wherever available.
- Establish a documented privacy review, minimisation and deletion process; do not retain personal identifiers or sensitive personal material.
- Assess source-site terms and opt-out/removal history; retain a mechanism to propagate takedowns into all derived shards and manifests.
- Inspect language quality, duplicate contamination, domain skew, malformed text and sensitive-content false negatives.
- Keep benchmark and evaluation material isolated from training and tokenizer fitting.

## 149. OPUS-100 — HOLD as an aggregate; source-by-source rights review required

OPUS-100 is an English-centric multilingual parallel corpus covering 100 languages. The official OPUS description reports approximately 55 million sentence pairs across 99 language pairs. It was assembled by randomly sampling from the broader OPUS collection, which contains heterogeneous sources including movie subtitles, GNOME documentation and Bible text. The corpus authors state that they did not curate or balance the source domains: they downloaded available corpora for each language pair and concatenated them.

The official description documents train, development and test splits and says the sampling procedure filtered sentence-level overlap across train and development/test, including cross-lingual reuse of English sentences. These original splits and mappings must be preserved if the corpus is ever considered for a separate translation-evaluation workflow. The dataset is translation-oriented parallel text, not a general-purpose conversational corpus.

The current Hugging Face dataset card labels the licence **unknown**. The OPUS-100 preparation repository describes scripts used to build the corpus; the repository's code licence, if present, would not automatically license every upstream text source. OPUS itself identifies individual corpora and versions separately, and its resource-specific documentation must be used to identify the licence and conditions for each component.

**Disposition: HOLD — do not approve the aggregate for training.** The mixed-source construction and unknown aggregate licence prevent a blanket rights decision. Each included OPUS corpus/version and each source-work category requires its own rights, attribution, privacy and redistribution review. In particular, subtitle material and other third-party text cannot be treated as cleared merely because it is available through OPUS.

Before reconsideration:
- Obtain the exact OPUS-100 release manifest and enumerate every upstream corpus, version, language pair and record lineage.
- Retrieve and retain each upstream corpus's own licence, terms, attribution and third-party exclusions.
- Exclude any source with non-commercial, no-derivatives, unknown, missing or otherwise incompatible rights under current project policy.
- Preserve OPUS-100's original train/dev/test and zero-shot evaluation boundaries; do not move test material into training or tokenizer fitting.
- Detect cross-source duplicates and sentence-level overlap against all other project corpora.
- Review source domains for privacy, sensitive content, subtitle provenance and translation quality.
- Treat the corpus as a possible future translation-specific resource only; it is not a substitute for a clean general-text pretraining corpus.

## Comparative decision

| Source | Current decision | Principal blocker |
|---|---|---|
| CC-100 | HOLD | Dataset licence unknown; Common Crawl source terms and source-work rights remain; personal/sensitive information is explicitly flagged. |
| OPUS-100 | HOLD as aggregate | Dataset licence unknown; mixed upstream corpora and their per-version rights have not been reconciled. |

**No CC-100 or OPUS-100 data, samples, metadata files or source text were downloaded, copied, sampled or processed. No source is approved or assigned to train, train-validation, dev or final-held-out.**

## Primary evidence

- CC-100, [official corpus page](https://data.statmt.org/cc-100/) and [Hugging Face dataset card](https://huggingface.co/datasets/statmt/cc100).
- Common Crawl, [Terms of Use](https://commoncrawl.org/terms-of-use/).
- OPUS, [OPUS-100 official corpus description](https://opus.nlpl.eu/opus-100.php).
- Helsinki-NLP, [OPUS-100 Hugging Face dataset card](https://huggingface.co/datasets/Helsinki-NLP/opus-100).
- EdinburghNLP, [OPUS-100 preparation repository](https://github.com/EdinburghNLP/opus-100-corpus).
- OPUS, [corpus catalogue and resource-specific documentation](https://opus.nlpl.eu/).
