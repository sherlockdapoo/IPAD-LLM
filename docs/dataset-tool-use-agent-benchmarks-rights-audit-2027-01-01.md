# Tool-use and software-agent benchmark rights audit

**Research date:** 2027-01-01  
**Scope:** Documentation-only review of ToolBench, API-Bank and SWE-bench Verified. This audit concerns future tool-use/software-agent capabilities, not the current baseline next-token training objective. No dataset rows, issue text, patches, API specifications or agent traces were downloaded or processed.

## ToolBench / ToolLLaMA

**Disposition: EXCLUDE under the current project policy unless the maintainers clarify the research-only restriction in writing and provide rights evidence for third-party API material.**

The official OpenBMB repository describes ToolBench as a large-scale tool-use instruction-tuning dataset automatically generated with ChatGPT (gpt-3.5-turbo-16k), based on 16,464 REST APIs collected from RapidAPI. The README describes 126,486 instruction instances and says the dataset is intended solely for research and educational purposes, while also stating it is distributed under Apache License 2.0. The Apache label and research/educational-only statement are in tension for a project that may be commercial; do not resolve that ambiguity by relying on a third-party mirror.

A public issue in the upstream repository specifically questioned whether crawled RapidAPI descriptions could be relicensed under Apache-2.0 and whether the full data was CC BY-NC 4.0. A collaborator replied that commercial use was possible, but the subsequent issue comment pointed out that the README still contained the non-commercial wording and that the release did not appear to contain additional licence information. This unresolved public clarification history is material evidence that the release terms need direct confirmation.

Even if the dataset-level Apache grant is confirmed, it does not by itself establish that RapidAPI providers granted redistribution/training rights over every API description, schema, example and response. The ChatGPT-generated outputs also require review against the applicable provider terms at the time of generation. No access to the gated/API service or API keys was requested.

Evidence:
- https://github.com/OpenBMB/ToolBench
- https://github.com/OpenBMB/ToolBench/blob/master/README.md
- https://github.com/OpenBMB/ToolBench/issues/91
- https://huggingface.co/datasets/tuandunghcmut/toolbench-v1
- https://arxiv.org/abs/2307.16789

## API-Bank

**Disposition: HOLD for future tool-use research; evaluation and training components must be reviewed separately.**

The paper describes a training set of 1,888 tool-use dialogues drawing on 2,138 APIs across 1,000 domains, and an evaluation system with 73 runnable API tools plus 314 annotated tool-use dialogues and 753 API calls. The Hugging Face repository's README is only a 21-byte metadata file declaring MIT; it provides no substantive dataset card, attribution statement, source manifest or explanation of whether the MIT declaration covers dialogue text, API documentation, schemas, examples, expected outputs and bundled API implementations. A secondary duplicate carries the same short metadata, which does not add rights evidence.

The source repository linked from the project is not sufficiently documented by the reviewed Hub metadata to establish record-level provenance. API descriptions and schemas may contain third-party material; the API-Bank paper and code release are not a substitute for a dataset-content licence and source-by-source rights review. The published train and evaluation material must remain separate: do not use the 314 evaluation dialogues or benchmark answers for training, tokenizer fitting or synthetic-data generation.

Before reconsideration, obtain the authoritative upstream repository/revision, inspect its actual licence and notices, determine what the MIT declaration covers, map every API/schema and dialogue to its source, and verify the original train/evaluation split. No conclusion is drawn that MIT necessarily applies to every embedded third-party element.

Evidence:
- https://huggingface.co/datasets/liminghao1630/API-Bank
- https://huggingface.co/datasets/liminghao1630/API-Bank/blob/main/README.md
- https://huggingface.co/datasets/liminghao1630/API-Bank/tree/main/training-data
- https://arxiv.org/abs/2304.08244
- https://aclanthology.org/2023.emnlp-main.187/

## SWE-bench Verified

**Disposition: HOLD — protected evaluation only if rights are cleared; EXCLUDE from training, tokenizer fitting and synthetic-data generation.**

The official Hub card describes 500 human-validated test instances and exposes fields including issue/problem statements, repository identifiers, gold patches, test patches, hints and test definitions. The official dataset card reviewed has no dataset licence declaration. The SWE-bench project repository identifies its own project/code licence as MIT, but that alone does not establish that issue text, pull-request discussion, patches and tests contributed by numerous GitHub users are all licensed to the dataset publisher for redistribution or model training. A repository's software licence generally governs the repository's covered software; it should not be assumed to relicense every user-authored issue or pull-request contribution.

The benchmark is expressly a test set. Preserve all 500 items and their solutions/tests as protected evaluation material. Never include its issue text, gold patches, test patches, hints or benchmark-derived trajectories in pretraining, supervised fine-tuning, tokenizer fitting, synthetic-data generation or validation-based tuning. If it is ever considered for evaluation, first establish the content-rights basis and document the exact dataset revision and benchmark handling rules.

Evidence:
- https://huggingface.co/datasets/SWE-bench/SWE-bench_Verified
- https://huggingface.co/datasets/SWE-bench/SWE-bench_Verified/blob/main/README.md
- https://github.com/SWE-bench/SWE-bench
- https://github.com/SWE-bench/SWE-bench/blob/main/docs/guides/datasets.md
- https://arxiv.org/abs/2310.06770

## Cross-source controls

1. Tool-use corpora are a possible later capability dataset, not a requirement for the current baseline language-model objective.
2. Treat a repository licence badge as preliminary metadata until it is shown to cover the actual dataset content and embedded third-party material.
3. Preserve exact upstream revision, per-record source/API/provider, generation model/version, original split and removal lineage.
4. Keep all benchmark/evaluation material out of training, tokenizer fitting, synthetic-data generation and tuning.
5. Do not access gated services, request API credentials, accept terms or download data without explicit source-specific approval.
6. No source is approved for acquisition or training by this audit. No data was downloaded, copied, sampled, processed or assigned to train, train-validation, dev or final-held-out. No terms were accepted, permissions requested, contracts entered or payments made.
