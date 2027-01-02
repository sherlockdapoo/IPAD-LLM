# Expanded scientific, learner-English and open-corpus audit — 2026-12-31

## Scope and safeguards

This documentation-only assessment screens seven additional corpus routes using publisher, project, repository or licence-owner documentation available on 2026-12-31. It is not legal advice or final clearance. No corpus payloads, sample records, audio, or text examples were downloaded or copied. No gated resource was accessed, no agreement was accepted, no dataset was approved, and no training or tokenisation was performed.

A dataset's research usefulness does not establish a right to use its content for commercial model training, transform it, or distribute model weights. Packaging licences, article-level rights, underlying work copyright, access agreements and output restrictions are assessed separately.

## 1. Royal Society Corpus 6.0 — HOLD pending exact release licence and item manifest

The published corpus paper describes 47,837 texts of scientific English spanning 1665–1996, primarily from the Royal Society's Philosophical Transactions and Proceedings. It states that the corpus is freely available under a Creative Commons licence while excluding copyrighted parts. The paper abstract does not identify the exact CC licence version or provide a complete item-level rights manifest in the inspected record.

**Disposition: HOLD.** This is a particularly relevant historical scientific-English candidate, but "Creative Commons" is not a sufficiently precise licence identifier. Before reconsideration, obtain the official corpus release and its complete licence/readme, pin the exact version and file checksums, identify excluded copyrighted texts, and verify whether every included work permits commercial training, text transformation and the intended model-weight distribution. Historical spelling, OCR/encoding quality, duplicated articles, archaic terminology and temporal/domain imbalance need separate sampling. Keep any evaluation material out of training and tokenizer-fitting.

