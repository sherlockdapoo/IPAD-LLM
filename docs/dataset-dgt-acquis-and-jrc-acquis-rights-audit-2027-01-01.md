# DGT-Acquis and JRC-Acquis multilingual legal-corpus rights and quality audit — 2027-01-01

**Scope:** Research-only distinction between the European Commission's DGT-Acquis and JRC-Acquis parallel legal corpora, their separate rights statements, source scope, provenance, alignment quality and acquisition routes. No corpus package, language file, sample, API response or source document was downloaded or processed. No contact, request, licence acceptance or permission action occurred. This is a preliminary rights/provenance screen, not legal advice or final clearance.

## 1. Executive disposition

- **DGT-Acquis: CONDITIONAL, high-priority multilingual legal-text candidate.** The European Commission Joint Research Centre's current page identifies DGT-Acquis as Commission-owned parallel corpora extracted from Official Journal (OJ) material in Formex 4, covering mid-2004 through end-2011 in up to 23 languages. Its specific terms state that the Commission grants non-exclusive rights free of charge and worldwide for all kinds of use complying with Commission Decision 2011/833/EU. That Decision's general principle permits commercial and non-commercial reuse, normally without charge, and allows source acknowledgement, preservation of original meaning and non-liability conditions. The corpus terms require the re-user to identify the source documents, website address, latest-update date and Commission ownership. The Decision does not cover material the Commission cannot license because of third-party intellectual-property rights, and personal-data rules remain applicable. Therefore this is a bounded candidate, not blanket clearance for every file/component.
- **JRC-Acquis: HOLD for commercial-capable training pending written clarification from the Publications Office (OP).** The JRC page says OP manages distribution rights and agreed that the corpus can be given to research partners for non-commercial use. Its licensing section also describes the legislative corpus as public domain and refers to reuse under Decision 2011/833/EU, but then frames reproduction/translation as including further non-commercial dissemination and says commercial EuroVoc use requires prior permission. The mixed wording and separate OP control make the commercial training grant unclear. Do not infer that DGT-Acquis's explicit broad grant also applies to JRC-Acquis.
- **EuroVoc thesaurus/classes: EXCLUDE unless separately licensed.** JRC's page explicitly says the EuroVoc thesaurus must not be used or disseminated without prior written permission from OP and that a commercial licence must be sought. Do not ingest EuroVoc label descriptions or thesaurus text merely because they accompany JRC-Acquis metadata. The manually assigned domain codes/labels need their own scope review.
- **Accompanying extraction software: separate licence.** The corpus pages state that associated software is governed by the EUPL. This does not automatically govern or replace the text-data rights.

## 2. DGT-Acquis: source scope, formats and rights

The DGT-Acquis page describes a family of multilingual parallel corpora extracted from the Official Journal in Formex 4 XML, with documents from mid-2004 to end-2011 in up to 23 languages. It includes multiple OJ series, not only legislation: L (legislation), C (information and notices), and additional collections such as LM, CA and CE for listed years. Do not treat every series or document type as interchangeable legal-act text.

The corpus is distributed at four processing levels:
- da1-ox: original data, including XML and TIFF, about 81 GB zipped and 3,901,048 files;
- da1-fx: file-level Formex 4, about 9 GB and 3,537,876 files;
- da1-ft: file-level plain text, about 5 GB and 3,537,872 files;
- da1-pc: paragraph-level column files, about 3 GB and 4,900,254 segments.

The page says the corpus levels link back to source documents and segment provenance. It also says no statistics can currently be provided for the underlying data and no further information is available about how the corpus was produced. These published figures are catalogue-page values, not fresh measurements.

The DGT-Acquis-specific terms state that the data are the exclusive property of the European Commission and that it cedes non-exclusive rights free of charge and worldwide for all kinds of use complying with Commission Decision 2011/833/EU. The same terms require source-document identification, source website, latest-update date and acknowledgement that the Commission retains ownership. They assign responsibility for reuse to the re-user and disclaim guarantees about irregularities in the data.

Commission Decision 2011/833/EU states that Commission documents are generally reusable for commercial or non-commercial purposes, normally free of charge and without an individual application, subject to stated conditions. Reuse conditions may require acknowledgement of source, no distortion of the original meaning/message, and non-liability. Crucially, the Decision excludes documents where the Commission cannot authorise reuse because of third-party intellectual-property rights, and implementation must respect personal-data protections. The Decision applies to documents produced by the Commission or by entities on its behalf and published by the Commission or Publications Office; exact fit and component provenance still need verification.

Accordingly, the DGT-Acquis candidate should be restricted to source documents and components for which the Commission's stated grant applies. For each included record, preserve:
- corpus family/version and exact package/file path;
- OJ series, year, CELEX/document identifier and original source URL;
- source publication/update date and retrieval snapshot;
- language and document type, distinguishing legislation from notices and other material;
- source-to-corpus segment/document mapping and alignment lineage;
- exact third-party, personal-data, confidentiality or special-condition flags;
- attribution statement and evidence that the Commission's grant covers the record.

A future acquisition should initially evaluate the paragraph-level da1-pc representation as a bounded pilot only after explicit project approval. The larger full-text/original packages are materially larger and have separate processing/storage implications; no acquisition is authorised by this audit.

## 3. JRC-Acquis: separate rights and corpus-quality constraints

