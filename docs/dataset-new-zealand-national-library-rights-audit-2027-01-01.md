# New Zealand national-library and cultural-heritage text rights audit

**Date:** 2027-01-01  
**Scope:** Preliminary source-rights screening for Phase 3 dataset discovery.  
**Sections:** 145–147  
**Status:** Research only. No source is approved for acquisition or training. This is not legal advice or a final legal determination.

## 145. DigitalNZ — aggregated collection metadata and API

**Source class:** Aggregated descriptive metadata, not a repository of the underlying collection objects.

**Official evidence reviewed**
- DigitalNZ Developer API Terms of Use, including the separate non-commercial and commercial-use metadata terms.
- DigitalNZ API v3 documentation and developer guidance.
- National Library of New Zealand's DigitalNZ API overview.

**Rights and access findings**
- DigitalNZ describes its service as an aggregator of descriptive metadata about digital items held by more than 150 organisations. It does not hold copies of the underlying collection objects; API records point to provider-hosted items.
- The API terms distinguish metadata with existing open licences from metadata made available under DigitalNZ's own non-commercial or commercial-use API terms.
- The commercial-use API terms apply only to a selection of metadata. The metadata's provider licence, exposed through the record's `rights` field, remains a condition of use. The terms require an API key and agreement to the terms before access through the commercial-use API.
- The terms grant use of qualifying metadata for websites and applications, including commercial purposes. The reviewed text does not expressly establish that using the metadata as training input for a language model, or retaining it in model weights/checkpoints, falls within that grant. Do not assume that a website/application licence is a general-purpose text-mining or model-training licence.
- The API terms do not grant rights in underlying digital objects or large thumbnails unless those objects are independently openly licensed or separately cleared. A record's title/description and its linked full text must therefore be treated as separate rights objects.
- The non-commercial API terms are not suitable for this project's commercial-training-compatible source policy. Only records actually exposed through the commercial-use route and carrying compatible provider rights could proceed to further review.

**Disposition:** **HOLD** for use as language-model training input pending written clarification that the commercial-use metadata grant covers machine-learning/LLM training, retention in model artefacts and the intended downstream use. **CONDITIONAL** as a metadata discovery lead only, with per-record provider licence, source attribution, API-term version, key conditions, caching/live-access restrictions and provenance preserved. Underlying objects and thumbnails remain independently rights-screened.

**Acquisition gate**
1. Do not request an API key or accept the API terms as part of this research-only phase.
2. Obtain a written interpretation from the rights holder covering training, model weights/checkpoints, retention and distribution before any API-derived metadata is ingested.
3. If authorised later, pin the API terms and API version; retain the exact record ID, provider, source URL, rights field, retrieval date and metadata fields used.
4. Exclude non-commercial-only, missing-rights, conflicting-rights and provider-restricted records. Do not infer rights from the aggregator's access alone.

## 146. Papers Past — general digitised newspapers, books, journals, letters and diaries

**Source class:** Digitised historical primary sources with item- and publication-specific rights, plus National Library website content.

**Official evidence reviewed**
- Papers Past Copyright Guide.
- Papers Past “Using Papers Past material” guidance.
- Papers Past Terms of Use.
- Papers Past collection overview.

**Rights and access findings**
- Papers Past states that digitised content has different copyright restrictions and that the National Library does not own the copyright in the digitised third-party content. The rights holder may be the original author, publisher, photographer or another third party.
- The relevant copyright statement is shown with the publication and/or individual item. Reuse requires checking that exact statement and obtaining permission where the item remains in copyright and no applicable licence or legal exception authorises the intended use.
- The guide says that, as a general indication for newspaper material, it may be reasonable to assume copyright has expired for items published more than 120 years ago. This is a screening heuristic, not an item-level warranty and not a substitute for checking authorship, publication history, later contributions, photographs, advertisements, inserts or other third-party elements.
- The guide describes fair-dealing exceptions such as research or private study. Those exceptions do not by themselves establish permission for commercial dataset reproduction or commercial LLM training.
- Content on the Papers Past website other than digitised collection content is Crown copyright managed by the National Library. The website asks for acknowledgement and says permission must be sought before copying images, programs and similar materials.
- The Library highlights that historical content can contain language or descriptions now regarded as inappropriate. It also calls for cultural and ethical care when reusing Māori material, even where copyright has expired.
- OCR/transcripts are not automatically a separately cleared corpus: the underlying source work, any later contributions and the provenance/quality of the transcript still need review.

