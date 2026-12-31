# Dataset discovery addendum — encyclopaedic, scientific and education-source audit (2026-12-31)

**Scope:** Research-only rights and suitability assessment. No dumps, papers, books, course materials or other dataset files were downloaded, processed, approved or assigned to splits.

## 24. Encyclopaedic and structured-knowledge sources

| Source | Coverage / source structure | Rights evidence and limitations | Disposition |
|---|---|---|---|
| [Wikidata](https://www.wikidata.org/wiki/Wikidata:Licensing) | Structured knowledge graph: entities, properties, statements, identifiers and multilingual labels/descriptions. Official documentation reports more than 120 million items and over 1.3 million lexemes. The weekly JSON entity dump is the recommended stable bulk representation; filtered query/API access is an alternative for smaller selections. | Wikidata's official policy places structured data in the main, Property, Lexeme and EntitySchema namespaces under CC0. Text in other namespaces is CC BY-SA 4.0; media files have their own licences. CC0 is strong rights evidence for the structured data layer, but does not automatically clear linked images, external descriptions, quoted text, or content outside the structured namespaces. The graph is multilingual and contains statements with varying completeness, references and update histories. | **CONDITIONAL / strongest structured-knowledge rights lead.** Restrict any future candidate to CC0 structured data and English-language labels/descriptions; exclude media and non-CC0 namespace text. Preserve entity IDs, statement qualifiers/references, dump date and source provenance. Evaluate factual consistency, stale/conflicting statements, vandalism, missing context, duplicate aliases and the suitability of converting triples into text. This is structured factual coverage, not a substitute for natural-language prose. |
| [Open Library catalogue](https://openlibrary.org/developers/licensing) | Bibliographic catalogue covering works, editions, authors, subjects and identifiers. Official pages describe more than 20 million edition records and monthly data dumps. It is a catalogue, not a general full-text book corpus. | Open Library says much of its catalogue derives from library data donated to the public domain and requests CC0 1.0 for new community contributions. Its licensing page also cautions that existing rights issues may remain in some contributions and jurisdictions. The data dump contains heterogeneous catalog records; scans and linked book texts are separate materials and are not cleared by the catalogue-data statement. | **CONDITIONAL / metadata-only.** Consider only clearly identifiable bibliographic metadata, with source-field provenance and CC0 evidence retained. Do not treat book scans, previews, linked Internet Archive texts or third-party cover images as cleared. Low value as direct next-token pretraining text; potentially useful for entity/metadata knowledge after record-level quality and duplicate analysis. |

### Structured-knowledge quality controls

- Keep knowledge-graph records distinct from prose corpora and from generated natural-language explanations. If triples are rendered into sentences, record that transformation as synthetic text and preserve the underlying entity/property identifiers.
- English-only selection must be explicit at field level. An English label does not imply that all aliases, descriptions, references or values are English.
- Preserve references, qualifiers, units, time intervals and rank. Flattening statements into unqualified sentences can create false or misleading claims.
- Record dump timestamp/revision, source identifiers, field-level licence classification and extraction code version. Avoid merging contradictory statements without a documented resolution policy.
- Benchmark facts and protected evaluation question/answer pairs must remain excluded from training unless separately approved.

## 25. Scientific and technical reports

| Source | Coverage / access model | Rights evidence and limitations | Disposition |
|---|---|---|---|
| [NASA Technical Reports Server (NTRS)](https://ntrs.nasa.gov/) | NASA scientific and technical information: reports, conference papers, journal articles, patents, images, videos and related metadata. NTRS distinguishes publicly available content from registered NTRS-R material; the latter includes the complete collection and is restricted to eligible NASA personnel, contractors and grantees. The public API exposes citation and download metadata. | Public availability is not a blanket copyright licence. The NTRS API schema exposes document-level copyright determination and third-party-content condition fields, demonstrating that rights status must be checked per record. NASA-authored works created as part of official duties may have different US copyright treatment from contractor, publisher or third-party material; individual reports can contain embedded third-party figures and content. Registered content is out of scope and must not be accessed. | **CONDITIONAL / document-level only.** Restrict review to publicly available records. Require the record's copyright determination, third-party-content conditions, distribution/export-control status and document notices to be checked before any future approval. Exclude registered/restricted records and records with unresolved third-party rights. Preserve report ID, version/date, authorship/funding, metadata snapshot and document-level rights evidence. |

### NTRS controls

- Do not infer reuse permission from the words “publicly available”, a downloadable PDF link, NASA funding, or the existence of an API.
- Treat each report as a separate rights unit. A US-government-authored report may still embed publisher material, third-party charts, photographs or appendices.
- Preserve the API metadata and the copyright/third-party determinations observed at review time; re-check if the record or file is updated.
- Exclude registered NTRS-R content. No credentials or access requests are part of this research.
- For science-text quality, separately inspect mathematical notation, tables, OCR, references, equation rendering, obsolete technical claims and domain-specific abbreviations before considering any sample.

## 26. Education platforms with explicit training restrictions

| Source | Educational coverage | Official terms reviewed | Disposition |
|---|---|---|---|
| [OpenLearn / The Open University](https://about.open.ac.uk/strategy-and-policies/policies-and-statements/copyright-openlearn) | Free course materials and structured educational explanations. | The Open University states that OpenLearn materials are licensed for non-commercial purposes. It separately warns that some video, photographic and other third-party materials carry special restrictions and are not covered by the general licence. | **EXCLUDE under the project's commercial-training policy**, unless the rights holder gives prior written permission for the exact material and intended use. |
| [Khan Academy](https://www.khanacademy.org/about/docs/khan-academy-terms-of-service) | Videos, articles, exercises and educational code. | Current terms grant access to licensed educational content for personal, non-commercial use, generally prohibit downloading/distribution/modification absent an alternate licence, and define commercial exploitation as prohibited without prior written agreement. Its help guidance identifies video/exercise material as CC BY-NC-SA. Separate code terms do not clear the educational prose or video content. | **EXCLUDE under the project's commercial-training policy**, absent prior written permission or a clearly applicable alternate licence for the exact item. Do not treat platform accessibility or code licensing as blanket content permission. |
| [CK-12](https://help.ck12.org/hc/en-us/articles/51042851054235-CK-12-Terms-of-Use) | K–12 science, mathematics and other curriculum materials. | CK-12's current Terms of Use expressly prohibit using its platform or curriculum materials to build or train AI/ML algorithms or models, and require express written permission for non-educational purposes. | **EXCLUDE.** The explicit AI/ML training prohibition makes this incompatible absent express written permission. No contact or permission request is made by this audit. |

### Education-source conclusion

These platforms may be useful for human learning, but free-to-view educational material is not necessarily open for commercial model training. Non-commercial restrictions and explicit AI/ML prohibitions are hard blockers, not technical inconveniences. Do not scrape, download or process these materials for this project.

## Primary evidence reviewed

- Wikidata, [Licensing](https://www.wikidata.org/wiki/Wikidata:Licensing), [Reuse](https://www.wikidata.org/wiki/Wikidata:Reuse) and [Database download](https://www.wikidata.org/wiki/Wikidata:Database_download).
- Open Library, [Licensing](https://openlibrary.org/developers/licensing), [Using Open Library Data](https://openlibrary.org/help/faq/using), [Data dumps](https://openlibrary.org/developers/dumps) and [API usage guidelines](https://openlibrary.org/developers/api).
- NASA, [NTRS public and registered content distinction](https://ntrs.nasa.gov/) and [NTRS API schema](https://ntrs.nasa.gov/api/openapi), including document-level copyright and third-party-content fields.
- The Open University, [Copyright of OpenLearn](https://about.open.ac.uk/strategy-and-policies/policies-and-statements/copyright-openlearn).
- Khan Academy, [Terms of Service](https://www.khanacademy.org/about/docs/khan-academy-terms-of-service) and [materials-use guidance](https://support.khanacademy.org/hc/en-us/articles/202262954-Can-I-use-Khan-Academy-s-videos-name-materials-links-in-my-project).
- CK-12, [Terms of Use](https://help.ck12.org/hc/en-us/articles/51042851054235-CK-12-Terms-of-Use).

**No source in this addendum is approved.** Wikidata and Open Library are conditional metadata/structured-data candidates only; NTRS requires document-level rights checks; OpenLearn, Khan Academy and CK-12 are excluded under current project policy. No dataset files were downloaded or processed.
