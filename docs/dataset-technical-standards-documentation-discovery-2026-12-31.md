# Dataset discovery addendum — technical standards and programming documentation (2026-12-31)

**Scope:** Rights and suitability screening of Python's official documentation, W3C technical documents and IETF RFCs. This is a source-level audit, not a dataset release or acquisition. No documents were downloaded, approved, processed or assigned to splits.

## 77. Python official documentation

| Field | Assessment |
|---|---|
| Source | [Python documentation](https://docs.python.org/3/) and its [official licensing page](https://docs.python.org/3/license.html) |
| Publisher / provenance | Python Software Foundation (PSF), with contributions from project authors and volunteers; the documentation is maintained alongside the CPython project. |
| Version / immutable revision | The reviewed online documentation identifies itself as Python 3.15.3 and was current at the research snapshot. An immutable source commit and exact documentation build archive have not yet been pinned. |
| Licence | Python Software Foundation License Version 2 for Python software and documentation. From Python 3.8.6 onward, examples, recipes and other code in documentation are additionally dual-licensed under PSF-2 and Zero-Clause BSD. Incorporated third-party components may have different licences. |
| Commercial training | PSF-2 is a permissive licence allowing reproduction, modification and distribution subject to its conditions; commercial use is not excluded. This supports a candidate route, not automatic clearance of every page or embedded item. |
| Redistribution / attribution | Preserve the licence and applicable copyright notices; maintain the relevant notices for copied material. Keep source and licence metadata with each extracted page or section. |
| Language / category | Primarily English technical documentation; programming, software engineering and educational explanations. Verify language per document. |
| Size / counts | No authoritative corpus-wide document, byte, record or token count was established. Do not infer counts from the website navigation. |
| Privacy / quality | Review embedded third-party content, copied examples, code snippets, issue references and external links. Documentation is versioned and generally curated, but may include outdated examples and version-specific facts. Separate narrative prose from code examples and generated API listings. |
| Disposition | **CONDITIONAL — high-priority programming and technical-explanation source.** Pin a CPython documentation release/commit, inventory files and notices, isolate third-party materials, preserve attribution, measure exact English text and code counts, and run quality/deduplication checks before approval. |

## 78. W3C technical documents and IETF RFCs

| Source | Rights and suitability findings | Disposition |
|---|---|---|
| [W3C technical documents](https://www.w3.org/copyright/intellectual-rights/) | W3C says the W3C Document License governs document redistribution. Original authors generally retain copyright; many documents are W3C-created, but hosted third-party contributions retain their owners' copyright. The W3C FAQ says unmodified republication is permitted subject to attribution. W3C has separate document, software and test-suite licences; the software licence must not be mistaken for a blanket document licence. The reviewed policy does not establish a general permission to modify document text or create adapted versions for a training corpus. | **HOLD for training-text ingestion.** Revisit only if the exact document's notice grants the transformations and downstream uses required, or written permission is obtained. Do not infer that W3C software or test-suite permissions apply to prose specifications. |
| [IETF RFCs / IETF Trust Legal Provisions](https://trustee.ietf.org/documents/trust-legal-provisions/) | IETF Trust rules allow full, unmodified copies and translations of IETF documents outside the standards process; the IETF Trust FAQ says authors or employers generally retain underlying copyright in RFC contributions. The Trust Legal Provisions distinguish document text from code components. Code components may be reused under the specified Revised BSD terms, while document text outside the standards process is subject to narrow copy/distribution and no-modification conditions. RFCs may also contain author/employer material and notices that restrict derivative works. | **HOLD for prose training corpus.** Full-copy redistribution permission is not a clear permission for the transformations and adaptations involved in extracting, normalising and tokenising prose for model training. Treat code components as a separate candidate class only after RFC-level notice and Revised BSD conditions are captured. |

## Cross-source controls

- Do not treat a website, search index, HTML rendering or API as a single licensed corpus. The exact page, release, author notice and embedded third-party material control.
- For Python documentation, pin the source repository commit or a named release archive before calculating counts. Record the CPython release, source commit, file inventory, per-file licence notices and retrieval hashes.
- Preserve code and prose as separate modalities. Python's documentation code examples have an additional Zero-Clause BSD grant from Python 3.8.6 onward; this does not automatically clear third-party code blocks.
- W3C and IETF permissions for unmodified document republication do not by themselves establish permission for text adaptation or model-training ingestion. Do not stretch a copying licence into a derivative-work licence.
- Keep standards documents out of training until exact legal scope is clear. They can be retained as a research lead without acquisition.
- These sources are not benchmark datasets. If later used, keep benchmark material and evaluation questions isolated from training.

## Primary evidence reviewed

- Python documentation, [History and License](https://docs.python.org/3/license.html): PSF-2 documentation terms and the additional Zero-Clause BSD licence for documentation code examples from Python 3.8.6 onward.
- Python documentation, [Copyright](https://docs.python.org/3/copyright.html): current documentation copyright and licence notice.
- W3C, [Intellectual Rights and Licences](https://www.w3.org/copyright/intellectual-rights/): document, software and test-suite licensing distinctions; authorship and redistribution guidance.
- IETF Trust, [Trust Legal Provisions](https://trustee.ietf.org/documents/trust-legal-provisions/): current TLP 5.0 and code-component licence materials.
- IETF Trust, [Copyright Policy and TLP FAQ](https://trustee.ietf.org/documents/trust-legal-provisions/copyright-policy-and-tlp-faq/): outside-standards-process permissions for unmodified documents and code components.
- IETF, [Intellectual Property Rights and the IETF](https://www.ietf.org/process/ipr/): distinctions between outside-process and standards-process permissions.

**Disposition summary:** Python's official documentation is a promising CONDITIONAL programming source under PSF-2, pending exact release pinning and third-party-content review. W3C prose and IETF RFC prose remain HOLD because unmodified-republication permissions do not clearly grant the transformations needed for corpus preparation. No source is approved, downloaded or processed.
