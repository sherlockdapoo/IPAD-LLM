# Dataset discovery addendum — persona-based and technical-support dialogue audit (2027-01-01)

**Scope:** Documentation-only review of Synthetic-Persona-Chat, its Persona-Chat seed lineage, the Ubuntu Dialogue Corpus v2, DailyDialog and EmpatheticDialogues. No dataset payloads, dialogue examples or records were downloaded, copied, sampled, processed, approved or assigned to splits. This is a preliminary source screen, not legal advice or final rights clearance.

## 79. Google Synthetic-Persona-Chat — CONDITIONAL, strongest new dialogue lead

| Field | Assessment |
|---|---|
| Source | [Official Google Research dataset repository](https://github.com/google-research-datasets/Synthetic-Persona-Chat) and [Hugging Face dataset card](https://huggingface.co/datasets/google/Synthetic-Persona-Chat). |
| Content | English persona-based multi-turn dialogue. The official README describes two components: 4,723 personas and 10,906 synthetic conversations reusing Persona-Chat profile pairs; and 5,648 new synthetic personas with 11,001 synthetic conversations. |
| Method | The paper describes a Generator-Critic process: an LLM generates conversations and a mixture of expert LLMs selects/refines them for persona faithfulness and quality. This is model-generated text, not a natural human-to-human dialogue corpus. |
| Rights evidence | The official repository README and dataset loader explicitly state CC BY 4.0 for the dataset. The Hugging Face card also labels the release CC BY 4.0. The dataset repository is archived; the reviewed upstream main commit is `1f367a0f05d388ca96ebbbc9e5752ab19ac76510`. The inspected Hugging Face revision is `a520ad7f999ca7e6dfdc25fed9f5070bf6f87b42`. |
| Data layout | The official loader defines a `full` configuration containing train, validation, test and a separate `synthetic` split. The `persona-chat-compatible` configuration contains the Persona-Chat-aligned train/validation/test splits and does not append the separate synthetic split. The official README's 10,906 and 11,001 counts refer to conversations, not token counts. |

**Disposition: CONDITIONAL — high-priority synthetic dialogue candidate, not approved.**

The separate `synthetic` split (new synthetic personas and conversations) is the most promising component for further review because it avoids directly reusing Persona-Chat persona profiles. The Persona-Chat-aligned component reuses original profile pairs, so its rights and provenance must be checked against the upstream Persona-Chat release rather than relying only on the SPC collection-level licence.

Before any acquisition:
- Pin the exact upstream repository commit, Hugging Face revision, individual file hashes and loader version. The upstream repository is archived, which helps snapshot stability but does not replace file-integrity verification.
- Reconcile the official README's component counts with the actual CSV row counts only after acquisition is separately approved; do not infer counts from approximate Hub size labels.
- Keep the Persona-Chat-aligned component separate from the new synthetic-persona component. Do not merge them into one undifferentiated corpus.
- For the Persona-Chat-aligned component, verify that the upstream Persona-Chat licence documentation covers the exact persona text and intended reuse. Do not assume that an unrelated ParlAI software licence grants rights in task data.
- Preserve the original train/validation/test boundaries for the aligned component. The separate synthetic split has no equivalent independent benchmark status; any later train/dev/test split must be designed by persona and conversation group after checking profile and text overlap.
- Measure repeated templates, lexical diversity, conversation length, persona faithfulness, contradictions, factuality, unnatural turn patterns and generated-content artefacts. The paper's model-based quality results are not a substitute for an independent IPAD LLM quality audit.
- Check for personal information or accidental real-world identifiers in generated text and persona fields, even where personas are described as synthetic.
- Preserve CC BY 4.0 attribution, source notices, change records and a source manifest. Obtain qualified review of the licence's application to the intended processed corpus and model/checkpoint distribution.

Primary evidence:
- [Official repository README and component counts](https://github.com/google-research-datasets/Synthetic-Persona-Chat/blob/main/README.md)
- [Official loader: licence, component description and split configuration](https://github.com/google-research-datasets/Synthetic-Persona-Chat/blob/main/Synthetic-Persona-Chat.py)
- [Hugging Face dataset card](https://huggingface.co/datasets/google/Synthetic-Persona-Chat)
- [Jandaghi et al., Faithful Persona-based Conversational Dataset Generation with Large Language Models, Findings of ACL 2024](https://aclanthology.org/2024.findings-acl.904/)

## 80. Persona-Chat — upstream rights and mirror-metadata boundary

Persona-Chat consists of crowdworker conversations in which paired workers are assigned personas and asked to get to know one another. The official ParlAI task documentation describes this collection method. The task directory contains a separate `LICENSE_DOCUMENTATION` file whose licence text is Creative Commons Attribution 4.0 International.

**Disposition: CONDITIONAL / upstream rights evidence identified, but exact scope still requires verification.**

The task-specific CC BY 4.0 licence documentation is materially stronger evidence than a third-party mirror's metadata, but the project must still verify that it applies to the exact Persona-Chat dialogue and persona records selected, and that the licensor had authority over the rights being granted. A Hugging Face mirror such as `anezatra/persona-chat` carries an Apache-2.0 metadata tag, but its card does not establish an independent provenance chain or a separate grant from the original data creators. That mirror tag must not be treated as a replacement for the upstream dataset terms.

The official task description identifies crowdworker-authored personas and conversations. Retain attribution and original task/source identifiers; review privacy, accidental personal information and any other third-party content. Keep this source distinct from Synthetic-Persona-Chat's generated dialogue and do not assume the two have identical data rights or quality properties.

Primary evidence:
- [Official ParlAI Persona-Chat task description](https://github.com/facebookresearch/ParlAI/blob/main/parlai/tasks/personachat/README.md)
- [Persona-Chat task-specific licence documentation](https://github.com/facebookresearch/ParlAI/blob/main/parlai/tasks/personachat/LICENSE_DOCUMENTATION)
- [ParlAI Persona-Chat project page](https://parl.ai/projects/personachat/)
- [Zhang et al., Personalizing Dialogue Agents](https://arxiv.org/abs/1801.07243)

## 81. Ubuntu Dialogue Corpus v2 — HOLD pending dataset-content rights and privacy review

The Ubuntu Dialogue Corpus is based on multi-turn technical-support conversations from Ubuntu IRC channels. The v2 release is preferred over v1 by the corpus author. Its repository README documents time-separated train, validation and test periods, revised context sampling, changes to tokenization/entity replacement and a corrected negative-response sampling procedure. The v2 ranking-task generator downloads the underlying one-to-one dialogue logs and constructs response-ranking examples.

**Disposition: HOLD.**

The public repository's Apache-2.0 licence is for the dataset-generation software; it does not, by itself, grant rights to the underlying IRC messages. The inspected corpus landing page and v2 README do not provide a sufficiently clear, explicit dataset-content licence for commercial language-model training. Public availability of IRC logs is not equivalent to a commercial training grant.

Before reconsideration:
- Establish the rights holder and exact terms for the underlying IRC messages, not merely the Apache licence for the processing scripts.
- Verify the precise v2 source snapshot, metadata files, generation parameters and output hashes. Do not mix v1 and v2; the authors state their results are not equivalent.
- Inspect whether usernames, timestamps, hostnames, issue details or other personal/confidential information remain in the source or generated examples. Public channel visibility does not eliminate privacy and contextual-integrity concerns.
- Review whether the content contains credentials, network identifiers, security-sensitive troubleshooting details or other material that should be filtered before any future use.
- Preserve the v2 time-based train/validation/test boundaries. Do not move validation/test conversations into training, and deduplicate by original conversation/time group.
- Treat the corpus's response-ranking examples as a task-specific derivative format, not as a complete conversational language-model corpus. If considered at all, assess raw dialogue and ranking pairs separately.

Primary evidence:
- [Ubuntu Dialogue Corpus v1 landing page and explicit notice that v2 is the recommended release](https://dataset.cs.mcgill.ca/ubuntu-corpus-1.0/)
- [Ubuntu Dialogue Corpus v2 author page and description](https://cs.mcgill.ca/~rlowe1/)
- [Ubuntu v2 generator repository and README](https://github.com/rkadlec/ubuntu-ranking-dataset-creator)
- [Ubuntu v2 generator repository Apache-2.0 software licence](https://github.com/rkadlec/ubuntu-ranking-dataset-creator/blob/master/LICENSE)
- [Lowe et al., The Ubuntu Dialogue Corpus](https://arxiv.org/abs/1506.08909)

## 82. DailyDialog and EmpatheticDialogues — EXCLUDE under current commercial-use policy

| Source | Observed release evidence | Disposition |
|---|---|---|
| [DailyDialog](https://aclanthology.org/I17-1099/) | The dataset cards for the original-style Hugging Face distributions identify CC BY-NC-SA 4.0 and explicitly state that the data may not be adopted for commercial use. The research paper describes human-written multi-turn daily-life dialogue with manually annotated communication intention and emotion. The inspected cards leave important source-collection, annotator and personal/sensitive-information fields as “More Information Needed”. | **EXCLUDE** under the project's commercial-training-compatible policy. The NC condition is incompatible. The missing provenance/privacy detail is an additional blocker, not a reason to infer permission. |
| [EmpatheticDialogues](https://huggingface.co/datasets/facebook/empathetic_dialogues) | The official Facebook Research repository describes about 25,000 conversations grounded in emotional situations. The Hugging Face dataset card identifies English, crowdsourced annotations, CC BY-NC 4.0 and split counts of 76,673 train, 12,030 validation and 10,943 test utterance records. The repository is archived. The card leaves source-language producer, collection, personal/sensitive-information and bias documentation largely incomplete. | **EXCLUDE** under the project's commercial-training-compatible policy. CC BY-NC 4.0 does not meet the current commercial-use requirement. Emotional-context content also warrants careful privacy and quality review if the source is ever reconsidered under a different policy. |

Do not mistake a code repository's licence for a dataset-content licence. Do not ingest non-commercial corpora merely because they are widely used in research or available through a dataset hub.

Primary evidence:
- [DailyDialog paper and official ACL Anthology record](https://aclanthology.org/I17-1099/)
- [DailyDialog dataset card and licence statement](https://huggingface.co/datasets/roskoN/dailydialog)
- [EmpatheticDialogues official repository](https://github.com/facebookresearch/EmpatheticDialogues)
- [EmpatheticDialogues dataset card, including CC BY-NC 4.0 and split metadata](https://huggingface.co/datasets/facebook/empathetic_dialogues)

## 83. Comparative decision and controls

| Candidate | Current decision | Main reason |
|---|---|---|
| Synthetic-Persona-Chat — separate synthetic-persona split | **CONDITIONAL** | Explicit CC BY 4.0 evidence and synthetic dialogue provenance; independent quality, integrity, overlap and attribution checks remain outstanding. |
| Synthetic-Persona-Chat — Persona-Chat-aligned component | **CONDITIONAL** | CC BY 4.0 collection notice, but it reuses original Persona-Chat profile pairs and needs upstream scope/rights verification. |
| Persona-Chat | **CONDITIONAL** | Task-specific CC BY 4.0 documentation identified; verify that it covers the exact dataset records and review privacy/provenance. |
| Ubuntu Dialogue Corpus v2 | **HOLD** | Underlying IRC dialogue-content rights and privacy basis not established by the generator repository's software licence. |
| DailyDialog | **EXCLUDE** | CC BY-NC-SA 4.0 is incompatible with the project's commercial-use policy. |
| EmpatheticDialogues | **EXCLUDE** | CC BY-NC 4.0 is incompatible with the project's commercial-use policy. |

For any future approved dialogue corpus, keep complete conversations and their speakers together when splitting; split by conversation/persona/source group rather than individual utterance; preserve source IDs, licence notices, revision pins and file hashes; audit exact English language coverage; remove duplicates and near-duplicates across all partitions; document privacy/safety filters; and protect all final held-out material from training, tokenizer fitting and hyperparameter selection.

**No source in this addendum is approved for acquisition or training.** No dialogue data was downloaded, inspected at record level, processed, tokenised, assigned to a split or used for training. No model, tokenizer, training configuration or infrastructure was changed.
