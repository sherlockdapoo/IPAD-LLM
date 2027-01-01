# DGT-TM, EAC-TM and ECDC-TM translation-memory rights and quality audit — 2027-01-01

**Scope:** Research-only review of three distinct European Commission/JRC-hosted translation-memory resources. This audit separates their data licences, upstream text rights, language coverage, format, provenance, quality and suitability for language-model pretraining. No TMX file, source text, statistics file, parsebank, software or sample was downloaded or processed. No licence was accepted, no account created and no rights-holder contacted. This is a preliminary rights/provenance screen, not legal advice or final clearance.

## 1. Executive disposition

- **DGT Translation Memory (DGT-TM): CONDITIONAL, high-priority multilingual text candidate.** The European Commission's specific terms state that the DGT-TM database is Commission property and grant non-exclusive, free, worldwide rights for all kinds of use complying with Commission Decision 2011/833/EU. That Decision generally permits commercial and non-commercial reuse, with source acknowledgement/no-distortion conditions and third-party/personal-data exclusions. The resource contains aligned translation units in 24 languages and has direct EUR-Lex document identifiers. It is a collection of sentence/part-sentence fragments, not a long-form corpus; preprocessing may change text, the source language of original documents is not always known, non-Acquis documents are also present, and post-2011 translation alignments are automatic. Suitable only as a bounded auxiliary multilingual/translation resource after record-level screening, not as a replacement for general prose.
- **EAC Translation Memory (EAC-TM): HOLD pending confirmation of rights in National Agency translations and source components.** The corpus page says the Commission copyright notice applies, and the general Commission notice uses CC BY 4.0 for EU-owned site content unless otherwise stated. However, EAC-TM source forms were translated by staff of National Agencies, who are not described as Commission staff, and the page does not itself state a specific dataset licence or explain the Commission's sublicensing/rights chain for every translation. Do not infer that the general Commission website notice clears all contributed translations or form/reference data. The corpus is small and consists mainly of short labels, dropdown values and checkbox/reference values, not natural prose.
- **ECDC Translation Memory (ECDC-TM): CONDITIONAL, small multilingual public-health terminology/text candidate.** Its dedicated Terms of Use grant a worldwide, royalty-free, perpetual, non-exclusive right to use and reuse the work and modifications for any commercial or non-commercial purpose allowed by law. Conditions include retaining the copyright notice and no-warranty disclaimer for unmodified distributions and not using the owners' names to endorse derived products without prior written permission. The named owners are the EU represented by the Commission and ECDC. Exact source-page ownership, third-party inclusions, personal-data checks and current package version still require review.
- **Translation-memory suitability:** All three are fragmented translation-unit resources. They can support multilingual terminology, translation consistency and short-context learning, but their units are often sentence fragments, repetitive boilerplate, labels or reference values. Treat them as a distinct auxiliary data class and preserve the source/target language and unit alignment. Do not silently concatenate them into ordinary long-form prose.

## 2. DGT Translation Memory (DGT-TM)

The JRC page describes DGT-TM as a 24-language translation memory for the Acquis Communautaire, extracted from the Commission's EURAMIS shared translation memory by the Directorate-General for Translation. It contains most, but not all, Acquis documents and also some documents outside the Acquis. The page says annual releases began after the 2007 first release; the visible archive lists releases through DGT-TM-2021 (covering 2020 data). Do not assume that the archive is updated annually today without verifying a current release.

The data are in TMX format, UTF-16 little-endian. English is used as the extraction source language to reduce size; the original source language of a document or sentence is not known, and many documents were originally written in English and translated. Extracted files do not necessarily preserve source-document order, and repeated fragments such as article headings are expected. The preprocessing removes low-value translator entries (including short/long sentences and obvious mismatches), which the page says may have changed document contents. The extraction preserves EUR-Lex document number (NumDoc), from which year and document type can be derived.

The resource page states that DGT-TM is the exclusive property of the European Commission and grants non-exclusive rights free of charge and worldwide for all kinds of use complying with Commission Decision 2011/833/EU. It requires re-users to state source documents, website address, latest-update date and Commission ownership. The accompanying extraction software is under EUPL; software terms do not replace the data terms. Commission Decision 2011/833/EU generally permits commercial/non-commercial reuse but excludes documents the Commission cannot license because of third-party intellectual-property rights and requires compliance with personal-data protections.

