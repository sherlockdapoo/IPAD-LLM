# Our World in Data written content and chart-data rights audit

**Research date:** 2027-01-01  
**Scope:** Public OWID reuse guidance, organisation/about pages, published Chart Data API documentation and the current OWID Grapher repository licence. Desk research only; no API request, chart download, article scrape or dataset acquisition was performed.

## 95. Our World in Data (OWID) — CONDITIONAL for OWID-authored written material; HOLD for mixed/third-party chart data

### Organisation and content classes

Our World in Data (OWID) is produced collaboratively: researchers associated with the University of Oxford provide scientific/editorial contributions, while Global Change Data Lab (GCDL), a UK nonprofit, publishes and maintains the website and data tools. OWID describes its outputs as narrative articles, short data insights, topic pages, charts and data tools. Its About page says OWID charts, articles and data are licensed under CC BY unless otherwise stated. This is a useful general statement, but it must be applied only to material OWID actually produces and only after item-level exceptions and embedded third-party material are checked.

The sources must be separated into distinct rights objects:

1. **OWID-authored article prose / data insights:** CONDITIONAL candidate where the specific page is OWID-authored, the applicable CC BY notice is present or otherwise clearly applicable, author and canonical URL are captured, and third-party quotations, extracts, images, charts and embedded material are excluded or separately cleared.
2. **OWID-created charts and visualisations:** CONDITIONAL for the chart itself where it bears the OWID logo and CC BY copyright stamp, unless otherwise stated. The underlying data may have different rights and must not be treated as cleared by the chart licence.
3. **Underlying chart data and indicator tables:** HOLD as an aggregate source. OWID says most data comes from third-party providers and remains subject to the providers' terms. Some datasets are collated or substantially processed by OWID and are CC BY, but the source and licence must be read from each chart's “Learn more about this data” citation/metadata. Data rights cannot be inferred from the article or chart's CC BY status.
4. **Grapher software/source code:** EXCLUDE from this corpus and do not reuse as software. The current OWID Grapher repository licence permits viewing/studying for transparency and educational reference but restricts copying, modification, distribution or other project/product/service use without prior written permission. Historical MIT grants apply only to copies/versions obtained under the earlier licence; the current repository is not generally MIT-licensed.
5. **OWID name, logo and branding:** do not use independently or in a way that implies endorsement. The FAQ limits logo use to its appearance on licensed OWID material and prohibits standalone logo use or implied endorsement.

### Written-content licence and reuse conditions

OWID's About page states that its charts, articles and data are licensed under Creative Commons BY unless otherwise stated. Its FAQ separately permits republishing/reproducing OWID articles and writing without permission, provided attribution and reuse guidelines are followed. The FAQ requires credit to OWID and the named authors, a statement that OWID is not an active contributor to the republishing work, and a link to the original material. It also says not to present the work as endorsing a position outside the authors' intent and says material edits beyond limited changes for time, location and editorial style require prior approval.

That editing/approval guidance is more restrictive in wording than the broad adaptation permissions normally associated with CC BY. This audit does not resolve the legal relationship between the FAQ guidelines and the applicable CC BY licence. Do not assume the CC BY label alone settles every training, adaptation or downstream-use question. Keep this source CONDITIONAL and obtain appropriate legal review of the terms before any acquisition or transformation.

For any future candidate item, capture:
- canonical article URL, title, named author(s), publication and last-updated dates, retrieval date, language and page-level licence/credit notice;
- whether the page is an article, insight, topic page, chart caption or third-party contribution;
- exact original text boundaries and any quoted passages, excerpts, externally authored sidebars, embedded chart text, images, captions or other third-party components;
- immutable HTML/text snapshot hash, source revision or archive/version identifier where available, and a record of later corrections or replacements;
- attribution and original URL, plus the exact licence version/notice captured at retrieval.

Do not remove author attribution or source URLs during extraction. Avoid collecting comments, user submissions, contact details or other incidental personal information. Do not treat author affiliation with Oxford as a licence from the University; the OWID/GCDL terms and page-specific provenance are the relevant evidence.

### Chart data API, metadata and provenance

