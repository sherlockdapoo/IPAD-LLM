# Preference-benchmark and reward-mixture rights audit

**Research date:** 2027-01-01  
**Scope:** Documentation-only review of Skywork Reward Preference 80K, OffsetBias and RewardBench. This addendum supplements the preference/reward-model audit (sections 320–324). No preference records, prompts, responses or benchmark examples were downloaded or processed.

## Skywork Reward Preference 80K v0.1 / v0.2

**Disposition: HOLD for future reward-model research; v0.1 is unsuitable for RewardBench evaluation because of documented contamination.**

The v0.2 card reports 77,016 preference pairs in one train split and says it is a subsampled mixture of HelpSteer2, OffsetBias, WildGuard-adversarial and the Magpie DPO series. The card says the maintainers did not modify the component records beyond subsampling. It documents removal of 4,957 pairs from Magpie-Ultra v0.1 because of significant n-gram overlap with RewardBench evaluation prompts. The v0.1 card reports 81,973 rows and explicitly warns that it contains those contaminated pairs. Neither reviewed card declares a dataset licence in its frontmatter.

The v0.2 decontamination is specific to RewardBench overlap; it does not clear source licences, provider terms or other benchmark contamination. The mixture inherits all component restrictions, including the ShareGPT-derived prompt issues in HelpSteer2 and the source-specific rights of OffsetBias, WildGuard and Magpie components. Require a full row-to-parent mapping, authoritative licence evidence for every component, exact revision, provider-output terms and broader evaluation-contamination review before reconsideration. v0.1 must not be used for RewardBench evaluation. This is preference/reward-model data, not baseline next-token pretraining.

Evidence:
- https://huggingface.co/datasets/Skywork/Skywork-Reward-Preference-80K-v0.1
- https://huggingface.co/datasets/Skywork/Skywork-Reward-Preference-80K-v0.2
- https://huggingface.co/datasets/Skywork/Skywork-Reward-Preference-80K-v0.2/blob/main/README.md
- https://arxiv.org/abs/2410.18451

## OffsetBias

**Disposition: CONDITIONAL/HOLD for future evaluator/reward-model research; prompt-source and generated-output terms remain unresolved.**

The NCSOFT card declares BSD-3-Clause and reports 8,504 pairwise preference examples intended to reduce common biases in judge/reward models. It says prompts are sourced from Alpaca, UltraChat, Evol-Instruct and FLAN; candidate responses were generated using GPT-3.5, GPT-4 and Claude 3 Opus. The card cautions that OffsetBias is a collection of counter-examples and should not be used alone to train an evaluator.

The BSD-3-Clause metadata is a useful release-level signal, but the prompt records inherit source-specific rights and terms. In particular, Evol-Instruct/WizardLM resources have an academic-only/non-commercial restriction in the reviewed official project disclaimer, and FLAN is a mixed-source collection. Generated responses require model-provider terms review. A future filtered subset would need exact prompt source IDs, response model/version, source licence and benchmark split mapping. Use only as an additional evaluator/reward-model dataset after those gates, not as standalone preference training or baseline pretraining.

Evidence:
- https://huggingface.co/datasets/NCSOFT/offsetbias
- https://huggingface.co/datasets/NCSOFT/offsetbias/blob/main/README.md
- https://github.com/ncsoft/offsetbias
- https://arxiv.org/abs/2407.06551

## RewardBench

**Disposition: CONDITIONAL/HOLD for protected evaluation only; EXCLUDE from training, tokenizer fitting and synthetic-data generation.**

The AllenAI card declares ODC-BY and reports 5,123 raw records and 2,985 filtered evaluation prompts. It is a benchmark for reward models across chat, difficult chat, safety and reasoning subsets, with prompt/chosen/rejected fields and source subset IDs. The card identifies component test sets from AlpacaEval, MT-Bench, LLMBar, XSTest, Do-Not-Answer, HumanEvalPack and PRM-Math/PRM800K, among others.

The ODC-BY label on the assembled benchmark does not automatically clear every upstream prompt and response. Preserve the exact filtered/raw split and subset IDs, review the rights of each component and keep all benchmark prompts and chosen/rejected answers protected. Never use RewardBench examples for training, tokenizer fitting, synthetic prompt generation or model selection. The documented v0.1 contamination in Skywork Reward Preference 80K is a reminder that evaluation leakage must be checked across derivative preference corpora.

Evidence:
- https://huggingface.co/datasets/allenai/reward-bench
- https://huggingface.co/datasets/allenai/reward-bench/blob/main/README.md
- https://github.com/allenai/reward-bench
- https://arxiv.org/abs/2403.13787

## Cross-source controls

1. Preference/reward datasets are future-stage resources; do not merge them into baseline next-token training without a separate objective and data approval.
2. Preserve source, parent row ID, source revision, original split, response model/version and annotation/ranking provenance.
3. Keep RewardBench and every component evaluation split protected from training, tokenizer fitting and synthetic-data generation.
4. Exclude Skywork v0.1 from RewardBench evaluation; v0.2 still requires source-rights and broader contamination review.
5. No source is approved for acquisition or training by this audit. No data was downloaded, copied, sampled, processed or assigned to train, train-validation, dev or final-held-out. No terms were accepted, permissions requested, contracts entered or payments made.
