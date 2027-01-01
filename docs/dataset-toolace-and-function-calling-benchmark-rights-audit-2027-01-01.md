# ToolACE and function-calling benchmark rights audit

**Research date:** 2027-01-01  
**Scope:** Documentation-only review of ToolACE and the Berkeley Function Calling Leaderboard (BFCL). These are possible later tool-use capability/evaluation resources, not part of the current baseline next-token objective. No dataset records, real-user queries or API payloads were downloaded or processed.

## ToolACE

**Disposition: CONDITIONAL/HOLD for future tool-use SFT; no approval for baseline pretraining.**

The official Team-ACE Hugging Face dataset card declares Apache-2.0 and reports 11,300 rows in a single train split. It describes an automatic multi-agent synthesis pipeline and a pool of 26,507 APIs, with rule-based and model-based verification. The associated paper says that only a subset of the data is publicly available.

The Apache-2.0 declaration is a useful release-level grant, but the reviewed card/paper summary does not provide enough record-level information to independently establish the provenance and rights of the 26,507 API definitions, including whether each is synthetic, adapted from third-party API documentation or derived from a public API catalogue. The card also does not identify the exact model/provider used to generate every component. Before any future use, obtain the full API-pool provenance, source licences/notices, generation model/version and removal lineage; confirm that the dataset-level Apache grant covers the released dialogue and embedded API definitions. The single published train split has no separate validation or test split in the card; do not invent one or use the data for validation without a separately designed, decontaminated split.

The dataset is purpose-built for function calling and could be useful only in a separately approved later capability stage. It is not a substitute for general language pretraining and must not be merged into the current baseline corpus by default.

Evidence:
- https://huggingface.co/datasets/Team-ACE/ToolACE
- https://huggingface.co/datasets/Team-ACE/ToolACE/blob/main/README.md
- https://huggingface.co/datasets/Team-ACE/ToolACE/tree/main
- https://arxiv.org/abs/2409.00920

## Berkeley Function Calling Leaderboard (BFCL)

**Disposition: HOLD — protected evaluation only after release-specific rights and privacy review; EXCLUDE all benchmark records from training, tokenizer fitting, synthetic-data generation and tuning.**

The official Hugging Face card declares Apache-2.0 and describes BFCL as a function-calling evaluation dataset. It documents three major releases: V1, V2 Live and V3 Multi-Turn. V1 includes manually written executable functions inspired by free REST API endpoints, plus Python, REST, SQL, Java and JavaScript task categories. V2 Live is materially different: the official release blog says it is composed of real-world user-provided data sent to the hosted model endpoint through partnerships and public access to the website. The blog describes an initial pool of 64,517 queries after basic spam filtering, collected over a defined period. V3 adds multi-turn and multi-step scenarios, but the reviewed card does not provide a complete row-level rights/consent map across releases.

The Apache-2.0 dataset declaration is important, but it does not by itself establish that every user-provided query, partner-provided function schema, API description or embedded third-party payload was contributed with the necessary consent and reuse rights. V2 therefore requires explicit evidence of contributor notice/consent, partner agreements, privacy minimisation, deletion handling and third-party schema/API rights. Do not assume V1, V2 and V3 share identical provenance or rights.

If considered later, use only a fixed, versioned release after the maintainers provide release-specific provenance and rights evidence. Keep every benchmark prompt, function schema, expected call and evaluation record out of training, tokenizer fitting, synthetic-data generation and model-selection tuning. A live leaderboard is not a licence to use its evaluation set for training.

Evidence:
- https://huggingface.co/datasets/gorilla-llm/Berkeley-Function-Calling-Leaderboard
- https://huggingface.co/datasets/gorilla-llm/Berkeley-Function-Calling-Leaderboard/blob/main/README.md
- https://gorilla.cs.berkeley.edu/blogs/12_bfcl_v2_live.html
- https://github.com/ShishirPatil/gorilla/tree/main/berkeley-function-call-leaderboard
- https://proceedings.mlr.press/v267/patil25a.html

## Cross-source controls

1. Treat tool/function calling as a later capability objective with a separately approved data plan; do not mix these resources into baseline pretraining by default.
2. Preserve release version, source API/schema identity, source licence, generation model/provider/version, and record-level provenance.
3. For BFCL, keep V1/V2/V3 separated and require specific evidence for real-user and partner-contributed V2 data.
4. Protect every benchmark prompt, schema, expected call and reference output from training, tokenizer fitting, synthetic-data generation and tuning.
5. No source is approved for acquisition or training by this audit. No data was downloaded, copied, sampled, processed or assigned to train, train-validation, dev or final-held-out. No terms were accepted, permissions requested, contracts entered or payments made.
