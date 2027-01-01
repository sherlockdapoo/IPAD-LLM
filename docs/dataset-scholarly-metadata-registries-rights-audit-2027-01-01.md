# Scholarly metadata registries and repository rights audit — 2027-01-01

This focused screening reviews eight scholarly-infrastructure sources for possible metadata/provenance support in IPAD LLM dataset engineering. It is a preliminary rights and suitability screen, not legal advice or final clearance. Metadata licences do not grant rights to linked publications, abstracts, datasets, software, figures, or other deposited files unless the relevant rightsholder licence expressly covers them.

## 229. Crossref — bibliographic metadata and abstracts

**Disposition: CONDITIONAL — metadata only; exclude unlicensed abstracts.**

Crossref states that most bibliographic metadata are factual and reusable without restriction, and that Crossref-generated data and the Open Funder Registry/Retraction Watch database are CC0. It expressly distinguishes abstracts, whose copyright remains with publishers or authors under their original licences. Crossref's REST API exposes deposited metadata and licensing information, but the API's availability does not change the rights in individual abstracts.

**Engineering controls:** retain DOI, source, retrieval date, record version/response provenance and field-level origin. Prefer factual bibliographic fields and Crossref-generated fields. Do not include abstract text unless its own licence is recorded and permits the intended commercial-capable model training and checkpoint distribution. Keep any third-party enriched fields separately attributable.

Primary sources:
- https://www.crossref.org/documentation/retrieve-metadata/
- https://www.crossref.org/documentation/retrieve-metadata/rest-api/

## 230. OpenAIRE Graph — aggregated scholarly research metadata

**Disposition: CONDITIONAL — CC BY 4.0 graph records with attribution and provenance controls.**

OpenAIRE documents the Graph as reusable under CC BY because some inputs carry that licence; it also identifies source-specific CC0 subsets, including records sourced from OpenCitations. The graph aggregates metadata from many repositories, publishers and registries, so its general CC BY grant must not be treated as a licence for linked full-text publications or deposited files. The Graph's documentation recommends citing the exact release DOI/version and recording processing.

**Engineering controls:** record release DOI, version/date, source-level provenance, CC BY 4.0 attribution and changes. Preserve source-level licence fields where available. Do not ingest linked publication or dataset payloads under the graph's metadata licence. Prefer direct-source CC0 records only where the originating source and field scope can be verified.

Primary sources:
- https://graph.openaire.eu/docs/license/
- https://graph.openaire.eu/faq
- https://graph.openaire.eu/docs/bulk-access/

## 231. OpenCitations — bibliographic and citation datasets

**Disposition: CONDITIONAL — dataset metadata/citation records under CC0.**

OpenCitations states that data in its datasets are released under the CC0 public-domain dedication and may be reused commercially. It separately licenses the text of its website under CC BY 4.0 and its software under the ISC licence. The CC0 statement applies to OpenCitations datasets, not to the underlying full-text works identified by citations.

**Engineering controls:** use the dataset release and its exact schema/version; retain source and retrieval provenance; do not treat cited works, abstracts or linked documents as covered by OpenCitations' CC0 dedication.

Primary sources:
- https://opencitations.net/
- https://opencitations.netlify.app/faqs

## 232. DataCite — DOI and deposited research-object metadata

**Disposition: CONDITIONAL — DataCite Data File metadata under CC0.**

DataCite's Data File Use Policy says it has waived copyright and related or neighbouring rights in its Data File, which includes DOIs and deposited metadata in its database. The waiver enables reuse of that metadata but does not relicense the research objects described by those records. A DOI record can point to a file with a separate licence, access status, embargo or rightsholder.

**Engineering controls:** limit any candidate to the DataCite metadata fields covered by the Data File policy; preserve DOI, schema, release/retrieval date and provenance. Resolve the licence of every linked object independently before considering its contents.

Primary source:
- https://support.datacite.org/docs/datacite-data-file-use-policy

## 233. ORCID Public Data File — researcher-contributed public profile data

**Disposition: HOLD for language-model training; metadata research only after privacy review.**

