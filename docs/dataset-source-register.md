# Phase 3 dataset source register

**Research snapshot:** 2026-12-30  
**Project policy:** English-only; commercial training intended; text-only baseline model; no source approved for ingestion.  
**Authority:** This register is a research and decision-control document, not legal advice or an acquisition instruction.

## Decision vocabulary

- **HOLD** — a material rights, privacy, provenance, or format question is unresolved. Do not ingest.
- **CONDITIONAL** — potentially suitable after exact-subset review, written evidence, quality sampling, and explicit project approval.
- **EXCLUDE** — incompatible with the current English-only or commercial-use policy as released.
- **REVIEW** — promising candidate; further source-specific evidence is required.
- **APPROVED** — not currently assigned to any source.

A Hub card's licence field, public download availability, or a vendor's marketing statement is not by itself a legal clearance. A licence for a collection does not necessarily clear every upstream work, contributor, recording, transcript, or third-party component.

## Current highest-priority conversation candidates

| Source | Exact release / revision | Language and content | Rights evidence observed | Text readiness for this project | Decision and blockers |
|---|---|---|---|---|---|
| DataHive English 100 Hours | Full release: 356 conversations / 399 speakers / 100 hours; full-release immutable ID not publicly pinned in the inspected material. Public sample: 36 conversations / 5 hours. | North American English, unscripted two-speaker conversations. | Sample is labelled CC BY 4.0. Publisher says participants consented to recording, sharing and AI training; full release is available on request. | Transcript text is machine-generated, not hand-corrected. Publisher warns that PII masking may miss details and that short non-English fragments can occur. Audio hours are not text-token counts. | **CONDITIONAL.** Obtain exact full-release terms and revision; verify transcript text rights separately; filter language at segment level; test PII, diarisation and transcript error rates. |
| Open Yap 1K | Full release v1.1 (publisher page); public sample is 8.92 hours / 16 conversations. Full archive revision/hash not yet recorded. | 1,602 natural English two-speaker conversations; publisher reports 1,000.245 hours and 239 speakers. | Full corpus is available on request under a Data Use Agreement. DUA permits training, evaluation, deployment and commercialisation of models, while restricting source-data redistribution, speaker identification and identifiable voice imitation. | Machine-generated transcripts are reported; confirm transcript inclusion, exact schema, language/PII controls and whether all transcript derivatives are covered by the DUA. | **HOLD pending adult/legal review.** DUA includes confidentiality, security, indemnity and deletion provisions. No agreement may be accepted by the minor user. |
| CANDOR v2.2 | Corpus License v2.2, effective 2026-11-23; exact selected tabular release revision/hash not yet pinned. | 1,656 natural conversations, approximately 860 hours, English. | Publisher's v2.2 terms allow commercial research/development, with restrictions on redistribution, participant identification, biometric identifiers and synthetic media imitation; attribution, removal and downstream obligations apply. | Tabular release includes transcripts and metadata; use text only. Verify transcript-specific scope, text export and exact version. | **HOLD pending adult/legal review.** Separate the full CANDOR corpus from the 335-clip Full-Duplex-Bench evaluation subset. Review deletion, indemnity, model distribution and downstream clauses. |
| CEDD — Claire English Dialogue Dataset, CC-BY-SA subset | Hugging Face commit `3704bf27bb314a8f89f3c476246f0bc8a0e79922`; config `default`; splits `train` and `test`. | Card declares monolingual English. 466,391 conversations, 6,399,027 turns, approximately 111M words. | Collection released under CC BY-SA 4.0. Card says non-commercial source components were removed, but each retained source keeps its listed licence and conditions. | Text-first, one conversation per paragraph; speaker labels and some PII/noise tags. The corpus is heterogeneous: Europarl accounts for 56M words and AirDialogue 37M; it is not 111M words of casual spontaneous conversation. | **CONDITIONAL.** Perform component-by-component licence and attribution review; inspect exact source metadata; retain train/test separation; evaluate source-type balance and speaker-name/PII exposure. Assess share-alike implications with qualified counsel. |

### Conversation leads not yet cleared

| Source | Publicly described material | Current rights / evidence status | Decision |
|---|---|---|---|
| FutureBeeAI English General Domain Chat | Publisher advertises 15,000+ English chat transcripts from 200 contributors. | Standard purchased-data policy permits internal AI/ML training and product development, prohibits dataset redistribution, and says derived models/products belong to buyer if they do not expose the source dataset. Public samples are evaluation-only; website terms prohibit research or training use of samples. Model-weight redistribution, hosted API rights, contributor consent evidence and exact product-specific contract remain unconfirmed. | **HOLD.** Paid contract required; no sample download or use. User is a minor and must not enter a dataset contract. |
| PersonaChat | Human-written persona-based dialogues. | CC BY 4.0 is reported; source and participant context still need review. | **CONDITIONAL**, small specialist supplement; not spontaneous everyday chat. |
| ReDial | Movie recommendation dialogues. | CC BY 4.0 is reported; check source record and upstream terms. | **CONDITIONAL**, narrow domain. |
| Taskmaster-1 | Human-human Wizard-of-Oz task dialogues. | CC BY 4.0 is reported; inspect collection consent and exact release. | **CONDITIONAL**, task-oriented. |
| MultiWOZ 2.1 / 2.2 | Human-human written task dialogues. | Apache-2.0 is reported for some releases; exact version and upstream provenance must be verified. | **CONDITIONAL**, task-oriented; not general conversation. |
| MultiDoGO | Customer-service/task dialogues. | CDLA Permissive is reported; participant/privacy and exact source terms remain to be reviewed. | **CONDITIONAL**, domain-specific. |
| YIELD | Human-human English information-elicitation dialogue. | Some source components are non-commercial; Oyez judicial material must be excluded. | **CONDITIONAL** only for independently verified commercial-compatible components. |
| MaiChat | Natural English conversations. | CC BY-SA 4.0 reported; consent and downstream share-alike implications unresolved. | **HOLD** pending review. |

## English knowledge and technical-text candidates

| Source | Observed scale / licence evidence | Language and quality considerations | Decision |
|---|---|---|---|
| Common Pile Project Gutenberg (raw) | Pinned Hub revision `01dc90a5002f8977c7fb03a372c14bca29c65cf1`; 71,810 documents / approximately 26.2 UTF-8 GB. Card says it selects English books marked Public Domain in provided metadata and adds PG19 books over 100 years old. | The card itself warns that licence laundering and inaccurate metadata may cause incorrect assignments. Project Gutenberg's own policy requires non-US users to check local law; age of publication alone is not a substitute for author/death/publication and transitional-rule analysis under UK law. | **HOLD**. Review every title against its source notice and UK copyright status; do not rely on the dataset's Public Domain flag or PG19 age filter alone. |
| Common Pile Data Provenance Initiative (filtered) | Pinned Hub revision `8f5afcf585e4618ff12f5b6d49cb5242faf5afbd`; 3,508,518 documents / approximately 3 UTF-8 GB. Card describes English or code data, non-model-generated text, dataset-level licence audits and recognised public-domain original sources; per-document licence metadata is present. | The card repeats the licence-laundering/inaccurate-metadata warning. It is a heterogeneous supervised-data collection, not a uniform general-prose corpus; review original source, task type, English-vs-code content, and exact row-level licence/provenance. | **HOLD** as a discovery/curation lead; independently verify each retained source and row before any split assignment. |
| Project Gutenberg | Per-work eBook catalogue and text releases; no single corpus-wide rights grant for every item. | Gutenberg distinguishes works unrestricted under US law from works posted with rightsholder permission; permission to distribute a copyrighted book does not automatically extend to downstream users. It directs users outside the US to check local law. For this UK-based project, apply UK copyright term and transitional rules title-by-title, and inspect each ebook's own notice; do not infer UK public-domain status from US catalogue status. | **HOLD** until title-level UK rights review and source notice verification. |
| Harvard Library Public Domain Corpus | Publisher reports approximately 1 million books and 220 billion machine-readable tokens across 230+ languages; access is by request. | Despite public-domain framing and explicit LLM-training examples, the current corpus use policy limits access to non-profit, educational and research uses and requires acceptance of binding Terms of Use. The metadata alone is CC0; that does not override the corpus access restriction. | **EXCLUDE from the commercial-training shortlist** unless Harvard provides a written permission route compatible with the intended use; no request or agreement accepted. |
| English Public Domain Books (PleIAs) | Publisher reports 736,214 titles; very large historical text collection. | English filtering, title-level public-domain status, OCR errors, editions, duplicates, and jurisdiction-specific rights need verification. | **CONDITIONAL**; process only verified titles after approval. |
| EEBO-TCP Phase I / II | Approximately 65,000 works: about 25,000 Phase I and nearly 40,000 Phase II. TCP states that the text transcriptions are public domain and imposes no restrictions on their reuse. Its rough 1.6-billion-word estimate is based on about 6.89 bytes per word sampled from roughly 700 files; it is not a measured word count or token count. | Text was manually keyed rather than OCR-generated. The published capture specification sets a 99.995% transcription-accuracy target, not a measured corpus-wide result. Original spelling and printer errors are intentionally preserved; some mathematical material, non-Latin alphabets, handwritten additions and text embedded in illustrations are omitted or specially marked. The bulk archive also contains approximately 4,080 never-edited or partly edited files without bibliographic headers. TCP production logs (EEBOdat) track selection, keying, proofreading, editing and online release; a separate MARC list identifies released files. Language tags (`LANG`) are optional and are supplied only when editors are sure; they can apply at text or division level, and mixed-language works may contain English and Latin/French sections. Missing `LANG` is therefore not proof of English. TCP recommends P4 XML (UTF-8, MARC-based headers); P5 conversion is described as largely but not completely lossless. Page images remain ProQuest property and are not included in the text grant. | **CONDITIONAL — highest-priority public-text candidate.** Use only records present in the official released-file list; reconcile TCP IDs with EEBOdat and production status; exclude the 4,080 unedited/partly edited tranche, pipeline/unreleased records and all images. Use P4 XML as the immutable source; retain IDs and MARC metadata. Enforce English-only with explicit language metadata plus automated language identification and manual review of mixed-language sections; do not treat absent `LANG` as English. Profile transcription quality, duplicates, document genres and source balance before approval. |
| Elsevier OA CC-BY corpus | Publisher-linked open-access article collection; article-level CC BY evidence must be preserved. | English-only paper selection; inspect figures, tables, supplementary material, author manuscripts and third-party content. | **CONDITIONAL**; DOI-level licence audit required. |
| UK Hansard / English Dynaword | English parliamentary proceedings; OGL v3 evidence reported for UK Hansard. | Formal parliamentary language, quoted third-party material and personal-data exclusions. | **CONDITIONAL**; source-specific licence and attribution audit. |
| UK Legislation API | Public legislation with OGL v3 evidence. | Exclude third-party content and personal data; version and amendment history matter. | **CONDITIONAL**; specialist legal knowledge, not general prose. |
| GOV.UK content | OGL v3 public-sector information is common. | Third-party material, personal data and Crown copyright notices require filtering. | **CONDITIONAL**; document-level provenance required. |
| NASA Technical Reports Server | Public government technical material is available. | Contractor/grantee works and third-party content may carry separate rights; acknowledgements and item-level exclusions matter. | **HOLD** until item-level review. |
| arXiv open-licence subset | CC BY / CC0 papers can be identified in some filtered collections. | Dataset metadata may be inaccurate; verify each paper and exclude non-compatible licences. | **CONDITIONAL**; item-level rights and English filtering. |
| PMC Open Access subset | PMC separates commercial-use groups (CC0, CC BY, CC BY-SA, CC BY-ND), non-commercial groups (CC BY-NC variants), and other/unlabelled/custom terms. | For a conservative shortlist, consider only exact English articles under CC0 or CC BY; keep BY-SA and BY-ND on HOLD pending counsel review of adaptation/model implications. Exclude NC and unlabelled/custom terms. Apply strict sensitive/health personal-data screening and use only PMC-authorised bulk retrieval services. | **CONDITIONAL** for verified CC0/CC BY items only; high privacy and per-article rights burden. |
| Common Pile OERCommons | Pinned Hub revision `9b3305165b01bec541b6a6baaba2b5b8566dfe29`; 9,339 documents / approximately 0.1 UTF-8 GB. Card says English and selects public-domain, CC BY and CC BY-SA items; per-document licence is in metadata. | Common Pile explicitly warns that licence laundering and inaccurate metadata can cause incorrect licence assignments. A visible sample record labelled Public Domain is not itself proof of the rightsholder's grant. Inspect each original page, author, embedded/linked files and exact licence. | **HOLD** pending source-by-source rights verification; do not ingest wholesale. |
| Common Pile LibreTexts | Pinned Hub revision `d4ce4b1edf95888b24992db3bbb2ae8e2bf6c22f`; 62,269 documents / approximately 5.3 UTF-8 GB. Card says it checks section-level notices for public domain, CC BY, CC BY-SA or GFDL; per-document licence metadata is present. | Card carries the same explicit licence-laundering / inaccurate-metadata warning. A sample includes an Illustrative Mathematics / OpenUp attribution trail, showing that source-level rights may involve upstream organisations and content components. Audit the exact book and section, third-party figures, exercises and upstream terms. | **HOLD** pending section-level source and rights audit; do not ingest wholesale. |
| Common Pile PressBooks (raw) | Pinned Hub revision `29fa162fc78277b160a7010f18086b5189ffb761`; 106,881 documents / approximately 1.5 UTF-8 GB. | Card says English books were selected from public-domain, CC BY or CC BY-SA catalogue listings, with per-document licence metadata. It warns that licence laundering and inaccurate metadata can cause incorrect assignments. | **HOLD** pending original-book and embedded-content verification. |
| Common Pile PressBooks (filtered) | Pinned Hub revision `1a1d3b50d77f834370f8eb4c0d174668dd1676bb`; 54,455 documents / approximately 0.6 UTF-8 GB. | Filtered version is still based on catalogue metadata and retains the card's explicit licence-misclassification warning; filtering does not independently cure source-rights errors. | **HOLD** pending original-book and embedded-content verification. |
| Common Pile filtered subset | Public-domain-oriented filtered subset exists. | Provenance/licence metadata can be inaccurate; manual source-level audit required. | **HOLD** pending audit. |
| FineWeb / FineWeb-Edu | Very large web-crawl corpora; ODC-BY collection metadata observed. | ODC-BY metadata does not itself clear copyright in crawled pages, privacy, terms or source-specific restrictions. | **EXCLUDE from current acquisition shortlist** pending a defensible rights basis. |

## Mathematics, reasoning and programming

