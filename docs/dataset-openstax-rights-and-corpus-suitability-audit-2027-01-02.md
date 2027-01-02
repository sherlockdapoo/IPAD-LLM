

## Governance and traceability correction — 2027-01-02

**Authoritative project disposition (supersedes any earlier CONDITIONAL or EXCLUDE summary in this document): HOLD — NOT APPROVED FOR ACQUISITION OR TRAINING.** The OpenStax access/terms scope deviation recorded in the companion decision record remains unresolved by the project owner. No legal conclusion is made about whether any agreement was formed. No further OpenStax access, acquisition, processing or training is permitted unless and until the owner records a decision and the exact use is separately authorised. The book-level licence observations below are retained as historical evidence only; a CC BY 4.0 label alone does not clear the separate AI-use question or resolve the access incident.

# OpenStax rights and corpus-suitability audit — 2027-01-02

## Scope and method

Documentation-only review of OpenStax's official textbook licensing guidance, its AI-tools guidance, Terms of Use, and a current textbook preface. The objective is to assess OpenStax as a potential educational-text corpus for IPAD LLM under the project's commercial-training-compatible rights policy. This is a rights-screening decision, not a legal opinion.

## Source profile

OpenStax is a Rice University initiative providing openly accessible, peer-reviewed textbooks across academic subjects. The current *Introduction to Computer Science* textbook describes coverage of algorithms, data structures, computer systems, software development, data management, cloud-native applications, responsible computing and related topics. This is potentially useful, structured educational prose, with chapter organisation, exercises and explanatory text. It is not general conversational text and is pedagogically edited textbook content.

## Rights and AI-use findings

1. **The standard textbook licence is CC BY-NC-SA 4.0.** OpenStax's licensing guidance says its textbooks are published under Creative Commons Attribution-NonCommercial-ShareAlike. Reuse/adaptation is allowed subject to attribution, non-commercial use and ShareAlike obligations. This does not satisfy the project's current commercial-training-compatible source policy.
2. **OpenStax explicitly distinguishes educational AI use from model training.** Its AI-tools guidance says non-commercial uses such as teaching, learning, studying and creating study materials can be permitted under a CC BY-NC-SA book's terms. It then explicitly says that using an AI tool to summarise/adapt/translate content is not necessarily the same as training an AI model.
3. **LLM training and ingestion require OpenStax permission.** OpenStax states that its books specifically say content may not be used to train large language models or otherwise be ingested into LLMs or generative-AI offerings without OpenStax permission. For model training, incorporation into a generative-AI product or other large-scale ingestion, OpenStax directs users to contact it for permission or guidance. Commercial reuse has a separate content-reuse request process. No permission request was made.
4. **The book-specific notice must be checked.** OpenStax says AI use is subject to the licence applying to the specific book and advises reviewing the AI-use notice for that book. The *Introduction to Computer Science* preface independently identifies CC BY-NC-SA 4.0 and instructs that derivatives be shared under the same licence. Do not assume a generic site-wide statement overrides an individual book's licence or AI-use notice.
5. **Attribution and ShareAlike obligations apply.** OpenStax requires attribution including the book title and link to the free version; adapted pages must retain the supplied attribution. Adaptations must be distributed under the same CC BY-NC-SA licence. A future separate permission would need to define scope and any conditions explicitly; it must not be inferred from the standard licence.
6. **Third-party material is not automatically cleared.** The current computer-science book says art has individual attribution details and that some art may not have attribution in the text; its stated fallback attribution is for OpenStax/Rice material. The site Terms of Use say each individual work is licensed by its author under the licence associated with that work, while non-textbook site content and material not separately licensed from other entities remains Rice University copyright. Images, diagrams, photographs, excerpts, tables and other embedded works need item-level review and may have different rights.
7. **The service Terms are not a blanket corpus grant.** OpenStax's Terms say each individual work is licensed by its author under that work's associated Creative Commons licence, and copying/modifying/distributing must follow that licence or applicable law. Other site content, including logos, book covers, site copy and design, is all-rights-reserved. Free online/PDF availability does not change the book licence or AI-training restriction.
8. **Quality characteristics:** OpenStax states that its textbooks are peer-reviewed and subject-matter errata are reviewed. Web versions may be periodically updated. Preserve exact book edition, version/update date, chapter/section identifiers, author/contributor information, licence and errata status if any future authorised use is considered. The content is structured educational material, not a representative sample of ordinary dialogue.
9. **No scale or corpus metrics were established.** This review did not enumerate books, pages, word counts, languages, licence exceptions, third-party elements, or token volume. No acquisition route, bulk API or automated download permission was established by this audit.

## Suitability for IPAD LLM

**EXCLUDE from the current dataset candidate pool for model training and large-scale ingestion unless and until explicit written permission is obtained from OpenStax and the exact book-level rights are verified.**

- The standard CC BY-NC-SA 4.0 licence is non-commercial and imposes ShareAlike conditions.
- OpenStax explicitly distinguishes ordinary educational AI assistance from training/ingestion and says its books may not be used for LLM training or ingestion into generative-AI offerings without permission.
- The educational value is high, particularly for structured computer-science explanations, but content suitability cannot overcome the rights restriction.
- A later written permission could change the disposition only for the exact titles, editions, formats, uses, retention, transformations, and model/checkpoint distribution covered by that permission. It must also resolve third-party content and attribution requirements.
- Do not use OpenStax pages as a substitute for acquiring a compatible corpus, and do not treat public accessibility or CC BY-NC-SA status as model-training permission.

## Decision and gates

**EXCLUDE — no use for model training, large-scale ingestion, dataset acquisition or processing under current permissions.** Reconsider only after explicit written permission from OpenStax for the intended model-training and downstream distribution use, plus per-book and third-party-rights verification. This is not a request to contact OpenStax now; no contact or permission request was made.

If reconsidered after separate user approval:

1. Obtain and archive written permission that expressly covers training/large-scale ingestion, commercial or non-commercial use as applicable, preprocessing, retention, derived artifacts, and intended model/checkpoint distribution.
2. Verify the licence and AI-use notice for each exact book and edition.
3. Capture title, edition, authors, publication/update date, chapter/section, source URL, licence version, permission record and checksum.
4. Review each third-party figure, image, table, quotation and embedded resource separately; exclude any item not covered.
5. Preserve required attribution and any restrictions stated in the permission.
6. Keep this source excluded from acquisition, processing and split manifests until all gates are passed and a separate project approval is recorded.

## Actions not taken

No OpenStax search, book retrieval, page scraping, PDF/DOCX download, instructor account, content-reuse form, provider contact, permission request, licence acceptance, acquisition, processing, tokenisation, source approval or split assignment occurred. No model, tokenizer, training, evaluation, application or infrastructure changes occurred.

## Official sources reviewed

- OpenStax, [Using OpenStax Content with AI Tools](https://help.openstax.org/s/article/Using-OpenStax-Content-with-AI-Tools).
- OpenStax, [Licensing information for OpenStax textbooks](https://help.openstax.org/s/article/Licensing-information-of-OpenStax-textbooks).
- OpenStax, [Terms of Use](https://openstax.org/tos).
- OpenStax, [Introduction to Computer Science — Preface](https://openstax.org/books/introduction-computer-science/pages/preface).
- OpenStax, [Textbook licensing and customization](https://help.openstax.org/s/article/Openstax-textbook-licensing-and-customization).