ORCID releases its Public Data File under CC0 1.0 and states that it does not impose conditions on use of the file. However, ORCID explicitly says it can waive only rights it owns: the waiver does not cover linked resources such as journal articles, and underlying data elements remain subject to the privacy and publicity rights of the people represented. ORCID publishes community norms encouraging fair, lawful and respectful use.

**Engineering controls:** do not treat CC0 as eliminating privacy/person-related risks. Exclude personal contact details and avoid training on individual profile data. Any future use for internal scholarly-entity resolution requires a separate documented privacy, minimisation and purpose review. Linked publications remain independently licensed.

Primary sources:
- https://info.orcid.org/public-data-file-use-policy/
- https://info.orcid.org/what-is-orcid/services/annual-data-files/

## 234. Research Organization Registry (ROR) — organisation identifiers and metadata

**Disposition: CONDITIONAL — registry data under CC0; exclude marks and logos.**

ROR states that all ROR IDs and registry metadata are available under CC0 1.0 without restrictions, through its API and public data dump. Its terms distinguish registry data from website content and logo files: website content is CC BY 4.0 and logos are CC BY-ND 4.0. The registry is useful for normalising institutional names and affiliations, rather than as substantive language-model training text.

**Engineering controls:** if used, retain the ROR release/version and schema; restrict the candidate to registry IDs and metadata; exclude logos and branding assets. Treat linked research works and external identifiers' targets under their own terms.

Primary sources:
- https://ror.org/about
- https://ror.org/about/terms/
- https://ror.readme.io/docs/data-dump

## 235. Zenodo — deposited research objects and record metadata

**Disposition: HOLD by default; item-level file licence required.**

Zenodo is a repository, not a corpus-wide content licence. Its policies state that deposit does not transfer ownership to CERN, that depositors must have appropriate rights, and that reuse of data objects is subject to the licence under which each object was deposited. Public files require a specified licence; records can also contain closed or embargoed files. A repository record, open download button or API response is not proof that every file is commercially reusable or suitable for model training.

**Engineering controls:** assess each exact record and each file independently. Capture DOI/version, creator, access state, file checksum, explicit SPDX/standard licence or custom licence text, rights-holder/provenance evidence and any third-party notices. Exclude records with missing, ambiguous, non-commercial, no-derivatives or incompatible terms. Do not assume Zenodo's default CC BY selection was chosen for every record.

Primary sources:
- https://about.zenodo.org/policies/
- https://help.zenodo.org/docs/deposit/describe-records/licenses/
- https://help.zenodo.org/docs/deposit/about-records/

## 236. NCBI Bookshelf — biomedical books and reports

**Disposition: CONDITIONAL — exact item-level public-domain or compatible licence only.**

NCBI states that Bookshelf does not own deposited content and that copyright remains with the relevant rightsholder. U.S. government-authored books are public domain, but other works may carry distinct copyright/licence notices. The Bookshelf copyright notice directs users to the rights statement on each document; it also describes content authored and published by NCBI or another U.S. government institution as public domain with attribution. A book's presence in Bookshelf does not grant a collection-wide training licence.

**Engineering controls:** inspect and preserve the copyright/permission statement for each exact book and associated file. Include only items with clear public-domain status or an explicit licence compatible with commercial-capable training and checkpoint distribution. Separately review figures, tables, supplements and third-party content; do not infer rights from free online access.

Primary sources:
- https://www.ncbi.nlm.nih.gov/books/NBK45610/
- https://ncbi.nlm.nih.gov/sites/books/about/copyright/


## 237. NLM LitArch Open Access subset — licence, metadata and ingestion-boundary audit (2027-01-01)

**Disposition: CONDITIONAL — only individually verified files whose exact licence permits the intended commercial-capable training and downstream checkpoint use.** Inclusion in the LitArch Open Access (OA) subset is not itself blanket commercial-training clearance. NLM says the subset includes public-domain works, Creative Commons or similar licences, and works whose authors/publishers explicitly agreed to subset terms; it explicitly says licence terms differ by work and must be read from the licence text accompanying each downloadable file. NLM's file-submission guidance also recognises that OA licences can restrict derivatives or limit reuse to non-commercial purposes. Therefore, NC, ND, custom, ambiguous or missing terms cannot be accepted merely because a title appears in the OA file list.

