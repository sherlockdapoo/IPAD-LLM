# ToolAlpaca, ToolQA and ToolTalk rights audit

**Research date:** 2027-01-01  
**Scope:** Documentation-only review of three additional tool-use corpora. These are potential future capability/evaluation resources, not part of the current baseline next-token training objective. No dataset rows, audio, API descriptions or benchmark examples were downloaded or processed.

## ToolAlpaca

**Disposition: CONDITIONAL/HOLD for future tool-use SFT; evaluation material must remain protected.**

The official repository is marked Apache-2.0 and describes a simulated tool-use corpus of 3,938 instances built from more than 400 tools, using public-API descriptions and generated documentation/instructions. The paper's corpus analysis describes 426 tools from 50 categories. The generation process uses ChatGPT for expanded tool documentation and simulated user/tool-executor interactions, and GPT-3.5 as the assistant agent. The official README also lists separate simulated and real-API evaluation sets, with some real APIs requiring authentication.

The repository licence is a positive signal for the project code and release, but it does not automatically establish redistribution/training rights for every API description copied from the public-apis catalogue or for all third-party API material. Generated text must also be assessed under the applicable model-provider terms. The reviewed third-party Hugging Face mirror has no dataset licence declaration and reports 4,046 train rows plus 68 test rows, which does not match the paper's 3,938-instance corpus; it must not be treated as canonical without an exact provenance/revision reconciliation. Do not use the test/evaluation material for training, tokenizer fitting or synthetic-data generation.

Before reconsideration, obtain the exact official data revision, compare its records with the paper's 3,938-instance corpus, inspect the source API catalogue's licence and notices, and establish that the Apache grant covers the generated dataset content and embedded API descriptions. Do not register for real APIs or request credentials as part of this audit.

Evidence:
- https://github.com/tangqiaoyu/ToolAlpaca
- https://github.com/tangqiaoyu/ToolAlpaca/blob/main/README.md
- https://arxiv.org/abs/2306.05301
- https://huggingface.co/datasets/Ahren09/ToolAlpaca

## ToolQA

**Disposition: CONDITIONAL/HOLD — protected evaluation only after component-level rights review; EXCLUDE all benchmark questions and answers from training.**

The official ToolQA repository is marked Apache-2.0, and the NeurIPS 2023 paper's appendix says the authors license their work under Apache-2.0. The benchmark comprises 1,530 questions across eight domains (800 easy and 730 hard), using 13 tools and external reference corpora. The documented sources include flight and coffee tables, Yelp, Airbnb, GSM8K, DBLP, SciREX and a synthetic Agenda corpus with virtual names/events. The repository distinguishes processed external corpora from raw source data and describes the latter as material that may be used to generate additional questions for tuning or evaluation.

The Apache-2.0 declaration is relevant, but it does not by itself resolve the upstream terms for each embedded source corpus, especially third-party business/location data and public benchmark/question sources. Preserve the complete original benchmark as evaluation-only and do not use its questions, answers, source corpora or benchmark-derived generated questions for pretraining, tokenizer fitting, synthetic-data generation or tuning. A later source-by-source review could consider independently licensed raw components, but that is not approval to use the assembled benchmark or any component now.

The small third-party Hugging Face repositories shirwu/toolqa_agenda_hard and shirwu/toolqa_scirex_easy found in search each expose only 100-row subsets with no dataset licence declaration in their cards. They are not evidence of a complete or authoritative release and should not be substituted for the official repository.

Evidence:
- https://github.com/night-chen/ToolQA
- https://github.com/night-chen/ToolQA/blob/main/README.md
- https://papers.nips.cc/paper_files/paper/2023/file/9cb2a7495900f8b602cb10159246a016-Paper-Datasets_and_Benchmarks.pdf
- https://huggingface.co/datasets/shirwu/toolqa_agenda_hard
- https://huggingface.co/datasets/shirwu/toolqa_scirex_easy

## ToolTalk samples

**Disposition: HOLD; do not request access or accept gated terms.**

The Hugging Face listing identifies ToolTalk as a gated (auto) audio/text dataset and labels its licence as other. The public listing describes improvised customer-service calls with synchronized speaker-separated audio, tool calls and outcomes; the sample listing reports 26 calls, 78.6 minutes and 203 tool calls. The metadata is insufficient to establish the rights in recordings, voices, scripts, tool outputs or any real-person data, or to establish participant consent and privacy safeguards. The gated access condition is an additional unresolved constraint.

No access request was made, no terms were accepted and no audio or transcript content was opened or downloaded. Reconsider only after the maintainers publish clear dataset-content terms, recording/participant consent provenance, privacy/deletion controls, and third-party tool/content rights. If later cleared, keep audio/voice data out of the text-only baseline unless there is a separately approved multimodal project scope.

Evidence:
- https://huggingface.co/datasets/fluid-concepts/tooltalk-samples

## Cross-source controls

1. Keep tool-use corpora separate from baseline next-token pretraining until a future objective and source-specific data approval are explicitly defined.
2. Preserve the exact upstream revision, per-record API/source lineage, generation model/version and original split.
3. Protect benchmark/evaluation records and all answers, patches or reference outputs from training, tokenizer fitting, synthetic-data generation and tuning.
4. A project-level Apache-2.0 or MIT licence does not automatically clear embedded third-party corpora, API descriptions, recorded voices or contributor-authored content.
5. Do not request gated access, API credentials or accept terms without explicit source-specific approval.
6. No source is approved for acquisition or training by this audit. No data was downloaded, copied, sampled, processed or assigned to train, train-validation, dev or final-held-out. No terms were accepted, permissions requested, contracts entered or payments made.
