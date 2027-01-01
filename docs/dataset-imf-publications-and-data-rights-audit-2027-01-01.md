# International Monetary Fund (IMF) publications and statistical content rights audit — 2027-01-01

**Preliminary disposition: EXCLUDE IMF-authored publications and website content from the current corpus unless an explicit permission is already in force that expressly covers LLM training. IMF statistical data is also HOLD for model training pending an explicit permission that covers that use. No permission route was pursued.**

## Scope reviewed

This audit distinguishes:
- IMF-authored reports, books, working papers, flagships, periodicals, manuals and explanatory website text;
- IMF statistical data produced or curated by the IMF, including WEO, IFS, balance-of-payments, direction-of-trade, government-finance, commodity-price, financial and exchange-rate datasets;
- third-party material embedded in IMF publications or hosted/linked by IMF sites;
- bibliographic metadata and discovery records, which are not treated as a licence to reuse the underlying publication.

The IMF eLibrary describes itself as a comprehensive archive of IMF publications, including books, journals, papers, flagships and official reports/documents, with coverage dating to 1946. Its platform describes PDF downloads for publications and ePub/online-reading availability for many items. This is access and format information, not a corpus-reuse grant.

## Rights findings

The current IMF Copyright and Usage policy states that:
- non-systematic downloading/printing is permitted only for personal, non-commercial use, without resale, redistribution, compilation or derivative works;
- systematic downloading/copying and substantial reuse beyond its stated fair-use limits require written permission;
- automated bulk downloading is prohibited without explicit permission;
- IMF content and sites may not be used for LLM training without explicit permission;
- third-party material not attributed to the IMF requires permission from its respective copyright holder.

The policy's fair-use allowance is for non-commercial purposes and limits excerpts from each source to the lesser of 1,000 words or one-quarter of that source, with citation. It is not a basis for systematic corpus acquisition or model training.

The policy contains separate terms for IMF-produced/curated statistical data. Those terms permit specified extraction, copying, derivative works, publication and distribution with accurate attribution, integrity safeguards and disclosure of material transformations. However, the same page says other general terms continue to apply and that potential commercial reuse of IMF Data requires permission. The LLM-training prohibition is expressed broadly for IMF Content and Sites. Accordingly, the data carve-out must not be treated as an LLM-training grant: keep these data outside the training corpus unless explicit written permission clearly covers the intended ML use.

The IMF eLibrary FAQ states that IMF content is not public domain and that commercial or systematic distribution is not permitted under ordinary user rights. Free access, online reading, downloadable PDF/ePub formats, a citation export, or a public metadata record do not change the rights position.

## Candidate taxonomy and disposition

| Material | Disposition | Reason |
|---|---|---|
| IMF-authored reports, flagships, books, papers, manuals and periodicals | **EXCLUDE** | Express LLM-training prohibition without explicit permission; systematic acquisition and commercial reuse are not granted by ordinary access terms. |
| IMF-authored explanatory website content | **EXCLUDE** | Same LLM-training prohibition and restrictions on systematic copying/derivative use. |
| IMF statistical data and databases | **HOLD — not cleared for training** | Separate reuse terms allow specified data reuse, but commercial reuse requires permission and the general terms continue to apply; no explicit LLM-training grant found. Keep structured data separate from prose regardless. |
| Third-party material in IMF publications/sites | **EXCLUDE unless independently cleared** | IMF states it may not own/control all rights and directs users to the relevant third-party holder. |
| Bibliographic metadata and catalogue records | **Not a text-corpus substitute** | Discovery metadata does not confer rights in linked full text; any metadata reuse needs its own applicable terms and scope review. |

## Acquisition and corpus-readiness findings

- IMF eLibrary is a discovery and publication-access platform, not a bulk-training corpus licence.
- The reviewed public material describes individual publication downloads and chapter/article-level PDF/ePub options; it does not establish a permitted bulk full-text export for model training.
- The current copyright page expressly prohibits automated bulk download without explicit permission.
- The reviewed material does not establish a stable, complete, machine-readable full-text inventory, a reproducible corpus snapshot, total English-only item count, or token count.
- Publication types span long-form reports/books and shorter papers/periodicals. They should not be mixed without source-type metadata even if a future separate rights grant were obtained.
- IMF material may include translated content; the policy says the English version is controlling. Preserve language and edition identity if ever reviewed under a separate permission.
- Third-party figures, charts, maps, photographs, tables, quoted material and linked content need independent rights/provenance review. The IMF's disclaimer says it does not warrant ownership/control of all rights in site content.

## Project controls and decision

- **Do not add IMF publications, IMF website text or IMF statistical content to any training manifest under the current evidence.**
- A future change in disposition would require an explicit permission already validly obtained for the exact content and intended workflow, including systematic acquisition, copying, transformation, commercial model training and relevant downstream model/weight distribution. This audit does not initiate or recommend a permission request.
- Keep metadata-only discovery separate from the underlying works; do not infer a content licence from public availability.
- No IMF account, API, download, scrape, export, sample, contact, permission request, licence acceptance, acquisition, processing, approval or split assignment was performed.
- No source is approved. No model, tokenizer, application, training, evaluation or infrastructure changes were made.

## Official evidence

- IMF Copyright and Usage: https://www.imf.org/en/About/copyright-and-terms
- IMF eLibrary FAQ (user rights and publication coverage): https://www.elibrary.imf.org/page/Frequently%20Asked%20Questions%20%20%20%20%20/frequently-asked-questions-
- IMF eLibrary startup guide (publication formats and download options): https://www.elibrary.imf.org/page/72
- IMF eLibrary Rights and Permissions: https://www.elibrary.imf.org/page/53

Research performed from public official policy/help pages only. No IMF content was downloaded or copied.