OWID's public Chart Data API documentation describes per-chart CSV, JSON metadata and ZIP downloads. The ZIP includes CSV data, metadata and a README. The metadata is documented to include chart configuration, column metadata such as units, timespan and citations, and a download timestamp. The API documentation labels the API version 1.0.0 and the API itself CC BY 4.0; it also documents a 403 response when data is non-redistributable. This is strong evidence of a useful provenance/metadata interface, not a blanket licence for every numeric series returned by it.

The documentation's example metadata includes fields such as `lastUpdated`, `nextUpdate`, `citationShort`, `citationLong` and a `fullMetadata` URL. These can support source lineage and freshness tracking. They do not themselves establish that a third-party provider's underlying data is licensed for commercial model training. A 403 “Data is non-redistributable” response must be respected; do not attempt to circumvent it or infer permission from public visibility.

If this source is ever reconsidered, only an individually documented OWID-produced text corpus should be evaluated first. Numeric indicator values should remain a separate structured-data project with provider-by-provider rights review, not be folded into the language-text corpus. Preserve full metadata and source-provider citations, exact chart/indicator IDs, chart version, dateDownloaded, lastUpdated, nextUpdate, source and processing description, units, entity/time coverage, and any non-redistributable marker. Since the public API and live charts can change, pin exact responses and hashes only after acquisition is explicitly authorised.

### Quality, suitability and risks

Potential strengths of OWID-authored explanatory prose include modern English, clear explanatory structure, named authors, topical breadth across science, health, economics, environment and public policy, and article-level citation links. OWID states that it uses a careful data-selection process and regularly investigates anomalies, sometimes working with original data providers. These are positive editorial signals, not independent validation of every claim or a substitute for content-level QA.

Risks and controls:
- **Third-party quotations and embedded content:** exclude or separately clear; a page-level OWID licence does not automatically license quoted works, external images, charts or data.
- **Data-derived prose:** preserve source citations and publication date; statistics can become stale or be revised. Do not silently detach a claim from its time period, geography or measurement definition.
- **Chart/data contamination:** keep chart assets, captions, underlying datasets and article prose as distinct content types. Numeric data tables are not natural-language text examples.
- **Editorial restrictions:** resolve the FAQ's prior-approval language for material edits against the CC BY licence before any transformation.
- **Copyright and attribution:** retain authors, GCDL/OWID attribution, canonical URL, exact notice and retrieval/version evidence.
- **Privacy:** screen incidental names and personal data in case studies, quotations and embedded materials.
- **Evaluation contamination:** keep known benchmark questions, answers and assessment material out of training; deduplicate against protected evaluation sources.
- **Corpus coverage:** no complete article inventory, stable bulk text export, total eligible word/token count, language breakdown or snapshot cadence was established in this desk audit.
- **Software confusion:** the Grapher repository is not the content licence and must not be treated as an open-source software source.

### Disposition and acquisition gate

**CONDITIONAL — OWID-authored written content only, at individual page level.** This is a research lead, not approval to scrape, download, copy or train. The FAQ's editing restriction needs legal interpretation before acquisition or transformation. Third-party content is HOLD unless separately licensed; underlying chart data is HOLD by default and requires provider-level rights review; Grapher software is EXCLUDE from reuse under the current licence.

Before any future pilot, require explicit project approval, a bounded list of canonical article URLs, page-level rights evidence, a text/third-party segmentation plan, an attribution-preserving manifest, immutable hashes/version capture, privacy and quality checks, a word/token and language inventory, deduplication, and split-contamination controls. No API call, article download, scrape, data export, registration, permission request or licence acceptance was made in this audit.

### Primary sources

- OWID [About](https://ourworldindata.org/about) — organisation, content classes and general CC BY statement.
- OWID [FAQs and User Guidelines](https://ourworldindata.org/faqs) — article reuse conditions, third-party data distinctions, citation requirements, API and software restrictions.
- OWID [reuse and Chart Data API announcement](https://ourworldindata.org/easier-to-reuse-our-data) — CSV/JSON/README download package, API and stated data-processing workflow.
- OWID [Grapher Chart API documentation](https://owid-docs.readthedocs.io/projects/etl/api/chart-api/) — API version, CC BY 4.0 label, metadata fields and non-redistributable 403 response.
- OWID [current Grapher repository licence](https://github.com/owid/owid-grapher/blob/master/LICENSE.md) — current proprietary restrictions and historical MIT-version note.