| Source | Observed rights / content | Decision |
|---|---|---|
| GSM8K | MIT-labelled English math problems and human solutions; keep the final test split out of training and inspect source provenance. | **CONDITIONAL** for training-compatible splits only; benchmark contamination review required. |
| AQuA-RAT / MathQA | Apache-labelled repository or dataset metadata, but underlying question-source rights need verification. | **HOLD** pending source rights review. |
| SVAMP | MIT-labelled repository; original question provenance is not thereby cleared. | **HOLD** pending source rights review. |
| OpenMathInstruct-2 | CC BY 4.0 reported; synthetic solutions and source-problem overlap require audit. | **CONDITIONAL**; decontaminate against all evaluation sets. |
| DeepMind Mathematics Dataset | Apache-2.0 reported; generated examples. | **CONDITIONAL** synthetic supplement; assess repetitiveness and task distribution. |
| Lean and Math Lessons – Machine Gradable | CC0 generated answers reported, but underlying problems/theorems retain their original licences. | **CONDITIONAL** only after row-level source/licence filtering. |
| The Stack v2 | Gated access; bulk download requires an agreement with Software Heritage and INRIA; records expose repository/source identifiers and detected licence metadata. | More than 600 programming languages; each source retains original licence terms, removal requests require updating to the latest permitted version, and code-model training must follow Software Heritage principles. Natural-language comments/docstrings are not guaranteed English. | **HOLD pending adult/legal review and exact source-level rights audit.** Do not request gated access or accept terms. |
| CodeParrot Clean | Exact applicable dataset/content licence not established in inspected metadata. | **EXCLUDE** until rights are clarified. |
| GitHub Code permissive sample (`kenhktsui/github-code-permissive-sample`) | Pinned Hub revision `a7f9c80f47669b89ba4aa0bc03a95dfbec6d0f3b`; 3,211,428 code rows (2,569,156 train / 642,272 test); card reports 7.53 GB download and 23.17 GB generated dataset size. It samples `codeparrot/github-code` rows tagged with repository licences MIT, Apache-2.0, BSD-2-Clause, BSD-3-Clause or CC0-1.0. | Dataset card says intended for code-language-classifier training, not language-model pretraining. Its licence field is inherited from the associated repository; it does not establish per-file rights or clear vendored/generated/third-party files. Exact programming-language composition, SPDX validation, immutable source evidence, PII/secrets screening and English-comment filtering remain unverified. Parent CodeParrot corpus is multilingual code and lists additional copyleft licences. | **HOLD** as a possible discovery lead only. Do not treat the five repository-level licence labels as file-level clearance; audit original repositories and files before reconsideration. |\n| CodeSearchNet MIT-only union (PiotrSty) | Hub revision `e7b053345de5afdd7999699ba040ebf65f77ef9f`; card reports 311,005 rows across Java, Go, Ruby and Python, with 69.7M `cl100k_base` tokens. | Sampled rows label the licence basis as dataset-level and state that per-row source licence was absent, despite the datasheet's MIT-only repository-audit claim. `license_source` links to mutable `master` URLs; upstream notices are not bundled per repository; vendored/generated files and PII were not screened. The dataset's own datasheet acknowledges these limitations. | **HOLD.** Reconcile the row-level metadata against the claimed audit, pin immutable upstream licence evidence, preserve each repository's required notices, and perform source-file/PII review before reconsideration. Do not count its reported tokens as approved corpus volume. |
| OpenWebMath | Exact licence and underlying web rights not sufficiently established. | **EXCLUDE** until rights are clarified. |

## Explicit exclusions and language policy

- **OASST1 and OASST2:** exclude as released because Hub metadata identifies 35 languages. They are assistant-style, human-generated message trees, not human-to-human general conversation. A separately filtered English-only subset would need its own exact revision, source rights and quality review; it is not currently selected.
- **Basis Conversations 1500 and Kled group conversations:** multilingual as released; exclude unless a publisher supplies and documents an English-only subset with applicable rights.
- **DailyDialog, EmpatheticDialogues, No Robots and LIMA:** excluded under the current commercial-use policy because of non-commercial or incompatible licence terms.
- **Fora Corpus and standard BNC2014 Spoken:** excluded under research-only/non-commercial terms.
- **OpenStax:** the general textbook library is CC BY-NC-SA 4.0 and incompatible with commercial training. Some individual legacy titles carry CC BY 4.0; only a specific title whose own current book-level notice confirms CC BY 4.0 may be reconsidered after third-party-content and attribution checks. Do not assume the entire library shares one licence.
- **Royal Society Corpus 6.0:** hold because conflicting licence metadata has been observed.
- **FineWeb and FineWeb-Edu:** do not treat crawl availability or ODC-BY collection metadata as proof that each underlying page is licensed for model training.
- All non-English and multilingual sources remain excluded under the user's English-only requirement. Do not silently filter or mix them into the corpus.

## Mandatory approval record for every source

Before any source can change from HOLD / CONDITIONAL / REVIEW to APPROVED, record:

1. Canonical publisher, source URL, rightsholder and immutable release/revision.
2. Exact configuration, subset, split, source-file identifiers and file hashes.
3. English-only verification method and measured language-filter error rate.
4. Full licence text/version and upstream terms, not merely a Hub tag.
5. Explicit rights for pretraining/fine-tuning, commercial use, model-weight distribution, hosted API use and downstream licensing.
6. Participant consent, collection purpose, privacy notices, lawful basis, special-category-data controls and data-controller roles where relevant.
7. PII, voice, biometric and sensitive-data handling; retention, withdrawal, deletion and model/checkpoint obligations.
8. Attribution, notice, share-alike, redistribution, confidentiality, indemnity, governing law and termination obligations.
9. Transcript availability, provenance, quality sampling, language composition and whether text is covered by the same grant as audio.
10. Exact split assignment, benchmark contamination checks and protected held-out handling.
11. Human review record, decision owner, approval date and unresolved risks.

Unknown, contradictory or incomplete terms mean **HOLD**, not implied permission.

## Text-only model implications

The current IPAD LLM baseline is a text-only model. Audio duration is not a token count. For audio conversation sources, count only verified transcript text after the transcript's own rights, language, quality and privacy checks have passed. Preserve links between transcript records and their original audio/source provenance, but do not include audio in the text corpus.

No corpus token totals are currently measured. Do not convert recording hours or dataset row counts into claimed usable-token counts.

## Acquisition and legal boundary

This register authorises research and documentation only. It does not authorise dataset downloads, purchases, DUA acceptance, processing or training. No sample may be used for training if its terms limit it to evaluation. Because the project owner is a minor, no dataset contract, DUA, paid licence or gated-access agreement may be accepted by the user; any later contractual route requires appropriate adult involvement and qualified legal review. Obtain review from a UK IP/data-protection solicitor before approving sources with material copyright, privacy or contract uncertainty.

## Research references