### Rights and scope controls

- The general Bookshelf collection is not the OA subset. NLM says most Bookshelf content remains under traditional copyright and that the NLM LitArch FTP service is the only permitted automated retrieval route for the OA subset; systematic automated retrieval from other Bookshelf endpoints is prohibited.
- The OA file list is available as TXT and CSV. NLM documents fields for archive path, title, publisher, publication date, Bookshelf accession ID and last-updated timestamp. These are discovery/version fields, not a substitute for each file's licence statement.
- Each downloadable title is packaged as a .tar.gz archive; source files can include .nxml encoded in the NLM/BITS DTD, PDF and image/graphics files. NLM states the FTP service is normally updated daily. This is a live catalogue cadence, not a guarantee that a particular title's content or licence is unchanged.
- NLM's file-submission specification requires an applicable licence to be explicitly recorded in the source XML and says the licence should also be present in the PDF. For standard licences, an unambiguous URI is expected. Preserve and cross-check the XML and PDF notices; treat conflicts, missing declarations or mismatched versions as HOLD.
- The FTP subset is the approved automated access path described by NLM, but that does not waive each file's licence. Do not use Bookshelf page crawling, other endpoints, or the general archive as an alternative bulk route.

### Proposed metadata and content controls

If a future acquisition is explicitly approved, first capture only the official TXT/CSV inventory as a candidate register, then assess a title before fetching its archive. For each accepted title, retain Bookshelf ID, title, publisher, publication date, file-list last-updated timestamp, exact archive path, archive checksum, source XML/PDF checksums, XML DTD/schema version, authors/editors, rights holder, verbatim licence statement and URI, licence version, attribution requirements, and a record of excluded components. Parse BITS/NXML structurally; preserve chapters, sections, tables, equations, footnotes, references and embedded media relationships rather than flattening the source. Exclude images and other third-party components unless their rights are independently established.

The subject matter is biomedical and clinical. A future content-quality review must distinguish explanatory/reference text from time-sensitive clinical recommendations, preserve publication/update dates, flag superseded guidance and screen for personal or sensitive information. NLM's archive-selection process includes scientific and technical quality review, but that does not replace project-level content validation, privacy screening or source-specific rights review. UK territorial treatment of U.S. government public-domain works remains a separate legal question; do not infer a UK-wide conclusion from U.S. public-domain status.

### Primary official references

- NLM LitArch Open Access subset: https://www.ncbi.nlm.nih.gov/books/about/openaccess/
- NLM LitArch FTP service and inventory fields: https://www.ncbi.nlm.nih.gov/sites/books/about/ftp/
- NLM file-submission specifications, including licence tagging and XML requirements: https://www.ncbi.nlm.nih.gov/books/about/filespec/
- NLM Bookshelf copyright notice: https://www.ncbi.nlm.nih.gov/sites/books/about/copyright/
- NLM information for authors and publishers, including the OA-subset participation route: https://www.ncbi.nlm.nih.gov/books/about/publishers/

This is a desk audit only. No FTP listing, archive, book, XML, PDF, image or other dataset payload was fetched. No source was approved, acquired, sampled, processed or assigned to a split; no permission, registration, licence acceptance or agreement was sought.

---

## Batch outcome and restrictions

- This is a source-screening document only. No source in this audit is approved for acquisition or training.
- No metadata, records, abstracts, articles, books, files or API responses were downloaded, copied, sampled or processed.
- No source was assigned to train, train-validation, dev or final-held-out manifests.
- No permission request, licence acceptance, registration, contract or payment occurred.
- No model, tokenizer, application, training configuration, evaluation material or infrastructure was changed.
- These metadata sources may improve entity resolution, citation provenance and dataset documentation, but they are not a substitute for substantive, rights-cleared training text.
