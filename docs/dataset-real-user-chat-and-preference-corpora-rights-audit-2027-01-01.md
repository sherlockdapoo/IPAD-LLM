# Real-user chat and preference-corpus rights audit

**Research date:** 2027-01-01  
**Scope:** Documentation-only review of real-user conversation and model-preference datasets. This addendum supplements the ShareGPT/LMSYS review (sections 302–306 and 312–315). No conversation payloads, prompts, completions, user records or metadata were downloaded or processed.

## WildChat-1M

**Disposition: HOLD; do not ingest real-user conversation records pending a separate privacy, consent and rights assessment.**

The current card revision reports 837,987 train rows (approximately 6.84 GB expanded) and declares ODC-BY. The dataset summary describes one million human-user/ChatGPT conversations collected by offering users access to GPT-3.5 and GPT-4. The record schema includes conversation text, timestamps, country/state inferred from IP, hashed IP addresses, request headers, moderation outputs and redaction flags. The card says the data was de-identified using Microsoft Presidio and author-written rules, and records multiple content-removal updates, including a December 2026 removal of conversations containing exposed credentials. It also states that the currently reviewed version has removed conversations flagged as toxic, while a separate full version exists.

An ODC-BY database licence does not by itself settle rights in user-authored conversation content, consent scope, provider terms, privacy/re-identification risk or the handling of location and request-header metadata. Hashed IPs and headers can still enable linkage. The update history demonstrates that removal requests and data corrections can arise after publication. Do not acquire or use this corpus without a dedicated governance review, proof that collection consent covers model training and intended distribution, a data-minimisation plan, deletion propagation and a decision on whether all user metadata must be excluded.

Evidence:
- https://huggingface.co/datasets/allenai/WildChat-1M
- https://huggingface.co/datasets/allenai/WildChat-1M/blob/main/README.md
- https://arxiv.org/abs/2405.01470
- https://opendatacommons.org/licenses/by/1-0/

## Chatbot Arena Conversations

**Disposition: HOLD for prompt-only consideration after privacy/consent review; EXCLUDE model outputs under the current commercial-training-compatible policy. Do not accept gated terms during this audit.**

The card reports 33,000 cleaned conversations from 13,383 users, collected on Chatbot Arena. Records include user prompts, two model conversations, preference votes, anonymised user IDs, language, timestamps and moderation/toxicity annotations. The authors say consent was obtained through the collection site's terms and that they attempted to remove personally identifiable information, while retaining unsafe conversations for research. The card states that user prompts are licensed CC BY 4.0, but model outputs are CC BY-NC 4.0.

The model-output component is incompatible with the current commercial-training-compatible policy. The prompt-only component may be reconsidered only after verifying the exact consent terms, rights scope, privacy treatment and removal process; the user ID/timestamp and any residual personal data need minimisation. Keep the original conversations and preference labels out of tokenizer fitting and ordinary pretraining until that review is complete. The dataset is gated; no agreement was accepted and no access was requested.

Evidence:
- https://huggingface.co/datasets/lmsys/chatbot_arena_conversations
- https://huggingface.co/datasets/lmsys/chatbot_arena_conversations/blob/main/README.md
- https://arxiv.org/abs/2306.05685

## UltraFeedback

**Disposition: HOLD as an aggregate preference dataset; source-specific filtering and model-output terms required.**

The OpenBMB card declares MIT and describes 63,967 prompts sampled from six sources: TruthfulQA, FalseQA, Evol-Instruct, UltraChat, ShareGPT and FLAN. The prompts were sent to a pool of 17 models, producing four responses per prompt (about 256,000 responses), with GPT-4-generated textual/numeric feedback across instruction-following, truthfulness, honesty and helpfulness (about 380,000 feedback records). The card retains a `source` and source record `id`, which are important for provenance.

The aggregate MIT label does not resolve the prompt-source licences or the terms applying to outputs from commercial and open models. The source mixture includes ShareGPT and FLAN, which have separate rights/privacy gates; other source terms and benchmark contamination must be reviewed independently. This is a preference/reward-model dataset rather than a straightforward next-token corpus, so its immediate utility for the approved baseline is limited. Preserve prompt source IDs, model name/version, generation principle, annotations and exact revision. Do not train on benchmark-derived prompts or outputs until the original source splits and contamination state are verified.

Evidence:
- https://huggingface.co/datasets/openbmb/UltraFeedback
- https://huggingface.co/datasets/openbmb/UltraFeedback/blob/main/README.md
- https://github.com/thunlp/UltraFeedback
- https://arxiv.org/abs/2310.01377

## UltraFeedback Binarized Preferences Cleaned

**Disposition: HOLD as a derivative; inherit all unresolved UltraFeedback source restrictions.**

The Argilla card reports 60,917 training rows and declares MIT. It describes a cleaned binarized derivative of UltraFeedback and says it removes TruthfulQA contamination and some ShareGPT-origin records found to overlap with TruthfulQA. This is a targeted decontamination step, not a complete source-rights or benchmark-cleanliness guarantee. The derivative still depends on the upstream UltraFeedback prompts, model completions and preference annotations.

Keep the exact parent revision and transformation code. Verify every remaining prompt source, model-output term and annotation right; preserve the source/model fields; and independently confirm that no benchmark test material remains. Do not treat the single train split or MIT metadata as an independent grant or as proof of complete decontamination.

Evidence:
- https://huggingface.co/datasets/argilla/ultrafeedback-binarized-preferences-cleaned
- https://huggingface.co/datasets/argilla/ultrafeedback-binarized-preferences-cleaned/blob/main/README.md
- https://huggingface.co/datasets/openbmb/UltraFeedback

## Cross-source controls

1. Separate user-authored prompts, model-generated responses, preference votes, moderation labels and database rights; each can have different rights and governance requirements.
2. Minimise or exclude hashed IPs, inferred location, request headers, user IDs and timestamps unless a documented need and lawful basis are established.
3. Preserve consent scope, source ID, exact revision, model/version, original split, deletion state and transformation lineage.
4. Treat ODC-BY/CC database labels as distinct from rights in conversation content and from privacy obligations.
5. Keep real-user conversations and preference data outside the baseline training/tokenizer pipeline until separately approved; preserve benchmark decontamination boundaries.
6. No source is approved for acquisition or training by this audit. No data was downloaded, copied, sampled, processed or assigned to train, train-validation, dev or final-held-out. No gated terms were accepted, access requested, permissions sought, contracts entered or payments made.
