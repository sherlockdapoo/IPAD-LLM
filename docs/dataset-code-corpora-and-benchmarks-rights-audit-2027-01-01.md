# Code corpora and programming-benchmark rights audit

**Research date:** 2027-01-01  
**Scope:** Documentation-only review of additional source-code corpora and programming benchmarks. This addendum supplements the existing code-generation/software-engineering benchmark audit (sections 252–255). No dataset payloads, source repositories, problem statements, patches, code samples or metadata were downloaded or processed.

## CodeSearchNet

**Disposition: CONDITIONAL/HOLD for a narrowly filtered, record-level subset; no blanket approval.**

The archived GitHub challenge repository describes approximately two million comment/code pairs from open-source libraries in Python, JavaScript, Ruby, Go, Java and PHP. It separates train, validation and test by repository so that code from the same repository does not cross those partitions. It also states that source-code licences are supplied with each language's data download in `_licenses.pkl`; the MIT licence displayed for the repository covers its code and documentation, not automatically every source-code example.

A future candidate would need the exact archived release, source repository and commit/file provenance, the per-record licence evidence, a commercial-use-compatible licence allowlist reviewed for the project's intended model and distribution, and repository-level deduplication across all other sources. Exclude missing, unknown, conflicting, non-commercial and otherwise incompatible records. Keep the official test partition and human evaluation annotations protected from all training and tokenizer-data use. The challenge repository was archived on 11 April 2023.

Evidence:
- https://github.com/github/CodeSearchNet
- https://github.com/github/CodeSearchNet/blob/master/LICENSE
- https://github.com/github/CodeSearchNet/blob/master/README.md

## Mostly Basic Python Problems (MBPP)

**Disposition: HOLD for training; conditional/hold for benchmark-only use pending confirmation of the original dataset-content grant.**

The original Google Research README describes roughly 1,000 crowd-sourced Python problems, each with a task description, a code solution and three automated tests. It identifies a hand-verified `sanitized-mbpp.json` subset. Its documented task-ID boundaries are: 11–510 test, 1–10 few-shot prompts (not training), 511–600 validation and 601–974 training. The original README does not itself state a dataset-content licence. A Hugging Face mirror labels its copy CC BY 4.0, but that secondary card is not sufficient by itself to resolve the original contributors' rights or whether the same grant covers all fields and versions. The repository's software licence must not be mistaken for a blanket licence to crowd-sourced problem text, solutions and tests.

Do not use task IDs 1–510 for pretraining, instruction tuning, tokenizer training or synthetic-data generation; keep the official test and prompt subsets protected. Before considering even the official training IDs, pin the original release and establish the dataset-content licence and contributor/source terms. The smaller hand-verified subset may improve quality but does not remove the rights question.

Evidence:
- https://github.com/google-research/google-research/tree/master/mbpp
- https://github.com/google-research/google-research/blob/master/mbpp/README.md
- https://huggingface.co/datasets/Muennighoff/mbpp

## APPS (Automated Programming Progress Standard)

**Disposition: HOLD; no training or evaluation acquisition until problem-level source rights are resolved.**

The official repository describes a downloadable dataset of approximately 1.3 GB and links training and evaluation code. The Hugging Face card describes 10,000 English problem statements with Python solutions and input/output tests, split into 5,000 train and 5,000 test examples. Each row includes a source URL; its example points to Codeforces. The card displays an MIT label, but the presence of source URLs and externally authored competitive-programming problems means the repository/card label cannot be assumed to clear every source problem, solution, test case or embedded component. The reviewed official material does not establish a complete item-level rights chain for all upstream contest content.

Treat all 5,000 test examples as protected final-held-out benchmark material. Do not ingest their prompts, solutions or tests into training, tokenizer construction or synthetic generation. The 5,000 nominal training rows remain HOLD until their source platform, author/contributor, licence and applicable terms are verified record by record. Preserve source URLs and exact version identifiers in any future provenance ledger.

