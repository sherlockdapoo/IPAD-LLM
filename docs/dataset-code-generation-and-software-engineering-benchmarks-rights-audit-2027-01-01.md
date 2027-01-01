# Code-generation and software-engineering benchmark rights audit

**Research date:** 2027-01-01  
**Scope:** Documentation-only review of code-generation and software-engineering benchmark sources. No dataset payloads, repositories, problem statements, patches or code samples were downloaded or processed.

## HumanEval

**Disposition: CONDITIONAL for evaluation-only use; exclude from training pending separate approval.**

The official OpenAI repository describes HumanEval as a hand-written evaluation set of programming problems and warns that its harness executes untrusted model-generated code; this audit does not provide or recommend running that harness. The repository is deprecated and unmaintained. Its repository licence is MIT, and the official Hugging Face dataset card identifies the dataset as MIT-licensed and reports 164 test examples with prompts, canonical solutions, tests and entry points.

The visible dataset-card licence is stronger evidence for dataset content than a repository software licence alone, but the release still needs an immutable revision, file-hash inventory and confirmation that the exact files and all embedded material are covered by the stated grant. Because HumanEval is a recognised benchmark and has a single test split, preserve all 164 tasks as final-held-out evaluation material; do not use prompts, canonical solutions or tests in pretraining, instruction tuning, tokenizer training or synthetic-data generation. Add contamination checks against any future training sources.

Evidence:
- https://github.com/openai/human-eval
- https://github.com/openai/human-eval/blob/master/LICENSE
- https://huggingface.co/datasets/openai/openai_humaneval

## CodeContests

**Disposition: CONDITIONAL/HOLD; no acquisition until upstream source rights are resolved.**

The official Google DeepMind repository describes a competitive-programming dataset used for AlphaCode. It identifies five upstream platforms: Aizu and AtCoder via Project CodeNet; CodeChef and part of Codeforces via Description2Code; Codeforces material also sourced directly; and HackerEarth via Description2Code. It contains problem statements, paired input/output tests, and both correct and incorrect human solutions. The documented release is approximately 3 GiB and separates training, validation and test files.

The repository states that its code is Apache-2.0 and non-code materials are CC BY 4.0. It also expressly warns that third-party software, libraries, code or data may be governed by separate terms and makes no representation about rights to use those materials. The top-level CC BY notice therefore cannot be treated as conclusive clearance for every contest problem, test, solution or upstream record. The repository was archived on 6 December 2024, so the exact snapshot and its source metadata must be pinned.

Before any acquisition, require record-level source identifiers, original platform terms, contributor/author rights, exact licence scope, attribution data and a process for removing disputed records. Keep the official validation and test files protected and outside every training manifest. Do not infer that CodeNet or Description2Code source terms automatically cover all contest records.

Evidence:
- https://github.com/google-deepmind/code_contests
- https://github.com/google-deepmind/code_contests/blob/main/README.md
- https://github.com/IBM/Project_CodeNet
- https://github.com/ethancaballero/description2code

## SWE-bench

**Disposition: HOLD for training; CONDITIONAL/HOLD as a protected evaluation benchmark.**

The official SWE-bench project describes a benchmark built from real GitHub issues and associated pull requests. Its original overview reports 2,294 task instances collected from 12 Python repositories. The dataset structure includes issue title/body, repository identifier, base commit, gold patch, test patch, test outcomes and environment/version information. Current project materials describe multiple variants, including Lite, Verified, Multimodal and Multilingual; each release must be reviewed independently.

The repository identifies its project code as MIT-licensed. That does not establish that every embedded issue statement, repository file, patch, test, dependency or third-party contribution is licensed under MIT. Each instance inherits a potentially mixed rights chain from the source repository and the relevant GitHub contributions. The dataset card's presence on Hugging Face is not itself a rights grant. Issue text may also contain user-provided material and identifiers, so privacy and data-minimisation review is required.

Treat SWE-bench as an evaluation resource only unless the project later obtains a complete, compatible rights basis for each included component. Keep benchmark prompts, gold patches, tests and derived task records out of training and synthetic-data generation. Preserve the benchmark's exact version, repository commit references and instance IDs. Do not execute benchmark patches or generated code as part of this dataset-rights audit.

Evidence:
- https://www.swebench.com/original
- https://github.com/SWE-bench/SWE-bench
- https://github.com/SWE-bench/SWE-bench/blob/main/README.md
- https://huggingface.co/datasets/SWE-bench/SWE-bench

## The Stack v2 — current terms and removal-process recheck

**Disposition: HOLD; no access agreement or bulk acquisition authorised.**

The current official dataset card states that bulk download requires an agreement with Software Heritage and INRIA; model training must adhere to Software Heritage's principles for language-model training; source files retain their original repository licences and attribution obligations; and users who access the dataset agree to keep their copy updated to the latest usable version. The card also states that access shares the user's contact details with dataset maintainers. The opt-out project says accepted removals are excluded from the next dataset iteration and current/future model training.

These conditions add operational and governance obligations beyond a simple licence label. A user must not access gated files or accept terms on behalf of this project without explicit approval. Even a future approved narrow subset would require source-level licence evidence, provenance, attribution, secret/privacy/security filtering, opt-out refreshes and a documented deletion/rebuild procedure. The full collection is not a practical acquisition target for the project's current laptop and storage constraints.

Evidence:
- https://huggingface.co/datasets/bigcode/the-stack-v2
- https://github.com/bigcode-project/opt-out-v2
- https://www.bigcode-project.org/docs/about/the-stack/

## Cross-source benchmark and rights controls

1. Keep repository software licences separate from dataset-content licences and upstream source-work rights.
2. Record exact release/revision, source repository, instance ID, commit hash, source platform, content licence, attribution requirements and any opt-out/removal state.
3. Protect all official validation/test/final evaluation material; HumanEval's complete 164-task test set and SWE-bench benchmark instances are not training data.
4. For CodeContests, retain official split identities and resolve each upstream platform's terms before considering even its nominal training split.
5. For SWE-bench, treat issue bodies, patches, tests and repository snapshots as distinct rights-bearing components; do not infer a blanket MIT grant from the harness repository.
6. Never accept gated terms, sign agreements, submit permission requests or access restricted dataset payloads without explicit user approval.
7. No source is approved for acquisition or training by this audit. No data was downloaded, copied, sampled, processed or assigned to train, train-validation, dev or final-held-out manifests.
