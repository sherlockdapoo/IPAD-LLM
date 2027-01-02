# Google Machine Learning Glossary — rights and corpus-suitability audit

**Audit date:** 2027-01-02  
**Source number:** 451  
**Scope:** The English Google for Developers Machine Learning Glossary at `developers.google.com/machine-learning/glossary`, its page-level copyright footer, Google Developers site policies and the Machine Learning Education Help reuse FAQ. This audit excludes course lesson bodies, interactive widgets, external research papers, third-party datasets, images, audio/video and all non-glossary content.

## Executive disposition

**HIGH-PRIORITY CONDITIONAL candidate for English machine-learning, deep-learning, LLM, NLP, evaluation, responsible-AI and training terminology; HOLD acquisition/training pending resolution of an official licence-version discrepancy and item-level third-party exclusions.**

The glossary is broad and actively maintained. Its coverage includes model architectures, training methods, optimisation, neural networks, attention and self-attention, large language models, agentic systems, data preparation, evaluation metrics, fairness, reinforcement learning, inference and deployment. The page's footer, last updated 11 December 2026, states that page content is licensed under Creative Commons Attribution 4.0 (CC BY 4.0) and code samples under Apache 2.0. Google Developers Site Policies describe CC BY 4.0 as the default for pages carrying that footer and explain attribution and exclusions.

However, the Google Machine Learning Education Help FAQ specifically says that, except as otherwise noted, all content within the Machine Learning domain is published under CC BY 3.0. This conflicts with the current glossary footer and the current general site-policy page. Both are permissive attribution licences, but the exact applicable version and any domain-specific override must be resolved before acquisition. Treat the source as conditional, not cleared.

## Rights and provenance evidence

1. **Current glossary footer.** The reviewed glossary page ends with the notice that, except as otherwise noted, page content is licensed under CC BY 4.0 and code samples under Apache 2.0. The page records a last-updated date of 2026-12-11.
2. **Google Developers Site Policies.** The current site policy explains that pages carrying the CC BY 4.0 notice may be reused and modified with attribution. It gives attribution examples for exact reproductions and modified versions and requires a link back to the original source where possible.
3. **Conflicting Machine Learning FAQ.** The Machine Learning Education Help FAQ states that, except as otherwise noted, all content within `developers.google.com/machine-learning` is published under CC BY 3.0. This is a domain-specific statement that conflicts with the glossary's visible CC BY 4.0 footer and the general site-policy notice. Do not silently select the more permissive or newer-looking version; record the discrepancy and obtain legal clarification before acquisition.
4. **Code samples.** The glossary footer and site policy state that code samples are licensed under Apache 2.0. Keep code samples separate from prose and preserve their own licence and attribution metadata if ever included.
5. **Third-party media and links.** Google Site Policies state that images, audio, video and links to other webpages are not covered by the general CC licence unless specifically noted. The glossary includes images, diagrams, embedded examples and links to papers, external courses and datasets. Exclude those components unless independently cleared.
6. **Trademarks and branding.** Google trademarks and brand features are excluded from the content licence. Exclude Google logos, icons and branding and do not imply Google endorsement.
7. **Attribution.** Google requires attribution for reused and modified material, with source credit and a link to the original page where possible. Preserve the page title, URL, retrieval date, licence version, source organisation and any change/derivative notice in dataset provenance.
8. **LLM-specific questions.** The reviewed policies do not expressly address LLM training, tokenisation, derived datasets or model-weight distribution. CC BY 3.0 and 4.0 both permit broad reuse with attribution, but the licence-version discrepancy and model-training context require legal review. No licence was accepted and no permission was requested.

## Corpus suitability and quality

- The glossary is directly relevant to language-model development and covers both fundamentals and newer LLM concepts.
- Useful term families include attention/self-attention, transformer models, tokenization, training/validation/test sets, loss functions, optimisers, model parameters, inference, data parallelism, model parallelism, grounding, agentic loops, evaluation metrics and responsible-AI concepts.
- Entries often include a tag namespace such as fundamentals, metric, TensorFlow, Google Cloud, responsible AI or generative AI. Preserve these tags as scope metadata; do not treat Google-specific terminology as universally standard.
- Some entries provide detailed examples, equations, tables and links to course lessons. A future terminology-only corpus should keep the term/definition and relevant contextual notes while excluding widgets, images, course material and external sources.
- The page includes contemporary terminology and is actively updated. Pin the page revision/date and record retrieval timestamps; do not treat a live page as a reproducible immutable snapshot.
- Definitions may simplify complex topics for educational use. Preserve cross-references and qualifiers and validate technical claims before assigning a training role.
- Some entries mention sensitive-attribute fairness and health-related examples. Keep the source boundary limited to terminology and educational explanations; do not extract any personal data or user-submitted content.
- Validate duplicate terms, inconsistent definitions across tags, stale API/model names, broken links, encoding and content boundaries.

## Candidate boundary

**Potential future candidate:** English glossary term labels, prose definitions, scope tags and necessary explanatory notes from the Google Machine Learning Glossary, after resolving whether CC BY 3.0 or CC BY 4.0 applies to the page and confirming no item-level exception.

**Exclude:** code samples unless separately processed under Apache 2.0; images, diagrams, audio/video, interactive widgets, Google branding, external linked material, third-party datasets and any component with a separate or unresolved licence.

## Operational and legal gates before any future acquisition

