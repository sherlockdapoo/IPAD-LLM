# Speech-transcript corpora rights and provenance audit

**Research date:** 2027-01-01  
**Scope:** Preliminary review of speech-recognition corpora whose transcripts may be relevant as text-only language-model data. The IPAD LLM baseline is text-only: audio, video and speaker biometrics are not acquisition targets in this audit. No dataset files, transcripts, metadata or samples were downloaded or processed.

## 266. VoxPopuli

**Disposition: CONDITIONAL/HOLD for transcribed VoxPopuli data only; exclude the mixed language-model text bundle until its Europarl component is separated and cleared.**

The archived Facebook Research repository describes VoxPopuli as sourced from European Parliament event recordings from 2009–2020. It reports 400,000 hours of unlabelled speech across 23 languages, approximately 1,800 hours of transcribed speech across 16 languages, and aligned interpretation material. The repository's licence table labels VoxPopuli Data CC0, but separately says that its language-modelling data combines VoxPopuli transcripts with Europarl text; the Europarl portion must be checked against the Europarl website. The repository was archived on 31 October 2023.

The European Parliament's legal notice states that reuse of textual and multimedia items for which the Parliament or a third party holds rights is generally authorised for commercial or non-commercial dissemination when the entire item is reproduced and the source acknowledged, but item-specific conditions may override that general rule. The dataset's CC0 label and raw source notice therefore need reconciliation at exact source-record level. Keep Europarl text out unless its own licence and provenance are separately established. The CC BY-NC 4.0 licence on the repository's pretrained models and code does not apply to the data, but those artefacts must not be mixed into any future acquisition.

For a future text-only candidate, consider only official transcribed-text fields and their source metadata; exclude raw audio, video, speaker identity fields and interpretation audio. Preserve language, event/date, source item, transcript status, attribution and item-specific rights notices. Because this is parliamentary speech, retain document context and privacy controls rather than treating speaker-linked metadata as harmless.

Evidence:
- https://github.com/facebookresearch/voxpopuli
- https://aclanthology.org/2021.acl-long.80/
- https://www.europarl.europa.eu/legal-notice/en/home
- https://www.statmt.org/europarl/

## 267. LibriSpeech ASR

**Disposition: CONDITIONAL/HOLD for transcript-only use after book-level copyright and release-rights review.**

OpenSLR identifies LibriSpeech (SLR12) as an approximately 1,000-hour English read-speech corpus and labels the release CC BY 4.0. Its contents are derived from LibriVox audiobooks and aligned to Project Gutenberg book texts. The official OpenSLR page separates train-clean-100, train-clean-360 and train-other-500 from dev and test archives; it also offers original book texts and metadata separately. The Hugging Face dataset card exposes transcription text, speaker ID, chapter ID and sample ID, and asks users not to attempt to identify speakers.

LibriVox says its source texts and recordings are public domain under United States law, but warns that an item public domain in the US may not be public domain in other countries. Project Gutenberg likewise requires non-US users to check local copyright law and says a subset of its books is distributed with rightsholder permission rather than being unrestricted under US copyright. As this project is based in the UK, a blanket assumption that every book is public domain in the UK would be unsafe. The CC BY 4.0 label on the corpus release is relevant evidence for the assembled corpus but does not replace per-book rights review where the transcript reproduces a literary work.

A future candidate requires a pinned corpus revision, per-book author/translator/publication metadata, UK term/status checks, exact attribution, and confirmation that no permission-only Project Gutenberg title is included. Transcript text is more relevant to this text-only model than audio; audio and speaker metadata are not required. Keep official validation and test transcripts out of all training data. Preserve book/chapter IDs for deduplication and prevent different audiobook editions or alignments from crossing splits.

Evidence:
- https://www.openslr.org/12/
- https://huggingface.co/datasets/openslr/librispeech_asr
- https://librivox.org/pages/public-domain/
- https://www.gutenberg.org/policy/license.html
- https://www.gutenberg.org/policy/permission.html

## 268. LibriSpeech-PC

**Disposition: CONDITIONAL/HOLD; potentially more practical as a text-only manifest, but inherits LibriSpeech's underlying book-rights questions.**

OpenSLR identifies LibriSpeech-PC (SLR145) as a CC BY 4.0 text resource that restores punctuation and capitalization to LibriSpeech transcripts. Its page says the release contains JSON manifests only, no audio, preserves the original LibriSpeech subset structure, and drops some samples during punctuation/capitalization restoration. This is more closely aligned with IPAD LLM's text-only data needs than the audio archives.

