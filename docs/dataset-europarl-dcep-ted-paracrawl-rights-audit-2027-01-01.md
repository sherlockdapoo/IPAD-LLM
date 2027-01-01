# Europarl, DCEP, TED transcripts and ParaCrawl rights audit — 2027-01-01

**Scope:** Research-only review of four multilingual/educational text resources: Europarl Proceedings Parallel Corpus, the Digital Corpus of the European Parliament (DCEP), TED talk transcripts, and ParaCrawl. This distinguishes the licence on a corpus package from rights in the underlying text. No corpus, transcript, audio/video, download package, API, or sample was accessed or acquired. No licence was accepted and no rights-holder was contacted. This is a preliminary rights/provenance screen, not legal advice or final clearance.

## 1. Executive disposition

- **Europarl Proceedings Parallel Corpus (1996–2011): HOLD.** The corpus page describes sentence-aligned proceedings in 21 European languages and requests citation, but the reviewed corpus page does not state a clear corpus-wide licence or a training grant. The European Parliament's general legal notice permits certain reuse of EU-owned textual material, including commercial dissemination, subject to full-item/source conditions and exceptions for third-party material or item-specific terms. That general notice does not, by itself, establish the rights chain for every extracted sentence, translation, historical document, corpus transformation or source component in this third-party corpus package. Require document-level provenance, exact rights notices and an explicit determination that the intended use (including text extraction, transformation and model training) falls within the grant before reconsidering.
- **Digital Corpus of the European Parliament (DCEP): HOLD for IPAD LLM's intended commercial-capable model use.** DCEP is a large sentence-aligned corpus of Parliament documents in 23 official EU languages plus a small Turkish component, with documents from 2001–2012 and over 1.3 billion words. Its specific terms state that the data are the exclusive property of the European Parliament and that the Parliament grants non-exclusive rights free of charge and worldwide **for research purposes**. The terms also require source attribution and acknowledgement that Parliament retains ownership. The reviewed terms do not grant general commercial use. A research-only grant is not sufficient for this project's current intended distribution/use profile. Do not assume the separate EUPL software licence applies to the text data.
- **TED talks and transcripts: EXCLUDE absent a separate written licence expressly authorising the intended AI/ML use.** TED's current Terms of Use state that its standard CC BY-NC-ND 4.0 licence does not include dataset incorporation, derivative works, or ML/AI development, training, evaluation, fine-tuning or operation. Section 6.4 explicitly requires a separate written licence agreement for AI/ML workflows, including non-commercial or academic research. The general CC licence and transcript visibility do not override these terms.
- **ParaCrawl parallel data: HOLD / EXCLUDE underlying text absent source-specific rights.** ParaCrawl expressly says it does not own the extracted text and that its CC0 licence applies only to the packaging of the parallel data. It provides a notice-and-takedown process rather than a blanket licence from all underlying authors/site owners. The CC0 package label therefore does not grant rights in source webpages, translations or sentence pairs.

## 2. Europarl corpus

The corpus maintainer's page describes the European Parliament Proceedings Parallel Corpus 1996–2011, extracted from Parliament proceedings, with versions in 21 European languages and sentence/document alignment intended for statistical machine translation. The page asks users to cite the associated research paper but does not display an explicit corpus-wide content licence on the reviewed page.

The European Parliament legal notice states that, as a general rule, reuse of textual data and multimedia items owned by the EU and identified by the relevant EU/EP copyright notice is authorised for personal use or further non-commercial or commercial dissemination, provided the entire item is reproduced and the source is acknowledged. It also says that different conditions can apply to particular items, that third-party rights may apply, and that partial reproduction must link to the complete item/page. Users must not remove author/source indications or circumvent technical protection measures.

That general policy is relevant context but does not settle the corpus package's exact source composition or prove that every sentence/translation is covered by the EP's rights. The dataset is an extracted/aligned derivative, so it is necessary to identify:
- exact source document IDs, dates, language versions and original URLs;
- whether the text is an EP-owned item with an applicable copyright notice or an external/third-party contribution;
- whether translation rights and each language version are covered;
- whether the corpus packaging and sentence-alignment transformations have separate conditions;
- whether required full-item reproduction/source-link conditions can be met in a training corpus and retained provenance;
- whether any speeches, quotations, press content or other embedded components carry separate terms.

Until those conditions are documented, keep Europarl on HOLD. The general EP notice should not be treated as a blanket licence for all records in a repackaged corpus.

## 3. Digital Corpus of the European Parliament (DCEP)

The European Commission Joint Research Centre's DCEP page describes a corpus produced by the European Parliament's Directorate-General for Translation, covering most documents published on the Parliament website between 2001 and 2012. It includes press releases, agendas, motions, plenary minutes, committee reports, rules, adopted texts and written/oral questions and answers. It provides full-text and sentence-aligned data in multiple formats. The current page reports approximately 1.5 million documents and 1.37 billion words, across 23 official EU languages and Turkish, with 276 language pairs when the Turkish component is included.