The JRC page says the 2007 translation-unit alignments were manually verified, while units since the DGT-TM-2011 release were automatically aligned. The current resource includes up to 24 languages, but Irish has very little data and Croatian has less data. The displayed archive lists multiple historical release sizes, with earlier complete collections measured in hundreds of MB to about 1.96 GB; these are published file sizes, not current transfer measurements. A future pilot should pin one release and avoid mixing overlapping annual releases without a clear delta/deduplication policy.

**Disposition: CONDITIONAL.** Keep only records whose source and rights fall within the Commission grant; preserve NumDoc, release, language, unit ID, source/target relation and any available source-document metadata. Exclude third-party or specially restricted documents and any personal data. Run quality analysis for repeated legal boilerplate, fragment length, automatic alignment errors, source/target language validity, duplicate units, cross-release overlap and the English-pivot bias. DGT-TM can support multilingual translation/terminology experiments but is not a natural-dialogue corpus and is weak as a stand-alone general next-token pretraining source.

## 3. EAC Translation Memory (EAC-TM)

EAC-TM was released by the Commission's Directorate-General for Education and Culture in October 2012. It contains professionally context-reviewed but not necessarily professional-translator-produced translations: the JRC page says source forms were originally written in English and translated by staff of National Agencies for Lifelong Learning and Youth in Action programmes. The page explicitly says these translators are normally native speakers of the target language but are not professional translators.

The resource covers up to 26 languages (English plus up to 25 translations) and is distributed as UTF-8 TMX. It consists of two distinct collections:
- Forms Data: labels and dropdown-menu content, 32,640 translation units reported in the English source statistics;
- Reference Data: checkbox/reference values, 45,973 translation units reported in the English source statistics.

The two files are short and form-oriented: examples include field labels and fixed reference values. They are not a representative body of ordinary explanatory prose. The 2012 snapshot is small (one 3.5 MB ZIP) and contains two TMX files, a DTD, statistics and a language-pair extraction utility.

The EAC page's Conditions for Use section says the Commission's copyright notice applies, but it does not publish a dataset-specific licence clause on that page. The Commission's general legal notice says EU-owned content on its websites is CC BY 4.0 unless otherwise indicated, while requiring additional rights clearance for third-party works. The key unresolved issue is that EAC-TM translations were produced by National Agency staff; the public page does not explain the exact rights assignment or sublicensing chain for those contributors, nor does it explicitly say that every source form/reference entry is Commission-owned. The Commission copyright notice alone is not enough to infer all contributors' rights.

**Disposition: HOLD.** Reconsider only after authoritative evidence confirms that the Commission controls or is authorised to license the original form content and every contributed translation/reference value for the intended commercial-capable training and downstream model use. If rights are resolved, restrict to source-verified items, keep Forms Data and Reference Data separate, preserve original English and target-language pairing, and evaluate whether these short UI/form strings provide meaningful value beyond terminology coverage. Do not use the named National Agency contributors' text as cleared solely because the corpus is hosted by the JRC.

## 4. ECDC Translation Memory (ECDC-TM)

The JRC describes ECDC-TM as a translation memory of ECDC webpages, released in October 2012, with 25 languages. It is distributed as one 3.7 MB ZIP containing a TMX file of aligned translation units, DTD, statistics, terms-of-use PDF, Java extraction utility and readme files. The page also identifies a separate English full-text package used to produce the translation memory. The content domain is public-health and disease-prevention web information; the current reviewed page does not establish a newer snapshot than October 2012.

The dedicated ECDC-TM Terms of Use identify the owners jointly as the European Union represented by the European Commission and ECDC. They grant a worldwide, royalty-free, perpetual, non-exclusive licence to use and reuse the work and modifications for any commercial and non-commercial purpose allowed by law. Conditions require unmodified distributions to retain the copyright notice and no-warranty disclaimer; users must not use the owner's name to endorse or promote derived products without specific prior written permission. The licence conforms to Commission Decision 2011/833/EU. The terms are not a general licence for unrelated ECDC pages or future ECDC materials; they apply to the defined work supplied under that notice.