The corpus is derived from LibriSpeech, so the same LibriVox and Project Gutenberg source-work caveats apply. The CC BY 4.0 release label does not itself prove that every underlying literary text is out of copyright in the UK or that every source book is unrestricted. Punctuation/capitalization restoration also introduces a transformation layer whose provenance and text alignment need to be pinned.

Before any future acquisition, pin the exact OpenSLR release/revision, compare retained IDs against the original LibriSpeech splits, record the source book for each transcript and clear each title under applicable UK rights. Protect all validation/test IDs. Do not include dev/test text in training merely because the resource is distributed as a single small archive.

Evidence:
- https://www.openslr.org/145/
- https://www.openslr.org/12/
- https://librivox.org/pages/public-domain/
- https://www.gutenberg.org/policy/license.html

## 269. Multilingual LibriSpeech (MLS)

**Disposition: CONDITIONAL/HOLD for transcript-only use; full-corpus acquisition is impractical for the current laptop.**

OpenSLR identifies MLS (SLR94) as a CC BY 4.0 multilingual corpus derived from LibriVox read audiobooks. It covers English, German, Dutch, Spanish, French, Italian, Portuguese and Polish, with train, dev and test splits for each language. The OpenSLR listing reports very large audio archives: the English FLAC archive is approximately 2.4 TB and its OPUS alternative approximately 651 GB; the other language archives are also substantial. The page separately lists language-modelling text resources and downloaded LibriVox book text.

As with LibriSpeech, LibriVox's public-domain statement is explicitly grounded in US law and warns that status may differ elsewhere. A multilingual collection also requires language-by-language and title-by-title checks; translator rights and translator death/publication dates can be material. The CC BY 4.0 corpus label should be preserved but not treated as a universal guarantee that every source text is public domain in the UK.

A future narrow transcript-only subset would need immutable release pinning, book/translator provenance, applicable territorial rights checks, attribution and deduplication across languages/editions. Protect every official dev/test split. Do not acquire audio archives for this text-only project as part of this audit; the listed sizes exceed the current 512 GB laptop storage even before processing.

Evidence:
- https://www.openslr.org/94/
- https://librivox.org/pages/public-domain/
- https://www.gutenberg.org/policy/license.html

## 270. MLCommons People's Speech (supervised)

**Disposition: CONDITIONAL/HOLD for individually traceable CC BY records; HOLD for CC BY-SA records pending ShareAlike review. No bulk acquisition.**

MLCommons describes People's Speech as more than 30,000 hours and 23.7 million examples of English transcribed speech. The current Hugging Face card reports 8,051,212 rows and approximately 2.12 TB of repository data, and separates configurations into clean, dirty, clean_sa and dirty_sa, with train, validation and test splits. The card explains that the non-SA configurations are CC BY subsets and the _sa configurations are CC BY-SA subsets. It also says source audio was downloaded from Archive.org, source language producers are not fully identified, and some training transcripts may be automatic-speech-recognition output. Test/dev transcripts were produced by paid native American English speakers. The card notes that some sources are legal/government proceedings and spoken histories.

The dataset-level description says source content is available under CC BY and CC BY-SA, but a usable record must retain its exact licence subset and attribution/source data. The Hugging Face metadata's multiple historical CC BY tags are not enough to decide the licence for an individual row. The public card's incomplete source-producer information and personal/sensitive information discussion are additional quality and governance gaps. The 2.12 TB current repository size is not suitable for full local acquisition on the project's 512 GB laptop; extracting only text fields would still require a separately engineered and rights-approved selective acquisition path.

If considered later, begin with a narrow clean CC BY subset only after per-record source/attribution and licence evidence is verified. Treat clean_sa and dirty_sa separately and hold pending legal review of ShareAlike obligations for training transformations, model artefacts and distribution. Dirty refers to data quality, not a licence waiver. Keep validation/test data protected and exclude it from tokenizer training, pretraining, instruction tuning and synthetic-data generation. Do not infer that the aggregate MLCommons description alone clears every underlying recording or transcript.

Evidence:
- https://mlcommons.org/datasets/peoples-speech/
- https://huggingface.co/datasets/MLCommons/peoples_speech
- https://arxiv.org/abs/2111.09344

## 271. MLCommons Unsupervised People's Speech

**Disposition: HOLD; low relevance to the current text-only project because the release is audio-only and has no transcript/alignment corpus.**

The MLCommons card describes more than one million hours of audio spanning at least 89 languages, with over 821,000 hours of detected speech. Its Hugging Face README says the audio was downloaded through the Archive.org API, the dataset contains source files under CC BY and CC BY-SA, and the compiled dataset is released under CC BY-SA 4.0. It includes a licenses.jsonl file with licence information for each audio file, as well as language-identification and voice-activity-detection outputs. The README says no manual annotation, forced alignment or segmentation was performed.

