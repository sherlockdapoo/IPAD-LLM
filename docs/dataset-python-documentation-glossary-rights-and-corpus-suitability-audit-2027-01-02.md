# Python Documentation Glossary — rights and corpus-suitability audit

**Audit date:** 2027-01-02  
**Source number:** 449  
**Scope:** The official Python language reference glossary in the versioned Python 3.11, 3.12 and 3.13 documentation, plus the matching documentation copyright and licence statements. This audit excludes third-party packages, external PEP pages as independent source material, Python software binaries, the Python logo and unrelated documentation sections.

## Executive disposition

**HIGH-PRIORITY CONDITIONAL candidate for English programming-language, software-engineering and Python runtime terminology; HOLD acquisition/training pending legal review of training/model-weight scope and record-level third-party checks.**

The official Python glossary provides concise but often technically detailed definitions of language and runtime concepts, including objects, types, iterators, generators, coroutines, context managers, descriptors, annotations, concurrency, the Global Interpreter Lock, reference management and C API terminology. It links terms to related entries and the relevant language-reference sections, making it a strong structured source for programming-language understanding.

The documentation copyright page states that Python documentation is licensed under the Python Software Foundation (PSF) License Version 2. The versioned 3.11 licence grants a worldwide, royalty-free, non-exclusive right to reproduce, analyse, prepare derivative works, distribute and otherwise use Python and its associated documentation, subject to retaining the licence and copyright notice. For derivatives made available to others, the licence requires a brief summary of changes. Documentation examples, recipes and code are additionally dual licensed under the Zero-Clause BSD licence from Python 3.8.6 onward. This is a materially stronger reuse position than sources with no-substantive-change or non-derivative restrictions.

## Rights and provenance evidence

1. **Documentation copyright.** The Python 3.11 copyright page explicitly states that the documentation is licensed under the PSF License Version 2. The page identifies the copyright holders and points to the version-specific licence for complete permissions.
2. **Broad PSF License Version 2 grant.** The Python 3.11.18 licence grants a non-exclusive, royalty-free, worldwide licence to reproduce, analyse, test, publicly display, prepare derivative works, distribute and otherwise use Python 3.11.18 and its associated documentation. The grant requires retention of the PSF licence and copyright notice in the material or derivative version.
3. **Derivative-work notice.** Where a derivative work based on or incorporating Python is made available to others, the licence requires a brief summary of changes made. Preserve this condition in dataset provenance and obtain legal review of how it applies to corpus transformations and model distribution.
4. **Code examples.** From Python 3.8.6 onward, examples, recipes and other code in the documentation are dual licensed under PSF License Version 2 and the Zero-Clause BSD licence. If code examples are ever included, preserve their separate licensing and attribution metadata. A glossary-only corpus can omit code blocks to reduce complexity.
5. **Third-party components.** Python's licence page notes that some incorporated software has different licences and points to an incomplete list of acknowledgements. The glossary contains links to PEPs, modules and other documentation. A link does not itself make the linked content part of the glossary corpus; do not follow or ingest external material under this audit. Review any embedded or explicitly third-party contribution separately.
6. **Trademarks and endorsement.** The PSF licence does not grant permission to use PSF trademarks or trade names to endorse or promote a product or service. Exclude Python logos and branding, and do not imply PSF endorsement.
7. **Version scope.** Use versioned documentation URLs and preserve the exact Python version. Definitions can change between 3.11, 3.12 and 3.13 as language semantics and runtime behaviour evolve. Do not merge versions into one unqualified definition.
8. **LLM-specific questions.** The PSF licence expressly permits derivative works and distribution, but does not name LLM training or model weights. Legal review should confirm that the intended dataset processing, tokenisation, training and model-weight distribution comply with the licence and notice requirements. No conclusion is made that model weights are necessarily a derivative work or necessarily outside the licence.

## Corpus suitability and quality

- The glossary is a focused, high-quality terminology resource authored and maintained as part of the official Python documentation.
- It contains definitions useful for code comprehension, static and dynamic language concepts, runtime behaviour, memory/reference management, asynchronous programming, concurrency, standard-library interfaces and CPython implementation details.
- Entries contain cross-references to related glossary terms, language-reference sections, standard-library documentation and PEPs. Preserve these links as metadata rather than flattening them into the definition.
- The official documentation is versioned. Python 3.11, 3.12 and 3.13 glossaries should be separate snapshots with explicit version identifiers and retrieval timestamps.
- For a Python 3.11+ project, the 3.11 glossary is a sensible baseline; 3.12 and 3.13 versions can be compared as distinct updates. Do not include Python 3.15-only terms in a 3.11–3.13 corpus without a separate future-version label.
- Some definitions refer to implementation-specific behaviour, especially CPython internals, the C API, bytecode and the GIL. Preserve implementation and version qualifiers.
- Avoid treating explanatory glossary prose as a normative language specification when the corresponding language reference or PEP has a more formal definition.
- Preserve the term label, full definition, related terms, referenced section/PEP, implementation qualifier, documentation version, canonical URL and retrieval timestamp.
- Validate changed definitions across versions, duplicate terms, stale terminology, broken cross-references, encoding and code-block boundaries.
- A glossary is a terminology supplement, not a replacement for the full language reference, tutorials, library reference or tested code examples.

