# Dataset discovery addendum — Schema-Guided Dialogue (2026-12-31)

**Scope:** Research-only review of Google's Schema-Guided Dialogue (SGD) and SGD-X releases. No dataset files were downloaded, processed, approved or assigned to splits.

## 73. Schema-Guided Dialogue dataset

| Source | Coverage / reported scale | Rights and provenance evidence | Current disposition |
|---|---|---|---|
| [Schema-Guided Dialogue (SGD)](https://github.com/google-research-datasets/dstc8-schema-guided-dialogue) and [SGD-X](https://github.com/google-research-datasets/dstc8-schema-guided-dialogue/tree/master/sgd_x) — official Google Research Datasets repository | Official README reports more than 20,000 annotated multi-domain task-oriented conversations across 20 domains. Its detailed DSTC8 statistics report 16,142 train dialogues, 2,482 dev dialogues and 4,201 test dialogues (22,825 total), with 329,964 train turns, 48,726 dev turns and 84,594 test turns. TFDS documents release version 1.0.0 and a 35.12 MiB download size. SGD-X adds five crowdsourced linguistic schema variants per original schema. | The official repository README explicitly releases both SGD and SGD-X under CC BY-SA 4.0 and includes the full licence text. The README states that dialogue outlines were generated with a simulator and natural-language utterances were collected from paid crowdworkers; SGD-X schema variants were also written by hundreds of paid crowdworkers. The dataset includes natural-language schemas, service descriptions, slot values, utterances, dialogue acts, state annotations and service-call/result fields. GEM's card identifies English-only language and reports no PII, but the original release does not provide crowdworker demographic details; this third-party metadata is not a substitute for independent privacy review. | **CONDITIONAL / HOLD for training pending ShareAlike and privacy review.** Commercial use is allowed by CC BY-SA 4.0, but the attribution and ShareAlike conditions require specialist review for the intended dataset transformations and model/checkpoint distribution. Pin the official repository snapshot and file hashes; inspect schema text, utterances, annotations and service-result fields separately; verify the scope of the licence and exclude any third-party material or sensitive values. |
| [SGD-X schema variants](https://github.com/google-research-datasets/dstc8-schema-guided-dialogue/tree/master/sgd_x) — benchmark extension | Five crowdsourced linguistic variants are supplied for each original schema to test robustness to changes in wording. The official README describes conversion scripts that apply these variants to dialogues. | The official README places SGD-X under the same CC BY-SA 4.0 release notice. The variants are crowdworker-authored paraphrases of schemas, not an independent broad-dialogue corpus. They are closely coupled to SGD dialogue/service structures and may create direct benchmark leakage if included indiscriminately in training. | **HOLD as a training source; preserve as a protected robustness benchmark.** Keep SGD-X separate from training and tokenizer fitting unless a future, explicit data-use design and split policy establishes a safe, non-leaking use. |

## 74. Split, provenance and quality controls

- Preserve the official train/dev/test dialogue-level boundaries. The source README states that unseen services/domains occur in evaluation sets; do not flatten these distinctions or move examples across splits.
- The official DSTC8 description reports lower-cased token counts, but those are source-reported statistics and not IPAD LLM tokenizer counts. Recount only after any later-approved acquisition, canonical serialization and use of the versioned project tokenizer.
- Treat complete dialogues as indivisible split groups. Do not allow turns, service calls, schema variants or paraphrase siblings from one dialogue/schema lineage to cross training and held-out sets.
- Keep SGD-X out of training and tokenizer fitting by default. It is a robustness benchmark built from linguistic variants of SGD schemas and could leak evaluation phrasing or schema structure.
- Review crowdworker-generated utterances and schema paraphrases for privacy, consent/terms, quality, duplicated templates, malformed annotations and third-party material. The GEM card's “no PII” field is a secondary assertion, not proof that every record is free of personal information.
- CC BY-SA 4.0 is not a blanket approval for model weights or downstream distribution. Record attribution, modification and ShareAlike analysis for the precise intended use before any acquisition decision.
- The official repository is archived; record the exact immutable commit, release files and SHA-256 values before considering reproducible acquisition. A branch name such as `master` is not a sufficient version pin.
- No source is approved by this addendum. No files were downloaded or processed.

## Primary evidence reviewed

- Official Google Research Datasets README and data description: https://github.com/google-research-datasets/dstc8-schema-guided-dialogue/blob/master/README.md
- Official CC BY-SA 4.0 licence text: https://github.com/google-research-datasets/dstc8-schema-guided-dialogue/blob/master/LICENSE.txt
- Official DSTC8 dataset statistics and split description: https://github.com/google-research-datasets/dstc8-schema-guided-dialogue/blob/master/dstc8.md
- TensorFlow Datasets schema_guided_dialogue catalogue, version, download size and split counts: https://www.tensorflow.org/datasets/catalog/schema_guided_dialogue
- GEM dataset card, English-language and crowdworker metadata: https://gem-benchmark.com/data_cards/schema_guided_dialog

**Disposition summary:** SGD is CONDITIONAL/HOLD pending ShareAlike implications, exact release pinning and independent privacy/quality review. SGD-X is HOLD as a training source and should remain a protected robustness benchmark. No data is approved, downloaded or processed.
