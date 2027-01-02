# UK Marine Management Organisation (MMO) evidence publications and data rights audit — 2027-01-01

## Scope and disposition

**CONDITIONAL — high-priority UK marine-policy, fisheries and environmental-science text candidate**, restricted to individually verified MMO publications whose copyright page expressly grants reuse under the Open Government Licence (OGL), with logos and identified third-party material excluded. The MMO evidence programme is a mixed commissioning and partnership portfolio: some reports are prepared by external consultancies, universities or specialist organisations. A project register entry, publication on GOV.UK, MMO funding or evidence-base status is not sufficient by itself; retain the exact publication-level rights notice and contributor/third-party exclusions.

MMO's current evidence projects register was updated 27 November 2026 and spans ongoing work and completed projects from 2012 onward. The broader evidence page states that evidence reports are published online. This provides a useful discovery surface, but not a rights-cleared bulk corpus.

## Publication-level rights evidence

Reviewed MMO reports from multiple years carry explicit publication-level notices allowing reuse (excluding logos) under OGL. Examples include:
- *Use of Beneficial Dredged Materials in the South Inshore and South Offshore Marine Plan Areas* (2014), which identifies MMO copyright, permits OGL reuse excluding logos, requires accurate/non-misleading reuse, source-publication title and MMO copyright acknowledgement, and says identified third-party material requires permission from its rights holder.
- *Evidence Supporting the Use of Environmental Remediation to Improve Water Quality in the South Marine Plan Areas* (2016), with equivalent OGL/third-party terms.
- *Review of Marine Planning Evaluations* (MMO1332, 2025), whose copyright page applies OGL to the publication excluding logos and identifies ICF Consulting Services Ltd as the report preparer. Its disclaimer notes that the MMO evidence base contains work carried out by MMO and external experts and that the report does not necessarily express MMO's views.

The examples support a strong candidate route for exact OGL-noticed MMO reports, including commissioned work where the publication itself carries an OGL grant. They do not support a blanket assumption that all reports, appendices, partner outputs, datasets or underlying research material are covered. Where an external firm or university prepared the report, preserve the report's explicit OGL statement but separately identify third-party figures, maps, photographs, survey instruments, proprietary datasets and quotations. Do not infer rights over the contractor's other outputs or source materials from the licence on the final MMO report.

## Evidence register and partner projects

The Evidence and MMO page says that all MMO evidence reports are published online and provides the strategy, evidence requirements, evidence projects register, partnership projects published elsewhere and quality-assurance process. The register (updated 27 November 2026) lists projects by status and completion year; where a report link is absent, it directs users to contact the evidence team. The separate partnership register (updated 9 July 2026) identifies projects led by universities and partner bodies and may link to reports hosted outside GOV.UK.

Treat these surfaces as discovery metadata, not licence evidence:
- **MMO-led report with explicit OGL notice:** CONDITIONAL, item-level.
- **Partnership report published elsewhere:** HOLD until the actual publisher/copyright holder and licence on the report are verified; partner support or MMO involvement does not transfer ownership.
- **Ongoing project, project summary or missing report link:** metadata only; do not treat the summary as the final report or assume a future report will carry OGL.
- **External research outputs, source papers and referenced studies:** each source retains its own rights. The OGL on an MMO synthesis does not relicense quoted or cited works.

## Structured data, geospatial and regulatory records

The MMO Master Data Register is described as an internal data-management tool supporting business, regulatory and decision-making functions; it contains information from a wide variety of public and commercial sources. A public catalogue record carrying OGL does not make every underlying source or product reusable. The older data.gov.uk Evidence Project Register record (last updated 21 April 2016) is an OGL-licensed register with a CSV resource, but it is stale and marked not planned for updates. It must not be used as a current inventory of all evidence reports.

Marine licensing, fisheries, vessel activity, enforcement, protected-area and spatial records are separate structured-data classes. Individual records may include third-party data, commercial confidentiality, personal data or operationally sensitive information. Dataset-level OGL and metadata must be checked, including exact extract date, geography, schema, attribution and lineage. Do not merge structured records into the prose corpus by default.

## Candidate classes

