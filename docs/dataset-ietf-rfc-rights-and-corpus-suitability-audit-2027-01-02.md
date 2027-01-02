# IETF RFC Series — rights and technical-corpus suitability audit

**Audit date:** 2027-01-02  
**Source-register ID:** 430  
**Rights-triage ID:** 412  
**Scope:** Official IETF IPMC information, archived Trust Legal Provisions (TLP) 5.0, IPMC TLP 6.0 status page, IETF FAQ, and RFC/BCP policy references. No RFC corpus export, bulk file, RFC text sample, Internet-Draft or code component was downloaded.

## Executive disposition

**HIGH-PRIORITY CONDITIONAL discovery source for English networking and Internet-standards prose; HOLD full-text training acquisition pending per-RFC legal review of the exact rights grant, legacy notices and the proposed training transformations.** For IETF-stream documents published after 25 March 2015, archived TLP 5.0 grants copying, publication, display and distribution of full documents without modification for any purpose, and permits unmodified portions with attribution and required notices. It does not grant a general right to modify documents or create derivative works outside the IETF Standards Process, apart from translations and separately licensed Code Components. The current IPMC TLP 6.0 page still labels the available TLP 6.0 materials as drafts and says the proposed 1 December 2026 cut-over date is only a working date and has not been officially set.

The IETF FAQ also distinguishes RFC reproduction from extracts and modified text: whole RFC reproduction is allowed; outside the standards process, general modified extracts require permission from the original authors; code components are separately available under the Revised BSD License. The policy does not expressly resolve text/data mining, tokenisation, model training or model weights. Therefore, do not treat public RFC availability or permission to reproduce an unmodified RFC as automatic permission for an AI-training pipeline that transforms text or distributes trained artifacts.

## Official evidence reviewed

1. **IETF IPMC — Technical Legal Provisions page.** The IPMC site says it holds and licenses IETF-related intellectual property as successor to the IETF Trust. Its TLP page currently contains TLP 6.0 drafts; the proposed 1 December 2026 cut-over is explicitly described as a working date, not officially set. The page identifies a draft for the IETF stream and a separate Independent Submission draft; other alternate streams are covered by the general TLP draft.  
   https://www.ietf-ipm.org/  
   https://www.ietf-ipm.org/tlp/

2. **IETF IPMC — Frequently Asked Questions.** The current FAQ says original RFC authors generally retain copyright unless they explicitly transfer it; whole RFC reproduction is allowed and encouraged; modified extracts outside the standards process require permission from original authors; code components are separately licensed under the Revised BSD License; and not all RFCs originate in the IETF stream. It also warns that the Trust cannot give definitive advice for some alternate-stream and pre-IETF RFCs.  
   https://www.ietf-ipm.org/faq/

3. **Corrected Trust Legal Provisions 5.0.** The archived TLP 5.0 became effective 25 March 2015 and applies to IETF contributions submitted and IETF RFCs/documents published after that date. Earlier documents remain governed by the rules applicable when they were contributed or published. Outside the standards process, TLP 5.0 grants copying, publication, display and distribution of full documents without modification; translations; and unmodified portions with attribution and required notices. It does not grant general modification/derivative rights outside the standards process. Code Components are separately available under the Revised BSD License.  
   https://trustee.ietf.org/documents/trust-legal-provisions/tlp-5/

4. **IETF Trust — successor transition.** The IPMC's official website says it is the successor to the IETF Trust and that the Trust transferred its assets in 2026, including rights in IETF documents. The former Trust site is retained as an archive. A November 2026 announcement says the Trust completed dissolution after transferring its assets and responsibilities to the IPMC. Historical TLP 1.0–5.0 documents remain relevant to the works published under those versions; new IPMC TLP 6.0 material is still labelled draft on the IPMC site.  
   https://www.ietf-ipm.org/  
   https://mailarchive.ietf.org/arch/msg/ietf-announce/JUb1qnbfdrhoggEkKEtbIyJbJK0/

5. **RFC 5378 / BCP 78.** RFC 5378 describes inbound rights granted by contributors to the IETF and is a key part of the IETF copyright framework. It retains author copyright while requiring contributors to grant specified rights to the IETF rights steward.  
   https://www.rfc-editor.org/rfc/rfc5378.html

6. **RFC Editor — RFC 5378 information page.** Confirms RFC 5378's BCP 78 status, November 2008 publication date, and that it obsoletes RFCs 3978 and 4748.  
   https://www.rfc-editor.org/info/rfc5378/

