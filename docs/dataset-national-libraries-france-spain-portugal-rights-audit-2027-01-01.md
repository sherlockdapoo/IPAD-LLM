# National-library rights audit: France, Spain and Portugal (sections 169–171)

Date: 2027-01-01  
Scope: preliminary desk review of public terms and rights information for the Bibliothèque nationale de France (BnF), Biblioteca Nacional de España (BNE) and Biblioteca Nacional de Portugal (BNP). This is not legal advice or permission to acquire or train on any material.

## 169. France — Bibliothèque nationale de France (BnF), Gallica and data.bnf.fr

### Evidence reviewed
- Gallica's content-use conditions distinguish public-domain reproductions, metadata and third-party/partner material. They state that non-commercial reuse of the relevant public-domain reproductions is free with source attribution, while commercial reuse is subject to a paid licence. The conditions separately state that use of Gallica documents and data, including OCR, in AI projects (including data mining or generative AI) is free for non-profit academic scientific research, and paid/licensed for other uses.
- The BnF's reproduction guidance says commercial use of documents held by the BnF requires prior authorisation and a fee, separate from reproduction costs. Its examples include commercial products/services and commercialised digital corpora.
- data.bnf.fr states that its RDF data is under the French State Open Licence (Licence Ouverte / Etalab), reusable for any purpose including commercial use with attribution. BnF descriptive metadata is also identified as open-licensed, with source and retrieval-date/ARK preservation requirements in its reuse guidance.
- Gallica includes partner-library material and third-party copyrighted reproductions subject to separate rights conditions; the BnF's general reuse terms do not clear those rights.

### Disposition
- Exact data.bnf.fr RDF and descriptive metadata: **CONDITIONAL** candidate, limited to the expressly open-licensed metadata fields and datasets, with source attribution, retrieval date, ARK and licence/version provenance preserved; screen personal data and third-party contributions.
- Gallica full text, OCR, images and document payloads for a commercial AI project: **HOLD** pending an explicit BnF AI-use licence/authorisation and a review of price, scope, retention, derivative/model rights and downstream checkpoint distribution. The free academic non-profit route does not match the project's intended commercial-capable model lifecycle.
- Third-party and partner-library items: **EXCLUDE** unless the relevant rightsholder/partner separately grants compatible permissions. Public-domain status alone does not waive the BnF's stated commercial AI licensing terms for its Gallica service/content.
- Do not infer that a metadata licence grants rights in the linked digitised work or OCR.

### Official sources
- Gallica conditions of use: https://gallica.bnf.fr/accueil/fr/html/conditions-dutilisation-de-gallica
- BnF reproduction guidance: https://www.bnf.fr/en/reproduction-documents
- BnF commercial reuse guidance: https://www.bnf.fr/fr/faire-une-utilisation-commerciale-dune-reproduction
- data.bnf.fr open-data explanation: https://data.bnf.fr/en/about
- BnF semantic-web metadata reuse guidance: https://www.bnf.fr/fr/recuperer-les-donnees-de-la-bnf-selon-les-standards-du-web-semantique

## 170. Spain — Biblioteca Nacional de España (BNE)

### Evidence reviewed
- BNE's legal notice states that the full catalogue data is available under CC0, without prior authorisation, and sets general attribution, update-date and integrity conditions for reused information.
- The Spanish public-sector open-data catalogue entry for “Biblioteca Digital. Documentos en dominio público” describes a BNE Digital dataset containing works identified as public domain and says those works may be reused freely under the BNE's CC BY licence. The published files include descriptive metadata, digital-object links and OCR text links for textual works where OCR exists.
- BNE's reproduction FAQ explains that the Library is not the owner of current copyright in deposited works and does not authorise public uses of works that remain protected; users must obtain permission from the relevant rightsholders. Public-domain image use is described as free with source credit.
- BNE Digital is a mixed collection environment, so the public-domain dataset designation must not be generalized to every object accessible through the broader digital library.