| Class | Disposition | Gate |
|---|---|---|
| MMO reports with exact publication-level OGL notice | **CONDITIONAL** | Verify copyright page, publication ID, date, exact attribution, accuracy/non-misleading conditions, and exclusions. |
| Externally prepared reports carrying explicit MMO OGL notice | **CONDITIONAL by exact publication** | Retain the report-level grant but exclude separately credited third-party material; do not extend rights to source data, other contractor work or partner outputs. |
| Partnership reports hosted/published by universities or other organisations | **HOLD pending publisher-level rights** | Verify exact report licence and rights holder at the external publication; MMO participation or funding is not enough. |
| Evidence register, project summaries and metadata | **CONDITIONAL as metadata only where exact OGL applies** | Preserve last-updated date, project ID/status and source; stale register snapshots must not be mistaken for current complete inventories. |
| Research papers, cited sources, survey instruments and underlying datasets | **HOLD/EXCLUDE by component** | Verify independent rights, privacy, confidentiality and any participant consent restrictions. |
| Marine licensing/fisheries/geospatial/regulatory datasets | **Separate structured-data track** | Exact dataset licence, source lineage, date, geography, personal/commercial/operational disclosure checks. |
| Logos, maps, photographs and other third-party content | **EXCLUDE/HOLD by component** | Explicit OGL notices exclude logos and identify third-party material as requiring separate rights-holder permission. |

## Inventory and operational evidence

The current evidence register is an HTML publication organised by project status and completion year, and the evidence page links to project registers and partnership projects. The reviewed material did not establish a stable bulk full-text export, a complete machine-readable report inventory with item-level rights, a complete English-only snapshot, or reliable corpus/token counts. Some ongoing or completed projects have no report link and require a separate enquiry; no enquiry was made.

For any future approved pilot, preserve: MMO project ID; report title; publication/version/date; authors and preparer organisation; MMO lead/partner/funder role; exact copyright holder; full OGL notice/version and attribution; disclaimer and citation statement; report URL and file hash; language; third-party page/figure/table/map/photo credits; source datasets and licences; appendices/supplements; correction/supersession state; and privacy/confidentiality review.

## Recommendation

Retain MMO as a **CONDITIONAL high-priority source** for exact OGL-noticed evidence reports and explanatory publications. Start with self-contained reports whose own copyright page clearly grants OGL and identifies MMO copyright. Do not harvest the evidence register as if it were a licensed corpus, include partnership reports without checking their actual publisher's terms, or inherit third-party research and source-data rights from the final report. Keep marine licensing, fisheries, geospatial and other structured datasets separate. OGL suitability for model training, model weights/checkpoints and downstream distribution still requires qualified legal review; this audit is preliminary screening, not legal advice or final clearance.

## Official sources reviewed

- MMO — Evidence and the Marine Management Organisation: https://www.gov.uk/government/publications/evidence-and-the-marine-management-organisation-mmo
- MMO — Evidence projects register (updated 27 November 2026): https://www.gov.uk/government/publications/evidence-and-the-marine-management-organisation-mmo/evidence-projects-register
- MMO — Partnership projects published elsewhere (updated 9 July 2026): https://www.gov.uk/government/publications/evidence-and-the-marine-management-organisation-mmo/partnership-projects-published-elsewhere
- MMO — Evidence Project Register dataset (data.gov.uk; last updated 21 April 2016): https://www.data.gov.uk/dataset/03c5b260-19d8-45e9-a7dd-fc4e09df017e/marine-management-organisation-evidence-project-register
- MMO — Master Data Register: https://www.gov.uk/government/publications/master-data-register
- Example 2014 OGL report: https://assets.publishing.service.gov.uk/government/uploads/system/uploads/attachment_data/file/358069/MMO_1073_Beneficial_Use_Final.pdf
- Example 2016 OGL report: https://www.gov.uk/government/uploads/system/uploads/attachment_data/file/500275/Evidence_Supporting_the_Use_of_Environmental_Remediation_to_Improve_Water_Quality_in_the_South_Marine_Plan_Areas_report__1105_.pdf
- Example 2025 OGL report (MMO1332): https://assets.publishing.service.gov.uk/media/69133dad7a0ccd6a3aad7f7e/MMO1332_Review_of_Marine_Planning_Evaluations._Final_Report.pdf
- MMO — Marine Management Organisation: https://www.legislation.gov.uk/ukpga/2009/23/section/24

## Acquisition and processing status

No MMO account, API call, register export, report/PDF/HTML download, dataset download, sample, contact, permission request, licence acceptance, acquisition, processing, approval or split assignment occurred. No training, evaluation, model, tokenizer, application or infrastructure changes were made.