The per-file licence manifest is an important provenance feature, but the corpus is not a transcript dataset. Audio-only material does not directly contribute text training examples without a separate transcription workflow, which would introduce new processing, quality, privacy and rights questions. The corpus also inherits source-selection bias from Archive.org uploads. Do not treat the aggregate CC BY-SA 4.0 release label as permission to ignore original per-file licences.

No acquisition is proposed for the text-only baseline. If the project later develops a speech capability, it would need a separate approved audio-data plan, per-file rights manifest, privacy and speaker-protection review, transcription validation and ShareAlike analysis.

Evidence:
- https://mlcommons.org/datasets/unsupervised-peoples-speech/
- https://huggingface.co/datasets/MLCommons/unsupervised_peoples_speech

## 272. GigaSpeech

**Disposition: EXCLUDE under the current commercial-capable training policy; do not accept the access terms.**

GigaSpeech is described as a 10,000-hour evolving English ASR corpus collected from audiobooks, podcasts and YouTube, with transcriptions. The Hugging Face dataset card states that SpeechColab does not own the copyright of the audio files and offers access only for non-commercial research and educational purposes under a gated agreement. The terms restrict use to non-commercial research/education, disclaim non-infringement warranties, place responsibility and indemnity obligations on the researcher, and reserve the provider's right to terminate access. The card asks the researcher to request access and accept the agreement.

The repository's Apache-2.0 metadata is not a licence for the underlying audio or transcripts and cannot override the explicit access terms. The source mix includes third-party content from audiobooks, podcasts and YouTube, so the card does not establish that each source owner granted commercial model-training rights. The current project policy is commercial-capable, and the terms are incompatible. Do not submit an access request, accept the gate, or acquire this corpus.

Evidence:
- https://github.com/SpeechColab/GigaSpeech
- https://huggingface.co/datasets/speechcolab/gigaspeech

## 273. TED-LIUM (including release 3)

**Disposition: EXCLUDE under the current commercial-capable training policy.**

TED-LIUM is an English TED-talk ASR corpus. Release 3 contains approximately 452 hours and 2,351 aligned talks/transcripts. The official TensorFlow Datasets documentation states that all talks and text are the property of TED Conferences LLC and identifies the release as CC BY-NC-ND 3.0. The dataset is therefore non-commercial and no-derivatives; those restrictions conflict with the project's commercial-capable training policy and transformation requirements.

A repository or loader's Apache software licence applies to code, not to TED talks and transcripts. Do not use a third-party converted copy or pseudo-labelled derivative to bypass the underlying restrictions. No TED-LIUM release or derivative is approved for training.

Evidence:
- https://www.tensorflow.org/datasets/catalog/tedlium
- https://github.com/tensorflow/datasets/blob/master/tensorflow_datasets/datasets/tedlium/tedlium_dataset_builder.py
- https://huggingface.co/datasets/distil-whisper/tedlium

## 274. AMI Meeting Corpus

**Disposition: CONDITIONAL/HOLD for transcript-only use after participant privacy, consent-scope and annotation review.**

The official AMI site describes a 100-hour English multimodal meeting corpus with orthographic transcripts and annotations. Approximately two-thirds of the meetings use a scripted scenario in which participants play roles in a design team; the remainder are naturally occurring meetings. The official licence page states that the corpus and annotations are released under CC BY 4.0. The download page distinguishes manual and automatically derived annotations, both marked CC BY 4.0.

The CC BY 4.0 notice is a useful rights basis for the released corpus and annotations, but the data contains real participant speech and meeting interactions. The licence alone does not settle privacy, participant consent scope, personal-data minimisation, confidentiality, or whether all annotation fields are appropriate for language-model training. The text-only project has no need for video, biometric audio, gaze/head-movement, room/device streams or identifiable speaker metadata.

A future candidate should use only orthographic transcript fields after reviewing participant information/consent and data-governance documentation. Remove or minimise names, contact details, sensitive meeting content and stable speaker identifiers; preserve transcript source IDs and annotation provenance. Keep official validation/test splits protected. Do not include video, audio, face/gaze, or other biometric/sensor material in the text corpus.

Evidence:
- https://groups.inf.ed.ac.uk/ami/corpus/
- https://groups.inf.ed.ac.uk/ami/corpus/license.shtml
- https://groups.inf.ed.ac.uk/ami/download/
- https://groups.inf.ed.ac.uk/ami/corpus/overview.shtml

## 275. Earnings-22

**Disposition: HOLD pending resolution of conflicting licence declarations and source/participant rights; benchmark test data must remain protected.**

