# Dataset discovery addendum — UK legislation, judicial publications and archival reuse (2026-12-31)

**Scope:** Research-only assessment of official UK legal and archival text. No legislation, judgments, archival records or datasets were downloaded, processed, approved or assigned to splits.

## 34. UK legislation and judicial publications

| Source | Coverage / provenance | Rights evidence and limitations | Disposition |
|---|---|---|---|
| [legislation.gov.uk](https://www.legislation.gov.uk/) | Official UK legislation service containing primary and secondary legislation, explanatory notes and related legislative material. Structured versions and data documentation support stable identifiers and version-aware retrieval. | The service's official reuse documentation states that all content on legislation.gov.uk and its GitHub page is under OGL v3.0, allowing commercial and non-commercial reuse with attribution. The legal text may incorporate material with separate rights or contain content whose status is specifically indicated; the precise document/version and associated annotations should be recorded. Legislation is amended over time, so a current consolidated text and an as-made historical version are not interchangeable. | **CONDITIONAL / strong formal-English candidate.** The explicit OGL statement is unusually clear for a large UK primary-source corpus. Preserve legislation type, jurisdiction, identifier, date, version/as-at date, extent, commencement and amendment metadata. Avoid treating amendments and consolidated versions as independent documents; model temporal validity and deduplicate repeated provisions. Explanatory notes and annotations should retain their own provenance. |
| [Courts and Tribunals Judiciary](https://www.judiciary.uk/) | Official judiciary website with judgments, practice directions, guidance, speeches and explanatory publications. Content is useful for formal legal and institutional English, but not representative of general conversation. | The Judiciary's copyright page states that website material is Crown copyright and licensed under OGL unless otherwise indicated, excluding the Royal Arms and departmental/agency logos. It requires attribution as Crown copyright and the title of the source document. Judgments may contain personal data, protected identities, third-party quotations, exhibits or other material needing separate review. The site disclaimer also makes clear that guidance can contain errors or omissions. | **CONDITIONAL, document-level.** Prioritise clearly OGL-covered written judgments and official guidance, but screen for protected personal information, reporting restrictions, third-party content and sensitive case details. Preserve court, case citation, decision date, neutral citation, document type, version and corrections. Apply age-appropriate filtering and avoid over-weighting legal material. |
| [The National Archives — website publications](https://www.nationalarchives.gov.uk/) | Official archival institution publications and guidance about records management, public records, history, licensing and government information. | The National Archives states that Crown copyright information on its website is reusable under OGL unless otherwise indicated, but excludes third-party material and logos. | **CONDITIONAL for explicitly Crown/OGL website text.** Keep this separate from the records held in its archival catalogue, which have more complex rights. |
| [The National Archives — archival records and Discovery catalogue](https://discovery.nationalarchives.gov.uk/) | Historic public and non-public records, including government and private collections. Potentially valuable historical language but highly heterogeneous by date, creator and record series. | The National Archives explicitly warns that most records it holds are still protected by copyright, that many are not Crown copyright, and that the user must identify rights holders and obtain permission where required. Crown copyright textual records can be transcribed and reused under OGL, but third-party works are not authorised by the Archives. Unpublished public records may still require permission for commercial or online reuse unless an exception applies. | **HOLD for bulk archival content.** Catalogue presence or public-record status does not itself clear copyright. Consider only specifically identified Crown copyright text that the Archives confirms is OGL-reusable, or material independently verified as public domain/appropriately licensed. Exclude third-party and unidentified-rights records. Record series, document reference, creator, date, rights determination and transcription source. |

## 35. Rights and corpus-design implications

- legislation.gov.uk is a strong formal-English candidate because its official documentation explicitly applies OGL v3.0 to its content. The primary risk is not a vague platform-wide licence but version management, amendment duplication, legal annotations and temporal meaning.
- Judiciary publications are also potentially reusable under OGL unless marked otherwise. Court materials require careful privacy, reporting-restriction and third-party-content screening; OGL does not remove those obligations.
- The National Archives' own website publications should not be conflated with the archival documents it holds. Its guidance says most held records remain protected and many are not Crown copyright.
- Legal text can add precision, definitions and structured reasoning, but it is a specialist register. Keep it a measured subdomain rather than allowing statutes and judgments to dominate general-English training.
- Version-aware corpus construction should treat an amended statute as a temporal sequence, not as many unrelated independent documents. Preserve as-made and revised versions as linked records and deduplicate identical provisions.
- No size or token target is asserted. Any estimate requires a rights-cleared bounded sample and the project's actual tokenizer.

## Primary evidence reviewed

- legislation.gov.uk, [Licensing and copyright: re-using data](https://legislation.github.io/data-documentation/reuse-licence.html).
- Courts and Tribunals Judiciary, [Copyright](https://www.judiciary.uk/copyright/).
- The National Archives, [Use of The National Archives' Materials](https://www.nationalarchives.gov.uk/terms-and-conditions/copyright/use-of-the-national-archives-materials/) and [Copyright and reuse guidance for government publications](https://www.nationalarchives.gov.uk/information-management/producing-official-publications/publishing-guidance/copyright-publishing/).
- The National Archives, [Open Government Licence v3.0](https://www.nationalarchives.gov.uk/doc/open-government-licence/version/3/).

**No source in this addendum is approved.** legislation.gov.uk and Judiciary publications are conditional OGL candidates subject to document/version and content review; The National Archives website is conditional for its own OGL text; bulk archival records remain on hold pending record-level rights evidence. No files were downloaded or processed.


## The National Archives Discovery catalogue and API — 2027-01-01 follow-up

This follow-up separates Discovery catalogue descriptions, API responses, downloadable digital records and the archival records themselves. They are not interchangeable rights or content classes.

### Catalogue scope and provenance

The National Archives describes Discovery as holding more than 37 million descriptions, including records from The National Archives and more than 2,500 other archives and institutions in the UK and internationally. Discovery's descriptions are provided by, or derived from, the catalogues of those contributing repositories. The service searches record titles and descriptions; it does not search the full text inside digitised records. This makes Discovery a catalogue-metadata source, not a substitute full-text historical corpus. The multi-contributor provenance also means the platform's Crown-copyright status cannot be assumed for every description.

The National Archives' general copyright page says Crown-copyright website material is normally reusable under OGL unless otherwise indicated, but excludes third-party material and Discovery images. The terms for the Manage Your Collections contribution tool say contributing institutions retain copyright in submitted descriptions and agree to make those descriptions available under OGL. That is useful evidence for descriptions submitted under that specific contribution arrangement, but it does not establish that every legacy or externally supplied catalogue record was submitted on those terms. A source-level rights decision therefore requires provenance and licence evidence for each catalogue record or clearly defined collection.

### API terms and operational constraint

The Discovery API page describes the API as a beta service returning XML or JSON and says users must contact The National Archives to request access, including the IP address from which requests will be sent. The same page states that users are deemed to accept its terms by making a request, and explicitly says not to cache or store content returned by the API. It also asks users not to make unreasonable call volumes and gives an API-specific guideline of no more than 3,000 calls per day at no more than one request per second.

The separate, broader website/catalogue data policy currently gives a general automated-use ceiling of 3,000 requests in any five-minute period, requires a clearly identifying User-Agent and compliance with robots.txt, and recommends a conservative crawl rate where no crawl-delay is specified. It says users seeking an entire catalogue or large series should contact The National Archives. These published rate statements have different scopes: the API page is the specific API guidance, while the website policy covers broader automated website/catalogue use. They must not be merged into a single permissive limit. The specific API no-cache/no-store term is the decisive barrier for a persistent training corpus: API responses cannot be retained as training data under the published API terms as inspected.

No API access request, email, IP address disclosure or API call was made in this research. Do not attempt API acquisition or storage unless The National Archives publishes revised terms or provides written terms expressly permitting the intended retention and computational use. A permission request is not authorised by this project scope.

### CSV exports and digitised record files

The National Archives' FOI response in March 2025 says Discovery users can export up to 10,000 search results as CSV. Its current search-help page describes a spreadsheet/webpage export for result sets under 1,000. The pages describe different export contexts/limits, and the reviewed public evidence does not reconcile them into one current operational allowance. Do not plan a large export or infer bulk-download permission from the older FOI answer. Any future bounded catalogue export would need its current UI/API route, applicable terms, item-level rights and retention permission confirmed before use.

Catalogue descriptions must remain distinct from digitised archival records. The National Archives' copyright guidance says copies of records downloaded through Discovery are limited to non-commercial private study/research or education purposes, and its fees page says bulk downloads and web crawlers are not permitted for those digital-copy downloads. Its copyright guidance also warns that unpublished works may require copyright-owner permission for commercial or online reuse even where the record is public. Public-record status, catalogue visibility, free download availability or OGL on a catalogue description does not clear the underlying document image or transcription.

### Decision

| Component | Disposition | Reason |
|---|---|---|
| Discovery API response content | **EXCLUDE under currently published API terms** | Explicit no-cache/no-store condition conflicts with retaining a corpus for training. Reconsider only after revised or written terms expressly permit retention and the intended computational use. |
| Discovery catalogue descriptions as a general corpus | **HOLD** | Multi-institution provenance; platform-wide OGL does not prove every record is Crown copyright or licensed under OGL. No reconciled bulk-export terms/route established. |
| Individually evidenced Crown/OGL catalogue descriptions | **CONDITIONAL** | Potentially reusable if record/collection provenance, exact licence and retention route are verified; do not rely on a generic Discovery label. |
| Descriptions contributed through the documented Manage Your Collections OGL arrangement | **CONDITIONAL** | Contribution terms say submitters retain copyright and agree to OGL; still need evidence that the specific record was supplied under this route and review personal/third-party content. |
| Digitised archival documents, images and transcriptions | **HOLD / EXCLUDE from commercial training absent separate rights** | Download terms restrict copies to non-commercial private study/research or education; underlying copyright may belong to third parties even for public records. Discovery images have separate restrictions. |

### Pre-acquisition controls if the source is reconsidered

1. Separate catalogue metadata from record images, transcriptions and document text; never use the latter based solely on catalogue access.
2. Preserve repository/contributor provenance, catalogue reference, creator, dates, description fields, source URL, retrieval date, record-level licence and rights statement.
3. Establish the exact current export route and retention terms. The API's present no-cache/no-store rule is incompatible with corpus persistence.
4. Exclude third-party descriptions and any content with unclear rights; screen descriptions for personal data, sensitive information and defamatory material.
5. Preserve hierarchy, links between creators/series/items, date ranges, archival references and uncertainty markers; descriptions may be semi-structured and may contain transcribed extracts from protected works.
6. Do not infer that 37 million catalogue descriptions are 37 million independent or fully populated text examples. Measure usable text only after an authorised, rights-cleared acquisition.

**Research boundary:** No Discovery API call, catalogue export, archival record, image or digital document was downloaded, copied, sampled or processed. No access request, email, licence acceptance, registration or permission request was made. No source was approved or assigned to a manifest. No model, tokenizer, training, evaluation, application or infrastructure change.

### Official evidence

- The National Archives, [Discovery API terms](https://www.nationalarchives.gov.uk/terms-and-conditions/discovery-for-developers-about-the-application-programming-interface-api/).
- The National Archives, [Policy on use of website and catalogue data](https://www.nationalarchives.gov.uk/terms-and-conditions/policy-on-use-of-website-and-catalogue-data/).
- The National Archives, [Copyright and reuse](https://www.nationalarchives.gov.uk/terms-and-conditions/copyright/).
- The National Archives, [Use of The National Archives' Materials](https://www.nationalarchives.gov.uk/terms-and-conditions/copyright/use-of-the-national-archives-materials/).
- The National Archives, [Manage Your Collections terms](https://cdn.nationalarchives.gov.uk/documents/manage-your-collections-terms-and-conditions.pdf).
- The National Archives, [FOI response CAS-241528: bulk data availability](https://www.nationalarchives.gov.uk/freedom-of-information/requests/cas-241528/).
- The National Archives, [Understanding Discovery search results](https://www.nationalarchives.gov.uk/help-with-your-research/discovery-help/understanding-your-search-results/).
- The National Archives, [Our fees](https://www.nationalarchives.gov.uk/terms-and-conditions/our-fees/).
