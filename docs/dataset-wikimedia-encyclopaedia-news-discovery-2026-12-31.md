# Dataset discovery addendum — Wikimedia encyclopaedic and news text (2026-12-31)

**Scope:** Research-only review of English Wikipedia and English Wikinews. No dumps or article content were downloaded, processed, approved or assigned to splits.

## 36. Wikimedia encyclopaedic and news text

| Source | Coverage / provenance | Rights evidence and limitations | Disposition |
|---|---|---|---|
| [English Wikipedia](https://en.wikipedia.org/) | Large, continuously revised encyclopaedia covering general knowledge, science, history, geography, technology and many other domains. Revision history and page identifiers support provenance and version tracking. | Wikimedia Foundation Terms of Use state that contributor-owned text is generally dual-licensed under CC BY-SA 4.0 and GFDL, with reuse permitted commercially when the respective licence conditions are met. Attribution may be by a link/URL to the article or an equivalent stable copy, or author list. Some imported text is available under CC BY-SA only, not GFDL; page footer, history, discussion and source notices must be checked. Non-text media have separate licences. Public-domain content and imported third-party material can carry additional rights conditions. | **CONDITIONAL / high-value encyclopaedic candidate.** Commercial reuse is permitted under the applicable free licences, but ShareAlike/GFDL obligations and their implications for training, generated outputs, checkpoints and model distribution require legal review; do not assume model weights are automatically a derivative work or automatically outside the licence. Use article text only, preserve page/revision IDs and attribution URLs, exclude non-text media, fair-use material and unresolved third-party imports. Consider a text-only page-level policy and retain provenance per revision. Quality review must address citation/markup boilerplate, vandalism, edit wars, unsourced claims, stale pages, topic imbalance, duplication and benchmark contamination. |
| [English Wikinews](https://en.wikinews.org/) | Community-written news articles and historical news coverage. The Wikimedia Foundation Board approved closure; all Wikinews language editions became read-only on 4 May 2026. Existing pages remain readable and dumps remain available, but no new articles can be created on the hosted project. | English Wikinews policy states that material published after 16 December 2024 is CC BY 4.0; material published from 25 September 2005 through 15 December 2024 is CC BY 2.5; earlier material is public domain. The article's publication date therefore determines the default licence band. Media files are separately licensed. The project's policy against submitting copyrighted material does not guarantee that every archived page is free of third-party rights problems. | **CONDITIONAL / historical-news candidate, not a current-news feed.** The CC BY terms permit commercial reuse with attribution, subject to the applicable version and any third-party rights. Record each article's date, revision, licence band, author attribution and source citations. Screen for quoted or embedded third-party content, privacy, factual reliability, corrections, dated events and source concentration. Its 2026 closure means no post-closure coverage can be expected from the hosted project. |

## 37. Wikimedia-specific controls and implications

- Do not infer a single uniform licence from the Wikimedia brand. English Wikipedia and English Wikinews have different licensing structures and revision-date rules.
- For Wikipedia, preserve revision-specific provenance. A current page can contain imported passages with additional attribution or licence conditions; the footer alone is not always enough. Review history, talk/discussion notices and source banners for each selected page.
- For Wikinews, use the publication date to assign the default licence band: CC BY 4.0 after 16 December 2024; CC BY 2.5 from 25 September 2005 to 15 December 2024; public domain before 25 September 2005. Verify page-level exceptions and third-party quotations.
- Both sources are user-contributed and require quality controls. Publication on a Wikimedia project is not an editorial guarantee. Retain revision IDs and run vandalism, spam, near-duplicate, citation/boilerplate and benchmark-contamination checks.
- Wikipedia is a strong candidate for encyclopaedic knowledge, but it should not substitute for primary scientific or official sources and may over-represent highly edited or popular topics.
- Wikinews is a bounded historical corpus after the May 2026 read-only transition. It should not be described as a live or continuously updated news source.
- CC BY-SA/GFDL and CC BY have different compliance obligations. The project should obtain legal review of attribution implementation, ShareAlike/GFDL implications and the intended distribution of checkpoints/models before any Wikipedia text acquisition.
- No size or token estimate is asserted. Any estimate requires an approved, rights-cleared sample and the project's actual tokenizer.

## Primary evidence reviewed

- Wikimedia Foundation, [Terms of Use — contributor text licences and attribution](https://foundation.wikimedia.org/wiki/Policy:Terms_of_Use).
- Wikimedia Foundation, [Licensing update — CC BY-SA 4.0 attribution and imported-text details](https://meta.wikimedia.org/wiki/Licensing_update).
- Wikimedia Foundation, [December 2026 Board update — Wikinews became read-only in May](https://meta.wikimedia.org/wiki/Wikimedia_Foundation_Board_noticeboard/December_2026_update).
- English Wikinews, [Copyright policy — publication-date licence bands](https://en.wikinews.org/wiki/Wikinews:Copyright).
- Wikimedia Foundation, [Board announcement approving Wikinews closure](https://lists.wikimedia.org/hyperkitty/list/wikimedia-l%40lists.wikimedia.org/message/XOP5OXEYO2XLQJNGFJHCYOPJT5LPTF7P/).
- Creative Commons, [CC BY 4.0 deed](https://creativecommons.org/licenses/by/4.0/).

**No source in this addendum is approved.** English Wikipedia is conditional pending per-page provenance and legal review of ShareAlike/GFDL implications. English Wikinews is conditional as a closed, historical news corpus with date-specific CC BY terms and page-level third-party review. No files were downloaded or processed.
