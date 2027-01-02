# UK Centre for Environmental Data Analysis (CEDA) archive rights audit — 2027-01-01

## Scope and disposition

**CONDITIONAL — high-priority atmosphere, climate, Earth-observation and solar/space-physics structured-data source, but only for exact records whose catalogue licence permits commercial reuse.** CEDA is an NERC Environmental Data Service centre operated by the Science and Technology Facilities Council (STFC). Its archive contains NERC-funded data, non-NERC research data, third-party holdings, and material supplied under specific provider licences. CEDA explicitly states that each dataset has its own usage licence; access type (public, registered, restricted or embargoed) is not the same as permission to reuse the data.

The strongest route is an exact dataset with an explicit OGL v3.0 or another compatible commercial-capable licence in its catalogue record. Registered access may be used for usage-statistics purposes even where the data are open; conversely, publicly discoverable or downloadable data may still have a restrictive licence. Met Office, ECMWF and other third-party datasets can remain restricted under provider terms.

## Dataset-specific licences and access classes

CEDA's Data Access guidance separates three broad access classes: unrestricted (no login required), registered access (login required, often for anonymised usage statistics or provider reporting), and restricted/embargoed access (limited user groups, authorisation or a specified embargo period). Some data are available only offline or by request. CEDA's newer Data Catalogue guidance enumerates seven access states, including unrestricted, registered, embargoed, authorised-only, request-only, permanently unavailable and no-access records.

CEDA warns that access types are not the same as permitted use. The licence for the exact dataset must be consulted. The catalogue record contains the licence/Use Constraints and links to any access application. A registered user account is for an individual only and must not be shared; access to a restricted dataset is only for the purpose authorised by its licence/application. No account or access request was made.

Disposition: **CONDITIONAL by exact record** only where the catalogue licence explicitly permits commercial use and onward reuse. HOLD records with CUGL, RUGL, RUNCGL, bespoke or unclear terms until the complete current licence is read. EXCLUDE records limited to non-commercial, academic-only, specific project, no-redistribution or other incompatible uses.

## CEDA generic licences and third-party rights

CEDA publishes a library of generic and specific licences. The generic licence set includes the Open Government Licence, UK Non-Commercial Open Government Licence, Closed-Use General Licence (CUGL), and restricted/embargoed variants. The CUGL is described as permissive for a wide range of reuse but differs from open licences because onward sharing of the resource is not allowed. A licence's name or the fact that a dataset is in the CEDA archive is not sufficient; the exact licence version and record scope must be verified.

CEDA's archive terms state that depositors confirm they own the data or have the right to deposit it. Ownership remains with the data creator; NERC reserves the right to store the data and make it available under appropriate conditions of use. Catalogue descriptions are freely available for any purpose, but that metadata permission does not grant rights in the underlying data files. CEDA may retain a tombstone metadata record if data are withdrawn.

CEDA's access guidance identifies Met Office and ECMWF holdings as examples of third-party data that remain restricted under their own licences. Its Earth-observation holdings also include multiple mission/provider datasets, including ESA and EUMETSAT missions, airborne surveys and partner programmes. Exact provider rights, source attribution, embargo, redistribution and commercial-use terms must be preserved.

## Curation, deposit and data products

CEDA accepts atmospheric and Earth-observation data, including instrumental, satellite, aircraft, observation, analysis and model datasets. Its deposit FAQ distinguishes reference deposits (discoverable/downloadable evidence supporting a peer-reviewed publication, with usability issues left to the user) from reusable deposits intended for broader community reuse. A dataset's curation level is not a licence grant.

CEDA's curation framework distinguishes Reference, Structured and Interoperable levels. Each can be discoverable and DOI-able, but expected reuse and preparation vary. A DOI or catalogue entry establishes discoverability/citation, not commercial rights. Preserve the exact data files, DOI, version, curation level, provenance, methods, units, software/instrument details, quality controls and all licence metadata.

CEDA's Web Download Service supports file browsing, single/multiple downloads and NetCDF viewing/subsetting, including OPeNDAP-based access from analysis scripts. Technical ability to retrieve or subset files does not alter the licence or access conditions. CEDA access tokens act on behalf of an authorised account and cannot bypass the dataset's restrictions; no token or account was requested or created.

## Environmental and Earth-observation data risks

Atmospheric, climate and Earth-observation datasets may contain third-party satellite imagery, commercial sensor data, model outputs, aircraft survey records, site/location data and derived products. Some are restricted because the data provider retains ownership or because access is tied to a specific research project or institution. The exact dataset record and licence determine whether commercial reuse, adaptation, redistribution and model training are permitted.