## Candidate boundary

**Potential future candidate:** English glossary prose from the official Python 3.11, 3.12 and 3.13 documentation, with exact version, term, definition, cross-references and source URL retained. Code examples may be omitted or handled as a separately licensed subset under PSF License Version 2 and Zero-Clause BSD.

**Exclude:** Python logos and branding, third-party material, external PEP or package content, unrelated documentation sections and any item with a separate rights notice or contributor restriction.

## Operational and legal gates before any future acquisition

1. Confirm the exact documentation version and retrieve only the glossary section after separate acquisition approval.
2. Preserve the PSF License Version 2 text, copyright notice and a record of the source version.
3. Record transformations and prepare the brief change summary required for derivative works made available to others, as applicable.
4. Keep code examples separate from glossary prose and retain their PSF/Zero-Clause BSD licensing metadata if included.
5. Exclude external linked PEPs, third-party packages and other material not covered by the documentation licence.
6. Preserve version-specific definitions; compare 3.11, 3.12 and 3.13 rather than silently deduplicating them.
7. Obtain legal review of commercial LLM training, tokenisation, derived corpus distribution and model-weight implications under PSF License Version 2.
8. Measure eligible term counts and token yield only after separately approved acquisition and processing.

## Actions not taken

No glossary extraction, API call, bulk download, file download, sample retention, account action, licence acceptance, permission request, acquisition, processing, tokenisation, source approval or split assignment occurred. Official versioned glossary and licence pages were viewed for rights and suitability research only. No training, model/tokenizer, evaluation, application or infrastructure work occurred.

## Official sources reviewed

- Python 3.11 Glossary: https://docs.python.org/3.11/glossary.html
- Python 3.12 Glossary: https://docs.python.org/3.12/glossary.html
- Python 3.13 Glossary: https://docs.python.org/3.13/glossary.html
- Python 3.11 Copyright: https://docs.python.org/3.11/copyright.html
- Python 3.11 History and License: https://docs.python.org/3.11/license.html
- Python current History and License: https://docs.python.org/3/license.html

## Research conclusion

The official Python documentation glossary is a **HIGH-PRIORITY CONDITIONAL** candidate for English programming-language and software-engineering terminology. The documentation is expressly licensed under PSF License Version 2, which permits reproduction, derivative works and distribution worldwide subject to retaining notices and summarising changes; code examples also have a Zero-Clause BSD licence. Version-specific definitions and any third-party material must be separated. Legal review remains necessary for LLM training and model-weight distribution. No source is approved for acquisition or training.


## Version and licence recheck — 2027-01-02

The official versioned documentation endpoints were re-opened on 2027-01-02. The current documentation builds identify themselves as Python **3.11.18**, **3.12.16** and **3.13.18**. Their copyright pages each state that the documentation is licensed under the Python Software Foundation License Version 2 and that examples, recipes and other code are additionally licensed under the Zero Clause BSD License. The versioned pages report last-updated dates of 26 October 2026 (3.11), 9 December 2026 (3.12) and 10 December 2026 (3.13).

The 3.11.18 licence page publishes the exact version-specific PSF agreement. Its grant is non-exclusive, royalty-free and worldwide, and expressly lists reproduction, analysis, testing, public performance/display, derivative works, distribution and other use, subject to retaining the PSF agreement and copyright notice. Where a derivative work based on or incorporating Python 3.11.18 is made available to others, the agreement requires a brief summary of changes made to that Python version. The 3.12.16 and 3.13.18 licence pages display the same core PSF License Version 2 grant and the same change-summary condition. These provisions are relevant to the glossary as associated documentation, but they do not expressly resolve LLM training or model-weight status; legal review remains required.

A direct version comparison confirms that glossary content must remain version-qualified. For example, the 3.11.18 and 3.12.16 glossaries describe “asynchronous generator” as a function that returns an asynchronous generator iterator and note that the term can refer to either function or iterator depending on context. The 3.13.18 glossary uses “asynchronous generator” as an umbrella term and provides a separate “asynchronous generator function” entry. Wording and cross-reference structure also differ. This is a concrete reason not to flatten or deduplicate entries across Python releases.

**Operational consequence:** for any later approved corpus, pin the exact patch-level documentation build as well as the major/minor documentation path; preserve the term, version, canonical page URL, retrieval timestamp, definition, related links and code/prose classification. Treat prose and code examples as separately licensed components. Do not ingest external PEPs or linked package documentation merely because glossary entries link to them.

The source remains **HIGH-PRIORITY CONDITIONAL**. This recheck does not approve acquisition, extraction, processing, tokenisation, split assignment or training. No glossary file or corpus content was downloaded, copied or processed.

Official versioned evidence:
- [Python 3.11.18 glossary](https://docs.python.org/3.11/glossary.html), [copyright](https://docs.python.org/3.11/copyright.html) and [licence](https://docs.python.org/3.11/license.html).
- [Python 3.12.16 glossary](https://docs.python.org/3.12/glossary.html), [copyright](https://docs.python.org/3.12/copyright.html) and [licence](https://docs.python.org/3.12/license.html).
- [Python 3.13.18 glossary](https://docs.python.org/3.13/glossary.html), [copyright](https://docs.python.org/3.13/copyright.html) and [licence](https://docs.python.org/3.13/license.html).
