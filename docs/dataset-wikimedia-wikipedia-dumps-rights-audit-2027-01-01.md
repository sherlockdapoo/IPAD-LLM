# Wikimedia / Wikipedia text dumps rights and suitability audit

**Research date:** 2027-01-01  
**Scope:** Wikimedia Foundation Terms of Use, CC BY-SA 4.0/GFDL text licensing, official dump documentation, robot policy and dump-transition notices. Preliminary screening only; not legal advice or final rights clearance.

## 156. Wikipedia and Wikimedia project text dumps — HOLD pending licensing and operational review

Wikimedia's default contributor terms license text to the public under both CC BY-SA 4.0 and the GNU Free Documentation License (GFDL), with re-users able to comply with either or both where the default terms apply. The terms expressly permit commercial use when conditions are met. They also require attribution: typically a link to the reused page (whose history identifies contributors), a qualifying stable copy, or an author list. Where material has been imported from another source, the page history, footer and discussion may identify a different licence or additional attribution requirements. Text under CC BY-SA only cannot simply be treated as GFDL-licensed.

CC BY-SA 4.0 has an attribution and ShareAlike condition for adaptations. Wikimedia's terms also require modified or added text to be licensed under CC BY-SA 4.0 or later, and a notice/link to the licence with copies of distributed modified material. Whether model training, model weights, generated outputs or a particular downstream distribution constitutes an adaptation or otherwise triggers ShareAlike obligations is a legal question that this research does not resolve. The project should not assume that training use is automatically outside the licence, nor that weights are automatically a derivative work.

Wikimedia publishes public dumps of wiki content and metadata, including XML/SQL content dumps. The dumps page says they are free to download and reuse, produced monthly as of 2026, but warns that they are not backups, consistent or complete. It also flags major transition changes around January 2027: legacy content dumps deprecated in January 2026 are being sunset, and replacement MediaWiki Content File Exports have a publication safety buffer. A dump snapshot must therefore be tied to a specific format, date and documented export system; old instructions and paths may no longer be valid.

Wikimedia's robot policy says to prefer dumps over large volumes of live requests, accurately identify automated clients with a valid User-Agent, honour robots.txt and retry delays, and follow applicable request limits. A June 2026 Wikimedia Foundation notice says valid User-Agent enforcement is being applied to automated dump downloads as well as other programmatic access. This is an operational requirement, not a licence grant.

**Disposition: HOLD — potentially valuable broad-domain text, but not approved for IPAD LLM training under the current rights gate.** The unresolved ShareAlike/model-training question is material to the project's intended use and distribution. Reconsider only after qualified legal review determines whether the proposed training and downstream model distribution comply with applicable CC BY-SA/GFDL obligations and the project explicitly accepts the resulting conditions. No legal conclusion is implied here.

Required gates before reconsideration:
- Obtain qualified legal review for the intended use: model training, checkpoints, model weights, inference, generated outputs, fine-tuning, redistribution and commercial/non-commercial distribution.
- Decide whether the project can comply with CC BY-SA 4.0 ShareAlike and GFDL requirements where they apply; document the rationale and any applicable licence-specific route.
- Select a specific wiki/project and language edition; do not treat every Wikimedia project as one homogeneous corpus.
- Preserve page ID, revision ID, title, namespace, source URL, contributor/history attribution route, dump date, source licence, imported-content notices and transformation lineage.
- Exclude non-main namespaces, templates, talk pages, user pages, project administration, deleted/restricted content, non-text media and material marked fair use or otherwise not freely reusable.
- Review page-level imported text and additional attribution notices. Do not infer every page is covered solely by the default licence.
- Define a privacy and safety filter for personal data and sensitive or harmful user-generated content. Wikimedia dumps are community-authored and may contain contentious, low-quality or personal material.
- Select the current supported dump/export format and verify the January 2027 transition status before any acquisition. Do not rely on deprecated legacy content dump paths.
- Respect the current User-Agent policy, robots.txt, published rate limits and any dump-specific requirements.
- Assess quality: citation markup, templates, tables, lists, navigation boilerplate, vandalism, reverts, duplicate/revision history, stale facts, uneven topic coverage and style variation.
- Treat Wikipedia as a broad but uneven encyclopaedic source, not conversational dialogue. It should be a bounded knowledge supplement rather than the dominant source for a small baseline model.
- Keep all dev and final-held-out evaluation sources separate; do not fit tokenizer or training corpus on protected evaluation data.

## Practical project relevance

The potential value is breadth: encyclopaedic explanations, named entities, factual prose and many subject areas. The cost is significant cleaning and rights complexity, plus possible size pressure on the local-first laptop workflow. No dump size, token count, language distribution, quality score or storage requirement has been measured by IPAD LLM.

## Primary evidence

- Wikimedia Foundation, [Terms of Use — licensing of content](https://foundation.wikimedia.org/wiki/Policy:Terms_of_Use#7._Licensing_of_Content) — CC BY-SA 4.0/GFDL, commercial use, attribution and ShareAlike requirements.
- Wikimedia Foundation, [Terms of Use / CC BY-SA 4.0 details](https://foundation.wikimedia.org/wiki/Policy:Terms_of_Use) — current licensing and reuse conditions.
- Wikimedia Meta-Wiki, [Data dumps](https://meta.wikimedia.org/wiki/Data_dumps) — dump availability, formats, frequency, limitations and transition notices.
- Wikimedia, [Robot policy](https://wikitech.wikimedia.org/wiki/Robot_policy) — User-Agent, robots.txt, dump preference and request limits.
- Wikimedia Foundation mailing list, [User-agent enforcement for dumps](https://lists.wikimedia.org/hyperkitty/list/wikitech-l@lists.wikimedia.org/thread/37FTS72SEWZ33WHMJV33SSGJL47HZH7D/) — June 2026 notice of enforcement on automated dump downloads.

**No Wikimedia dumps, page text, API records, revision histories, samples or metadata were downloaded, copied, sampled or processed. No account, API credential, permission request, licence acceptance, contract or payment was made. No source is approved or assigned to train, train-validation, dev or final-held-out.**