**Disposition: CONDITIONAL.** The explicit licence is stronger and more specific than the EAC-TM notice, but future acquisition must pin the exact October 2012 package, copyright notice and licence PDF. Preserve the licence and attribution with all derived datasets; retain ECDC/EU ownership provenance; do not imply ECDC endorsement. Review each segment for third-party content, personal data and out-of-scope materials. The resource is small and specialised, so treat it as a supplementary public-health terminology/text set, not a core general-English corpus. If the English full-text source package is considered, verify that it is within the same defined licensed Work rather than assuming the TM licence automatically extends to separately distributed source files.

## 5. Recommended project treatment

| Resource | Disposition | Intended role / boundary |
|---|---|---|
| DGT-TM | **CONDITIONAL** | Multilingual legal/translation-unit auxiliary corpus; Commission Decision 2011/833/EU conditions, source/NumDoc provenance and third-party exclusions. |
| EAC-TM Forms Data | **HOLD** | Short form labels; verify National Agency contributor rights and source-form ownership. |
| EAC-TM Reference Data | **HOLD** | Short checkbox/reference values; verify rights chain and avoid treating as prose. |
| ECDC-TM | **CONDITIONAL** | Small public-health translation-unit supplement under its explicit perpetual commercial/non-commercial licence; pin package and inspect segments. |
| ECDC English full-text source package | **HOLD pending scope check** | Do not assume TM licence automatically covers a separately distributed source-text package. |
| Extraction utilities / DTDs | **Separate software review** | Inspect their own licences; do not conflate software rights with text/database rights. |

## 6. Future validation gates

For any approved translation-memory pilot:
1. Pin exact release, package URL, publication/snapshot date, licence/terms version and SHA-256.
2. Preserve translation-unit ID, source/target language, source document identifier, release and any metadata linking back to the source.
3. Validate UTF-16 LE for DGT-TM and UTF-8 for EAC-TM; verify TMX/DTD conformance and decode without lossy replacement.
4. Keep source and target segments aligned and labelled; do not concatenate fragments across units.
5. Measure language coverage, unit lengths, boilerplate, repeated headings, duplicate units, cross-release overlap, source-language ambiguity and alignment errors.
6. Keep domain-specific legal/public-health/form data separated from general prose and from benchmark/evaluation material.
7. Preserve mandatory copyright notice, no-warranty disclaimer, source attribution and modification disclosures where required.
8. Exclude third-party content, personal data, restricted content and any segment lacking a clear rights basis.

**No source is approved for acquisition or training by this audit.** No TMX, source text, statistics, parsebank, software or sample was downloaded or processed. No licence was accepted, account created, contact made or permission requested. No source was assigned to train/train-validation/dev/final-held-out. No model, tokenizer, application, training, evaluation or infrastructure change was made.

## Primary evidence reviewed

- European Commission Joint Research Centre, [DGT Translation Memory](https://joint-research-centre.ec.europa.eu/language-technology-resources/dgt-translation-memory_en) — scope, 24-language coverage, EURAMIS provenance, preprocessing, quality, format, releases and specific Commission grant.
- European Commission, [Commission Decision 2011/833/EU](https://eur-lex.europa.eu/eli/dec/2011/833/oj/eng) — commercial/non-commercial reuse framework, attribution/no-distortion and third-party exclusions.
- European Commission Joint Research Centre, [EAC Translation Memory](https://joint-research-centre.ec.europa.eu/language-technology-resources/eac-translation-memory_en) — source/target languages, National Agency translator provenance, form/reference data, statistics and copyright notice.
- European Commission, [General legal notice](https://commission.europa.eu/legal-notice_en) — CC BY 4.0 default for EU-owned website content unless otherwise indicated; third-party clearance caveat.
- European Commission Joint Research Centre, [ECDC Translation Memory](https://joint-research-centre.ec.europa.eu/language-technology-resources/ecdc-translation-memory_en) — 25-language resource, package structure and October 2012 release.
- EU/ECDC, [ECDC-TM Terms of Use](https://wt-public.emm4u.eu/Resources/ECDC-TM/2012_10_Terms-of-Use_ECDC-TM.pdf) — defined work, joint ownership and express commercial/non-commercial use and reuse grant.