## Rights analysis

- **IETF-stream RFCs/documents published after 25 March 2015:** TLP 5.0 permits copying and distributing the full unmodified document for any purpose. Unmodified portions may be copied/distributed with clear attribution identifying IETF and the RFC/document, and with all required legends/notices where substantial portions or more than one-fifth of text are reproduced. General modification and derivative rights outside the standards process are not granted.
- **IETF-stream documents from 10 November 2008 through 24 March 2015:** Governed by the earlier TLP version effective at publication/submission, not TLP 5.0. The IETF FAQ says whole RFC reproduction is allowed, but modified extracts generally require permission from original authors outside the standards process. Verify the applicable historical notice and policy.
- **Pre-10 November 2008 material:** Legacy copyright rules apply. The TLP 5.0 document specifically identifies pre-5378 material whose rights may not have been granted to the Trust; some rights may only be available from original authors. Hold pending exact rights-chain evidence.
- **RFCs and contributions from alternate streams:** IAB, IRTF, Independent Submission and Editorial streams have their own managers and adoption dates/terms. Do not assume every RFC is governed identically. Verify the stream, publication date and exact copyright/rights notice.
- **IETF IPMC transition:** The IPMC is now successor to the former Trust and holds transferred assets. Old RFC notices and TLP references remain historically valid for the publication date; current TLP 6.0 is still presented as draft on the IPMC website, with no officially set cut-over date. Do not replace a document's applicable historical TLP with a draft.
- **LLM training and text/data mining:** HOLD. TLP 5.0 expressly allows specified copying/distribution, but does not expressly mention TDM, ML training, tokenisation, dataset transformations, model weights or model distribution. The distinction between internal processing for training and prohibited modifications/derivative publication needs legal interpretation. A licence to reproduce an unmodified RFC is not automatically a licence to create and distribute modified extracts or derived corpora.
- **Model weights and downstream outputs:** HOLD. The reviewed provisions do not determine whether model weights or outputs are derivatives of RFC text. Do not assume they are or are not.
- **Code Components:** Separate Revised BSD License for qualifying code components in IETF documents published on/after 10 November 2008, subject to required notices and any applicable exceptions. Do not mix code examples, protocol registries or machine-readable snippets into the prose pool without a separate code-data audit.
- **Copyright and authorship:** Original authors generally retain copyright unless explicitly transferred; employers may hold rights for works made within employment. The IETF rights steward has rights granted by contributors and may hold a joint interest in collective RFC material. Preserve authors, employer/rights-holder clues and the exact document notice.
- **Special legends and pre-5378 material:** Some contributions carry no-modification or pre-5378 material legends. Such items are HOLD or EXCLUDE from transformed training corpora unless the exact rights grant is resolved.
- **Patent and implementation rights:** Copyright permission does not grant patent rights. The IETF legal provisions expressly exclude patent licences. This is a separate implementation risk, not a training-text licence.
- **Attribution and corpus integrity:** Preserve RFC number, title, stream, publication date, version/status, authors/editors, source URI, copyright year, applicable TLP version, exact legends, code-component boundaries and any superseding/obsoleting RFCs. Never merge draft and final versions without lineage.
- **Privacy and non-public material:** Use only public RFCs and documents. Exclude mailing-list messages, meeting recordings, private submissions, participant data and non-public drafts unless a separate lawful basis and licence are established.

## Candidate handling rules

1. Use the RFC Series as a high-value discovery source for networking, protocols and Internet-architecture prose.
2. Before considering any RFC, identify its stream, publication date, exact copyright notice, applicable TLP version, special legends, author/rights-holder and supersession status.
3. Hold full-text training until legal review determines whether the exact permitted copying/distribution rights cover the planned ingestion, preprocessing and training transformations despite the no-general-derivatives restriction.
4. Keep prose separate from Code Components, registries, test vectors, protocol examples, machine-readable data and other structured artifacts; assess code under its separate BSD licence.
5. Treat pre-2015, pre-2008, alternate-stream and special-legend documents as separate rights classes.
6. Retain full attribution and required notices in the manifest and any permitted copies.
7. Do not treat the draft IPMC TLP 6.0 as operative; re-check its adoption status and effective date before any future separately authorised acquisition.
8. No licence request, author contact, account action, terms acceptance, download or content acquisition is implied by this audit.

## Final disposition

