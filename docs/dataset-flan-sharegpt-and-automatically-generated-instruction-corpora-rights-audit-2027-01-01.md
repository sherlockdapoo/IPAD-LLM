# FLAN, ShareGPT and automatically generated instruction-corpus rights audit

**Research date:** 2027-01-01  
**Scope:** Documentation-only review of FLAN, OpenOrca, ShareGPT and Unnatural Instructions sources referenced by larger instruction mixtures. This addendum supplements sections 302–311. No dataset payloads, prompts, conversations, completions or metadata were downloaded or processed.

## FLAN Collection / Open-Orca FLAN mirror

**Disposition: HOLD as a complete aggregate; source-specific licensing must be resolved.**

The reviewed Open-Orca FLAN repository describes a reprocessed copy of the full FLAN Collection, approximately 300 GB, generated with Google's official SeqIO templates. Its card displays CC BY 4.0 at the aggregate level but explicitly states that the data remains subject to all licences of the component datasets. It identifies five principal sub-collections—CoT, Dialog, NIv2, T0 and flan2021—with zero-shot/few-shot and options/no-options remixes. The Google Research FLAN repository's Apache-2.0 licence applies to the code in that repository; its README describes code for generating dataset collections and does not grant a blanket Apache-2.0 licence to all underlying task datasets.

Do not treat the Open-Orca mirror's CC BY 4.0 tag or Google's code licence as a universal grant for the underlying FLAN tasks. Require a complete task-level inventory, original publisher/source, exact split, licence, attribution and any non-commercial or other restrictions. Keep any benchmark test material protected. The full mirror's approximately 300 GB size also makes it unsuitable for casual acquisition on the project's local 512 GB storage budget; no download is authorised.

Evidence:
- https://huggingface.co/datasets/Open-Orca/FLAN
- https://huggingface.co/datasets/Open-Orca/FLAN/blob/main/README.md
- https://github.com/google-research/FLAN
- https://github.com/google-research/FLAN/blob/main/LICENSE
- https://arxiv.org/abs/2301.13688

## OpenOrca

**Disposition: HOLD pending FLAN component rights and generated-output terms; no blanket approval.**

The OpenOrca card declares MIT and reports approximately one million GPT-4 completions and 3.2 million GPT-3.5 completions. Each record is an FLAN Collection question augmented with a model response; the card identifies the source FLAN submix through an ID prefix, the system prompt, question and generated response. The dataset is explicitly unsplit. Its source section says it used pre-generated FLAN datasets hosted on Hugging Face, and notes that those copies were only subsets of the full FLAN Collection, with fewer records than expected for some submixes.

The MIT metadata does not resolve the underlying FLAN component licences or the terms applicable to the GPT-3.5/GPT-4 generated responses. The unsplit release also provides no protected validation/test partition. Preserve each source submix ID and exact FLAN revision, obtain task-level rights, verify generated-output terms and decontaminate against benchmarks before any filtered subset is considered. Do not use the whole unsplit dataset for tokenizer fitting or evaluation.

Evidence:
- https://huggingface.co/datasets/Open-Orca/OpenOrca
- https://huggingface.co/datasets/Open-Orca/OpenOrca/blob/main/README.md
- https://arxiv.org/abs/2306.02707
- https://github.com/google-research/FLAN

## ShareGPT Vicuna Unfiltered re-upload

**Disposition: HOLD; the Apache-2.0 mirror label does not establish rights, consent or privacy clearance for the underlying conversations.**

The reviewed re-upload declares Apache-2.0 and describes approximately 100,000 ShareGPT conversations narrowed to about 53,000 English conversations through language, repetition and content filtering. It says the data was split into 2,048-token chunks for training. The card does not identify an official source repository or establish a complete contributor/consent and redistribution chain for the underlying user-shared ChatGPT conversations. A third-party re-upload's Apache tag is not sufficient evidence that every conversation was contributed under that licence or that all personal information was removed.

Keep this source separate from LMSYS-Chat-1M: they are distinct corpora, but both require careful treatment of real-user conversation content. Require authoritative source terms, contributor consent/rights evidence, privacy review, deletion propagation and exact record provenance before reconsideration. No access or acquisition is authorised.

Evidence:
- https://huggingface.co/datasets/anon8231489123/ShareGPT_Vicuna_unfiltered
- https://huggingface.co/datasets/anon8231489123/ShareGPT_Vicuna_unfiltered/blob/main/README.md
- https://github.com/lm-sys/FastChat

## Unnatural Instructions

**Disposition: HOLD pending a dataset-content licence and source-task provenance.**

The original repository README describes 68,478 core instruction-input-output triplets and 240,670 full examples after adding automatically generated instruction paraphrases. The Hugging Face mirror's descriptive text repeats those counts, but its generated dataset metadata reports 66,010 rows for the train split for both core and full releases; this discrepancy must be reconciled against the exact source files and revision. The repository contains an MIT LICENSE, but its wording covers the software and associated documentation files; the reviewed README does not provide a separate explicit dataset-content licence or a complete rights inventory for the seed tasks and generated outputs.

Do not infer that the repository's MIT software licence automatically covers the data files. Require a dataset-specific grant, source-task provenance and applicable model-generation terms. Pin the exact original release and reconcile the 68,478/240,670 descriptive counts with the 66,010-row mirror metadata before any use. Check overlaps with GPT4-LLM, OpenHermes, OpenOrca and other instruction mixtures.

Evidence:
- https://github.com/orhonovich/unnatural-instructions
- https://github.com/orhonovich/unnatural-instructions/blob/main/README.md
- https://github.com/orhonovich/unnatural-instructions/blob/main/LICENSE
- https://huggingface.co/datasets/mrm8488/unnatural-instructions-core
- https://huggingface.co/datasets/mrm8488/unnatural-instructions-full
- https://arxiv.org/abs/2212.09689

## Cross-source controls

1. Separate the licence for dataset-generation code from licences for underlying task data, conversation records and generated responses.
2. Preserve FLAN submix/task identifiers, source revision, original split and component licence for every OpenOrca/FLAN record.
3. Treat third-party ShareGPT mirrors as discovery copies until original contributor rights, consent, privacy and deletion processes are established.
4. Require a distinct dataset-content grant for Unnatural Instructions; a repository MIT software licence is not enough.
5. Reconcile conflicting row counts and release metadata before recording any corpus statistics or considering ingestion.
6. No source is approved for acquisition or training by this audit. No data was downloaded, copied, sampled, processed or assigned to train, train-validation, dev or final-held-out. No access terms were accepted, permission requests made, contracts entered or payments made.
