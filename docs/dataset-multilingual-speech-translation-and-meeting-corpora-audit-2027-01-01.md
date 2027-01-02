# Multilingual speech-translation and meeting-corpus rights audit

**Research date:** 2027-01-01  
**Scope:** Additional review of multilingual speech/text resources and meeting transcripts. This is a text-only dataset rights review: no audio/video acquisition, speech processing, transcript sampling or dataset download occurred.

## 277. FLEURS

**Disposition: HOLD for training; CONDITIONAL/HOLD for benchmark-only evaluation after source-licence reconciliation.**

The official Google FLEURS card describes 2,009 n-way parallel sentences from the FLoRes dev and devtest sets across 102 languages, with roughly ten hours of speech supervision per language. The current Hugging Face card labels the dataset CC BY 4.0 and records raw and normalised transcript fields, language labels and a gender class. The card reports approximately 350 GB total disk use. Training speakers are distinct from dev/test speakers, but the text prompts are drawn from the FLoRes dev/devtest sentence collections.

The existing FLoRes-200 rights audit records CC BY-SA 4.0 for that source release. FLEURS' CC BY 4.0 label therefore needs to be reconciled with the underlying FLoRes sentence rights and the precise scope of the Google dataset grant; do not assume a downstream card's licence label overrides source rights. More importantly, because the FLEURS prompts come from FLoRes dev/devtest, using transcript text for general pretraining could contaminate or expose a known translation benchmark's evaluation sentences. Speaker-disjoint splits do not make the sentence text disjoint.

Keep FLEURS out of training and tokenizer corpora for now. A future benchmark-only use would require exact release pinning, rights reconciliation, benchmark-owner/source provenance and strict protection of every prompt from training, synthetic-data generation and tokenizer training. Exclude audio and gender/speaker metadata from the text-only corpus.

Evidence:
- https://huggingface.co/datasets/google/fleurs
- https://arxiv.org/abs/2205.12446
- https://arxiv.org/abs/2106.03193
- https://huggingface.co/datasets/facebook/flores
- https://github.com/facebookresearch/flores

## 278. CoVoST and CoVoST 2

**Disposition: HOLD pending reconciliation of licence metadata; exclude Tatoeba evaluation records unless separately reviewed.**

The archived Facebook Research CoVoST repository describes CoVoST as a multilingual speech-to-text translation corpus built on Mozilla Common Voice. CoVoST 2 covers translations from 21 languages into English and from English into 15 languages, with approximately 2,880 hours of speech and 78,000 speakers. The repository's licence table explicitly separates CoVoST data (CC0), Tatoeba sentences (CC BY 2.0 FR), Tatoeba speech (various Creative Commons licences identified in an audio-license column), and all other repository materials (CC BY-NC 4.0). It says the CoVoST 2 source transcripts are matched to Common Voice version 4 validated.tsv rows and provides train/dev/test split files.

However, the current Hugging Face facebook/covost2 dataset card exposes a CC BY-NC 4.0 licence tag. That conflicts with the archived upstream repository's CC0 statement for CoVoST data and must be resolved against the exact release, data files and intended use before considering any text. Do not assume the more permissive upstream table or the more restrictive Hub tag automatically governs every component. Keep the separate Tatoeba out-of-domain evaluation set isolated: its sentences and speech have different licence terms. Also preserve Common Voice v4 row IDs, language direction, speaker pseudonyms and official split assignments.

If the discrepancy is resolved in writing and the precise translation text fields are confirmed CC0, a narrow text-only translation subset could be considered later. No data is approved now. The repository is archived and the release is old; verify current Common Voice source rights and exact immutable revisions before any acquisition.

Evidence:
- https://github.com/facebookresearch/covost
- https://huggingface.co/datasets/facebook/covost2
- https://ai.meta.com/tools/covost
- https://common-voice.github.io/common-voice-docs/en/datasets/

## 279. Europarl-ST

**Disposition: HOLD; no dataset-wide content licence was located in the reviewed official release material.**

The official Universitat Politècnica de València corpus page describes Europarl-ST as paired audio/text samples constructed from European Parliament debates from 2008–2012. Release v1.1 adds Romanian, Polish and Dutch to German, English, Spanish, French, Italian and Portuguese, providing 72 translation directions and a separate train-noisy subset. The public release page gives corpus statistics and citation information but does not expose a clear dataset-content licence on the reviewed page or linked README.

The European Parliament's general legal notice allows reuse of qualifying EP-owned or third-party material where the Parliament holds the relevant rights, with source acknowledgement and full-item reproduction; item-specific conditions may differ. That notice does not by itself establish that every source transcript, translation, audio recording and alignment in the derived corpus is covered by a uniform grant. The dataset's academic paper saying it is freely accessible/downloadable is not a licence.