- [DataHive English conversations sample and full-release description](https://huggingface.co/datasets/datahiveai/en-us-conversations-sample)
- [Open Yap 1K publisher release](https://theagenticdatacompany.com/open-yap-1k), [full-corpus DUA](https://theagenticdatacompany.com/open-yap-1k/license), [Hugging Face sample card](https://huggingface.co/datasets/TheAgenticDataCompany/open-yap-1k)
- [CANDOR v2.2 corpus terms and tabular release references](https://huggingface.co/datasets/betterup/candor-raw)
- [CEDD exact pinned revision](https://huggingface.co/datasets/OpenLLM-France/Claire-Dialogue-English-CC-BY-SA/tree/3704bf27bb314a8f89f3c476246f0bc8a0e79922)
- [FutureBeeAI dataset page](https://www.futurebeeai.com/dataset/text-dataset/english-general-domain-conversation-text-dataset), [AI Data License Policy](https://www.futurebeeai.com/policies/ai-data-license-agreement), [Terms of Use](https://www.futurebeeai.com/policies/terms-of-use)
- [EEBO-TCP FAQ](https://www.textcreationpartnership.org/tcp-eebo-faq/)
- [CodeSearchNet original dataset README](https://github.com/github/CodeSearchNet) and [its per-language licence-file description](https://github.com/github/CodeSearchNet/blob/master/resources/README.md); these state that source-code licences are recorded per repository in the language-specific `_licenses.pkl` files.
- [CodeSearchNet MIT-only filtered subset and datasheet](https://huggingface.co/datasets/PiotrSty/code-search-net-mit); its own sample metadata and stated limitations need reconciliation with its MIT-only summary.
- [UK Open Government Licence](https://www.nationalarchives.gov.uk/doc/open-government-licence/version/3/)
- [The National Archives: OGL exceptions](https://www.nationalarchives.gov.uk/information-management/re-using-public-sector-information/uk-government-licensing-framework/open-government-licence/exceptions-to-ogl/) and [GOV.UK commercialisation guidance](https://www.gov.uk/government/publications/knowledge-asset-commercialisation-guide/the-knowledge-asset-commercialisation-guide); personal data and third-party rights not controlled by the information provider are outside OGL permission.
- [Creative Commons BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/)

**Status at this snapshot:** discovery and preliminary desk review only. No source is approved, no real data has been downloaded or processed, and no training has occurred.


## 2026-12-30 focused rights and source audit

This addendum records additional official-source checks. It does not approve or acquire any source.

### Natural conversation and spoken-English corpora

| Source | Observed content | Rights and format findings | Decision |
|---|---|---|---|
| LANA-CASE (Lancaster–Northern Arizona Corpus of American Spoken English) | Publisher reports about 9 million tokens, 1,031 hours, 1,477 texts and 1,116 speakers; contemporary private American English conversation. | The user licence restricts use to non-commercial research or teaching and explicitly prohibits AI training. Access requires registration and agreement; the licence also restricts redistribution and cloud storage. | **EXCLUDE.** The express AI-training prohibition makes it incompatible with this project. |
| Spoken BNC2014 | 11.5 million words, 1,251 informal British-English conversations and 672 speakers; friends/family in everyday settings. | Copyright is held by Cambridge University Press; the user licence permits non-commercial research/teaching only. | **EXCLUDE** under the commercial-training policy. |
| Trinity Lancaster Corpus | More than 4.1 million words of spoken L2 English interaction. | Lancaster research record identifies CC BY-NC 4.0. | **EXCLUDE** under the commercial-training policy. |
| Santa Barbara Corpus of Spoken American English (Parts 1–4) | Approximately 249,000 words of naturally occurring spoken interaction; transcripts and audio. | UCSB identifies CC BY-ND 3.0 US. The no-derivatives condition creates unresolved questions for preprocessing, training use and model outputs. | **HOLD / do not ingest** unless qualified counsel confirms the intended uses are permitted. |
| Common Voice Spontaneous Speech 6.0 — English | Mozilla Data Collective lists an English spontaneous-response audio release (541.38 MB, MP3), CC0-1.0, with restrictions against speaker identification and voice cloning. | The listed release is audio/ASR-oriented; no separately usable transcript-text asset was verified in the release listing. Audio hours/bytes are not text tokens. | **NOT A TEXT-CORPUS CANDIDATE.** Revisit only for a separately approved speech/ASR project with verified transcript rights and privacy controls. |

### General knowledge and Q&A

| Source | Observed content | Rights and quality findings | Decision |
|---|---|---|---|
| WikiText-103 | Approximately 103.2 million tokens from verified Good and Featured English Wikipedia articles; established language-modelling corpus. | Dataset metadata identifies CC BY-SA and GFDL. Attribution and ShareAlike obligations apply to the source text; implications for processed corpora, model weights and distribution require qualified legal review. | **HOLD** pending legal review and a documented attribution/ShareAlike plan. Do not treat the dataset repository's code licence as the text licence. |
| Stack Exchange / Stack Overflow public data dump | Structured questions, answers and comments; potential general knowledge and programming Q&A. | Public contributions are licensed by contribution/revision date: CC BY-SA 2.5 before 2011-04-08, CC BY-SA 3.0 until 2018-05-02, and CC BY-SA 4.0 thereafter. The data dump itself is licensed under CC BY-SA; current download/process terms and post-level licence metadata must be preserved. | **HOLD.** Require exact dump identity, per-post licence/version, attribution reconstruction, privacy/deleted-content review, and legal review of ShareAlike and model-training implications. No dump access or terms acceptance in this research pass. |

### Mathematics and reasoning

| Source | Observed content | Rights and quality findings | Decision |
|---|---|---|---|
| DeepMind Mathematics Dataset | Synthetic school-level arithmetic, algebra, calculus, probability and related question/answer examples. TensorFlow Datasets metadata reports 1,999,998 training examples and 10,000 test examples; no separate validation split is listed there. | The generator repository is Apache-2.0. The generator's code licence does not, by itself, settle every question about generated outputs. The data are synthetic and templated, so measure repetition, coverage and distribution before use. | **CONDITIONAL** synthetic supplement, subject to output-rights review and quality profiling. Keep the test split protected. |
| GSM8K | English grade-school multi-step math problems; the Hub card lists 7,473 training and 1,319 test examples. | The dataset card identifies MIT licensing and says problems were created by contractors and scaled with Surge AI. It reports an estimated 1.7% disagreement rate after re-solving checks; some provenance and personal-information fields remain undocumented. | **CONDITIONAL** for the training split only after provenance, quality and privacy review. Keep the test split out of training and all tuning. |
| MathQA | English multiple-choice maths questions; Hub card lists 29,837 train, 4,475 validation and 2,985 test examples. | The card identifies Apache-2.0 but explicitly says the questions/options/rationales originate from AQuA-RAT. A wrapper or dataset-card licence does not independently establish the rights to the underlying source questions. | **HOLD** until AQuA-RAT source rights and all upstream components are verified. |

### Science and scholarly text

| Source | Findings | Decision |
|---|---|---|
| PMC Open Access Subset | NCBI's current documentation divides items into commercial-use groups (CC0, CC BY, CC BY-SA, CC BY-ND), non-commercial groups (CC BY-NC variants), and other/unlabelled/custom terms. Bulk retrieval is restricted to PMC-authorised services; free-to-read does not mean reusable. | **CONDITIONAL** only for exact English CC0/CC BY articles after article-level licence, third-party-content and sensitive-health-data checks. Keep BY-SA/BY-ND on HOLD pending counsel; exclude NC and other/unlabelled records. |

### Programming

| Source | Findings | Decision |
|---|---|---|
| The Stack v2 | Official card requires agreement for bulk access, says model training must follow Software Heritage principles, preserves original repository licences and requires users to keep up with validated removal requests. The source spans 600+ programming languages. | **HOLD.** No gated access or agreement acceptance. A future subset would need immutable source snapshots, per-repository licence and notice evidence, English filtering for comments/docstrings, vendor/generated-file screening and removal handling. |
| CodeSearchNet | The official card describes roughly two million comment/code pairs from GitHub repositories across six programming languages. Its schema includes repository names and source URLs, but does not provide a complete per-row licence grant in the dataset itself. | **HOLD**, consistent with the earlier MIT-only subset audit. A repository-level or dataset-level MIT label is insufficient without immutable per-repository licence evidence and notices. |

### Updated selection guidance

1. **Highest-priority public-text route remains EEBO-TCP**, restricted to released, edited text records and with all page images excluded.
2. **Best lower-risk science route to investigate is a narrowly filtered PMC CC0/CC BY English subset**, subject to strict article-level privacy and third-party-rights screening.
3. **Math supplements worth further desk review are DeepMind Mathematics Dataset and GSM8K train only**; MathQA remains on HOLD.
4. **No newly reviewed natural-conversation corpus is cleared.** LANA-CASE and Spoken BNC2014 are explicitly incompatible; Open Yap, DataHive and CANDOR remain contract/rights holds.
5. **No programming corpus is approved.** The Stack v2 and CodeSearchNet both require stronger per-source rights and provenance evidence.
6. No candidate has been downloaded, sampled from a gated release, processed, or used for training.

### Additional primary references

- [LANA-CASE access and user licence](https://cass.lancs.ac.uk/lana-case/)
- [Spoken BNC2014 licence](https://corpora.lancs.ac.uk/bnc2014/licence.php) and [corpus description](https://cass.lancs.ac.uk/the-spoken-bnc2014-is-now-available/)
- [Trinity Lancaster Corpus record](https://research.lancaster-university.uk/en/publications/the-trinity-lancaster-corpus/)
- [Santa Barbara Corpus description and licence](https://linguistics.ucsb.edu/research/santa-barbara-corpus-spoken-american-english)
- [Mozilla Common Voice Spontaneous Speech 6.0 — English](https://mozilladatacollective.com/datasets/cmxnwwbq500f707o0fs87uskh)
- [WikiText-103 dataset card](https://huggingface.co/datasets/Salesforce/wikitext) and [original dataset description](https://www.salesforce.com/blog/the-wikitext-long-term-dependency-language-modeling-dataset/)
- [Stack Overflow content licensing](https://stackoverflow.com/help/licensing) and [Public Network Terms](https://stackoverflow.com/legal/terms-of-service/public)
- [DeepMind Mathematics Dataset](https://github.com/google-deepmind/mathematics_dataset), [Apache-2.0 generator licence](https://github.com/google-deepmind/mathematics_dataset/blob/master/LICENSE), and [TensorFlow Datasets catalogue](https://www.tensorflow.org/datasets/catalog/math_dataset)
- [GSM8K card](https://huggingface.co/datasets/openai/gsm8k) and [MathQA card](https://huggingface.co/datasets/allenai/math_qa)
- [PMC Article Datasets and current retrieval rules](https://pmc.ncbi.nlm.nih.gov/tools/textmining)
- [The Stack v2 card and terms](https://huggingface.co/datasets/bigcode/the-stack-v2)


## 2026-12-30 public educational-text and public-domain rights audit

This additional desk review distinguishes collection metadata from the rights in each underlying work. No dataset files or book contents were downloaded; only public documentation, metadata and dataset cards were inspected.

| Source | New evidence | Updated decision |
|---|---|---|
| Common Pile OERCommons | English text dataset; card reports 9,339 documents and about 0.1 UTF-8 GB, with per-document licence metadata. The card explicitly warns that licence laundering and inaccurate metadata may assign incorrect licences. | **HOLD**. Verify original page, author/rightsholder, embedded/linked assets and exact licence for every retained document. |
| Common Pile LibreTexts | English text dataset; card reports 62,269 documents and about 5.3 UTF-8 GB, with per-document licence metadata and a stated section-level licence check. The card repeats the licence-laundering warning. Sample provenance can include upstream content providers such as Illustrative Mathematics/OpenUp. | **HOLD**. Audit book/section-level rights, upstream provider terms, figures, exercises and third-party components. |
| Common Pile PressBooks raw | Card reports 106,881 documents and about 1.5 UTF-8 GB. | **HOLD**. Catalogue labels and per-document metadata remain leads, not clearance; inspect each original book and embedded content. |
| Common Pile PressBooks filtered | Card reports 54,455 documents and about 0.6 UTF-8 GB. | **HOLD**. Filtering does not remove the source card's warning about inaccurate licence assignments; independently verify original books. |
| Harvard Library Public Domain Corpus | Harvard reports roughly one million books and 220 billion machine-readable tokens, including more than 230 languages, but access to the corpus is limited to non-profit, educational and research uses and requires binding terms. The associated metadata alone is CC0. | **EXCLUDE from commercial-training shortlist** unless a compatible written permission route is offered. No access request or agreement made. |
| Project Gutenberg | Its licence distinguishes US-public-domain works from copyrighted works included with rightsholder permission; that permission does not automatically extend to downstream users. It expressly directs non-US users to check local law. | **HOLD** until each candidate title is checked under UK copyright rules and its own ebook notice. US catalogue status is not sufficient. |
| OpenStax | The general library is described by OpenStax as CC BY-NC-SA 4.0. Some specific titles (for example, legacy titles) have book-level CC BY 4.0 notices. | **EXCLUDE** general-library CC BY-NC-SA content for commercial training. A named title may be reconsidered only if its own current book-level notice confirms CC BY 4.0 and third-party components are separately cleared. |

### Reproducibility pins inspected through Hugging Face metadata

- `common-pile/oercommons` — `9b3305165b01bec541b6a6baaba2b5b8566dfe29`.
- `common-pile/libretexts` — `d4ce4b1edf95888b24992db3bbb2ae8e2bf6c22f`.
- `common-pile/pressbooks` (raw) — `29fa162fc78277b160a7010f18086b5189ffb761`.
- `common-pile/pressbooks_filtered` — `1a1d3b50d77f834370f8eb4c0d174668dd1676bb`.
- `Salesforce/wikitext` — `b08601e04326c79dfdd32d625aee71d232d685c3` (English, CC BY-SA 3.0 / GFDL metadata; still HOLD for licence and attribution review).

The UTF-8 GB figures are dataset-card storage-size descriptions, not token counts or measured usable corpus volume. Hub revision pins establish which metadata/cards were reviewed, not the rights of underlying source works.

### Primary references

- [Common Pile OERCommons card](https://huggingface.co/datasets/common-pile/oercommons)
- [Common Pile LibreTexts card](https://huggingface.co/datasets/common-pile/libretexts)
- [Common Pile PressBooks raw card](https://huggingface.co/datasets/common-pile/pressbooks)
- [Common Pile PressBooks filtered card](https://huggingface.co/datasets/common-pile/pressbooks_filtered)
- [Common Pile paper and licensing limitations](https://arxiv.org/abs/2506.05209)
- [Harvard Library Public Domain Corpus and use policy](https://library.harvard.edu/services-tools/harvard-library-public-domain-corpus)
- [Project Gutenberg licence](https://www.gutenberg.org/policy/license.html)
- [UK National Archives copyright duration guidance](https://www.nationalarchives.gov.uk/terms-and-conditions/copyright/copyright-and-related-rights/)
- [UK Copyright, Designs and Patents Act 1988, section 12](https://www.legislation.gov.uk/ukpga/1988/48/section/12)
- [OpenStax textbook licensing](https://help.openstax.org/s/article/Openstax-textbook-licensing-and-customization)
- [Example OpenStax title with CC BY 4.0 notice](https://openstax.org/books/introduction-business/pages/preface)

No source is approved by this audit. No data was acquired, processed or used for training.

### Additional Common Pile candidates reviewed

| Source | Evidence | Decision |
|---|---|---|
| Common Pile Project Gutenberg (raw) | Pinned revision `01dc90a5002f8977c7fb03a372c14bca29c65cf1`; card reports 71,810 English documents / about 26.2 UTF-8 GB, selected using source metadata marked Public Domain and including PG19 books described as over 100 years old. The card itself warns of licence laundering and inaccurate metadata. | **HOLD**. A US-oriented Public Domain label or 100-year age threshold does not establish UK public-domain status. Verify each title's original notice, authorship and applicable UK term. |
| Common Pile Data Provenance Initiative (filtered) | Pinned revision `8f5afcf585e4618ff12f5b6d49cb5242faf5afbd`; card reports 3,508,518 documents / about 3 UTF-8 GB. It describes English or code, non-model-generated text, source audits and per-document licence metadata, but repeats the licence-misclassification warning. | **HOLD**. Heterogeneous supervised examples need task/source classification and independent row-level rights review; the aggregate curation method is useful evidence but not final clearance. |

These additions do not change the overall selection: EEBO-TCP remains the leading public-text desk-review route; none of the new sources is approved. Storage sizes are not token counts.

### Programming corpus lead: permissively labelled GitHub sample

The Hugging Face card for `kenhktsui/github-code-permissive-sample` was inspected at pinned revision `a7f9c80f47669b89ba4aa0bc03a95dfbec6d0f3b`. It contains 3,211,428 code rows (2,569,156 train / 642,272 test); its card reports 7.53 GB download size and 23.17 GB generated dataset size. It samples `codeparrot/github-code` using five repository licence labels: MIT, Apache-2.0, BSD-2-Clause, BSD-3-Clause and CC0-1.0.

The dataset is described as intended for code-language-classifier training. The card exposes repository name, path, language and a repository licence label, but that does not establish a file-level grant for vendored, generated or third-party files. The parent corpus card lists 30 programming languages and 15 licence identifiers, including copyleft licences. The sample's exact language distribution and source-file rights have not been audited.

**Decision: HOLD.** This is a potentially useful discovery lead, not a cleared code pretraining corpus. Require immutable repository snapshots, file-level licence and notice checks, source-language filtering, PII/secret scanning and review of generated/vendor content before reconsideration.

Software Heritage's public FAQ separately states that it does not pre-screen archived repositories for licences, that automatically derived licence metadata may be incorrect, and that missing licence information should be treated as no permission. Its bulk-access terms prohibit extracting significant portions of the archive. Its 2023 code-LLM statement also asks for appropriately open model licensing, precise training-data identifiers and mechanisms for author exclusion. Therefore, the archive is a provenance reference, not a bulk code-dataset acquisition route under its ordinary terms.

References: [permissive GitHub sample card](https://huggingface.co/datasets/kenhktsui/github-code-permissive-sample), [parent CodeParrot GitHub Code card](https://huggingface.co/datasets/codeparrot/github-code), [Software Heritage reuse FAQ](https://www.softwareheritage.org/software-heritage-faq/), [bulk-access terms](https://www.softwareheritage.org/legal/bulk-access-terms-of-use/), and [code-LLM statement](https://www.softwareheritage.org/2023/10/19/swh-statement-on-llm-for-code/).

No code dataset is approved by this review; no code files were downloaded.

## 2026-12-30 EEBO-TCP release, language and transcription audit

Primary-source review of the TCP FAQ, release lists and capture specifications refines the existing EEBO-TCP CONDITIONAL decision.

### Release and rights controls

- TCP states that EEBO Phase I and II text transcriptions are public and reusable without TCP-imposed restrictions; Phase I was released in 2015 and Phase II in 2020. This applies to the text transcriptions, not ProQuest page images.
- The raw bulk archive is not a clean release-only corpus: it includes never-edited or partly edited files, including a tranche of approximately 4,080 EEBO files without bibliographic headers. These are explicitly supplied as-is and are not all searchable online.
- TCP publishes machine-readable lists of released titles and a separate EEBOdat production file. The production log records stages such as selection, keying, proofreading, editing and online placement. The released-file MARC list excludes unreleased pipeline records.
- Therefore, candidate selection must be based on the official released-file list and the EEBOdat production status, not merely presence in the bulk archive or presence of a TCP ID.

### English-only controls

- TCP's capture specification permits `LANG` on a whole text or numbered division only when the bulk of that unit is in the indicated language and editors are sure of the language.
- Language is assigned at the highest level where it applies; a mixed-language work can have separate English and Latin/French divisions. Multiple language codes are used for organized bilingual material. If the language is uncertain, the tag is omitted.
- The specification uses `eng` for English without distinguishing Middle English as a separate code. The collection is predominantly English, but other languages occur.
- Thus `LANG=eng` is a useful positive signal, but missing `LANG` is not an English signal. English-only processing must combine tags, language identification at document/section level and manual review. Mixed-language sections must be excluded or separated with provenance preserved.

### Text quality and format controls

- TCP's published vendor specification sets a transcription accuracy target of 99.995% or better. This is a project specification, not a measured accuracy result for every released record.
- The transcriptions are diplomatic: original spellings and typographic irregularities are preserved rather than modernized. TCP notes that some apparent errors are original printer errors and should remain.
- Some content is intentionally not captured as ordinary text, including most non-Latin alphabets, most mathematics, handwritten additions and text within illustrations. Illustrations and some other structures may be represented only by markers.
- TCP recommends its P4 XML format, which uses UTF-8 and TEI bibliographic headers based on MARC. The P5 conversion is described as largely, but not completely, lossless. Preserve P4 XML as the source of record and parse its structure rather than flattening it blindly.
- The 1.6-billion-word figure is a rough estimate derived from file size using approximately 6.89 bytes per word in a sample of about 700 EEBO files. It is not a measured word count and cannot be converted directly into model tokens.

### Required pre-acquisition checklist

1. Obtain the official release list, EEBOdat production log and released-file MARC list as metadata only; compare TCP IDs and reconcile statuses.
2. Define an allowlist of released, completed/edited records; reject the unedited 4,080-file tranche and all pipeline/unreleased records.
3. Parse P4 XML while retaining the original file, TCP ID, STC/Bib ID, MARC fields and document checksum.
4. Build document- and division-level language decisions using `LANG`, language identification and human review; do not assume missing language tags mean English.
5. Exclude images and image-derived assets; exclude or separately review mathematical and non-text structures.
6. Sample transcription quality and markup extraction; report measured usable characters, words and tokenizer tokens only after approved acquisition and processing.

**Decision remains CONDITIONAL.** No files, metadata lists or page images were downloaded in this desk review; no dataset acquisition or processing is authorized.

### Official TCP references

- [TCP FAQ: bulk downloads, released phases, text reuse and images](https://www.textpartnership.net/pages/faq.html)
- [Machine-readable lists of released TCP titles](https://www.textpartnership.net/docs/filelists/release_lists.html)
- [TCP capture/keying specifications, including language and accuracy requirements](https://www.textpartnership.net/docs/dox/instruct3.html)
- [TCP mission/history and public reuse statement](https://www.textpartnership.net/pages/about-the-tcp.html)

## 359. England National Curriculum and STA Key Stage 2 assessment material — 2027-01-01

- DfE National Curriculum collection and framework/English subject pages identify statutory curriculum scope, publisher, document dates and separate HTML/PDF assets. DfE's publication scheme says reuse of DfE publications will in most cases require OGL; GOV.UK says most content is OGL but item-level exceptions and third-party rights remain. Disposition: CONDITIONAL for exact DfE-authored documents with item-level OGL/compatible permission.
- STA's 2026 KS2 copyright report expressly applies OGL v3.0 to Crown-copyright material except listed components and prescribes attribution. It identifies third-party extracts and credited images in English reading papers; it states no third-party material in the specified 2026 mathematics and English grammar/punctuation/spelling tests. Findings are limited to the 2026 KS2 series.
- Assessment materials are HOLD OUT of the training pool by default to protect evaluation integrity, even where rights permit reuse. If ever used, keep them in a separate evaluation/reference manifest with year/series provenance and strict contamination controls.
- No curriculum/test files downloaded, sampled, processed, approved or split-assigned; no permissions or registrations sought.
- Sources and detailed findings: docs/dataset-england-national-curriculum-assessment-rights-audit-2027-01-01.md.


## 360. The National Archives Discovery catalogue and API — 2027-01-01

- Discovery describes 37m+ catalogue descriptions from The National Archives and 2,500+ contributing repositories; descriptions are multi-source metadata, not full text of digitised records. Platform-wide Crown/OGL language does not establish rights for every contributed description.
- Discovery API terms require access contact and explicitly prohibit caching/storing API-returned content. Current API-specific guidance says 3,000 calls/day and at most one request/second; broader website automation policy separately says 3,000 requests/5 minutes, requires an identifying User-Agent and robots.txt compliance. Do not conflate these limits. API responses are EXCLUDED from a persistent training corpus under the published no-store term.
- General catalogue descriptions are HOLD pending provenance, item-level licence and current export/retention route. Descriptions proven to be Crown/OGL or submitted under the documented Manage Your Collections OGL arrangement are CONDITIONAL by record/collection, with personal/third-party screening.
- Digitised archival record copies are HOLD/EXCLUDE from commercial training absent separate rights: TNA's copyright guidance limits downloaded copies to non-commercial private study/research or education, and underlying works may remain third-party copyright even if public records.
- CSV export limits are inconsistent across reviewed contexts: March 2025 FOI says up to 10,000 search results; current search-help page describes export for result sets under 1,000. Do not infer a bulk route or use a limit until current terms are clarified.
- No API call, catalogue export, archival record/image download, access request, email, licence acceptance or permission request; no source approval or split assignment. Detailed evidence in docs/dataset-uk-legal-archival-text-discovery-2026-12-31.md.


## 361. World Bank Open Knowledge Repository and OECD written publications — 2027-01-01

- World Bank OKR is CONDITIONAL by exact work/component. Only individually verified CC BY 4.0 or CC BY 3.0 IGO works may proceed to further screening; NC and NC-ND works are excluded under current project policy. Preserve exact IGO licence identity, full attribution fields, translation/adaptation notices and third-party component exclusions.
- OECD written publications are CONDITIONAL by publication date and exact copyright page. Post-1 July 2024 items may use the CC BY 4.0 default only where the individual notice confirms it; pre-policy material requires verification of sole OECD ownership and applicable terms/attribution. Third-party components, data, multimedia, logos and branding are outside the written-text clearance.
- No repository-wide licence is inferred for either source. No source is approved, acquired, sampled, processed or split-assigned. Detailed evidence and gates: docs/dataset-worldbank-oecd-open-text-audit-2027-01-01.md.


## 362. Our World in Data written content and chart data — 2027-01-01

- OWID-authored articles/data insights are CONDITIONAL by individual page, author, applicable CC BY notice, attribution and embedded third-party content. The FAQ's prior-approval wording for material edits must be reconciled with the broad CC BY statement before any acquisition/transformation.
- Underlying chart data is HOLD by default because most series are supplied by third parties. Review each provider's rights independently; OWID-created/processed data still needs item-level metadata and attribution checks. Respect documented non-redistributable responses.
- Current OWID Grapher source code is not generally reusable without prior written permission and is excluded from this corpus.
- No page, chart, API response or dataset acquired, copied or processed; no source approved or split-assigned. Full audit: docs/dataset-our-world-in-data-rights-audit-2027-01-01.md.

## 363. NLM LitArch Open Access subset — 2027-01-01

- **Disposition: CONDITIONAL by exact file and licence.** Inclusion in the NLM LitArch OA subset is not blanket commercial-training permission. NLM says each work has its own licence terms; its submission guidance explicitly recognises NC and ND restrictions.
- NLM identifies its FTP service as the only permitted automated retrieval route for the OA subset. Its TXT/CSV file list provides title, publisher, publication date, Bookshelf ID, archive path and last-updated time, but not a substitute for per-file rights review.
- Preserve and cross-check XML/PDF licence statements and URIs, BITS/NXML structure, title/version metadata and checksums. Exclude third-party images/components unless separately cleared; screen clinical currency and personal information. U.S. public-domain status does not settle UK territorial treatment.
- No file list, archive, book, XML, PDF, image or data was downloaded or processed; no source approved or split-assigned. Detailed audit: docs/dataset-scholarly-metadata-registries-rights-audit-2027-01-01.md, section 237.

## 364. DfE AI Content Store — 2027-01-01 recheck

- **Disposition: CONDITIONAL.** Live official version 2 licence and terms remain dated 24 September 2026. The store remains in beta; the homepage says content audit coverage reflects updates available through January 2026.
- The homepage lists DfE, Ofsted, STA, EEF and Oak National Academy; the licence page's contributor description additionally names DCMS/i.AI, while the required main-store attribution omits DCMS/i.AI. Preserve the exact required attribution and flag the mismatch for content specifically attributed to DCMS/i.AI.
- API access requires a key through DfE's Find and Use an API process. Terms specify 100 requests/minute, prohibit excessive/aggressive scraping and direct full-export needs to contact the team rather than crawl the API. No key, account, API request, email or export request made.
- Keep original source files, extracted elements, approximately 500-token chunks, downloadable dataset ZIPs and collections as distinct data representations with parent-file lineage. Public pages do not establish an immutable full inventory or stable schema commitment.
- Reading Room remains separate; supplier foreground IP is not cleared by main-store OGL language. Exact project pretraining and checkpoint-distribution scope still requires legal review. No content downloaded, sampled or processed. Detailed recheck: docs/dataset-uk-education-ai-content-store-discovery-2026-12-31.md, section 69.

## 365. Library of Congress Selected Digitized Books and MARC Open Access — 2027-01-01

- **Selected Digitized Books: CONDITIONAL candidate for bounded item-verified text.** The named collection and LC Labs package explicitly state the books are public domain and free to use/reuse. Do not generalise this to all LoC collections or datasets. Preserve the collection notice and item-level rights advisory; foreign works, translations/editions, third-party components and UK territorial status require review.
- The LC Labs README v1.1 (2024-04-17) describes a historical package snapshot with 90,414 books, 166,218 TXT/JSON files and 1,894 metadata records without text as of 2022-09-27; the metadata snapshot dates to 2022-08-26 and the growing collection is not fully represented. Curated selection bias and OCR quality must be measured.
- The loc.gov JSON/YAML API is a metadata/discovery route, no API key required, rate-limited and capped at 100,000 search results; API access does not license linked objects.
- **MARC Open Access / MDSConnect: HOLD for commercial-capable training.** Nearly 25 million 2016 retrospective records are offered in UTF-8/XML primarily for research and development, but the page does not state an explicit commercial-training licence. 'Open Access' in the product name is not itself a reuse grant.
- No package, book, text, image, metadata, MARC file or API response downloaded or sampled; no source approved or split-assigned. Detailed audit: docs/dataset-literature-scholarly-uk-public-records-2026-12-31.md, section 30.

## 366. Europeana metadata and digital-object rights taxonomy — 2027-01-01 recheck

- **Metadata: CONDITIONAL under CC0 1.0.** Europeana's Terms apply CC0 to metadata on europeana.eu. Its separate goodwill guidelines request attribution to source institutions and aggregators, disclosure of modifications, same-terms sharing of metadata improvements, and an update mechanism because metadata is dynamic.
- **Digital objects: item-by-item.** Use exact `edm:rights` plus provider rights evidence. CC0 and verified PDM are potential routes; CC BY conditional; CC BY-SA HOLD pending legal interpretation of model training/weights and ShareAlike; NC excluded; ND excluded for transformative processing absent legal clearance. RSC statements are not licences and do not grant general reuse: InC, InC-EDU, NoC-NC, NoC-OKLR, orphan and unknown statuses remain HOLD absent a separate legal basis.
- Europeana says providers supply rights information, it does not own underlying works and cannot guarantee all provider rights data is correct. Missing `edm:rights` requires separate legal/provider review. Blog/exhibition text is separately CC BY-SA unless stated otherwise; images/media carry individual rights.
- No API call, account/key, metadata export, scrape, object download, sample or permission request; no source approved or split-assigned. Full audit: docs/dataset-literature-scholarly-uk-public-records-2026-12-31.md, section 31.


## 367. Open Library catalogue metadata and Internet Archive digitised books — 2027-01-01

- Open Library catalogue metadata is **CONDITIONAL, metadata-only**. Its FAQ says library donors dedicated catalogue data to the public domain and new contributions are requested under CC0 1.0. Its separate licensing page warns that existing rights issues may remain in contributions and jurisdictions; do not infer blanket clearance for all imported fields or user-generated text.
- Open Library's monthly dumps are the documented bulk route and contain separate bibliographic, historical, ratings, reading-log, lists, cover-metadata and other record classes. Keep a narrow bibliographic allowlist; exclude reading activity, ratings, profiles, lists, covers and personal data. APIs are for human-centred discovery and explicitly not a bulk backend.
- Internet Archive full-text books, scans, OCR and lending-library files are separate from catalogue metadata. Controlled digital lending or public reading access is not a training licence. Require item-specific UK rights review and exclude uncleared third-party components, translations and uploads.
- U.S. Copyright Office summary of *Hachette v. Internet Archive* records a Second Circuit ruling against the fair-use defence for the challenged full-book lending; this is U.S. law, not a UK determination or a blanket decision on every item.
- No API call, dump download, book/scan/OCR access, sample, account registration, contact, licence acceptance or permission request. No source approved or split-assigned. Detailed evidence: docs/dataset-open-library-and-internet-archive-rights-audit-2027-01-01.md.


## 368. HathiTrust Digital Library and HathiTrust Research Center — 2027-01-01

- HathiTrust full-text books are CONDITIONAL only for exact public-domain or explicitly open-licensed items after UK territorial, item-level, vendor/source and third-party component checks. Full-view status and download availability are access controls, not a blanket model-training grant. In-copyright/limited-search-only text is EXCLUDED absent a separate rights-holder grant.
- HTRC public-facing Data Capsule, Analytics Algorithms and Analytics Gateway login were discontinued after 30 September 2026; the transition guide says HTRC will formally close at the end of 2026. The Digital Library remains available for public-domain/open-licensed material under existing restrictions.
- Extracted Features v2.5 is CC BY 4.0 as a derived dataset, but its 18,725,868 April 2025 volume files contain page-level word/POS counts and statistics, not ordinary ordered prose. It includes features from 9,969,251 in-copyright volumes; the dataset licence does not license underlying book text. It is not an LM pretraining corpus.
- No account, membership, API, dataset request, file transfer, book/OCR/EF download, sample, licence acceptance, rights-holder contact or permission request. No source approved or split-assigned. Detailed audit: docs/dataset-hathitrust-and-htrc-rights-audit-2027-01-01.md.


## 369. Europarl, DCEP, TED transcripts and ParaCrawl — 2027-01-01

- **Europarl 1996–2011 — HOLD.** Corpus page describes 21-language sentence-aligned European Parliament proceedings but does not state a clear corpus-wide content licence. EP's general legal notice permits certain EU-owned content reuse under full-item/source conditions and third-party/item-specific exceptions; it does not prove the rights chain for every extracted sentence/translation.
- **DCEP — HOLD for intended commercial-capable model use.** EP-specific terms say the data are EP property and cede non-exclusive rights free of charge worldwide for research purposes, with source/ownership attribution. No general commercial-capable training grant established. Software EUPL terms are separate from text rights.
- **TED transcripts/talks/translations — EXCLUDE absent separate written AI/ML licence.** Current TED Terms exclude incorporation into research datasets and AI/ML development, training, evaluation, fine-tuning or operation absent a separate written agreement, including non-commercial/academic research.
- **ParaCrawl — HOLD/EXCLUDE underlying text.** CC0 applies to packaging only; ParaCrawl explicitly disclaims ownership of extracted text and operates a notice-and-takedown policy. Underlying source rights remain unverified.
- No corpus, transcript, media, API or sample accessed/downloaded; no account, licence acceptance, permission request or rights-holder contact. No source approved or split-assigned. Full audit: docs/dataset-europarl-dcep-ted-paracrawl-rights-audit-2027-01-01.md.


## 370. DGT-Acquis and JRC-Acquis multilingual legal corpora — 2027-01-01

- **DGT-Acquis — CONDITIONAL, high-priority candidate.** Official JRC page identifies Commission-owned OJ corpora from mid-2004 to end-2011 in up to 23 languages. Specific terms grant non-exclusive, free, worldwide rights for all uses complying with Commission Decision 2011/833/EU. That Decision generally permits commercial/non-commercial reuse with source acknowledgement/no distortion but excludes records the Commission cannot license due to third-party IP and requires personal-data compliance. Preserve exact CELEX/document/source URL, OJ series, language, date and paragraph alignment lineage. Package levels: original 81 GB; Formex 9 GB; text 5 GB; paragraph-level 3 GB/4,900,254 segments (published page figures, not fresh measurements). No acquisition approved; paragraph-level pilot only after explicit approval.
- **JRC-Acquis — HOLD for commercial-capable training.** Separate corpus and rights terms: OP manages distribution rights and agreed non-commercial research-partner use; the page's public-domain and Commission Decision references do not establish an unambiguous commercial training grant for the aligned package. Version 3.0 reports 22 languages, 463,792 texts, about 1.056 billion words and 4.35m aligned documents. It is an approximate, non-authoritative selection; preliminary translations and title-only translation cases were filtered automatically without manual checking. Deduplicate 2004–2006 overlap with DGT-Acquis via CELEX IDs.
- **EuroVoc — EXCLUDE pending separate written OP permission.** JRC page says use/dissemination requires prior written permission and commercial licence contact.
- No corpus/language package/TIFF/XML/text/sample/API response downloaded or processed; no contact, licence acceptance, permission request or account action. No source approved or split-assigned. Detailed audit: docs/dataset-dgt-acquis-and-jrc-acquis-rights-audit-2027-01-01.md.


## 371. DGT-TM, EAC-TM and ECDC-TM translation memories — 2027-01-01

- **DGT-TM — CONDITIONAL.** Commission-owned database with a non-exclusive, free, worldwide grant for all uses complying with Decision 2011/833/EU. 24 languages; derived from EURAMIS; most but not all Acquis plus some other documents. TMX UTF-16 LE; English extraction pivot; original source language unknown; sequence may differ from source; duplicates/boilerplate; preprocessing may alter contents; post-DGT-TM-2011 alignments automated. Preserve EUR-Lex NumDoc, release, language and unit alignment. Auxiliary translation resource, not long-form prose.
- **EAC-TM — HOLD.** 2012 Forms Data and Reference Data in separate UTF-8 TMX files; source content is electronic forms and reference values; translations were produced by National Agency staff. Page says Commission copyright notice applies but does not document contributor rights assignment/sublicensing. Verify source form ownership and translation rights before any use.
- **ECDC-TM — CONDITIONAL.** Dedicated EU/ECDC Terms of Use grant worldwide, royalty-free, perpetual, non-exclusive commercial and non-commercial use/reuse and modifications, with copyright/no-warranty retention for unmodified distributions and no endorsement by owner name. 25 languages; October 2012; 3.7 MB package. Verify segments for third-party/personal data and pin exact terms. Separate English full-text package is not assumed to be covered by TM licence.
- All three are fragmented translation units; preserve pair alignment and keep separate from long-form prose. No TMX, source text, stats, parsebank, software or sample downloaded or processed; no licence accepted, contact or permission request. No source approved or split-assigned. Full audit: docs/dataset-dgt-eac-ecdc-translation-memory-rights-audit-2027-01-01.md.



## 372. Justice Laws Website and Canadian federal legislative XML — 2027-01-01

- **Justice Laws federal Acts and Regulations XML — CONDITIONAL, high-priority bounded legal-text candidate.** Reproduction of Federal Law Order (SI/97-5) permits reproduction of federal enactments/consolidations without charge or permission, subject to accuracy and no representation as official; Open Government Portal separately records XML index/bulk resources under OGL Canada 2.0, which expressly permits commercial reuse and adaptation with attribution. Keep these rights bases distinct; obtain legal review of the intended ML training, copying and downstream model/weight distribution scope.
- Preserve federal-only scope, English/French language IDs, instrument IDs, source commit, current-to/last-amended dates, in-force status and amendment lineage. Website FAQ says generally updated every two weeks; current-to is not last-amended date. Annual statutes before 2001 and appropriation Acts are coverage gaps in the consolidated database; point-in-time collections have limited date coverage.
- Exclude or individually reconcile stale provincial court-rule files in the repository's `Court/` material; issue #10 records 44 files left behind after the live website stopped publishing the relevant consolidations. Exclude non-legislative assets, personal data, third-party material, provincial/territorial law, unverified case-law, and point-in-time/repealed material from a current-law pool.
- No repository clone, XML/API/FTP access, download, sample, inventory, permission request, licence acceptance, acquisition, processing or split assignment. No source approved. Full audit: docs/dataset-canada-justice-laws-xml-rights-audit-2027-01-01.md.


## 373. Supreme Court of Canada judgments and reasons — 2027-01-01

- **SCC judicial decisions and reasons — CONDITIONAL, high-priority item-level candidate.** The Court's own Terms explicitly place decisions/reasons within the Reproduction of Federal Law Order, allowing reproduction without charge or permission subject to due diligence for accuracy and no representation as an official version. The Order does not expressly resolve ML training/downstream model-weight scope; legal review remains required.
- Exclude headnotes, captions, paragraph numbers, editorial citation lists, Cases in Brief, Bulletins of Proceedings, news releases, third-party materials, photographs not Court-owned, webcasts/audio, and party-filed case-record documents. The Court says these are outside the Order or subject to separate restrictions; commercial reuse of editorial material generally requires prior written permission.
- Official S.C.R. versions are authoritative; interim electronic versions may contain computer-generated errors/discrepancies. Preserve neutral citation, docket, date, language, source URL and version lineage. The Court's public service provides HTML/PDF; historic Lexum bulk access was described as provider-arranged, not a public self-service export. No contact/request authorised.
- Refugee Law Lab SCC bulk repackaging is CC BY-NC 4.0 and EXCLUDED under the project's commercial-training-compatible policy; do not use it as a shortcut to the upstream Court text.
- No records request, Lexum contact, API/scrape/download, sample, licence acceptance, permission request, acquisition, processing or split assignment. No source approved. Full audit: docs/dataset-canada-supreme-court-judgments-rights-audit-2027-01-01.md.


## 374. U.S. Congressional Record (daily and bound editions) — 2027-01-01

- **Daily Congressional Record — CONDITIONAL, specialist source.** GovInfo's collection-specific help page states that, except for copyrighted articles, there are no restrictions on republication of material from the Congressional Record. GovInfo's general copyright notice warns that embedded third-party material is not cleared by publication in a government document. 17 U.S.C. §105 applies to qualifying U.S. Government works; this is not a blanket clearance of every item or a worldwide public-domain rule. Legal review required for ML training, downstream weights and UK/international scope.
- GovInfo's daily collection contains Vol. 140 (1994) to present; usually updated daily while Congress is in session; ASCII and PDF available. The Record began in 1873, with pre-1873 material in separate series. Daily issue date means proceedings-recorded date, not necessarily delivery date.
- Four sections: Daily Digest, House, Senate and Extension of Remarks. House/Senate contain both floor speech and member-inserted/appended text; Extensions contain tributes/statements/supplementary material. House section includes quarterly registered-lobbyist lists. Exclude Extensions, member insertions of uncertain origin, copyrighted articles, third-party content and lobbyist lists by default. Daily Digest is a separately authored summary and should not be mixed with verbatim proceedings.
- Bound Edition is distinct: repaginated/re-indexed and somewhat edited/revised/rearranged; digitised volumes 144 (1998) and prior. Keep daily and bound editions separate with edition/version metadata.
- GovInfo provides predictable package/granule IDs and metadata (publication date, language, Congress, session, section, type, branch, government author, volume, issue, etc.). Its published bulk XML list does not include CREC. Daily ASCII/HTML/PDF availability is not a verified bulk XML export; API requires api.data.gov key. No API key requested.
- Political/institutional language is specialist and not representative general conversation. No complete corpus count/size/token count established. No API, scrape, download, sample, acquisition, processing, split assignment or training. No source approved. Full audit: docs/dataset-us-congressional-record-rights-audit-2027-01-01.md.


## 375. U.S. Congressional Research Service (CRS) Reports — 2027-01-01

- **CRS Reports — CONDITIONAL, high-priority long-form research candidate.** 2 U.S.C. §166a requires a public CRS Reports website and an index that is comprehensive, contemporaneously updated, structured and downloadable, including in bulk. The mandatory report notice states CRS Reports are U.S. Government works not subject to copyright protection in the United States and may be reproduced/distributed in full without CRS permission. It expressly warns that reports may contain copyrighted images or third-party material requiring separate permission. The statute does not establish worldwide public-domain status or explicitly resolve ML training/model-weight distribution.
- Keep only CRS Reports under §166a; do not conflate with the wider Congress.gov CRS Products collection (testimony, infographics and other products). Congress.gov API provides `/crsreport` and `/crsreport/{reportNumber}`; requires api.data.gov key, not requested. Verify bulk structured index and full report-text route, historical coverage and pagination before acquisition.
- Preserve report number/title/release date/update/archive status/version/URL/metadata; keep updated and archived editions separate. Exclude third-party images, charts, maps, reproduced documents and quoted full-text components unless independently cleared. The report's statutory notice is U.S.-territory specific; legal review needed for UK/international use and intended ML workflow.
- No API call/key, index/report download, sample, scrape, third-party repository use, permission request, licence acceptance, acquisition, processing or split assignment. No source approved. Full audit: docs/dataset-us-crs-reports-rights-audit-2027-01-01.md.


## 376. U.S. Supreme Court — United States Reports — 2027-01-01

- **Official Supreme Court opinions — CONDITIONAL, high-priority legal-text candidate.** The United States Reports are the official publication of Supreme Court opinions. GovInfo's general notice and 17 U.S.C. §105 provide U.S. Government-work public-domain evidence, but no global public-domain conclusion; ML training, downstream model/weight distribution and UK/international treatment need legal review.
- Exclude Reporter-prepared syllabi, headnotes, indices, tables, memorials, statistical matter and other editorial apparatus unless separately cleared. Exclude non-Supreme-Court opinions in volumes 2–4 (Pennsylvania, U.S. Court of Appeals and U.S. Circuit Court); volume 1 is Pennsylvania-only and not in the collection. Early volumes were privately published by the reporter; preserve reporter and edition provenance.
- Keep slip opinions, preliminary prints and bound volumes distinct. SupremeCourt.gov currently lists preliminary prints through volume 609 and bound volumes through 587; GovInfo help says volumes 2–586, while GPO's 2025 historic-release article describes GovInfo historic volumes 2–501 and Court-site volumes 502 onward. Resolve this official-source boundary conflict against actual package inventory before acquisition.
- GPO's 2025 release says 28,430+ cases in its historic 1790–1991 release; not a current whole-corpus count. GovInfo full-volume text/PDF and opinion granules available. FLITE bulk dataset has 7,407 decisions (vols. 300–422, 1937–1975) but is explicitly a finding aid, not official, and authenticity/completeness are not guaranteed; exclude as canonical text.
- No PDF/text/bulk download, API, scrape, sample, rights request, licence acceptance, acquisition, processing or split assignment. No source approved. Full audit: docs/dataset-us-supreme-court-reports-rights-audit-2027-01-01.md.


## 377. U.S. Government Accountability Office (GAO) reports — 2027-01-01

- **GAO-authored, publicly released, unclassified report text — CONDITIONAL, high-priority long-form research candidate.** GAO's official copyright notice says GAO products and website information are not protected by U.S. copyright and may be copied/distributed in full without GAO permission; GAO requests attribution. Embedded third-party images/material and identifiable-person imagery remain subject to separate rights/privacy review. This U.S.-law statement does not resolve UK/international treatment or ML training, transformation and downstream model/weight distribution.
- Limit any future scope to GAO-authored report text; keep testimony, correspondence, Comptroller General decisions, short-form products, recommendations databases and other genres separate. Exclude restricted/classified content, third-party components and personal data. Preserve report number, product type, publication/public-release dates, version and canonical representation; treat accessible HTML/PDF and GovInfo ASCII as linked renditions, not duplicate examples.
- GAO provides report-level HTML/PDF and an RSS discovery feed. GovInfo's GAO archive covers all publicly released reports FY1995–September 2008, approximately 85% of FY1994 and 3% of FY1993; it is a historical archive and also mixes other product types. No current comprehensive bulk full-text route, complete inventory, corpus count or token count established. UK/international and ML/downstream-weight scope require legal review.
- No API/RSS access, account, request, contact, report/PDF/HTML/archive/sample download, acquisition, processing, approval or split assignment. No source approved. Full audit: docs/dataset-us-gao-reports-rights-audit-2027-01-01.md.


## 378. UK National Audit Office (NAO) publications — 2027-01-01

- **NAO-owned publication corpus — HOLD; no corpus approved.** The NAO's copyright statement permits only specified non-commercial uses of NAO-owned material and requires express and direct permission for other/commercial uses. Do not include NAO-copyright reports in a commercial-capable training corpus absent a separate grant expressly covering the intended ML use and downstream distribution.
- The estate is mixed-rights. Individual publications expressly marked Crown copyright/OGL v3.0 may be **CONDITIONAL item-level candidates**, but only for the Crown-owned portions licensed under OGL. Example: the 2021 Main Supply Estimate has an OGL v3.0 notice; a 2026 report on British Steel has an NAO copyright notice. Never infer OGL status from publisher identity or website availability.
- Parliamentary copyright may need a Click-Use licence. Third-party images, charts, maps, photographs, quoted works and datasets are not cleared by the surrounding report's notice. Exclude personal data and identifiable-person content absent separate lawful basis/rights assessment. Preserve exact file-level rights notice, report/version, publisher, date, format and component lineage.
- Individual PDF/HTML/ePub downloads and a Publication Scheme exist, but no comprehensive bulk full-text route, complete machine-readable inventory or stable snapshot mechanism was established. No FOI request, contact, report download, permission request, acquisition, processing or split assignment. Full audit: docs/dataset-uk-national-audit-office-rights-audit-2027-01-01.md.


## 379. UK Climate Change Committee (CCC) publications — 2027-01-01

- **CCC-authored website text — CONDITIONAL, high-priority UK climate-policy and technical explanatory-text candidate.** The CCC's copyright page expressly licenses website material under OGL v3.0 unless otherwise stated and permits accurate reproduction of material other than logos and photography. OGL permits commercial reuse/adaptation subject to attribution and exclusions. CCC reserves rights in all photography/images; third-party material is not cleared by CCC's permission.
- Candidate scope: original CCC-authored statutory progress reports, carbon-budget advice, adaptation reports and monitoring frameworks whose exact content is covered by the OGL notice. Separate or exclude external supplier/commissioned supporting research, third-party quotations, charts, photographs, maps, datasets and personal data. A CCC-hosted data file does not establish rights in underlying data.
- Publication pages provide HTML/PDF and linked supporting documents; some online HTML omits footnotes present in the PDF. Treat formats as linked renditions of one publication. A long-running paginated catalogue exists, but no complete bulk full-text export, public API, machine-readable inventory or corpus size was established. Pin exact report/version/notice and test extraction before any pilot.
- No catalogue export, API, report/PDF/HTML/chart/data download, sample, permission request, acquisition, processing or split assignment. No source approved. Full audit: docs/dataset-uk-climate-change-committee-rights-audit-2027-01-01.md.


## 380. UK Office for Budget Responsibility (OBR) publications — 2027-01-01

- **OBR-authored website information — CONDITIONAL, high-priority UK macroeconomic and public-finance text candidate.** OBR's copyright page expressly licenses website information under OGL, excluding logos. Recent reports independently carry Crown copyright/OGL v3.0 notices and third-party-rights warnings. Preserve exact item-level notices and attribution; exclude third-party material, logos, personal data and content with a different licence.
- Candidate narrative classes: Economic and Fiscal Outlooks, Fiscal Risks and Sustainability, Forecast Evaluation Reports, Welfare Trends, Monthly Public Finance releases, methodology, guides and explainers. Structured class: chart/table workbooks, detailed forecast tables, forecast-revisions/policy-risk databases and historical public-finance data. Do not flatten spreadsheets into prose or mix structured observations with narrative examples.
- Forecasts are point-in-time vintages. Preserve report date, data cut-off, policy baseline, assumptions, time horizon, and outturn/estimate/forecast status; keep vintages separate and link each workbook to its report/chapter. Preserve external input sources such as ONS, HM Treasury and market data.
- OBR pages expose substantial reports and structured downloads, including an EFO archive extending back at least to 2010 and a historical public-finances database spanning 300 years. No complete bulk narrative export, stable full-text API, complete machine-readable inventory, total corpus count or token count established. No report/data/sample downloaded or processed. Full audit: docs/dataset-uk-office-for-budget-responsibility-rights-audit-2027-01-01.md.


## 381. IMF current policy and statistical-data terms recheck (follow-up to section 96) — 2027-01-01

- **IMF-authored publications and website text — EXCLUDE absent explicit permission for LLM training.** The current IMF Copyright and Usage policy expressly says IMF Content/Sites may not be used to train LLMs without explicit permission. Ordinary content use is personal/non-commercial; systematic copying/downloading and substantial reuse require written permission, and automated bulk download is prohibited without explicit permission.
- **IMF statistical data — HOLD for training.** Separate terms permit specified data extraction, copying, derivative works and distribution with attribution/integrity conditions, but potential commercial reuse requires permission and the general terms continue to apply. The data carve-out is not an explicit LLM-training grant. Keep structured data separate from narrative text.
- Exclude third-party material unless independently cleared. eLibrary free access, metadata, individual PDF/ePub downloads and its publication archive do not create training rights or establish a permitted bulk full-text export. The reviewed sources did not establish a reproducible English-only snapshot, complete machine-readable text inventory or corpus/token count.
- No account, API, download, scrape, export, sample, contact, permission request, licence acceptance, acquisition, processing or split assignment. No source approved. Follow-up evidence is incorporated into docs/dataset-un-imf-wto-rights-audit-2027-01-01.md, section 96; the original UN/IMF/WTO audit remains the canonical source document.


## 382. UK Health and Safety Executive (HSE) publications and research text — 2027-01-01

- **HSE-authored Crown/OGL text — CONDITIONAL, high-priority UK technical and explanatory-text candidate.** HSE's copyright page expressly licenses Crown-owned website and print-product information under OGL. Its science/research FAQ says most HSE-authored publications are Crown copyright/OGL; HSE Research Reports and Insight Research are open access; HSE-led peer-reviewed papers are CC BY where the publisher offers that route.
- Apply exact item-level checks. HSE Books says the majority of products can be reused under OGL, but the Law Poster suite and Accident Book are not licensed for third-party reuse. Some multimedia/consortium films are owned by third parties; exclude HSE logo, third-party images/illustrations, non-Crown components and personal data.
- Separate website explanatory text, research reports, Insight Research, guidance/ACOP publications, peer-reviewed articles and catalogue metadata. Do not infer full-text rights from catalogue presence or TSO website access terms. Preserve report reference, author/funder, edition, revision, date, ISBN/DOI, exact licence notice and linked-rendition lineage.
- HSE publishes annual research-publication lists and selected publication catalogues, but no complete machine-readable full-text inventory, stable bulk text route, complete English-only snapshot, corpus count or token count was established. ML training, model weights and downstream distribution under OGL/CC BY require qualified legal review.
- No catalogue export, API, report/PDF/HTML download, sample, contact, permission request, licence acceptance, acquisition, processing or split assignment. No source approved. Full audit: docs/dataset-uk-health-safety-executive-rights-audit-2027-01-01.md.


## 383. UK Food Standards Agency (FSA) publications, research and data — 2027-01-01

- **FSA-authored/Crown-owned explanatory text and individual reports — CONDITIONAL, high-priority UK public-sector research-text candidates.** food.gov.uk states that site material is Crown copyright unless otherwise indicated; reviewed individual FSA publications display OGL v3.0 notices except where stated, with third-party material requiring separate permission. FSA Link separately states OGL reuse for its website information excluding logos/images.
- **Research and Evidence platform — conditional by individual work.** Platform presence or FSA commissioning does not establish ownership. Verify the document's named copyright holder and exact licence; some FSA-hosted reports identify a contractor such as Fera Science Ltd. as copyright holder and restrict reproduction.
- **FSA Data Catalog — separate structured-data class, not a prose corpus.** Each dataset page has its own licence, issue/modified date and downloadable resources. Do not infer a dataset licence from the catalogue or transfer it to linked works. Keep survey microdata, complaints/incident records, staff/operational records and potentially identifying data out of the language-text corpus pending independent privacy/confidentiality review.
- Food Hygiene Ratings information/services have OGL terms, but FSA/FHRS logos and imagery are separately protected; preserve current-rating/update-date semantics and avoid misleading representation. Exclude logos, stock photography, third-party images/media and non-FSA-owned works without a compatible item-level grant.
- No complete machine-readable narrative inventory, stable bulk full-text export, complete English-only snapshot, corpus count or token count was established. Preserve author, copyright holder, commissioning/funding body, exact notice/version, attribution, report reference, DOI/ISBN, edition/revision, date and HTML/PDF rendition lineage. OGL's application to the project's ML training, weights and downstream distribution requires qualified legal review.
- No account, API, catalogue export, dataset/report/PDF/HTML download, sample, contact, permission request, licence acceptance, acquisition, processing or split assignment. No source approved. Full audit: docs/dataset-uk-food-standards-agency-rights-audit-2027-01-01.md.


## 384. UK Department for Transport (DfT) research, publications and transport text — 2027-01-01

- **DfT-owned/Crown explanatory and research text — CONDITIONAL, high-priority UK policy/research candidate.** DfT's publication scheme states the department is a Crown body and its content may be reused under OGL. The scheme is a description of information classes, not a complete list of items, and excludes sensitive commercial/personal information, security matters and legal advice.
- DfT publishes research/analysis and road-safety research/statistical reports, but commissions external organisations and says agencies such as Highways England and the Maritime and Coastguard Agency conduct their own research. Verify exact copyright holder, item-level OGL notice, authorship/funding and third-party content; commissioning, hosting or GOV.UK presence alone does not establish Crown ownership.
- Keep STATS19 and other transport datasets separate from narrative. DfT distinguishes a limited open-data subset from fuller variables available under separate controlled arrangements. Any future structured-data consideration must use only the explicitly released open subset and pass separate privacy/disclosure review.
- Exclude third-party charts, photos, maps, quotations, software and appendices unless separately cleared; preserve publication/report ID, author, funder, date, version, methodology, exact licence, attribution and rendition lineage. No complete machine-readable narrative inventory, stable bulk export, complete English snapshot, corpus count or token count was established.
- No account, API, catalogue export, data/report/PDF/HTML download, sample, contact, permission request, licence acceptance, acquisition, processing or split assignment. No source approved. Full audit: docs/dataset-uk-department-for-transport-rights-audit-2027-01-01.md.


## 385. UK devolved executive publications and open-data rights — 2027-01-01

- **Scottish Government — CONDITIONAL.** Its current Guide to Information says material listed in its publication scheme is Crown copyright unless otherwise stated and permits accurate, non-misleading reuse under OGL with source/copyright acknowledgement. The site footer says OGL v3.0 except graphic assets and other stated exceptions.
- **Welsh Government — CONDITIONAL.** The publication scheme states all content is OGL v3.0 except where otherwise stated; it excludes protected, draft and no-longer-readily-available information from routine publication. Hwb is a distinct mixed-rights platform with government, third-party-licensed and stakeholder-submitted content; keep it HOLD pending item-level review.
- **Northern Ireland Office — CONDITIONAL.** Its publication scheme permits reuse of Crown material under OGL excluding Royal Arms and department/agency logos, requires Crown copyright and source-title attribution, and preserves third-party rights.
- **Northern Ireland Executive — CONDITIONAL by exact department/item.** The Executive Office and Department for Communities publish Crown/OGL notices, but department-level notices and exclusions differ. The Communities notice expressly excludes personal data, unpublished/restricted information, logos/crests/Royal Arms and third-party rights the provider cannot license. Do not assume all NI departments share one identical notice.
- **OpenDataNI and Data about Scotland — separate structured-data class.** OpenDataNI says its portal data is OGL; Data about Scotland says most datasets are OGL but some use other licences and the individual dataset page controls. Do not transfer dataset terms to narrative pages, linked reports or images; privacy/disclosure checks remain mandatory.
- Preserve issuing administration, department, author, title, publication/version/date, original language, translation relationship, exact OGL version, attribution, third-party credits, source URL and HTML/PDF lineage. No complete English-only full-text inventory, stable bulk narrative export, corpus count or token count was established.
- No account, API, catalogue export, dataset/report/PDF/HTML download, sample, contact, permission request, licence acceptance, acquisition, processing or split assignment. No source approved. Full audit: docs/dataset-uk-devolved-executive-publications-rights-audit-2027-01-01.md.


### 386. UK Environment Agency publications, research and environmental information
- **Disposition: CONDITIONAL — exact Agency-authored/Crown narrative items with applicable OGL evidence only.** The publication scheme identifies catalogues/research/data routes but is not a blanket licence for every linked item. Verify exact copyright holder, authorship, commissioning relationship and item-level OGL notice.
- Defra Data Services Platform terms state OGL by default unless otherwise indicated, with logos/trademarks excluded and separate service terms possible. The 17 December 2026 Agency FAQ says many low-risk datasets are OGL while Conditional Licence is used for rights/risk constraints; it describes OGL commercial reuse but notes personal data is excluded. Public-register terms distinguish OGL from Conditional Licence classes and identify special internal/personal, one-year and contract-only restrictions.
- Keep structured datasets separate from narrative; public availability/statutory publication does not clear personal data. Third-party OS mapping, Natural England/UKCEH/consultant components, imagery and commissioned research require separate rights-chain checks. No complete bulk narrative inventory or corpus count was established.
- No account/API/export/download/sample/contact/permission/licence acceptance/acquisition/processing/approval/split assignment. Full audit: docs/dataset-uk-environment-agency-rights-audit-2027-01-01.md.


### 387. UK Natural England publications and evidence-catalogue text
- **Disposition: CONDITIONAL — exact Natural England publication text with an applicable OGL v3.0 notice.** The publication scheme and Access to Evidence catalogue are discovery surfaces, not blanket licences. The catalogue includes studies commissioned by Natural England and founding organisations; commissioning/hosting does not itself prove ownership of all text.
- Reviewed publication examples explicitly apply OGL v3.0 to the publication while reserving Natural England photographs for non-commercial use. Capture each publication's copyright page and separate credits; treat bibliographies, annexes, maps and supplements independently.
- Maps/geographic datasets are a separate class: Natural England publishes OGL where possible, but third-party rights may require a Non-Commercial Government Licence or bespoke licence. The guidance says the discontinued Natural England Terms of Use should now be treated as Non-Commercial Government Licence where still referenced. Exclude these restrictive data from the commercial-capable corpus absent a separate grant. The image library is non-commercial only.
- No complete bulk full-text inventory, stable English corpus export, corpus count or token count was established. Full audit: docs/dataset-uk-natural-england-publications-rights-audit-2027-01-01.md.
- No account/API/export/download/sample/contact/permission/licence acceptance/acquisition/processing/approval/split assignment.


### 388. UK Forest Research and Forestry Commission publications
- **Disposition: CONDITIONAL — exact Forest Research/Forestry Commission OGL-covered technical reports, guidance and explanatory publications.** Forest Research's current publications page says most publications are reusable under OGL, excluding logos; third-party-copyright material (including trade-journal content) is excluded. Its Crown Copyright page separately excludes logos/images and requires attribution: “Crown Copyright, courtesy Forestry Commission (date of publication), licensed under the Open Government Licence.”
- Catalogue mixes Forest Research articles/guidance, UK Forestry Standard guidance, Forestry Commission archive publications, journal articles and partner-funded research. Catalogue presence, author affiliation, funding or commissioning is not sufficient proof of rights. Verify copyright page, publisher licence, accepted-manuscript terms, contractor and co-author rights, annexes and third-party figures.
- Keep GIS/spatial and forestry statistics datasets separate. Forestry Commission Open Data portal identifies OGL v3.0 and a specific attribution; dataset-level OS/database rights still need review. data.gov.uk's Forestry Facts & Figures 2020 summary shows “Other Licence” while detailed licence text identifies OGL v3.0, demonstrating metadata inconsistency that must be resolved against authoritative resource evidence.
- No stable bulk full-text export, complete machine-readable rights inventory, complete English snapshot, corpus size or token count was established. Full audit: docs/dataset-uk-forest-research-forestry-commission-rights-audit-2027-01-01.md.
- No account/API/export/download/sample/contact/permission/licence acceptance/acquisition/processing/approval/split assignment.


### 389. UK Met Office publications, data and National Meteorological Library/Archive
- **Disposition: HOLD by default; CONDITIONAL only for exact Met Office-originated content expressly covered by OGL v3.0.** Website terms grant OGL v3.0 for Licensed Content with required attribution “Contains public sector information licensed under the Open Government Licence v3.0”, but exclude underlying web services, different-licence/registered/Datapoint content, paid products, third-party material and identified non-Met Office rights. The terms prohibit robots/spiders/page-scraping/automated copying except APIs provided or expressly authorised by the Met Office.
- Met Office legal policy divides data into Open (OGL), Managed (research/standard/bespoke and potentially charged), and Internal. Background-data rights can prevent release under OGL. Registered PSI Licence and chargeable licences are separate. No data product may be assumed OGL from web presence.
- Library/Archive says Met Office-originated information is Crown/OGL with distinct attribution for published Crown material (last 50 years) and unpublished Crown material (last 125 years). Other-publication material is limited to private study/non-commercial research and one article/chapter per journal issue/book. Digital Library and Archive guide says content is for private use; HOLD the collection pending record-level reconciliation.
- Keep Open structured data separate. Exclude Managed/Internal, reserved/registered/chargeable, private-use-only and third-party content absent a compatible grant. No complete bulk full-text inventory, English snapshot, corpus count or token count established. Full audit: docs/dataset-uk-met-office-publications-data-archive-rights-audit-2027-01-01.md.
- No account/API key/API call/archive visit/catalogue export/download/sample/contact/permission/licence acceptance/registration/payment/acquisition/processing/approval/split assignment.


### 390. UK Marine Management Organisation evidence publications and data
- **Disposition: CONDITIONAL — exact MMO evidence reports with an explicit publication-level OGL notice.** Reviewed reports from 2014, 2016, 2019, 2023–25 permit OGL reuse excluding logos and identified third-party content. MMO reports may be prepared by external consultants/universities; preserve the report-level grant but separately exclude third-party figures, maps, photos, source datasets and quotations. Do not extend the report notice to other contractor outputs.
- Current evidence projects register updated 27 November 2026 covers ongoing projects and completed work from 2012 onward. It points to partnership projects published elsewhere and directs users to contact MMO where a report link is missing. Partnership outputs need publisher-level rights checks. The wider evidence page says evidence reports are published online.
- Older data.gov.uk Evidence Project Register (last updated 21 April 2016) is OGL but stale and marked not planned for updates; not a current complete inventory. MMO Master Data Register is an internal data-management tool containing information procured from public and commercial sources. Marine licensing/fisheries/geospatial records remain separate structured-data candidates with independent privacy, confidentiality, third-party and operational-sensitivity checks.
- No stable bulk full-text export, complete rights-tagged inventory, English snapshot, corpus count or token count established. Full audit: docs/dataset-uk-marine-management-organisation-evidence-rights-audit-2027-01-01.md.
- No account/API/export/download/sample/contact/permission/licence acceptance/acquisition/processing/approval/split assignment.


### 391. UK Cefas publications and marine-science data
- **Disposition: CONDITIONAL — separate OGL publication and structured-data tracks.** Cefas Data Archive Centre says published Data Portal records are OGL; Data Hub terms specify OGL v3.0 unless metadata says otherwise, worldwide/royalty-free/perpetual/non-exclusive, allowing commercial reuse with a detailed Crown/Cefas attribution. Exclusions include personal data, non-published/non-authorised disclosures, third-party rights, logos/crests/Royal Arms and other IP.
- October 2026 Science Data Management Policy CPP011 v4.3 states publicly funded data should be OGL by default unless an exception is reviewed; sensitive, personal, commercial and licensed data require auditable controls. It requires owner, quality, unique ID, lineage, metadata and machine-readable formats.
- Publications catalogue includes reports and journal papers; examples show mixed terms. 2021/2023/2024 reports carry OGL v3.0, but 2018 PREMIAM and a 2013 Science Series report are limited to non-commercial research/private study/internal circulation and are excluded under current project policy. Journal/partner/contractor outputs require exact publisher/rights-chain review.
- WaveNet expressly classifies records as OGL, non-commercial-only, or visualisation-only (no download); its sources include public and private providers, including Met Office forecast model data. Only exact OGL-class records may be considered. Keep all structured data separate from prose.
- No complete rights-tagged machine-readable publication inventory, bulk text export, English snapshot, corpus size or token count established. Full audit: docs/dataset-uk-cefas-publications-and-data-rights-audit-2027-01-01.md.
- No account/API/portal search/export/download/publication download/sample/contact/permission/licence acceptance/acquisition/processing/approval/split assignment.


### 392. UK British Geological Survey (BGS) publications and geoscience data
- **Disposition: HOLD by default; CONDITIONAL only for exact OpenGeoscience records expressly under OGL.** BGS is part of UKRI; BGS states copyright in materials derived from its work vests in UKRI. General BGS publication/content permission is non-commercial private study/research/education only; commercial use requires prior written permission. Commercial use includes direct/indirect monetary advantage and includes government organisations/contractors.
- OpenGeoscience products may use OGL, BGS Open Licence, BGS Non-Commercial Use Licence or BGS Viewer Licence; product-page terms control. OGL attribution: “Contains British Geological Survey materials © UKRI [year]”. BGS Open Licence details were inaccessible in this review and remain HOLD pending full terms.
- BGS Non-Commercial Use Licence permits AI/ML analysis only for user's interpretation; without separate permission it prohibits sharing models developed with the data, training/fine-tuning/pre-training models accessible to third parties, or submitting data to hosted AI services that may retain it for training. Exclude under current commercial-capable training policy.
- BGS digital data licences expressly give no authorisation for any AI/ML use, including reference training, unless stated in the agreement or separately authorised in writing. Ordinary licensed data therefore EXCLUDE from AI/ML. API policy says APIs are not intended for whole-dataset bulk download and may be rate-limited.
- Third-party/OS map components may carry separate non-commercial/revocable terms; exclude unresolved components. No complete rights-tagged publication inventory, bulk text export, English snapshot, corpus count or token count established. Full audit: docs/dataset-uk-british-geological-survey-rights-audit-2027-01-01.md.
- No account/API/data search/export/download/sample/contact/permission/licence acceptance/registration/payment/acquisition/processing/approval/split assignment.


### 393. UK Centre for Ecology & Hydrology (UKCEH) publications and environmental data
- **Disposition: CONDITIONAL — separate EIDC structured-data and publication tracks.** EIDC OGL v3 records require attribution “Contains data supplied by UK Centre for Ecology & Hydrology”, all metadata copyright notices, DOI/key-publication citations and any other acknowledgements. EIDC deposit agreement defaults to OGL unless the item is an information product, third-party/contract terms preclude it, or depositor selects CC BY 4.0. Depositor is responsible for licence choice and IPR authority; grant-funded IPR normally rests with PI/grant-holder employer subject to grant terms.
- Standard click-through licence is not an open commercial licence: personal/internal use, non-transferable/non-sublicensable, data may not be placed online or distributed, and derived products cannot yield financial gain unless a UKCEH value-added reseller agreement permits. It permits dissemination of publications/reports based on the data but does not grant raw data distribution. HOLD such records absent explicit separate rights.
- Information products have product-specific commercial/non-commercial/academic licences; free academic access is not commercial or ML permission. NORA full-text access does not itself establish CC BY/OGL; check article/version/publisher terms. Archive holds 40,000+ books/reports/theses/maps and about 900 journal titles; restricted/confidential contract reports require written approval by customer and/or nominated UKCEH author.
- No complete rights-tagged full-text inventory, complete English snapshot, stable bulk text export, corpus count or token count established. Full audit: docs/dataset-uk-ukceh-publications-and-data-rights-audit-2027-01-01.md.
- No account/EIDC login/search/export/API/download/publication download/sample/contact/permission/licence acceptance/information-product quote/acquisition/processing/approval/split assignment.


### 394. UK Joint Nature Conservation Committee (JNCC) publications and biodiversity data
- **Disposition: CONDITIONAL — exact record-level open-licence evidence only; separate structured-data and narrative tracks.** JNCC Open Data Policy v1 (May 2018; HTML last updated 29 May 2018) is an internal staff policy and expressly says it does not constitute terms for reuse of any specific data. JNCC is not a Crown body; it is covered by normal copyright. Do not infer Crown copyright/OGL from public-body status.
- Exact JNCC datasets with OGL v3.0 or another compatible open licence are conditional, provided JNCC/depositor authority, record metadata, attribution, copyright/database-right statement and third-party rights are established. Standard attribution example: “Contains Joint Nature Conservation Committee data © copyright and database right [year]”; exact record and third-party attributions control. Policy requires third-party provenance/licence records and prohibits relicensing more permissively than upstream rights.
- JNCC Report 764 (Apr 2024) states OGL v3.0 unless otherwise stated and warns images may not be JNCC copyright. JNCC Annual Report and Accounts 2022–23 also OGL v3.0 except where otherwise stated, with separate third-party permissions. Resource Hub discovery/download/reuse statement is not a blanket licence. Journal/commissioned/partner outputs need item/version/publisher/contract checks.
- Material safeguards: personal data must be redacted/aggregated/pseudonymised absent legal basis; sensitive species/habitat/geological location data must not be disclosed where it could cause ecological harm absent a favourable risk/public-interest assessment; confidentiality and volunteer/provider conditions apply. Redact sensitive subsets where feasible.
- JNCC Open Data page (28 Jun 2019) reported 1,300+ datasets through data.gov.uk and an inventory of all assets held/maintained; this count is historical and not a current inventory. Other portals include NBN Atlas/OSPAR; exact record licences remain controlling. No current rights-tagged full-text inventory, stable bulk narrative export or corpus count established. Full audit: docs/dataset-uk-joint-nature-conservation-committee-rights-audit-2027-01-01.md.
- No account/search/export/API/portal access/download/sample/contact/permission/licence acceptance/acquisition/processing/approval/split assignment.


### 395. Wales Natural Resources Wales (NRW) publications and environmental data
- **Disposition: CONDITIONAL — exact NRW-authored OGL and record-level open data only.** NRW Terms and Conditions state webpages and documents produced/authored by NRW are OGL; third-party information hosted/linked on the site is not OGL. Copyright page says website information is OGL unless otherwise indicated, excluding logos and third-party copyright. Attribution required: “Contains Natural Resources Wales information © Natural Resources Wales and Database Right. All rights reserved.” Accurate, non-misleading reproduction required.
- NRW access page distinguishes open data (OGL; free reuse/republish with attribution) from sensitive data under NRW conditional licence for data-protection/legal/other reasons. DataMapWales provides downloadable open data; NBN Atlas Wales hosts most ecology data, including species/habitats, but provider-level terms and ecological resolution control.
- Environmental data request page (last updated 6 Oct 2026) says catalogue entries marked third party are held for NRW internal reuse and usually cannot be licensed to external requestors; original provider must be approached. NRW Public Task Statement, reviewed 12 Nov 2025, excludes personal data, third-party-owned information, FOI/EIR-exempt information and non-public-task commercial activities (land lease, timber sales, laboratory services). Sensitive public-task data use conditional licence.
- No complete rights-tagged full-text inventory, bulk English report export, current dataset count, corpus size or token count established. Full audit: docs/dataset-uk-natural-resources-wales-publications-data-rights-audit-2027-01-01.md.
- No account/catalogue search/DataMapWales/NBN Atlas/API/map export/download/sample/data request/contact/permission/licence acceptance/acquisition/processing/approval/split assignment.


### 396. Scotland NatureScot publications and environmental data
- **Disposition: HOLD by default for general prose/publications due to conflicting official copyright pages; CONDITIONAL only for exact records with a clear current item-level open licence.** Current Copyright page last updated 10 Apr 2025 says all website information is SNH copyright unless otherwise stated and permits internal organisational/personal use only, with no commercial use. Separate NatureScot Copyright page last updated 31 Jan 2023 says most website information is OGL. Using NatureScot information page last updated 28 Sep 2026 says Natural Spaces spatial data and research reports are freely usable but does not state licence or reconcile the conflict. Do not assume older OGL statement controls.
- Natural Spaces/Open Data Hub provides main spatial datasets; exact record metadata/licence, rights holder/provider, attribution, partner/contractor rights, basemaps/imagery and resolution must be checked. SiteLink covers protected-area designations, site features, management agreements, condition monitoring and boundary maps; access is not a blanket licence. FOI-disclosed maps/research/spreadsheets require separate copyright check.
- Summary of Licensing Data updated Nov 2026 says personal identifiers and sensitive nesting/breeding locations have been removed, but no clear commercial licence established; HOLD pending exact terms. Species at Risk database explicitly says compilation is not intended for for-profit commercial or revenue gain; EXCLUDE under current project policy. Sensitive Species list says public locations should be imprecise; use only exact public generalised release, do not reconstruct exact locations.
- Research report guidance identifies OS, Getmapping/Bluesky and Oceanwise map components with separate copyright/licence. NatureScot contractor conditions vest specified commissioned IPR in SNH/NatureScot, but ownership assignment is not itself an OGL grant.
- No complete rights-tagged dataset inventory, stable bulk export, full-text publication count, corpus size or token count established. Full audit: docs/dataset-scotland-naturescot-publications-data-rights-audit-2027-01-01.md.
- No account/Natural Spaces/Open Data Hub/SiteLink search/export/API/download/FOI request/sample/contact/permission/licence acceptance/acquisition/processing/approval/split assignment.


### 397. Scotland Scottish Environment Protection Agency (SEPA) publications and environmental data
- **Disposition: CONDITIONAL — exact OGL v3.0 products only; general terms remain non-commercial.** SEPA General Terms and Conditions of Use of Data v3.1 (Feb 2016) grant non-exclusive, non-transferable, perpetual, royalty-free worldwide use of SEPA-owned data for non-commercial use only; prohibit commercial use, public distribution and sharing with third parties. Third-party data are excluded and require separate written licence. Attribution: “Contains SEPA data © Scottish Environment Protection Agency and database right [year]. All rights reserved”.
- Current data list says data are across multiple platforms and requires per-data-type licence/attribution checks. Open Data Hub public beta has around 30 spatial datasets, but each record's licence controls. Public-register authorisation information/documents are OGL 3.0. Time Series Data Service hydrometric data are explicitly OGL (no registration); preserve station/time/units/quality/revision metadata. Downloadable flood hazard maps are OGL 3.0 for commercial use, but viewer copying is restricted and underlying models/licensed inputs are not covered by map OGL. Flood map attribution includes third-party providers; additional flood datasets may be restricted to statutory bodies.
- SEPA Guide to Information says SEPA-owned published information may be reproduced accurately, not misleadingly and with source identification; this is not itself a clear blanket commercial OGL grant. Hold general reports/web prose absent explicit item licence. FOI/EIR exclusions include personal and commercially confidential information.
- No complete rights-tagged narrative inventory, bulk English text export, corpus size or token count established. Full audit: docs/dataset-scotland-sepa-publications-environmental-data-rights-audit-2027-01-01.md.
- No account/Open Data Hub search/export/API call/dataset/report/map download/sample/data request/contact/permission/licence acceptance/acquisition/processing/approval/split assignment.


### 398. Scotland Marine Directorate (formerly Marine Scotland) data and publications
- **Disposition: CONDITIONAL — exact item-level OGL or compatible commercial-capable rights only.** Marine Directorate is a Scottish Government directorate. Scottish Government Crown copyright information is generally reusable under OGL except logos and third-party material; exact publication copyright page and dataset metadata control.
- Marine Science: Open Data Network page (last updated 8 May 2026) describes marine.gov.scot information/partner resources, NMPi map layers and DOI-enabled data publishing portal. Historic portal description says OGL “where possible”, not universally. A Digital Scotland discovery record reported 391 portal datasets and metadata updated 25 Sep 2026; this is a secondary aggregator count, not verified current rights-cleared inventory.
- Salmon & sea trout fishery statistics 2023–2025 have source CSV/XLSX files and Crown copyright/OGL notices; additional data by request are subject to legal/ethical review. Selected Scottish Marine and Freshwater Science reports (e.g. 2020 sample) and Science, Evidence, Data and Digital Portfolio Annual Report 2024–25 carry OGL notices, except third-party content. Each report's notice controls.
- NMPi visibility/map printing is not a blanket data licence. Marine planning layers may contain Crown Estate Scotland, OS, UKHO, BGS, Cefas, private surveyor/consultant and other proprietary inputs. Only exact layers with explicit OGL and required provider attribution are conditional. FOI/EIR releases may allow non-commercial research/news use only and require permission for commercial reuse; third-party content remains under originator rights.
- No complete rights-cleared inventory, full-text narrative inventory, stable bulk report export, corpus size or token count established. Full audit: docs/dataset-scotland-marine-directorate-data-publications-rights-audit-2027-01-01.md.
- No account/portal search/export/API/NMPi layer export/dataset/report download/FOI/EIR request/sample/contact/permission/licence acceptance/acquisition/processing/approval/split assignment.


### 399. UK British Oceanographic Data Centre (BODC) marine data
- **Disposition: CONDITIONAL — exact records explicitly marked Open Data under OGL only.** BODC Data Deposit Conditions require depositor ownership or permission and grant BODC a non-exclusive, perpetual dissemination licence for all uses/reuses, potentially commercial. BODC prefers Open Data with an appropriate OGL statement; this is not a blanket grant for all legacy holdings.
- BODC Data Licence Agreement: unrestricted academic use may be free, but commercial use may require source permission and fees; ownership remains with NERC/originating source; third-party supply prohibited without prior BODC consent. Copyright page says certain licensed data cannot be copied/adapted, redistributed or put on internet; GIS/database transcription may require permission; value-added products may incur royalties. FAQ identifies commercial charges for wave/current-meter data, tide gauge data less than three months old and some CD-ROM products.
- Audiovisual data are academic-only under fair dealing unless funder data policy or rights-holder written waiver addresses copyright. Third-party/contributor data remain under their own rights. UK Glider/Autosub deployment catalogue states data are under UK OGL, but exact record and attribution still need verification.
- BODC DOI Published Data Library, self-service series and inventories provide discovery; not all holdings are online. No current count of exact OGL records, complete narrative-text inventory, bulk text export, corpus size or token count established. Full audit: docs/dataset-uk-british-oceanographic-data-centre-rights-audit-2027-01-01.md.
- No account/registration/data search/request/API/download/sample/licence application/commercial quote/contact/permission/licence acceptance/acquisition/processing/approval/split assignment.


### 400. UK NERC Environmental Data Service (EDS) and environmental data
- **Disposition: CONDITIONAL — exact dataset Use Constraints and data-centre terms control.** EDS integrates discovery across five specialist centres: BODC (marine), CEDA (atmosphere/Earth observation/solar and space physics), EIDC (terrestrial/freshwater), NGDC/BGS (geoscience), UK Polar Data Centre (polar/cryosphere). EDS holdings include third-party deposits and statutory-source material.
- EDS Data Re-use FAQs (last updated 8 Dec 2021) state NERC datasets are OGL v3.0 by default, permitting commercial/non-commercial reuse with attribution, unless another licence is specified in the dataset metadata field “Use Constraints”. Exact record and current data-centre terms must be checked; FAQ is not a blanket licence. Required NERC attribution example: “Contains data supplied by the Natural Environment Research Council”, plus provider-specific originator/funder attribution.
- NERC Data Policy says NERC-funded data are to be openly available within two years and deposited with a NERC data centre; EIR exceptions, third-party rights, embargos and limited exclusive-use periods remain. NERC environmental data are distinct from value-added information products (e.g. tidal predictions, land-cover maps), which may have fees and non-commercial-only conditions.
- UKRI published a new Research Data Policy 14 Oct 2026; it applies to in-scope funding opportunities launched on/after 1 Apr 2027, not retroactively to all existing awards/records. It promotes FAIR metadata, clear licences, CC0/CC BY where possible and justified restrictions for legal/ethical/security/contractual/commercial reasons, including protected-species location data.
- No current count of exact OGL records, complete English narrative inventory, bulk text export, corpus size or token count established. Full audit: docs/dataset-uk-nerc-environmental-data-service-rights-audit-2027-01-01.md.
- No EDS/NERC catalogue search/account/API/dataset request/download/sample/data-centre contact/licence application/permission/licence acceptance/acquisition/processing/approval/split assignment.


### 401. UK Centre for Environmental Data Analysis (CEDA) archive
- **Disposition: CONDITIONAL — exact catalogue records with commercial-capable OGL/compatible licences only.** CEDA says each dataset has its own licence. Access class and permitted reuse are separate: unrestricted, registered, embargoed, authorised-only, request-only, permanently unavailable and no-access categories exist. Registration can be for usage statistics even where reuse is open; public access does not itself mean open reuse.
- CEDA uses OGL, UK Non-Commercial OGL, CUGL (Closed-Use General Licence; permissive use but no onward sharing), restricted/embargoed variants and specific licences. Exact record licence controls. Met Office, ECMWF and other third-party datasets may remain restricted under provider terms. Do not treat catalogue/DOI metadata reuse as permission to use underlying data files.
- Depositor retains ownership and must have authority to deposit; NERC stores and makes data available under appropriate conditions. Reference-only deposits are discoverable/downloadable but may have usability issues; curation level/DOI does not establish a licence. CEDA's download/OPeNDAP services and access tokens do not bypass restrictions. Restricted access is limited to the purpose authorised by the licence/application.
- No current count of commercial-capable OGL records, rights-cleared corpus inventory, corpus size or token count established. Full audit: docs/dataset-uk-centre-environmental-data-analysis-rights-audit-2027-01-01.md.
- No account/registration/catalogue search/export/API/token/dataset request/access application/download/sample/contact/permission/licence acceptance/acquisition/processing/approval/split assignment.


### 402. UK National Biodiversity Network (NBN) Atlas occurrence records
- **Disposition: CONDITIONAL — exact occurrence datasets explicitly CC0, CC BY or OGL only; CC BY-NC excluded; missing/other/mixed rights held.** NBN Atlas aggregates Data Partner datasets; partners retain ownership and control. A single page can combine many datasets with different licences. Record/dataset metadata and Data Partner Terms control, not the page or download route.
- Public licence classes: CC0, CC BY, CC BY-NC and OGL. CC0/CC BY/OGL may permit commercial reuse subject to exact scope, provider authority and attribution. CC BY-NC is non-commercial only; NBN says commercial use may include indirect use and viewing information for paid/commercial work, so exclude from the commercial-capable corpus, tokenizer fitting, training and evaluation absent separately approved commercial grant.
- Sensitive-species records are blurred/generalised publicly; use only the public representation and exact provider licence if future approval is granted. Enhanced-resolution records are under Restricted Re-use Licence for a specific activity of demonstrable environmental benefit; exclude and do not request. Species lists may have licence shown as “other”/no associated licence; hold. Images/media and third-party components require separate rights checks.
- NBN terms assert database rights and require provider attribution, preservation of ownership identifiers and compliance with Data Partner Terms. Verification status must be retained but is not a guarantee of accuracy. Screen for named recorders/personal data, sensitive locations, duplicates, taxonomy/date/coordinate quality, spatial/taxonomic bias and versioning. Do not reconstruct sensitive locations from generalised records.
- NBN occurrence records and species lists are downloadable as CSV; login required. This audit made no account, query, API call, export, download, sample, request or provider contact. Full audit: docs/dataset-uk-national-biodiversity-network-atlas-rights-audit-2027-01-01.md.


### 403. Global Biodiversity Information Facility (GBIF) mediated biodiversity data
- **Disposition: CONDITIONAL — exact publisher datasets explicitly CC0 or CC BY only; CC BY-NC excluded; missing/ambiguous rights held.** GBIF is an aggregation/publishing network, not owner/custodian. Publisher agreement requires data publishers to warrant that they have necessary agreements with original owners/third parties; GBIF does not assert IPR in contributed data.
- Standard occurrence dataset licences: CC0, CC BY, CC BY-NC. CC0/CC BY may be considered subject to exact scope, publisher authority, provenance and attribution. CC BY-NC is non-commercial only and is excluded from IPAD LLM's commercial-capable corpus, tokenizer fitting, training and evaluation absent a separate approved commercial grant. GBIF notes commercial/non-commercial interpretations have grey areas; do not infer a training exception.
- Data User Agreement updated 15 Sep 2026 requires retaining the ownership identifier with every record shared onward, publicly acknowledging Data Publishers and complying with publisher-selected licences; where user agreement and publisher licence conflict, publisher licence prevails. Preserve dataset key, publisher, source IDs, dataset DOI, download DOI, exact licence/version/URI, attribution and source metadata.
- GBIF downloads may aggregate many publishers/datasets. Do not treat aggregate download as one rights unit; decompose and preserve each dataset licence. Images may not be covered by the dataset licence. Occurrence, checklist, sampling-event and metadata datasets require exact dataset-level screening.
- GBIF does not guarantee accuracy/completeness. Retain Darwin Core/DwC-A raw structure, survey/event hierarchy, methods, effort, taxonomy, dates, public coordinate uncertainty and version history. Screen duplicates, coordinate/date errors, taxonomic changes, withheld/sensitive locations, personal data and spatial/taxonomic sampling bias. Never reconstruct protected locations.
- No GBIF account, data-user agreement acceptance, query/API/export/download/sample/dataset request/publisher contact/permission/licence acceptance/acquisition/processing/approval/split assignment. Full audit: docs/dataset-global-biodiversity-information-facility-rights-audit-2027-01-01.md.


### 404. UK Department for Environment, Food & Rural Affairs (Defra) research publications and evidence
- **Disposition: CONDITIONAL — exact Defra-group-funded research outputs with verified OGL v3.0 or CC BY; separately verify Crown/OGL notices for GOV.UK material.** Defra's 2024 open-access policy applies to peer-reviewed journal articles, conference papers and final R&D reports funded by core Defra/Defra-group arm's-length bodies. OGL is default for Civil Service authors; CC BY is default for non-Civil-Service Defra-group authors. CC BY-ND may be permitted exceptionally and policy exemptions exist; hold these cases. Datasets, books/chapters, video, audio, images, websites and software are expressly outside this policy's scope.
- Funding, author affiliation, free access, Science Search presence or repository metadata alone does not prove a full-text licence. Verify exact file/version, rights holder, publisher/AAM/VoR terms, third-party components, personal/confidential data, attribution and corrections/retractions. The Defra publication URN catalogue is OGL metadata with a 2018 revision date, not a current full-text inventory. Do not use the helpline publication-request log as dialogue training material.
- No complete rights-tagged full-text inventory, bulk export, corpus size or token count established. Full audit: docs/dataset-uk-defra-research-publications-rights-audit-2027-01-02.md. No account/API/search/export/download/sample/contact/permission/licence acceptance/acquisition/processing/approval/split assignment.


### 405. UK Health Security Agency (UKHSA) scientific publications and open health information
- **Disposition: CONDITIONAL — exact UKHSA-authored/Crown-owned GOV.UK publications and explicitly published aggregate outputs with applicable OGL v3.0; protected data and NHS Licence Plus copies excluded.** UKHSA's copyright guidance says Crown-body/GOV.UK material is generally OGL unless otherwise stated, but journal author affiliation does not prove Crown ownership or publisher rights. NHS Licence Plus is limited copying and expressly grants no rights associated with generative-AI/LLM training; subscription/library PDFs are not corpus licences. UKHSA distinguishes anonymous public aggregate products from protected personal/special-category or re-identification-risk data. Protected/patient-level/clinical records and data-sharing-agreement routes are excluded. Third-party journal content, images, charts, logos and mixed-rights components require separate clearance. Preserve publication/product version, authorship, funder, OGL notice, methods, data cut-off, definitions, caveats and correction/retraction history. No complete item-level full-text inventory, bulk export, corpus size or token count established. Full audit: docs/dataset-uk-health-security-agency-rights-audit-2027-01-02.md. No access request/API/search/export/download/sample/contact/permission/licence acceptance/acquisition/processing/approval/split assignment.


### 406. UK Health and Safety Executive (HSE) research publications and website content
- **Disposition: CONDITIONAL — exact Crown-owned HSE website/research-report content with HSE OGL v3.0 notice, plus exact CC BY open-access journal versions.** HSE copyright page says Crown-owned website and print content is OGL unless otherwise stated; preferred acknowledgement is “Contains public sector information published by the Health and Safety Executive and licensed under the Open Government Licence”. Research FAQs say HSE-led papers are made open access where publisher options permit; open-access articles use CC BY; Research Reports and Insight Research are open access. Contractor, HSL, academic, joint-funded and publisher versions require exact rights-chain checks. Exclude the “Health and Safety Law: what you need to know” poster suite, Accident Book, HSE logo and third-party images/illustrations/multimedia. Report series provides year-based discovery and an archive for items older than six years, but no complete bulk rights-tagged corpus inventory was established. Full audit: docs/dataset-uk-health-safety-executive-rights-audit-2027-01-02.md. No account/API/search/export/download/sample/contact/permission/licence acceptance/acquisition/processing/approval/split assignment.


### 407. UK Natural England research publications and evidence
- **Disposition: CONDITIONAL — exact Natural England-authored Access to Evidence publication text with an individual OGL notice; per-report third-party and exception screening required.** Catalogue copyright says site information is OGL unless otherwise stated. Natural England photographs use Non-Commercial Government Licence v2.0; project-participant quotations are not OGL; images, data and maps have report-specific licence statements. NEER012 (2017) is an example carrying OGL v3.0 but also a copyright line “Natural England and other parties” and external university authors. Free access is not a reuse licence; individual publication page and file notices control. Geospatial data are a separate class: OGL only where exact metadata says so; third-party-restricted data may be Non-Commercial Government Licence or bespoke and are held/excluded. Do not infer that report OGL covers underlying maps, spatial datasets, photographs or cited works. Catalogue includes evidence reviews across ecology, biodiversity, natural capital and environmental policy, but no complete immutable bulk full-text manifest or corpus size/token count established. Full audit: docs/dataset-uk-natural-england-research-publications-rights-audit-2027-01-02.md. No catalogue search/export/API/download/sample/contact/permission/licence acceptance/acquisition/processing/approval/split assignment.


### 408. UK Environment Agency research publications and environmental data
- **Disposition: CONDITIONAL — exact EA research reports/GOV.UK text with item-specific OGL v3.0 notices; HOLD EA Conditional Licence datasets pending retention/training rights review.** Research programme spans environment/health, ecosystems, net zero/circular economy, climate adaptation, chemical hazards/UK REACH and FCERM. The EA Annual Report 2020–21 carries OGL v3.0 with third-party exceptions, but “Living better with a changing climate” (2021) says all rights reserved and prior permission required; never assume agency-wide report rights. Defra DSP FAQ created 17 Dec 2026 says many low-risk datasets are OGL; EA Conditional Licence records may carry extra rights, personal-data/confidentiality conditions and a one-year permitted-use period beginning at download. Full licence FAQ says read all record conditions and keep relevant data current. Persistent training-corpus retention and derived artefact retention beyond that term remain unresolved; HOLD these records pending legal review. Exact dataset metadata, report notices and supporting info control. No complete rights-tagged report inventory, stable bulk export, corpus count or token count established. Full audit: docs/dataset-uk-environment-agency-research-and-data-rights-audit-2027-01-02.md. No account/API/search/export/download/sample/contact/permission/licence acceptance/acquisition/processing/approval/split assignment.


### 409. UK Met Office research publications, library/archive content and data
- **Disposition: CONDITIONAL — exact Met Office-originated website and Library & Archive content within OGL v3.0; HOLD separately licensed, Managed, registered, paid and third-party material.** Website terms grant worldwide, royalty-free, perpetual, non-exclusive OGL v3.0 for Licensed Content but exclude underlying web services, Registered Content Licence/DataPoint Reserved Content Licence, paid content, third-party content/images/video. Terms prohibit robots, spiders and page-scraping except via APIs the Met Office provides or expressly authorises. Library & Archive Met Office information is OGL; material drawn from other publications is for private study/non-commercial research and requires a Copyright Form, not a training-corpus licence. Open Data Policy (updated 20 Nov 2024) distinguishes Open (OGL), Managed (bespoke/research/standard terms, free or charged) and Internal (not externally distributed). Historical observation data may be restricted by use class; third-party input rights can prevent Open release. Research/publication scope includes weather science, climate research, applied/foundation science, scientific/technical reports, factsheets, meteorological journals and historical observations. Digital Library & Archive offers catalogue and file downloads but no complete rights-tagged bulk manifest or corpus count established. No website scraping or API use. Full audit: docs/dataset-uk-met-office-research-publications-and-data-rights-audit-2027-01-02.md. No search/export/download/sample/contact/permission/licence acceptance/acquisition/processing/approval/split assignment.


### 410. UK British Geological Survey (BGS) publications, OpenGeoscience and geoscience data
- **Disposition: CONDITIONAL — exact OpenGeoscience records with item-specific OGL v3.0; HOLD BGS Open Licence/Viewer Licence until exact terms reviewed; EXCLUDE Non-Commercial Use Licence and licensable datasets from standard training corpus unless separate AI authorisation.** OpenGeoscience contains geology maps, >1m borehole scans, GeoScenic photos, paper maps/sections (1832–2014), printed publications (1835+) and ArcGIS data; products may use OGL, BGS Open Licence, BGS Non-Commercial Use Licence or BGS Viewer Licence, with terms shown per product. BGS NC licence allows non-commercial AI/ML analysis/training for licensee's interpretation only; prohibits using data to train/fine-tune/pre-train a model accessible to any third party without separate permission, and hosted AI submission where provider may retain/train. BGS digital data licences explicitly prohibit AI/ML use, including reference training, absent express agreement or separate written authorisation. Data Exploration Licence similarly prohibits AI/ML and runs 12 months; download constitutes acceptance. General BGS copyright permission is non-commercial private study/research/education; commercial reproduction/storage requires prior written permission. BGS Reports Collection (about 1950 onward) has no licence and metadata requires prior permission; not an open text corpus. OpenGeoscience OGC API provides a selection of OGL machine-readable JSON but APIs are not intended for bulk download of entire datasets. Exact item licence, third-party OS/data lineage, attribution and AI rights control. Full audit: docs/dataset-uk-british-geological-survey-rights-and-ai-licensing-audit-2027-01-02.md. No account/search/API/download/contact/licence application/permission/licence acceptance/acquisition/processing/approval/split assignment.
