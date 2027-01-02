# UK devolved executive publications and open-data rights audit — 2027-01-01

**Preliminary disposition: CONDITIONAL — high-priority UK public-sector policy and explanatory-text candidates, but only for exact government-owned items covered by the relevant OGL notice. Scottish Government, Welsh Government, Northern Ireland Office and Northern Ireland Executive bodies must remain distinct source authorities. No source is approved for acquisition or training.**

## Scope and authority boundaries

This audit covers:
- Scottish Government publications and explanatory text;
- Welsh Government publications and explanatory text;
- Northern Ireland Office (NIO) publications as a UK Government department;
- Northern Ireland Executive departmental/Executive Office material where an exact Crown/OGL notice is published;
- OpenDataNI and Data about Scotland catalogue/dataset licensing.

These are separate administrations and licensing surfaces. The Northern Ireland Office is not the Northern Ireland Executive. Likewise, devolved executive publications are distinct from the devolved legislatures already covered elsewhere in the project. Do not infer that a licensing notice on one administration's website applies to another body, arm's-length organisation, public corporation, university, contractor or linked service.

## Rights findings

### Scottish Government

The Scottish Government's current Guide to Information says that information it produces is subject to Crown copyright, administered by the Queen's Printer for Scotland, and that material listed in its publication scheme is Crown copyright unless otherwise stated. It permits free reuse of Crown copyright information under the Open Government Licence, provided it is reproduced accurately and not used misleadingly, with source and copyright status acknowledged. The site's footer states that content is under OGL v3.0 except graphic assets and where otherwise stated.

The publication scheme links a broad set of policy, research, statistics, reports and guidance categories. This provides useful discovery coverage, but the scheme is a guide to information classes, not a verified full-text corpus inventory. Graphic assets and separately licensed material remain excluded.

**Disposition:** CONDITIONAL for exact Scottish Government-produced Crown text under OGL, subject to item-level exceptions and attribution. Do not apply the Crown/OGL assumption to third-party or partner works.

### Welsh Government

The Welsh Government publication scheme states that all content is available under OGL v3.0 except where otherwise stated. It organises routinely published material into classes covering policy, decision-making, procedures, registers, services, publications and media releases. The scheme excludes information protected from disclosure, draft material and information no longer readily available.

The Welsh Government's separate Hwb education platform has a materially different rights surface: its copyright statement says the site includes Welsh Government-owned/controlled content, third-party content licensed to the government and stakeholder-submitted content. Individual articles, reports and other elements may carry additional notices or restrictions. Do not extend the general gov.wales OGL statement to Hwb or third-party educational resources.

**Disposition:** CONDITIONAL for exact gov.wales content under its stated OGL v3.0 default, subject to item-level exceptions. Hwb and other mixed-rights platforms require separate item-level review.

### Northern Ireland Office

The NIO publication scheme states that most documents are produced by government officials and protected by Crown copyright. It permits reuse of Crown copyright material under OGL except Royal Arms and departmental/agency logos, requires acknowledgement of Crown copyright and the source document title, and says third-party-originated material remains protected by its original rights holder.

The NIO scheme describes information classes and a publication search; it is not a full item inventory. Its permission applies to NIO Crown material, not automatically to the Northern Ireland Executive or its departments.

**Disposition:** CONDITIONAL for exact NIO-produced Crown material under its OGL statement, with required source-title attribution and third-party exclusions.

### Northern Ireland Executive departments and open data

The Executive Office's publication scheme states that its site material is Crown copyright unless otherwise indicated and permits OGL reuse excluding logos. It separately warns that information not subject to Crown copyright remains protected by the originating person or organisation and requires their permission before reproduction. The Department for Communities' copyright page gives a detailed OGL statement and expressly excludes personal data, unpublished/restricted information, logos/crests/Royal Arms and third-party rights the provider cannot license, among other rights.

These notices demonstrate that individual Northern Ireland Executive departments may publish their own copyright statements and exclusions. They do not establish a single universal blanket licence for every NI department, agency, service or hosted file. Review each department's copyright page and each document's notice before treating it as an eligible source.

OpenDataNI's official guidance says all data published on the OpenDataNI portal falls under OGL and describes commercial reuse with attribution. This applies to portal data, not automatically to narrative reports, linked documents, imagery or external provider material. Dataset pages and data dictionaries must be checked for provenance, privacy and source-specific exceptions.

**Disposition:** CONDITIONAL for exact Executive Office/departmental material with a verified Crown/OGL notice. OpenDataNI datasets are a separate structured-data class; do not mix them into the narrative corpus by default.

## Candidate taxonomy