Do not use the release for model training until the maintainers provide the exact licence and source-rights basis for each text component, including original-language transcript and target translation. If a compatible grant is later established, preserve source speech ID, debate date, language direction, source attribution and split. Exclude audio and any speaker metadata from the text-only corpus.

Evidence:
- https://www.mllp.upv.es/europarl-st/
- https://www.mllp.upv.es/europarl-st/README.md
- https://arxiv.org/abs/1911.03167
- https://www.europarl.europa.eu/legal-notice/en/home

## 280. ICSI Meeting Corpus

**Disposition: CONDITIONAL/HOLD for transcript-only use after participant privacy, consent-scope and third-party annotation review.**

The official AMI/ICSI corpus portal describes ICSI as approximately 70 hours of meeting recordings with orthographic transcripts, manual dialogue-act annotations and speech-quality annotations. It explicitly states that signals, transcriptions and some annotations are released under CC BY 4.0. This is a more useful starting rights statement than a bare repository-code licence, but the portal also notes that some third-party annotations may be available.

ICSI contains real meeting conversations. CC BY 4.0 does not by itself resolve the project's privacy, confidentiality, participant consent scope, personal-data minimisation or the appropriateness of every annotation. The text-only model has no need for raw audio, speaker voice identity, acoustic features or any third-party annotation whose rights are not covered by the corpus licence.

A future candidate should be limited to orthographic transcript text after review of participant and data-governance documentation. Minimise names, contact details, sensitive meeting content and stable speaker identifiers. Preserve meeting/session IDs and transcript provenance for deduplication, and keep any official evaluation split protected. Do not ingest audio or biometric/sensor data.

Evidence:
- https://groups.inf.ed.ac.uk/ami/icsi/
- https://groups.inf.ed.ac.uk/ami/
- https://groups.inf.ed.ac.uk/ami/icsi/download/

## 281. MLCommons Multilingual Spoken Words Corpus

**Disposition: HOLD as a general text corpus; potentially useful only as a narrowly scoped word-label resource after separate privacy and provenance review.**

MLCommons describes the Multilingual Spoken Words dataset as more than 340,000 keywords and 23.4 million one-second spoken examples across 50 languages, totalling more than 6,000 hours. Its official page labels the audio and metadata CC BY 4.0 and lists a full dataset size of approximately 124 GB. The dataset is designed for keyword spotting and spoken-term search, not conversational or long-form language modelling. Its documentation asks users not to attempt to identify speakers.

The labels/word list may be text, but isolated spoken keywords are not equivalent to natural-language text examples. They could at most provide a limited vocabulary or spelling resource; audio is not needed by IPAD LLM. The official page's no-speaker-identification condition must be respected, and source/word-level provenance, language coverage and any homonym/transliteration issues need review. Do not treat a CC BY 4.0 label as a reason to ingest audio or speaker-linked metadata.

No acquisition is proposed for the baseline text corpus. If word labels are ever considered, extract only the minimum label fields after exact release pinning and attribution review; exclude all audio, speaker identifiers and other unnecessary metadata.

Evidence:
- https://mlcommons.org/datasets/multilingual-spoken-words/
- https://huggingface.co/datasets/MLCommons/ml_spoken_words

## Cross-source decisions and controls

| Source | Preliminary disposition | Main reason |
|---|---|---|
| FLEURS | HOLD for training; conditional benchmark-only | CC BY 4.0 card vs FLoRes CC BY-SA 4.0 source lineage; shared dev/devtest prompts create benchmark contamination risk |
| CoVoST / CoVoST 2 | HOLD | Upstream CC0 data statement conflicts with Hugging Face CC BY-NC 4.0 tag; Tatoeba components have separate licences |
| Europarl-ST | HOLD | No dataset-wide content licence found in reviewed official release material; EP item rights must be traced |
| ICSI Meeting Corpus | CONDITIONAL/HOLD | CC BY 4.0 transcript grant, but real meeting privacy/consent and third-party annotation review required |
| Multilingual Spoken Words | HOLD for general text training | CC BY 4.0 but audio-centric isolated word labels, speaker-identification restriction and limited LM utility |

1. Distinguish transcript, translation, audio, source prompt, metadata, annotation and loader/code rights.
2. Keep each official benchmark dev/test set isolated; never reuse evaluation prompts in training, tokenizer fitting or synthetic-data creation.
3. Preserve source revision, language direction, record ID, attribution, licence and split metadata at record level.
4. Review CC BY-SA source lineage separately from CC BY/CC0; do not assume model/checkpoint distribution obligations are automatically resolved.
5. Remove unnecessary participant/speaker identifiers and sensitive meeting content; do not ingest audio or biometric fields into this text-only project.
6. No source is approved for acquisition or training by this audit. No dataset files, transcripts, metadata, audio or samples were downloaded, copied, sampled, processed or assigned to train, train-validation, dev or final-held-out manifests.
