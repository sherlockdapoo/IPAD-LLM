# Tatoeba CC0-only sentence subset readiness audit

**Research date:** 2027-01-01  
**Scope:** Tatoeba's public downloads page, CC0 contributor guidance and terms of use. Preliminary screening only; not legal advice or final rights clearance.

## 150. Tatoeba CC0-only export — CONDITIONAL, strongest bounded sentence-level candidate pending final checks

Tatoeba publishes a separate weekly export containing only sentences available under CC0 1.0. Its official downloads page distinguishes this file from the general sentence export, which is released under CC BY 2.0 FR. The CC0-only file contains sentence ID, language code, text and last-modified date. Weekly exports are updated on Saturdays. The CC0 section does not explicitly identify the standard used by its Lang field.

Tatoeba's contributor guidance says sentences are CC BY by default, while CC0 is an explicit contributor choice that requires access to the CC0 contribution feature. The same guidance limits CC0 to original sentences created by the contributor; translations are derivative works and cannot be independently marked CC0 under the current feature. Audio is separately licensed and is not included in the text-only CC0 subset.

The terms of use place responsibility for respecting each sentence's licence on the reuser and state that commercial reuse depends primarily on the individual contributor's choice. The CC0-only export provides a way to avoid mixing the default CC BY 2.0 FR sentence population with the explicitly CC0 subset. Do not use the general sentences export as if it were CC0, and do not add translations, audio, lists, tags or other associated files unless their separate rights are reviewed.

**Disposition: CONDITIONAL — high-priority, bounded candidate for later text-only acquisition review.** The official export and contributor rules support a distinct CC0 subset, but the exact current export, source records, privacy/quality risks and project-specific suitability still need verification before acquisition approval.

Before any acquisition:
- Pin the exact weekly export date, filename, retrieval date, file hash and official page/terms snapshot.
- Confirm that the selected file is specifically the CC0-only export, not the general CC BY 2.0 FR sentence file.
- Retain sentence ID, the raw `Lang` value and last-modified date in every derived record; validate the `Lang` code standard against an identified reference before normalising it, and preserve source-to-derived mapping and transformation history.
- Do not merge translated sentences or audio into the CC0 subset. Translations and audio require separate rights review.
- Review for personal data, names, contact details, sensitive material, spam, offensive text and other unsafe or low-quality records; CC0 does not waive privacy or safety obligations.
- Measure language distribution, sentence length, script coverage, duplicates, near-duplicates and malformed text. The export is sentence-level and context-poor, so it should be treated as a small supplementary source rather than a complete general-purpose pretraining corpus.
- Decide which language(s) the baseline is intended to model before selecting language subsets.
- Create project-controlled train/train-validation/dev/final-held-out manifests only after explicit source and scope approval. Keep sentence IDs and duplicate clusters grouped to prevent leakage.
- Record CC0 1.0 provenance in manifests and retain the exact export version so future removals or corrections can be traced.

## CC0 legal scope and residual rights

Creative Commons describes CC0 1.0 as a public-domain dedication, with a public licence fallback where a waiver is not effective. Its scope is copyright and related/neighboring rights held by the person applying CC0; it does **not** waive that person's patent or trademark rights, nor does it extinguish publicity/privacy rights or other rights belonging to third parties. The CC0 deed and legal code also disclaim warranties, including any guarantee that the affirmer has cleared all third-party rights. Consequently, a CC0 label is strong evidence about the contributor's intended copyright dedication, but it is not proof that every sentence is free of third-party claims or personal information.

Tatoeba's own Terms of Use state that contributors are responsible for the rights in their contributions and that the site cannot systematically check all content. The CC0 contributor feature is limited to original sentences created by the contributor, but that rule does not independently verify authorship or eliminate possible third-party rights. Retain the CONDITIONAL disposition and require privacy/safety review and a conservative rights-provenance gate before any acquisition.

Primary CC0 evidence: [CC0 1.0 deed](https://creativecommons.org/publicdomain/zero/1.0/deed.en), [CC0 1.0 legal code](https://creativecommons.org/publicdomain/zero/1.0/legalcode.en), and [Creative Commons CC0 FAQ](https://wiki.creativecommons.org/CC0_FAQ).



### Language-code policy clarification

Tatoeba's own language-request guidance says newly supported corpus languages should use three-letter ISO 639-3 identifiers and be individual languages rather than macrolanguages. However, the same guidance explicitly allows legacy exceptions, and Tatoeba's language-exceptions article documents historical exceptions (including entries such as CycL, Berber and Nahuatl, plus a number of ISO 639-3 macrolanguage codes) and explains that earlier language codes were not always assigned under the current policy. The current CC0 export's language list includes names that also appear in Tatoeba's exceptions list, including Arabic, Berber and Odia, as well as “Unknown language”. The export page does not publish the underlying code for each displayed language name in its prose, so exact code-to-name matches must be verified from a separately approved snapshot.

This establishes ISO 639-3 as Tatoeba's normal policy for newly supported languages, but it does **not** establish that every value in the CC0 export is a valid, current ISO 639-3 code. Preserve the raw Lang value. For any separately approved snapshot, build a versioned per-value mapping/validation report that distinguishes standard ISO 639-3 identifiers, documented legacy exceptions, unknown/unresolved values and any macrolanguage/individual-language issues. Do not silently normalise, discard or relabel exceptional values. The candidate remains CONDITIONAL.

## Project relevance

This is a more practical bounded candidate than multi-terabyte web crawls: the official export is a sentence-level text file with stable sentence IDs, language codes and modification dates. It may provide a small supplementary text source after privacy, quality and language-distribution checks. It is not sufficient by itself to establish a diverse general-purpose training corpus, and its size/token count has not been measured by IPAD LLM.

## Primary evidence

- Tatoeba, [Downloads — sentence exports and CC0-only export](https://tatoeba.org/en/downloads).
- Tatoeba, [Language requests](https://en.wiki.tatoeba.org/articles/show/new-language-request) — normal ISO 639-3 policy for newly supported individual languages, with explicit legacy exceptions.
- Tatoeba, [Language exceptions](https://en.wiki.tatoeba.org/articles/show/tatoeba-supported-languages-exceptions) — historical exceptions include macrolanguage codes, collection-of-languages codes and codes outside ISO 639-3; the list says it may not be exhaustive.
- Tatoeba, [How to contribute under CC0](https://en.wiki.tatoeba.org/articles/show/cc0-contributions).
- Tatoeba, [Terms of Use — reusing website content](https://tatoeba.org/en/terms_of_use).

**No Tatoeba export or sentence was downloaded, copied, sampled or processed. No source was approved or assigned to any split. No contributor access request, licence acceptance, permission request, contract or payment was made.**