Screen for personal data, sensitive locations, infrastructure/operational detail, third-party imagery, provider restrictions, embargoes, restricted user groups and any licence conditions tied to the access application. Preserve the exact public release, licence, source metadata, time/space coverage, resolution, units, calibration, processing history and quality flags.

## Candidate classes

| Class | Disposition | Gate |
|---|---|---|
| CEDA dataset with explicit OGL v3.0 or other commercial-capable open licence | **CONDITIONAL — high-priority structured-data candidate** | Verify exact catalogue record, licence/version, provider authority, attribution and third-party components. |
| Dataset with registered access but explicit open commercial licence | **CONDITIONAL by record** | Registration for usage metrics is not itself a reuse restriction; still follow exact licence and account terms. |
| Dataset under CUGL (no onward sharing) | **EXCLUDE under current project policy** | A model-training corpus and distributed weights may involve onward sharing; no open redistribution grant. |
| Dataset under RUNCGL/UK Non-Commercial OGL or other non-commercial licence | **EXCLUDE** | Not compatible with commercial-capable corpus policy. |
| Met Office, ECMWF or other provider-restricted datasets | **HOLD/EXCLUDE** | Exact provider licence may limit access, purpose, commercial use or onward sharing. |
| Embargoed, authorised-only or request-only dataset | **HOLD** | No access/permission request authorised; wait for public release or separate compatible grant. |
| Reference-only deposit | **HOLD** | Publication reference/downloadability does not establish reuse rights or curation suitability. |
| Catalogue metadata and DOI records | **CONDITIONAL for metadata only** | Metadata may be freely reused, but this does not grant rights in the underlying data. |

## Inventory and operational evidence

CEDA provides public and restricted catalogue listings, a data download service and specialist discovery tools for Earth observation and airborne data. The reviewed pages do not establish a current count of datasets with explicit commercial-capable OGL, a complete rights-cleared corpus inventory, corpus size or token count. CEDA's archive is primarily structured scientific data, not a ready-made English narrative corpus.

For any future approved pilot, preserve CEDA catalogue ID, DOI, title, abstract, data creator/owner, provider, funder, exact licence/version/URL, access class, commercial-use flag, redistribution/adaptation conditions, attribution, embargo dates, access application terms, format/schema, curation level, collection method, instrument/satellite/mission, units, spatial/temporal coverage, resolution, calibration, processing history, quality flags and withdrawal/tombstone status.

## Recommendation

Retain CEDA as a **CONDITIONAL high-priority structured-data source**:
1. Consider only exact catalogue records with an explicit OGL v3.0 or compatible commercial-capable licence.
2. Keep access class and licence as separate fields; registered access does not automatically mean non-commercial, and public access does not automatically mean open reuse.
3. Exclude CUGL/no-onward-sharing and non-commercial licences from the current commercial-capable corpus.
4. Hold Met Office, ECMWF and other provider-restricted datasets unless the exact licence grants the proposed commercial use, adaptation and downstream model rights.
5. Treat free catalogue metadata/DOIs as discovery metadata only; they do not license the underlying data.

This audit is preliminary rights screening, not legal advice or final clearance. Compatibility with model training, model weights/checkpoints and downstream distribution still requires qualified legal review.

## Official sources reviewed

- CEDA — Data Access: public and restricted data: https://help.ceda.ac.uk/article/98-accessing-data
- CEDA — Data Catalogue and seven access types: https://help.ceda.ac.uk/article/137-ceda-data-catalogue
- CEDA — Archive Terms and Conditions: https://help.ceda.ac.uk/article/4640-ceda-archive-terms-and-conditions
- CEDA — Generic and specific licence library: https://artefacts.ceda.ac.uk/licences/00licences_readme.html
- CEDA — CEDA Archive account: https://help.ceda.ac.uk/article/39-ceda-account
- CEDA — Depositing data FAQs: https://help.ceda.ac.uk/article/4661-depositing-data-faqs
- CEDA — Levels of Data Curation: https://help.ceda.ac.uk/article/4691-levels-of-data-curation
- CEDA — CEDA Archive Web Download Service: https://help.ceda.ac.uk/article/4431-ceda-archive-web-download-and-services
- CEDA — Data citation: https://help.ceda.ac.uk/article/102-data-citation
- CEDA — Earth Observation data: https://help.ceda.ac.uk/article/4562-eo-data-at-ceda
- CEDA — Dataset authorisation info: https://help.ceda.ac.uk/article/4367-dataset-authorisation-info
- CEDA — Policies: https://help.ceda.ac.uk/article/3846-policies

## Acquisition and processing status

No CEDA account, registration, catalogue search/export, API/token, dataset request, access application, download, sample, contact, permission request, licence acceptance, acquisition, processing, approval or split assignment occurred. No training, evaluation, model, tokenizer, application or infrastructure changes were made.