# Dataset discovery addendum — CC0 speech text, community learning resources and technical Q&A (2027-01-01)

**Scope:** A source-level review of Mozilla Common Voice, Saylor University original educational content, Wikiversity and Stack Exchange/Stack Overflow public Q&A and data-dump access. This is a preliminary rights/provenance screen, not legal advice or final clearance. No dataset payloads, sentence records, posts, course materials, audio or user contributions were downloaded, sampled, copied or processed.

## 84. Mozilla Common Voice English sentence text — CONDITIONAL, high-priority narrow text candidate

| Field | Assessment |
|---|---|
| Source | [Mozilla Common Voice dataset documentation](https://common-voice.github.io/common-voice-docs/en/datasets/), [sentence collection guidelines](https://common-voice.github.io/common-voice-docs/en/contribute/guidelines/sentences/) and [data-rights documentation](https://common-voice.github.io/common-voice-docs/en/datasets/data-rights/). |
| Content | Crowdsourced multilingual speech-recognition data. Each entry links an audio clip to a sentence in TSV metadata. The English sentence text is potentially useful as a small, modern, spoken-language-style text supplement; it is not a long-form corpus or a natural multi-turn conversation dataset. |
| Rights | Mozilla's current documentation states language datasets are CC0, unless a particular domain-specific dataset has another licence. The sentence-collection guidance requires sentences to be public domain/CC0 and to carry a source citation. |
| Access and versioning | From Common Voice 23.0 onward, datasets are exclusively distributed through Mozilla Data Collective (MDC). Releases are versioned and typically appear about quarterly; each release includes a complete version and a delta. |
| Quality controls | Sentence guidelines require fewer than 15 words, correct grammar/spelling/punctuation, no numbers or special characters except where needed, and ideally natural, speakable sentences. |

**Disposition: CONDITIONAL — text-only candidate, not approved.**

Potentially include only the English sentence text whose source/citation and CC0 status are preserved. Do not ingest the audio, speaker identifiers, demographic attributes, validation metadata or other personal/sensitive fields into the language-model text corpus. The dataset's speech-recognition purpose creates a strong short-sentence bias: it cannot replace books, explanatory prose, dialogue, reasoning or technical documentation.

Before any acquisition:
- Use only an official MDC release and record the exact dataset name, language, release/version, download terms, file list, SHA-256 hashes and retrieval date. Do not mirror or redistribute the complete dataset outside the access model documented by Mozilla.
- Confirm the selected English dataset's own licence metadata; the general CC0 statement is subject to domain-specific exceptions.
- Retain sentence IDs and original source citations. Do not treat the CC0 label as permission to discard provenance or to ingest sentences whose underlying source cannot be verified.
- Exclude audio, speaker IDs, contributor profiles and demographic fields from this text-only project. The dataset documentation describes demographic fields such as age, sex and accent, and the legal terms prohibit attempting to identify speakers.
- Preserve the release's validated/invalidated/other distinctions during analysis. Do not silently promote unvalidated sentences into training.
- The official train/dev/test split is speaker-disjoint for speech evaluation. If text sentences are considered for LM training, keep a separate provenance-aware split policy and deduplicate repeated sentence strings across partitions; do not claim the speech split is an LM benchmark.
- Measure unique sentence count, source concentration, lexical diversity, sentence length, spelling/grammar quality, duplication, boilerplate and domain balance. The under-15-word constraint makes this a narrow supplement.
- Keep the original source licence/citation for each sentence in the source manifest and exclude any item with unclear or non-CC0 rights.

Primary evidence:
- [Mozilla Common Voice datasets — current MDC access, CC0 default, data layout and release structure](https://common-voice.github.io/common-voice-docs/en/datasets/)
- [Mozilla Common Voice sentence-collection guidelines — CC0, citations and quality requirements](https://common-voice.github.io/common-voice-docs/en/contribute/guidelines/sentences/)
- [Mozilla Common Voice data rights — CC0 dedication and source-owner waiver](https://common-voice.github.io/common-voice-docs/en/datasets/data-rights/)
- [Mozilla Common Voice legal terms — effective 31 October 2025](https://commonvoice.mozilla.org/en/terms)

## 85. Saylor University original course framing and learning resources — CONDITIONAL, item-level only

Saylor University states that its course outlines, syllabi, framing notes and other original content attributed to Saylor University are generally licensed under CC BY 4.0. It also explains that courses are compilations: many linked learning resources are third-party works with different terms, including non-commercial, academic-only, standard-permission or all-rights-reserved material. Final-exam question banks and answers are expressly not licensed for reuse.

**Disposition: CONDITIONAL — only individually identified Saylor-authored CC BY 4.0 text; not a whole-course corpus.**

The course page or the fact that a resource is freely accessible is not sufficient rights evidence. The original Saylor-authored framing material is a possible small educational-text source; third-party readings, embedded resources, exams, assessment answers, logos and partner content must remain excluded unless their own rights are independently verified.

Before any acquisition:
- Identify the exact Saylor-authored text and retain its item-level creator, URL, licence notice and version/date.
- Separate original course structure/framing from linked or embedded third-party readings and media. Never inherit the Saylor CC BY 4.0 licence for third-party resources.
- Exclude final exam banks, exam questions/answers and individual exam attempts unless separate written permission is obtained.
- Exclude academic-only, non-commercial, standard-permission and all-rights-reserved resources from the commercial-training candidate set.
- Preserve CC BY 4.0 attribution and modification notices. Do not assume a course bundle has a single licence.
- Assess educational accuracy, level, topic coverage, duplication, stale course references and whether the material is mostly navigation/instructions rather than substantive explanatory prose.

Primary evidence:
- [Saylor University — Open Content](https://www.saylor.org/OpenContent)
- [Saylor University — Licensing Information](https://saylor.org/LicensingInformation)

## 86. Wikiversity educational material — CONDITIONAL / HOLD pending per-page rights and quality review

Wikiversity is a collaborative learning-resource project. Its copyright policy states that text is generally made available under Creative Commons Attribution-ShareAlike and GNU Free Documentation License terms. The project also warns that copied material with incompatible or unclear terms must be flagged, and that some works require explicit permission from their authors.

**Disposition: CONDITIONAL / HOLD — potentially useful educational material, but no blanket corpus clearance.**

The CC BY-SA/GFDL copyleft conditions permit commercial reuse subject to licence obligations, attribution and applicable terms. They introduce the same model/checkpoint distribution and attribution questions already identified for other Wikimedia text. A site-level statement does not prove every page is wholly covered: pages can contain copied or third-party material, external images, code, embedded media or historical content with separate terms.

Before any acquisition:
- Pin exact page revisions and record page IDs, revision IDs, author attribution, source links and the applicable licence notice.
- Exclude pages carrying copyright warnings, unresolved permission notices, copied third-party works or ambiguous licence metadata.
- Exclude images, audio, video, diagrams and other non-text media unless independently cleared.
- Preserve attribution and licence/version information; obtain qualified review of CC BY-SA/GFDL implications for corpus transformations and intended checkpoint/model distribution.
- Review content for stale lesson plans, unsourced claims, vandalism, duplicate material, learner submissions containing personal information, and uneven subject/age-level coverage.
- Keep Wikiversity distinct from Wikibooks and Wikipedia in the manifest; shared Wikimedia infrastructure does not make their content inventories or quality profiles interchangeable.

Primary evidence:
- [Wikiversity — Copyrights](https://en.wikiversity.org/wiki/Wikiversity:Copyrights)
- [Wikiversity — Copyright issues](https://en.wikiversity.org/wiki/Wikiversity:Copyright_issues)
- [Wikimedia Foundation — Terms of Use](https://foundation.wikimedia.org/wiki/Policy:Terms_of_Use)

## 87. Stack Exchange / Stack Overflow Q&A and public data dumps — HOLD; self-service dump is not an approved LLM-training route

Stack Exchange user contributions have date-dependent CC BY-SA terms: contributions before 8 April 2011 are under CC BY-SA 2.5; contributions from that date until 2 May 2018 are under CC BY-SA 3.0; contributions on or after 2 May 2018 are under CC BY-SA 4.0. The applicable licence is associated with each post revision and its timeline.

However, the current data-dump access process adds an important separate condition. Stack Overflow's published click-to-agree language says the dump is provided for the downloader's own use and projects that do not include LLM training, and that Stack Overflow may decline future dump access if the downloader distributes the file for LLM training. Its announcement directs parties interested in LLM training to a separate contact/partner route. Stack Overflow now advertises a separate Stack Data Licensing product for curated or continuous AI training/fine-tuning access.

**Disposition: HOLD — do not use the self-service public data dump for IPAD LLM training.** Consider only a separate, explicit written data-licensing agreement whose scope permits the intended model-training, processing, retention, redistribution and commercial/non-commercial uses. Do not treat the underlying CC BY-SA licence alone as resolving the separate dump-access agreement.

Before any reconsideration:
- Do not download or accept the self-service dump agreement for an LLM-training project.
- Obtain and review the complete written terms of any proposed Stack Data Licensing agreement before acquisition. Confirm exact sites, fields, historical/current coverage, refresh rights, retention, derivative datasets, training, evaluation, model/checkpoint distribution, attribution, audit and termination obligations.
- If an authorised route is established, preserve each post and revision ID, creation/edit timestamps, site, author attribution, tags, score and licence version. Apply the date-based licence to the relevant revision rather than assigning one blanket licence to every row.
- Exclude deleted/private content, personal data, secrets, credentials, spam, abusive content, low-quality answers and posts whose rights/provenance are uncertain.
- Keep comments, edits, code snippets, images and embedded third-party content separately classified; a post's licence does not necessarily clear every linked asset or quoted work.
- Avoid benchmark leakage. Separate training candidates from protected evaluation material and deduplicate by post/revision lineage, not just normalised text.
- Treat community moderation and votes as useful signals, not guarantees of truth, safety, currentness or technical correctness. Code and technical answers may be obsolete or context-dependent.
- Do not rely on third-party mirrors or Hub cards to override Stack Exchange's current official access terms.

Primary evidence:
- [Stack Overflow Help Center — post and revision licence dates](https://stackoverflow.com/help/licensing)
- [Stack Exchange — change to the data-dump process and LLM-training click-to-agree terms](https://meta.stackexchange.com/questions/401324/announcing-a-change-to-the-data-dump-process)
- [Stack Overflow Public Network Terms of Service](https://stackoverflow.com/legal/terms-of-service/public)
- [Stack Overflow — Stack Data Licensing](https://stackoverflow.co/data-licensing/)

## 88. Comparative decision and controls

| Candidate | Current decision | What may be reconsidered |
|---|---|---|
| Mozilla Common Voice English sentence text | **CONDITIONAL** | Official MDC English text-only release; verify CC0 and source citations, exclude audio and demographic/speaker fields. |
| Saylor University original educational framing | **CONDITIONAL** | Individually identified Saylor-authored CC BY 4.0 text only; no whole-course or third-party bundle reuse. |
| Wikiversity | **CONDITIONAL / HOLD** | Page/revision-level text with clear CC BY-SA/GFDL provenance, subject to copyleft and quality review. |
| Stack Exchange / Stack Overflow | **HOLD** | Only a separate written data-licensing route explicitly permitting the intended LLM training; not the self-service public dump. |

For all four sources, acquisition remains blocked until the project has an approved source manifest, immutable revision/file hashes, item-level rights and provenance, privacy/safety filters, duplicate and contamination checks, and a recorded decision. Any approved text must be assigned to the appropriate train/train-validation/dev/final-held-out manifests without moving protected evaluation material into training.

**No source in this addendum is approved for acquisition or training.** No datasets, posts, course materials, Common Voice sentences, audio or metadata were downloaded, copied, sampled or processed. No model, tokenizer, training configuration or infrastructure was changed.
