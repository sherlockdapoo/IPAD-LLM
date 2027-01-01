# UK Parliamentary records and Open Parliament Licence audit

**Research date:** 2027-01-01  
**Scope:** UK Parliament copyright guidance, Open Parliament Licence v3.0, Hansard publication information, historic archive notices and official public API documentation. Preliminary screening only; not legal advice or final rights clearance.

## 154. UK Parliament OPL-labelled records and Hansard — HOLD pending record-level scope and personal-data review

UK Parliament's Open Parliament Licence (OPL) v3.0 is materially more permissive than many mixed web-corpus terms. It grants a worldwide, royalty-free, perpetual, non-exclusive licence and expressly permits copying, publishing, distribution, adaptation and commercial exploitation, subject to attribution. The required attribution is: **"Contains Parliamentary information licensed under the Open Parliament Licence v3.0."** The licence is governed by the laws of England and Wales.

However, OPL does **not** license personal data in the information, third-party rights that Parliament is not authorised to license, unpublished information, or certain other excluded rights. Parliament's copyright page says Parliamentary material is governed by OPL, but the operative grant is for material actually made available under that licence. The general copyright page is not a substitute for checking the notice and rights scope of each record or dataset.

Hansard is a substantially verbatim edited report of proceedings in both Houses, including debates, written ministerial statements, votes and other proceedings. Official Parliament pages describe publication and the subject matter. Parliament provides public data APIs for several datasets, including written questions and answers, and the Historic Hansard site documents a basic REST API with JSON output. These are useful technical access routes, but API availability does not itself grant copyright, database or privacy rights.

**Disposition: HOLD — promising UK-origin text lead, but not approved for acquisition or training yet.** Reconsider only records whose exact page/dataset release is explicitly covered by OPL v3.0 and whose contents can be screened for excluded personal data and third-party material. Do not infer that every item returned by a Parliament API is OPL-cleared.

Required gates before reconsideration:
- Pin the exact dataset/API endpoint, release or date range, schema, retrieval date and terms/licence snapshot.
- Obtain confirmation that the specific records and database extraction are covered by OPL v3.0; retain record-level source URLs and any per-record licence metadata.
- Exclude personal data because OPL expressly does not license it. Establish a documented privacy review and conservative removal policy for names/contact details and personal information appearing in the text, not merely speaker metadata.
- Exclude or separately clear third-party quoted/submitted material, attachments, evidence, publications and other content Parliament is not authorised to license.
- Exclude photographs, audio/video, Parliamentary Archives and other categories expressly outside the general OPL coverage.
- Retain required OPL attribution in source manifests and any downstream documentation/product notices where required.
- Preserve source IDs, dates, House/chamber, document type, provenance and transformation lineage.
- Assess domain bias: parliamentary language is formal, political, procedural and UK-specific. It is a specialist supplementary corpus, not a substitute for broad general-domain text.
- Review factual staleness, archaic terminology, transcript editing, duplication and boilerplate.
- Keep all evaluation benchmarks and final held-out material separate from training and tokenizer fitting.

### Historic Hansard archive — separate HOLD / do not assume OPL

The Historic Hansard archive exposes digitised debate material dating back to 1803 and a JSON-capable REST API. However, its own archive landing page states **"All Parliamentary copyrights are reserved"**. That conflicts with assuming the general OPL notice grants reuse rights to this archive. Treat the historic archive as a separate source and do not use it unless Parliament supplies an explicit applicable licence or written permission for the exact material and intended use.

### Practical project relevance

If the rights and privacy gates are resolved, a narrowly scoped set of OPL-labelled contemporary written records or debate text could provide structured UK English prose with stable dates and source identifiers. It would be useful for formal explanation, public-policy and procedural language, but its domain bias means it should remain a supplementary source. No volume, token count, language distribution or data-quality metric has been measured by IPAD LLM.

## Primary evidence

- UK Parliament, [Open Parliament Licence v3.0](https://www.parliament.uk/site-information/copyright-parliament/open-parliament-licence/) — commercial and derivative use, attribution, exclusions and governing law.
- UK Parliament, [Parliamentary copyright guidance](https://www.parliament.uk/site-information/copyright-parliament/) — scope of parliamentary material and exclusions.
- UK Parliament, [Hansard overview](https://www.parliament.uk/about/how/publications/hansard/index/) — report content, editing and publication.
- UK Parliament, [Developer Hub](https://developer.parliament.uk/) — public API catalogue, including written questions and answers.
- Historic Hansard, [API documentation](https://api.parliament.uk/historic-hansard/api) and [archive landing page](https://hansard-archive.parliament.uk/) — JSON access and separate "all Parliamentary copyrights reserved" notice.

**No Parliamentary dataset, API records, transcripts, archives, samples or metadata were downloaded, copied, sampled or processed. No access request, licence acceptance, permission request, contract or payment was made. No source is approved or assigned to train, train-validation, dev or final-held-out.**