JRC-Acquis is a distinct approximation of the Acquis Communautaire. The JRC says it did not receive an authoritative list of all Acquis documents; it selected CELEX records using language-availability thresholds. It explicitly says JRC-Acquis is not a legal reference corpus. Its current version 3.0 contains 22 languages and published statistics of 463,792 texts and approximately 1.056 billion words (including text bodies, signatures and annexes), with 4,350,447 aligned documents and 243,187,303 alignment links reported for the Vanilla alignment.

The page records important quality limitations:
- some documents had only preliminary translations;
- some online records translated only the title while the displayed body remained English;
- automated language recognition was used to filter these cases, with no manual check;
- the corpus is an approximate selection rather than an authoritative legal inventory;
- document overlap exists with DGT-Acquis for 2004–2006, so CELEX identifiers should be used to detect/deduplicate overlap.

The rights statements require caution. The JRC page says the Publications Office manages distribution rights and agreed that the corpus can be provided to research partners for non-commercial use. It also describes legislative/quasi-legislative Official Journal documents, related COM/SEC series, charters, treaties and ECJ case law as public domain and allows reproduction/translation subject to acknowledgement and additional guidelines. However, it does not provide an unambiguous, consolidated commercial training grant for the distributed JRC-Acquis package; the page explicitly points to OP for commercial EuroVoc licensing and says downloading means agreeing to the usage conditions. Do not assume the DGT-Acquis-specific grant applies to JRC-Acquis.

Disposition remains HOLD until OP clarifies in writing whether the exact JRC-Acquis version and its aligned translations may be used for commercial-capable LLM training, retained in a training corpus, and used in model/checkpoint distribution. No such clarification was requested. Exclude EuroVoc thesaurus text and labels from any future candidate unless a separate compatible licence is established.

## 4. Recommended project treatment

| Resource/component | Disposition | Boundary |
|---|---|---|
| DGT-Acquis file-level/paragraph-level text | **CONDITIONAL** | Exact Commission-owned OJ documents only; apply Decision 2011/833/EU exclusions, personal-data rules, source attribution and provenance. |
| DGT-Acquis C/CA/CE/LM and other non-legislation series | **CONDITIONAL / separate review** | Do not assume every OJ series item is a legal act; verify record type, third-party content and special conditions. |
| DGT-Acquis original TIFF/XML assets | **CONDITIONAL / not pilot default** | Separate rights, large storage footprint and OCR/processing requirements; no need to acquire for text-only pilot. |
| JRC-Acquis corpus text/aligned translations | **HOLD** | OP's non-commercial research-partner statement and mixed public-domain wording leave commercial model training unresolved. |
| EuroVoc thesaurus and textual labels | **EXCLUDE pending separate written licence** | JRC page explicitly requires prior written OP permission for use/dissemination and commercial licensing. |
| Corpus extraction software | **Separate software review** | EUPL terms apply to software, not automatically to data. |

## 5. Future quality and engineering gates

If DGT-Acquis is later approved and acquired:
1. Pin the exact JRC page/version, corpus package ID, source date and file checksums.
2. Start with a small, approved paragraph-level subset; do not fetch the 81 GB original package for an initial text pilot.
3. Parse and preserve CELEX identifiers, OJ series, language, date, source URL, paragraph/document IDs and alignment metadata.
4. Exclude third-party, personal, confidential and specially restricted records; retain an auditable exclusion reason.
5. Validate encoding, XML structure, malformed/truncated records, duplicate documents, repeated paragraphs, language-ID, translation consistency, alignment quality and source concentration.
6. Deduplicate overlap with JRC-Acquis/EUR-Lex using CELEX/document identifiers; never mix versions without recording lineage.
7. Keep the parallel alignment as auxiliary metadata; do not turn translation pairs into synthetic dialogue or lose source-document context.
8. Retain Commission attribution and indicate modifications without distorting the original legal meaning. Do not present a model-generated paraphrase as an authentic or legally authoritative legal text.
9. Protect any evaluation/legal-reasoning benchmark splits from training leakage.

**No source is approved for acquisition or training by this audit.** No corpus, language package, original file, TIFF, XML, text, sample or API response was downloaded or processed. No OP/JRC contact, licence acceptance, permission request or account action occurred. No source was assigned to train/train-validation/dev/final-held-out. No model, tokenizer, application, training, evaluation or infrastructure change was made.

## Primary evidence reviewed

- European Commission Joint Research Centre, [DGT-Acquis](https://joint-research-centre.ec.europa.eu/language-technology-resources/dgt-acquis_en) — scope, OJ series, language coverage, formats, package sizes, segment counts, provenance and specific Commission reuse grant.
- European Commission Joint Research Centre, [JRC-Acquis](https://joint-research-centre.ec.europa.eu/language-technology-resources/jrc-acquis_en) — version 3.0 scope, language/word/alignment statistics, quality caveats, OP rights management and EuroVoc restrictions.
- European Union, [Commission Decision 2011/833/EU on the reuse of Commission documents](https://eur-lex.europa.eu/eli/dec/2011/833/oj/eng) — commercial/non-commercial reuse principle, attribution/no-distortion conditions and third-party IP exclusions.
- EUR-Lex, [Legal notice](https://eur-lex.europa.eu/content/legal-notice/legal-notice.html?locale=en) — legal documents, editorial content and metadata have distinct rights notices; item-specific conditions and third-party content remain relevant.