Sources:
- [Royal Society Corpus 6.0 paper (LREC 2020)](https://aclanthology.org/2020.lrec-1.99/)
- [ACL Anthology record and corpus description](https://aclanthology.org/2020.lrec-1.99/)

## 2. Elsevier Open Access CC-BY Corpus — CONDITIONAL, potentially high-priority scientific text

Elsevier's data repository describes a 40,001-article cross-disciplinary open-access corpus intended to support NLP and machine-learning research on scientific articles. The repository identifies version 1 (DOI 10.17632/zm33cdndxs.1), published 3 August 2020, and displays CC BY 4.0. The repository's current notice says that CC terms apply to open-access content, while other site content remains reserved.

**Disposition: CONDITIONAL.** This is a more focused and plausibly manageable scientific-English candidate than multi-terabyte scholarly aggregates. However, the collection-level CC BY 4.0 notice must be reconciled with the actual licence statements attached to all 40,001 articles and any third-party components. Pin the exact DOI version and its file manifest; confirm whether the repository's 2020 collection and article-level licences permit commercial training, transformation and model distribution; preserve attribution and notices; exclude any non-CC-BY records, figures, tables or supplements with separate rights. Check corrections/retractions, duplicate article versions, abstract/full-text duplication, XML extraction quality and journal/domain imbalance. Do not use any default test articles or evaluation partition for training.

Sources:
- [Elsevier Data Repository — OA CC-BY Corpus, version 1](https://elsevier.digitalcommonsdata.com/datasets/zm33cdndxs/1)
- [Elsevier research-collaboration corpus description](https://researchcollaborations.elsevier.com/en/datasets/an-open-access-corpus-of-scientific-technical-and-medical-content/)

## 3. NLM Literature Archive (LitArch) Open Access Subset — CONDITIONAL, item-level only

The U.S. National Library of Medicine states that the LitArch Open Access subset contains a mixture of public-domain works, works under Creative Commons or similar licences, and works whose authors or publishers explicitly agreed to the subset terms. It explicitly warns that the licence is not the same for every work and instructs users to read the licence supplied with each downloadable file. It also specifies that the LitArch FTP service is the only authorised automated-download route; systematic retrieval by other automated means is prohibited.

**Disposition: CONDITIONAL.** The subset is not a blanket open licence. Only exact items whose file-level rights permit commercial model training, required transformations and intended model distribution may be considered. Maintain an item manifest containing the NLM identifier, file/version, exact licence text/URI, rights holder, source date, language, file hashes and excluded third-party material. Separate public-domain items from CC-licensed and individually permissioned works. Follow the designated FTP mechanism and its current usage terms if acquisition is later authorised. XML, image and PDF representations need extraction/quality checks and duplicate control.

Sources:
- [NLM LitArch Open Access Subset — official terms](https://www.ncbi.nlm.nih.gov/sites/books/about/openaccess/)

## 4. PleIAs Common Corpus — HOLD wholesale; investigate only document-filtered subsets

The current dataset card describes a 2.27-trillion-token, multilingual collection spanning books, newspapers, scientific articles, government/legal documents, code and web text. It reports document-level fields including source identifier, collection, open type, licence, date, creator, language, word count and token count. The card says that source URLs are available for most documents and that its licence metadata includes public-domain and multiple free-licence classes. It also describes six major collections and acknowledges that some components build on other community corpora. The current card reports efforts at toxicity and PII filtering, while acknowledging sensitive-data risks and source-specific curation.

**Disposition: HOLD wholesale.** This is far beyond the scale required for the present 5.31M-parameter baseline and local hardware, and its heterogeneous source families must not be treated as one uniform licence. Its document-level metadata is promising for discovery, but each selected record still needs source-level verification, not just trust in an aggregate card or automated licence label. If revisited, define a small English-only subset by explicit collection and licence class; exclude unknown, mixed, non-commercial, share-alike-incompatible or otherwise unresolved items; validate original source rights and the meaning of each licence field; preserve provenance and attribution; inspect PII/takedown handling; and independently sample OCR, language identification, factuality, duplication and quality. The reported token totals are publisher-reported corpus metadata, not IPAD LLM measurements or a recommendation for this project.

Sources:
- [PleIAs Common Corpus dataset card and provenance fields](https://huggingface.co/datasets/PleIAs/common_corpus)
- [Common Corpus README and collection descriptions](https://huggingface.co/datasets/PleIAs/common_corpus/blob/main/README.md)
- [Common Corpus technical paper](https://arxiv.org/abs/2410.22587)

## 5. Cambridge Speak & Improve Corpus 2025 — EXCLUDE under current project policy

Cambridge University Press & Assessment describes approximately 315 hours of recordings, over 45,000 utterances and more than 7,000 test submissions from second-language English learners; around 55 hours have manual transcripts. The published licence limits use to non-commercial research and education. It prohibits commercial product development and restricts redistribution of the dataset and derived outputs, including trained models, weights and statistics, without prior written consent.

**Disposition: EXCLUDE.** The non-commercial restriction and explicit restrictions on model outputs conflict with the project's default commercial-use-compatible corpus policy and intended checkpoint distribution. The corpus also contains learner speech and personal data, so it is not a simple text-only resource. Do not request access, download, process or use it for training under the current project scope. Its separate train/development/evaluation partitions also illustrate why benchmark and assessment data must remain protected.

Sources:
- [Cambridge Speak & Improve Corpus 2025 — description and full licence](https://researchdatasets.cambridge.org/datasets/speak-and-improve-corpus-2025)

## 6. International Corpus of English (ICE) — EXCLUDE under current licence

The inspected ICE licence agreement states that the corpus may be used only for non-profit academic research. It prohibits redistribution and use of corpus texts in commercial products or services, and says copyright in the texts remains with original rights holders.

**Disposition: EXCLUDE.** The restrictions are incompatible with the current project's intended commercial-training-compatible source policy and potential model distribution. Do not treat the research corpus as open merely because it is used widely in linguistic research. No acquisition or access request is authorised.

Source:
- [University of Zurich ICE licence agreement](https://www.ice-corpora.uzh.ch/dam/jcr%3A7ae594b2-ee97-4935-8022-7d2d91b60be4/ICElicence_UZH.pdf)

## 7. ETS Corpus of Non-Native Written English (LDC2014T06) — EXCLUDE

The Linguistic Data Consortium's ETS corpus agreement expressly limits use to non-commercial linguistic education, research and technology development. It prohibits commercial use and restricts publication, retransmission, display, redistribution and reproduction of the data, subject to narrow research-publication excerpts.

**Disposition: EXCLUDE.** This is not compatible with the project's default policy. The agreement is an access/use contract rather than an open training licence. Do not request or obtain the corpus for IPAD LLM.

Source:
- [LDC2014T06 ETS Corpus of Non-Native Written English — licence agreement](https://catalog.ldc.upenn.edu/license/ets-corpus-of-non-native-written-english.pdf)

## Cross-source conclusions

1. **Promising scientific candidate:** the Elsevier 40,001-article CC-BY corpus is a comparatively bounded lead, but remains conditional until article-level rights and exact version contents are reconciled.
2. **Historical scientific English:** the Royal Society Corpus is relevant, but its inspected paper does not identify the exact Creative Commons licence; it remains on HOLD.
3. **Governmental biomedical books:** NLM LitArch has a designated Open Access subset, not blanket permission. Only exact file-level rights can qualify.
4. **Large aggregate corpora:** Common Corpus provides unusually rich provenance fields, but its 2.27T-token scale and mixed source families make wholesale ingestion unsuitable. A filtered subset would require independent rights validation.
5. **Learner corpora:** Cambridge Speak & Improve, ICE and ETS demonstrate that linguistic-research access frequently carries non-commercial and output restrictions. All three are excluded under current project policy.
6. **No implied approval:** conditional status means only that a source merits further rights/provenance investigation. It does not authorise acquisition, processing, tokenizer fitting, training or model release.

## Status summary

| Source | Decision | Principal blocker / next verification |
|---|---|---|
| Royal Society Corpus 6.0 | HOLD | Exact CC licence and item-level copyrighted-content exclusions |
| Elsevier OA CC-BY Corpus v1 | CONDITIONAL | Article-level licence manifest, file hashes, attribution and third-party exclusions |
| NLM LitArch OA Subset | CONDITIONAL | Per-file licence and authorised FTP route |
| PleIAs Common Corpus | HOLD wholesale | Huge scale and source-level licence/provenance verification for any small subset |
| Cambridge Speak & Improve 2025 | EXCLUDE | Non-commercial use and derived-output restrictions |
| International Corpus of English | EXCLUDE | Non-profit academic research only; no commercial product use |
| ETS Non-Native Written English | EXCLUDE | Non-commercial only; redistribution and reproduction prohibited |

No dataset was downloaded, processed, tokenised, split or approved. No training, model/tokenizer change, paid infrastructure, access request or contractual action was undertaken.