Evidence:
- https://github.com/hendrycks/apps
- https://huggingface.co/datasets/codeparrot/apps

## DS-1000

**Disposition: HOLD for training; conditional/hold for protected evaluation only after rights review.**

The official release describes a 1,000-problem data-science code-generation benchmark spanning seven Python libraries. The paper says the problems were collected from Stack Overflow and modified to reduce direct memorisation from the original posts. The repository's simplified format remains a test set and includes prompts, reference code, test-generation context and metadata. The reviewed README does not state a dataset-wide content licence. Modifying a prompt or code example does not itself establish rights to the source text or eliminate obligations attached to the underlying Stack Overflow contribution.

The project's existing Stack Exchange audit records that current dump access requires an affirmation against LLM training and that the Network Acceptable Use Policy prohibits automated collection for generative-AI/ML development absent express prior written consent. DS-1000's curated release is not automatically the same access route, but its Stack Overflow source lineage makes that rights/terms conflict a blocking issue until reviewed and resolved. Keep all 1,000 benchmark items, reference solutions and tests outside training and tokenizer-data paths. Do not run its evaluation harness as part of this documentation review.

Evidence:
- https://github.com/xlang-ai/DS-1000
- https://proceedings.mlr.press/v202/lai23b.html
- https://github.com/StackExchange/StackExchange.DataExplorer (source-platform terms must be reviewed separately)
- https://stackoverflow.com/legal/terms-of-service

## CommitPackFT

**Disposition: CONDITIONAL/HOLD for a record-filtered candidate only; no blanket approval.**

The BigCode dataset card describes CommitPackFT as a filtered version of CommitPack containing commit messages intended to resemble natural-language instructions. It reports 702,062 samples and 1,545.02 MB across 277 languages. Each record can contain old and new full-file contents, a commit subject/message, language, repository name and a repository `license` field. The card lists multiple licence identifiers, including MIT, Apache-2.0, BSD, ISC, CC0, Unlicense, MPL, EPL, LGPL, AGPL, Artistic-2.0 and `unknown`. The OctoPack repository states that each sample has the licence of its source repository; the Hugging Face card's top-level `mit` metadata must therefore not be treated as overriding per-record source licences.

This is a materially more tractable candidate than the 4 TB CommitPack parent, but the card's row-level licence field is not a substitute for checking the actual repository licence file at the relevant commit, scope of coverage, embedded third-party files, attribution, and any later licence changes. Any future subset must retain commit SHA, repository, source file paths, exact licence evidence and removal status; exclude `unknown`, missing, conflicting or incompatible records; apply a legal-reviewed allowlist rather than treating all listed copyleft licences as automatically compatible; and split by repository (and deduplicate commit/file content) to prevent cross-split leakage. Commit messages may contain personal information or incidental secrets and require separate filtering. No acquisition is authorised by this audit.

Evidence:
- https://huggingface.co/datasets/bigcode/commitpackft
- https://huggingface.co/datasets/bigcode/commitpackft/blob/main/README.md
- https://github.com/bigcode-project/octopack
- https://github.com/bigcode-project/octopack/blob/main/README.md

## Cross-source controls

1. A repository's MIT/Apache software licence is not automatically the licence for every dataset record or upstream work.
2. Preserve source URLs, repository identifiers, immutable commit/revision IDs, file paths, record IDs, exact licence text, attribution and removal status.
3. Keep benchmark validation/test/final-held-out records, prompts, reference answers and tests out of training, tokenizer fitting and synthetic-data generation.
4. Split source-code corpora by repository, not by row, and deduplicate across corpus sources before assigning any records to train, train-validation, dev or final-held-out.
5. Review source platform terms separately from copyright licences; dataset redistribution or public availability does not itself grant LLM-training rights.
6. No source is approved for acquisition or training by this audit. No data was downloaded, copied, sampled, processed or assigned to any split. No access terms were accepted, permission requests made, contracts entered or payments made.
