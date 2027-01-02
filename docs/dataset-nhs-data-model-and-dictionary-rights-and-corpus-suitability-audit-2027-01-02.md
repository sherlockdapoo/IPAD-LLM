# NHS Data Model and Dictionary — rights and corpus-suitability audit

**Audit date:** 2027-01-02  
**Source number:** 447  
**Scope:** Public NHS England documentation describing the NHS Data Model and Dictionary, its terms and conditions, and the Terminology Server content-licensing agreement. This is a rights-and-suitability audit only. No dictionary records, terminology-server content, or licensed clinical terminology systems were accessed.

## Executive disposition

**HIGH-PRIORITY CONDITIONAL discovery candidate for structured English healthcare data, information-management and NHS operational terminology; HOLD all acquisition and training pending legal review and explicit permission for any transformations of Information Standards. Do not access the Terminology Server or accept its agreement as part of this research phase.**

The NHS Data Model and Dictionary is described by NHS England as an authoritative reference for approved Information Standards and Data Collections used in healthcare activities in England. It provides unambiguous definitions and associated guidance, and models healthcare information using Data Sets, Data Elements, Attributes, Classes, NHS Business Definitions and Supporting Information. The NHS service page says the dictionary is live and maintained through a formal assurance process.

The rights position is unusually specific. The published NHS England terms say that NHS England content is generally released under the current Open Government Licence (OGL), but explicitly exclude Information Standards from OGL. NHS England permits copying and reuse of Information Standards for commercial and non-commercial purposes, but prohibits adapting, amending or decompiling them without prior consent. The separate Terminology Server agreement requires users to accept its terms every time they access the server, including non-authenticated read-only access. It lists several other terminologies under separate licences. These restrictions make this a high-value research lead, not a presently cleared training source.

## Rights and provenance evidence

1. **NHS England content and OGL.** The NHS Data Dictionary terms state that copyright and database rights in NHS England content are generally released under the current OGL, except where specified by the terms, elsewhere on the site or by the OGL itself. The NHS-specific terms take precedence in case of conflict.
2. **Information Standards are a specific exception.** The same terms explicitly state that Information Standards are not governed by the OGL. NHS England permits copying and reuse of Information Standards, in whole or in part, for commercial and non-commercial purposes, but says they must not be adapted, amended or decompiled for any purpose without prior consent. This restriction is directly relevant to any proposed transformation, normalisation, tokenisation pipeline or training use; legal review must determine what is permitted before any data is acquired or processed.
3. **Separate Terminology Server agreement.** The Terminology Server content-licensing agreement is version 2.0, published 1 February 2023. It says the agreement must be accepted to access and use the server. This applies to non-authenticated users who only need public read access as well as authenticated users. No agreement was accepted and the Terminology Server was not accessed.
4. **NHS Data Model and Dictionary licence listing.** The Terminology Server agreement lists the NHS Data Model and Dictionary under OGL in its content-licence table, while the separate NHS Data Dictionary website terms carve Information Standards out of OGL and provide their own copying/reuse-without-adaptation conditions. These provisions must be read together; do not assume the general OGL label overrides the more specific Information Standards restriction.
5. **Other terminologies have separate licences.** The agreement lists SNOMED CT UK National Release, ICD-10, OPCS-4, Human Phenotype Ontology, UCUM, FHIR and other resources under distinct licences. These are not automatically covered by the NHS Data Model and Dictionary's terms. Exclude these resources unless each separate licence is independently reviewed and approved.
6. **Third-party and branding exclusions.** NHS England terms exclude logos, visuals, image rights, trademarks, trade names and design styles belonging to NHS England, predecessor/linked bodies, partners or contributors, as well as third-party information not licensed onward, restricted logged-in content and items marked under another licence or not for release.
7. **Attribution and non-endorsement.** NHS England specifies an attribution statement for content used under its terms and prohibits suggesting endorsement or approval by NHS England. Any future approved use must preserve the exact attribution applicable to the relevant content and avoid implying NHS endorsement.
8. **Version and maintenance.** The NHS Data Model and Dictionary is maintained and released over time; its model includes current definitions and a separate index of retired items. Preserve release/version, item status, effective dates, change notices and retirement history. Do not merge retired definitions into current definitions without an explicit historical label.
9. **LLM-specific questions.** The reviewed agreements do not expressly settle whether training, tokenisation, embedding, normalisation or model-weight distribution constitutes prohibited adaptation of Information Standards. No legal conclusion is made here. Obtain legal review and any required prior consent before using Information Standards in a training pipeline.

## Corpus suitability and quality

- The dictionary is designed for consistent collection, management and exchange of NHS information and is a high-value source for structured healthcare data terminology.
- Its model distinguishes Data Sets, Data Elements, Attributes, Classes and NHS Business Definitions. Preserve these typed relationships rather than flattening all records into a plain term/definition list.
- NHS Business Definitions and Supporting Information are distinct content classes; record their exact type and applicable licence rather than assuming every component has identical rights.
- The Data Model and Dictionary is maintained through an assurance process and has live/current and retired item distinctions. Capture release date, item status, effective dates and change-notice references.
- The service page says the dictionary is the definitive reference for assured information standards supporting healthcare activities in NHS England. Its definitions are domain-specific and should not be generalised as universal clinical definitions.
- The Terminology Server hosts several independent terminology resources with separate licences, including SNOMED CT, ICD-10 and OPCS-4. Exclude these from this source boundary.
- Preserve code/identifier, display name, definition, data type, cardinality or permitted values where published, parent/child relationships, class/attribute links, data-set context, change notice, version and source URL.
- Validate duplicate or retired identifiers, changed definitions, missing relationships, schema compatibility, inconsistent release dates and references to separately licensed terminologies.

