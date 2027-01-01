# Stack Exchange Network and Stack Overflow Data Dumps — Rights and Provenance Audit

**Research date:** 2027-01-01  
**Scope:** Publicly accessible Stack Exchange user contributions, per-site data dumps and the network-wide dump.  
**Disposition:** **EXCLUDE from the current acquisition/training plan unless the platform's express written permission and access conditions are first resolved by qualified legal review.** This is a preliminary operational screen, not legal advice or a final legal determination.

## 237. Contribution-level licence chronology

Stack Overflow's official licensing help page says publicly accessible user contributions are licensed under Creative Commons Attribution-ShareAlike (CC BY-SA), with the applicable version determined by contribution date:

- Before 2011-04-08 UTC: CC BY-SA 2.5.
- From 2011-04-08 up to (but not including) 2018-05-02 UTC: CC BY-SA 3.0.
- On or after 2018-05-02 UTC: CC BY-SA 4.0.

The applicable licence for each Question and Answer revision is available from that post's timeline. A single current-site label is therefore insufficient: a rights ledger would need to preserve the post/revision identity, contribution date, author/attribution information and exact licence version. Comments and other content types must not be assumed to share a post's licence without confirming the governing terms.

Official source: [What is the license for the content I post?](https://stackoverflow.com/help/licensing).

## 238. Dump access and LLM-training restriction

The official per-site data-dump help page states that dumps are made available quarterly through a user's account settings. It instructs the downloader to check a box affirming that the file will **not** be used for LLM training before downloading. That is a direct access-path blocker for this project; we must not download a dump through that route or make an affirmation inconsistent with the intended use.

The October 2026 staff announcement says the network-wide dump was restored, with a snapshot through 2026-09-30 expected soon and quarterly publication intended. It also points users to the same preferences/data-dump area. The older 2024 announcement describes a separate contact/partner path for people interested in LLM-training use. Those announcements do not themselves constitute permission for this project.

Official sources:
- [How do I access a data dump for a Stack Exchange site?](https://webapps.stackexchange.com/help/data-dumps).
- [The return of the network data dump](https://meta.stackexchange.com/questions/419975/the-return-of-the-network-data-dump).
- [Announcing a change to the data-dump process](https://meta.stackexchange.com/questions/401324/announcing-a-change-to-the-data-dump-process).

## 239. Acceptable Use Policy: automated collection

The Stack Exchange Network Acceptable Use Policy's Content Scraping/Bot Policy prohibits automated systems used to access a Network website or Service, or collect/copy its content, for developing, building, training, testing, indexing, benchmarking or improving generative AI, chatbot, LLM or machine-learning systems. It states that the policy exception requires express prior written consent.

This provision is an additional blocker independent of the contribution-level CC BY-SA notices. A public-content licence, a downloadable archive, or a third-party mirror must not be treated as proof that the project's intended collection route is permitted under the platform's current access/use rules. The precise interaction between the public contribution licences, dump access terms and AUP is a legal question; this audit does not resolve any conflict or assert that one instrument overrides another.

Official source: [Stack Exchange Network Acceptable Use Policy](https://webapps.stackexchange.com/legal/acceptable-use-policy), especially the Content Scraping/Bot Policy.

## 240. Provenance, attribution, privacy and quality gates

If a future rights review establishes an authorised route, the following would still be mandatory before any data could be considered:

1. Preserve the original dump name, site identifier, release/snapshot date, retrieval provenance, cryptographic hash and source terms in a versioned manifest.
2. Retain per-post and per-revision licence versions and the author/title/source-link attribution data needed to evaluate CC BY-SA obligations. Do not collapse historical 2.5, 3.0 and 4.0 contributions into one assumed licence.
3. Obtain legal review of how ShareAlike applies to transformed training material, model weights/checkpoints, generated outputs and any distribution of derivatives. Do not assume that training automatically satisfies or avoids ShareAlike.
4. Exclude deleted, redacted, private, moderator-only, or otherwise non-public material; inspect user/profile and comment fields for personal information and apply a documented privacy-minimisation process.
5. Apply quality, abuse, spam, duplication, code-safety and harmful-content filters. Keep source citations and revision lineage so corrections and removals can be handled.
6. Keep benchmark/test material isolated. Do not move posts into train, train-validation, dev or final-held-out manifests until a separately approved data-acquisition and split plan exists.

The archive is a heterogeneous community corpus, not a clean dialogue or coding dataset. It contains multiple sites, topic domains, answer styles and revision histories; site-level or dump-level counts, English-language proportions, code/text proportions, duplicate rates and current completeness have not been measured in this documentation-only audit.

## Decision and current project status

- **Current disposition: EXCLUDE** from the active acquisition plan. Reconsider only after a documented, express written authorisation route is available and counsel has reviewed the interaction of the AUP, dump-access affirmation, contribution licences, attribution and ShareAlike implications.
- Do not use the per-site download route while it requires an affirmation that the dump will not be used for LLM training.
- Do not scrape Network sites or use automated collection for model development without the required express prior written consent.
- No permission or partner request has been made. No terms have been accepted.
- No dumps, posts, profiles, comments, revisions, metadata or API responses were downloaded, copied, sampled or processed.
- No source was approved or assigned to train, train-validation, dev or final-held-out manifests.
- No model, tokenizer, application, training configuration, evaluation material or infrastructure was changed.
- No local tests were run; this batch changes documentation only.

## Primary sources reviewed

1. Stack Overflow Help Center, [What is the license for the content I post?](https://stackoverflow.com/help/licensing) — contribution-date licence chronology and revision-level licence reference.
2. Stack Exchange Help Center, [How do I access a data dump for a Stack Exchange site?](https://webapps.stackexchange.com/help/data-dumps) — quarterly per-site dump access and explicit LLM-training affirmation.
3. Stack Exchange Network, [Acceptable Use Policy](https://webapps.stackexchange.com/legal/acceptable-use-policy) — automated collection restriction and express prior written consent exception.
4. Stack Exchange staff, [The return of the network data dump](https://meta.stackexchange.com/questions/419975/the-return-of-the-network-data-dump) — 2026 network-wide dump restoration and intended quarterly cadence.
5. Stack Exchange staff, [Announcing a change to the data-dump process](https://meta.stackexchange.com/questions/401324/announcing-a-change-to-the-data-dump-process) — 2024 access-path changes, unchanged CC BY-SA statement and LLM-training contact route.