1. Resolve the CC BY 3.0 versus CC BY 4.0 discrepancy between the Machine Learning Education Help FAQ and the glossary page footer/site policy.
2. Pin the exact page version, last-updated date and retrieval timestamp; preserve the applicable licence text and attribution instructions.
3. Extract only glossary prose, term labels, scope tags and relevant contextual notes; keep code examples and visual/media components separate.
4. Exclude third-party links, datasets, papers, images, diagrams, video and branding unless separately cleared.
5. Preserve attribution to Google and a link to the original glossary page; identify changes where required by the applicable CC licence.
6. Obtain legal review of commercial LLM training, text-and-data mining, database rights, tokenisation, derived datasets and model-weight distribution.
7. Measure eligible term counts and token yield only after separately approved acquisition and processing.

## Actions not taken

No glossary bulk extraction, API call, download, sample retention, account action, licence acceptance, permission request, acquisition, processing, tokenisation, source approval or split assignment occurred. Only the public glossary, official site-policy page and official help FAQ were viewed for rights and suitability research. No training, model/tokenizer, evaluation, application or infrastructure work occurred.

## Official sources reviewed

- Google Machine Learning Glossary: https://developers.google.com/machine-learning/glossary
- Google Developers Site Policies: https://developers.google.com/terms/site-policies
- Google Machine Learning Education Help — Can I reuse content from Machine Learning Crash Course?: https://support.google.com/machinelearningeducation/answer/7652594?hl=en
- Creative Commons Attribution 4.0 International: https://creativecommons.org/licenses/by/4.0/
- Creative Commons Attribution 3.0 Unported: https://creativecommons.org/licenses/by/3.0/

## Research conclusion

The Google Machine Learning Glossary is a **HIGH-PRIORITY CONDITIONAL** candidate for broad English ML/LLM terminology. Its current page footer states CC BY 4.0 for page content and Apache 2.0 for code samples, but a domain-specific Google Help FAQ states CC BY 3.0 for the Machine Learning site. Resolve this licence-version discrepancy before any acquisition. Exclude third-party media, linked material, branding and separately licensed code unless individually cleared. Legal review remains necessary for LLM training and model-weight distribution. No source is approved for acquisition or training.


## Current-page licence discrepancy recheck — 2027-01-02

The live English glossary was reopened on 2027-01-02. Its footer still states that page content is licensed under **CC BY 4.0**, code samples under **Apache 2.0**, and gives **2026-12-11 UTC** as the last-updated date. The current Google Developers Site Policies page (last updated 2025-08-06 UTC) describes CC BY 4.0 as the standard notice for many Google Developers pages, provides attribution requirements, and explicitly excludes Google trademarks/brand features and, unless otherwise noted, images, audio, video and externally linked content.

The Machine Learning Education Help FAQ was also reopened on 2027-01-02 and still states that, except as otherwise noted, all content within `developers.google.com/machine-learning` is under **CC BY 3.0**. This is the same unresolved discrepancy recorded in the original audit. The glossary footer is a page-specific CC BY 4.0 notice, while the Help FAQ is a domain-level CC BY 3.0 statement; neither the FAQ nor Site Policies explicitly explains how this particular page-specific notice interacts with the domain-level FAQ. Do not resolve the conflict by silently preferring either version. Obtain written clarification from the rights holder or legal review before any acquisition.

The live page is not a clean text-only glossary: it includes generated page-summary/navigation material, scope tags, formulas, tables, illustrative numeric examples, images/diagrams, interactive “click for details” controls, and links to external courses, papers and datasets. A future allowlist should include only English term headings, prose definitions, scope tags and essential explanatory notes; exclude the page summary/navigation, interactive controls, images/diagrams, code, external course material, linked papers/datasets, branding and other media. Preserve attribution to the original page and identify modifications under whichever CC version is authoritatively confirmed.

**Disposition unchanged:** HIGH-PRIORITY CONDITIONAL; acquisition and training remain on HOLD. No permission was requested, no licence accepted, and no glossary content downloaded or extracted. The live-page recheck confirms the discrepancy persists; it does not resolve it.


## Google site-policy hierarchy recheck — 2027-01-02

A closer reading of the official Google Developers Site Policies clarifies the apparent licence-version discrepancy. The policy says that many pages carry a CC BY 4.0 notice, and that the notice itself applies to the content of that page; it also says the general rule is subject to exceptions and excludes trademarks/brand features and, unless specifically noted, images, audio, video and external linked content. The Machine Learning Education Help FAQ's CC BY 3.0 statement is itself framed as a domain-level default applying except where otherwise noted. The glossary's own footer gives a page-specific CC BY 4.0 notice (and Apache 2.0 for code samples). The most coherent reading is therefore that CC BY 3.0 is the broader ML-domain default, while the glossary's explicit CC BY 4.0 footer is a page-specific exception. This is a reasoned interpretation of the published hierarchy, not written rights-holder confirmation.

Accordingly, do not describe the glossary's licence as an unresolved direct contradiction: for this exact glossary page, the visible page-level CC BY 4.0 notice appears to control. Do not generalise that conclusion to other pages in the Machine Learning domain; check each page's own footer and exclusions. Preserve the exact glossary page snapshot/date, attribution, and the exclusions for media, external links, branding and code. Legal review remains required for LLM training and model-weight distribution.

**Disposition: HIGH-PRIORITY CONDITIONAL; acquisition/training remain on HOLD pending exact page snapshot/provenance, component exclusions and legal review.** No glossary content was downloaded or sampled.

Official policy: https://developers.google.com/terms/site-policies (last updated 2025-08-06 UTC; explains page-level notices and exclusions).