The decisive rights clause is narrower than the technical use description: the data are stated to be the exclusive property of the European Parliament, which cedes non-exclusive rights free of charge and worldwide **for research purposes**. Re-users must identify the source documents, state the source website and latest-update date, and acknowledge Parliament ownership. The accompanying extraction software is separately subject to the EUPL; that software licence must not be mistaken for a text-data licence.

DCEP is technically useful as a multilingual, sentence-aligned corpus, but the specific research-purpose grant does not clearly cover a general-purpose model intended for later commercial-capable distribution or operation. For this project, classify DCEP as HOLD and do not acquire or process it unless a separate permission or authoritative legal determination covers the intended model-training and downstream-use scope. Even a future research-only experiment would need attribution and provenance retained at the source-document level.

## 4. TED talks and transcripts

TED's current Terms of Use state that published TED content may be made available under CC BY-NC-ND 4.0 for limited personal and educational uses consistent with TED's Usage Policy. The same terms expressly distinguish educational use from dataset incorporation, external hosting, derivative works and machine-learning uses. They state that educational/academic use does not include incorporating TED content into research datasets or using it for AI/ML development, training, evaluation, fine-tuning or operation.

The Terms further prohibit embedding, reproducing, excerpting, downloading, scraping or incorporating TED content into AI/ML workflows, datasets, analyses or research projects—including non-commercial or academic research—without a separate written licence agreement with TED that defines safeguards and authorised purpose. TED's Usage Policy separately says transcripts/subtitles are covered by the same CC licence only in conjunction with the talk and that transcript copyright is owned by TED.

Therefore:
- do not scrape TED.com transcripts or use a third-party TED transcript corpus as a workaround;
- do not treat public transcript visibility, CC BY-NC-ND labelling, educational availability or a search-engine result as AI training permission;
- do not use TEDx or TED-Ed content as interchangeable with standard TED Talks; each has separate terms and possible third-party rights;
- classify TED transcripts, translations/subtitles, recordings and transcript-derived corpora as EXCLUDE unless a separate written licence explicitly authorises the exact intended use.

No licensing request was made.

## 5. ParaCrawl parallel corpus

ParaCrawl's release page explicitly says the project does not own the extracted text and licenses only the packaging of the parallel data under CC0. It includes a notice-and-takedown policy under which claimed infringing material can be identified and removed from a later release. This is a clear example of why a corpus packaging licence cannot be applied to the underlying text.

A future source-specific candidate would require:
- underlying source URL/domain and crawl/release lineage for every segment;
- exact rights statement and licence version for each source document and translation;
- confirmation that both sides of a parallel pair are covered and commercial text-mining/training is permitted;
- handling of quotations, third-party embeds, personal data and content later removed under takedown;
- deduplication, language-ID, alignment-quality, contamination and source concentration checks;
- a reproducible snapshot and deletion/refresh mechanism.

Without this evidence, the package's CC0 label does not make its sentence content suitable for this project's training corpus. Keep it on HOLD; do not acquire or process it.

## 6. Recommended project treatment

| Resource | Disposition | Reason / boundary |
|---|---|---|
| Europarl 1996–2011 | **HOLD** | Corpus page lacks a clear content licence; EP general reuse notice is conditional and does not prove rights for every extracted/aligned record and translation. |
| DCEP | **HOLD** | Specific grant is worldwide and free but limited to research purposes; no general commercial-capable training/downstream grant established. |
| TED talks, transcripts and translations | **EXCLUDE** | Current TED Terms explicitly exclude AI/ML training and dataset use absent a separate written licence. |
| ParaCrawl sentence text | **HOLD / EXCLUDE** | CC0 applies only to packaging; ParaCrawl disclaims ownership of the extracted source text. |

**No source is approved for IPAD LLM acquisition or training.** No dataset, transcript, audio/video or sample was downloaded or processed. No API was called, account registered, licence accepted, permission requested or rights-holder contacted. No data was assigned to train/train-validation/dev/final-held-out. No model, tokenizer, application, training, evaluation or infrastructure change was made.

## Primary evidence reviewed

- European Parliament, [Legal Notice](https://www.europarl.europa.eu/legal-notice/en/home) — general reuse conditions for EU/EP-owned items, third-party exceptions and attribution/full-item requirements.
- Philipp Koehn / University of Edinburgh, [Europarl Parallel Corpus](https://www.statmt.org/europarl/) — source, period, language coverage and intended alignment use.
- European Commission Joint Research Centre, [Digital Corpus of the European Parliament (DCEP)](https://joint-research-centre.ec.europa.eu/language-technology-resources/dcep-digital-corpus-european-parliament_en) — corpus scope, formats, size and specific research-purpose rights grant.
- TED, [TED.com Terms of Use, section 6](https://www.ted.com/about/our-organization/our-policies-terms/ted-com-terms-of-use) — CC BY-NC-ND scope and explicit AI/ML restrictions.
- TED, [TED Talks Usage Policy](https://www.ted.com/about/our-organization/our-policies-terms/ted-talks-usage-policy) — transcript ownership and permitted sharing context.
- ParaCrawl, [Releases and licence](https://paracrawl.eu/releases) — CC0 limited to packaging and underlying-text ownership disclaimer.
