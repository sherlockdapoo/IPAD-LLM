# τ-family and evolving tool-agent benchmark rights audit

**Research date:** 2027-01-01  
**Scope:** Documentation-only review of Δ-τ Bench, τ-bench/τ²/τ³-bench, τ-bench-LILT and third-party τ-bench trajectories. These are potential future tool-agent evaluation resources, not part of the current baseline next-token training objective. No dataset files, benchmark tasks or model trajectories were downloaded or processed.

## Δ-τ Bench

**Disposition: HOLD — evaluation-only candidate pending a dataset-content licence and provenance statement.**

The official Hugging Face card describes a quality-reviewed executable benchmark with 1,588 tasks across 42 domains: 1,191 training tasks and 397 test tasks, fixed task identities and splits across a base catalogue and six evolving catalogue versions. The bundle includes 294 executable service modules, 287 JSON entity/relationship tables and 424 evaluation/evolution metadata files. The card does not declare a dataset licence. The linked GitHub repository says the code is MIT-licensed, but that statement does not independently establish the licence for the separately distributed benchmark data, tasks, tool catalogues, database content and reference trajectories.

The task and tool catalogues appear designed for a synthetic executable environment, but the reviewed card does not provide enough detail to establish the origin and rights of all tool definitions, generated task instructions and reference trajectories. Preserve the 397-task test split and all reference trajectories as protected evaluation material. Do not train on test tasks, reference trajectories, tool catalogs or evaluation metadata. The 1,191-task training split must remain on HOLD until the dataset publisher provides explicit content licensing and provenance.

Evidence:
- https://huggingface.co/datasets/zjunlp/delta-tau-bench
- https://huggingface.co/datasets/zjunlp/delta-tau-bench/blob/main/README.md
- https://github.com/zjunlp/delta-tau-bench
- https://arxiv.org/abs/2610.34238

## τ-bench / τ²-bench / τ³-bench

**Disposition: CONDITIONAL/HOLD — protected evaluation only after version and data-scope review; EXCLUDE benchmark tasks and trajectories from training.**

The original Sierra τ-bench repository is MIT-licensed and describes a simulated interaction between a language-model user and a tool-using agent in airline and retail environments. Its README explicitly warns that the repository contains outdated versions of the airline and retail tasks and directs users to the later τ³-bench release. The successor repository describes a simulation framework with mock, airline, retail, telecom, banking-knowledge and intake domains, plus text and voice evaluation modes.

The MIT licence is a positive signal for the repository release, but the exact scope of each data component and the differences between original τ-bench, τ²-bench and τ³-bench must be tracked. Do not mix task versions or compare results as though they were the same benchmark. Preserve the official test tasks, policy instructions, tools, databases, reference states and trajectories outside training and tuning. Voice evaluation requires a separate modality and provider-terms review; it is not relevant to the current text-only baseline.

Evidence:
- https://github.com/sierra-research/tau-bench
- https://github.com/sierra-research/tau-bench/blob/main/README.md
- https://github.com/sierra-research/tau2-bench
- https://arxiv.org/abs/2406.12045
- https://arxiv.org/abs/2506.07982

## τ-bench-LILT

**Disposition: HOLD; do not request gated access or accept the access agreement. Evaluation-only if the gate and all terms are separately approved.**

The card declares MIT and says the benchmark extends τ³-bench to German, Korean, Turkish and Farsi. It states that customer records are synthetic, with place names/postal codes sourced from GeoNames under CC BY 4.0, Turkish names sampled from official name statistics, Persian names sourced from separately licensed repositories, and other names/contact details generated with Faker. Native speakers created/reviewed the localized data. The release includes only selected train splits; test splits and some locales are not public.

However, the dataset uses an explicit Hugging Face access gate requiring the user to affirm that the dataset will not be redistributed outside an access gate. The card also includes a canary string explicitly instructing builders to keep benchmark data out of pretraining corpora. This is a benchmark-only resource, not training data. No access was requested and no gate terms were accepted. Any future use must retain the access gate and canary, comply with the exact redistribution condition, preserve locale/domain splits and review the source licences for names and geographic data.

Evidence:
- https://huggingface.co/datasets/lilt-ai/tau-bench-lilt
- https://huggingface.co/datasets/lilt-ai/tau-bench-lilt/blob/main/README.md
- https://github.com/lilt/tau-bench-lilt
- https://arxiv.org/abs/2611.07203

## AgentSuite τ-bench trajectories

**Disposition: HOLD; do not use for training or evaluation until dataset rights and provider-output terms are established.**

The public card describes trajectories from 30 models across 165 τ-bench tasks, with per-model JSONL files containing messages, model identifiers, user-model identifiers, sampling parameters, evaluation results and metadata. The reviewed card does not declare a dataset licence. These records are derivative model outputs and may include system prompts, user-simulator messages, tool calls and tool results. The terms applicable to the underlying benchmark do not automatically grant rights to redistribute or train on each provider's generated outputs, and the card does not provide a complete provider/model terms matrix or a record-level split/consent statement.

Do not treat the absence of a gated flag as a licence. Before reconsideration, obtain a dataset-content licence, provider/model-specific output rights, source revision, task lineage and clear train/evaluation separation. Keep all benchmark-derived traces outside training until those gates are resolved.

Evidence:
- https://huggingface.co/datasets/AgentSuite/tau-bench-trajectories
- https://huggingface.co/datasets/AgentSuite/tau-bench-trajectories/blob/main/README.md

## Cross-source controls

1. Maintain exact benchmark family/version identity; original τ-bench, τ², τ³, localized derivatives and evolving-tool variants are not interchangeable.
2. Preserve the publisher's train/test split and all gold/reference trajectories; test tasks and answers must remain protected from training, tokenizer fitting, synthetic-data generation and tuning.
3. A code repository's MIT licence does not automatically establish the licence of separately hosted dataset files.
4. Model-generated trajectories require model/provider-specific terms review and source revision lineage.
5. Respect access gates, non-redistribution requirements and explicit benchmark canaries. Do not request gated access or accept terms without source-specific user approval.
6. No source is approved for acquisition or training by this audit. No data was downloaded, copied, sampled, processed or assigned to train, train-validation, dev or final-held-out. No terms were accepted, permissions requested, contracts entered or payments made.