| Material | Preliminary disposition | Boundary |
|---|---|---|
| Scottish Government-authored policy, guidance and research text | **CONDITIONAL** | Exact Crown/OGL scope; reproduce accurately, acknowledge source and copyright, exclude graphic assets and third-party works. |
| Welsh Government-authored gov.wales text and publications | **CONDITIONAL** | OGL v3.0 default except where stated; exclude protected, draft, withdrawn/unavailable and third-party material. |
| Hwb education platform content | **HOLD pending item-level review** | Mixed government, third-party-licensed and stakeholder-submitted content; separate copyright notices apply. |
| Northern Ireland Office publications | **CONDITIONAL** | NIO Crown material under its OGL statement; include source-title attribution and exclude third-party material, Royal Arms and logos. |
| Northern Ireland Executive Office / departmental material | **CONDITIONAL by department and item** | Verify each department's copyright page and the individual document notice; exclude personal data, third-party content, logos and restricted material. |
| OpenDataNI datasets | **Separate structured-data class** | Portal data OGL with attribution; verify each dataset's provenance, data protection and any exceptions. |
| Data about Scotland datasets | **Separate structured-data class** | Most datasets use OGL, but some use different licences; check the dataset page's actual licence. |
| Third-party research, university/contractor publications, stakeholder submissions and linked content | **HOLD / EXCLUDE unless independently cleared** | Government hosting or funding does not itself transfer copyright or confer an OGL grant. |
| Graphic assets, photographs, logos, crests, Royal Arms, trademarks and other protected media | **EXCLUDE unless separately cleared** | The administrations' copyright pages expressly reserve or exclude these assets. |
| Personal data, unpublished/restricted information, drafts and confidential material | **EXCLUDE / HOLD** | Licence labels do not override privacy, confidentiality or disclosure restrictions. |

## Discovery, formats and corpus readiness

- Scottish Government and Welsh Government publication schemes expose broad topic/class structures, including research, statistics, policy, reports and guidance. These are discovery routes, not complete machine-readable full-text corpus manifests.
- The NIO publication scheme describes categories and links to a publication search. The Executive Office also links a publication search. Neither reviewed scheme establishes a complete bulk narrative export.
- The reviewed pages do not establish a complete English-only snapshot, full-text item count, stable bulk text endpoint or token count for any of the administrations.
- Scottish and Welsh government publications may contain both English and Welsh text. Preserve original language, parallel-language relationships and edition/version metadata; do not silently treat translated versions as independent original works.
- Preserve issuing administration, department, authoring body, document title, official identifier, publication/revision date, exact licence version, attribution text, third-party credits, source URL, format and linked HTML/PDF rendition lineage.
- Keep Scottish Government, Welsh Government, NIO and each NI Executive department as separate provenance namespaces. Do not combine authorities or licence regimes into one generic “UK government” label.
- Data portals are distinct from narrative publication collections. Dataset-level OGL metadata does not license every linked PDF, image, external source or personal-data field.

## Project decision and controls

1. Retain exact Scottish Government, Welsh Government, NIO and verified Northern Ireland Executive Crown/OGL text as **CONDITIONAL** source families, not approved corpora.
2. Keep Hwb and other mixed-rights platforms on HOLD until individual content rights and contributor provenance are established.
3. Keep OpenDataNI and Data about Scotland structured datasets outside the prose corpus; any later data use requires dataset-level licence, provenance and privacy/disclosure review.
4. Exclude third-party, contractor, university and stakeholder material unless its own licence permits the intended use.
5. Preserve exact OGL version, source authority, attribution, original language, translation relationships and rendition/version lineage.
6. OGL's general reuse grant does not settle every question concerning the project's precise LLM training, model-weight and downstream distribution workflow. Qualified legal review remains required before acquisition or inclusion.

No account, API, catalogue export, dataset/report/PDF/HTML download, sample, contact, permission request, licence acceptance, acquisition, processing, approval or split assignment was performed. No model, tokenizer, application, training, evaluation or infrastructure change occurred.

## Official evidence

- Scottish Government Guide to Information — Copyright (updated 22 July 2026): https://www.gov.scot/publications/guide-to-information/pages/copyright/
- Scottish Government Crown Copyright: https://www.gov.scot/crown-copyright/
- Welsh Government Publication Scheme: https://www.gov.wales/welsh-government-publication-scheme
- Welsh Government Hwb Copyright Statement: https://hwb.gov.wales/help-and-support/trust-centre/data-protection/copyright-statement/
- Northern Ireland Office Publication Scheme: https://www.gov.uk/government/organisations/northern-ireland-office/about/publication-scheme
- Northern Ireland Executive Office Publication Scheme: https://www.executiveoffice-ni.gov.uk/articles/executive-office-publication-scheme
- Department for Communities (NI) Crown Copyright: https://www.communities-ni.gov.uk/articles/crown-copyright-communities
- nidirect Open Data / OpenDataNI: https://www.nidirect.gov.uk/articles/open-data
- Data about Scotland — Understanding Data Licences (updated 25 August 2026): https://data.gov.scot/help/using-datasets/understanding-data-licences

Research performed from public official copyright, publication-scheme and data-licensing pages only. No content or data was downloaded or copied.