**Disposition:** **HOLD** for bulk digitised content as a whole. **CONDITIONAL** only for individually verified public-domain or explicitly compatible licensed items, after jurisdiction-specific copyright review, third-party element checks, cultural/ethical review and OCR quality assessment. The general website text and assets require their own terms review.

**Acquisition gate**
1. No bulk scraping or harvesting based solely on public searchability, printable transcripts or the 120-year heuristic.
2. Preserve publication-level and item-level rights statements, bibliographic identifiers, source URLs, author/creator and publication dates.
3. Review photographs, illustrations, advertisements, inserted material, letters, diaries and other third-party contributions separately.
4. For Māori material, conduct cultural and ethical review independently of copyright status; exclude material where appropriate consultation or context is absent.
5. Keep OCR corrections, volunteer edits and source transcripts traceable; measure OCR quality before any later dataset proposal.

## 147. Papers Past historical newspaper open-data pilot

**Source class:** A specifically described open-data subset of historical newspaper content; not equivalent to the full Papers Past corpus.

**Official evidence reviewed**
- National Library of New Zealand / Department of Internal Affairs, “Copyright and re-use — Papers Past newspaper open data”.

**Rights and access findings**
- The open-data pilot page states that the dataset's copyright status is “Out of copyright (New Zealand)” and that, to the Department's best knowledge, copyright in the original newspaper material included in that historic dataset has expired under New Zealand law.
- It states that the material may be copied and otherwise reused in New Zealand without copyright-related restrictions, while warning users to check for third-party intellectual-property rights in supplied material.
- The page supplies recommended attribution to Papers Past and the National Library of New Zealand, including a separate attribution form for adapted or collected material.
- This is a materially clearer statement than the general Papers Past collection guidance, but it applies only to the named open-data pilot and its included historic newspaper material. It does not extend automatically to all Papers Past newspapers, books, magazines, journals, letters, diaries, later OCR corrections or other collection records.
- The statement is framed by reference to New Zealand copyright status and reuse in New Zealand. It does not alone establish the work's status in every jurisdiction relevant to acquisition, training, hosting or distribution.
- Third-party rights, non-copyright rights and cultural/ethical considerations remain separate. The National Library's broader guidance specifically flags Māori material for cultural and ethical care even when copyright has expired.

**Disposition:** **CONDITIONAL — highest-priority candidate within this batch**, limited strictly to the exact open-data pilot release and its documented contents. Before any acquisition, verify the official dataset's current release identity, inventory, provenance and exact included items; obtain a jurisdiction-specific rights review for the intended training and artefact uses; preserve the required attribution; and screen third-party and culturally sensitive material. Do not generalise the pilot's statement to the wider Papers Past service.

**Acquisition gate**
1. No download or processing in this research phase.
2. Later review must pin the exact official pilot release/version, file inventory, checksums, metadata and any exclusions.
3. Confirm that the precise items used are within the pilot's stated out-of-copyright scope; quarantine ambiguous, later-added or third-party material.
4. Record the National Library attribution in the dataset manifest and retain item-level identifiers and source provenance.
5. Apply OCR-quality, privacy, sensitive-content and cultural/ethical screening before proposing any training split.

## Cross-cutting decision and next steps

- DigitalNZ is useful for discovery, but its commercial metadata terms do not clearly answer the project's central LLM-training/model-artefact question. Keep it on **HOLD** pending written clarification; never treat its links as rights clearance for the linked objects.
- The general Papers Past service is rights-mixed. Public availability, OCR availability, historical age and research exceptions do not clear the entire collection for commercial training.
- The specifically named Papers Past historical newspaper open-data pilot is the strongest candidate in this batch, but remains **CONDITIONAL**, limited to its exact release and subject to territorial, third-party and cultural review.
- No source is approved, acquired, processed or assigned to train, validation, development or final held-out splits.
- No dataset/API content was downloaded. No API key was requested, no terms were accepted, no permission request or contract was made, and no fee was paid.
- No model, tokenizer, application code, training configuration, evaluation material or infrastructure changed. No local tests were run.

**Research limitation:** This is a desk review of the official pages listed above. The actual pilot files, full item inventory, current API contract/version and any item-level rights notices have not been independently inspected. Re-check all live terms and release evidence before any later acquisition decision.
