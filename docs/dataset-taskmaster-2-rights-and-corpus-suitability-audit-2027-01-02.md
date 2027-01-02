# Taskmaster-2 rights, provenance and corpus-suitability audit — 2027-01-02

**Disposition: CONDITIONAL — research candidate only; HOLD acquisition and training pending independent privacy/participant-rights evidence, exact-scope legal review and owner approval.** The official dataset README gives an explicit CC BY 4.0 notice for the Taskmaster-2 work, but the reviewed public materials do not establish the consent/notice basis for reuse of crowdsourced participant utterances, the handling of personal information, or a dataset-specific withdrawal/removal process. This is not a legal clearance.

## 1. Exact source identity and revision

- Publisher/repository: Google Research Datasets, [google-research-datasets/Taskmaster](https://github.com/google-research-datasets/Taskmaster).
- Dataset: [TM-2-2020](https://github.com/google-research-datasets/Taskmaster/tree/d92cb6af3005f1dc09c39e75e7daf4a04905e00b/TM-2-2020).
- Inspected repository revision: `d92cb6af3005f1dc09c39e75e7daf4a04905e00b` (commit dated 2024-03-19; repository API reports it as the current master revision during this audit).
- TM-2 README blob: `bc3bf4ff7afb2f622569ade3ea2d46d99a6d80d3` (7,530 bytes).
- Repository is archived/read-only; GitHub repository metadata reports `archived: true`. No GitHub releases are published. Repository-level GitHub licence metadata is null; do not treat that metadata field as a denial or as a grant. The dataset-specific README notice is the relevant positive rights evidence.
- The README states that the Taskmaster-2 work is by Bill Byrne, Karthik Krishnamoorthi, Saravanan Ganesh, Amit Dubey, Kyu-Young Kim and Andy Cedilnik of Google LLC and is made available under Creative Commons Attribution 4.0. Preserve this attribution, the CC BY 4.0 licence link, and any required change indication. The exact legal scope over contributor utterances and all included annotations still requires review.

## 2. Documented dataset contents

The official README reports **17,289 dialogues** across seven JSON files:

| Domain/file | README dialogue count | File size (bytes) | Git blob SHA (not SHA-256) |
|---|---:|---:|---|
| restaurants / `restaurant-search.json` | 3,276 | 21,472,680 | `1a82c985f43d0e2390b1049e279352c6e523ce4c` |
| food ordering / `food-ordering.json` | 1,050 | 5,376,675 | `1637d76fc83ad7bd20814f8c11b9462c77af1cfc` |
| movies / `movies.json` | 3,047 | 21,189,893 | `4d0112272ce72d7b954f2a5a2a2b3d077513382c` |
| hotels / `hotels.json` | 2,355 | 22,507,266 | `5d68cd83f03a647b16b6c26dc298194b1532b99c` |
| flights / `flights.json` | 2,481 | 23,029,880 | `21c0317c583f3533e517a4e500aea7979de9e513` |
| music / `music.json` | 1,602 | 8,981,720 | `0463a81fec65fe7a708384a1b0f8a29ed4530953` |
| sports / `sports.json` | 3,478 | 19,549,440 | `e61ae729224b24c3ab6c812473396a93c78d8c80` |
| **Total** | **17,289** | **122,107,554** | — |

The total file size (about 116.45 MiB) is derived from GitHub Contents API metadata only; it is not a downloaded archive size, local disk measurement, or processing benchmark. The blob identifiers above are Git object IDs, not SHA-256 checksums. No corpus payload was fetched, sampled, parsed or retained.

Each dialogue has a `conversation_id`, an ordered `utterances` array and an `instruction_id`. Utterances contain an index, speaker (`USER` or `ASSISTANT`), text and segment annotations. The README says user turns are transcribed from spoken recordings of crowdsourced workers; assistant turns were originally written and then played through text-to-speech. Segment annotations were produced by two workers and both annotations are included.

## 3. Collection, transcription and content caveats

- TM-2 consists entirely of spoken two-person Wizard-of-Oz dialogues. Crowdsourced workers played users; trained call-centre operators played the assistant. The README says users were led to believe they were interacting with an automated system, while a human operator was behind the scenes. The reviewed README does not document the participant-information/consent wording, ethics review, retention policy or downstream AI-training consent basis.
- The seven domains include transactional and recommendation-style conversations. Some scenarios were based on real flight data found online; city choices were sometimes restricted by the task instructions. This can introduce named entities and incidental real-world references. The README does not establish that all utterances are fully synthetic or free of personal information.
- Transcription was checked in a separate task, but the README warns that typos, misspellings and ungrammatical sequences may remain. Where a dialogue did not make sense, transcribers could insert or delete turns or replace phrases to make it coherent. Shorthand and disfluencies were variably retained or corrected. Do not describe the transcript as a guaranteed verbatim record.
- The README states that both workers' annotations are included. Preserve annotation provenance and span offsets; do not silently collapse two annotations into one ground-truth label or duplicate the dialogue as if it were two independent conversations.
- Music-domain conversations may refer to YouTube tracks/videos sent by agents, but the README says those links are not included in the dialogues. Do not attempt to reconstruct or add external media.
- The README describes the data structure and methodology but does not publish a privacy statement, PII audit, participant consent/withdrawal terms, or a record-level source/rights manifest. Absence from the reviewed public documentation is an evidence gap, not proof that no such controls existed.

## 4. Rights and intended-use assessment

The dataset-specific README expressly identifies CC BY 4.0 and named authors. That is a meaningful positive signal for reuse of the released dataset as represented by its authors. However:
- the data contains text produced by crowdsourced workers and call-centre operators, and the README does not explain whether all participant contributions were covered by a licence/consent grant that permits redistribution and commercial machine-learning training;
- no participant-facing notice, consent terms, ethics approval record or withdrawal/removal procedure was located in the reviewed release materials;
- the README's author-level copyright notice does not independently prove that every embedded name, personal detail, third-party quotation or referenced real-world fact is free of separate rights/privacy concerns; and
- the repository has no machine-recognised top-level licence metadata, so preserve the dataset-specific README notice as the actual source evidence rather than assuming a blanket repository licence.

**Decision:** keep CONDITIONAL as a research candidate, with acquisition and training on HOLD until qualified legal review confirms the scope of the CC BY 4.0 grant for the participant-generated/transcribed content and the project's intended commercial training/model-weight distribution, and the privacy/consent evidence gap is resolved. Do not infer that CC BY 4.0 by itself answers privacy, data-protection or participant-consent questions.

## 5. Corpus suitability and future validation requirements

Potential value: modern conversational English, multi-turn interaction, dialogue acts/slot-like segment annotations, clarification and preference elicitation across several task domains. It is a supplementary dialogue source, not a broad factual-knowledge corpus. The content is task- and domain-shaped, and the flights/hotels/restaurants/sports/movie references are historical snapshots rather than current facts.

If the source is separately approved, a future validation plan must:
1. Pin the exact repository commit and each selected file path/blob ID; compute SHA-256 from the acquired bytes and retain a private manifest.
2. Reconcile the README's 17,289 count against parsed JSON counts by domain, unique conversation IDs, malformed records and annotation cardinality.
3. Preserve conversation IDs, utterance ordering, speaker roles, instruction IDs, segment offsets, annotation multiplicity and source revision.
4. Screen all selected text for personal information, contact details, identifying references, sensitive disclosures, harmful or age-inappropriate content, and third-party material. Quarantine uncertain records; do not log or publish raw sensitive text.
5. Treat `instruction_id` as a potential template/leakage grouping variable. At minimum, keep each conversation intact; design grouped split assignment that prevents the same instruction template/scenario family crossing train, train-validation, dev and final-held-out where applicable.
6. Measure exact duplicates, normalised duplicates, near-duplicates, domain balance, dialogue/utterance lengths, language quality, transcription defects and annotation agreement. Do not invent thresholds before an approved validation plan and actual measurements.
7. Retain the original dialogue and two annotation streams separately; document any derived training representation and all exclusions.
8. Review whether the source's transactional and search/recommendation content matches the model's intended capabilities; do not present its narrow domains as representative general conversation.
9. Obtain explicit owner approval for the exact immutable subset before any acquisition, processing or split assignment.

## 6. Current disposition and non-actions

- **Status: CONDITIONAL — research candidate only; acquisition/training HOLD.**
- No Taskmaster-2 dataset file, mirror, sample or audio was downloaded, fetched or retained. Only public repository metadata and README/ontology directory metadata were inspected.
- No licence was accepted, no provider contacted, no source approved, and no split assigned.
- No model, tokenizer, training, evaluation, application or infrastructure changes were made.
- This audit is a preliminary rights/provenance screen, not legal advice or final legal clearance.

## Primary evidence

- [Official TM-2 README at pinned revision](https://github.com/google-research-datasets/Taskmaster/blob/d92cb6af3005f1dc09c39e75e7daf4a04905e00b/TM-2-2020/README.md) — dataset notice, count, schema, collection and transcription notes.
- [Official repository metadata](https://api.github.com/repos/google-research-datasets/Taskmaster) — repository archived state and absence of a GitHub-recognised licence field.
- [Official data-directory metadata at pinned revision](https://api.github.com/repos/google-research-datasets/Taskmaster/contents/TM-2-2020/data?ref=d92cb6af3005f1dc09c39e75e7daf4a04905e00b) — seven JSON filenames, byte sizes and Git blob IDs; no payload retrieval.
- [Official ontology-directory metadata at pinned revision](https://api.github.com/repos/google-research-datasets/Taskmaster/contents/TM-2-2020/ontology?ref=d92cb6af3005f1dc09c39e75e7daf4a04905e00b) — seven domain ontology files.
- [Creative Commons Attribution 4.0 legal code](https://creativecommons.org/licenses/by/4.0/).

**Audit date:** 2027-01-02.


## 2027-01-02 Taskmaster-2 collection-methodology and participant-notice recheck

The archived Google Research Datasets repository's TM-2-2020 README was reopened. It confirms the dataset's stated 17,289-dialogue count and CC BY 4.0 notice. It also adds material detail to the participant-rights HOLD:

- TM-2 consists of spoken two-person dialogues collected using a Wizard-of-Oz setup. Crowdsourced workers played the user role and trained call-centre operators played the assistant role.
- The README says users were led to believe they were interacting with an automated system using text-to-speech, although a human operator was behind the interaction. It separately says workers and agents received instructions before connection to establish the role-play scenario and explain additional details. The README does not reproduce the exact participant-facing notice, clarify whether users were told the true human-operated nature before or after the interaction, or provide a debriefing statement.
- User turns are transcriptions of spoken recordings; assistant turns were originally written and then played using TTS. The repository describes transcription correction but says residual typos, misspellings and ungrammatical sequences may remain. The public dataset files are described as text; no audio files were accessed.
- The README schema describes conversation IDs and instruction IDs but does not document participant IDs, an anonymisation protocol, a PII screening process, a withdrawal/removal mechanism or an ethics/IRB approval. The absence of these details from the README is not proof that they never existed; they remain unverified.
- The repository was archived on 2026-04-19 and is read-only. The linked 2019 Taskmaster paper is for Taskmaster-1, not TM-2, and cannot be used as consent/ethics evidence for TM-2.

The explicit Wizard-of-Oz misdirection raises a stronger participant-notice concern than the earlier generic absence of consent documentation. CC BY 4.0 is useful copyright permission evidence but does not establish valid informed consent, data-protection compliance, permission to disclose transcribed speech, or a withdrawal process.

**Disposition strengthened to HOLD for acquisition and training.** Require the exact participant instructions/consent/debriefing text, any ethics/IRB determination, data-protection and withdrawal/removal evidence, and a privacy review of the text-only transcripts before reconsideration. No dialogue records, samples or audio were retrieved or inspected in this recheck.
