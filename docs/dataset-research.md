# Dataset research and licensing assessment

Research snapshot: 2026-12-31.
Status: research only. No dataset is approved, downloaded, or processed for model development.

This catalogue records the exact Hugging Face Hub revision observed during research. Revisions are commit identifiers, not moving branch names. Row counts and storage sizes are Hub-reported metadata and may represent multiple configurations or splits; they are not token counts. A candidate remains blocked until the exact subset, licence text, upstream terms, attribution, privacy, safety and intended use are reviewed and explicitly approved.

## Candidate assessment

| Dataset | Capability | Observed licence | Pinned Hub revision | Rows / storage observed | Decision |
|---|---|---|---|---|---|
| [FineWeb](https://huggingface.co/datasets/HuggingFaceFW/fineweb) | General language, knowledge | ODC-BY-1.0 | 9bb295ddab0e05d785b879661af7260fed5140fc | 52,453,695,892 rows; ~54.8 TB | Defer: enormous, attribution and Common Crawl provenance/privacy review required |
| [FineWeb-Edu](https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu) | Educational text, knowledge | ODC-BY-1.0 | 87f09149ef4734204d70ed1d046ddc9ca3f2b8f9 | Not established in this query | Candidate: classifier-scored educational web text; review source rights and quality proxy |
| [Cosmopedia v0.1](https://huggingface.co/datasets/HuggingFaceTB/cosmopedia) | Educational explanations, knowledge | Apache-2.0 (Hub card) | 0ae6ec63f91742bd2d1eaef4f02232c55d719385 | 31,064,744 rows; ~92.2 GB | Candidate: synthetic generated text; measure factuality, style and repetition |
| [SmolLM-Corpus](https://huggingface.co/datasets/HuggingFaceTB/smollm-corpus) | Education, knowledge, code | ODC-BY-1.0 (Hub card) | 3ba9d605774198c5868892d7a8deda78031a781f | Not established in this query | Defer: composite; review each subset and upstream licence separately |
| [OASST1](https://huggingface.co/datasets/OpenAssistant/oasst1) | Assistant-style conversation, instruction following | Apache-2.0 | fdf72ae0827c1cda404aff25b6603abec9e3399b | 88,838 Hub rows; ~231.5 MB | Exclude as released: Hub metadata identifies 35 languages; not human-to-human conversation. Any English-only extraction requires separate exact-subset and rights review |
| [UltraChat 200k](https://huggingface.co/datasets/HuggingFaceH4/ultrachat_200k) | Conversation, instruction following | MIT (Hub card) | 8049631c405ae6576f93f445c6b8166f76f5505a | 515,311 Hub rows; ~1.62 GB | Candidate: model-generated dialogue; inspect provenance, repetition and quality |
| [Tulu 3 SFT mixture](https://huggingface.co/datasets/allenai/tulu-3-sft-mixture) | Instructions, reasoning, maths, code | ODC-BY-1.0 collection; mixed upstream terms | b14afda60f1bbebe55d5d2fa1e4df5042f97f8be | 939,343 Hub rows; ~1.41 GB | Do not ingest wholesale: includes non-commercial and heterogeneous subsets |
| [No Robots](https://huggingface.co/datasets/HuggingFaceH4/no_robots) | Human-written instructions | CC-BY-NC-4.0 | e6f9a4ac5c37faeb744ba9ecf0473184d7f8105b | 10,000 rows; ~22.1 MB | Exclude under default commercial-use policy |
| [AI2 ARC](https://huggingface.co/datasets/allenai/ai2_arc) | Science, reading comprehension, reasoning | CC-BY-SA-4.0 | 210d026faf9955653af8916fad021475a3f00453 | 7,787 rows; ~1.22 MB | Candidate only after share-alike and benchmark-contamination review |
| [GSM8K](https://huggingface.co/datasets/openai/gsm8k) | Maths and reasoning | MIT (Hub card) | 740312add88f781978c0658806c59bc2815b9866 | 17,584 Hub rows; ~5.90 MB | Evaluation candidate; split isolation and contamination review before assigning any split |
| [OpenMathInstruct-2](https://huggingface.co/datasets/nvidia/OpenMathInstruct-2) | Maths, reasoning | CC-BY-4.0 | 469216e3f46f4dacf476b382e192485ea51a143e | 21,972,791 Hub rows; ~12.6 GB | Candidate: synthetic solutions; source-problem overlap with GSM8K/MATH requires decontamination |
| [SciQ](https://huggingface.co/datasets/allenai/sciq) | Science, reading comprehension | CC-BY-NC-3.0 | 2c94ad3e1aafab77146f384e23536f97a4849815 | 13,679 rows; ~4.68 MB | Exclude under default commercial-use policy |
| [The Stack v2](https://huggingface.co/datasets/bigcode/the-stack-v2) | Programming, technical knowledge | other; gated terms | b84e2366c1d9e6966a869939bf9c74e848cf28ac | 5,138,458,090 Hub rows; ~724 GB | Exclude pending agreement and per-repository licence/attribution/removal review |
| [CodeParrot Clean](https://huggingface.co/datasets/codeparrot/codeparrot-clean) | Python code | No explicit licence surfaced in inspected metadata | 35a59fb025bc0a102f7d96eac09d145b896d487b | 5,170,076 rows; ~12.8 GB | Exclude until licence and source repository rights are clarified |
| [OpenWebMath](https://huggingface.co/datasets/open-web-math/open-web-math) | Mathematical web text | Not established from inspected metadata | fde8ef8de2300f5e778f56261843dab89f230815 | Card reports 6.3M documents / 14.7B tokens | Exclude until exact licence and Common Crawl terms are verified |

## Additional findings

- The Tulu 3 mixture card explicitly says some component datasets are non-commercial. Its aggregate ODC-BY-1.0 label is not sufficient to clear all constituent data.
- The Stack v2 requires acknowledgement of access terms; its contents retain original repository licences and bulk download has additional agreement requirements.
- common-pile/stack-v2 did not resolve to an official Hub dataset in the exact-ID lookup. It is not treated as a verified source.
- A dataset card's licence tag is evidence to investigate, not a legal opinion or a substitute for reading the full licence and upstream terms.
- The exact revision is pinned here for reproducibility. The selected subset and split are still unresolved for every candidate.

## 2026-12-29 English-only audit addendum

The detailed source-by-source decision ledger is now maintained in [dataset-source-register.md](dataset-source-register.md). Important corrections:

- CEDD (Claire English Dialogue Dataset, CC-BY-SA subset) is monolingual English at pinned Hub revision `3704bf27bb314a8f89f3c476246f0bc8a0e79922`; its card reports 466,391 conversations and around 111M words. It is a mixed-source corpus, including 56M words of Europarl and 37M words of AirDialogue, and each source retains its own licence/conditions. Share-alike and component-level review are required.
- DataHive English 100 Hours, Open Yap 1K and CANDOR v2.2 are promising natural-conversation leads, but their text/transcript rights, exact release identity, privacy controls and agreement terms still need review. Audio hours are not text-token counts.
- FutureBeeAI's public sample terms limit samples to suitability evaluation and prohibit research/model training. Its standard purchased-data policy is not a substitute for a dataset-specific written agreement.
- OASST1 and OASST2 are multilingual as released and are excluded from the English-only shortlist. They are assistant-style conversation trees, not natural human-to-human chat.
- No new source is approved, acquired or processed by this addendum.

## Current selection status

No source has APPROVED status. This 2026-12-26 snapshot is superseded by the 2026-12-29 English-only source audit in [dataset-source-register.md](dataset-source-register.md). In particular, OASST1 and OASST2 are excluded as released because their Hub metadata identifies 35 languages; they are not human-to-human general conversation. The current conversation leads requiring focused review are DataHive English 100 Hours, Open Yap 1K, CANDOR v2.2 and CEDD. FutureBeeAI is a paid commercial enquiry lead only; its public samples are not licensed for research or model training. English-only text, exact source revisions, upstream rights and model distribution rights remain mandatory gates. Benchmark datasets must remain separate from training corpora.

## Token-budget planning

The following are planning scenarios, not training instructions or measured optima. They use 5× / 20× / 50× tokens per parameter as low / reference / high planning multipliers. The 20× reference is inspired by compute-optimal scaling research, but extrapolating it to a 5.31M model is uncertain: the cited experiments focused on models from roughly 70M parameters upward, and the best token budget depends on compute, data quality, architecture, repetition and objective.

| Model size scenario | Conservative (5×) | Moderate (20×) | Ambitious (50×) |
|---|---:|---:|---:|
| Current 5.31M | 26.6M tokens | 106.2M tokens | 265.5M tokens |
| Future 100M | 0.5B tokens | 2B tokens | 5B tokens |
| Future 1B | 5B tokens | 20B tokens | 50B tokens |
| Future 7B | 35B tokens | 140B tokens | 350B tokens |

These figures are total tokens seen by the optimiser, not unique corpus tokens. Repeated epochs increase tokens seen without increasing corpus diversity. A later training phase must choose a token budget only after profiling the actual device, establishing a validation baseline, and measuring learning curves and overfitting.

## Storage planning assumptions

The current JSONL token representation is human-inspectable but storage-inefficient. For rough capacity planning only, assume 4–8 bytes per token for JSON integer text plus separators, before metadata, source text, indexes and filesystem overhead. Thus 100M processed tokens could occupy approximately 0.4–0.8 GB for token arrays alone. This is an estimate, not a measurement. A future packed binary format could reduce token storage, but requires a versioned format migration and compatibility tests. Raw data storage depends heavily on source format and compression; use actual source file sizes and measured processed output sizes before provisioning.

## References

- Official dataset cards and Hub metadata linked in the table; pinned revisions are the exact commit SHAs inspected on 2026-12-26.
- Hoffmann et al., [Training Compute-Optimal Large Language Models](https://arxiv.org/abs/2203.15556), NeurIPS 2022. The paper studies the trade-off between model parameters, tokens and compute; it does not prescribe a universal multiplier for this project.

## Commercial-use, attribution and subset review

The summaries below describe the general obligations associated with the observed licence identifier. They are not a legal clearance of the dataset contents or upstream records.

| Observed licence | Commercial use at licence level | Attribution / conditions to review |
|---|---|---|
| ODC-BY-1.0 | Generally permitted | Attribute the database/source, retain required notices, link the licence and indicate changes as required by the licence |
| Apache-2.0 | Permitted | Include the licence and applicable NOTICE/copyright notices; preserve relevant attribution and state changes where required |
| MIT | Permitted | Include the copyright and permission notice with copies or substantial portions |
| CC-BY-4.0 | Permitted | Give appropriate credit, link the licence, indicate changes and avoid implying endorsement |
| CC-BY-SA-4.0 | Permitted | Give appropriate credit and assess ShareAlike obligations for adaptations and redistribution |
| CC-BY-NC-4.0 / CC-BY-NC-3.0 | Not permitted for commercial use | Attribution is required, but the non-commercial restriction makes these incompatible with the default project policy |
| other, unknown, mixed or gated terms | Not established | Do not acquire or ingest until exact terms and upstream rights are reviewed |

Important source-specific conclusions:

- FineWeb, FineWeb-Edu and the SmolLM-Corpus carry ODC-BY metadata, but the underlying web-source provenance, subset-level terms and privacy risks still require review.
- Cosmopedia has Apache-2.0 collection metadata, but its synthetic content still requires quality review. OASST1 is excluded as released because it is multilingual and assistant-style; its Apache-2.0 collection metadata does not override the English-only project policy. The Tulu 3 mixture has ODC-BY collection metadata but includes non-commercial and heterogeneous upstream subsets, so it must not be ingested wholesale.
- UltraChat 200k and GSM8K have MIT metadata; preserve the required copyright and permission notices and check the exact source card and revision.
- AI2 ARC and OpenMathInstruct-2 have Creative Commons attribution/share-alike or attribution terms; benchmark overlap and redistribution obligations need separate review.
- No Robots and SciQ are non-commercial and remain excluded under the default policy.
- The Stack v2 is gated and retains per-repository original licences; its aggregate metadata is not a substitute for per-repository rights review.
- CodeParrot Clean and OpenWebMath remain excluded because the exact applicable licence was not established in the inspected metadata.

### Subset and language status

The Hub commit SHA is pinned for each candidate, but the exact configuration/subset and split to be used have not yet been selected and pinned for any candidate. The word "default" in the research-only helper is a placeholder, not an approved subset. This is a deliberate blocker: no candidate can pass the source approval gate until the exact subset and its terms are recorded.

OASST1 is multilingual. For the other candidates, language coverage must be confirmed against the exact configuration and source card before ingestion; do not assume that a dataset-level label or a broad corpus description establishes its language distribution.

### Privacy, safety and quality risks

Web-crawl datasets may contain personal information, copyrighted source material, boilerplate and unsafe content. Conversation datasets may contain user-provided personal information, moderation-sensitive content or malformed message trees. Synthetic datasets may contain factual errors, repetitive patterns or model-generated artifacts. The Phase 3 heuristic filters are an initial screening layer, not a guarantee that all such material is detected. Each chosen subset requires sampling, manual review, duplicate/contamination checks and documented rejection thresholds before approval.


## 2026-12-30 focused source audit

The 2026-12-30 additions and decisions are recorded in the [Phase 3 dataset source register](dataset-source-register.md). New high-impact findings:

- LANA-CASE explicitly prohibits AI training and allows only non-commercial research/teaching: exclude.
- Spoken BNC2014 is restricted to non-commercial research/teaching; Trinity Lancaster is CC BY-NC: exclude under the commercial-use policy.
- Santa Barbara Corpus is CC BY-ND 3.0 US: hold pending qualified review of no-derivatives implications.
- WikiText-103 is approximately 103M tokens from English Wikipedia and carries CC BY-SA/GFDL metadata: hold for attribution and ShareAlike review.
- Stack Exchange content has post/revision-date-dependent CC BY-SA versions (2.5, 3.0, 4.0); exact dump and post-level metadata are required: hold.
- DeepMind Mathematics Dataset is generated by an Apache-2.0-licensed generator; TFDS lists about 2M train and 10K test examples. Treat as a conditional synthetic supplement, not automatically cleared training data.
- GSM8K card lists 7,473 train and 1,319 test examples, MIT licence and an estimated 1.7% disagreement rate; train-only use remains conditional.
- MathQA card lists 29,837 train / 4,475 validation / 2,985 test, Apache-2.0 metadata, but source questions come from AQuA-RAT: hold until upstream rights are resolved.
- PMC's current service groups article licences into commercial-use, non-commercial and other buckets. Only exact English CC0/CC BY articles are shortlisted for conservative review; bulk retrieval must use PMC-authorised services.
- The Stack v2 remains gated and requires an agreement for bulk download, source-level original licences, removal updates and adherence to Software Heritage's code-model principles. No agreement was accepted.
- Common Voice Spontaneous Speech 6.0 English is listed as CC0 audio/ASR data, but no standalone text transcript release was verified; it is not a text-only baseline corpus.

No data was downloaded, accessed behind a gate, processed or used for training. No source is approved.


## 2026-12-30 educational-text rights audit

A further review of public educational text and public-domain book routes is recorded in [dataset-source-register.md](dataset-source-register.md). Key corrections and findings:

- Common Pile OERCommons (9,339 docs / ~0.1 UTF-8 GB), LibreTexts (62,269 / ~5.3 GB), PressBooks raw (106,881 / ~1.5 GB) and PressBooks filtered (54,455 / ~0.6 GB) all expose per-document licence metadata, but their cards explicitly warn about licence laundering/inaccurate metadata. All remain HOLD until original documents and upstream components are verified.
- Harvard's Public Domain Corpus reports about 220B machine-readable tokens and mentions LLM training, but its corpus access policy limits use to non-profit, educational and research uses and requires binding terms. It is excluded from the commercial-training shortlist absent compatible written permission.
- Project Gutenberg's US public-domain status does not establish UK public-domain status; its own licence directs non-US users to check local law. Every title requires UK rights and ebook-notice review.
- OpenStax's general textbook library is CC BY-NC-SA 4.0, but some individual legacy titles have book-level CC BY 4.0 notices. The general library remains excluded; only exact title-level CC BY 4.0 candidates may be reconsidered after third-party-content review.
- WikiText-103 remains a rights hold: its Hub card records English content and CC BY-SA 3.0/GFDL metadata; reported 100M+ tokens are not an approval or a token count measured by IPAD LLM.

All size figures above come from public dataset cards, not IPAD LLM processing. No data was downloaded or processed; no source is approved.

## Additional Common Pile source leads

Two further Hugging Face dataset cards were inspected through repository metadata and README only:

- Common Pile Project Gutenberg raw: pinned revision `01dc90a5002f8977c7fb03a372c14bca29c65cf1`, 71,810 documents and about 26.2 UTF-8 GB. It selects English works marked Public Domain in supplied metadata and includes PG19 books described as over 100 years old. The card warns about licence laundering; UK title-level rights review is still required.
- Common Pile Data Provenance Initiative filtered: pinned revision `8f5afcf585e4618ff12f5b6d49cb5242faf5afbd`, 3,508,518 documents and about 3 UTF-8 GB. It describes English or code supervised text with source/licence annotations and recognised public-domain sources, but its own card warns of incorrect licence assignments. Treat it as a heterogeneous discovery index, not an automatically cleared general-text corpus.

Both remain HOLD. No data files were downloaded or processed.

## 2026-12-30 programming-source audit

A further review identified `kenhktsui/github-code-permissive-sample` at pinned revision `a7f9c80f47669b89ba4aa0bc03a95dfbec6d0f3b`. Its card reports 3,211,428 code rows (2,569,156 train / 642,272 test) and says it samples CodeParrot GitHub Code by five repository licence labels (MIT, Apache-2.0, BSD-2-Clause, BSD-3-Clause and CC0-1.0). It is described as a code-language-classifier dataset, not a code language-model corpus. Repository-level labels do not establish file-level rights, especially for vendored/generated content; exact language composition and PII/secrets screening are also unverified. **HOLD**.

Software Heritage's official FAQ says it does not pre-screen repositories for licence declarations, derived licence metadata is not guaranteed correct, and missing licence data should be treated as no reuse permission. Its bulk-access terms prohibit significant extraction from the archive. Its code-LLM statement asks for open model licensing, precise training-data identifiers and author exclusion mechanisms. Treat Software Heritage as a provenance/identifier source, not an unrestricted bulk-code download route.

Sources: [sample dataset card](https://huggingface.co/datasets/kenhktsui/github-code-permissive-sample), [CodeParrot parent card](https://huggingface.co/datasets/codeparrot/github-code), [Software Heritage FAQ](https://www.softwareheritage.org/software-heritage-faq/), [bulk-access terms](https://www.softwareheritage.org/legal/bulk-access-terms-of-use/), [code-LLM statement](https://www.softwareheritage.org/2023/10/19/swh-statement-on-llm-for-code/).

No code files were downloaded or processed.

## EEBO-TCP technical eligibility review

The TCP FAQ, machine-readable release lists and original capture specification were reviewed. The source remains CONDITIONAL and the following controls are required:

- Use the official released-title list, released-file MARC list and EEBOdat production log to reconcile TCP IDs and exclude pipeline/unreleased records. The raw bulk archive contains an approximately 4,080-file unedited/partly edited tranche without bibliographic headers; do not ingest it.
- TCP's `LANG` tags are optional, applied only when editors are sure and only at the highest level where a language predominates. Mixed-language works can have English and Latin/French divisions; missing `LANG` does not imply English. Require language identification and manual review at document/section level.
- The capture specification's 99.995% transcription accuracy is a target, not a measured guarantee for every file. Text is diplomatic, preserving historical spelling and original printer errors. Some mathematics, non-Latin alphabets, handwritten additions and text embedded in images are omitted or specially marked.
- Prefer P4 XML as the immutable source because TCP recommends it and it contains UTF-8 and MARC-based headers. P5 conversion is described as largely but not completely lossless.
- The 1.6B-word estimate is derived from a rough 6.89-bytes-per-word factor applied to file size from a sample of about 700 files; it is not a measured word or token count.

Full eligibility checklist and primary sources are in [dataset-source-register.md](dataset-source-register.md). No files, release lists or images were downloaded; no acquisition or processing is authorized.

## 2026-12-31 continued discovery

The expanded candidate audit, including pinned Hub revisions, declared licences, reported row counts, category coverage, and source-specific HOLD/CONDITIONAL decisions, is recorded in [dataset-discovery-addendum-2026-12-31.md](dataset-discovery-addendum-2026-12-31.md). It is research only; no candidate is approved for acquisition.

## 2026-12-31 mathematics follow-up

The focused mathematics source audit, including the DeepMind procedural mathematics release, GSM8K provenance limitations, MATH competition-content rights hold and Lean formal-mathematics task provenance, is recorded in [dataset-mathematics-discovery-2026-12-31.md](dataset-mathematics-discovery-2026-12-31.md). All candidates remain CONDITIONAL or HOLD; benchmark splits remain protected and no acquisition is approved.


## 2026-12-31 programming documentation follow-up

The focused first-party programming documentation audit, including the Rust book, Go's canonical repository and MDN's split prose/code licensing, is recorded in [dataset-programming-discovery-2026-12-31.md](dataset-programming-discovery-2026-12-31.md). All three sources remain CONDITIONAL pending pinned-release, file-level rights, attribution and extraction-quality review. No source is approved for acquisition.


## 2026-12-31 open-web and educational-text audit

The focused review of Common Crawl, Wikisource and Open Textbook Library is recorded in [dataset-open-web-education-discovery-2026-12-31.md](dataset-open-web-education-discovery-2026-12-31.md). Common Crawl is treated as a discovery substrate rather than blanket rights clearance; Wikisource requires source-work and UK rights checks; Open Textbook Library titles require exact edition and licence review. All remain HOLD or CONDITIONAL. No data was downloaded or approved.


## 2026-12-31 encyclopaedic, scientific and education-source audit

The focused review of Wikidata, Open Library catalogue metadata, NASA NTRS document-level rights, OpenLearn, Khan Academy and CK-12 is recorded in [dataset-encyclopaedic-science-education-discovery-2026-12-31.md](dataset-encyclopaedic-science-education-discovery-2026-12-31.md). Wikidata and Open Library are conditional structured-data/metadata leads only; NTRS requires per-document rights review; OpenLearn, Khan Academy and CK-12 are excluded under current commercial-training policy. No data was downloaded or approved.


## 2026-12-31 literature, scholarly publishing and UK public-record audit

The focused review of Project Gutenberg, Library of Congress Selected Digitized Books, DOAJ, DOAB, Europeana and the UK Open Government Licence is recorded in [dataset-literature-scholarly-uk-public-records-2026-12-31.md](dataset-literature-scholarly-uk-public-records-2026-12-31.md). Book and object rights require item-level review; CC0 catalogue metadata does not license indexed full text; OGL applies only where explicitly attached to the specific public-sector information. No data was downloaded or approved.


## 2026-12-31 peer-reviewed science and UK parliamentary/government audit

The focused review of PLOS, eLife, the UK Open Parliament Licence, GOV.UK content terms and data.gov.uk catalogue metadata is recorded in [dataset-science-parliament-government-discovery-2026-12-31.md](dataset-science-parliament-government-discovery-2026-12-31.md). PLOS/eLife are conditional article-level candidates; Parliament and GOV.UK require exact resource-level licence checks; data.gov.uk catalogue metadata rights do not transfer to underlying resources. No files were downloaded or approved.


## 2026-12-31 open textbooks and scholarly full-text rights audit

The focused review of Wikibooks, LibreTexts, MIT OpenCourseWare, arXiv bulk full-text access and OpenAlex metadata is recorded in [dataset-open-textbooks-scholarly-rights-discovery-2026-12-31.md](dataset-open-textbooks-scholarly-rights-discovery-2026-12-31.md). Wikibooks/LibreTexts require per-page licence and model-distribution review; MIT OCW is excluded under the project's commercial-training-compatible source policy; arXiv bulk access is not a training licence; OpenAlex CC0 metadata does not clear linked full text. No files were downloaded or approved.


## 2026-12-31 UK legal and archival text audit

The focused review of legislation.gov.uk, Courts and Tribunals Judiciary publications, The National Archives website and archival records is recorded in [dataset-uk-legal-archival-text-discovery-2026-12-31.md](dataset-uk-legal-archival-text-discovery-2026-12-31.md). legislation.gov.uk and Judiciary publications are conditional OGL candidates subject to document/version and content review; bulk archival records remain on hold because catalogue/public-record status does not itself clear copyright. No files were downloaded or approved.


## 2026-12-31 Wikimedia encyclopaedic and news audit

The focused review of English Wikipedia and English Wikinews is recorded in [dataset-wikimedia-encyclopaedia-news-discovery-2026-12-31.md](dataset-wikimedia-encyclopaedia-news-discovery-2026-12-31.md). Wikipedia is conditional pending per-page provenance and legal review of CC BY-SA/GFDL implications; Wikinews is conditional as a historical corpus with publication-date-specific CC BY terms and became read-only on 4 May 2026. No dumps were downloaded or approved.


## 2026-12-31 European Union official text audit

The focused review of EUR-Lex, European Commission publications and European Parliament open data is recorded in [dataset-eu-official-text-discovery-2026-12-31.md](dataset-eu-official-text-discovery-2026-12-31.md). These are conditional candidates: EUR-Lex legal acts, CC BY 4.0 editorial text and CC0 metadata require separate handling; Commission publications need individual copyright-page review; Parliament open-data terms apply to portal datasets, not automatically to all website documents. No files were downloaded or approved.


## 2026-12-31 U.S. federal text audit

The focused review of GovInfo, the Federal Register and Congressional Record is recorded in [dataset-us-federal-text-discovery-2026-12-31.md](dataset-us-federal-text-discovery-2026-12-31.md). These are conditional candidates: 17 U.S.C. §105 applies to federal employee works created in official duties, not every item hosted by government; GovInfo warns about embedded third-party material. No files were downloaded or approved.


## 2026-12-31 contemporary English corpus and news metadata audit

The focused review of GDELT, COCA and the NOW corpus is recorded in [dataset-contemporary-english-news-corpora-discovery-2026-12-31.md](dataset-contemporary-english-news-corpora-discovery-2026-12-31.md). GDELT is conditional for its own metadata only, not underlying article text; COCA and NOW remain on hold pending explicit commercial AI-training and downstream-use permission. No files were downloaded or approved.


## 2026-12-31 instruction-following and assistant-dialogue audit

The focused review of OpenAssistant OASST1 and Databricks Dolly 15k is recorded in [dataset-instruction-following-oasst-dolly-audit-2026-12-31.md](dataset-instruction-following-oasst-dolly-audit-2026-12-31.md). OASST1 is conditional under Apache-2.0, subject to privacy/safety review and conversation-tree split controls; Dolly remains conditional under CC BY-SA 3.0 with a 15,011-versus-15,014 row-count discrepancy. No records were downloaded or approved.

## 2026-12-31 reasoning and mathematical problem-solving follow-up

The focused review of Natural Questions, StrategyQA, AQuA-RAT and the DeepMind procedural mathematics dataset is recorded in [dataset-reasoning-mathematical-problem-solving-discovery-2026-12-31.md](dataset-reasoning-mathematical-problem-solving-discovery-2026-12-31.md). Natural Questions and StrategyQA remain HOLD; AQuA-RAT and the DeepMind generator remain CONDITIONAL pending data-level rights, provenance, release-pinning and quality verification. No files were downloaded or approved.

## 2026-12-31 educational question-answering follow-up

The focused review of OpenBookQA, WikiQA, SciQ, Natural Questions and AI2 ARC is recorded in [dataset-educational-question-answering-discovery-2026-12-31.md](dataset-educational-question-answering-discovery-2026-12-31.md). OpenBookQA and WikiQA remain HOLD pending dataset-content rights; SciQ is excluded under current policy; Natural Questions and StrategyQA remain HOLD; ARC remains conditional under the existing review. No records were downloaded or approved.


## 2026-12-31 English literature and broad-corpus rights follow-up

The focused review of ELTeC-eng, the Library of Congress Selected Digitized Books package, Harvard Library Public Domain Corpus and PleIAs Common Corpus is recorded in [dataset-english-books-open-corpus-discovery-2026-12-31.md](dataset-english-books-open-corpus-discovery-2026-12-31.md). ELTeC-eng and the LoC OCR package are conditional pending UK title-level rights and QA; Harvard's corpus text is excluded under its non-profit/educational/research-only use policy; Common Corpus is HOLD wholesale and may only be reconsidered as a document-level rights-filtered subset. No data was downloaded or approved.


## 2026-12-31 large English web-corpus and sentence-resource follow-up

The focused review of FineWeb, Dolma, C4, Tatoeba and OPUS OpenSubtitles is recorded in [dataset-large-english-web-corpora-discovery-2026-12-31.md](dataset-large-english-web-corpora-discovery-2026-12-31.md). Tatoeba is CONDITIONAL on sentence-level attribution and quality controls; FineWeb, Dolma and C4 remain HOLD pending underlying-source rights analysis; OPUS OpenSubtitles is EXCLUDE absent explicit rightsholder permission. No data was downloaded or approved.

Tatoeba follow-up: its official weekly export page distinguishes the standard CC BY 2.0 FR sentence export from a separate CC0-only sentence export. The CC0 export provides sentence ID, language, text and last-modified date; regular export records are ID, ISO 639-3 language code and text. Treat the CC0-only English subset as a conditional small-source lead, pending privacy, quality, deletion/update and integrity checks. See the expanded schema clarification in [dataset-large-english-web-corpora-discovery-2026-12-31.md](dataset-large-english-web-corpora-discovery-2026-12-31.md). No download is approved.


## 2026-12-31 educational science-QA follow-up

QASC and AI2 ARC are assessed in [dataset-educational-science-qa-arc-qasc-discovery-2026-12-31.md](dataset-educational-science-qa-arc-qasc-discovery-2026-12-31.md). QASC declares CC BY 4.0 but has material gaps in dataset-card provenance/privacy documentation; ARC declares CC BY-SA 4.0 and requires source-level provenance and ShareAlike/model-distribution review. Both remain CONDITIONAL/HOLD with dev/test splits protected. No files were downloaded or approved.


## 2026-12-31 NOAA educational resources and English learner corpora

The focused review of NOAA's education catalogue, NOAA Institutional Repository, Uppsala Student English corpus and British Academic Written English corpus is recorded in [dataset-noaa-education-and-english-learner-corpora-discovery-2026-12-31.md](dataset-noaa-education-and-english-learner-corpora-discovery-2026-12-31.md). NOAA-authored educational text is conditional at resource level; NOAA IR records need document-level rights clearance. Student-writing corpora remain HOLD pending depositor terms, consent and privacy verification. No data was downloaded or approved.


## 2026-12-31 U.S. science education and official Q&A follow-up

The focused review of USGS Water Science School Q&A, National Weather Service explanatory text and NASA Space Place is recorded in [dataset-usgs-nws-nasa-education-discovery-2026-12-31.md](dataset-usgs-nws-nasa-education-discovery-2026-12-31.md). USGS Water Science School Q&A is a high-priority conditional candidate because inspected items explicitly display Public Domain; NWS content is conditional with third-party exclusions; NASA Space Place needs article-level text-rights verification. No files were downloaded or approved.


## 2026-12-31 Canadian and Australian open-government text audit

The focused review of the Canadian Open Government Licence, Open Science Canada, Statistics Canada, Australian Government Department of Education and CSIRO publications is recorded in [dataset-canada-australia-open-government-education-discovery-2026-12-31.md](dataset-canada-australia-open-government-education-discovery-2026-12-31.md). These are conditional, record-level sources only: use explicit per-record/per-publication licences, preserve attribution, and exclude personal information and third-party material. No files were downloaded or approved.


## 2026-12-31 Irish, New Zealand and Australian public-sector text audit

The focused review of Ireland's Open Data/PSI framework, Stats NZ, Govt.nz, NZGOAL, Aotearoa Data Explorer and Australian Bureau of Statistics is recorded in [dataset-ireland-new-zealand-australia-open-government-text-discovery-2026-12-31.md](dataset-ireland-new-zealand-australia-open-government-text-discovery-2026-12-31.md). Stats NZ, Govt.nz and ABS provide conditional CC BY 4.0 text leads subject to item-level scope and exclusions; Ireland is mainly a metadata/structured-data route unless linked text is independently cleared. No data was downloaded or approved.


## 2026-12-31 UKHSA public educational-text rights follow-up

The focused review of UK Health Security Agency public-facing guidance and its Knowledge and Library Services copyright guidance is recorded in [dataset-uk-health-security-educational-text-discovery-2026-12-31.md](dataset-uk-health-security-educational-text-discovery-2026-12-31.md). UKHSA/Crown-authored public material expressly covered by OGL is conditional at item level; NHS Licence Plus library material and non-commercial TDM permissions do not authorise commercial model training. No files were downloaded or approved.


## 2026-12-31 DfE AI Content Store follow-up

The focused review of the Department for Education AI Content Store is recorded in [dataset-uk-education-ai-content-store-discovery-2026-12-31.md](dataset-uk-education-ai-content-store-discovery-2026-12-31.md). The main store is a high-priority CONDITIONAL English educational-text source under its stated OGL v3.0 terms, subject to item-level exceptions, attribution, beta/API stability, provenance and corpus-inventory checks. Reading Room supplier-created foreground IP remains separately on HOLD. No API key, export or dataset was requested or acquired.


## 2026-12-31 ONS statistical explanatory-text follow-up

The focused review of ONS statistical bulletins, methodology text, OGL exemptions and the ONS Developer Hub is recorded in [dataset-uk-ons-statistical-explanatory-text-discovery-2026-12-31.md](dataset-uk-ons-statistical-explanatory-text-discovery-2026-12-31.md). ONS-authored narrative text is a CONDITIONAL high-priority modern-English source under the OGL default with item-level exclusions; API observations remain a separate structured-data class and the beta API requires version/rate-limit controls. No API was called or data downloaded.


## 2026-12-31 House of Commons Library briefing follow-up

The focused review of published Commons Library research briefings and OPL v3.0 is recorded in [dataset-uk-parliamentary-research-briefings-discovery-2026-12-31.md](dataset-uk-parliamentary-research-briefings-discovery-2026-12-31.md). Public briefing text whose own notice confirms OPL is a high-priority CONDITIONAL English explanatory source; subscription databases and third-party embedded material remain separately restricted and must not be treated as OPL-cleared. No PDFs or data were downloaded.

## 2026-12-31 conversation and grounded-dialogue corpus follow-up

The focused review of Wizard of Wikipedia, Blended Skill Talk and LIGHT dialogue is recorded in [dataset-conversation-dialogue-corpora-discovery-2026-12-31.md](dataset-conversation-dialogue-corpora-discovery-2026-12-31.md). Wizard of Wikipedia is CONDITIONAL under its explicit CC BY 4.0 dataset notice pending field-level Wikipedia/third-party rights and quality review; Blended Skill Talk is HOLD pending component-level rights lineage, including its Empathetic Dialogues dependency; LIGHT/WILD remain HOLD because the reviewed MIT licence covers software, not the dialogue data. No records were downloaded or approved.

## 2026-12-31 Schema-Guided Dialogue follow-up

The focused review of Google's Schema-Guided Dialogue (SGD) and SGD-X is recorded in [dataset-schema-guided-dialogue-discovery-2026-12-31.md](dataset-schema-guided-dialogue-discovery-2026-12-31.md). SGD is CONDITIONAL/HOLD under CC BY-SA 4.0 pending ShareAlike, attribution, release-pinning and independent privacy/quality review; SGD-X is held out as a protected robustness benchmark to avoid schema/phrase leakage. No records were downloaded or approved.

## 2026-12-31 UK Hansard dialogue and modern-English follow-up

The focused review of Commons and Lords Hansard, its historical archive and rolling-report status is recorded in [dataset-uk-hansard-dialogue-corpus-discovery-2026-12-31.md](dataset-uk-hansard-dialogue-corpus-discovery-2026-12-31.md). Corrected Hansard is a high-priority CONDITIONAL formal-English/dialogue-structure source under OPL v3.0, subject to exact resource scope, attribution, third-party exclusions, privacy and quality review; Historic Hansard remains CONDITIONAL/HOLD pending item-level scope and OCR QA; uncorrected rolling feeds remain HOLD. No transcripts were downloaded or approved.

## 2026-12-31 dialogue and conversational-QA source follow-up

The focused review of Taskmaster-2, MultiWOZ 2.1, CoQA and NarrativeQA is recorded in [dataset-dialogue-discovery-2026-12-31.md](dataset-dialogue-discovery-2026-12-31.md). Taskmaster-2 is CONDITIONAL under the original CC BY 4.0 notice pending count reconciliation, source pinning and privacy review; MultiWOZ 2.1 remains HOLD pending Cambridge-deposit versus transformed-mirror licence reconciliation; CoQA and NarrativeQA remain HOLD because their passages/books/scripts have mixed or third-party source rights. No records were downloaded or approved.

## 2026-12-31 technical documentation and standards follow-up

The focused review of Python's official documentation, W3C technical documents and IETF RFCs is recorded in [dataset-technical-standards-documentation-discovery-2026-12-31.md](dataset-technical-standards-documentation-discovery-2026-12-31.md). Python documentation is CONDITIONAL under PSF-2 pending immutable release pinning and third-party-content review; W3C and IETF prose remain HOLD because unmodified-copy permissions do not clearly grant the transformations required for corpus preparation. No documents were downloaded or approved.


## 2026-12-31 scientific QA and benchmark-protection follow-up

The focused review of ORKG SciQA, ScienceQA and GPQA is recorded in [dataset-science-qa-rights-provenance-discovery-2026-12-31.md](dataset-science-qa-rights-provenance-discovery-2026-12-31.md). ORKG SciQA is CONDITIONAL pending original-deposit licence, provenance, immutable revision and split verification; ScienceQA is EXCLUDE under the official CC BY-NC-SA terms despite a conflicting mirror tag; GPQA is HOLD as a protected benchmark and must not enter training. No examples or dataset files were downloaded or copied.


## 2026-12-31 expanded programming, mathematics and educational-QA audit

The expanded review of CodeSearchNet, The Stack v1/v2, MBPP, APPS, Stanford/Code Alpaca, MathQA, AQuA-RAT, Natural Questions, BoolQ, WikiQA, SQuAD, OpenBookQA, SciQ and ARC is recorded in [dataset-programming-math-qa-expanded-audit-2026-12-31.md](dataset-programming-math-qa-expanded-audit-2026-12-31.md). The audit distinguishes dataset rights from repository software licences; keeps MBPP/APPS and QA evaluation partitions protected; places The Stack on HOLD as an impractical multi-terabyte acquisition; excludes Stanford Alpaca and SciQ under non-commercial terms; and holds sources with unresolved dataset-content or ShareAlike rights. No files or records were downloaded or approved.

## 2026-12-31 expanded web and scientific-corpus rights follow-up

The expanded review of OSCAR, FineWeb-Edu, Semantic Scholar S2ORC, PubMed Central and Europe PMC Open Access Subsets, Project Gutenberg's UK copyright limits, and OpenAlex metadata is recorded in [dataset-expanded-web-science-corpus-rights-audit-2026-12-31.md](dataset-expanded-web-science-corpus-rights-audit-2026-12-31.md). OSCAR and FineWeb-Edu remain HOLD because corpus packaging licences do not clear crawled pages; S2ORC remains HOLD/EXCLUDE under standard non-commercial API terms unless expanded permission is obtained; PMC and Europe PMC are conditional only article-by-article; Project Gutenberg requires UK title/edition review; OpenAlex is conditional for metadata only. No data was downloaded or approved.

## 2026-12-31 scientific and learner-English corpus audit

The expanded review of the Royal Society Corpus 6.0, Elsevier's 40,001-article OA CC-BY corpus, NLM LitArch Open Access Subset, PleIAs Common Corpus, Cambridge Speak & Improve 2025, International Corpus of English and ETS Non-Native Written English is recorded in [dataset-scientific-learner-english-corpora-expanded-audit-2026-12-31.md](dataset-scientific-learner-english-corpora-expanded-audit-2026-12-31.md). Elsevier is CONDITIONAL pending article-level rights verification; Royal Society Corpus is HOLD pending exact CC terms; NLM LitArch is conditional item-by-item; Common Corpus is HOLD wholesale; Cambridge, ICE and ETS are EXCLUDE under their non-commercial/output restrictions. No data was downloaded or approved.


## 2027-01-01 persona-based and technical-support dialogue audit

The focused review of Google Synthetic-Persona-Chat, its Persona-Chat seed lineage, Ubuntu Dialogue Corpus v2, DailyDialog and EmpatheticDialogues is recorded in [dataset-dialogue-corpora-persona-and-ubuntu-audit-2027-01-01.md](dataset-dialogue-corpora-persona-and-ubuntu-audit-2027-01-01.md). The separate Synthetic-Persona-Chat synthetic-persona split is CONDITIONAL under the official CC BY 4.0 notice, subject to source pinning, provenance, quality, overlap and attribution checks; the component reusing Persona-Chat profiles remains separately conditional. Persona-Chat is conditional pending exact task-data licence scope and privacy review. Ubuntu Dialogue Corpus v2 is HOLD because the generator's Apache-2.0 software licence does not clear underlying IRC dialogue content, and privacy review remains outstanding. DailyDialog (CC BY-NC-SA 4.0) and EmpatheticDialogues (CC BY-NC 4.0) are EXCLUDED under the commercial-use policy. No dialogue data was downloaded or approved.


## 2027-01-01 CC0, educational-resource and technical-Q&A follow-up

The focused review of Mozilla Common Voice, Saylor University original course framing, Wikiversity and Stack Exchange/Stack Overflow is recorded in [dataset-cc0-education-and-stackexchange-audit-2027-01-01.md](dataset-cc0-education-and-stackexchange-audit-2027-01-01.md). Common Voice English sentence text is CONDITIONAL for a text-only, source-cited CC0 subset distributed through Mozilla Data Collective; exclude audio and speaker/demographic fields. Saylor is CONDITIONAL only for individually identified Saylor-authored CC BY 4.0 material; course bundles contain third-party content and exams are excluded. Wikiversity is CONDITIONAL/HOLD pending page/revision-level CC BY-SA/GFDL provenance and copyleft review. Stack Exchange/Stack Overflow remains HOLD: the self-service dump terms are not an LLM-training route; only a separately reviewed written data-licensing agreement could be considered. No source is approved and no data was downloaded.


## 2027-01-01 institutional open-textbook and Pressbooks follow-up

The focused review of BCcampus Open Education, Open Oregon Educational Resources and the Pressbooks Directory is recorded in [dataset-institutional-oer-pressbooks-audit-2027-01-01.md](dataset-institutional-oer-pressbooks-audit-2027-01-01.md). BCcampus is CONDITIONAL for exact book-level CC BY 4.0 text with third-party and adaptation lineage checks. Open Oregon is CONDITIONAL/EXCLUDE by exact title: selected CC BY 4.0 books may be reconsidered, CC BY-SA requires separate review, and NC-licensed books are excluded. Pressbooks Directory is a discovery catalogue only; each title must be cleared at its canonical publisher page. No textbook was downloaded or approved.


## 2027-01-01 World Bank and OECD open-text follow-up

The focused review of the World Bank Open Knowledge Repository and OECD written publications is recorded in [dataset-worldbank-oecd-open-text-audit-2027-01-01.md](dataset-worldbank-oecd-open-text-audit-2027-01-01.md). World Bank OKR is CONDITIONAL by exact work and component: CC BY 4.0 / CC BY 3.0 IGO items may be screened further, while NC/NC-ND works are excluded under current policy. OECD written publications are CONDITIONAL by publication date and item-level copyright notice: most post-1 July 2024 written content defaults to CC BY 4.0, while pre-policy solely OECD-owned content may have commercial-use permission under separate terms. Third-party elements, OECD data, multimedia and branding require separate review. No source is approved and no data was downloaded.


## 2027-01-01 United Nations, IMF and WTO rights follow-up

The focused review is recorded in [dataset-un-imf-wto-rights-audit-2027-01-01.md](dataset-un-imf-wto-rights-audit-2027-01-01.md). UN Secretariat documents are CONDITIONAL only after item-level public-domain verification; UN Digital Library automated downloads require Library approval, and publications/reports remain HOLD without compatible item-level permission. IMF-authored publications/site content are EXCLUDE absent explicit LLM-training permission; statistical data remains HOLD because its separate reuse clause does not expressly grant LLM training and commercial reuse requires permission. WTO unrestricted official documents/legal texts are CONDITIONAL by exact item; commercial use of other WTO material requires written permission. No source is approved and no data was downloaded.


## 2027-01-01 ILO and UNICEF open-text rights follow-up

The focused audit is recorded in [dataset-ilo-unicef-rights-audit-2027-01-01.md](dataset-ilo-unicef-rights-audit-2027-01-01.md). ILO is CONDITIONAL for exact ILO-authored text in post-3 May 2023 knowledge products carrying CC BY 4.0, subject to item-level copyright-page, third-party-content, attribution and format checks; pre-policy works require their own licence. UNICEF website and publication material remains HOLD absent prior written permission that expressly covers commercial LLM training and bulk acquisition; platform-specific educational/non-commercial restrictions are not training permission. No source is approved and no content was downloaded.


## 2027-01-01 U.S. public-health and environmental text rights follow-up

The focused audit of CDC/ATSDR, CDC Stacks, MedlinePlus/NLM and the U.S. Environmental Protection Agency is recorded in [dataset-us-public-health-environmental-rights-audit-2027-01-01.md](dataset-us-public-health-environmental-rights-audit-2027-01-01.md). CDC and CDC Stacks are CONDITIONAL/HOLD for individually verified U.S.-government-authored text, with explicit attribution, non-endorsement, no-substantive-change and third-party-content conditions requiring legal review; hosted journal articles retain item-specific licences. MedlinePlus is CONDITIONAL only for NLM's enumerated public-domain text categories; vendor content, protected images and personal-use RSS feeds are excluded. EPA remains HOLD for commercial training absent an exact item-level public-domain or compatible commercial licence. No source is approved and no content was downloaded or processed.


## 2027-01-01 UK public-sector, legislation and parliamentary text rights follow-up

The focused audit of the Open Government Licence (OGL) v3.0, legislation.gov.uk and the Open Parliament Licence (OPL) v3.0 is recorded in [dataset-uk-public-sector-legislation-parliament-rights-audit-2027-01-01.md](dataset-uk-public-sector-legislation-parliament-rights-audit-2027-01-01.md). UK public-sector OGL content is CONDITIONAL by exact item and ownership, with attribution, personal-data and third-party exclusions and legal review of training transformations required. Legislation.gov.uk is CONDITIONAL, with separate lineage/attribution handling for EUR-Lex dual-licensed and Westlaw-contributed material, plus strict version/status provenance. UK Parliament OPL text is CONDITIONAL by exact coverage, attribution, personal-data and third-party checks; Parliament's stated audio, video, photographic, archive and heritage exclusions remain out of scope. No source is approved and no content was downloaded or processed.


## 2027-01-01 UK devolved legislatures rights follow-up

The focused audit of the Scottish Parliament, Senedd Cymru and Northern Ireland Assembly is recorded in [dataset-devolved-uk-legislatures-rights-audit-2027-01-01.md](dataset-devolved-uk-legislatures-rights-audit-2027-01-01.md). The Scottish Parliament Copyright Licence is CONDITIONAL for exact SPCB-owned text: it expressly permits commercial reuse/adaptation with attribution but excludes personal data, third-party rights and corporate identity, and carries non-endorsement and party-political/advertising restrictions. Senedd Commission material is EXCLUDED under the current commercial-training policy because its terms prohibit commercial-purpose use; third-party submissions are separately protected. Northern Ireland Assembly material is HOLD absent express compatible permission: Parliamentary copyright is reserved and reproduction beyond the specified statutory purposes requires Commission assent. Official Report status does not itself grant training rights. No parliamentary content was downloaded, processed or approved.


## 2027-01-01 UK court judgments and legal-information rights follow-up

The focused audit of Find Case Law, UK Supreme Court website material and BAILII is recorded in [dataset-uk-court-judgments-rights-audit-2027-01-01.md](dataset-uk-court-judgments-rights-audit-2027-01-01.md). Find Case Law is HOLD pending a specific computational-analysis licence: the Open Justice Licence v2.0 excludes computational analysis, and The National Archives explicitly includes machine-learning and LLM training in that category. The National Archives describes a free-to-apply, individually assessed process; no application has been made. UK Supreme Court website Crown-copyright text is CONDITIONAL under OGL for exact covered items, but third-party content, marks and video are excluded and training clearance is not assumed. BAILII is HOLD as a bulk source: its terms prohibit bulk downloading/automated abusive access and it cannot grant underlying judgment rights held by courts, government bodies, judges or publishers. No legal corpus was downloaded or processed.


## 2027-01-01 UK statistics, geography and social research data rights follow-up

The focused audit of ONS statistical publications, the ONS Open Geography Portal, the UK National Data Library directory and UK Data Service collections is recorded in [dataset-uk-statistics-geography-social-research-rights-audit-2027-01-01.md](dataset-uk-statistics-geography-social-research-rights-audit-2027-01-01.md). ONS statistical publications are CONDITIONAL for exact OGL-covered items; third-party images/video are excluded and high-volume scraping must follow ONS fair-use and crawler guidance. ONS geography products are CONDITIONAL by product: OS/Royal Mail attribution and third-party rights apply, and Northern Ireland postcode data requires separate LPS commercial licensing. The National Data Library is DISCOVERY INDEX ONLY; each underlying dataset's own licence controls. UK Data Service open collections are CONDITIONAL by collection licence. Safeguarded collections are HOLD: the 25 February 2026 EUL v16.00 limits use to declared purposes, requires prior permission for other uses, restricts derived dataset sharing and prohibits cloud-based Online Data Tools (including AI tools) without explicit written permission; commercial projects are limited to safeguarded EUL collections and require licensing/fees. Controlled collections are excluded from this project's candidate commercial-training pool. No collection was accessed or processed.


## 2027-01-01 Ordnance Survey OpenData and Environment Agency rights follow-up

The focused audit of OS OpenData and Environment Agency datasets on the Defra Data Services Platform is recorded in [dataset-os-opendata-environment-agency-rights-audit-2027-01-01.md](dataset-os-opendata-environment-agency-rights-audit-2027-01-01.md). OS OpenData is CONDITIONAL and a high-priority candidate family: OS states that the Great Britain portfolio is available for unrestricted free commercial and personal reuse under OGL, subject to exact product coverage, attribution and third-party checks. OS Premium and public-sector Member Licence data are not covered by that conclusion. Environment Agency OGL datasets are CONDITIONAL by item; Conditional Licence datasets are HOLD pending their precise restrictions, which can include a one-year permitted-use period, personal-data safeguards and sharing constraints. The Agency's 17 December 2026 FAQ says commercial use is allowed unless expressly restricted, but the dataset licence and metadata control. No data was acquired or processed.


## 2027-01-01 Met Office and UK Hydrographic Office rights follow-up

The focused audit of Met Office Open, Managed and Internal data categories, Weather DataHub products and UK Hydrographic Office material is recorded in [dataset-met-office-ukho-rights-audit-2027-01-01.md](dataset-met-office-ukho-rights-audit-2027-01-01.md). Met Office Open-category datasets are CONDITIONAL only when the exact item is confirmed as OGL-covered. Managed datasets are HOLD pending their exact terms; Weather DataHub's application licence and commercial-use FAQ do not expressly resolve LLM training, model weights/checkpoints, dataset redistribution or derived artefact rights. Internal data are excluded. UKHO material is HOLD pending a fully signed licence expressly covering the exact training purpose and all third-party custodian components. No data, subscription, order or licence request was made.


## 2027-01-01 Natural England environmental data rights follow-up

The focused audit of Natural England's Open Data Geoportal, Access to Evidence publications and restricted/third-party data is recorded in [dataset-natural-england-rights-audit-2027-01-01.md](dataset-natural-england-rights-audit-2027-01-01.md). Exact Geoportal items marked OGL v3.0 are CONDITIONAL, subject to complete metadata and third-party rights checks. NCGL items and legacy “Natural England Terms of Use” records (which official guidance says now fall under NCGL) are EXCLUDED under the project's commercial-training policy. Access to Evidence reports are CONDITIONAL by component: site-level OGL default does not clear NCGL photographs, third-party maps/images/data or participant quotations excluded from OGL. Restricted/partner-only data are excluded absent a separate compatible licence. No data was acquired or processed.


## 2027-01-01 British Geological Survey and UKCEH rights follow-up

The focused audit of British Geological Survey (BGS) environmental data and UK Centre for Ecology & Hydrology (UKCEH) datasets and information products is recorded in [dataset-bgs-ukceh-rights-audit-2027-01-01.md](dataset-bgs-ukceh-rights-audit-2027-01-01.md). Sections 122–124 distinguish exact BGS OGL-covered items (CONDITIONAL) from BGS digitally licensed datasets, for which BGS expressly withholds AI/reference-training authorisation absent an express agreement or separate written permission (EXCLUDE pending authorisation). UKCEH's standard EIDC click-through licence is HOLD/EXCLUDE pending express LLM-training and model-artefact permission because of internal-use, confidentiality, non-distribution, financial-gain and deletion conditions; individually verified compatible open-licensed items remain CONDITIONAL. Geospatial layers and maps are not treated as plain-text training examples. No data was downloaded or approved.


## 2027-01-01 UK museum and natural-history collections rights follow-up

The audit of the Natural History Museum (NHM), Royal Botanic Gardens, Kew and Science Museum Group is recorded in [dataset-uk-museum-natural-history-rights-audit-2027-01-01.md](dataset-uk-museum-natural-history-rights-audit-2027-01-01.md), sections 125–128. NHM portal metadata is CC0, but individual dataset licences govern underlying data and multimedia has separate rights; only exact compatible records are CONDITIONAL. Kew's Science Data & Resources has CC BY metadata and default CC BY multimedia subject to record-level licences and contributed-data owners, while general Kew.org content is excluded from commercial training absent a specific licence. SMG identifies CC0 catalogue fields and CC BY 4.0 text, but its bulk export is described as academic/personal research use, so commercial training through that route is HOLD pending clarification; NC-SA/NC-ND images are excluded and other images require per-image rights review. Historical content and duplicate records require quality controls. No data was downloaded or approved.


## 2027-01-01 UK art-gallery and visual-arts rights follow-up

The audit of Tate, the National Gallery, the National Portrait Gallery (NPG) and Art UK is recorded in [dataset-uk-art-gallery-collection-rights-audit-2027-01-01.md](dataset-uk-art-gallery-collection-rights-audit-2027-01-01.md), sections 129–133. Tate's official collection metadata repository states CC0 for metadata (CONDITIONAL after pinning revision/licence and preserving provenance); images are excluded from that metadata export and separate. Tate Research Repository files require item/file-level licences; unlicensed files are all-rights-reserved. The National Gallery explicitly licenses structured fields CC0 and narrative descriptions/notes CC BY 4.0 (CONDITIONAL), while images are CC BY-NC-ND 4.0 (EXCLUDE). NPG explicitly requires permission for TDM/AI use and all uses, so its text and images are HOLD/EXCLUDE absent a specific written grant; non-commercial image terms expressly prohibit TDM/AI. Art UK Shop terms do not establish the rights of the main Art UK collection website; main-site data remain HOLD pending canonical policy and record-level evidence. No content was downloaded or approved.


## 2027-01-01 international museum open-access rights follow-up

The audit of Smithsonian Open Access, The Metropolitan Museum of Art and Rijksmuseum Data Services is recorded in [dataset-international-museum-open-access-rights-audit-2027-01-01.md](dataset-international-museum-open-access-rights-audit-2027-01-01.md), sections 134–137. Smithsonian items explicitly designated CC0 are CONDITIONAL for commercial reuse subject to third-party, privacy, publicity, trademark and cultural-sensitivity checks; non-CC0/usage-conditions content is EXCLUDED absent written permission. The Met's basic collection data and CC0 subject tags are CONDITIONAL candidates; OA images are separately CC0 but outside this text corpus, while non-OA content is excluded absent permission. Rijksmuseum exact Public Domain/CC0 and CC BY 4.0 records are CONDITIONAL subject to rights labels, attribution, privacy/confidentiality and third-party restrictions; still-copyrighted photos are excluded. No content was downloaded or approved.


## 2027-01-01 national archives and cultural-heritage rights follow-up

The audit of the U.S. National Archives and Records Administration (NARA), Library of Congress (LOC), National Archives of Australia (NAA) and Digital Public Library of America (DPLA) is recorded in [dataset-national-archives-cultural-heritage-rights-audit-2027-01-01.md](dataset-national-archives-cultural-heritage-rights-audit-2027-01-01.md), sections 138–141. NARA's federal/NARA-authored works and selected catalogue metadata are CONDITIONAL, but donated/private records, rights-restricted items, citizen-archivist contributions and uncleared OCR remain HOLD/EXCLUDE pending item-level evidence. LOC's own federal-authored publications are CONDITIONAL under its CC0 notice; collection items, selected datasets and books require exact Rights Advisory/licence review, and fair-use or educational/research availability is not blanket commercial-training permission. NAA's website text is CC BY 4.0 Australia subject to exclusions, but collection copies are generally supplied for personal non-commercial research; Commonwealth ownership alone does not grant commercial training rights. DPLA's metadata is CC0 and its own non-visual curated text is CC BY 3.0, but linked source objects and visual assets retain provider-level rights; unresolved rights categories are HOLD. No data was downloaded, processed or approved.


## 2027-01-01 European libraries and cultural-heritage aggregators rights follow-up

The audit of Europeana, the British Library (BL) and the Bibliothèque nationale de France (BnF)/Gallica is recorded in [dataset-european-libraries-aggregators-rights-audit-2027-01-01.md](dataset-european-libraries-aggregators-rights-audit-2027-01-01.md), sections 142–144. Europeana's metadata is CC0 (CONDITIONAL), but each linked digital object is governed by its own edm:rights statement/provider terms; Rights Statements are descriptive and not themselves licences. Europeana blogs/exhibitions are generally CC BY-SA, subject to embedded asset-level rights. BL's online content is a mixture of third-party, public-domain and Creative Commons material; its terms warn against website-derived database creation and restrict commercial use absent permission, while Reader Services prohibit systematic/programmatic e-resource downloads. BL item-level public-domain candidates remain conditional, with third-party and other restrictions checked. BnF API/catalogue metadata under the French Open Licence is CONDITIONAL for commercial reuse with attribution, but Gallica digitised documents, full text and OCR used for AI/data mining/generative AI are free only for non-profit academic scientific research; other AI uses require paid authorisation/licensing. No data was downloaded or approved.


## 2027-01-01 New Zealand national-library and cultural-heritage rights follow-up

The audit of DigitalNZ and Papers Past is recorded in [dataset-new-zealand-national-library-rights-audit-2027-01-01.md](dataset-new-zealand-national-library-rights-audit-2027-01-01.md), sections 145–147. DigitalNZ's commercial API covers only selected metadata and preserves provider licence conditions through each record's rights field; its website/application grant does not clearly establish LLM training or model-artefact rights, so training use is HOLD pending written clarification. General Papers Past digitised material is rights-mixed and requires publication/item-level review; the 120-year newspaper indication is only a screening heuristic, and research/private-study exceptions are not commercial-training permission. The specifically named Papers Past historical newspaper open-data pilot is CONDITIONAL as a higher-priority candidate, limited to its exact release and subject to territorial, third-party, cultural/ethical and OCR-quality checks. No content was downloaded, processed, approved or assigned to a split; no API key or licence was accepted and no permission request or payment occurred.


## 2027-01-01 Australian national-library and Commonwealth text rights follow-up

The audit of Trove, National Library of Australia (NLA) digitised collections and Australian Commonwealth departmental text is recorded in [dataset-australian-national-library-commonwealth-text-rights-audit-2027-01-01.md](dataset-australian-national-library-commonwealth-text-rights-audit-2027-01-01.md), sections 148–150. Trove is an aggregator, not a blanket rights grant: NLA's current general online-services terms are non-commercial and restrict automated extraction without prior written consent, so bulk/commercial training remains HOLD pending item/steward rights and separate access permission. NLA digitisation does not change underlying copyright; item-level rights, donor restrictions, third-party contributions and First Nations Indigenous Cultural and Intellectual Property considerations remain independent gates. Exact department-authored Attorney-General's Department and Department of Education website prose expressly covered by CC BY 4.0 is a CONDITIONAL high-priority candidate class, subject to component exclusions, attribution, privacy and provenance review. No data was downloaded, processed, approved or assigned to a split; no API key, access permission, licence acceptance, contract or payment occurred.


## 2027-01-01 National Library of Scotland, Wales and Ireland rights follow-up

The audit of the National Library of Scotland (NLS), National Library of Wales (NLW) and National Library of Ireland (NLI) is recorded in [dataset-national-libraries-scotland-wales-ireland-rights-audit-2027-01-01.md](dataset-national-libraries-scotland-wales-ireland-rights-audit-2027-01-01.md), sections 151–153. NLS metadata/enrichments are normally CC0 or CC BY and its own non-collection prose normally CC BY 4.0, but exact dataset/page scope, underlying works, outdated rights labels, privacy and third-party material require checks; its TDM exception is limited to non-commercial research. NLW's Library-authored metadata and website text are CC0, while collection reproductions retain underlying rights; database rights and third-party metadata require clarification, and its digital collections include NC-SA, NC-ND and unknown-rights items. NLI requires advance written permission for reuse of collection material and separately notes underlying rightsholder permission; one-time publication/image fees and research/private-study fair dealing do not clear commercial model training. Exact institution-authored text/metadata or independently verified public-domain items are CONDITIONAL only; bulk collections remain HOLD and non-commercial-only material is excluded. No content was downloaded, processed, approved or assigned to a split.


## 2027-01-01 National Library of Canada, Finland and Norway rights audit

The focused review of Library and Archives Canada (LAC), the National Library of Finland and the National Library of Norway is recorded in [dataset-national-libraries-canada-finland-norway-rights-audit-2027-01-01.md](dataset-national-libraries-canada-finland-norway-rights-audit-2027-01-01.md), sections 154–156. LAC's general Government of Canada materials terms require prior written permission for commercial reproduction unless otherwise specified; its collection records may include third-party Co-Lab and Public Research List contributions, and collection access is not a bulk-training grant. Finland's Fennica National Bibliography database is expressly CC0, but that clearance does not extend to linked works; the Library's rules restrict copying protected digitised/legal-deposit material and prohibit commercial use/software harvesting of licensed electronic material. Norway's 2025/2026 press-training agreement is a narrow, remunerated permission for a defined Norwegian press corpus used in the National Library programme, with exclusions and NB-License model-release restrictions; it is not a general external-developer grant and is not presumed compatible with IPAD LLM's Apache-2.0 distribution. Exact Fennica metadata is CONDITIONAL; LAC content and Norwegian press material remain HOLD absent specific written clearance; restricted or expressly excluded content is not a candidate. No content was downloaded, processed, approved or assigned to a split.


## 2027-01-01 National Library of Sweden, Royal Danish Library and National Library of Iceland rights audit

The focused review of the National Library of Sweden (Kungliga biblioteket), Royal Danish Library and National and University Library of Iceland is recorded in [dataset-national-libraries-sweden-denmark-iceland-rights-audit-2027-01-01.md](dataset-national-libraries-sweden-denmark-iceland-rights-audit-2027-01-01.md), sections 157–159. Sweden's KB Digitalt distinguishes FRITT public-domain items from BEGRÄNSAD ÅTKOMST objects that may be viewed but not reused; Svenska tidningar permits large-scale API access for newspapers older than 150 years, but article-level exceptions and territorial rights still require review. Denmark's LOAR datasets are described for research and teaching, not commercial training; the Library identifies a specific Archive of Danish Literature subset as free of copyright, subject to exact work/edition verification. Iceland's legal-deposit collection is preserved for study/research and its open/closed deposit setting does not itself license commercial reuse. The separate Árni Magnússon Institute policy is relevant only to Institute works carrying exact item-level licences. No content was downloaded, processed, approved or assigned to a split.


## 2027-01-01 German, Austrian and Swiss National Library rights audit

The focused review of the German National Library (DNB), Austrian National Library (ÖNB) and Swiss National Library is recorded in [dataset-national-libraries-germany-austria-switzerland-rights-audit-2027-01-01.md](dataset-national-libraries-germany-austria-switzerland-rights-audit-2027-01-01.md), sections 160–162. DNB explicitly releases its metadata as CC0 1.0, but that statement does not clear digitised full texts or personal/third-party material; DNBG §16a describes specific statutory permissions for the Library and defined research copying, not a general external commercial-training grant. ÖNB permits subsequent use of website content at the available web resolution subject to individual third-party clearance, while Google-created scans and Austrian Books Online material carry non-commercial restrictions. The Swiss National Library limits user-made General Collection copies to personal use; protected documents may be available only on-site, and reproductions do not transfer intellectual-property rights. Only exact DNB metadata and individually verified public-domain works are conditional candidates; other material remains on hold or excluded according to item-specific terms. No content was downloaded, processed, approved or assigned to a dataset split.


## 2027-01-01 Japanese, South Korean and Singaporean national-library rights audit

The focused review of the National Diet Library (Japan), National Library of Korea and National Library Board Digital Library (Singapore), with Singapore's separate computational-data-analysis exception, is recorded in [dataset-national-libraries-japan-korea-singapore-rights-audit-2027-01-01.md](dataset-national-libraries-japan-korea-singapore-rights-audit-2027-01-01.md), sections 163–165. NDL website content is generally under PDL1.0, but third-party and separately governed content is excluded; Digital Collections public-domain status must be checked at exact volume/item/frame level, and research-copying access is not bulk training permission. NLK allows free use of digitised full texts only where copyright has expired or use is approved; its page identifies a limited KOGL Type 1 old-newspaper subset, while other material remains subject to item rights and controlled-access rules. NLB Digital Library's default terms limit downloads to personal, non-commercial use and require written permission for broader reuse. Singapore's computational data analysis exception may cover machine-learning training where statutory conditions are met, but it is not a source licence or a blanket redistribution right; the model/checkpoint lifecycle needs legal review. All dispositions remain preliminary and conditional/hold/exclude by exact item and rights basis. No content was downloaded, processed, approved or assigned to a dataset split.


## 2027-01-01 Indian, South African and Brazilian national-library rights audit

The focused review of the National Digital Library of India (NDLI), National Library of South Africa (NLSA) and Fundação Biblioteca Nacional/BNDigital in Brazil is recorded in [dataset-national-libraries-india-south-africa-brazil-rights-audit-2027-01-01.md](dataset-national-libraries-india-south-africa-brazil-rights-audit-2027-01-01.md), sections 166–168. NDLI's terms restrict platform content to personal/institutional learning, prohibit commercial use and data mining/extraction, and leave underlying rights with source providers; national subscription access is not a training licence. NLSA legal deposit and digital-collection access do not transfer rights; no corpus-wide commercial reuse grant or complete item-level rights inventory was established. The 2026 Constitutional Court review of South Africa's Copyright Amendment Bill did not itself enact the Bill; proposed sections 12D(1)–(5) were held unconstitutional, and the legislation's status must be rechecked before relying on proposed exceptions. BNDigital permits free reuse with attribution for exact public-domain works, while protected items require rightsholder permission and partner-network content requires originating-institution authorisation. Brazilian Law 9,610/1998 treats reproduction/database storage as rights-relevant uses and keeps modes of authorisation distinct. All dispositions remain preliminary and item-specific; no source was downloaded, processed, approved or assigned to a dataset split.


## 2027-01-01 French, Spanish and Portuguese national-library rights audit

The focused review of the Bibliothèque nationale de France (BnF), Biblioteca Nacional de España (BNE) and Biblioteca Nacional de Portugal (BNP) is recorded in [dataset-national-libraries-france-spain-portugal-rights-audit-2027-01-01.md](dataset-national-libraries-france-spain-portugal-rights-audit-2027-01-01.md), sections 169–171. BnF Gallica terms explicitly distinguish free non-profit academic AI research from paid/licensed other AI uses; third-party and partner items remain separately governed. Exact data.bnf.fr RDF/descriptive metadata under the French State Open Licence is CONDITIONAL with attribution and provenance controls; Gallica OCR/full-text/image payloads are HOLD pending an expressly compatible AI-use licence. BNE catalogue records are CC0, while its separately identified public-domain digital dataset is stated to be CC BY; each item and OCR provenance still requires verification, and protected works are not cleared by deposit or catalogue access. BNP RNOFA catalogue metadata is specifically CC0, but protected alternative-format content is restricted to authenticated eligible users and is not a general training grant; general BNP reproductions remain HOLD pending item rights and current terms. The 2019 reproduction regulation needs current confirmation. No content was downloaded, processed, approved or assigned to a split; no permission, licence acceptance, contract or payment occurred.


## 2027-01-01 Italian, Dutch and Belgian national-library rights audit

The focused review of the Biblioteca nazionale centrale di Firenze (BNCF), Koninklijke Bibliotheek (KB) and KBR is recorded in [dataset-national-libraries-italy-netherlands-belgium-rights-audit-2027-01-01.md](dataset-national-libraries-italy-netherlands-belgium-rights-audit-2027-01-01.md), sections 172–174. BNCF's Nuovo soggettario linked-open-data thesaurus is identified as CC BY 4.0, while its separate explanatory guide is CC BY-NC-ND 4.0; the Library says its Internet Archive reproductions are non-commercial only and other uses require authorisation. KB bulk/API/linked-data availability is not a blanket licence: the KB expressly restricts commercial AI crawling of Delpher and DBNL, and non-open research access does not establish commercial model-training permission. KBR says most exact downloadable reproductions are CC0 1.0, but some have restrictive licences and unlabelled reproductions/metadata require prior consent; later newspapers and born-digital material have access restrictions. All candidates remain item/field-specific and conditional on rights/provenance checks. No data was downloaded, processed, approved or assigned to a split; no permissions, licence acceptances, contracts or payments occurred.

## 2027-01-01 Irish, Luxembourgish and Greek national-library rights audit

The focused review of the National Library of Ireland (NLI), Bibliothèque nationale du Luxembourg (BnL) and National Library of Greece (NLG) is recorded in [dataset-national-libraries-ireland-luxembourg-greece-rights-audit-2027-01-01.md](dataset-national-libraries-ireland-luxembourg-greece-rights-audit-2027-01-01.md), sections 175–177. NLI collection material requires advance reuse permission and often separate underlying rightsholder permission; copies for private study and the reviewed website terms do not clear training. BnL's default digital-library resources are limited to private, educational or scientific use and prohibit systematic downloading; its Web Archive is on-site only, while item-level licences must be checked separately. NLG explicitly offers platform metadata under CC0 1.0, a conditional metadata-only candidate; its ODbL-NLG database licence is non-commercial and share-alike, and the default licence for individual works is non-commercial/no-derivatives/no-distribution. No collection content was downloaded, processed, approved or assigned to a split; no permission, licence acceptance, contract or payment occurred.

## 2027-01-01 Estonian, Latvian and Lithuanian national-library rights audit

The review of the National Library of Estonia (RaRa), National Library of Latvia (NLL) and Martynas Mažvydas National Library of Lithuania is recorded in [dataset-national-libraries-estonia-latvia-lithuania-rights-audit-2027-01-01.md](dataset-national-libraries-estonia-latvia-lithuania-rights-audit-2027-01-01.md), sections 178–180. Estonia's ENB/DIGAR metadata is expressly CC0 and is a conditional metadata-only candidate; full text carries item-level public-domain, CC0, CC BY, CC BY-SA, "no known copyright" or restricted/protected statuses, which must not be collapsed into one corpus licence. Latvia distinguishes open text/data-mining datasets from protected content; its research-agreement route and statutory TDM provisions require separate legal/rights analysis and do not provide blanket commercial training clearance. Lithuania's reviewed personal/non-commercial copying, virtual-exhibition and subscribed-resource terms do not establish a general open commercial-training corpus. No content was acquired, processed, approved or assigned to splits; no agreement, permission or licence was requested or accepted.


## 2027-01-01 Polish, Czech, Slovak and Hungarian national-library rights audit

The review of the National Library of Poland/POLONA, National Library of the Czech Republic's NDL/CDL, Slovak National Library's DIKDA and Hungary's National Széchényi Library/MDK is recorded in [dataset-national-libraries-poland-czechia-slovakia-hungary-rights-audit-2027-01-01.md](dataset-national-libraries-poland-czechia-slovakia-hungary-rights-audit-2027-01-01.md), sections 181–184. POLONA allows commercial reuse of exact objects marked Public Domain, while publisher/heir-licensed works are expressly not commercially reusable; metadata licence is not established by online availability. Czech NDL/CDL access modes and aggregator metadata do not grant blanket training rights; protected text remains HOLD and source-level public-domain items are conditional. Slovak DIKDA's default terms restrict works to personal/study/educational/scientific use and prohibit automated downloads; the online OOC access regime was suspended from 1 September 2026, with other free documents unchanged. Hungary's OOC mechanism is non-commercial, MDK commercial image use requires a permit, and only exact items with verified commercial-compatible free licences remain conditional. No content was downloaded, processed, approved or assigned to a split; no permission, licence acceptance, contract or payment occurred.


## 2027-01-01 South-Eastern European national-library rights audit

The review of the national-library digital collections in Bulgaria, Romania, Serbia, Montenegro, Slovenia, Croatia, Albania and North Macedonia is recorded in [dataset-national-libraries-south-eastern-europe-rights-audit-2027-01-01.md](dataset-national-libraries-south-eastern-europe-rights-audit-2027-01-01.md), sections 185–192. Bulgaria's digilib.bg permits personal/educational/scientific use and requires written permission for commercial publications and other specified commercial uses; Romania's National Digital Library requires a Library agreement and fee for commercial use, including of its described public-domain documents; Serbia's Digital NBS general terms prohibit commercial use unless an object expressly states otherwise; Montenegro's Digital Library limits free use to cases without material gain and requires written consent for material gain/distribution; Slovenia's dLib.si expressly permits commercial use of exact Public Domain items with attribution but restricts In Copyright content to private use; Croatia's NSK permits unrestricted use of exact items labelled Public Domain with a source notice but requires permission for other copyright content and restricts legal-deposit material; Albania's official copyright law establishes only limited private/non-commercial/library exceptions and no blanket commercial training grant was found; North Macedonia's Vesnici platform requires membership and a publication-copy/citation undertaking, while exact DLib.mk licences were not verified from primary item records. No source was acquired, approved or assigned to a split; no permissions, licence acceptances, contracts or payments occurred.


## 2027-01-01 Eastern European and Caucasus national-library rights audit

The review of the national-library digital collections in Bosnia and Herzegovina, Georgia, Armenia, Kosovo, Ukraine, Türkiye, Azerbaijan and Moldova is recorded in [dataset-national-libraries-eastern-europe-caucasus-rights-audit-2027-01-01.md](dataset-national-libraries-eastern-europe-caucasus-rights-audit-2027-01-01.md), sections 193–200. NUBBiH limits default digital-copy use to personal, educational and research purposes and requires written consent for commercial use; Iverieli restricts internal-network material to educational/scientific use and identifies individual works as all-rights-reserved unless otherwise stated; Armenia's NLA limits copying copyrighted materials to personal/educational/research purposes and has narrow copying caps; Kosovo's KNL regulation permits downloads of public-domain or owner-authorised items but does not itself grant commercial training rights; VNLU's Academic Papers series is CC BY-NC-ND 4.0 and excluded under the commercial-capable policy; Türkiye's Digital Library rules do not establish a commercial reuse grant; Azerbaijan's rules defer electronic-resource conditions to departmental instructions and prohibit unauthorised scanning; Moldova's reviewed public pages did not establish a collection-wide reuse licence. No source was acquired, approved or assigned to a split; no permission, licence acceptance, contract or payment occurred.

## 2027-01-01 European statistical-agency publications and data rights audit

The review of Eurostat, Destatis, Statistics Finland, Statistics Sweden, Statistics Norway, Statistics Denmark, STATISTICS AUSTRIA and the Swiss Federal Statistical Office is recorded in [dataset-european-statistical-agencies-rights-audit-2027-01-01.md](dataset-european-statistical-agencies-rights-audit-2027-01-01.md), sections 201–208. Eurostat's EU-owned editorial content is CC BY 4.0 and statistical products are generally commercially reusable with attribution, subject to important third-party, source-origin and co-publication exceptions; Destatis permits commercial reuse of its own standard publications and website content with source citation, subject to item notices and a separate Genesis licence; Statistics Finland's public content, texts, tables and graphs are CC BY 4.0; Statistics Sweden's statistics are CC BY 4.0 but photos/illustrations and partner-produced statistics are separately controlled; Statistics Norway permits reuse of published statistics and analyses with source credit and identifies CC BY 4.0 for StatBank; Statistics Denmark permits commercial reuse of dst.dk/StatBank content with attribution but excludes photos/logos and limits video reuse; STATISTICS AUSTRIA's GTC permit accurate reuse with source credit but distinguish free downloads and restrict forwarding paid source files; the Swiss revised statistics-fee ordinance effective 15 July 2026 permits free commercial reuse of qualifying published statistical results, not automatically every narrative/media item. No source was acquired, approved or assigned to a split.


## 2027-01-01 Global national statistical offices rights audit

The review of Statistics Canada, Stats NZ, Statistics Bureau of Japan/e-Stat, Australian Bureau of Statistics, UK Office for National Statistics, India's MoSPI/NSO, Statistics South Africa, Mexico's INEGI, Singapore Department of Statistics, U.S. Census Bureau, Brazil's IBGE and Korea's Statistics Korea is recorded in [dataset-national-statistical-offices-global-rights-audit-2027-01-01.md](dataset-national-statistical-offices-global-rights-audit-2027-01-01.md), sections 209–220. Canada has a broad Open Licence for non-confidential Statistics Canada-owned/licensed Information with attribution and anti-identification conditions; New Zealand and Australia use CC BY 4.0 for most agency-produced/public website content with explicit exclusions; Japan's PDL 1.0/e-Stat terms allow commercial reuse with source citation and edit disclosure; UK ONS mostly uses OGL with third-party media exclusions; India GSDD 2026 distinguishes Category A open data from priced/registered Category B and restricted Category C; South Africa permits use of Stats SA information with source credit but needs item-level review; Mexico's INEGI terms expressly allow commercial exploitation with metadata preservation and transformation disclosure; Singapore's ODL allows commercial dataset adaptation but not all portal content is covered; U.S. Census authored works/media, IBGE products and KOSTAT items remain HOLD pending exact rights verification. No source was acquired, approved or assigned to a split.


## 2027-01-01 International organisations publication and data rights audit

The review of WHO, FAO, WIPO, UNESCO, UNdata, UNHCR, UNEP and the Asian Development Bank is recorded in [dataset-international-organisations-rights-audit-2027-01-01.md](dataset-international-organisations-rights-audit-2027-01-01.md), sections 221–228. WHO's default CC BY-NC-SA and FAO's default non-commercial publication terms are excluded under the current commercial-capable policy; WIPO's qualifying new online content may be CC BY 4.0; UNESCO's September 2026 terms reserve AI training/TDM absent an applicable express licence or prior written authorisation; UNdata has a reuse statement but its source-agency provenance must be resolved; UNHCR requires permission for commercial/wider reuse; UNEP's common CC BY-NC-ND and non-commercial terms are excluded; ADB's sole-ADB CC BY 3.0 IGO works are conditional while joint NC-ND and all-rights-reserved works are excluded. No source was acquired, approved or assigned to a split.


## 2027-01-01 Scholarly metadata registries and repository rights audit

The review of Crossref, OpenAIRE Graph, OpenCitations, DataCite, ORCID Public Data File, Research Organization Registry (ROR), Zenodo and NCBI Bookshelf is recorded in [dataset-scholarly-metadata-registries-rights-audit-2027-01-01.md](dataset-scholarly-metadata-registries-rights-audit-2027-01-01.md), sections 229–236. Crossref bibliographic facts and Crossref-generated data are reusable/CC0 but abstracts retain publisher/author rights; OpenAIRE Graph is CC BY 4.0 with some identifiable CC0 source subsets and does not license linked full text; OpenCitations datasets and DataCite's DOI/metadata file are CC0; ORCID's Public Data File is CC0 but personal privacy/publicity rights remain and it is held from model training pending privacy review; ROR registry data are CC0 while logos/marks are separate; Zenodo files are governed by each deposited file's licence and access state; NCBI Bookshelf requires exact item-level rights review, with qualifying U.S. government works public domain. No source was approved or acquired. No records, metadata, abstracts, articles, books, files or API responses were downloaded, copied, sampled or processed; no source was assigned to a dataset split.


## 2027-01-01 Stack Exchange network and data-dump rights audit

The review of Stack Exchange public contributions, per-site dumps and the network-wide dump is recorded in [dataset-stack-exchange-network-rights-audit-2027-01-01.md](dataset-stack-exchange-network-rights-audit-2027-01-01.md), sections 237–240. Public contributions carry date-dependent CC BY-SA 2.5/3.0/4.0 licences, with the applicable licence discoverable per Question/Answer revision. However, the current per-site dump access flow requires an affirmation that the dump will not be used for LLM training, and the Network Acceptable Use Policy prohibits automated collection for generative-AI/ML development absent express prior written consent. The 2026 network-dump restoration announcement and earlier partner route do not grant this project permission. The source is EXCLUDED from the current acquisition plan pending express written authorisation and legal review of access terms, attribution, ShareAlike, privacy and model/checkpoint implications. No data was downloaded, copied, sampled, processed, approved or assigned to a split; no permission request or licence acceptance occurred.


## 2027-01-01 Open-domain QA and retrieval dataset rights audit

The focused review of MS MARCO, ORCAS and HotpotQA is recorded in [dataset-open-domain-qa-retrieval-rights-audit-2027-01-01.md](dataset-open-domain-qa-retrieval-rights-audit-2027-01-01.md), sections 241–244. Microsoft's terms cover both MS MARCO and ORCAS, restrict them to non-commercial research, grant no dataset or underlying IP rights, and warn that Microsoft may not own the underlying documents; both are EXCLUDED under the current commercial-training-compatible policy. HotpotQA and its processed Wikipedia corpus are expressly identified by the project as CC BY-SA 4.0; this is a CONDITIONAL/HOLD candidate pending attribution, ShareAlike model/checkpoint lifecycle review, source-item provenance and benchmark split isolation. Natural Questions remains HOLD under its already-existing dedicated audits. No data was downloaded, copied, sampled, processed, approved or assigned to a split; no permissions or licence acceptances occurred.


## 2027-01-01 Multilingual QA and parallel-text dataset rights audit

The review of TyDi QA, MLQA, XQuAD, FLORES-200, NLLB-Seed, NLLB-MD and Belebele is recorded in [dataset-multilingual-qa-and-parallel-text-rights-audit-2027-01-01.md](dataset-multilingual-qa-and-parallel-text-rights-audit-2027-01-01.md), sections 245–251. TyDi QA remains HOLD because the repository's Apache-2.0 code licence is not clear evidence of a dataset-content licence. MLQA (CC BY-SA 3.0), XQuAD (CC BY-SA 4.0), FLORES-200 (CC BY-SA 4.0) and Belebele (CC BY-SA 4.0) are benchmark-only CONDITIONAL/HOLD candidates requiring upstream provenance, attribution, ShareAlike review and strict split isolation; Belebele's separately assembled training set is mostly CC BY-NC and separately licensed. NLLB-Seed is CC BY-SA 4.0 and CONDITIONAL/HOLD; NLLB-MD is CC BY-NC 4.0 and EXCLUDED under the current commercial-training-compatible policy. No data was acquired, copied, sampled, processed, approved or assigned to a split; no permission or licence acceptance occurred.


## 2027-01-01 Code-generation and software-engineering benchmark rights audit

The review of HumanEval, CodeContests, SWE-bench and the current The Stack v2 terms/removal process is recorded in [dataset-code-generation-and-software-engineering-benchmarks-rights-audit-2027-01-01.md](dataset-code-generation-and-software-engineering-benchmarks-rights-audit-2027-01-01.md), sections 252–255. HumanEval's 164-task MIT-labelled release is CONDITIONAL for evaluation-only use, with its entire test set protected from training. CodeContests is CONDITIONAL/HOLD because its CC BY 4.0 notice for non-code materials is accompanied by explicit third-party-source caveats for CodeNet, Description2Code and contest-platform content; preserve the official train/validation/test boundaries. SWE-bench is HOLD for training and CONDITIONAL/HOLD for protected evaluation because the MIT-licensed harness does not clear issue text, repository snapshots, patches, tests or third-party contributions. The Stack v2 remains HOLD: bulk access requires a Software Heritage/INRIA agreement, original source licences and attribution remain applicable, and users must honour current-version/removal requirements. No content was acquired, copied, sampled, processed, approved or assigned to a split; no access terms were accepted.


## 2027-01-01 International case-law and legal-text rights audit

The review of CourtListener, CanLII, BAILII, the European Court of Human Rights/HUDOC and Supreme Court of Canada decisions is recorded in [dataset-international-case-law-and-legal-text-rights-audit-2027-01-01.md](dataset-international-case-law-and-legal-text-rights-audit-2027-01-01.md), sections 256–260. CourtListener is CONDITIONAL for carefully scoped opinion-text candidates only, with third-party document and privacy filtering; no bulk acquisition is authorised. CanLII is EXCLUDED from bulk/systematic collection absent prior written permission. BAILII is EXCLUDED as a bulk route because its terms prohibit bulk download, storage of judgment HTML/search results and unauthorised automated indexing; qualifying Crown-copyright items should be sourced directly from authoritative publishers. ECHR/HUDOC is EXCLUDED for commercial training absent prior written permission, with non-official translations separately restricted. Supreme Court of Canada decisions/reasons are CONDITIONAL only within the Reproduction of Federal Law Order; headnotes/editorial features and other site content are separately restricted. No content was acquired, copied, sampled, processed, approved or assigned to a split; no permission request or agreement occurred.


## 2027-01-01 Multilingual web-corpus rights audit

The review of mC4, OSCAR, CulturaX, MADLAD-400 and their shared Common Crawl dependency is recorded in [dataset-multilingual-web-corpora-rights-audit-2027-01-01.md](dataset-multilingual-web-corpora-rights-audit-2027-01-01.md), sections 261–265. All remain HOLD: mC4 and MADLAD-400 carry ODC-BY dataset/database labels but their underlying Common Crawl pages may be subject to separate owner terms; OSCAR's CC0 notice expressly covers packaging/annotations, not the extracted text; CulturaX follows the mC4/OSCAR licences and warns that personal/sensitive information may remain. CulturaX reports 16 TB Parquet/27 TB unpacked and MADLAD-400's current repository listing is about 38.3 TB, both impractical as full acquisitions for the current laptop. Common Crawl access does not grant a universal licence to crawled pages. No data was downloaded, copied, sampled, processed, approved or assigned to a split; no terms were accepted.


## 2027-01-01 Speech-transcript corpora rights audit

The review of VoxPopuli, LibriSpeech, LibriSpeech-PC, Multilingual LibriSpeech, MLCommons People's Speech (supervised and unsupervised), GigaSpeech, TED-LIUM, AMI, Earnings-22 and SPGISpeech is recorded in [dataset-speech-transcript-corpora-rights-audit-2027-01-01.md](dataset-speech-transcript-corpora-rights-audit-2027-01-01.md), sections 266–276. VoxPopuli is CONDITIONAL/HOLD for transcribed text only: its repository labels VoxPopuli data CC0 but the European Parliament legal notice has item-level conditions, and the mixed LM bundle also includes separately licensed Europarl text. LibriSpeech, LibriSpeech-PC and eight-language MLS are CONDITIONAL/HOLD: OpenSLR labels them CC BY 4.0, but the underlying LibriVox/Project Gutenberg books require title/translator and UK territorial copyright review; LibriSpeech-PC is the most directly text-only format. People's Speech has distinct CC BY and CC BY-SA configurations, incomplete source provenance, privacy concerns and a current repository size of about 2.12 TB; only record-traceable CC BY subsets could be reconsidered after review. Unsupervised People's Speech is HOLD and audio-only, without transcripts. GigaSpeech is EXCLUDED under gated non-commercial research/education terms; TED-LIUM is EXCLUDED under CC BY-NC-ND 3.0. AMI is CONDITIONAL/HOLD for transcripts after participant privacy/consent review. Earnings-22 is HOLD because sources report CC BY-SA 4.0 while a mirror reports CC BY 4.0. SPGISpeech is EXCLUDED because its Kensho terms prohibit database creation and derivative/reprocessed use. No data was acquired, copied, sampled, processed, approved or assigned to a split; no gated terms were accepted.


## 2027-01-01 Multilingual speech-translation and meeting-corpus rights audit

The review of FLEURS, CoVoST/CoVoST 2, Europarl-ST, ICSI Meeting Corpus and MLCommons Multilingual Spoken Words is recorded in [dataset-multilingual-speech-translation-and-meeting-corpora-audit-2027-01-01.md](dataset-multilingual-speech-translation-and-meeting-corpora-audit-2027-01-01.md), sections 277–281. FLEURS is HOLD for training and conditional/hold for benchmark-only use: its CC BY 4.0 card derives prompts from FLoRes dev/devtest, whose separate audit records CC BY-SA 4.0, and reusing those prompts risks benchmark leakage. CoVoST/CoVoST 2 is HOLD because the upstream README labels CoVoST data CC0 while the current Hugging Face card labels CoVoST 2 CC BY-NC 4.0; Tatoeba evaluation sentences/audio have separate CC BY 2.0 FR and per-file audio licences. Europarl-ST is HOLD because the official release page reviewed did not expose a dataset-wide content licence, and EP source item conditions must be resolved. ICSI is CONDITIONAL/HOLD for transcript-only use under CC BY 4.0 after participant privacy/consent and third-party annotation review. MLCommons Multilingual Spoken Words is HOLD for general text training: CC BY 4.0, but audio-centric isolated word labels have limited LM value and speaker-identification restrictions apply. No data was acquired, copied, sampled, processed, approved or assigned to a split.


## 2027-01-01 Additional code corpora and programming-benchmark rights audit

The review of CodeSearchNet, MBPP, APPS, DS-1000 and CommitPackFT is recorded in [dataset-code-corpora-and-benchmarks-rights-audit-2027-01-01.md](dataset-code-corpora-and-benchmarks-rights-audit-2027-01-01.md), sections 282–286. CodeSearchNet is CONDITIONAL/HOLD for a record-filtered subset because source licences are supplied per language/record and the repository's MIT licence covers code/docs rather than all source snippets. MBPP is HOLD because the original Google Research README describes crowd-sourced tasks and split IDs but gives no dataset-content licence; a secondary Hugging Face CC BY 4.0 label needs reconciliation. APPS is HOLD because the 10,000-row benchmark includes externally sourced problems (example source URL is Codeforces) and the reviewed material does not establish complete item-level rights, notwithstanding an MIT label on the mirror. DS-1000 is HOLD for training because its paper identifies Stack Overflow as the source and the project has not resolved source-platform rights; preserve all 1,000 test examples as protected evaluation material. CommitPackFT is CONDITIONAL/HOLD for a future record-filtered subset: it has 702,062 samples (1,545.02 MB) across 277 languages, with per-row repository/licence fields, but the top-level MIT metadata does not replace source-repository licences; exclude unknown/incompatible rows and verify each source at the relevant commit. No data was acquired, copied, sampled, processed, approved or assigned to a split.


## 2027-01-01 Code-instruction and synthetic coding-corpus rights audit

The review of CodeAlpaca 20K, Magicoder OSS-Instruct-75K, Magicoder-Evol-Instruct-110K/Evol-CodeAlpaca-v1, CodeFeedback-Filtered-Instruction and WizardCoder resources is recorded in [dataset-code-instruction-synthetic-corpora-rights-audit-2027-01-01.md](dataset-code-instruction-synthetic-corpora-rights-audit-2027-01-01.md), sections 287–291. CodeAlpaca is HOLD because its 20K outputs were generated by text-davinci-003, the original README's Apache badge points to Stanford Alpaca's licence, and Hugging Face mirrors conflict between Apache-2.0 and CC BY 4.0. Magicoder OSS-Instruct-75K is CONDITIONAL/HOLD: synthetic outputs are generated from StarCoderData seed snippets, so source-file rights, provenance, The Stack removals and possible retained expression need record-level review despite the MIT metadata. Magicoder-Evol-Instruct-110K is HOLD because its Apache-2.0 card identifies it as a decontaminated derivative of Evol-CodeAlpaca-v1 but does not establish complete upstream content rights. CodeFeedback-Filtered-Instruction is HOLD: 156,526 records are aggregated from four sources, including a Python ShareGPT subset and model-generated content; its Apache-2.0 metadata does not reconcile all upstream rights. WizardCoder resources are EXCLUDED under the official academic-research-only, non-commercial restriction. Synthetic generation/decontamination is not a substitute for source rights or provenance. No data was acquired, copied, sampled, processed, approved or assigned to a split.


## 2027-01-01 Mathematical reasoning and synthetic-math corpus rights audit

The review of NuminaMath-CoT, MetaMathQA, OpenMathInstruct-1, Orca-Math Word Problems 200K and PRM800K is recorded in [dataset-mathematical-reasoning-synthetic-corpora-rights-audit-2027-01-01.md](dataset-mathematical-reasoning-synthetic-corpora-rights-audit-2027-01-01.md), sections 292–296. NuminaMath-CoT is HOLD: current main revision 9d8d210 declares Apache-2.0, while earlier pinned revisions declared CC BY-NC 4.0; its source mix includes exam PDFs, forums, contest problems and other datasets, and its source-breakdown total differs from the reported train+test row count by 14. MetaMathQA is CONDITIONAL/HOLD for a source-filtered candidate: 395K rows are augmented only from GSM8K/MATH training subsets, but the full set inherits the unresolved MATH contest-problem rights issue; a GSM8K-only subset may be reconsidered after row-level provenance. OpenMathInstruct-1 has 1.8M pairs and an approximately 8.94 GB repository footprint under the NVIDIA License, which permits commercial use subject to redistribution/notices/patent/trademark terms; upstream GSM8K/MATH training-source rights remain a gate. Orca-Math is CONDITIONAL/HOLD: 200,035 MIT-labelled rows with Azure GPT-4 Turbo-generated answers, but seed questions originate from Lila and DMath and need source-level clearance. PRM800K is HOLD: 800K step labels for model-generated MATH solutions; repository MIT licence scope does not clearly grant the dataset records, and its nonstandard split moves 4,500 original MATH test problems into training while retaining only 500 held-out problems. Labeler UUID/timestamp metadata requires privacy review. No data was acquired, copied, sampled, processed, approved or assigned to a split.


## 2027-01-01 Math-instruction benchmarks and derivative-corpus rights audit

The review of MathInstruct, CAMEL Math, MathQA, TheoremQA and NumGLUE is recorded in [dataset-math-instruction-benchmarks-and-derivatives-rights-audit-2027-01-01.md](dataset-math-instruction-benchmarks-and-derivatives-rights-audit-2027-01-01.md), sections 297–301. MathInstruct is HOLD as a full aggregate: its top-level MIT tag coexists with component-specific licences, including CAMEL Math CC BY-NC 4.0 and GSM8K-RFT with no listed licence; its card says 13 sources but its licence table accounts for only nine entries. CAMEL Math is EXCLUDED under the current commercial-training-compatible policy (50K GPT-4-generated pairs under CC BY-NC 4.0 and a research-only gate). MathQA is CONDITIONAL/HOLD for train-only use after AQuA-RAT source rights are verified; protect its 4,475 validation and 2,985 test examples. TheoremQA is CONDITIONAL/HOLD for protected evaluation only (800 expert-annotated test QA pairs, 350+ theorems, image field; source/image rights need review). NumGLUE is CONDITIONAL/HOLD as a protected eight-task benchmark; review each upstream task/source and preserve train/validation/test mapping. No data was acquired, copied, sampled, processed, approved or assigned to a split.


## 2027-01-01 Large instruction mixtures and chat-corpus rights audit

The review of UltraChat 200K, OpenHermes 2.5, SlimOrca, Tulu V2 SFT Mixture and LMSYS-Chat-1M is recorded in [dataset-large-instruction-mixtures-and-chat-corpora-rights-audit-2027-01-01.md](dataset-large-instruction-mixtures-and-chat-corpora-rights-audit-2027-01-01.md), sections 302–306. UltraChat 200K is CONDITIONAL/HOLD: its MIT-tagged release contains ChatGPT-generated dialogues and four distinct SFT/generation train/test splits; generated-output terms and source release require review. OpenHermes 2.5 is HOLD as an aggregate because its approximately 1M examples compile many datasets, including non-commercial and academic-only components, LMSYS Chat-1M and sources with missing provenance/licences. SlimOrca is HOLD pending FLAN component rights and source lineage; its MIT tag does not clear the FLAN mixture or GPT-4 completions. Tulu V2 is HOLD as an aggregate: its ODC-BY notice expressly says subset licences differ and some are non-commercial; CC BY-NC, CC BY-NC-SA and unlicensed components must be excluded or held. LMSYS-Chat-1M is EXCLUDED from the current project corpus pending a materially different written grant; its gated agreement is non-transferable/non-sublicensable, restricts dataset transfer and permits deletion requests, while the corpus contains real-user conversations with imperfect redaction and no benchmark decontamination. No gated terms were accepted and no data was accessed, copied, sampled or processed.


## 2027-01-01 Instruction-source components and code-mixture rights audit

The review of Airoboros 2.2, GPT4-LLM/GPT4-LLM-Cleaned, LIMA, Glaive Code Assistant and Open-Platypus is recorded in [dataset-instruction-source-components-and-code-mixtures-rights-audit-2027-01-01.md](dataset-instruction-source-components-and-code-mixtures-rights-audit-2027-01-01.md), sections 307–311. Airoboros 2.2 is HOLD pending authoritative review of GPT-4 API terms (the author warns about restrictions concerning competing models), web-scraped source rights and benchmark contamination. GPT4-LLM and its cleaned mirror are EXCLUDED because the original repository explicitly licenses the data CC BY-NC 4.0 for research-only use; cleaning disclaimers does not change the source licence. LIMA is EXCLUDED because its README applies CC BY-NC-SA or any stricter source licence. Glaive Code Assistant is CONDITIONAL/HOLD: approximately 140K synthetic code QA examples and Apache-2.0 metadata, but generation/source provenance and licence coverage need confirmation. Open-Platypus is HOLD as an aggregate: 24,926 rows combine sources with CC BY-NC-SA, non-commercial, missing and other licences; its reported removal of approximately 200 benchmark-test questions is not comprehensive decontamination evidence. No data was acquired, copied, sampled, processed, approved or assigned to a split.


## 2027-01-01 FLAN, ShareGPT and automatically generated instruction-corpus rights audit

The review of the FLAN Collection/Open-Orca FLAN mirror, OpenOrca, ShareGPT Vicuna Unfiltered and Unnatural Instructions is recorded in [dataset-flan-sharegpt-and-automatically-generated-instruction-corpora-rights-audit-2027-01-01.md](dataset-flan-sharegpt-and-automatically-generated-instruction-corpora-rights-audit-2027-01-01.md), sections 312–315. FLAN is HOLD as an aggregate: the approximately 300 GB Open-Orca mirror displays CC BY 4.0 but explicitly says component dataset licences still apply; Google's Apache-2.0 licence covers the repository code, not all underlying tasks. OpenOrca is HOLD: approximately 1M GPT-4 and 3.2M GPT-3.5 completions are generated from FLAN questions, with an MIT tag but no split and inherited component-rights issues. ShareGPT Vicuna Unfiltered is HOLD: a third-party Apache-2.0 re-upload of about 53K cleaned conversations does not establish original contributor rights, consent or privacy clearance. Unnatural Instructions is HOLD: the original repo MIT licence covers software/documentation, not clearly the dataset; its README says 68,478 core and 240,670 full examples while the Hugging Face mirror metadata reports 66,010 rows, requiring reconciliation. No data was acquired, copied, sampled, processed, approved or assigned to a split.


## 2027-01-01 Real-user chat and preference-corpus rights audit

The review of WildChat-1M, Chatbot Arena Conversations, UltraFeedback and UltraFeedback Binarized Preferences Cleaned is recorded in [dataset-real-user-chat-and-preference-corpora-rights-audit-2027-01-01.md](dataset-real-user-chat-and-preference-corpora-rights-audit-2027-01-01.md), sections 316–319. WildChat is HOLD: the current card reports 837,987 rows under ODC-BY but includes real user conversations and metadata such as hashed IPs, inferred location and request headers; a database licence does not resolve consent/privacy risks. Chatbot Arena Conversations is HOLD for prompt-only review and EXCLUDED for model outputs under CC BY-NC 4.0; it contains 33K conversations, user identifiers/timestamps and gated terms, with no access requested. UltraFeedback is HOLD as a 63,967-prompt/256K-response/380K-feedback aggregate from six source datasets and 17 models; the MIT tag does not clear source or model-output terms. Its Argilla binarized derivative is also HOLD; targeted TruthfulQA/ShareGPT decontamination does not resolve upstream rights or prove full benchmark cleanliness. No data was acquired, copied, sampled, processed, approved or assigned to a split.


## 2027-01-01 Preference and reward-model corpus rights audit

The review of HelpSteer, HelpSteer2, Nectar, PKU-SafeRLHF and Anthropic HH-RLHF is recorded in [dataset-preference-and-reward-model-corpora-rights-audit-2027-01-01.md](dataset-preference-and-reward-model-corpora-rights-audit-2027-01-01.md), sections 320–324. HelpSteer is CONDITIONAL/HOLD for a later preference/reward-model workflow (CC BY 4.0; 37,120 examples; prompts from templates/Scale AI, responses from an in-house model and Scale AI human ratings). HelpSteer2 is CONDITIONAL/HOLD, but its prompts are mostly ShareGPT-derived, so the earlier ShareGPT rights/consent blocker remains. Nectar is EXCLUDED because its Apache-2.0 label is explicitly conditional on not competing with OpenAI and the card also describes a non-commercial research-preview use. PKU-SafeRLHF is EXCLUDED under CC BY-NC 4.0. Anthropic HH-RLHF is CONDITIONAL/HOLD for preference-model research only; its card says not to use preference data for supervised dialogue training and not to use the separate red-team transcript subset for fine-tuning or preference modelling. No data was acquired, copied, sampled, processed, approved or assigned to a split.


## 2027-01-01 Consolidated rights triage register

A consolidated screening register for sections 282–339 is available in [dataset-rights-triage-register-2027-01-01.md](dataset-rights-triage-register-2027-01-01.md). It groups 58 additional source/derivative candidates by domain, records their current preliminary status and principal rights/provenance/split gate, and states project-wide controls before any acquisition. The register is a navigation/decision aid only: no source is approved, and it does not replace the detailed source audits or legal review.


## 2027-01-01 Preference-benchmark and reward-mixture rights audit

The review of Skywork Reward Preference 80K v0.1/v0.2, OffsetBias and RewardBench is recorded in [dataset-preference-benchmark-and-reward-mixture-rights-audit-2027-01-01.md](dataset-preference-benchmark-and-reward-mixture-rights-audit-2027-01-01.md), sections 325–327. Skywork Reward Preference 80K is HOLD for future reward-model research: v0.2 reports 77,016 pairs from HelpSteer2, OffsetBias, WildGuard and Magpie sources and removes 4,957 pairs with RewardBench overlap, while v0.1 reports 81,973 and is explicitly contaminated for RewardBench evaluation; neither card declares a dataset licence. OffsetBias is CONDITIONAL/HOLD: 8,504 BSD-3-Clause-labelled preference examples use prompts from Alpaca, UltraChat, Evol-Instruct and FLAN, with GPT-3.5/GPT-4/Claude 3 Opus responses; source and provider terms remain unresolved. RewardBench is CONDITIONAL/HOLD for protected evaluation only: ODC-BY, 5,123 raw and 2,985 filtered examples from multiple benchmark sources; keep all examples out of training/tokenizer/synthetic-data paths and review component rights. No data was acquired, copied, sampled, processed, approved or assigned to a split.


## 2027-01-01 Tool-use and software-agent benchmark rights audit

The review of ToolBench, API-Bank and SWE-bench Verified is recorded in [dataset-tool-use-agent-benchmarks-rights-audit-2027-01-01.md](dataset-tool-use-agent-benchmarks-rights-audit-2027-01-01.md), sections 328–330. ToolBench is EXCLUDED under current policy pending written clarification of its research/educational-only statement, the conflicting Apache-2.0 declaration and rights for RapidAPI-sourced material/ChatGPT-generated outputs. API-Bank is HOLD: its Hub README is only a 21-byte MIT metadata declaration and does not establish that embedded dialogue, API schemas, examples and outputs are all covered; training/evaluation splits must remain separate. SWE-bench Verified is HOLD for protected evaluation only if content rights are cleared; its official card has no dataset licence declaration and its GitHub issue/PR text and contributions are not automatically relicensed by the project code's MIT licence. All benchmark content remains excluded from training, tokenizer fitting and synthetic-data generation. No data was acquired or processed.


## 2027-01-01 ToolAlpaca, ToolQA and ToolTalk rights audit

The review of ToolAlpaca, ToolQA and ToolTalk is recorded in [dataset-toolalpaca-toolqa-and-tooltalk-rights-audit-2027-01-01.md](dataset-toolalpaca-toolqa-and-tooltalk-rights-audit-2027-01-01.md), sections 331–333. ToolAlpaca is CONDITIONAL/HOLD for future tool-use SFT: its official repository is Apache-2.0 and describes 3,938 generated instances, but third-party API catalogue rights, provider terms and a mirror count discrepancy (4,046 train + 68 test) require reconciliation; keep evaluation data protected. ToolQA is CONDITIONAL/HOLD for protected evaluation only after source-component rights review; the official project declares Apache-2.0, but its 1,530-question benchmark includes multiple external corpora (including Yelp, Airbnb, GSM8K, DBLP and SciREX), so the assembled benchmark and answers remain out of training. ToolTalk samples are HOLD; the listing is gated (auto), audio/text, and labelled licence other, with no adequate recording/participant-consent or privacy evidence. No gated access was requested or accepted. No data was acquired or processed.


## 2027-01-01 ToolACE and function-calling benchmark rights audit

The review of ToolACE and the Berkeley Function Calling Leaderboard (BFCL) is recorded in [dataset-toolace-and-function-calling-benchmark-rights-audit-2027-01-01.md](dataset-toolace-and-function-calling-benchmark-rights-audit-2027-01-01.md), sections 334–335. ToolACE is CONDITIONAL/HOLD for a later tool-use SFT stage: its official card declares Apache-2.0 and reports 11,300 rows generated over a 26,507-API pool, but per-API source provenance, third-party documentation rights and generation model/provider terms need verification; the card has only one train split. BFCL is HOLD for protected evaluation only after release-specific rights/privacy review; although its card declares Apache-2.0, V2 Live explicitly uses real-world user-provided queries collected through partnerships and public access to the hosted endpoint. Keep all BFCL prompts, schemas and expected calls outside training and tuning, and do not assume V1/V2/V3 share identical provenance. No data was acquired or processed.


## 2027-01-01 τ-family and evolving tool-agent benchmark rights audit

The review of Δ-τ Bench, τ-bench/τ²/τ³-bench, τ-bench-LILT and AgentSuite τ-bench trajectories is recorded in [dataset-tau-and-evolving-tool-agent-benchmark-rights-audit-2027-01-01.md](dataset-tau-and-evolving-tool-agent-benchmark-rights-audit-2027-01-01.md), sections 336–339. Δ-τ Bench is HOLD for evaluation pending a dataset-content licence; the card describes 1,588 tasks (1,191 train / 397 test), while the linked MIT licence applies to code and does not establish data rights. Original τ-bench is MIT-licensed but marked outdated; later τ²/τ³ releases must be versioned separately and kept evaluation-only. τ-bench-LILT is MIT but gated with a non-redistribution condition and an explicit canary against pretraining; no access requested or terms accepted. AgentSuite trajectories cover 30 models × 165 tasks but have no dataset licence declaration and require provider-output terms/provenance review. No data was acquired or processed.


## 2027-01-01 Consolidated rights register extension

The consolidated [dataset-rights-triage-register-2027-01-01.md](dataset-rights-triage-register-2027-01-01.md) now covers sections 282–339 (58 sequential candidate entries), including the new tool-use, function-calling, software-agent and τ-family benchmark reviews. The register records each source's preliminary status and principal rights/provenance/split gate. It remains a screening aid only; no source is approved for acquisition or use.


## 2027-01-01 UK and international museum research-text rights audit

The review of the Victoria and Albert Museum (V&A), the British Museum Research Repository and the Getty Vocabularies is recorded in [dataset-uk-and-international-museum-research-text-rights-audit-2027-01-01.md](dataset-uk-and-international-museum-research-text-rights-audit-2027-01-01.md), sections 138–141. V&A website/API content is HOLD or EXCLUDE from commercial training absent express written permission: its current API terms describe non-commercial personal/educational use and direct commercial use enquiries to V&A Images; third-party content remains separately protected. British Museum Research Repository items are conditional only where the exact record and file carry a compatible licence; unlicensed items are all rights reserved and embargoed items remain excluded. Getty AAT/TGN/ULAN data carry a current 2026 CC0 designation and are a high-priority conditional terminology candidate, subject to exact snapshot/version validation, provenance and contextual review. Legacy ODC-By snapshots must retain their own terms; CONA/IA future access remains unsettled. No content was downloaded or processed, and no source is approved.


## 2027-01-01 Wellcome and UK museum/library collection rights audit

The review of Wellcome Collection, National Museums Scotland (NMS) and Royal Museums Greenwich (RMG) is recorded in [dataset-wellcome-nms-and-royal-museums-greenwich-rights-audit-2027-01-01.md](dataset-wellcome-nms-and-royal-museums-greenwich-rights-audit-2027-01-01.md), sections 142–145. Wellcome has mixed item-level Public Domain/CC0, CC BY, CC BY-NC and other rights; only exact compatible item/field notices are conditional candidates, with privacy, sensitivity, takedown and source-work checks. Subscription e-resources are limited to non-commercial research/private study and are excluded. NMS permits commercial reuse of certain Public Task information, but exact content and a compatible licence or written grant must be established; free catalogue access is not a blanket licence. RMG collection records/images are offered under CC BY-NC-ND where indicated and are excluded under current project policy; API use is subject to terms and does not itself grant commercial training rights. No content was acquired or processed.


## 2027-01-01 HPLT multilingual web-corpus rights audit

The review of HPLT Monolingual Datasets 3.0 and the HPLT Pool 4.0 is recorded in [dataset-hplt-multilingual-web-corpus-rights-audit-2027-01-01.md](dataset-hplt-multilingual-web-corpus-rights-audit-2027-01-01.md), sections 146–147. HPLT v3.0 is HOLD: its terms explicitly say the CC0 grant covers the corpus packaging, not the underlying extracted text, and source-work rights remain unresolved despite CC0 metadata labels. HPLT Pool 4.0 is HOLD and is not a training-ready release: the project describes it as a roughly 440 TiB raw research pool, not directly suitable for language engineering, with a cleaned/filtered release still pending and no v4-specific training grant established in the reviewed material. No data was downloaded or processed; no source is approved or assigned to a split.


## 2027-01-01 CC-100 and OPUS-100 multilingual corpus rights audit

The review of CC-100 and OPUS-100 is recorded in [dataset-cc100-and-opus100-multilingual-corpora-rights-audit-2027-01-01.md](dataset-cc100-and-opus100-multilingual-corpora-rights-audit-2027-01-01.md), sections 148–149. CC-100 is HOLD: its Hugging Face card declares the licence unknown, the corpus is Common Crawl-derived, source-site rights remain applicable, and the card explicitly warns that personal/sensitive information may be present. OPUS-100 is HOLD as an aggregate: the card declares the licence unknown and the corpus concatenates heterogeneous OPUS sources, each requiring version-specific rights and attribution review. Preserve original evaluation splits. No data was downloaded or processed; no source is approved or assigned to a split.


## 2027-01-01 Tatoeba CC0-only export readiness audit

The focused review of Tatoeba's separate CC0-only sentence export is recorded in [dataset-tatoeba-cc0-subset-readiness-audit-2027-01-01.md](dataset-tatoeba-cc0-subset-readiness-audit-2027-01-01.md), section 150. The official weekly export contains only sentences available under CC0 1.0 and includes sentence ID, language code, text and last-modified date. Tatoeba says CC0 is an explicit contributor choice and is limited to original sentences; translations and audio are not cleared by the CC0-only export. This is a CONDITIONAL high-priority bounded text candidate, subject to pinning the exact export, privacy/safety/quality checks and language-scope selection. Do not confuse it with the general CC BY 2.0 FR export. No data was downloaded or processed; no source is approved or assigned to a split.


## 2027-01-01 Public-domain book collections and OpenStax audit

The review of Standard Ebooks, Project Gutenberg and OpenStax is recorded in [dataset-public-domain-books-and-openstax-rights-audit-2027-01-01.md](dataset-public-domain-books-and-openstax-rights-audit-2027-01-01.md), sections 151–153. Standard Ebooks is a CONDITIONAL per-work candidate: its selection policy is based on US public-domain status and expressly warns that territorial status differs; verify UK rights and separate translations/annotations/illustrations. Project Gutenberg is HOLD for UK use pending per-work territorial review, package/trademark handling and authorised bulk-access route; its terms warn non-US users to check local law and restrict automated access to the main site. OpenStax is EXCLUDE under current project policy unless a separate commercial grant is obtained, because its books are CC BY-NC-SA 4.0. No files were downloaded or processed and no source is approved or assigned to a split.


## 2027-01-01 UK Parliamentary records and Open Parliament Licence audit

The review of OPL-labelled UK Parliamentary records and Hansard is recorded in [dataset-uk-parliamentary-records-open-parliament-licence-audit-2027-01-01.md](dataset-uk-parliamentary-records-open-parliament-licence-audit-2027-01-01.md), section 154. OPL v3.0 permits commercial use and adaptation with attribution, but expressly excludes personal data and third-party rights Parliament cannot license. Therefore the candidate remains HOLD pending exact record/dataset licence scope and privacy/third-party screening; API availability alone is not a rights grant. The Historic Hansard archive is a separate HOLD because its landing page says all Parliamentary copyrights are reserved; do not assume OPL applies. No data was downloaded or processed and no source is approved or assigned to a split.


## 2027-01-01 legislation.gov.uk statutory-text rights audit

The review of UK legislation text on legislation.gov.uk is recorded in [dataset-legislation-gov-uk-open-government-licence-audit-2027-01-01.md](dataset-legislation-gov-uk-open-government-licence-audit-2027-01-01.md), section 155. The site states content is OGL v3.0 except where otherwise stated, and its reuse statement says legislation text can be reused under OGL; Westlaw UK and British History Online contributions need additional attribution, while EUR-Lex-derived material follows a separate EU reuse regime. XML/RDF/XML and OpenAPI formats exist. This is a CONDITIONAL high-priority structured-text candidate, pending item-level rights, personal-data/third-party screening, version policy and an approved bulk-access route. The fair-use policy discourages a large one-off crawl and specifies crawler identification/rate constraints. No data was downloaded or processed; no source is approved or assigned to a split.


## 2027-01-01 Wikimedia / Wikipedia text-dump rights audit

The review of Wikimedia text dumps is recorded in [dataset-wikimedia-wikipedia-dumps-rights-audit-2027-01-01.md](dataset-wikimedia-wikipedia-dumps-rights-audit-2027-01-01.md), section 156. Default community text licensing uses CC BY-SA 4.0 and GFDL; commercial reuse is permitted subject to licence conditions, attribution and ShareAlike obligations. Page-level imported content can carry other terms. Whether model training, weights or outputs trigger obligations remains unresolved and requires qualified legal review. Disposition: HOLD pending that review and explicit project acceptance of the conditions. Wikimedia dumps are monthly, but documented as not consistent/complete; January 2027 export transition and User-Agent enforcement need checking before acquisition. No content downloaded or processed; no source approved or assigned to a split.


## 2027-01-01 EUR-Lex EU legal-documents rights audit

The review of EUR-Lex legal documents, editorial content and metadata is recorded in [dataset-eur-lex-eu-legal-documents-reuse-audit-2027-01-01.md](dataset-eur-lex-eu-legal-documents-reuse-audit-2027-01-01.md), section 157. EUR-Lex says legal documents may be reused commercially unless otherwise specified; EU-owned editorial content, summaries and consolidated texts are CC BY 4.0, while metadata is CC0 1.0. Third-party content, identifiable people and documents with special conditions need separate review. Commission Decision 2011/833/EU applies to specified Commission-produced documents and has exclusions; it should not be assumed to cover every EUR-Lex record. Bulk download of in-force legal acts requires EU Login; XML webservice registration and Cellar REST/SPARQL are also documented. CONDITIONAL bounded multilingual legal-text candidate; no account or download authorised or performed.


## 2027-01-01 Phase 3 priority candidate shortlist

The comparative shortlist is in [dataset-priority-candidate-shortlist-2027-01-01.md](dataset-priority-candidate-shortlist-2027-01-01.md). For the next rights/engineering readiness step only (not approval or acquisition), the current order is: (1) Tatoeba's distinct CC0-only original-sentence export as a bounded pilot candidate; (2) legislation.gov.uk statutory text; (3) EUR-Lex legal documents; (4) UK Parliament OPL-labelled records/Hansard (HOLD); and (5) Wikimedia/Wikipedia dumps (HOLD pending ShareAlike/model-training legal review). The shortlist defines rights, quality, privacy, provenance, split-isolation and local-hardware gates. No source is approved and no data was downloaded or processed.


## 2027-01-01 Tatoeba CC0-only pilot validation specification

The pre-acquisition validation plan is recorded in [dataset-tatoeba-cc0-pilot-validation-spec-2027-01-01.md](dataset-tatoeba-cc0-pilot-validation-spec-2027-01-01.md). It defines the exact CC0-only export boundary, source/rights evidence, language-scope decision, four-field TSV validation, privacy and age-appropriate safety screening, quality and duplicate analysis, provenance manifest, split-isolation gates and local-resource measurements. It also records a source-schema nuance: the Downloads page explicitly labels the general Sentences export language field ISO 639-3, but the CC0 section only names the `Lang` field, so the CC0 code standard must be verified from an approved snapshot rather than assumed. This remains a CONDITIONAL research candidate only. CC0 is not a privacy or third-party-rights clearance and does not waive rights held by others; the pilot specification requires a provenance and residual-rights screen. No data acquired or processed; no approval or split assignment.


## 2027-01-01 legislation.gov.uk coverage and operational audit

The deeper coverage/versioning review is recorded in [dataset-legislation-gov-uk-coverage-versioning-operational-audit-2027-01-01.md](dataset-legislation-gov-uk-coverage-versioning-operational-audit-2027-01-01.md), section 158. It establishes that the official collection is partial and multi-source; version/extent/language semantics matter; historical XML coverage and currency are uneven; Publication Log history has known gaps; OGL excludes personal data and third-party rights; associated documents need separate review; and the official access documentation has a 3,000-versus-1,500 requests/5-minute discrepancy across two pages. Proposed first pilot boundary is modern UK primary legislation with structured CLML XML only, subject to explicit project approval. Disposition remains CONDITIONAL; no acquisition, API requests or processing.


### Bulk-download route follow-up (section 159)
The official CLML schema repository references a public bulk-download site, and an older National Archives technical PDF documents its alpha dataset families and formats. The PDF says bulk files are UK-only, periodically updated while the alpha was being completed, and omit outstanding/unapplied-effects metadata that appears in API CLML. It lists enacted, revised-latest, revised-historical and amendment datasets, plus CLML/AKN/XHTML/HTML5/plaintext/PDF. The current endpoint spelling/status, snapshot freshness and inventory are not verified; no request/download was made. This supersedes the earlier statement that no bulk route had been identified, but does not change CONDITIONAL status.


### Current endpoint and API reconciliation follow-up (section 160)
The official CLML schema README confirms the canonical bulk hostname `http://leggovuk.s3-website-eu-west-1.amazonaws.com`, but current availability, index, snapshot date and inventory remain unverified; the web research client could not retrieve the HTTP-only website endpoint, which is not evidence of retirement. Current TNA API documentation provides paginated CLML feeds, a Publication Log and effect metadata, but the Publication Log has pre-5 July 2023 gaps and effect records are not machine-readable amendment instructions. The current API guide and legacy Fair Use Policy still disagree on rate ceilings/measurement. Disposition remains CONDITIONAL; no access request or data acquisition was made.


### Tatoeba language-code clarification (section 150)
Tatoeba's language-request guidance uses individual-language ISO 639-3 codes as the normal policy for newly supported languages, but explicitly preserves legacy exceptions; the current CC0 export list includes Arabic, Berber and Odia (names also present in the exception list), plus “Unknown language”; exact code-to-name matches must be confirmed from an approved snapshot. The CC0 Lang field itself is not explicitly documented as ISO 639-3. Preserve raw codes and, only after separately approved acquisition, validate each against a pinned reference and report standard identifiers, documented exceptions and unresolved values separately. No data was acquired or processed; status remains CONDITIONAL.


### Bulk endpoint connectivity attempt (section 160)
The canonical S3 website endpoint is confirmed by the official schema README and is HTTP-only. The research browser's HTTPS attempt fails because S3 website endpoints do not support HTTPS; a separate HTTP attempt failed at DNS resolution in the research runtime before any HTTP response was received. No endpoint status, index or inventory was obtained, so operational availability remains unverified rather than classified as offline. No data was fetched.


### Tatoeba community-governance and metadata audit (section 151)
Tatoeba's published guidelines instruct contributors to submit natural complete sentences, prohibit copied copyrighted text and AI-generated sentences, prohibit references to non-public real people, and prohibit hateful/antagonistic content, spam and intentionally confusing examples. Its CC0 guide limits CC0 to original sentences created by contributors; the permission gate described there is for contributing under CC0, not a stated downstream-export access requirement. These are community rules, not proof of per-record enforcement; Tatoeba says it cannot systematically check all content. The four-field CC0 export has no owner, contributor-attestation, moderation or review fields. Detailed Sentences and experimental Users' sentence reviews contain usernames and are out of scope; do not join them without separate privacy/rights approval. Source remains CONDITIONAL.


### Tatoeba terms-versioning and licence-change follow-up (section 152)
The English Terms of Use page states an effective date of 24 April 2022 and says the latest French version prevails. Tatoeba says sentence licences can be changed only toward more restrictive terms, implications may not be retroactive, administrators may correct a licence for abuse, and deleting a contributor profile does not remove contributions (usernames are anonymised). Terms can change on publication. The English terms also disclaim systematic content/licence checks and factual validation. The French text was found through official indexed search results but direct browser opening failed; exact current French version/date must be verified before approval. Any future pilot needs pinned bilingual rights evidence and weekly snapshot diffs/removal-correction handling. Source remains CONDITIONAL.


### Tatoeba CC0 export implementation audit (section 153)
Inspected official `Tatoeba/tatoeba2` `dev` branch at commit `0f5ef70a7aa1169e888a6f474d03cf3d2a36f74c`. The weekly export SQL selects `id, lang, text, modified` from `sentences` where `correctness > -1` and `license = 'CC0 1.0'`, confirming the per-sentence CC0 filter and four-field schema. However, the same repository's sentence-table schema says the correctness field is currently unused; the filter is not a substantive quality review. The export query does not join usernames or the separate experimental user-review table. This confirms implementation intent at the pinned source revision, not live database correctness or per-record rights clearance. Source remains CONDITIONAL.


Implementation source links for section 153: [weekly export SQL](https://github.com/Tatoeba/tatoeba2/blob/0f5ef70a7aa1169e888a6f474d03cf3d2a36f74c/docs/database/scripts/weekly_exports.sql), [sentence table schema](https://github.com/Tatoeba/tatoeba2/blob/0f5ef70a7aa1169e888a6f474d03cf3d2a36f74c/docs/database/tables/sentences.sql), [SentencesTable model](https://github.com/Tatoeba/tatoeba2/blob/0f5ef70a7aa1169e888a6f474d03cf3d2a36f74c/src/Model/Table/SentencesTable.php), and [Downloads template](https://github.com/Tatoeba/tatoeba2/blob/0f5ef70a7aa1169e888a6f474d03cf3d2a36f74c/templates/Pages/downloads.php), all pinned to Tatoeba `dev` commit `0f5ef70a7aa1169e888a6f474d03cf3d2a36f74c`.


### Tatoeba language-code implementation and exception audit (section 154)
Inspected official `Tatoeba/tatoeba2` `dev` source at commit `0f5ef70a7aa1169e888a6f474d03cf3d2a36f74c`. The API `LanguageCode` schema explicitly accepts ISO 639-3 or exceptional Tatoeba codes, with lowercase alphabetic syntax and 3–4 characters; the language database stores unique codes in `varchar(4)`. The Downloads template's ISO 639-3 wording is therefore simplified, not a guarantee that all export values are standard ISO 639-3. The official exception article says its list may not be exhaustive and includes legacy macrolanguage/collection entries plus non-ISO codes (e.g. Berber and CycL). Preserve raw Lang; validate against pinned ISO 639-3 registry and versioned exception mapping; distinguish standard, documented exception, valid-unmapped, malformed and unknown placeholder. Do not infer or normalise unresolved values. No export acquired; source remains CONDITIONAL.

Pinned code references: [API schema](https://github.com/Tatoeba/tatoeba2/blob/0f5ef70a7aa1169e888a6f474d03cf3d2a36f74c/src/Controller/VHosts/Api/ApiController.php), [language table](https://github.com/Tatoeba/tatoeba2/blob/0f5ef70a7aa1169e888a6f474d03cf3d2a36f74c/docs/database/tables/languages.sql), [language library](https://github.com/Tatoeba/tatoeba2/blob/0f5ef70a7aa1169e888a6f474d03cf3d2a36f74c/src/Lib/LanguagesLib.php), [Downloads template](https://github.com/Tatoeba/tatoeba2/blob/0f5ef70a7aa1169e888a6f474d03cf3d2a36f74c/templates/Pages/downloads.php), and [Tatoeba exception list](https://en.wiki.tatoeba.org/articles/show/tatoeba-supported-languages-exceptions).


### Tatoeba nullable language-field audit (section 155)
At pinned `Tatoeba/tatoeba2` commit `0f5ef70a7aa1169e888a6f474d03cf3d2a36f74c`, the `sentences.lang` column is `varchar(4) DEFAULT NULL`. The weekly CC0 query selects `s.lang` directly and has no `IS NOT NULL` filter. The API schema says `lang` may be null when a language has an ISO 639-3 code but is not yet supported on Tatoeba. Thus null values are possible in the query result; null, empty, literal placeholder and non-empty codes must remain separate validation outcomes. The inspected Downloads helper documents only field layout, not SQL NULL serialisation; verify exact representation against a separately approved export fixture. Never infer missing language from sentence text. No export acquired; source remains CONDITIONAL.

Pinned evidence: [sentence schema](https://github.com/Tatoeba/tatoeba2/blob/0f5ef70a7aa1169e888a6f474d03cf3d2a36f74c/docs/database/tables/sentences.sql), [weekly CC0 SQL](https://github.com/Tatoeba/tatoeba2/blob/0f5ef70a7aa1169e888a6f474d03cf3d2a36f74c/docs/database/scripts/weekly_exports.sql), and [API sentence schema](https://github.com/Tatoeba/tatoeba2/blob/0f5ef70a7aa1169e888a6f474d03cf3d2a36f74c/src/Model/Behavior/ExposedOnApiBehavior.php).


### Tatoeba export-pipeline null handling verification (section 156)
Inspected pinned `docs/cron/export.sh` at Tatoeba commit `0f5ef70a7aa1169e888a6f474d03cf3d2a36f74c`. Its `split_file` function checks the second TSV field (Lang) for MySQL's raw null marker `\\N` or an empty string and routes either to the per-language `unknown` directory. It writes the original row unchanged, so the directory label is not substituted into the Lang field. The split is applied to `sentences_CC0.csv`. This confirms the pipeline anticipates null/empty values, not that every live snapshot contains them. Future validation should preserve `\\N` and empty distinctly and report counts separately. No data acquired; source remains CONDITIONAL.

Pinned source: [export.sh](https://github.com/Tatoeba/tatoeba2/blob/0f5ef70a7aa1169e888a6f474d03cf3d2a36f74c/docs/cron/export.sh).


### Tatoeba sentence storage and duplicate-integrity audit (section 157)
The pinned `sentences` schema stores text as `varbinary(1500) NOT NULL` (the comment notes four-byte UTF-8 support), and defines `KEY dedup_idx (text(767), lang)` as a non-unique index. It has no unique text/language constraint; the unique key is sentence ID. Thus the “dedup” index does not prove duplicates are eliminated. The 1,500 limit is bytes, not Unicode characters. The four-field CC0 export omits source hash, owner and creation timestamp. Future approved processing should decode UTF-8 strictly, report invalid bytes and byte-length distributions, measure exact/normalised duplicates separately, preserve source IDs and avoid destructive deduplication. No data acquired; source remains CONDITIONAL.

Pinned evidence: [sentence schema](https://github.com/Tatoeba/tatoeba2/blob/0f5ef70a7aa1169e888a6f474d03cf3d2a36f74c/docs/database/tables/sentences.sql) and [CC0 SQL](https://github.com/Tatoeba/tatoeba2/blob/0f5ef70a7aa1169e888a6f474d03cf3d2a36f74c/docs/database/scripts/weekly_exports.sql).

### USGS Water Science School rights audit (section 158)
A bounded educational-science prose candidate covering water-cycle, water-quality, surface-water, groundwater and water-use topics. USGS-authored information is described as U.S. public domain, but third-party images/media, outside-contributor lessons, staff likeness/voice and trademarked identifiers require exclusion or separate review. One inspected article carries an explicit page-level Public Domain notice; this is not a blanket clearance for the whole School. No complete inventory, stable bulk export, corpus size or snapshot cadence was established. UK territorial treatment remains unresolved. Disposition: CONDITIONAL for individually verified USGS-authored article prose only; external contributions and mixed media remain HOLD. No acquisition or processing.

Full audit: [USGS Water Science School rights and corpus-suitability audit](dataset-usgs-water-science-school-rights-audit-2027-01-01.md).


### England National Curriculum and national assessment rights audit (sections 95–96)

DfE National Curriculum framework and subject documents are CONDITIONAL at exact-item level: DfE's publication scheme and GOV.UK terms describe the OGL route but preserve item-level exceptions and third-party rights. STA's 2026 KS2 copyright report identifies OGL-covered Crown material, third-party English-reading extracts/images, and no third-party material in the specified maths and grammar/punctuation/spelling tests. Assessment papers are HOLD OUT of training by default to protect evaluation integrity. No files acquired or processed.

Full audit: [England National Curriculum and STA Key Stage 2 assessment text rights audit](dataset-england-national-curriculum-assessment-rights-audit-2027-01-01.md).


### The National Archives Discovery catalogue/API follow-up — 2027-01-01
Discovery contains catalogue descriptions from The National Archives and 2,500+ contributing archives; it is not full-text search of digitised records. The API's published terms expressly prohibit caching/storing API-returned content, making it incompatible with retaining a training corpus under current terms. General catalogue descriptions remain HOLD due multi-institution provenance; individually evidenced Crown/OGL descriptions are CONDITIONAL. Digitised records have separate non-commercial private-study/education restrictions and are not cleared for commercial training. No API call, export or permission request was made.

Detailed follow-up: [UK legal and archival text discovery audit](dataset-uk-legal-archival-text-discovery-2026-12-31.md).


### Our World in Data written-content and chart-data rights audit — 2027-01-01

OWID is a CONDITIONAL candidate for individually verified OWID-authored written material, subject to page-level rights, author attribution, third-party quotation/media exclusions and resolution of the FAQ's prior-approval language for material edits. Underlying chart datasets are HOLD by default because most originate with third-party providers; each provider's licence must be checked independently. The public Chart Data API exposes useful citation/version metadata but documents a 403 for non-redistributable data. Current Grapher software is not open-source for general reuse and is outside this corpus. No API call, article download, scrape or data export was performed.

Full audit: [Our World in Data written content and chart-data rights audit](dataset-our-world-in-data-rights-audit-2027-01-01.md).

### NLM LitArch Open Access subset — item-level licence and ingestion audit (section 237)
The NLM LitArch OA subset is CONDITIONAL only by exact downloadable-file licence. OA-subset membership is not blanket commercial-training permission: NLM says licence terms differ by work, and its tagging guidance recognises NC and ND restrictions. The official FTP service is the only automated retrieval route; its TXT/CSV inventory gives discovery metadata but not rights clearance. If later approved, preserve XML/PDF licence notices, BITS structure, file checksums, title/version metadata and third-party exclusions; screen clinical currency and personal information. No inventory or content was downloaded. Full audit: [scholarly metadata registries and repository rights audit](dataset-scholarly-metadata-registries-rights-audit-2027-01-01.md), section 237.

### DfE AI Content Store current operational and attribution recheck (section 69)
The main DfE AI Content Store remains CONDITIONAL. Current official version 2 pages (24 September 2026) still describe a beta service, 100 requests/minute, no aggressive scraping and a full-export contact route rather than API crawling. The homepage says its source audit reflects updates through January 2026 and requires an API key through DfE's subscription process. The licence page's contributor list includes DCMS/i.AI but the required main-store attribution omits it; preserve the published attribution and flag this discrepancy for any DCMS/i.AI-specific content. Keep original files, extracted elements, chunks and ZIP datasets distinct, with source-file lineage. No key, request, export or data was acquired. Full addendum: [DfE AI Content Store discovery audit](dataset-uk-education-ai-content-store-discovery-2026-12-31.md), section 69.

### Library of Congress Selected Digitized Books and MARC Open Access recheck (section 30)
The named Selected Digitized Books collection and its LC Labs package carry an explicit collection-level public-domain/free-reuse statement, making a bounded, item-verified subset a CONDITIONAL candidate. The published package is a historical exploratory snapshot: 90,414 books, 166,218 TXT/JSON files, 1,894 metadata items without text at the 2022 snapshot, and the growing collection is not fully represented. OCR quality, selection bias (including historical children's/YA emphasis), foreign works and third-party components require review. The loc.gov API is metadata/discovery only; MARC Open Access metadata is HOLD because the service says research/development use but does not publish an explicit commercial-training grant. No API or dataset was accessed. Full recheck: [literature, scholarly publishing and public-record audit](dataset-literature-scholarly-uk-public-records-2026-12-31.md), section 30.

### Europeana current rights-statement taxonomy recheck (section 31)
Europeana metadata remains CC0 1.0, but its goodwill guidelines request attribution to providers and aggregators, disclosure of modifications, same-terms sharing of metadata improvements and an update mechanism for dynamic records. The accepted-rights list updated 18 August 2026 distinguishes six CC licences, two CC public-domain tools and six RSC statements. RSC statements are not licences; InC/education-only/NoC-NC/NoC-OKLR/orphan/unknown labels do not themselves grant commercial training rights. CC BY is conditional; CC BY-SA is held pending ShareAlike interpretation for model weights; NC excluded; ND excluded for transformation pipeline absent legal clearance. Always use exact `edm:rights` plus provider evidence; CC0 metadata never transfers to linked objects. No API or data access occurred. Full update: [literature, scholarly publishing and public-record audit](dataset-literature-scholarly-uk-public-records-2026-12-31.md), section 31.


### Open Library and Internet Archive metadata/full-text rights audit (2027-01-01)
Open Library catalogue metadata is CONDITIONAL as a bounded metadata-only candidate: library donations are described as public domain and new contributions are requested under CC0 1.0, but Open Library's separate licensing page warns that existing contribution/jurisdiction rights issues may remain. Keep bibliographic metadata separate from expressive user/community fields and from linked Internet Archive books. Internet Archive scans/OCR/ebooks and Community Texts remain HOLD/EXCLUDE without item-specific training rights; controlled digital lending is an access mechanism, not a corpus licence. Open Library directs bulk metadata users to monthly dumps, not API harvesting; exclude reading logs, ratings, lists, profiles and other personal activity. No API call or data acquisition occurred.

Full audit: [Open Library and Internet Archive rights audit](dataset-open-library-and-internet-archive-rights-audit-2027-01-01.md).


### HathiTrust Digital Library and HTRC sunset / derived-feature audit (2027-01-01)
HathiTrust full-text books remain CONDITIONAL only for exact public-domain or open-licensed items after UK rights, vendor/source restrictions and component review; full-view/download access is not a training licence. In-copyright and limited/search-only full text is EXCLUDED absent a separate rights-holder grant. HTRC public Data Capsule/Analytics services were discontinued after 30 September 2026 and the Center closes at end-2026. Extracted Features v2.5 is a CC BY 4.0 derived dataset of page-level token/POS counts and metadata (April 2025 snapshot, 18.7m volumes); it is not ordinary ordered prose and the feature licence does not clear underlying books. No account, data request, API call or download occurred.

Full audit: [HathiTrust and HTRC rights audit](dataset-hathitrust-and-htrc-rights-audit-2027-01-01.md).


### Europarl, DCEP, TED transcripts and ParaCrawl rights audit (2027-01-01)
Europarl 1996–2011 is HOLD: its corpus page describes aligned Parliament proceedings but does not state a clear corpus-wide content licence; the EP general legal notice is conditional and does not clear every extracted record/translation. DCEP is HOLD for this project's intended commercial-capable model use: the EP grants rights free/worldwide for research purposes only and requires provenance/ownership attribution. TED transcripts are EXCLUDED absent a separate written AI/ML licence: current TED Terms explicitly exclude dataset incorporation and model training/evaluation/operation even for non-commercial research. ParaCrawl is HOLD because its CC0 licence covers packaging only; the project disclaims ownership of the extracted text. No data acquired.

Full audit: [Europarl, DCEP, TED and ParaCrawl rights audit](dataset-europarl-dcep-ted-paracrawl-rights-audit-2027-01-01.md).


### DGT-Acquis and JRC-Acquis multilingual legal corpus audit (2027-01-01)
DGT-Acquis is a CONDITIONAL, high-priority multilingual legal-text candidate: the Commission's specific terms grant non-exclusive, worldwide, free rights for uses complying with Decision 2011/833/EU, which generally permits commercial/non-commercial reuse with attribution/no-distortion and excludes third-party rights/personal-data cases. It covers OJ materials mid-2004–2011 in up to 23 languages; preserve document/CELEX/source and segment provenance. JRC-Acquis remains HOLD for commercial-capable training because OP controls distribution and its non-commercial research-partner wording is not a clear commercial training grant; it is an approximate, non-authoritative corpus with preliminary/mislabelled translation quality issues. Exclude EuroVoc text pending separate OP permission. No data accessed.

Full audit: [DGT-Acquis and JRC-Acquis rights audit](dataset-dgt-acquis-and-jrc-acquis-rights-audit-2027-01-01.md).


### DGT-TM, EAC-TM and ECDC-TM translation-memory rights audit (2027-01-01)
DGT-TM is CONDITIONAL: the Commission grants non-exclusive, free, worldwide rights for uses complying with Decision 2011/833/EU; it is a 24-language, EURAMIS-derived collection of fragments with preprocessing, automatic post-2011 alignment, duplicates and non-Acquis records. EAC-TM is HOLD pending rights-chain confirmation for National Agency translations; its small 2012 Forms/Reference TMX files are labels/values, not prose. ECDC-TM is CONDITIONAL under its explicit perpetual, worldwide, royalty-free commercial/non-commercial licence; pin the October 2012 package and keep the separate English full-text package on hold pending scope verification. No data accessed.

Full audit: [DGT-TM, EAC-TM and ECDC-TM rights audit](dataset-dgt-eac-ecdc-translation-memory-rights-audit-2027-01-01.md).


### Justice Laws Website and Canadian federal legislative XML (2027-01-01)
The Justice Laws Website's federal Acts and Regulations are a high-priority **CONDITIONAL** legal-text candidate. The Reproduction of Federal Law Order permits reproduction of federal enactments/consolidations without charge or permission, subject to accuracy and non-official-representation conditions; Open Government Portal records the XML index and bulk resources under OGL Canada 2.0, including commercial reuse. Preserve the two distinct rights bases and obtain legal review of ML-training/downstream-weight scope. Exclude stale provincial court-rule XML identified in repository issue #10, point-in-time/repealed versions from the current-law pool, repository software/assets, third-party material and personal data. Keep bilingual versions, identifiers and current-to/last-amended dates separate. No data acquired.

Full audit: [Justice Laws Website and Canadian federal legislative XML rights audit](dataset-canada-justice-laws-xml-rights-audit-2027-01-01.md).


### Supreme Court of Canada decisions and reasons (2027-01-01)
The Supreme Court's own Terms explicitly place decisions and reasons within the Reproduction of Federal Law Order, permitting reproduction subject to accuracy and non-official-representation conditions. This is a **CONDITIONAL** high-priority judicial-text candidate; ML workflow scope, version lineage and an authorised acquisition route still require review. Exclude headnotes, paragraph numbers, editorial citation lists, Cases in Brief, bulletins, news releases, third-party material and court-record documents outside the reasons. The Court's own S.C.R. version is official; interim digital versions may contain errors. The Refugee Law Lab repackaged bulk dataset is CC BY-NC 4.0 and excluded from commercial-capable training.

Full audit: [Supreme Court of Canada judgments and reasons rights audit](dataset-canada-supreme-court-judgments-rights-audit-2027-01-01.md).


### U.S. Congressional Record (2027-01-01)
GovInfo's Congressional Record help page expressly permits republication except for copyrighted articles. The daily Record is a **CONDITIONAL** specialist candidate, not general conversational data. It contains spoken proceedings mixed with member insertions/appended words, a separate Extension of Remarks section, Daily Digest summaries and House lobbyist lists. Exclude copyrighted articles, third-party content, Extension of Remarks and ambiguous inserted material by default. The collection is ASCII/PDF, 1994–present on GovInfo; its public bulk XML list does not include CREC. A GovInfo API key is required for API access; none requested. ML-training/downstream-weight and UK/international territorial scope require legal review.

Full audit: [U.S. Congressional Record rights and corpus-scope audit](dataset-us-congressional-record-rights-audit-2027-01-01.md).


### U.S. Congressional Research Service Reports (2027-01-01)
CRS Reports are a **CONDITIONAL — high-priority long-form research candidate**. 2 U.S.C. §166a requires a public report collection and comprehensive, structured, downloadable index (including bulk download), and prescribes a notice stating that CRS Reports are not copyright-protected in the United States and may be reproduced/distributed in full without CRS permission. The notice expressly excludes third-party images/material from automatic clearance. The broader Congress.gov CRS Products collection also includes testimony, infographics and other products; this audit covers CRS Reports only. API endpoints exist for report discovery but require an api.data.gov key. ML-training, model-distribution and UK/international rights scope require legal review.

Full audit: [Congressional Research Service reports rights and provenance audit](dataset-us-crs-reports-rights-audit-2027-01-01.md).


### U.S. Supreme Court — United States Reports (2027-01-01)
Official Supreme Court opinions are a **CONDITIONAL — high-priority legal-text candidate**, but the entire United States Reports volume is not a homogeneous rights-cleared corpus. Separate opinion text from Reporter-prepared syllabi, headnotes, indices, memorials and editorial matter; exclude other-court opinions in volumes 2–4. Preserve slip, preliminary-print and bound versions separately. GovInfo's coverage descriptions conflict: its help page says volumes 2–586 (through 2018), while GPO's 2025 historic-release article describes GovInfo volumes 2–501 and directs volume 502 onward to the Court site. Reconcile exact inventory before acquisition. The FLITE 1937–1975 bulk text is explicitly non-official and not guaranteed complete/authentic. U.S. copyright status does not resolve UK/international treatment or ML model distribution.

Full audit: [U.S. Supreme Court United States Reports rights and provenance audit](dataset-us-supreme-court-reports-rights-audit-2027-01-01.md).


### U.S. Government Accountability Office (GAO) reports (2027-01-01)
GAO-authored, publicly released, unclassified report text is a **CONDITIONAL — high-priority long-form research candidate**. GAO expressly says its products are not protected by U.S. copyright and may be copied/distributed in full without GAO permission, but embedded third-party material and identifiable-person imagery are not cleared. UK/international rights and ML-training/downstream-weight scope remain unresolved. Separate reports from testimony, correspondence, Comptroller General decisions and other GAO products. GAO provides accessible HTML and PDF at report level, an RSS discovery feed, and a GovInfo historical archive (FY1995–September 2008, with incomplete FY1993–94 coverage); no current comprehensive bulk full-text route or complete inventory was established. No reports or feeds accessed/downloaded. Full audit: [GAO reports rights, provenance and corpus-suitability audit](dataset-us-gao-reports-rights-audit-2027-01-01.md).


### UK National Audit Office (NAO) publications (2027-01-01)
NAO publications are a **HOLD — no corpus approved** because NAO's copyright statement restricts NAO-owned material to specified non-commercial uses and requires express permission for other/commercial use. The estate is mixed-rights: individual publications explicitly marked Crown copyright/OGL v3.0 may be **CONDITIONAL item-level candidates**, but only for licensed portions. Exclude third-party and personal data; preserve exact per-publication notices. A 2026 NAO report example carries NAO copyright, while a 2021 Main Supply Estimate example carries Crown copyright/OGL. The review found no comprehensive bulk full-text route or complete machine-readable inventory. Full audit: [UK National Audit Office publications rights and provenance audit](dataset-uk-national-audit-office-rights-audit-2027-01-01.md).


### UK Climate Change Committee (CCC) publications (2027-01-01)
CCC website material is **CONDITIONAL — high-priority UK climate-policy and technical explanatory-text candidate** under the site's explicit OGL v3.0 default, unless otherwise stated. The site excludes logos and photography; all photography/images are reserved, and third-party material requires separate permission. Limit any future corpus to verified CCC-authored text; screen commissioned supporting research, charts/data, external datasets and personal data separately. The catalogue contains recurring statutory progress reports, carbon-budget advice, adaptation reports and monitoring frameworks, but no comprehensive bulk full-text export or complete machine-readable inventory was established. The HTML version of some reports omits footnotes, so PDF/HTML are linked renditions, not duplicate examples. Full audit: [UK Climate Change Committee publications rights and provenance audit](dataset-uk-climate-change-committee-rights-audit-2027-01-01.md).


### UK Office for Budget Responsibility (OBR) publications (2027-01-01)
OBR website information is **CONDITIONAL — high-priority UK macroeconomic and public-finance text candidate** under its express OGL statement (excluding logos), with recent report PDFs independently carrying Crown copyright/OGL v3.0 notices. Screen third-party material and item-level exceptions; preserve attribution and exact licence evidence. Separate narrative reports from forecast spreadsheets, chart data and historical datasets. Forecast vintages must remain distinct, with data cut-offs and outturn/estimate/forecast status preserved. The reviewed pages provide extensive individual reports and structured downloads but no complete bulk narrative export or full machine-readable inventory. Full audit: [UK OBR publications rights and provenance audit](dataset-uk-office-for-budget-responsibility-rights-audit-2027-01-01.md).



### UK Health and Safety Executive (HSE) publications and research text (2027-01-01)
HSE-authored Crown material is a **CONDITIONAL — high-priority UK technical/explanatory-text candidate** where the exact website page or publication is covered by OGL. HSE says most HSE-authored publications are Crown copyright/OGL; HSE Research Reports and Insight Research are open access, and HSE-led peer-reviewed papers are CC BY where the publisher offers that route. HSE Books' majority-product OGL statement has explicit exceptions: the Law Poster suite and Accident Book are not licensed for third-party reuse; some multimedia is third-party/consortium-owned. Exclude logos, third-party images/illustrations/media and uncleared contributions. Publication-level rights, ML training/weights scope, versioning and bulk inventory remain to be reviewed.

Full audit: [HSE publications and research text rights audit](dataset-uk-health-safety-executive-rights-audit-2027-01-01.md).


### UK Food Standards Agency (FSA) publications, research and data (2027-01-01)
FSA-authored/Crown-owned explanatory text and individual reports with a verified OGL notice are **CONDITIONAL — high-priority UK public-sector research-text candidates**. food.gov.uk states Crown copyright unless otherwise indicated; FSA publication examples carry OGL v3.0 notices, with third-party material excluded. The Research and Evidence platform is a hosting/publication channel, not a blanket licence: a Fera-owned report hosted there explicitly restricts reproduction. Keep structured Data Catalog records separate from prose; dataset-specific OGL labels do not clear linked content, personal/operational records, logos or imagery. No complete bulk full-text inventory was established.

Full audit: [FSA publications, research and data rights audit](dataset-uk-food-standards-agency-rights-audit-2027-01-01.md).


### UK Department for Transport (DfT) research, publications and transport text (2027-01-01)
DfT-owned/Crown explanatory and research text is **CONDITIONAL** under the department's express OGL reuse statement, subject to exact item-level ownership and third-party checks. DfT publishes research and analysis reports but commissions external organisations and distinguishes research by its agencies. Funding/hosting does not itself establish Crown ownership. Keep STATS19 and other transport datasets separate from narrative; only the explicitly released open subset may be considered in a distinct structured-data track. No complete machine-readable narrative inventory or bulk full-text export was established.

Full audit: [DfT research, publications and transport text rights audit](dataset-uk-department-for-transport-rights-audit-2027-01-01.md).


### UK devolved executive publications and open data (2027-01-01)
Scottish Government and Welsh Government policy/publication text, Northern Ireland Office material, and exact Northern Ireland Executive departmental material are **CONDITIONAL** where the relevant authority's own OGL notice applies. These are separate administrations and must not be collapsed into a generic UK-government licence assumption. Scottish Government Crown text is OGL subject to accuracy/attribution and graphic-asset exceptions; Welsh Government states OGL v3.0 by default except where stated; NIO and NI Executive notices distinguish Crown-owned from third-party material. Hwb is mixed-rights and remains on hold pending item-level review. OpenDataNI and Data about Scotland are structured-data portals, not prose licences; each dataset needs its own licence and privacy review.

Full audit: [UK devolved executive publications and open-data rights audit](dataset-uk-devolved-executive-publications-rights-audit-2027-01-01.md).


## 2027-01-01 Environment Agency publications, research and environmental information rights audit

**CONDITIONAL** for individually verified Environment Agency-authored/Crown-owned narrative items carrying an applicable OGL notice. The publication scheme is a discovery/access description, not a blanket licence for every linked report or record. The Defra Data Services Platform has an OGL default for site content/data unless stated otherwise, but each dataset's metadata and supporting information control; platform ownership/management, third-party components, separate service terms and dynamic updates matter. Keep structured environmental datasets separate from prose. Public Registers Online explicitly distinguishes OGL registers from Conditional Licence registers, some with internal/personal, one-year or contract-only limits. OGL excludes personal data, and statutory publication does not grant downstream corpus permission. OS-backed maps, Natural England/UKCEH/consultant content, logos, imagery and commissioned research require component-level rights checks. No complete bulk narrative inventory or corpus count was established.

Full audit: [Environment Agency publications, research and environmental information rights audit](dataset-uk-environment-agency-rights-audit-2027-01-01.md).


## 2027-01-01 Natural England publications and evidence-catalogue rights audit

**CONDITIONAL — high-priority environmental-science and policy-text candidate** for exact Natural England publications carrying an applicable OGL v3.0 notice and with third-party components excluded. The Access to Evidence catalogue includes studies commissioned by Natural England and founding organisations; catalogue presence/commissioning does not prove Natural England owns every contribution. Example publications expressly state OGL v3.0 for publication text while reserving Natural England photographs for non-commercial use. Maps/geographic data are separate: OGL applies where possible, while third-party constraints can result in a Non-Commercial Government Licence or bespoke terms. The image library is non-commercial only. No complete bulk full-text export or corpus count was established.

Full audit: [Natural England publications and evidence-catalogue rights audit](dataset-uk-natural-england-publications-rights-audit-2027-01-01.md).


## 2027-01-01 Forest Research and Forestry Commission publication rights audit

**CONDITIONAL — high-priority UK forestry, ecology and environmental-science narrative candidate**, limited to individually verified Forest Research/Forestry Commission publications covered by an applicable OGL notice. Forest Research says “most” publications may be reused under OGL, excluding logos; third-party copyright (including trade-journal material) is not covered. Its Crown Copyright page separately excludes images/logos and requires a specific Forestry Commission attribution. The catalogue mixes reports, guidance, archive items, journal articles and partner-funded research, so each item and component needs a rights-chain check. Forestry Commission spatial/statistical data are separate structured-data candidates; data.gov.uk records can show conflicting summary and detailed licence labels, requiring item-level verification. No complete bulk full-text inventory or corpus count was established.

Full audit: [Forest Research and Forestry Commission publication rights audit](dataset-uk-forest-research-forestry-commission-rights-audit-2027-01-01.md).


## 2027-01-01 Met Office publications, data and archive rights audit

**HOLD by default; CONDITIONAL only for exact Met Office-originated content expressly covered by its OGL v3.0 grant.** Website terms provide a worldwide, royalty-free, perpetual, non-exclusive OGL licence for licensed content, but exclude underlying web services, different-licence content (Registered Content/Datapoint Reserved), paid products, third-party material and other identified rights. The terms also prohibit automated copying except through provided or expressly authorised APIs. Data has three categories—Open, Managed and Internal—with different licensing; Managed may be free or charged and may use research, standard or bespoke licences. Library/Archive OGL Crown material has specified attribution, but other-publication content is limited to private study/non-commercial research; the digital archive guide says content is for private use. Do not treat the website, data services or archive as a single corpus.

Full audit: [Met Office publications, data and archive rights audit](dataset-uk-met-office-publications-data-archive-rights-audit-2027-01-01.md).


## 2027-01-01 Marine Management Organisation evidence publication rights audit

**CONDITIONAL — high-priority UK marine-policy, fisheries and environmental-science text candidate**, restricted to individually verified MMO publications with an explicit OGL notice. Multiple MMO reports across 2014–2025 carry publication-level OGL grants excluding logos and identified third-party material. The evidence programme includes MMO-led and partnership work; the current register was updated 27 November 2026, while a separate data.gov.uk Evidence Project Register is stale (last updated 21 April 2016). Partnership reports hosted elsewhere require their own publisher/copyright review. The Master Data Register contains information from public and commercial sources and is described as an internal management tool. Keep structured marine/fisheries/geospatial records separate and screen privacy, commercial and operational sensitivity. No complete bulk full-text export or corpus count was established.

Full audit: [MMO evidence publications and data rights audit](dataset-uk-marine-management-organisation-evidence-rights-audit-2027-01-01.md).


## 2027-01-01 Cefas publications and marine-science data rights audit

**CONDITIONAL — high-priority UK marine/freshwater science source, with separate publication and structured-data tracks.** Cefas Data Hub/Portal records are OGL v3.0 by default unless metadata says otherwise; the licence allows commercial reuse with a detailed attribution, but excludes personal data, unauthorised third-party rights and other IP. The October 2026 science data policy says OGL by default after auditable exception review, and requires provenance, quality and sensitive-data controls. Publications are mixed: recent examples carry OGL v3.0, while 2013/2018 reports explicitly limit reuse to non-commercial research/private study/internal circulation. Journal and collaborative outputs need publisher/partner rights checks. WaveNet has three classes: OGL, non-commercial-only and visualisation-only; only exact OGL-class records can be considered. No complete rights-tagged text inventory or corpus count was established.

Full audit: [Cefas publications and marine-science data rights audit](dataset-uk-cefas-publications-and-data-rights-audit-2027-01-01.md).


## 2027-01-01 British Geological Survey publications and geoscience data rights audit

**HOLD by default; CONDITIONAL only for exact OpenGeoscience records expressly licensed under OGL.** BGS is part of UKRI and states its copyright vests in UKRI. General BGS publications, reports, figures, maps, photographs and scans are permitted for non-commercial private study/research/education; commercial use requires prior written permission. OpenGeoscience has four distinct licence routes: OGL, BGS Open Licence, BGS Non-Commercial Use Licence and BGS Viewer Licence; the exact product-page licence controls. The BGS Non-Commercial Use Licence allows AI/ML analysis for the user's interpretation only but prohibits third-party-accessible models/training without separate permission. Ordinary BGS digital data licences expressly do not authorise AI/ML use, including reference training, unless the agreement says so or separate written authorisation is given. OGL OpenGeoscience records are conditional candidates; BGS Open Licence details remain unverified. APIs are not intended for whole-dataset bulk downloads. No complete rights-tagged publication inventory or corpus count was established.

Full audit: [BGS publications and geoscience data rights audit](dataset-uk-british-geological-survey-rights-audit-2027-01-01.md).


## 2027-01-01 UK Centre for Ecology & Hydrology publications and data rights audit

**CONDITIONAL — high-priority UK ecology, hydrology, climate and environmental-science source, split between EIDC datasets and publications.** EIDC records may carry OGL v3 or CC BY 4.0, but the exact record, depositor authority, copyright notice, attribution and third-party terms control. The standard click-through licence is restrictive: personal/internal use, no sublicensing or data distribution, and no financial gain from derived products absent a reseller agreement. UKCEH information products have product-specific commercial licensing. NORA full-text availability does not itself grant a permissive licence; check each article/version. The archive includes predecessor-body and confidential/contract reports, some requiring written approval. No complete rights-tagged text inventory or corpus count was established.

Full audit: [UKCEH publications and environmental data rights audit](dataset-uk-ukceh-publications-and-data-rights-audit-2027-01-01.md).


## 2027-01-01 Joint Nature Conservation Committee publications and biodiversity data rights audit

**CONDITIONAL — high-priority UK biodiversity and nature-conservation source, with separate narrative and structured-data tracks.** JNCC's 2018 Open Data Policy is a staff policy, not a licence for any specific dataset; it expressly says item-level reuse terms must be checked. JNCC is not a Crown body and is covered by normal copyright. Exact JNCC data records with explicit OGL v3.0 or compatible open licences are conditional, subject to provenance, depositor authority, third-party terms and attribution. JNCC Report 764 (2024) and the 2022–23 Annual Report carry OGL v3.0 except where otherwise stated; third-party images/components need separate clearance. Material ecological risks include sensitive species/habitat/geological locations, personal/volunteer data and confidential partner information. The 2019 page's 1,300+ dataset count is historical, not a current inventory.

Full audit: [JNCC publications and biodiversity data rights audit](dataset-uk-joint-nature-conservation-committee-rights-audit-2027-01-01.md).


## 2027-01-01 Natural Resources Wales publications and environmental data rights audit

**CONDITIONAL — high-priority Welsh environmental, ecological, hydrological and regulatory source.** NRW-authored webpages/documents and DataMapWales records explicitly marked open/OGL are conditional candidates. NRW distinguishes open data from sensitive data under a conditional licence; records marked third party are generally held for NRW internal reuse and cannot normally be relicensed externally. NRW's own public-task statement excludes personal data, third-party-owned material, FOI/EIR-exempt information and certain commercial activities (land lease, timber sales, laboratory services). NBN Atlas Wales contains ecology data from multiple providers and requires record-level rights and ecological-sensitivity checks. Third-party material and logos are excluded from the NRW OGL grant.

Full audit: [Natural Resources Wales publications and environmental data rights audit](dataset-uk-natural-resources-wales-publications-data-rights-audit-2027-01-01.md).


## 2027-01-01 Scotland NatureScot publications and environmental data rights audit

**HOLD by default for general website text/publications because official copyright pages conflict; CONDITIONAL only for exact records with clear current item-level open licences.** NatureScot's newer copyright page (10 April 2025) limits website information to internal organisational/personal use and prohibits commercial use; a separate older page (31 January 2023) says most content is OGL. The information-reuse page (28 September 2026) says Natural Spaces spatial data and research reports are freely usable but does not resolve the licence conflict. Exact record metadata/licence is essential. The Species at Risk database expressly disallows for-profit commercial/revenue use and is excluded. Sensitive species locations are deliberately generalised in public views; do not reconstruct precise locations. Third-party OS, aerial imagery and Oceanwise components require separate rights.

Full audit: [NatureScot publications and environmental data rights audit](dataset-scotland-naturescot-publications-data-rights-audit-2027-01-01.md).


## 2027-01-01 Scotland SEPA publications and environmental data rights audit

**CONDITIONAL — exact SEPA products explicitly released under OGL v3.0; HOLD by default for other data and narrative publications.** SEPA's general Data Reuse Statement v3.1 (2016) is restrictive: non-commercial use only for SEPA-owned data, no third-party rights and no public redistribution. Later explicit OGL products are separate: authorisation public-register records, hydrometric time-series API data, selected Open Data Hub datasets and downloadable flood-map products. Flood-map OGL does not cover the licensed underlying models/inputs, and viewer copying has separate restrictions. SEPA says check licence and attribution for each data type; no blanket corpus licence.

Full audit: [SEPA publications and environmental data rights audit](dataset-scotland-sepa-publications-environmental-data-rights-audit-2027-01-01.md).


## 2027-01-01 Scotland Marine Directorate data and publications rights audit

**CONDITIONAL — exact Marine Directorate datasets/publications with item-level OGL or another compatible commercial-capable licence.** Marine Directorate is part of the Scottish Government; Crown copyright material is generally OGL except logos and third-party content. Its DOI-enabled data portal publishes standardised metadata and machine-readable resources, but historical portal material says OGL only “where possible”, so each record's licence controls. Salmon and sea-trout fishery statistics 2023–2025 provide published OGL datasets; selected Scottish Marine and Freshwater Science reports and the 2024–25 science/data annual report carry OGL notices. NMPi map layers need per-layer source/licence checks. FOI/EIR releases may carry non-commercial-only notices; commercial/proprietary source layers and underlying data are not automatically cleared.

Full audit: [Marine Directorate data and publications rights audit](dataset-scotland-marine-directorate-data-publications-rights-audit-2027-01-01.md).


## 2027-01-01 British Oceanographic Data Centre marine data rights audit

**CONDITIONAL — exact BODC records explicitly marked Open Data under OGL; hold or exclude restricted and mixed-rights holdings.** BODC's deposit conditions require depositor ownership/authority and grant BODC a non-exclusive, perpetual dissemination licence that may include commercial use; Open Data are published with an appropriate OGL statement. This does not mean all legacy holdings are open. Other BODC licences may limit use to academic research, require commercial permission/fees, prohibit third-party redistribution or internet use, or impose royalties. Audiovisual data are academic-only under fair dealing unless an express rights waiver applies. Preserve DOI, originator, funder, licence and processing provenance.

Full audit: [BODC marine data rights audit](dataset-uk-british-oceanographic-data-centre-rights-audit-2027-01-01.md).


## 2027-01-01 NERC Environmental Data Service and environmental data rights audit

**CONDITIONAL — high-priority umbrella discovery source; exact dataset Use Constraints control.** NERC EDS spans five specialist centres across marine, atmosphere/Earth observation, geoscience, polar, and terrestrial/freshwater data. EDS reuse FAQs state OGL v3.0 as the NERC dataset default, allowing commercial reuse with attribution, unless a different licence is specified in the record's Use Constraints. The NERC policy requires open availability within two years for NERC-funded data, but third-party rights, EIR exceptions, embargoes and special access conditions remain. NERC information products (e.g. tidal predictions and land-cover maps) are distinct from raw environmental data and may carry charges/restrictive terms. UKRI's new Research Data Policy was published in October 2026 but applies only to in-scope funding opportunities launched on/after 1 April 2027.

Full audit: [NERC EDS environmental data rights audit](dataset-uk-nerc-environmental-data-service-rights-audit-2027-01-01.md).


## 2027-01-01 CEDA archive data rights audit

**CONDITIONAL — exact CEDA catalogue records with commercial-capable OGL/compatible licences; access class and reuse licence must be tracked separately.** CEDA says every dataset has its own licence. Access types include unrestricted, registered, embargoed, authorised-only, request-only and unavailable; these are not the same as reuse rights. OGL records may be commercially reusable, but CEDA also uses CUGL (no onward sharing), non-commercial licences and bespoke provider licences. Met Office/ECMWF and other third-party data may remain restricted. Depositor retains ownership; NERC makes data available under appropriate conditions. Catalogue metadata/DOIs are reusable discovery information, not a licence to underlying files.

Full audit: [CEDA archive data rights audit](dataset-uk-centre-environmental-data-analysis-rights-audit-2027-01-01.md).


## 2027-01-01 National Biodiversity Network Atlas rights audit

**CONDITIONAL — exact occurrence datasets with CC0, CC BY or OGL only; exclude CC BY-NC; hold species lists and unclear/mixed rights.** NBN Atlas is an aggregation platform whose Data Partners retain ownership/control. A page may combine multiple datasets under different licences. The licence must be checked per dataset/record, with provider attribution and Data Partner Terms retained. Sensitive-species records are generalised publicly; enhanced-resolution data are subject to a Restricted Re-use Licence tied to demonstrable environmental benefit and are excluded from this project. Species lists may have no associated licence and remain on hold.

Full audit: [NBN Atlas biodiversity data rights audit](dataset-uk-national-biodiversity-network-atlas-rights-audit-2027-01-01.md).


## 2027-01-01 Global Biodiversity Information Facility rights audit

**CONDITIONAL — exact GBIF publisher datasets under CC0 or CC BY; exclude CC BY-NC.** GBIF is a biodiversity data network, not the owner/custodian of its mediated data. The Data User Agreement (updated 15 September 2026) requires retaining ownership identifiers with every record shared onward, citing publishers and complying with each publisher's licence. Multi-dataset downloads must be decomposed into publisher/dataset rights units. Images may not share the occurrence-data licence. Sensitive/withheld locations must not be reconstructed.

Full audit: [GBIF biodiversity data rights audit](dataset-global-biodiversity-information-facility-rights-audit-2027-01-01.md).


## 2027-01-01 Phase 3 readiness and priority crosswalk

Added [Phase 3 readiness and candidate-priority crosswalk](phase-3-readiness-and-priority-crosswalk-2027-01-01.md) to reconcile the Tatoeba bounded engineering-pilot ranking with the EEBO-TCP long-form historical-English ranking. It records existing merged acquisition/token-audit tooling, the current zero-approved/zero-acquired/zero-processed state, and the evidence gates required to exit Phase 3. Neither priority track is approved for acquisition.


## 2027-01-02 Defra research publications and evidence rights audit

**CONDITIONAL — exact Defra-group-funded research outputs with verified OGL v3.0 or CC BY, plus individually verified Crown/OGL GOV.UK material.** Defra's 2024 open-access policy covers peer-reviewed articles, conference papers and final R&D reports funded by Defra group. OGL is the default for Civil Service authors; CC BY is the default for non-Civil-Service Defra-group authors. CC BY-ND may be permitted exceptionally; policy exemptions also exist for commercial, IP, confidentiality, security, legal and ethical reasons. The policy expressly excludes datasets, books/chapters, images, audio/video, websites and software from its own scope. Funding, repository presence or open access alone is not sufficient; verify the exact file/version, licence, third-party components, privacy and rights chain. The Defra publication-URN catalogue is OGL metadata only, with a 2018 revision date; it is not a current full-text inventory. Request-log data are not proposed dialogue-training material.

Full audit: [Defra research publications and evidence rights audit](dataset-uk-defra-research-publications-rights-audit-2027-01-02.md).


## 2027-01-02 UK Health Security Agency scientific publications and open health information rights audit

**CONDITIONAL — exact UKHSA-authored/Crown-owned GOV.UK scientific publications and explicitly published aggregate health information carrying applicable OGL v3.0 terms.** UKHSA's copyright guidance says Crown-body material and GOV.UK material are generally OGL unless otherwise stated, but journal authorship/affiliation does not prove Crown ownership or publisher rights. NHS Licence Plus is limited copying for specified purposes and expressly grants no rights associated with generative-AI/LLM training; subscription/library copies are excluded absent a separate explicit grant. UKHSA distinguishes anonymous public aggregate products from protected personal/special-category or re-identification-risk data. Protected/patient-level/clinical records and data-sharing-agreement routes are excluded. Third-party media, publisher material and mixed-rights components require separate clearance.

Full audit: [UKHSA scientific publications and open health information rights audit](dataset-uk-health-security-agency-rights-audit-2027-01-02.md).


## 2027-01-02 UK Health and Safety Executive research publications rights audit

**CONDITIONAL — exact Crown-owned HSE website and research-report content with the HSE OGL notice, plus exact CC BY open-access papers.** HSE's copyright page states Crown-owned website/print information is OGL v3.0 unless otherwise indicated. HSE's research FAQs describe open access for HSE-led peer-reviewed papers where publisher options permit, with CC BY for open-access articles; Research Reports and Insight Research are open access. The report series page provides year-based discovery and an archive for reports older than six years, but does not establish a complete bulk manifest. Contractor/joint-funded/publisher versions need item-level rights-chain checks. Exclude the specified poster suite, Accident Book, HSE logo and third-party images/multimedia.

Full audit: [HSE research publications rights audit](dataset-uk-health-safety-executive-rights-audit-2027-01-02.md).


## 2027-01-02 Natural England research publications and evidence rights audit

**CONDITIONAL — exact Natural England-authored Access to Evidence report text carrying the individual OGL notice, with per-report checks for third-party content and exceptions.** The catalogue copyright page says site information is OGL unless otherwise stated, but Natural England photographs are under Non-Commercial Government Licence v2.0 and participant quotations are not covered by OGL. Images, data and maps have report-specific licence statements. A reviewed NEER012 report explicitly carries OGL v3.0 but also says “Natural England and other parties” and identifies external university authors, illustrating the need to retain credits and screen embedded content. Natural England's geospatial guidance separately says OGL applies where possible; third-party data may be Non-Commercial Government Licence or bespoke, so a report's OGL does not clear underlying maps/data. Free publication access is not itself a licence.

Full audit: [Natural England research publications and evidence rights audit](dataset-uk-natural-england-research-publications-rights-audit-2027-01-02.md).


## 2027-01-02 Environment Agency research publications and environmental data rights audit

**CONDITIONAL — exact Environment Agency research reports and GOV.UK text with item-specific OGL v3.0 notices.** A reviewed EA annual report explicitly carries OGL v3.0 with third-party exceptions, while an EA climate-adaptation report says all rights reserved and requires prior permission; the agency name or research collection does not determine rights. The Defra Data Services Platform's December 2026 FAQ distinguishes OGL datasets from Environment Agency Conditional Licence datasets. Conditional Licence records may have a one-year permitted-use period and personal/confidential-data conditions; their suitability for persistent training-corpus storage and derived artefact retention remains unresolved and is HOLD pending legal review. Dataset metadata and full conditions control.

Full audit: [Environment Agency research and data rights audit](dataset-uk-environment-agency-research-and-data-rights-audit-2027-01-02.md).


## 2027-01-02 Met Office research publications, library/archive content and data rights audit

**CONDITIONAL — exact Met Office-originated website and Library & Archive content within its OGL v3.0 grant, with item-level exclusions and provenance checks.** The website terms grant a worldwide, royalty-free, perpetual OGL v3.0 licence for Licensed Content, but exclude third-party material, separately licensed/registered/paid content and underlying web services. They also prohibit robots, spiders and page-scraping except via APIs the Met Office provides or expressly authorises. Library & Archive Met Office information is OGL; other publications are limited to private study/non-commercial research copying and are not corpus licences. The Open Data Policy separates Open/OGL from Managed and Internal data; Managed data may have research-only, private-use, bespoke or chargeable conditions. Exact record category and licence control.

Full audit: [Met Office research publications and data rights audit](dataset-uk-met-office-research-publications-and-data-rights-audit-2027-01-02.md).


## 2027-01-02 British Geological Survey publications, OpenGeoscience and AI/data rights audit

**CONDITIONAL — exact OpenGeoscience items whose individual product terms explicitly grant OGL v3.0.** OpenGeoscience includes several licence families, including BGS Open Licence, Non-Commercial Use Licence and Viewer Licence; each product's own terms control. BGS Non-Commercial Use Licence permits only limited non-commercial AI/ML analysis for the licensee's interpretation and prohibits training models accessible to third parties without separate permission. BGS digital data licences and Data Exploration Licence expressly prohibit AI/ML use, including reference training, unless separately authorised in writing. The BGS Reports Collection has no licence specified and requires prior permission. BGS OpenGeoscience API exposes a selection of OGL data but is not intended for bulk download.

Full audit: [BGS publications and AI/data licensing audit](dataset-uk-british-geological-survey-rights-and-ai-licensing-audit-2027-01-02.md).


## 2027-01-02 NERC Open Research Archive (NORA) publications and reuse rights audit

**CONDITIONAL — exact full-text items individually carrying CC BY, OGL v3.0 or another verified commercial-capable licence.** NORA metadata is non-commercial reuse by default; commercial metadata reuse requires formal permission from NORA Editors. Repository-default full-text use is limited to personal research/study, education or not-for-profit purposes and is not a general bulk training licence; robot harvesting is prohibited except transient indexing/citation analysis. Item-specific rights vary: a NORA Scottish Government report is OGL v3.0, while a UKCEH postprint is CC BY-NC-ND and another is non-commercial-only. UKRI OA policy applies only to defined funded outputs and does not license embedded third-party material or linked research datasets.

Full audit: [NORA publication reuse rights audit](dataset-nerc-open-research-archive-rights-audit-2027-01-02.md).

## 2027-01-02 CERN Open Data Portal rights and corpus-suitability audit

**CONDITIONAL — exact portal metadata and dataset records within CERN's CC0 statement may proceed to candidate-level verification only.** CERN's Terms of Use state that all portal metadata and datasets are CC0; other portal content follows its own page-level licence, with software commonly GPL. ATLAS and CMS pages separately confirm CC0 for their open-data releases and request DOI citation. The portal focuses on LHC event data levels 2–3, with some level 4 samples; much of this is structured physics data rather than prose. The strongest text-corpus opportunity is separately licensed educational documentation, guides and exercises, but these are not automatically CC0 because they are “other content”. Experiment-level policies, embargoes, exact record/release, and citation provenance remain relevant. No blanket automated-access prohibition was found in the reviewed terms; bulk downloading portal email addresses is prohibited. No dataset, software or educational material was searched or downloaded.

Full audit: [CERN Open Data Portal rights and corpus-suitability audit](dataset-cern-open-data-portal-rights-and-corpus-suitability-audit-2027-01-02.md).

## 2027-01-02 HEPData rights and structured-data suitability audit

**CONDITIONAL — exact HEPData tables whose current licence metadata confirms CC0 may proceed to candidate-level verification.** Official HEPData library documentation states that CC0 is the default for uploaded data but allows a different licence per table; additional attached resources can carry their own licence and external links are separate. Publication metadata, including abstracts, is sourced from INSPIRE and must not be treated as a licence for the linked article or supplementary material. HEPData data are mostly structured YAML/JSON numerical tables with variable names, units, qualifiers and uncertainties, offering limited direct general-prose value but possible future structured-science/numerical-reasoning value. Table DOI/version and review status should be preserved. The live terms page could not be retrieved during this review, so current terms and record-level overrides remain mandatory verification gates. No search or data retrieval occurred.

Full audit: [HEPData rights and structured-data suitability audit](dataset-hepdata-rights-and-structured-data-suitability-audit-2027-01-02.md).

## 2027-01-02 Zenodo rights and research-corpus suitability audit

**CONDITIONAL discovery source; no repository-wide corpus approval.** Zenodo metadata is CC0 except email addresses; record files have their own licences, with CC BY 4.0 as the default and custom/alternate and mixed-file licences supported. Public metadata does not imply open file access: records may be closed, restricted or embargoed. Zenodo's Terms of Use impose a non-military-purpose restriction. Depositors retain ownership and are responsible for rights/privacy; content is supplied as-is. Published file versions have separate DOIs; metadata can change and withdrawals may leave tombstones. Monthly metadata dumps and OAI-PMH support metadata discovery, not blanket full-text licensing. Zenodo's AI Usage Notice describes internal AI practices only and is not an external reuse licence.

Full audit: [Zenodo rights and research-corpus suitability audit](dataset-zenodo-rights-and-research-corpus-suitability-audit-2027-01-02.md).

## 2027-01-02 UK Data Service rights and research-corpus suitability audit

**CONDITIONAL discovery source, low-priority for general text pretraining.** UK Data Service website content is normally restricted to personal research/education; other use including commercial reuse or redistribution requires permission. Some guidance/training materials are CC BY-NC-SA 4.0 and therefore excluded under current commercial-training policy. Catalogue metadata has shared copyright with original rights holders, not a blanket CC0 grant. Data collections have three access tiers: Open (exact OGL/CC licence and exceptions must be checked), Safeguarded (EUL and possible depositor permission/special conditions), and Controlled (secure environment and accreditation). Commercial use is separately classified and fee/permission based; it is not automatic AI-training permission. The Service does not own the collections. Exclude safeguarded, special-licence, secure/controlled and sensitive/respondent-level data from this corpus. Exact open-collection narrative material may proceed only to item-level rights/privacy review.

Full audit: [UK Data Service rights and research-corpus suitability audit](dataset-uk-data-service-rights-and-research-corpus-suitability-audit-2027-01-02.md).

## 2027-01-02 Open Research Europe rights and corpus-suitability audit

**HIGH-PRIORITY CONDITIONAL scholarly-text candidate at exact article-version level.** ORE articles carry a CC BY licence, with the exact version displayed below each abstract; published peer-review reports are also CC BY. ORE requires third-party permissions for reused figures/tables/extended quotations, so article-level CC BY does not automatically clear embedded content. Associated datasets are expected under CC BY/CC0 or equivalent where possible, but exceptions apply and each dataset/software component requires independent rights checks. Platform Terms restrict use to lawful, non-military purposes and prohibit redistributing or building a database of content unless the applicable OA CC licence covers it or CERN authorises it. Articles are permanent and versioned, and may be published before peer review; preserve exact version and review status. Deduplicate preprints separately.

Full audit: [Open Research Europe rights and corpus-suitability audit](dataset-open-research-europe-rights-and-corpus-suitability-audit-2027-01-02.md).

## 2027-01-02 PubMed Central Open Access Subset rights and corpus-suitability audit

**HIGH-PRIORITY CONDITIONAL biomedical/scientific prose source.** PMC's OA Subset contains millions of full-text articles and preprints, but licences vary per article. PMC classifies CC0, CC BY, CC BY-SA and CC BY-ND as commercial-use licences, and CC BY-NC variants as non-commercial only. For this project, CC0/CC BY are the clearest candidates; hold SA/ND for licence compatibility review; exclude NC; hold custom, missing and untagged licences. Article-level terms govern, and third-party images/figures may have separate rights. The Author Manuscript Dataset's default text-mining/fair-use statement is not a general commercial training grant. Retractions/corrections must be tracked. Only PMC Cloud, OAI-PMH, E-Utilities and BioC are authorised automated retrieval routes; old FTP article files were removed in August 2026. Biomedical privacy review is required.

Full audit: [PMC OA Subset rights and corpus-suitability audit](dataset-pubmed-central-open-access-subset-rights-and-corpus-suitability-audit-2027-01-02.md).

## 2027-01-02 arXiv rights and research-corpus suitability audit

**HIGH-PRIORITY CONDITIONAL technical/scientific metadata; CONDITIONAL full text only for exact version-level CC0 or CC BY.** arXiv's default perpetual non-exclusive distribution licence grants arXiv rights to distribute but does not give third parties general reuse rights. The submitter chooses the licence; different versions can have different licences. arXiv metadata (including title, abstract, authors, identifiers and categories) is CC0. For full text, CC0/CC BY are clearest candidates; hold CC BY-SA pending compatibility review; exclude NC and default arXiv distribution-licence versions unless separately authorised. arXiv OAI-PMH exposes latest-version metadata and version history; the bulk-data guidance warns not to download the full corpus programmatically and S3 is requester-pays. Preserve version/licence, publisher/funder rights, third-party content and preprint status.

Full audit: [arXiv rights and research-corpus suitability audit](dataset-arxiv-rights-and-research-corpus-suitability-audit-2027-01-02.md).

## 2027-01-02 OpenStax rights and corpus-suitability audit

**EXCLUDE from model training and large-scale ingestion unless explicit written permission is obtained.** OpenStax textbooks are generally CC BY-NC-SA 4.0; the non-commercial and ShareAlike conditions do not meet the project's current commercial-training-compatible source policy. Crucially, OpenStax's AI-tools guidance explicitly distinguishes ordinary educational AI assistance from model training and says books may not be used to train LLMs or be ingested into generative-AI offerings without OpenStax permission. Per-book licence/AI notices and third-party art rights must also be checked. Educational value is high, but does not override the explicit training restriction.

Full audit: [OpenStax rights and corpus-suitability audit](dataset-openstax-rights-and-corpus-suitability-audit-2027-01-02.md).

## 2027-01-02 Open Textbook Library rights and corpus-suitability audit

**HIGH-PRIORITY CONDITIONAL discovery source.** The University of Minnesota Open Textbook Library is a referatory, not a single corpus licensor. Its inclusion criteria require openly licensed complete textbooks, portable formats, higher-education use/affiliation and original content. Exact book-level CC BY 4.0 titles are the clearest full-text candidates; hold CC BY-SA for compatibility review; exclude NC/ND; review GNU/bespoke/mixed licences individually. OTL catalogue metadata is CC0 and is a separate corpus from the book text. Third-party content and book-specific licences must be checked title by title.

Full audit: [Open Textbook Library rights and corpus-suitability audit](dataset-open-textbook-library-rights-and-corpus-suitability-audit-2027-01-02.md).

## 2027-01-02 BCcampus B.C. Open Collection rights and corpus-suitability audit

**HIGH-PRIORITY CONDITIONAL educational-text source.** BCcampus says most resources, including its published open textbooks, use CC BY 4.0, permitting commercial reuse subject to attribution; however, exact licence must be verified in each book's Metadata section. CC BY is the clearest candidate; hold CC BY-SA for compatibility review; exclude NC/ND; review public-domain and mixed licences individually. BCcampus's collection requires accessible, editable, copyright-compliant textbooks with structured learning features and independent copy-editing. Third-party images and media may have separate licences and must be checked item by item.

Full audit: [BCcampus B.C. Open Collection rights and corpus-suitability audit](dataset-bccampus-open-collection-rights-and-corpus-suitability-audit-2027-01-02.md).


## 2027-01-02 Saylor University / Saylor Academy rights and corpus-suitability audit

**CONDITIONAL — exact Saylor-original course-framework and instructional prose only where the individual item carries a compatible CC BY notice.** Saylor courses combine original material with third-party resources under varied licences; a course or backup is not a uniformly licensed corpus. The current Open Content page describes most Saylor-original content as CC BY 4.0, including course structure, framing notes and original learning resources other than final exams. Saylor's licensing page excludes final-exam question/answer banks from reuse. The official course-backups repository says its default CC BY licence applies to course frameworks/syllabi and original content, while curated third-party materials have varied licences. Older course/footer notices refer to CC BY 3.0, so exact item/version notice must be preserved rather than normalised. Third-party NC/ND, all-rights-reserved or unclear materials remain EXCLUDE/HOLD; whole-course backups remain HOLD; final exams/question banks are EXCLUDE. No course materials or backups were retrieved.

Full audit: [Saylor University / Saylor Academy rights and corpus-suitability audit](dataset-saylor-university-rights-and-corpus-suitability-audit-2027-01-02.md).


## 2027-01-02 Washington State Open Course Library rights and corpus-suitability audit

**CONDITIONAL — exact Open Course Library (OCL) course-framework and SBCTC/Washington State Colleges-authored material only where the specific notice and provenance establish a compatible CC BY grant.** OCL's homepage states a default CC BY 3.0 Unported licence unless otherwise specified. SBCTC describes 81 redesigned courses and a current policy covering SBCTC-created/funded digital content, but that newer site policy must not be substituted for older course-level notices. The official OCL project guide says development/maintenance ended in March 2013 and its sample resource clearinghouse distinguishes CC-SA items, permission-granted items and link-only/no-distribution resources. Whole-course packages therefore remain HOLD pending component-level rights manifests; third-party NC/ND or unclear components are EXCLUDE/HOLD. Assessments require separate rights and evaluation-leakage safeguards.

Full audit: [Open Course Library rights and corpus-suitability audit](dataset-open-course-library-rights-and-corpus-suitability-audit-2027-01-02.md).


## 2027-01-02 OER Commons rights and corpus-suitability audit

**HIGH-PRIORITY CONDITIONAL discovery index, not a blanket corpus licence.** OER Commons assigns resource-level usage-rights labels and requires exact item terms to be checked. CC0/public-domain and CC BY items are the clearest candidates; hold CC BY-SA/GFDL for compatibility review; exclude NC/ND; hold “Read the Fine Print”, custom educational permissions, untagged items and catalogue metadata without a separate rights basis. Its collection policy includes educational resources with explicit educational reuse permissions, but those permissions do not automatically establish commercial AI-training rights. Its 2026 AI-use guidance expects disclosure and meaningful human review of AI-created resources; that is provenance information, not a training licence. The collection is dynamic and resources may be deaccessioned.

Full audit: [OER Commons rights and corpus-suitability audit](dataset-oer-commons-rights-and-corpus-suitability-audit-2027-01-02.md).


## 2027-01-02 Internet Archive / Open Library rights and corpus-suitability audit

**HOLD as a general text-corpus source; CONDITIONAL only for individually identified public-domain or explicitly compatible openly licensed works whose rights and access conditions are independently verified.** Internet Archive expressly disclaims guarantees about copyright status and uploader-provided rights metadata; users must ensure lawful, non-infringing use. Many holdings are non-commercial only. Open Library lending is a time-limited reading service, not a corpus-reuse licence. Borrowed/controlled-lending books must not be treated as permission to copy, retain, redistribute or train. Catalogue metadata also needs a separate rights review. The current Internet Archive Terms page was reachable but not readable in this review, so it remains a follow-up verification item.

Full audit: [Internet Archive and Open Library rights and corpus-suitability audit](dataset-internet-archive-open-library-rights-and-corpus-suitability-audit-2027-01-02.md).


## 2027-01-02 ACL Anthology rights and corpus-suitability audit

**HIGH-PRIORITY CONDITIONAL candidate for exact ACL-authored / ACL-licensed papers published in or after 2016 under CC BY 4.0; EXCLUDE pre-2016 ACL materials under CC BY-NC-SA 3.0 for the project's commercial-training-compatible policy; HOLD non-ACL venue papers, third-party components, supplementary files and metadata until their exact rights basis is established.** The ACL Anthology FAQ says its ACL-material policy applies CC BY-NC-SA 3.0 before 2016 and CC BY 4.0 from 2016 onward, but explicitly excludes third-party materials. The Anthology hosts non-ACL venues as well, and its submitter guidance says proceedings may be ingested without copyright-transfer forms on file; hosting and publication year therefore do not prove a uniform licence. Bulk BibTeX/XML exports provide access formats, not a blanket metadata/abstract licence. The official FAQ/credits footer records the reviewed website build as 2027-01-02 00:10 UTC, commit `52b150c`; this pins the site build only, not the paper inventory or individual PDF versions.

Full audit: [ACL Anthology rights and corpus-suitability audit](dataset-acl-anthology-rights-and-corpus-suitability-audit-2027-01-02.md).


## 2027-01-02 CORE rights and corpus-suitability audit

**HIGH-PRIORITY CONDITIONAL discovery/metadata infrastructure; HOLD aggregated full text until the underlying work's exact licence, rights-holder authority and provider restrictions are verified.** CORE's 2023 dataset paper describes its data dumps as ODC-BY, but also states that CORE claims no rights in the aggregated content itself and that its rights relate to the sui generis database. The database licence does not grant copyright permission for the individual papers, theses, reports or abstracts. CORE's harvesting guidelines describe technical provider requirements, not a downstream licence. Current dataset documentation and API/service terms could not be inspected; historical descriptions must not be treated as current access entitlements.

Full audit: [CORE rights and corpus-suitability audit](dataset-core-rights-and-corpus-suitability-audit-2027-01-02.md).


## 2027-01-02 OpenStax rights and AI-training suitability audit

**EXCLUDE OpenStax textbook content from LLM training absent separate explicit permission from OpenStax.** Current OpenStax guidance identifies its books as CC BY-NC-SA 4.0, but more decisively says that OpenStax books may not be used to train LLMs or otherwise ingested into LLM/generative-AI offerings without OpenStax permission. The guidance distinguishes non-commercial educational AI assistance from model training. The general textbook licence is not sufficient for this project. Book-level licences and third-party components still require item-specific review; service branding and account-gated educator resources are outside the corpus.

Full audit: [OpenStax rights and AI-training suitability audit](dataset-openstax-rights-and-ai-training-suitability-audit-2027-01-02.md).


## 2027-01-02 W3C technical-report rights and corpus-suitability audit

**HIGH-PRIORITY CONDITIONAL discovery source for English technical standards prose; HOLD full-text training acquisition pending legal review.** The W3C Document License (2023, effective 1 January 2023) grants copying/distribution for any purpose with URL, copyright and status attribution, but grants no general right to create modifications or derivatives except narrow software-implementation/supporting-documentation cases. Clearly marked code components are separately under the W3C Software License; test suites and Community/Business Group drafts can have distinct terms. The licence does not expressly address TDM, LLM training, tokenisation or model weights, so the copy grant cannot be assumed to settle the no-derivatives issue.

Full audit: [W3C technical-report rights and corpus-suitability audit](dataset-w3c-technical-reports-rights-and-corpus-suitability-audit-2027-01-02.md).


## 2027-01-02 IETF RFC rights and corpus-suitability audit

**HIGH-PRIORITY CONDITIONAL discovery source for English networking/Internet-standards prose; HOLD full-text training pending per-RFC legal review.** TLP 5.0 allows full unmodified reproduction for any purpose and unmodified portions with attribution/notices, but does not grant general modification/derivative rights outside the standards process except translations and separately licensed Code Components. The current IPMC FAQ confirms that modified non-code extracts outside the standards process require author permission; Code Components are separately Revised BSD. It applies only to documents within its date/stream scope; earlier documents and alternate streams have separate rules. The IPMC's TLP 6.0 page still labels available materials as drafts and says the proposed 1 December 2026 cut-over was not officially set, even though that date has passed. The former Trust site identifies itself as historical after transferring assets/responsibilities to IPMC. Neither TLP 5.0 nor the reviewed FAQ expressly resolves TDM, LLM training, tokenisation or model weights.

Full audit: [IETF RFC rights and corpus-suitability audit](dataset-ietf-rfc-rights-and-corpus-suitability-audit-2027-01-02.md).


## 2027-01-02 Kubernetes documentation rights and corpus-suitability audit

**HIGH-PRIORITY CONDITIONAL candidate for English cloud-native and systems-engineering prose under CC BY 4.0.** The Kubernetes website repository's LICENSE and live English footer identify documentation as CC BY 4.0. Exact-file provenance, attribution and third-party review remain essential: the content guide confirms third-party project material can appear, and code/configuration examples, images, diagrams, translations and externally sourced content must be handled separately. Pin a repository commit and documentation release before any future acquisition.

Full audit: [Kubernetes documentation rights and corpus-suitability audit](dataset-kubernetes-documentation-rights-and-corpus-suitability-audit-2027-01-02.md).


## 2027-01-02 NIST Technical Series rights and corpus-suitability audit

**HIGH-PRIORITY CONDITIONAL candidate for English NIST-authored technical prose; hold each item for authorship, version and third-party rights verification.** NIST's Technical Series notice grants a worldwide, perpetual, royalty-free right to reprint and prepare derivative works to the extent NIST may assert rights outside the United States, while expressly warning that some publications contain third-party-authored material. The catalogue distinguishes draft, final, errata and revised editions, each with its own DOI; the general publications index is non-exhaustive and can link to external publisher copies. Prioritise exact NIST-authored final reports, preserve the requested NIST attribution, and review third-party material, English status, PDF extraction quality and version lineage.

Full audit: [NIST Technical Series rights and corpus-suitability audit](dataset-nist-technical-series-rights-and-corpus-suitability-audit-2027-01-02.md).

## 2027-01-02 NASA STI / NTRS rights and corpus-suitability audit

**CONDITIONAL discovery source; HOLD full-text training for item-level rights review.** Public NTRS records include scientific and technical information created or funded by NASA, but the separate registered collection includes NASA and non-NASA material and is restricted to NASA personnel/contractors/grantees. NASA's general STI terms require acknowledgement, prohibit endorsement implications and provide no indemnity; NASA's media guidance warns that third-party material on NASA sites is not cleared for downstream reuse. Consider only clearly NASA-authored public English reports with item-specific rights evidence; exclude registered-only records, branding, media and unclear third-party/publisher content.

Full audit: [NASA STI / NTRS rights and corpus-suitability audit](dataset-nasa-sti-rights-and-corpus-suitability-audit-2027-01-02.md).


## 2027-01-02 USGS Water Science School rights and corpus-suitability audit

**HIGH-PRIORITY CONDITIONAL candidate for a narrow set of English, USGS-authored explanatory prose.** USGS states that USGS-authored/produced information is public domain in the United States and requests credit, but warns that some website content, images and illustrations are third-party or otherwise restricted. The Water Science School landing page itself says some content may have restrictions. Only exact English pages with clear USGS authorship and page-level rights evidence should be considered; exclude third-party text/assets, interactive content and linked data. International rights, provenance, freshness and extraction quality remain open.

Full audit: [USGS Water Science School rights and corpus-suitability audit](dataset-usgs-water-science-school-rights-and-corpus-suitability-audit-2027-01-02.md).

## 2027-01-02 NWS Education / JetStream rights and corpus-suitability audit

**HIGH-PRIORITY CONDITIONAL discovery source for stable English NWS-authored educational prose.** The NWS disclaimer states that NWS web information is public domain unless specifically noted, but imposes attribution, non-endorsement and no-misrepresentation conditions and says third-party information/imagery remain subject to provider rights. Restrict any future candidate to static educational explanations; exclude forecasts, warnings, live observations, third-party links/media and content with unclear provenance. International rights and page-level exclusions remain to be reviewed.

Full audit: [NWS Education / JetStream rights and corpus-suitability audit](dataset-nws-education-and-jetstream-rights-and-corpus-suitability-audit-2027-01-02.md).


## 2027-01-02 EPA Terminology Services and EPA Enterprise Vocabulary rights audit

**CONDITIONAL discovery source for a narrow English environmental/scientific terminology supplement; HOLD acquisition and training pending record-level rights checks and legal review.** EPA's specific Terms of Use states that Terminology Services and the EPA Enterprise Vocabulary are U.S. Government works in the public domain within the United States, that most terms have no copyright restrictions, and that any restrictions will be noted. EPA requires acknowledgement and says bracketed source citations attached to definitions must not be removed or modified. The Enterprise Vocabulary contains scientific, technical and regulatory terms with definitions, provenance and relationships. This is not a general EPA website reuse grant: the broader EPA disclaimer warns commercial use of EPA-hosted documents may be protected. Exclude restricted items and third-party definitions unless independently cleared; preserve source citations and vocabulary provenance. International rights, commercial LLM training, tokenisation and model-weight implications remain unresolved.

Full audit: [EPA Terminology Services and EPA Enterprise Vocabulary rights audit](dataset-epa-terminology-services-and-enterprise-vocabulary-rights-audit-2027-01-02.md).


## 2027-01-02 NCI Dictionary of Cancer Terms rights and corpus-suitability audit

**HIGH-PRIORITY CONDITIONAL candidate for a narrow English biomedical terminology and explanatory-definition supplement; HOLD acquisition/training pending item-level rights, provenance and currency checks plus legal review.** NCI states that, unless otherwise indicated, text in NCI products is free of copyright and may be reused without permission with National Cancer Institute credit and a link to the original product. The NCI Dictionary landing page reports 9,416 cancer- and medicine-related terms. Keep term, definition and alternate names together; exclude graphics, audio, logos, PDQ trademark and external third-party content. Preserve entry URLs and retrieval/version dates. Medical definitions can become stale, particularly investigational agents and treatment descriptions. The policy does not expressly address LLM training, model weights or international database rights.

Full audit: [NCI Dictionary of Cancer Terms rights and corpus-suitability audit](dataset-nci-dictionary-of-cancer-terms-rights-and-corpus-suitability-audit-2027-01-02.md).


## 2027-01-02 Medical Subject Headings (MeSH) rights and corpus-suitability audit

**HIGH-PRIORITY CONDITIONAL candidate for a structured English biomedical terminology supplement; HOLD acquisition pending legal review and explicit approval before accepting NLM download terms.** MeSH is an NLM-controlled vocabulary with descriptors, qualifiers, entry terms, tree structures and Supplementary Concept Records. NLM's web policy states that U.S. Government works are reusable without permission in the United States with NLM attribution, while third-party contributions may be protected. NLM's data-download Terms and Conditions state that downloading from NLM FTP servers indicates acceptance, require conspicuous attribution and non-endorsement, and require redistributors to keep the data current or disclose staleness. No terms were accepted and no data was accessed. Preserve record identifiers, hierarchy, production year and schema; review international rights, third-party provenance, model training and model-weight implications.

Full audit: [MeSH rights and corpus-suitability audit](dataset-medical-subject-headings-mesh-rights-and-corpus-suitability-audit-2027-01-02.md).


## 2027-01-02 CDC NERD Academy Glossary rights and corpus-suitability audit

**CONDITIONAL discovery source for English public-health educational terminology; HOLD acquisition/training pending legal review of CDC's no-substantive-change condition, commercial training and international rights.** CDC says most agency website information is public domain, but requires attribution, a prominent non-endorsement disclaimer, no substantive changes, and a statement that the material is otherwise available free on the agency website. The NERD Academy glossary is dated August 15, 2024 and contains English and Spanish public-health terms whose definitions are specific to the curriculum context. The no-substantive-change condition makes tokenisation/training compatibility unresolved; third-party/contractor content and foreign rights also require review. No corpus extraction or download occurred.

Full audit: [CDC NERD Academy Glossary rights and corpus-suitability audit](dataset-cdc-nerd-academy-glossary-rights-and-corpus-suitability-audit-2027-01-02.md).


## 2027-01-02 CDC Everyday Words for Public Health Communication rights audit

**CONDITIONAL discovery source for English public-health jargon-to-plain-language alignment; HOLD acquisition/training pending legal review of CDC's no-substantive-change condition and original-example provenance.** CDC's tool lists public-health terms, everyday alternatives, original example sentences from CDC.gov and suggested plain-language rewrites. CDC warns that terms can be context-dependent and that the tool is not exhaustive. CDC's public-domain reuse conditions require agency attribution, prominent non-endorsement, no substantive changes and a statement that the material is available free on CDC's site. This creates unresolved training/transformation questions. The original example's exact source page and rights lineage must be preserved. The 2016 English PDF edition is a separate version from the current dynamic tool.

Full audit: [CDC Everyday Words rights and corpus-suitability audit](dataset-cdc-everyday-words-public-health-rights-and-corpus-suitability-audit-2027-01-02.md).


## 2027-01-02 U.S. Census Bureau Glossaries rights and corpus-suitability audit

**HIGH-PRIORITY CONDITIONAL candidate for English statistical, demography, economics and geography terminology; HOLD acquisition/training pending item-level authorship/provenance and legal review.** The Census Bureau glossary hub links to the Official Census Bureau Glossary, Geography Program Glossary and numerous programme-specific glossaries. Census Bureau policy says employee-created works are generally not subject to copyright in the United States, but contractor-created works may be copyrighted/assigned to the Bureau and works may be protected abroad. The glossary hub is heterogeneous, not a single rights-cleared corpus. Preserve each programme's context, exact URL, author/sponsor, version and revision date; exclude unknown, third-party, contractor and stale material pending clearance. The reviewed policy does not expressly grant commercial LLM-training or model-weight rights.

Full audit: [Census Bureau Glossaries rights and corpus-suitability audit](dataset-census-bureau-glossaries-rights-and-corpus-suitability-audit-2027-01-02.md).


## 2027-01-02 BLS Glossaries rights and corpus-suitability audit

**HIGH-PRIORITY CONDITIONAL candidate for English labor-market, economics, productivity, prices, employment and statistical-methods terminology; HOLD acquisition/training pending provenance, international-rights and LLM-training legal review.** BLS publishes a general glossary, a Handbook of Methods glossary and programme-specific concepts/definitions pages. BLS states that everything it publishes is public domain except previously copyrighted photographs and illustrations, and requests BLS attribution. Exclude the BLS emblem, visual assets, external content and any separately restricted components. Preserve survey/programme context, methodological notes, cross-references, page URLs and revision/retrieval dates. The reviewed policy does not expressly address commercial LLM training, model weights or international database rights.

Full audit: [BLS Glossaries rights and corpus-suitability audit](dataset-bls-glossaries-rights-and-corpus-suitability-audit-2027-01-02.md).


## 2027-01-02 BEA Glossary rights and corpus-suitability audit

**HIGH-PRIORITY CONDITIONAL candidate for English national-accounting, macroeconomics, trade and economic-measurement terminology; HOLD acquisition/training pending version/provenance checks and legal review of international and model-training rights.** BEA's glossary contains concise definitions for GDP, national economic accounts, trade, prices, income and related statistical measures. BEA's official reproduction FAQ and linking policy state that, unless otherwise noted, website information is public domain and may be reproduced without specific permission, with BEA attribution. Exclude the BEA logo, external linked content and any item-specific restricted material. Preserve account/programme qualifiers, canonical URLs and revision/retrieval dates. The official policy pages were last modified in 2018 and do not expressly address LLM training, model weights or international database rights.

Full audit: [BEA Glossary rights and corpus-suitability audit](dataset-bea-glossary-rights-and-corpus-suitability-audit-2027-01-02.md).


## 2027-01-02 Federal Reserve Board Payment Systems Glossary rights and suitability audit

**EXCLUDE from the current training-candidate pool due to age and narrow scope; retain as a historical terminology reference only.** The Board's payment-systems glossary was last updated August 2, 2013; a related Regulatory Reform glossary was last updated December 13, 2012. The Board's disclaimer says Board website information is public domain unless otherwise indicated, but excludes non-Board photos/graphics and external linked content, and protects Board seals/logos. The page is too narrow and dated to be a current training source. Do not combine it with Federal Reserve Bank or third-party content.

Full audit: [Federal Reserve Board Payment Systems Glossary rights and suitability audit](dataset-federal-reserve-board-payment-systems-glossary-rights-and-suitability-audit-2027-01-02.md).


## 2027-01-02 Eurostat CODED and Statistics Explained Glossaries rights audit

**HIGH-PRIORITY CONDITIONAL candidate for English official-statistics and statistical-methods terminology; HOLD acquisition/training pending record-level provenance, item-level rights, version/schema and LLM-training legal review.** Eurostat describes CODED as a comprehensive repository of ESS variable/concept/terminology definitions available through the Euro SDMX Registry. Statistics Explained has short definitions and thematic glossaries across statistical domains. Eurostat's current policy licenses EU-owned editorial content under CC BY 4.0 and authorises commercial/non-commercial reuse of covered statistical data and metadata with attribution. Exceptions include third-party material, non-Eurostat-origin content, co-publications and some country/trade data; individual notices may add conditions. The Statistics Explained site was temporarily unavailable during this audit, so glossary entries and item-level notices need fresh inspection after service restoration. Keep CODED and explanatory glossary records separate, preserve provenance/version/schema and exclude third-party or restricted components.

Full audit: [Eurostat CODED and Statistics Explained Glossaries rights and corpus-suitability audit](dataset-eurostat-coded-and-statistics-explained-glossaries-rights-and-corpus-suitability-audit-2027-01-02.md).


## 2027-01-02 ONS Glossary Ecosystem rights and corpus-suitability audit

**HIGH-PRIORITY CONDITIONAL candidate for English official-statistics and statistical-methods terminology; HOLD acquisition/training pending page-level OGL marking, authorship/provenance, third-party exclusions, versioning and legal review.** ONS terminology is distributed across bulletins, statistical articles, methodology pages, quality/methods information and user guides. ONS says most website content is Crown copyright and published under OGL; OGL 3.0 permits commercial reuse and adaptation of information expressly covered by the licence, subject to attribution and other conditions. Some photographs, illustrations and videos are third-party and excluded; personal data, external sources and other third-party material must also be excluded. Preserve topic/methodology context, source page, author, publication/version dates and attribution. This is a page-level allowlist candidate, not permission to ingest all ONS content.

Full audit: [ONS Glossary Ecosystem rights and corpus-suitability audit](dataset-ons-glossary-ecosystem-rights-and-corpus-suitability-audit-2027-01-02.md).


## 2027-01-02 NHS Data Model and Dictionary rights and corpus-suitability audit

**HIGH-PRIORITY CONDITIONAL discovery candidate for structured English healthcare data and information-management terminology; HOLD acquisition/training pending legal review and explicit permission for any transformations of Information Standards.** NHS England describes the dictionary as an authoritative reference for approved Information Standards and Data Collections, with typed Data Sets, Data Elements, Attributes, Classes, NHS Business Definitions and Supporting Information. Its terms specifically exclude Information Standards from OGL, permit copying/reuse but prohibit adapting, amending or decompiling them without prior consent. The Terminology Server agreement requires acceptance for every access, including public read access, and lists other terminologies under separate licences. No access or acceptance occurred. Keep content types and licences separate; no training use until legal review.

Full audit: [NHS Data Model and Dictionary rights and corpus-suitability audit](dataset-nhs-data-model-and-dictionary-rights-and-corpus-suitability-audit-2027-01-02.md).


## 2027-01-02 OECD Glossary of Statistical Terms rights and suitability audit

**EXCLUDE the 2008 publication from the current training-candidate pool; retain as a historical reference pending rights clearance and a current edition.** The OECD glossary describes more than 6,700 definitions, primarily drawn from international statistical guidelines and often quoted word for word from underlying sources. Its 2008 publication-specific copyright notice permits personal use and excerpts in one's own materials but directs public/commercial use and translation requests to OECD. Third-party standards and publications require independent rights review. The printed edition is a snapshot of the online database as of spring 2007. Do not acquire or train on it under current evidence. The separate AGORA portal was not accessed or assessed.

Full audit: [OECD Glossary of Statistical Terms rights and suitability audit](dataset-oecd-glossary-of-statistical-terms-rights-and-suitability-audit-2027-01-02.md).


## 2027-01-02 Python Documentation Glossary rights and corpus-suitability audit

**HIGH-PRIORITY CONDITIONAL candidate for English programming-language and software-engineering terminology; HOLD acquisition/training pending legal review of training/model-weight scope and record-level third-party checks.** The official Python 3.11–3.13 glossaries define language and runtime concepts and preserve useful cross-references. Python documentation is licensed under PSF License Version 2, which grants worldwide reproduction, derivative-work and distribution rights subject to retaining the licence/copyright notice and summarising changes to derivatives made available to others. Documentation examples, recipes and code are additionally dual licensed under Zero-Clause BSD. Keep versions separate, omit or separately track code examples, and exclude external PEP/package content and branding. Legal review remains necessary for training/model weights.

Full audit: [Python Documentation Glossary rights and corpus-suitability audit](dataset-python-documentation-glossary-rights-and-corpus-suitability-audit-2027-01-02.md).


## 2027-01-02 Hugging Face Transformers Glossary rights and corpus-suitability audit

**HIGH-PRIORITY CONDITIONAL candidate for English ML/LLM engineering terminology; HOLD acquisition/training pending revision pinning, contributor/third-party review and legal confirmation of model-training scope.** The official glossary defines machine-learning and Transformers concepts including attention masks, causal language modelling, decoder models, input/token IDs, tokenization, position IDs, pretraining, inference, self-supervised learning and distributed training. Its source file is in the `huggingface/transformers` repository under Apache License 2.0, which permits derivative works and distribution subject to licence, notice and attribution conditions. Pin an exact commit; preserve scope and cross-references; exclude code examples unless separately cleared, video embeds, images, logos and third-party linked material. Legal review remains necessary for training/model weights.

Full audit: [Hugging Face Transformers Glossary rights and corpus-suitability audit](dataset-hugging-face-transformers-glossary-rights-and-corpus-suitability-audit-2027-01-02.md).


## 2027-01-02 Google Machine Learning Glossary rights and corpus-suitability audit

**HIGH-PRIORITY CONDITIONAL candidate for English ML/LLM terminology; HOLD acquisition/training pending resolution of an official licence-version discrepancy and item-level third-party exclusions.** The current glossary footer (last updated 2026-12-11) states page content is CC BY 4.0 and code samples Apache 2.0. Google Developers Site Policies describe CC BY 4.0 and its attribution/exclusion rules. However, the Machine Learning Education Help FAQ specifically says the Machine Learning domain is CC BY 3.0. Resolve this discrepancy before acquisition. Exclude third-party images/media, external linked material, branding and code unless separately cleared.

Full audit: [Google Machine Learning Glossary rights and corpus-suitability audit](dataset-google-machine-learning-glossary-rights-and-corpus-suitability-audit-2027-01-02.md).


## 2027-01-02 NIST “Language of Trustworthy AI” Glossary rights and suitability audit

**HIGH-PRIORITY CONDITIONAL candidate for English trustworthy-AI and responsible-AI terminology; HOLD acquisition/training pending final release and item-level rights/provenance review.** NIST describes the glossary as a non-sector-specific, use-case-agnostic multi-definition vocabulary; the landing page says the spreadsheet remains beta and a final release will follow. The 2023 methodology report records 511 terms with at least one definition, 218 with multiple definitions and 379 citations. Definitions draw from NIST publications, standards, journals, textbooks, arXiv, journalism and other glossaries. NIST's general policy permits reuse of unmarked NIST web information, but mixed authorship and third-party source rights remain. Do not access/download the beta spreadsheet or train until a final release and item-level rights are verified.

Full audit: [NIST Language of Trustworthy AI Glossary rights and suitability audit](dataset-nist-language-of-trustworthy-ai-glossary-rights-and-suitability-audit-2027-01-02.md).


## 2027-01-02 scikit-learn Glossary rights and corpus-suitability audit

**HIGH-PRIORITY CONDITIONAL candidate for English classical ML, estimator/API and statistical-learning terminology; HOLD acquisition/training pending file-level provenance and legal review of model-training scope.** The glossary documents scikit-learn conventions and covers estimator types, metadata routing, callbacks, target types, methods, parameters, attributes, fitting, transformations, cross-validation, scoring, feature representation and model evaluation. The stable 1.10.0 docs footer states © 2007–2026 scikit-learn developers (BSD License); the repository identifies BSD 3-Clause. Pin the exact release/source revision, preserve notices and attribution, keep framework-specific semantics/version labels, and exclude external linked content, third-party materials, branding and code examples unless separately cleared.

Full audit: [scikit-learn Glossary rights and corpus-suitability audit](dataset-scikit-learn-glossary-rights-and-corpus-suitability-audit-2027-01-02.md).


## 2027-01-02 NumPy Glossary rights and corpus-suitability audit

**HIGH-PRIORITY CONDITIONAL candidate for English numerical-computing and array-programming terminology; HOLD acquisition/training pending exact-version pinning, third-party-content review and legal confirmation of model-training scope.** The official glossary defines ndarray/array-like, shape, axes, broadcasting, indexing, strides, contiguous memory, views/copies, dtypes, casting, byte order, ufuncs and vectorization. NumPy states its source code and documentation are licensed under BSD 3-Clause, permitting modification and redistribution subject to notices, conditions, disclaimer and non-endorsement. Pin exact 1.26 and 2.x versions; preserve framework/version context and exclude third-party linked content, branding and separately licensed material.

Full audit: [NumPy Glossary rights and corpus-suitability audit](dataset-numpy-glossary-rights-and-corpus-suitability-audit-2027-01-02.md).


## 2027-01-02 JAX Glossary rights and corpus-suitability audit

**HIGH-PRIORITY CONDITIONAL candidate for English numerical-computing, automatic-differentiation and ML-systems terminology; HOLD acquisition/training pending exact-revision pinning, file-level provenance and legal review.** The official glossary defines arrays/devices, CPU/GPU/TPU, functional and pure functions, JIT, jaxpr, primitives, pytrees, transformations, tracers, JVP/VJP, SPMD and XLA. Its source file is in the `jax-ml/jax` repository under Apache License 2.0; the docs configuration also carries an Apache 2.0 header. Pin an exact commit, preserve notices and scope, and exclude linked XLA/OpenXLA material, third-party packages and branding.

Full audit: [JAX Glossary rights and corpus-suitability audit](dataset-jax-glossary-rights-and-corpus-suitability-audit-2027-01-02.md).


## 2027-01-02 The Carpentries Glosario rights and corpus-suitability audit

**HIGH-PRIORITY CONDITIONAL candidate for structured English computing/data-science terminology and a multilingual extension; HOLD acquisition/training pending record-level source provenance, translation-quality and contributor-rights validation.** Glosario is a community-maintained multilingual glossary whose master `glossary.yml` stores unique slugs, related-term references, language codes, terms, acronyms and definitions. The repository-specific LICENSE.md states CC BY 4.0, permitting commercial sharing/adaptation with attribution, licence link and change indication. The Carpentries' project announcement confirms machine-readable YAML and Creative Commons Attribution licensing. Exclude third-party definition text without compatible rights, unreviewed translations, assets and external linked content; pin a commit/DOI release and preserve contributor/source lineage.

Full audit: [The Carpentries Glosario rights and corpus-suitability audit](dataset-carpentries-glosario-rights-and-corpus-suitability-audit-2027-01-02.md).


## 2027-01-02 Glossary-source prioritisation and next rights gates

A consolidated prioritisation of sources 445–456 is available in [Dataset Research Prioritisation — Glossary Sources 445–456](dataset-research-prioritization-2027-01-02.md). Tier A prioritises versioned Python/ML/numerical-computing documentation and the Carpentries Glosario for detailed rights/technical validation; Tier B holds broad statistical/government and AI glossaries pending item-level rights work; Tier C blocks NHS Data Model and Dictionary access/training pending review; Tier D excludes the OECD 2008 glossary from the current training-candidate pool. This is a research-priority ranking only. No source is approved for acquisition or training.


## 2027-01-02 PyTorch Documentation rights and corpus-suitability audit

**HIGH-PRIORITY CONDITIONAL candidate for a narrowly allowlisted English stable PyTorch conceptual-documentation subset; HOLD acquisition/training pending exact-page provenance and legal review of commercial LLM-training/model-weight scope.** The official documentation is versioned; Python documentation is generated from source in the main PyTorch repository and copied to the docs site repository. The docs repository states that documentation is BSD licensed and carries a BSD 3-Clause licence. Contributor copyright is retained, exceptions for alternative licences are possible, and embedded third-party material needs separate review. Preserve exact release/source revision, page URLs, notices, attribution and retrieval dates. Exclude code blocks, notebooks, tutorials, diagrams, images, external content and unstable/nightly material unless independently cleared.

Full audit: [PyTorch Documentation rights and corpus-suitability audit](dataset-pytorch-documentation-rights-and-corpus-suitability-audit-2027-01-02.md).


## 2027-01-02 Hugging Face Datasets Documentation rights and corpus-suitability audit

**HIGH-PRIORITY CONDITIONAL candidate for a narrowly allowlisted English Datasets-library documentation subset; HOLD acquisition/training pending immutable revision pinning, page-level provenance and legal review of commercial LLM-training/model-weight scope.** The official `huggingface/datasets` repository is Apache-2.0 licensed and contains the documentation source under `docs/source`. The docs explain dataset schemas/features, loading, splits, streaming, caching, transformations, Arrow storage and versioning. Apache 2.0 permits derivative works subject to notices, licence and modification conditions, but repository-level licensing does not clear embedded third-party content or Hub-hosted datasets. Preserve exact release/revision and per-file provenance; exclude Hub datasets, user content, examples, notebooks, media and external material unless separately cleared.

Full audit: [Hugging Face Datasets Documentation rights and corpus-suitability audit](dataset-hugging-face-datasets-documentation-rights-and-corpus-suitability-audit-2027-01-02.md).


## 2027-01-02 Python Packaging User Guide rights and corpus-suitability audit

**CONDITIONAL / HOLD under the current commercial-capable training policy.** The official PyPA repository README expressly licenses the guide under CC BY-SA 3.0. It is highly relevant to Python packaging, build metadata, distribution formats, dependencies and reproducible environments, but ShareAlike implications for a derived corpus and resulting model/checkpoints require legal review. Pin an immutable revision; preserve attribution and change notices; exclude third-party quotations, linked standards, code/configuration examples, package metadata and external assets unless independently cleared.

Full audit: [Python Packaging User Guide rights and corpus-suitability audit](dataset-python-packaging-user-guide-rights-and-corpus-suitability-audit-2027-01-02.md).


## 2027-01-02 Go and Rust official documentation rights/corpus-suitability audits

**Sources 460–461 — HIGH-PRIORITY CONDITIONAL candidates, both on HOLD pending file-level provenance and legal review of commercial LLM-training/model-weight scope.** The Go project identifies a BSD-style licence for project source files unless otherwise noted; separately licensed artwork and third-party inclusions must be excluded. The Rust Book repository's COPYRIGHT file identifies Apache 2.0 or MIT at the user's option, with contributor-retained copyright and per-file notices. Pin stable revisions, preserve required notices, and exclude code, diagrams, logos, translations, external resources and community content unless independently cleared.

Full audits: [Go documentation](dataset-go-documentation-rights-and-corpus-suitability-audit-2027-01-02.md); [Rust Book](dataset-rust-book-rights-and-corpus-suitability-audit-2027-01-02.md).


## 2027-01-02 PostgreSQL official documentation rights/corpus-suitability audit

**Source 462 — HIGH-PRIORITY CONDITIONAL candidate; HOLD acquisition/training pending exact-section provenance and legal review of commercial LLM-training/model-weight scope.** PostgreSQL's official licence expressly covers use, copying, modification and distribution of its software and documentation for any purpose subject to retaining the copyright notice and licence paragraphs. The manual preface identifies PostgreSQL developers and volunteers as authors. Preserve the exact release, notices and disclaimers; exclude third-party quotations, linked standards, external assets, user/community content and separately licensed material unless independently cleared. This is not blanket clearance for every embedded component.

Full audit: [PostgreSQL Documentation rights and corpus-suitability audit](dataset-postgresql-documentation-rights-and-corpus-suitability-audit-2027-01-02.md).

## 2027-01-02 Taskmaster-2 rights and corpus-suitability audit

**Source 463 — CONDITIONAL research candidate only; acquisition/training HOLD pending independent participant-consent/privacy evidence, exact-scope legal review and owner approval.** The official Google Research Datasets README identifies a CC BY 4.0 notice for the Taskmaster-2 work and reports 17,289 spoken Wizard-of-Oz dialogues across seven domains. User utterances are transcribed from crowdsourced workers; assistant turns were written by call-centre operators and played through text-to-speech. Two workers' annotations are both included. Transcription may contain corrections, insertions, deletions and normalisation, so it is not guaranteed verbatim. The reviewed release materials do not document participant consent/notice, ethics review, privacy/PII controls or withdrawal/removal terms. Preserve attribution and the pinned revision; treat it as supplementary, domain-specific dialogue rather than a general knowledge corpus.

Full audit: [Taskmaster-2 rights, provenance and corpus-suitability audit](dataset-taskmaster-2-rights-and-corpus-suitability-audit-2027-01-02.md).

## 2027-01-02 Tatoeba CC0 export naming and provenance recheck

A source-code audit at official Tatoeba revision `0f5ef70a7aa1169e888a6f474d03cf3d2a36f74c` resolves the filename convention: all-language archive `sentences_CC0.tar.bz2` (containing `sentences_CC0.csv`) and per-language `per_language/{code}/{code}_sentences_CC0.tsv.bz2`. The export pipeline preserves raw rows while routing empty or MySQL `\\N` language fields to the `unknown` directory. This is a source-derived naming pattern, not a verified live snapshot or checksum. The public Downloads page states a Saturday 06:30 UTC update cadence but does not publish an immutable snapshot ID or checksum in the reviewed page. Exact archive bytes, retrieval date, HTTP validators, SHA-256, row counts and language distribution remain unknown. Preserve raw language values; do not treat `unknown` as a language code. The SQL `correctness > -1` filter is not a quality label; the pinned schema documents that field as currently unused.

Full details and pinned source blobs are in the updated [Tatoeba CC0 pilot validation specification](dataset-tatoeba-cc0-pilot-validation-spec-2027-01-01.md) and [subset readiness audit](dataset-tatoeba-cc0-subset-readiness-audit-2027-01-01.md). No data downloaded, sampled or processed; no acquisition authorised.

## 2027-01-02 Tatoeba language-code schema and exception-policy recheck

The pinned official API schema allows lowercase alphabetic language codes of length 3–4 and describes ISO 639-3 codes or exceptional Tatoeba codes. The database columns for language codes are nullable `varchar(4)`. Tatoeba's policy page documents 22 legacy exceptions (including the four-character `cycl`) and warns the list may not be exhaustive. `ber` and `nah` are described as ISO 639-2/5 collection codes rather than ISO 639-3; most other listed exceptions are macrolanguages. The export pipeline routes empty and MySQL `\\N` values to an `unknown` folder without changing the raw row.

The validator must pin the ISO 639-3 registry and Tatoeba exception policy separately, preserve raw values, distinguish null/empty/placeholders/valid codes/unresolved values, and quarantine non-ISO codes absent from the documented exception snapshot. Regex validation alone is insufficient; a strict three-letter ISO-only filter would lose legacy records. The live exception page lacks an immutable revision in the reviewed evidence, and no exact ISO registry release/checksum has yet been pinned. No actual export values or language counts have been observed.

Full requirements and source links are in the updated Tatoeba pilot validation specification and subset readiness audit. No Tatoeba data downloaded, sampled or processed; source remains CONDITIONAL and acquisition unauthorised.

## 2027-01-02 ISO 639-3 registry provenance and redistribution constraints

SIL International maintains ISO 639-3 Set 3. The SIL code-table terms surfaced in an archived capture state that the identifiers can be incorporated into commercial or non-commercial software with attribution, no modification/extension of official identifiers, and no mechanism for redistributing the code set. The official SIL download page was inaccessible during this review, so the terms and current release artifact need fresh official verification before any acquisition or distribution decision. A third-party package's reported 2026-10-15 embedded-data date is not an official release pin.

For IPAD LLM, do not commit the SIL raw code-table archive or extracted tables to the public repository. If later approved, keep the exact downloaded registry snapshot outside Git, record its source URL, revision/date, retrieval time, byte size and SHA-256 privately, and reconfirm current SIL terms. Keep Tatoeba legacy exceptions separate from the ISO registry. No registry downloaded; no Tatoeba data acquired or processed.


## 2027-01-02 EEBO-TCP machine-readable released-title lists — additional metadata route

The official TCP released-title index states that its human-readable title lists are XML documents rendered with CSS and remain machine-readable. Separate EEBO Phase 1, Phase 2 and combined-phase lists are offered in multiple sort orders; displayed identifiers include TCP ID, Bib ID, VID and catalogue numbers. This is a useful additional candidate for positive release-membership cross-checking alongside the released-only MARC export.

The index page was readable, but the linked XML bodies could not be retrieved by the research reader. No schema, identifier field, list completeness, duplicate behaviour or equivalence to the .mtxt export has been verified. Do not use these lists as an allowlist or replace the MARC gate until exact XML artefacts have been inspected and reconciled. No metadata or corpus was downloaded or parsed. See [EEBO-TCP release-manifest reconciliation design](eebo-tcp-release-manifest-reconciliation-design-2027-01-02.md).


## 2027-01-02 SIL ISO 639-3 code-table terms — current terms cross-check

The current Ethnologue Store [Terms of Service](https://shop.ethnologue.com/policies/terms-of-service) states that Ethnologue website content cannot be republished/reused without an express exception or separate licence; commercial or production use requires an appropriate licence. It also states that Language Code Download Tables may be governed by a separate annex, which takes precedence over conflicting general terms. The specific annex was not available in the reviewed page, and the canonical SIL ISO 639-3 download page remained inaccessible. This is current publisher-level context, not a verified licence grant or restriction for the exact SIL registry file. The exact table artifact, revision, checksum and applicable annex remain unresolved. Keep the validator fail-closed; do not acquire, redistribute, commit or use SIL registry material for training on this evidence alone.


## 2027-01-02 Python glossary version/licence recheck — source 449

Reopened the official Python 3.11.18, 3.12.16 and 3.13.18 glossary, copyright and licence pages. All three copyright pages state PSF License Version 2 for documentation and Zero Clause BSD for examples/recipes/code. The 3.11.18 licence text expressly grants worldwide, royalty-free reproduction, analysis, testing, public display, derivative works, distribution and other use subject to retaining the licence/copyright notice, and requires a brief change summary for derivative works made available to others; the 3.12.16 and 3.13.18 pages show the same core conditions. Glossary definitions and cross-reference structure change between versions (including the asynchronous-generator terminology), so preserve exact patch/version and do not merge versions. The candidate remains HIGH-PRIORITY CONDITIONAL; LLM training/model-weight interpretation and third-party component review remain open. No glossary content was downloaded or extracted. See [Python glossary rights audit](dataset-python-documentation-glossary-rights-and-corpus-suitability-audit-2027-01-02.md).


## 2027-01-02 Hugging Face Transformers glossary — exact source-file evidence, source 450

Read-only GitHub inspection pinned candidate commit `bca8e2bce57fcb10b418a54c37b8585d35449c16`. At that commit, `docs/source/en/glossary.md` has blob SHA `ac893e3fbfb472e2f6f60f7150c6dcf6565337c2` and an explicit Apache 2.0 file header; root `LICENSE` blob SHA is `68b7d66c97d66c58de883ed0c451af2b3183e6f3`. The same glossary blob was returned from `main` during the review. The source contains doc-builder syntax, a YouTube embed and code examples; any future text-only scope must exclude these and linked third-party material. A root `NOTICE` lookup returned 404, which does not rule out other attribution notices elsewhere in the tree. The source file was inspected read-only for provenance/header verification, not cloned, saved locally, transformed or tokenised. Candidate remains HIGH-PRIORITY CONDITIONAL; LLM training/model-weight review and contributor/third-party checks remain open. See [Transformers glossary audit](dataset-hugging-face-transformers-glossary-rights-and-corpus-suitability-audit-2027-01-02.md).


## 2027-01-02 NumPy 2.6.0 release/doc version recheck — source 454

NumPy's homepage identifies 2.6.0 as latest, released 2026-12-28, and its release notes document API changes relevant to glossary versioning. However, the accessible `/doc/stable/` manual and glossary still identify as 2.5; the 2.6.0 release notes are served under a 2.7.dev0 development manual, and direct `/doc/2.6/` glossary/licence URLs were inaccessible. Do not conflate stable 2.5, released 2.6.0 and 2.7.dev0 docs. The documentation licence remains BSD 3-Clause, subject to retention of notice/conditions/disclaimer and non-endorsement; vendored software/wheel licences are outside this glossary-only scope. Keep 1.26 and 2.5 snapshots separate and add 2.6 only when its released docs and licence can be pinned. Candidate remains HIGH-PRIORITY CONDITIONAL; no corpus acquired or processed. See [NumPy glossary audit](dataset-numpy-glossary-rights-and-corpus-suitability-audit-2027-01-02.md).


## 2027-01-02 JAX glossary source-pin recheck — source 455

Read-only GitHub inspection identified candidate commit `ab8adabb5f07b25d0aa2f0be1433efe4d2d1581c`. At that commit, `docs/glossary.rst` blob SHA is `0c36792ad1461f4824d0fe358cf12917ea8727a4` (same blob returned from `main`); root `LICENSE` blob SHA is `d645695673349e3947e8e5ae42332d0ac3164cd7` (Apache 2.0); `docs/conf.py` blob SHA is `e9894072cb91a56560c2104d5260335c3a47ab67` with an Apache 2.0 header. The glossary file itself has no header at its start; file-level/contributor notices still need review. README states JAX is a research project, not an official Google product. Root `NOTICE` lookup returned 404 but does not rule out nested/alternate notices. The source file was retrieved read-only for blob/structure verification, not cloned, stored locally, transformed or tokenised. Candidate remains HIGH-PRIORITY CONDITIONAL; linked XLA/OpenXLA material is excluded and LLM training/model-weight review remains open. See [JAX glossary audit](dataset-jax-glossary-rights-and-corpus-suitability-audit-2027-01-02.md).


## 2027-01-02 scikit-learn glossary release/provenance recheck — source 453

Official docs identify 1.10.0 as stable and 1.11.dev0 as development. Tagged metadata shows scikit-learn 1.9.1 requires Python >=3.11, while 1.10.0 requires Python >=3.12; both declare BSD-3-Clause and `COPYING`. Main-branch glossary blob SHA is `898ff2df8e1d53b7c3c14f46356a768461f129cf`; `COPYING` blob SHA `3d7ee432c15b685eaa654b6abe8f8e3ea8126a8d`; main `pyproject.toml` blob SHA `22b873fa76d03bbc661071dc04833c87119002c7`. The source file has no standalone header at its start; repository COPYING and community attribution must be preserved. The project blog explains that historical inline authorship lines were often incomplete and are being standardised to “The scikit-learn developers”; About page confirms INRIA copyright over contributions made by its employees and a wider community. The glossary source was read-only retrieved via GitHub for provenance verification, not cloned/saved/processed/tokenised. Versioned 1.9.1/1.10.0 snapshots remain separate; candidate HIGH-PRIORITY CONDITIONAL, exact release source commit and LLM-use review still open. See [scikit-learn glossary audit](dataset-scikit-learn-glossary-rights-and-corpus-suitability-audit-2027-01-02.md).


## 2027-01-02 PyTorch 2.16 docs provenance/licence recheck

Official install selector identifies stable PyTorch 2.16.0 and Python >=3.11. The 2.16 contribution guide states Python docs are generated from source/docstrings in `pytorch/pytorch` with Sphinx, then copied to the generated docs site repository. The `pytorch/docs` site README says it is automatically generated; site README blob `f304eb5237fa36764ab85cf2881ceea3dddeb026`, site LICENSE.md blob `673979d2603334305cf4e308a63ac485555492ca` (BSD 3-Clause). At source tag `v2.16.0`, `pyproject.toml` blob `31c8b33a17b17d06038f2afa089912485bd634de` declares Python >=3.11 and composite package/component licensing; root LICENSE blob `c23172f7aff0254e4f0f163fb2e6e355cbaec5f4`; root NOTICE blob `6effb8b5d70709f90835f2f5d646352fd77b6943` begins with third-party attributions (not reconciled against docs). Governance says contributors retain copyright; BSD 3-Clause is default for code contributions but alternative licences can be approved. Do not treat package composite licensing or NOTICE as a blanket docs licence. Future allowlist must trace stable 2.16.0 pages to exact source docstrings/files and notices; no exact source commit/page hashes yet. No pages bulk-enumerated, downloaded or processed. Candidate remains HIGH-PRIORITY CONDITIONAL. See [PyTorch documentation audit](dataset-pytorch-documentation-rights-and-corpus-suitability-audit-2027-01-02.md).


## 2027-01-02 Hugging Face Datasets documentation v5.2.0 recheck

Official docs identify v5.2.0 as latest stable; moving main docs require installation from source. At repository ref `5.2.0`, `docs/source/index.mdx` blob SHA `27d5b252948e3e6da8ce4fb6a2a139c654c34e6d` (same blob as main), `src/datasets/__init__.py` blob `f837b8fb118472ed44c5a0aa5a2bde754adf6836` (Apache 2.0 header and version 5.2.0), `setup.py` blob `c0f30a15c6b24200d3ee0ffff9b7c6c9d697e733` (version 5.2.0, Apache 2.0), and root LICENSE blob `d645695673349e3947e8e5ae42332d0ac3164cd7` (Apache 2.0). Root NOTICE path returned 404 at tag and main; this does not rule out nested/embedded notices. The index embeds an external logo image; exclude logos, images, code, sample records, Hub payloads, dataset cards, linked content and user submissions. Documentation rights do not license any Hub dataset. Metadata files were read-only retrieved for provenance verification, not saved/processed/tokenised; no Hub dataset was accessed. Candidate remains HIGH-PRIORITY CONDITIONAL. See [Hugging Face Datasets documentation audit](dataset-hugging-face-datasets-documentation-rights-and-corpus-suitability-audit-2027-01-02.md).


## 2027-01-02 Google ML Glossary live licence recheck — source 451

Reopened the live English glossary, Google Developers Site Policies and Machine Learning Education Help FAQ. The glossary footer remains CC BY 4.0 for page content and Apache 2.0 for code samples, last updated 2026-12-11 UTC. Site Policies (last updated 2025-08-06 UTC) describes CC BY 4.0 attribution and excludes trademarks, images/audio/video and external linked content unless separately noted. The ML Education FAQ still states that all content in the ML domain is CC BY 3.0 except as otherwise noted. The page-specific footer/domain FAQ interaction is not explicitly explained; do not silently reconcile. Obtain rights-holder/legal clarification. The live page also contains generated navigation/summary, tags, formulas, tables, images, interactive controls and external links; keep any future boundary limited to English term headings/prose/tags and exclude all those components. No content downloaded/extracted; source remains HIGH-PRIORITY CONDITIONAL and HOLD. See [Google ML glossary audit](dataset-google-machine-learning-glossary-rights-and-corpus-suitability-audit-2027-01-02.md).


## 2027-01-02 EEBO-TCP released-title XML index recheck

Reopened the official release-list index. It explicitly identifies the displayed title lists as machine-readable XML rendered with CSS; fields described include author, title, uniform title, publication date and identifiers including TCP ID, Bib ID and VID. Separate Phase 1, Phase 2 and combined-phase lists are available in four sort orders. The combined STC/Wing/Thomason and title-sort XML URLs were followed again, but both bodies remained inaccessible to the web reader; the previous direct HTTPS attempt failed before an HTTP response due to unavailable DNS. No schema, hashes, bytes, IDs, completeness or cross-list equivalence established. Keep released-only MARC and DTD-proven EEBOdat corroboration gates unchanged. No metadata or corpus data acquired/parsed. See [EEBO-TCP reconciliation design](eebo-tcp-release-manifest-reconciliation-design-2027-01-02.md).


## 2027-01-02 SIL / ISO 639-3 table-specific terms clarification

Inspected the current Ethnologue Store Terms of Service directly. General terms prohibit republication/reuse absent express exception or separate licence and require an appropriate licence for commercial/production use. Section 5 specifically says Language Code Download Tables may have an additional annex and that the annex governs conflicts for the covered content. The annex itself and current official SIL download page could not be retrieved. Thus neither general terms nor old archived table-use language alone resolves current table rights. Keep ISO 639-3 registry artifact acquisition/embedding/public redistribution blocked pending exact annex, release identity and checksum. Validator remains design-only and separate from training corpus. See [Tatoeba CC0 pilot validation spec](dataset-tatoeba-cc0-pilot-validation-spec-2027-01-01.md).


## 2027-01-02 The Carpentries Glosario — repository/archive version reconciliation (source 456)

Current repository `main` is pinned for research at `7211b30b130948974159893cc880130ee37be495` (2026-10-05); its `LICENSE.md` states CC BY 4.0. The separate Zenodo v6 record (DOI `10.5281/zenodo.19327267`, published 2026-03-30) contains `glossary_2026-03-20.yml` (514.1 kB; MD5 `6fe8e30d64a7a2ecdf06833af85d678d`). It predates the repository revision and the rendered Zenodo Rights / License field showed no value; API metadata and archive-to-commit identity remain unverified. Keep the candidate conditional/hold; do not conflate the archive with current `main` or infer an archive licence from a later repository notice. An accidental Contents-API payload retrieval during metadata verification is documented in the source audit; no local corpus copy or processing resulted. See [Glosario rights and corpus-suitability audit](dataset-carpentries-glosario-rights-and-corpus-suitability-audit-2027-01-02.md).


## 2027-01-02 NIST trustworthy-AI glossary current-status recheck — source 452

The live AIRC landing page still calls the spreadsheet beta and says a final release will follow; its stated goal remains to expose multiple meanings rather than impose one universal definition. The separate NIST AI 100-3 report is dated 2023-03-29 and lists Daniel Atherton, Reva Schwartz, Peter Fontana and Patrick Hall. NIST Technical Series instructions (updated 2026-11-06) reinforce DOI/version identity and monitoring deprecated terminology, but do not license the separate spreadsheet. No Google Sheet, PDF, Excel or CSV was opened. Keep source 452 HIGH-PRIORITY CONDITIONAL / HOLD pending a final release and item-level rights/source mapping. See [NIST trustworthy-AI glossary audit](dataset-nist-language-of-trustworthy-ai-glossary-rights-and-suitability-audit-2027-01-02.md).


## 2027-01-02 Eurostat CODED / Statistics Explained outage recheck — source 445

Eurostat's official CODED description remains available and confirms the public Euro SDMX Registry as the download route, but the registry concept-scheme endpoint redirected to the official temporary-shutdown notice for 23 December–4 January. Eurostat's current maintenance/help notices also confirm Statistics Explained and Census Hub are unavailable for that interval. A cached registry result mentioning CODED2 v1.0 was not accepted as a current release/schema check. No registry search, API, export or record retrieval occurred. Recheck after 4 January; source 445 remains CONDITIONAL/HOLD pending current release, schema and item-level rights review. See [Eurostat CODED and Statistics Explained audit](dataset-eurostat-coded-and-statistics-explained-glossaries-rights-and-corpus-suitability-audit-2027-01-02.md).


## 2027-01-02 ONS glossary centralisation / migration recheck — source 446

ONS guidance now makes the corpus structure clearer: bulletins generally contain 3–6 glossary definitions of up to 50 words; methodology pages can host topic glossaries; new Wagtail methodology content reuses definitions from a central ONS glossary, while legacy Florence pages may retain locally supplied definitions. The migration of existing methodology publications to Wagtail is planned through 2027. Deduplicate central definitions from repeated page reuse and preserve central keys, source pages, topic, version and whether content is legacy/local or centrally sourced. No glossary payload or public export/API was accessed. Source 446 remains CONDITIONAL/HOLD pending entry-level OGL and provenance review. See [ONS glossary ecosystem audit](dataset-ons-glossary-ecosystem-rights-and-corpus-suitability-audit-2027-01-02.md).


## 2027-01-02 NHS Data Model and Dictionary licence-boundary clarification — source 447

The current Terminology Server agreement (v2.0, published 2023-02-01; last edited 2025-06-03) lists the NHS Data Model and Dictionary under OGL, but requires non-authenticated users to accept the agreement every time they access the server. The current NHS Data Dictionary terms separately exclude Information Standards from OGL while permitting copying/reuse but prohibiting adaptation, amendment or decompilation without prior consent. TRUD's OGL licence page says an open account is required to use covered releases. The exact scope/precedence between these terms remains unresolved; no service or content was accessed. Keep source 447 on HOLD pending legal review and exact release classification. See [NHS Data Model and Dictionary audit](dataset-nhs-data-model-and-dictionary-rights-and-corpus-suitability-audit-2027-01-02.md).


## 2027-01-02 PyTorch v2.16.0 source revision pin

The official `pytorch/pytorch` tag `v2.16.0` resolves to commit `27e20e8715c941909a0fabc8d9efb408936a04b1` (2026-12-11T19:31:21Z; tree `ce6ce77aab9f54f6975b4449b434bca1fdc40ecf`). This pins the release source, but page-to-docstring source paths and file hashes remain open; the generated `pytorch/docs` site is not the source of truth. No source file/page was retrieved in this metadata-only step. See [PyTorch documentation audit](dataset-pytorch-documentation-rights-and-corpus-suitability-audit-2027-01-02.md).


## 2027-01-02 JAX glossary tag and provenance reconciliation

JAX current `main` at this check is `ab8adabb5f07b25d0aa2f0be1433efe4d2d1581c` (2027-01-02T08:05:55Z), updating the pinned XLA dependency to `39bb7fba399237e5c6ab9b74945a8f5a98399a43`. The versioned tag `jax-v0.9.0` resolves to `2de5b8b070b3cfb31c0cca5b8107d62574bddbd1` (2026-01-20); its `docs/glossary.rst` blob is identical to current main (`0c36792ad1461f4824d0fe358cf12917ea8727a4`, 4,587 bytes), and the root LICENSE blob is also identical. `docs/conf.py` differs, so the build identity remains separate. Current tree metadata shows nested third-party licence files but no NOTICE path. Only metadata was inspected; no glossary content retrieved. See [JAX glossary audit](dataset-jax-glossary-rights-and-corpus-suitability-audit-2027-01-02.md).


## 2027-01-02 NumPy 2.6.0 glossary source pin

The annotated `v2.6.0` tag object `45bb8e9c7e0683ac0664b42b226f689145e2086f` resolves to commit `58ae584403051dcd2056843dab10787c4647df74` (2026-12-28T17:32:03Z). At that release, `doc/source/glossary.rst` is blob `5d3fa78e6fcd6da56e16b31a1fbafea46c609630` (18,888 bytes), `doc/source/license.rst` is `087753cc31f6d6bb327a00a9e64a640cca107988`, and root `LICENSE.txt` is `25784aa10df37635b7f6a1f87781b767dabcff4d`. These glossary/licence blobs match current main at the time of review; `pyproject.toml` differs. The release tag carries a PGP signature block, not cryptographically verified. This pins source files but not a rendered 2.6.0 documentation build. See [NumPy glossary audit](dataset-numpy-glossary-rights-and-corpus-suitability-audit-2027-01-02.md).


## 2027-01-02 scikit-learn release-tag glossary pins

Official tags now resolve as follows: 1.9.1 commit `866c0f51e7560ef0303cbcc5f159df5382ea9e3f` (2026-09-10), glossary blob `718428a94d3af0b1e1946f3f6790888a3de3cb51`; 1.10.0 commit `6bc0bbcca5e0d30fec68ec4be8363e5a1a787516` (2026-12-09), glossary blob `898ff2df8e1d53b7c3c14f46356a768461f129cf`. Both releases share COPYING blob `3d7ee432c15b685eaa654b6abe8f8e3ea8126a8d`; their pyproject metadata remains version-specific. The 1.10.0 glossary matches current main; 1.9.1 is a separate snapshot. No glossary content was retrieved. See [scikit-learn glossary audit](dataset-scikit-learn-glossary-rights-and-corpus-suitability-audit-2027-01-02.md).


## 2027-01-02 CPython documentation release pins

The versioned CPython tags are now pinned: 3.11.18 commit `26badd80b6dc7786cd8fb63c3608a31f04754219`; 3.12.16 commit `2c2462afc5d978d31f3d073001fc202d269917ff`; 3.13.18 commit `0d4bd512fc429e3d4eacdd113c975e161f21644d`. Each has a distinct `Doc/glossary.rst` blob and version-specific `Doc/license.rst`; 3.13 also differs in `Doc/copyright.rst` and root LICENSE. Preserve release-specific glossary and licence provenance; no source content was retrieved in this metadata-only pinning step. See [Python glossary audit](dataset-python-documentation-glossary-rights-and-corpus-suitability-audit-2027-01-02.md).


## 2027-01-02 Tatoeba French terms and ISO language-table annex recheck

The English Tatoeba Terms of Use and the French original surfaced through a language-fallback route both report an effective date of 24 April 2022; Tatoeba states the latest French version prevails. The direct `/fr/terms_of_use` route was inaccessible to the web reader, so the French original was surfaced through an untranslated-language fallback, not a direct French URL. No newer effective date was found; this does not rule out an unindexed update. The current Ethnologue Store Terms prohibit reuse/republication of content absent an express exception or separate licence, and section 5 says Language Code Download Tables may have a separate annex that governs conflicts; the annex was not linked or retrieved. No registry or Tatoeba export was acquired. Keep the ISO/SIL validator dependency private and design-only; source remains CONDITIONAL. See [Tatoeba CC0 pilot validation specification](dataset-tatoeba-cc0-pilot-validation-spec-2027-01-01.md).

## 2027-01-02 EEBO-TCP release counts and metadata access recheck

The official TCP FAQ now confirms that bulk downloads contain unreleased/unedited material, including a 4,080-file unedited/partly edited EEBO-TCP tranche without bibliographic headers. It describes roughly 64,000 searchable texts and about 65,000 Phase I/II works; these are rounded aggregate counts, not release-ID manifests and not comparable directly to the 32,853 Free-status catalogue invariant. The FAQ says TCP transcripts are public domain without TCP-imposed reuse restrictions, but ProQuest page images are not redistributable by TCP. It distinguishes P4/TCP XML, SGML and P5 XML; the FAQ says the P5 EEBO-2 version was not available on GitHub in its description.

The release-list HTML index is accessible, but combined XML bodies remain inaccessible. Exact FAQ links to EEBOdat, the DTD and released-only MARC also returned inaccessible-resource errors; no bytes or field values were obtained. Keep E = F ∩ R ∩ P, released-only MARC and DTD-proven completion/release gates; do not use aggregate counts or bulk folder membership as a substitute. No corpus/metadata file was downloaded or parsed; no code changed. See [EEBO-TCP release-manifest reconciliation design](eebo-tcp-release-manifest-reconciliation-design-2027-01-02.md).


## 2027-01-02 OASST1 participant notice and moderation evidence recheck

The NeurIPS 2023 paper says contributors were informed their work would enter a public dataset; it documents PII/hate/sexual/inappropriate-content labels, human moderation of flagged messages, deleted-message exclusion from training exports and propagation of deletion to child messages. It also warns moderation is imperfect and residual unsafe material may remain. The paper's full-corpus counts (161,443 messages; 66,497 trees; 10,968 complete trees/92,365 messages) differ from the pinned Hub ready-for-export variant (10,364 trees/88,838 messages); keep the variant labels distinct. The paper's academic-research-only recommendation concerns released models, while the official FAQ separately says the data is Apache-2.0 with commercial use permitted. Participant notice evidence is improved, but exact notice text, withdrawal/removal procedure, privacy review and deletion semantics remain unresolved. No rows or files retrieved; OASST1 remains CONDITIONAL/HOLD. See [OASST1 and Dolly audit](dataset-instruction-following-oasst-dolly-audit-2026-12-31.md).


## 2027-01-02 OpenStax book-level licence audit — source 457

OpenStax is not a uniformly licensed corpus. Its Terms of Use say each individual work has its own Creative Commons licence and reserve other site content such as logos, covers and general website copy. Representative books vary: Principles of Economics 3e and College Algebra with Corequisite Support show CC BY 4.0; Principles of Data Science and Foundations of Information Systems show CC BY-NC-SA 4.0; Medical-Surgical Nursing and World History Volume 1 expressly prohibit LLM training without prior written permission. The Economics 3e front matter also identifies third-party-derived material under a separate CC BY 4.0 source. Only individually reviewed CC BY books without an explicit AI restriction remain conditional candidates; no catalogue-wide approval. See [OpenStax textbook rights audit](dataset-openstax-textbook-rights-and-corpus-suitability-audit-2027-01-02.md).

 
### OpenStax source-457 access restriction

The OpenStax Terms of Use state that access/use constitutes acceptance. Pages were accessed during the initial audit without separate project-owner approval; this may constitute acceptance under the posted terms and is recorded as a scope deviation in the audit. No account, separate permission form, download or corpus processing occurred. Stop further OpenStax access pending user review. The candidate family is now HOLD, not approved.


## 2027-01-02 Taskmaster-2 Wizard-of-Oz participant-notice recheck

The archived Google Research Datasets TM-2 README confirms 17,289 dialogues under CC BY 4.0, but also states that crowdsourced workers played users while trained call-centre operators played assistants and users were led to believe the assistant was automated/TTS. Workers and agents received role-play instructions, but the exact participant-facing notice, debriefing, ethics/IRB determination, privacy protocol and withdrawal/removal process are not documented in the reviewed README. User turns are transcribed from spoken recordings; no audio was accessed. The linked 2019 paper is for Taskmaster-1, not TM-2. This strengthens the participant-rights concern: keep Taskmaster-2 HOLD for acquisition/training pending exact consent/debriefing and privacy evidence. No dialogue records or audio accessed. See [Taskmaster-2 audit](dataset-taskmaster-2-rights-and-corpus-suitability-audit-2027-01-02.md).


## 2027-01-02 EEBO acquisition-code eligibility gap

Read-only review of main commit `18507ea19e5125c1e0ca87d403cd44864e35bd89` confirms the current loader filters only Status=Free and checks the 32,853 expected count; the download path requires a manual `--confirm-approved-source` boolean but does not verify a source-approval register or the released-only MARC/DTD completion intersection. If that flag is set, all Free-status records are scheduled. The catalogue-only CLI path reports IDs/count without XML download. Do not run `--download`; implement/test F ∩ R ∩ P before any separately approved acquisition. No command or data fetch was run. See [EEBO-TCP release-manifest reconciliation design](eebo-tcp-release-manifest-reconciliation-design-2027-01-02.md).


## Phase 3 pre-acquisition gate register

The current researched high-priority candidates and their exact pins, rights/privacy blockers, holds, exclusions and scope deviations are consolidated in [the Phase 3 pre-acquisition source-gate register](phase-3-pre-acquisition-source-gate-register-2027-01-02.md). No source is approved for acquisition or training.


## Dataset split isolation and manifest design

The four-way train / train-validation / dev / final-held-out split contract, group-isolation rules, private manifest schema, leakage tests and approval boundary are defined in [Dataset split isolation and manifest design](dataset-split-isolation-and-manifest-design-2027-01-02.md). This is design only: no ratios, seed or split assignments have been created.


## 2027-01-02 Go, Rust and PostgreSQL documentation release pins — sources 458–460

Go 1.27.5 is pinned to `f5502b774a978526436e7e00b1ddcdd37467d183`; Rust 1.101.0 to `4fe83d837d4fb63f0c49e9bf5c74ea07cb8ced25`; PostgreSQL 19.0 to `5c839a2a08b9b87a349be97371fac6c5a2873b10`. Go's root LICENSE and selected spec docs, Rust's root COPYRIGHT and rustdoc guide, and PostgreSQL's root COPYRIGHT and SGML documentation tree are pinned by blob metadata. Rust's Reference/Book/Cargo Book remain separate repositories; Go site builds and PostgreSQL generated manuals require separate identity. No source content was retrieved. See [Go, Rust and PostgreSQL documentation audit](dataset-go-rust-postgresql-documentation-rights-audit-2027-01-02.md).


## 2027-01-02 UK legislation and EUR-Lex rights recheck — sources 461–462

legislation.gov.uk displays OGL v3.0 by default, but includes EUR-Lex-derived content and Westlaw/British History Online contributions with specific attribution requirements; historical original enactments may not represent current law. EUR-Lex distinguishes legal documents (generally reusable under Commission Decision 2011/833/EU unless specially restricted), editorial content/summaries/consolidated texts (CC BY 4.0), and metadata (CC0); IAS and third-party material have special conditions. Both remain conditional pending exact document/version/language manifests and legal review. No legal records or bulk files retrieved. See [UK legislation and EUR-Lex rights audit](dataset-uk-legislation-eurlex-rights-and-corpus-suitability-audit-2027-01-02.md).


## 2027-01-02 EEBO-TCP Phase II release wording reconciliation

A fresh comparison of the official FAQ and dedicated EEBO-TCP page shows why aggregate Phase II statements must not be treated as per-ID release evidence. The FAQ says Phase II texts were opened publicly on 2020-08-01 and describes nearly 40,000 produced texts; the dedicated project page says about 35,000 of nearly 40,000 funded titles had been released, reports 34,963 available Phase II books since 2020, and says several thousand additional titles may not appear online and remain “as is” for the asking. The FAQ also says bulk downloads contain never-edited/partly edited files, and distinguishes EEBOdat (which includes completed/released and never-completed/unreleased items) from released-only MARC (which excludes unreleased pipeline files).

These statements are best handled as differing scopes/approximate project descriptions, not resolved by choosing one total. The public-domain/no-restrictions statement applies to actual released TCP transcription texts; it does not establish eligibility for every planned, selected, pipeline or bulk-folder ID. Keep the per-ID gate E = F ∩ R ∩ P, with released-only MARC as primary release-membership evidence and DTD-proven EEBOdat production state as corroboration. If the actual DTD/field semantics do not support a reliable completion/release predicate, stop and seek authoritative clarification. No aggregate count or archive membership substitutes for the manifest. ProQuest page images remain excluded.

No metadata or corpus files were downloaded or parsed, and no code/tests changed. Sources: https://www.textpartnership.net/pages/faq.html ; https://www.textpartnership.net/pages/eebo-tcp.html . See [EEBO-TCP release-manifest reconciliation design](eebo-tcp-release-manifest-reconciliation-design-2027-01-02.md).


## 2027-01-02 scikit-learn stable-docs rights and AI-policy recheck — source 453

The 1.10.0 FAQ confirms documentation-generated images may be used under BSD 3-Clause but the logo has separate branding terms. The AI-tools notice in the contributing guide governs contribution quality/review and disclosure; it is not an express training grant or prohibition. PyPI package provenance does not establish the rendered documentation build identity. Keep the candidate text-only, release-pinned and CONDITIONAL / HOLD pending page-to-source provenance, third-party review and legal assessment. See [scikit-learn glossary audit](dataset-scikit-learn-glossary-rights-and-corpus-suitability-audit-2027-01-02.md).


## 2027-01-02 NumPy AI-policy scope clarification — source 454

The current NumPy AI Policy governs contributions to NumPy repositories (AI-use disclosure, contributor responsibility, code quality/copyright and human review/submission of AI-assisted changes). It does not state permission or prohibition for third-party LLM training on NumPy documentation. It is served from mutable `devdocs` (2.7.dev0), not proven to be part of the pinned v2.6.0 release. Keep it as contribution-policy context only; the BSD 3-Clause documentation licence remains the direct glossary rights evidence, with LLM-training/model-weight scope still requiring legal review. Source 454 remains CONDITIONAL / HOLD. See [NumPy glossary audit](dataset-numpy-glossary-rights-and-corpus-suitability-audit-2027-01-02.md).


## Hugging Face Transformers glossary AI-assisted history check — source 450

A path-scoped history review found a Claude Fable 5 co-author trailer on commit `e01524f54c203594d7a64c460493d53f50ad3da7` (2026-07-31). The patch to `docs/source/en/glossary.md` is limited to two copy-edit/grammar corrections and a heading-capitalisation correction; no technical definition was added or substantively rewritten in that patch. The pinned glossary revision `bca8e2bce57fcb10b418a54c37b8585d35449c16` descends from it. This is limited AI-assisted copy-edit provenance, not evidence that the glossary as a whole is AI-generated or free of other assisted contributions. Source 450 remains HIGH-PRIORITY CONDITIONAL / HOLD; Apache 2.0 and file-level notices remain the rights baseline, with legal review required for training and model distribution. See [Transformers glossary audit](dataset-hugging-face-transformers-glossary-rights-and-corpus-suitability-audit-2027-01-02.md).


## Python glossary pinned-history metadata check — source 449

Queried the 100 most recent `Doc/glossary.rst` history records at each exact pinned CPython 3.11.18, 3.12.16 and 3.13.18 commit. No explicit AI-assistant/co-author markers (Claude, Copilot, OpenAI, ChatGPT, Gemini, GPT or Anthropic) appeared in the 300 returned commit messages. This is only a bounded commit-message check, not proof that AI tools were never used or a complete contributor-rights audit. Source 449 remains HIGH-PRIORITY CONDITIONAL / HOLD; PSF License Version 2 and the separately licensed code-example boundary remain as previously recorded. See [Python glossary audit](dataset-python-documentation-glossary-rights-and-corpus-suitability-audit-2027-01-02.md).


## JAX glossary pinned-history metadata check — source 455

Queried the `docs/glossary.rst` path history at pinned JAX release commit `2de5b8b070b3cfb31c0cca5b8107d62574bddbd1`. The API returned 15 records and none contained explicit AI-assistant/co-author markers (Claude, Copilot, OpenAI, ChatGPT, Gemini, GPT or Anthropic). This is bounded commit-message evidence only, not proof that AI tools were never used or complete contributor/third-party clearance. Source 455 remains HIGH-PRIORITY CONDITIONAL / HOLD; preserve the Apache 2.0 notices and exclude linked XLA/OpenXLA and other third-party content unless separately cleared. See [JAX glossary audit](dataset-jax-glossary-rights-and-corpus-suitability-audit-2027-01-02.md).


## 2027-01-02 scikit-learn glossary rendered-documentation build lineage — source 453

The source-to-site route is now corroborated from the official scikit-learn 1.10.0 release configuration. The scikit-learn.github.io repository README says its HTML is generated by Sphinx from the main repository's `doc/` reStructuredText sources. At the pinned 1.10.0 tag (commit `6bc0bbcca5e0d30fec68ec4be8363e5a1a787516`), the CircleCI config invokes `build_doc.sh`, whose Sphinx build runs from `doc/`; the deploy script maps release branch `1.10.X` to website directory `1.10` and includes the source `CIRCLE_SHA1` in its intended deployment commit message. The pinned `doc/glossary.rst` blob is `898ff2df8e1d53b7c3c14f46356a768461f129cf`. The current site `stable` pointer targets `1.10`, and the published page identifies as scikit-learn 1.10.0. However, the site repository's surviving history for `1.10/glossary.html` contains only an initial commit after history purging, so the exact deployed HTML artifact cannot be cryptographically tied to the source commit from preserved public history. Source 453 remains HIGH-PRIORITY CONDITIONAL / HOLD; no approval. The page was opened for version metadata and the returned HTML included body text; it was not retained or processed, and no further payload access occurred. Full detail and exact build-file blob pins: [scikit-learn glossary audit](dataset-scikit-learn-glossary-rights-and-corpus-suitability-audit-2027-01-02.md).


## 2027-01-02 scikit-learn glossary contributor-history metadata — source 453

GitHub's path-scoped commit history for `doc/glossary.rst` returned 99 records and 53 distinct commit-author display names at 1.10.0, and 96 records and 51 distinct author display names at 1.9.1; both returned histories extend back to 2018-01-02. No explicit co-author or AI-tool/vendor markers (Claude, Copilot, OpenAI, ChatGPT, Gemini, Anthropic, GPT, Cursor, Codeium or Cody) appeared in the inspected commit messages/bodies/trailers. This is bounded commit metadata only: it is not a complete rights/ownership ledger and does not prove that AI tools were never used or that all definitions are original. Source 453 remains HIGH-PRIORITY CONDITIONAL / HOLD pending file/section-level third-party provenance and legal review. Full detail: [scikit-learn glossary audit](dataset-scikit-learn-glossary-rights-and-corpus-suitability-audit-2027-01-02.md).
