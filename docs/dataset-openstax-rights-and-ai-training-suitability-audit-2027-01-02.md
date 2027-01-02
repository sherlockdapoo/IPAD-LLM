

## Governance and traceability correction — 2027-01-02

**Authoritative project disposition (supersedes any earlier CONDITIONAL or EXCLUDE summary in this document): HOLD — NOT APPROVED FOR ACQUISITION OR TRAINING.** The OpenStax access/terms scope deviation recorded in the companion decision record remains unresolved by the project owner. No legal conclusion is made about whether any agreement was formed. No further OpenStax access, acquisition, processing or training is permitted unless and until the owner records a decision and the exact use is separately authorised. The book-level licence observations below are retained as historical evidence only; a CC BY 4.0 label alone does not clear the separate AI-use question or resolve the access incident.

# OpenStax — textbook rights and AI-training suitability audit

**Audit date:** 2027-01-02  
**Source-register ID:** 428  
**Rights-triage ID:** 410  
**Scope:** Official OpenStax licensing guidance, AI-tools guidance, terms of use, selected textbook prefaces and attribution guidance. No textbook was opened for content extraction, downloaded, sampled or processed.

## Executive disposition

**EXCLUDE OpenStax textbook content from the current training-corpus plan unless OpenStax grants separate permission covering LLM training and the intended use.** OpenStax's current licensing guidance identifies its textbooks as CC BY-NC-SA 4.0, with non-commercial and ShareAlike conditions. More importantly, its specific AI guidance states that the books may not be used to train large language models or otherwise ingested into LLMs/generative-AI offerings without OpenStax's permission. It explicitly distinguishes ordinary educational AI assistance from model training. The public AI guidance therefore resolves the key ambiguity: the general CC licence is not sufficient authority for this project's model-training use.

OpenStax remains a useful educational reference and discovery source, but it is not an eligible training-text source under the current project policy without a separate permission grant. This audit does not request or seek that permission.

## Official evidence reviewed

1. **OpenStax — Using OpenStax Content with AI Tools.** This guidance says that CC BY-NC-SA books may be used with AI tools for non-commercial educational workflows subject to attribution and ShareAlike, but distinguishes this from model training. It states that OpenStax books specifically may not be used to train LLMs or otherwise be ingested into LLMs or generative-AI offerings without OpenStax permission. For model training or large-scale ingestion, it directs users to contact OpenStax for permission or further guidance.  
   https://help.openstax.org/s/article/Using-OpenStax-Content-with-AI-Tools

2. **OpenStax — Licensing information for OpenStax textbooks.** OpenStax identifies the textbook licence as CC BY-NC-SA 4.0. It allows sharing and adaptation subject to attribution, non-commercial use and ShareAlike. It states that commercial use is not allowed under the standard licence and provides a separate content-reuse permission route.  
   https://help.openstax.org/s/article/Licensing-information-of-OpenStax-textbooks

3. **OpenStax — Textbook licensing and customization.** This guidance repeats the CC BY-NC-SA restrictions and specifies that attributions are included in online books and PDFs and must be retained on each customised page. It notes that DOCX instructor resources require an educator account; those account-gated resources are not treated as public corpus material in this audit.  
   https://help.openstax.org/s/article/Openstax-textbook-licensing-and-customization

4. **OpenStax — Terms of Use.** The terms state that each individual work is offered under the Creative Commons licence associated with that individual work and that other service content, including logos, taglines, covers and website design, is separately reserved to Rice University unless otherwise licensed. This requires item-level licence and component review; it also prevents treating all site content as textbook content.  
   https://openstax.org/tos

5. **OpenStax — Preface, Introduction to Computer Science.** The selected book's preface identifies CC BY-NC-SA 4.0 and says individual art has separate creator/rights-holder, host-platform and licence attribution. It notes some art may not have visible attribution in the text. This is a concrete example of why embedded figures and other components need separate rights records.  
   https://openstax.org/books/introduction-computer-science/pages/preface

6. **OpenStax — Citing OpenStax texts.** OpenStax provides preformatted attributions through the page-level Citation/Attribution menu and states that redistribution/adaptation requires attribution on every physical or digital page that uses its content. This supports provenance practice but does not override the separate LLM-training restriction.  
   https://help.openstax.org/s/article/Citing-OpenStax-texts

7. **OpenStax — Why don't you have the book I'm looking for?** OpenStax says it only has rights to books it has created itself; this reinforces that the OpenStax catalogue should not be treated as a blanket licence over third-party works or materials.  
   https://help.openstax.org/s/article/Why-don-t-you-have-the-book-im-looking-for

## Rights analysis