## Candidate boundary

**Potential future candidate:** NHS England-authored NHS Data Model and Dictionary content only, with each item classified as an Information Standard, Data Set, Data Element, Attribute, Class, NHS Business Definition or Supporting Information, and with exact licence and version provenance retained. No training use until legal review resolves the no-adaptation condition and any necessary prior consent.

**Exclude:** SNOMED CT, ICD-10, OPCS-4, HPO, UCUM, FHIR and all other separately licensed terminology resources; logos/visuals/branding; third-party content; restricted logged-in material; content marked under another licence or not for release; and any item with unresolved rights or provenance.

## Operational and legal gates before any future acquisition

1. Do not access the Terminology Server or accept its agreement unless the user explicitly authorises the legal acceptance and the project has reviewed the consequences.
2. Obtain legal review of the Information Standards no-adaptation restriction as it applies to corpus extraction, cleaning, normalisation, tokenisation, training and model-weight distribution.
3. If legal review concludes consent is required, do not contact NHS England or seek consent without separate explicit user authorisation.
4. Establish exact boundaries between Information Standards, NHS Business Definitions and Supporting Information, and record the applicable licence for each type.
5. Exclude separately licensed terminology resources unless each licence is reviewed independently.
6. Preserve identifiers, model relationships, data-set context, release/version, status, effective dates, change notices and attribution.
7. Build an auditable versioned snapshot only after approval; keep retired items separately labelled.
8. Obtain legal review of database rights, third-party contributions, commercial LLM training and model-weight distribution before any acquisition or training.

## Actions not taken

No dictionary record was opened or retrieved; no Terminology Server access, account registration, terms acceptance, API call, enumeration, export, download, sample retention, contact, permission request, acquisition, processing, tokenisation, source approval or split assignment occurred. Only public NHS England service, terms and licensing-agreement pages were reviewed. No training, model/tokenizer, evaluation, application or infrastructure work occurred.

## Official sources reviewed

- NHS Data Model and Dictionary Service: https://digital.nhs.uk/data-and-information/data-tools-and-services/data-services/nhs-data-model-and-dictionary-service
- NHS England Terminology Server Content Licences Agreement: https://digital.nhs.uk/services/terminology-server/content-licences-agreement
- NHS Data Dictionary Terms and Conditions: https://v3.datadictionary.nhs.uk/web_site_content/pages/website_information/terms_and_conditions.asp.html
- NHS Data Model and Dictionary — About (July 2026 archive): https://archive.datadictionary.nhs.uk/DD%20Release%20July%202026/about/about.html
- NHS Standards Directory — NHS Data Dictionary: https://standards.nhs.uk/published-standards/nhs-data-dictionary

## Research conclusion

The NHS Data Model and Dictionary is a **HIGH-PRIORITY CONDITIONAL discovery candidate** for structured healthcare information terminology, but it is not cleared for training. The NHS terms specifically permit copying/reuse of Information Standards while prohibiting adaptation, amendment or decompilation without prior consent; the Terminology Server also requires acceptance of its agreement for access. Separate terminology resources have independent licences. Do not acquire or train on this material until legal review resolves these restrictions and any required consent is separately authorised. No source is approved for acquisition or training.


## 2027-01-02 NHS Information Standard / Terminology Server licence-boundary recheck

The current NHS England Terminology Server Content Licences Agreement was reopened. It identifies itself as version 2.0, published 1 February 2023, and last edited 3 June 2025. It expressly lists the NHS Data Model and Dictionary under OGL for both authenticated and non-authenticated access. However, non-authenticated access is limited to public content and still requires the user to agree to be legally bound by the agreement every time they access the server. No access occurred and no agreement was accepted.

The current NHS Data Dictionary Terms and Conditions separately state that NHS England content is generally under OGL but explicitly exclude Information Standards from OGL. They permit copying and reuse of Information Standards, including commercially, while prohibiting adaptation, amendment or decompilation without prior consent. The terms also state that they take precedence in case of conflict. The TRUD OGL licence page independently says an open TRUD account is required to use content released under that licence.

These pages do not resolve whether every NHS Data Model and Dictionary component offered through the Terminology Server is treated as an OGL-licensed item, an Information Standard subject to the no-adaptation restriction, or a mixture whose exact release/item classification controls. Do not assume the Terminology Server's OGL table entry removes the separate Information Standards restriction, and do not assume the website restriction automatically governs every separately licensed TRUD release. The precise scope and precedence require legal clarification against the exact item/release and its applicable terms.

**Disposition unchanged:** HIGH-PRIORITY CONDITIONAL discovery lead; HOLD acquisition and training. No Terminology Server or TRUD account, access, release enumeration, content retrieval, terms acceptance, contact or permission request occurred. Do not access either service until separately authorised after legal review.