Earnings-22 is described as approximately 119 hours of English earnings-call audio and transcripts across 125 files, with speakers from multiple countries and accents. The original Rev.com speech-datasets repository and the ESB dataset catalogue describe the release as CC BY-SA 4.0. However, a Hugging Face dataset-card mirror identifies CC BY 4.0. This is a material licence discrepancy: do not choose the more permissive label by convenience or assume a mirror's metadata supersedes the original release.

The corpus is designed as an ASR benchmark. The earnings calls are public corporate events, but that fact alone does not clear all speaker, recording, transcript, metadata and source-platform rights. The accompanying metadata may include company/ticker and regional information. Before any future use, obtain the authoritative release's exact licence text and immutable revision, establish whether the licence applies to audio, transcript and metadata separately, preserve attribution, review ShareAlike obligations and participant privacy, and keep validation/test records out of training. Do not treat a benchmark's test split as general-purpose text data.

Evidence:
- https://github.com/revdotcom/speech-datasets
- https://arxiv.org/abs/2203.15591
- https://huggingface.co/datasets/esc-benchmark/esc-datasets
- https://huggingface.co/datasets/distil-whisper/earnings22

## 276. SPGISpeech / Kensho Transcript Dataset

**Disposition: EXCLUDE under the published access terms.**

SPGISpeech is a roughly 5,000-hour English financial-call corpus with professionally prepared transcripts. The official Hugging Face dataset card presents a gated Kensho user agreement. The agreement says the content is for academic research and internal use only and prohibits assembling or creating a database, creating competing products, identifying/contacting individuals, linking the data to another dataset, modifying the content, creating derivative works, or rewriting/reprocessing it except where expressly permitted. The content is described as proprietary to Kensho and third-party content providers.

These restrictions are incompatible with adding transcripts to a model-training corpus and transforming them into token sequences. The existence of an academic dataset loader or a small subset does not remove the terms. Do not request access, sign the agreement or use a mirror to bypass the restrictions.

Evidence:
- https://huggingface.co/datasets/kensho/spgispeech
- https://huggingface.co/datasets/esb/datasets

## Cross-source decisions and controls

| Source | Preliminary disposition | Main reason |
|---|---|---|
| VoxPopuli transcribed data | CONDITIONAL/HOLD | CC0 dataset statement must be reconciled with European Parliament item-level notices; keep Europarl LM component separate |
| LibriSpeech | CONDITIONAL/HOLD | CC BY 4.0 release, but source-book territorial copyright and permission-only titles need review |
| LibriSpeech-PC | CONDITIONAL/HOLD | Text-only, CC BY 4.0; inherits LibriSpeech book rights and split boundaries |
| MLS | CONDITIONAL/HOLD | Eight-language CC BY 4.0 corpus; book/translator rights and scale require review |
| People's Speech | CONDITIONAL/HOLD | Separate CC BY and CC BY-SA configurations, incomplete source provenance, privacy and 2.12 TB size |
| Unsupervised People's Speech | HOLD | Audio-only, CC BY-SA 4.0 aggregate with per-file licences; no transcript corpus |
| GigaSpeech | EXCLUDE | Gated non-commercial research/education agreement; source audio rights not owned by provider |
| TED-LIUM | EXCLUDE | TED content CC BY-NC-ND 3.0 |
| AMI | CONDITIONAL/HOLD | CC BY 4.0 corpus, but participant privacy, consent scope and annotation review required |
| Earnings-22 | HOLD | CC BY-SA 4.0 vs CC BY 4.0 discrepancy and source/participant rights review |
| SPGISpeech | EXCLUDE | Agreement prohibits database creation and derivative/reprocessed use |

1. Distinguish transcript rights from audio, video, code, loader, metadata and speaker-annotation rights.
2. Preserve exact source release, immutable revision, record ID, source URL, language, speaker pseudonym/ID only where necessary, transcript version, source title and licence.
3. Apply per-record attribution and licence tracking. For CC BY-SA sources, review implications for adapted text, model artefacts, checkpoints and downstream distribution before any approval.
4. Keep every official validation/test benchmark split protected. Use only verified training splits in any future approved corpus.
5. Check cross-corpus duplication at book, chapter, speech, transcript and exact-text levels; prevent alternate editions and transcripts from leaking between splits.
6. Minimise personal data and remove unnecessary speaker identifiers, contact details, sensitive meeting content and non-text media.
7. Do not accept gated terms, sign agreements, submit access requests or download any corpus without explicit user approval.
8. No source is approved for acquisition or training by this audit. No files, audio, transcripts, metadata or samples were downloaded, copied, sampled, processed or assigned to train, train-validation, dev or final-held-out manifests.