- **LLM training and large-scale ingestion:** EXCLUDE absent separate explicit permission from OpenStax covering this purpose and the intended project. The AI guidance expressly addresses this use; ordinary CC BY-NC-SA educational reuse does not authorise it.
- **Standard CC BY-NC-SA 4.0:** The NonCommercial term is incompatible with the project's current commercial-training-compatible source policy. ShareAlike also creates downstream obligations for adaptations. Do not assume model weights or a model trained on the material automatically qualify as, or are outside, an adaptation; the project should not make that legal determination from the general licence alone.
- **Non-commercial educational AI workflows:** OpenStax says some uses such as summarising, simplifying, translating and creating study materials may be permitted when the book's licence is followed. These are not equivalent to permission to train IPAD LLM and are outside this corpus-acquisition task.
- **Individual book and work licences:** OpenStax's terms say each work is licensed under the Creative Commons licence associated with that work. Verify the exact book preface and any changed edition notice rather than relying only on a catalogue-level description. The current official AI guidance still expressly requires permission for LLM training/ingestion.
- **Third-party components:** Figures, photographs, diagrams, tables, datasets, excerpts and other embedded works may have distinct authors, rights holders, hosts and licences. A textbook's general licence does not necessarily cover them. Exclude or hold such components separately even for otherwise authorised uses.
- **Service branding and site assets:** Logos, covers, taglines, site design and other non-textbook service material are separately reserved under the terms unless another licence applies. Do not include these in a text corpus.
- **Attribution:** If a future separately authorised use occurs, preserve the exact title, edition/version, authors/contributors, book URL, CC licence/version, per-page attribution, component attributions, source and retrieval metadata. Attribution does not cure the missing AI-training permission.
- **Account-gated resources:** Instructor DOCX files and other restricted resources are not part of this public-content audit. No educator account or gated resource was accessed.
- **Content quality:** OpenStax describes its textbooks as peer-reviewed and provides errata/update mechanisms. Any future permitted material would still need edition pinning, errata/revision tracking, deduplication, extraction QA, table/equation handling and filtering of page furniture, exercises/answer keys and non-prose elements.
- **Privacy:** Use only publicly published textbook material under an appropriate rights basis. Do not access account-only educator resources, learner records, instructor materials or private communications.

## Candidate handling rules

1. Exclude OpenStax textbook text from training unless a separate written permission grant expressly covers LLM training/large-scale ingestion and the project's intended use.
2. Do not infer AI-training permission from free access, open textbook status, CC BY-NC-SA, or permission for non-commercial classroom AI assistance.
3. If a separately authorised use is ever considered, record the exact book, edition, work-level licence, permission grant, scope, duration, territory, commercial status, redistribution/derivative terms and any restrictions on model weights or outputs.
4. Review third-party figures, tables, datasets and other embedded content separately; exclude components not covered by the grant.
5. Keep OpenStax service assets, logos, book covers and site design outside the corpus unless separately licensed.
6. Preserve per-page attribution and provenance for any future use permitted by a specific grant.
7. Do not create educator accounts, access gated instructor resources, contact OpenStax, submit permission forms, accept new terms or acquire content as part of this audit.

## Final disposition

| Material class | Disposition | Reason |
|---|---|---|
| OpenStax textbook text for LLM training / large-scale ingestion | EXCLUDE absent separate explicit permission | Official AI guidance specifically requires permission for this use |
| Standard CC BY-NC-SA 4.0 textbook reuse | EXCLUDE under current project policy | NonCommercial and ShareAlike terms; not sufficient for model training |
| Non-commercial classroom AI assistance | Outside corpus scope | OpenStax permits certain educational AI workflows but distinguishes them from training |
| Exact book with separate written LLM-training permission | HOLD for legal/scope review | Permission scope and component coverage must be verified |
| Third-party figures, diagrams, tables and embedded works | EXCLUDE / HOLD | Distinct rights and licences may apply |
| Instructor DOCX and account-gated resources | EXCLUDE from this audit | Restricted account access; not publicly reviewed |
| Logos, covers, taglines and website design | EXCLUDE | Separately reserved service assets |
| Attribution and bibliographic metadata | Retain only as required for separately authorised use | Attribution supports compliance but does not create training permission |

## Acquisition and processing status

No textbook content page was opened for extraction; no PDF/DOCX was downloaded; no sample, account, educator verification, contact, permission request, licence acceptance, acquisition, processing, tokenisation, source approval or split assignment occurred. No source has been approved for training.

No model, tokenizer, training, evaluation, application, infrastructure or paid-service changes were made. Documentation-only research; no local tests run.

## Sources

- https://help.openstax.org/s/article/Using-OpenStax-Content-with-AI-Tools
- https://help.openstax.org/s/article/Licensing-information-of-OpenStax-textbooks
- https://help.openstax.org/s/article/Openstax-textbook-licensing-and-customization
- https://openstax.org/tos
- https://openstax.org/books/introduction-computer-science/pages/preface
- https://help.openstax.org/s/article/Citing-OpenStax-texts
- https://help.openstax.org/s/article/Why-don-t-you-have-the-book-i-m-looking-for