### Disposition
- Exact BNE catalogue records explicitly covered by CC0: **CONDITIONAL** candidate, with catalogue version/date, field scope and attribution/integrity obligations recorded; screen for personal data and embedded third-party material.
- Exact items in the separately identified public-domain digital dataset: **CONDITIONAL** candidate under the stated CC BY terms, after item-level verification of public-domain status, OCR provenance, attribution and any embedded/third-party rights.
- Other BNE Digital objects, protected works and unclear records: **HOLD** or **EXCLUDE** according to exact rights evidence. The Library's custody/legal-deposit role does not transfer copyright or grant a blanket commercial training licence.
- Do not treat a CC0 catalogue record or an OCR download link as a licence for the underlying work.

### Official sources
- BNE legal notice and reuse terms: https://sede.bne.gob.es/es/aviso-legal
- BNE Digital public-domain dataset record (Spanish public-sector open-data catalogue): https://datos.gob.es/es/catalogo/ea0019768-biblioteca-digital-documentos-en-dominio-publico1
- BNE Digital dataset description: https://bnelab.bne.es/en/dataset/bne-digital/
- BNE reproduction FAQ (rights-holder distinction and public-domain use): https://www.bne.es/export/sites/BNWEB1/es/Servicios/PreguntasMasFrecuentes/docs/Reproduccion_Docs.pdf

## 171. Portugal — Biblioteca Nacional de Portugal (BNP)

### Evidence reviewed
- The BNP National Repository of Objects in Alternative Formats (RNOFA) states that the catalogue metadata is released under CC0 and may be used and reused without restrictions. This is a specific catalogue service and should not be expanded to all BNP bibliographic metadata or all digitised collection objects without confirming the relevant catalogue's terms.
- RNOFA describes itself as a collaborative catalogue/repository for alternative-format resources, including digital text and audio, intended for people with print disabilities. Access to protected digital resources is restricted to authenticated, certified users under the applicable Portuguese copyright exception; the access pathway is not a general open-corpus licence.
- The BNP reproduction regulation (2019 revision, as surfaced in the official BNP-hosted document) places responsibility on users to comply with Portuguese copyright and related-rights law for reproductions of works not in the public domain. It also identifies privacy/personality-rights and deposit-contract restrictions that can prevent reproduction, and says the Library does not obtain third-party permissions for users' non-private purposes.
- Reproduction service availability, possession of a supplied scan, legal deposit and public catalogue visibility do not themselves grant commercial AI-training rights.

### Disposition
- RNOFA catalogue metadata explicitly covered by CC0: **CONDITIONAL** only for the precise metadata fields in that service, after confirming current service terms, provenance and personal-data screening.
- RNOFA protected digital resources and alternative-format content: **EXCLUDE** from this project corpus; the authenticated disability-access pathway is purpose- and user-restricted and is not a general training permission.
- BNP digitised collection objects and reproductions: **HOLD** pending item-level public-domain or rightsholder clearance, privacy/deposit-contract review and express compatibility with commercial-capable AI training and model/checkpoint distribution.
- The 2019 reproduction regulation is an older published version; obtain confirmation of current rules before relying on it for any future acquisition decision.

### Official sources
- BNP RNOFA legal notice (CC0 catalogue metadata): https://rnofa.bnportugal.gov.pt/fichaTexto.html
- BNP RNOFA purpose and restricted-access description: https://rnofa.bnportugal.gov.pt/about.html
- BNP reproduction regulation (2019 revision; official BNP-hosted PDF): https://www.bpe.bnportugal.gov.pt/Portals/0/Documentos/RegulamentoReproducoes2019.pdf

## Cross-source conclusion and controls

These three institutions illustrate why catalogue metadata, OCR, digitised objects and controlled-access resources must be assessed separately. The strongest conditional opportunities in this review are narrowly scoped metadata releases (BnF Etalab/RDF, BNE CC0 catalogue records and BNP RNOFA CC0 metadata) and BNE's separately identified public-domain dataset under CC BY. BnF's explicit paid AI-use terms make its Gallica payloads a hold pending an authorised commercial licence; BNP's access and reproduction terms do not create a corpus-wide training grant.

All dispositions are preliminary desk-screening results. No data, metadata export, OCR, image, audio, scan, API response or corpus payload was downloaded, copied, sampled or processed. No source was approved or assigned to train, training-validation, development or final held-out splits. No permission request, licence acceptance, contract or payment occurred. No model, tokenizer, application, training configuration, evaluation material or infrastructure was changed.
