# legislation.gov.uk UK legislation text rights and suitability audit

**Research date:** 2027-01-01  
**Scope:** The National Archives' legislation.gov.uk reuse statements, contributor notices, OpenAPI documentation, fair-use policy and accessibility guidance. Preliminary screening only; not legal advice or final rights clearance.

## 155. legislation.gov.uk statutory text — CONDITIONAL, high-priority structured-text candidate

Legislation.gov.uk is the official online home of UK legislation across England, Scotland, Wales and Northern Ireland. The National Archives manages the publishing service on behalf of HM Government. Its pages state that all content is available under the Open Government Licence (OGL) v3.0 **except where otherwise stated**. This is a meaningful rights signal for a bounded, official text collection, but it is not a blanket clearance for every item or linked resource.

The official contributor/reuse statement says that all text of legislation on the site can be reused under OGL. It separately identifies content derived from Westlaw UK and British History Online and provides additional attribution statements for those contributions:
- Westlaw UK: "Westlaw UK derived from Crown Copyright material and contributed to legislation.gov.uk"
- British History Online: "British History Online derived from Crown Copyright material and contributed to legislation.gov.uk"

The same statement identifies EU-derived content as reused under the separate Commission Decision 2011/833/EU regime. That material must not simply be labelled OGL; either exclude it from an OGL-only subset or retain and apply its distinct reuse terms.

The site exposes structured machine-readable alternatives, including XML and RDF/XML on individual legislation resources, and publishes OpenAPI documentation for search, document, identifier, effects, impact-assessment and explanatory-note APIs. The fair-use policy encourages reuse and automated access but sets operational constraints: identify non-browser clients with a legitimate User-Agent, respect the request-rate ceiling, follow crawl-delay guidance, and use a different download route rather than a large one-off crawl of the site/API. The policy points to New Legislation and Publication Log feeds for updates.

**Disposition: CONDITIONAL — high-priority candidate for a narrow, structured UK statutory-text corpus.** The public OGL statement and structured formats make this more promising than heterogeneous web crawls. It is not yet approved: item-level exceptions, EU-derived content, third-party material, personal data and the appropriate bulk-access route need to be resolved first.

Before acquisition:
- Define the exact jurisdictions, document classes and date range; do not indiscriminately ingest every item or linked resource.
- Preserve each document's URI/identifier, jurisdiction, type, year/number, enacted/made date, version/status, source URL, retrieval timestamp and licence/attribution provenance.
- Include only documents explicitly within the OGL v3.0 scope. Exclude EU-derived content from an OGL-only subset unless its separate Commission reuse conditions are reviewed and recorded.
- Preserve the additional Westlaw UK and British History Online attribution where their contributed text is used.
- Exclude or separately clear third-party material, linked attachments, images, embedded treaty documents, commercial publications and any content carrying a different rights notice.
- Exclude private/personal Acts and records containing personal data unless a separate lawful basis and rights clearance are established; OGL does not license personal data.
- Prefer accessible HTML/XML text. Exclude image-only scans, OCR-only material with unverified quality, formula images and embedded images of separate documents unless separately reviewed.
- Use official API/feed/bulk mechanisms in accordance with the current fair-use policy; do not run a broad crawl or exceed request limits. Contact The National Archives before acquisition if the intended volume or method may affect service capacity.
- Preserve version history carefully: enacted, revised and point-in-time texts are different records. Avoid training on multiple near-identical versions without a documented deduplication policy.
- Review for legalese, archaic language, repetitive boilerplate, cross-references and jurisdictional imbalance. Treat this as a specialist legal/administrative supplement, not a general conversation corpus.
- Keep benchmark and final held-out evaluation sources isolated from training and tokenizer fitting.

## Practical project relevance

The corpus offers high-quality, structured formal English and UK-specific legal vocabulary, with XML/API support that could suit a deterministic ingestion pipeline. However, legislation is highly specialised and repetitive; it should not dominate the small 5.31M-parameter baseline. No corpus size, token count, language balance, duplicate rate or storage estimate has been measured by IPAD LLM.

## Primary evidence

- The National Archives, [legislation.gov.uk contributors and reuse statement](https://www.legislation.gov.uk/contributors) — OGL scope, Westlaw/British History Online attribution and separate EUR-Lex reuse terms.
- legislation.gov.uk, [OpenAPI documentation](https://www.legislation.gov.uk/openapi) — available structured API modules and formats.
- legislation.gov.uk, [Fair Use Policy](https://www.legislation.gov.uk/fair-use-policy) — automated access requirements, request limits and alternate routes for large downloads/updates.
- The National Archives, [legislation publishing overview](https://publishing.legislation.gov.uk/aboutus) — official publisher and jurisdictional coverage.
- legislation.gov.uk, [Accessibility guidance](https://www.legislation.gov.uk/accessibility) — XML/HTML coverage, scans, OCR and image-only exceptions.

**No legislation files, API responses, bulk archives, records, samples or metadata were downloaded, copied, sampled or processed. No API credentials or access requests were made. No licence acceptance, permission request, contract or payment was made. No source is approved or assigned to train, train-validation, dev or final-held-out.**