| Material class | Disposition | Reason |
|---|---|---|
| IETF-stream RFCs published after 25 March 2015 under TLP 5.0 | HIGH-PRIORITY CONDITIONAL discovery; HOLD training | Full unmodified reproduction allowed; no general derivative right outside standards process |
| IETF RFC text for LLM training | HOLD | TLP does not expressly address TDM, training transformations or model weights |
| RFCs published 10 Nov 2008–24 Mar 2015 | HOLD pending historical policy review | Earlier TLP version applies |
| RFCs and contributions before 10 Nov 2008 | HOLD / EXCLUDE | Legacy rights; pre-5378 material may lack sufficient grants |
| IAB, IRTF, Independent Submission and Editorial stream documents | HOLD pending stream-specific terms | Separate stream managers and adoption dates |
| Clearly identified Code Components | CONDITIONAL separate software corpus | Revised BSD License and notice requirements apply to qualifying documents |
| No-modification/pre-5378 legends and embedded third-party text | EXCLUDE / HOLD | Additional rights may be absent |
| Draft IPMC TLP 6.0 | Not operative; monitor only | Official IPMC page still identifies drafts and no formally set cut-over |
| RFC metadata and indexes | HOLD as separate metadata class | Reviewed content licences do not by themselves settle all metadata fields |

## Acquisition and processing status

No RFC corpus export, bulk file, RFC text sample, Internet-Draft, code component, API response or dataset was downloaded, queried or processed. No account creation, contact, author permission request, licence request, licence acceptance, acquisition, tokenisation, source approval or split assignment occurred. No source has been approved for training.

No model, tokenizer, training, evaluation, application, infrastructure or paid-service changes were made. Documentation-only research; no local tests run.

## Sources

- https://www.ietf-ipm.org/
- https://www.ietf-ipm.org/tlp/
- https://www.ietf-ipm.org/faq/
- https://trustee.ietf.org/documents/trust-legal-provisions/tlp-5/
- https://mailarchive.ietf.org/arch/msg/ietf-announce/JUb1qnbfdrhoggEkKEtbIyJbJK0/
- https://www.rfc-editor.org/rfc/rfc5378.html
- https://www.rfc-editor.org/info/rfc5378/


## Successor IPMC FAQ and archived Trust policy cross-check — 2027-01-02

A fresh read of the successor IETF IPMC FAQ and the former IETF Trust's archived policy index confirms the existing conservative disposition and adds useful provenance about which policy page is current versus historical:

- The current IPMC FAQ says original RFC authors generally retain copyright unless rights are explicitly transferred; whole-RFC reproduction is allowed and encouraged; modified non-code extracts outside the standards process require permission from the original authors; and qualifying Code Components are separately licensed under the Revised BSD License. It expressly says not all RFCs originate in the IETF stream and cautions that alternate-stream and pre-IETF cases may need independent review.
- The current IPMC TLP page still says it contains TLP 6.0 drafts, and that the proposed 1 December 2026 cut-over is only a working date that has not officially been set. As of this 2 January 2027 check, do not infer that TLP 6.0 became operative merely because the proposed date has passed.
- The former Trust website now states that it transferred its responsibilities and assets to the IPMC and remains for historical purposes. Its archived TLP index still lists corrected TLP 5.0 with an effective date of 25 March 2015 and no obsolescence date in that archive table. Read this as historical-policy provenance, not as evidence that the old Trust remains the current rights steward.
- The IPMC FAQ describes RFC 5378 as the inbound contributor-rights policy and the TLP as the outbound licence framework; RFC 8721 supplies community guidance to the rights steward. These should not be collapsed into a single generic open licence.

The result is unchanged: TLP 5.0's specified outside-process grant covers full unmodified reproduction, translations and attributed/noticed unmodified portions, but not general modification/derivative works outside the standards process. The FAQ's whole-RFC reproduction permission is not an express grant for a corpus pipeline that segments, normalises, tokenises or otherwise transforms text, nor does it resolve model-weight or output status. Keep all RFC prose on HOLD for training pending legal review of the exact stream, date, notice, transformations and distribution plan. Code Components remain a separate Revised BSD class with required notices. No RFC content, metadata, Internet-Draft or code component was downloaded or sampled.

Official pages rechecked:
- https://www.ietf-ipm.org/faq/
- https://www.ietf-ipm.org/tlp/
- https://trustee.ietf.org/documents/trust-legal-provisions/
- https://trustee.ietf.org/documents/trust-legal-provisions/tlp-5/
