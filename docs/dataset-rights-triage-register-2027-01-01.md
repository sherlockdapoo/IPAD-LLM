# Dataset rights triage register

**As of:** 2027-01-01  
**Coverage:** New rights audits, sections 282–357, across code, mathematics, instruction/chat, preference, tool-use and agent-benchmark corpora.  
**Purpose:** Consolidate screening outcomes so future dataset work does not mistake a promising source, mirror licence tag or research note for acquisition approval.

> **Important:** Every status below is preliminary rights/provenance screening, not legal clearance or permission to acquire, process or train. No source in this register has been approved for acquisition or model use.

## Status definitions

- **CONDITIONAL/HOLD:** Potentially worth further review, but only after the listed source/record-level gates are resolved. No rows are approved.
- **HOLD:** Rights, provenance, consent, split or other material evidence is missing or conflicting. Do not acquire or use yet.
- **EXCLUDE:** The reviewed terms conflict with the current commercial-training-compatible project policy or the source has a material restriction that makes it unsuitable under current requirements.
- **Purpose-limited:** Even if rights are later cleared, the source is limited to a specific future purpose (for example, protected evaluation or preference modelling) and is not baseline pretraining data.

## Code corpora and programming benchmarks

| Section | Source | Screening status | Main unresolved gate / allowed scope if resolved |
|---:|---|---|---|
| 282 | CodeSearchNet | CONDITIONAL/HOLD | Verify each source repository/file licence from the per-language licence metadata; allow only individually traceable, compatible records; split by repository and protect official test data. |
| 283 | MBPP | HOLD | Original dataset-content grant for crowd-sourced problems, solutions and tests is unclear; reconcile secondary CC BY 4.0 metadata; protect test and few-shot task IDs. |
| 284 | APPS | HOLD | Resolve problem/solution/test rights against each upstream source URL and platform; protect all 5,000 test rows. |
| 285 | DS-1000 | HOLD | Resolve Stack Overflow source rights/terms; protect all 1,000 benchmark items from training and tokenizer fitting. |
| 286 | CommitPackFT | CONDITIONAL/HOLD | Verify each repository licence at the exact commit, embedded third-party files and commit-message provenance; exclude unknown/incompatible rows and split by repository. |
| 287 | CodeAlpaca 20K | HOLD | Resolve original dataset-content grant, generated-output terms and conflicting Apache/CC BY 4.0 mirror metadata. |
| 288 | Magicoder OSS-Instruct-75K | CONDITIONAL/HOLD | Trace each StarCoderData/The Stack seed snippet to repository/file/commit/licence; verify removal propagation and generated-output provenance. |
| 289 | Magicoder-Evol-Instruct-110K / Evol-CodeAlpaca-v1 | HOLD | Establish complete upstream task/output rights and generation lineage; decontamination is not a licence. |
| 290 | CodeFeedback-Filtered-Instruction | HOLD | Reconcile rights across four upstream sources, including ShareGPT and synthetic responses; retain parent/source IDs. |
| 291 | WizardCoder resources | EXCLUDE | Official project disclaimer restricts associated resources to academic research and prohibits commercial use. |

## Mathematical reasoning and math-instruction corpora

| Section | Source | Screening status | Main unresolved gate / allowed scope if resolved |
|---:|---|---|---|
| 292 | NuminaMath-CoT | HOLD | Resolve version-specific Apache/CC BY-NC metadata history and rights for exam PDFs, forums, contest questions, translations and derivative datasets; reconcile 14-row count discrepancy; protect test rows. |
| 293 | MetaMathQA | CONDITIONAL/HOLD | A GSM8K-only subset may be reconsidered after row-level provenance; MATH-derived records remain HOLD; preserve original source splits. |
| 294 | OpenMathInstruct-1 | CONDITIONAL/HOLD | NVIDIA License is commercial-use compatible subject to its conditions, but GSM8K/MATH source rights remain a gate; consider only a verified GSM8K-only subset after approval. |
| 295 | Orca-Math Word Problems 200K | CONDITIONAL/HOLD | Verify Lila and DMath seed-question rights and exact generation provenance; check overlap with other math datasets. |
| 296 | PRM800K | HOLD | Establish dataset-content and annotator-data rights; review labeler metadata; preserve the special 500-problem held-out boundary and the 4,500 MATH-test-to-train mapping. |
| 297 | MathInstruct / MAmmoTH | HOLD | Reconcile all 13 component sources; exclude CAMEL Math; keep GSM8K-RFT and unlisted components on HOLD; preserve per-row source labels. |
| 298 | CAMEL Math | EXCLUDE | CC BY-NC 4.0 and research-only gate conflict with current commercial-training-compatible policy. |
| 299 | MathQA | CONDITIONAL/HOLD | Train-only candidate after AQuA-RAT source rights are verified; preserve 29,837/4,475/2,985 train/validation/test boundaries. |
| 300 | TheoremQA | CONDITIONAL/HOLD — evaluation only | Verify rights for theorem text and images; protect the complete 800-row test benchmark; no training/tokenizer use. |
| 301 | NumGLUE | CONDITIONAL/HOLD — evaluation only | Verify each upstream task/source licence and preserve original eight-task split mappings; no training until cleared. |

## Instruction mixtures and chat corpora

| Section | Source | Screening status | Main unresolved gate / allowed scope if resolved |
|---:|---|---|---|
| 302 | UltraChat 200K | CONDITIONAL/HOLD | Verify ChatGPT-generated output rights and original release terms; preserve all four SFT/generation train/test splits. |
| 303 | OpenHermes 2.5 | HOLD | Reconcile a large mixed-source collection; exclude non-commercial/academic-only components and keep missing-source/licence records on HOLD. |
| 304 | SlimOrca | HOLD | Resolve FLAN component licences, GPT-4 generation terms and record-level source lineage. |
| 305 | Tulu V2 SFT Mixture | HOLD | ODC-BY does not override component licences; exclude CC BY-NC/NC-SA, keep unlicensed sources on HOLD, and verify all other components. |
| 306 | LMSYS-Chat-1M | EXCLUDE | Gated agreement is non-transferable/non-sublicensable and restricts dataset transfer; real-user privacy and deletion obligations conflict with current reproducible/distributable workflow. No gated access. |
| 307 | Airoboros 2.2 | HOLD | Resolve GPT-4 API terms concerning competing models, web-scraped source rights and broader benchmark contamination. |
| 308 | GPT4-LLM / GPT4-LLM-Cleaned | EXCLUDE | Original data is CC BY-NC 4.0 and research-only; cleaned mirrors inherit source restrictions. |
| 309 | LIMA | EXCLUDE | CC BY-NC-SA or stricter inherited source terms conflict with current policy. |
| 310 | Glaive Code Assistant | CONDITIONAL/HOLD | Verify Apache-2.0 covers dataset content and confirm generation/source provenance, quality and benchmark decontamination. |
| 311 | Open-Platypus | HOLD | Mixed source licences include non-commercial, missing and other terms; partial removal of about 200 benchmark-test questions is not comprehensive decontamination. |
| 312 | FLAN Collection / Open-Orca FLAN mirror | HOLD | Aggregate CC BY 4.0 label does not override the licences of individual FLAN tasks; Google's Apache licence covers repository code, not all task data. |
| 313 | OpenOrca | HOLD | MIT metadata does not clear FLAN component rights or GPT-3.5/GPT-4 output terms; dataset is unsplit. |
| 314 | ShareGPT Vicuna Unfiltered | HOLD | Third-party Apache-labelled re-upload does not establish contributor rights, consent, privacy clearance or deletion processes. |
| 315 | Unnatural Instructions | HOLD | Original MIT licence covers software/documentation, not clearly dataset content; reconcile source counts with mirror metadata. |
| 316 | WildChat-1M | HOLD | ODC-BY does not resolve real-user content rights, consent, privacy/re-identification risk or hashed-IP/location/request-header metadata. |
| 317 | Chatbot Arena Conversations | HOLD — prompt-only review; EXCLUDE model outputs | User prompts are CC BY 4.0 but require consent/privacy review; model outputs are CC BY-NC 4.0; no gated access. |
| 318 | UltraFeedback | HOLD | Reconcile six prompt-source licences and model-output terms; preserve source IDs, model versions and benchmark boundaries. |
| 319 | UltraFeedback Binarized Preferences Cleaned | HOLD | Derivative inherits upstream restrictions; targeted TruthfulQA/ShareGPT removal does not establish complete rights or decontamination. |

## Preference and reward-model corpora

| Section | Source | Screening status | Main unresolved gate / allowed scope if resolved |
|---:|---|---|---|
| 320 | HelpSteer | CONDITIONAL/HOLD — preference/reward modelling only | Verify CC BY 4.0 covers prompts, in-house model responses and annotations; preserve train/validation; not baseline pretraining. |
| 321 | HelpSteer2 | CONDITIONAL/HOLD — preference/reward modelling only | Verify CC BY 4.0 and resolve ShareGPT-derived prompt rights/consent; preserve train/validation/preference structures. |
| 322 | Nectar | EXCLUDE | Apache-2.0 declaration is expressly conditional on not competing with OpenAI; card also states non-commercial research-preview terms. |
| 323 | PKU-SafeRLHF | EXCLUDE | CC BY-NC 4.0 conflicts with current commercial-training-compatible policy. |
| 324 | Anthropic HH-RLHF | CONDITIONAL/HOLD — preference modelling only | Verify dataset rights; keep chosen/rejected preference data separate from SFT; do not use red-team transcripts for fine-tuning or preference modelling. |

## Project-wide gates before any acquisition

1. **Policy decision:** Confirm the project's intended commercial use and downstream distribution model; this determines which licences are compatible.
2. **Source-level rights:** For every candidate, retain authoritative licence text, source identity, version, attribution, applicable terms and evidence that the grant covers the actual dataset content.
3. **Record-level provenance:** Preserve parent dataset, source record ID, repository/file/commit where applicable, transformations, generation model/version and removal status.
4. **Split integrity:** Maintain separate train, train-validation, dev and final-held-out manifests. Benchmark prompts, answers, tests and source test splits must never leak into training or tokenizer fitting.
5. **Deduplication:** Detect exact and near-duplicate overlap across original datasets and all derivatives before any split assignment.
6. **Privacy and safety:** Real-user conversations and preference corpora require separate consent, minimisation, deletion-propagation and safety reviews; do not ingest them by default.
7. **Acquisition approval:** No download, access request, licence acceptance, permission request, processing, manifest assignment or training may occur until the user explicitly authorises the specific source and scope.

| 325 | Skywork Reward Preference 80K v0.1/v0.2 | HOLD — future reward-model research only | No dataset licence in reviewed cards; v0.1 has RewardBench overlap; v0.2 removes 4,957 pairs but still inherits HelpSteer2/OffsetBias/WildGuard/Magpie source restrictions. |
| 326 | OffsetBias | CONDITIONAL/HOLD — evaluator/reward-model use only | BSD-3-Clause tag, but prompt sources (Alpaca, UltraChat, Evol-Instruct, FLAN) and GPT-3.5/GPT-4/Claude 3 Opus output terms need review. |
| 327 | RewardBench | CONDITIONAL/HOLD — protected evaluation only | ODC-BY; review each upstream benchmark component; keep all raw/filtered prompts and answers outside training, tokenizer and synthetic-data paths. |


## Tool-use and agent benchmarks

| Section | Source | Screening status | Main unresolved gate / allowed scope if resolved |
|---:|---|---|---|
| 328 | ToolBench / ToolLLaMA | EXCLUDE pending written clarification | Research/educational-only statement conflicts with Apache-2.0 declaration; verify RapidAPI source rights and ChatGPT output terms; upstream issue #91 records unresolved clarification history. |
| 329 | API-Bank | HOLD | Hub README is only a 21-byte MIT metadata declaration; verify licence scope for dialogues, API schemas, examples and outputs; preserve training/evaluation boundaries. |
| 330 | SWE-bench Verified | HOLD — protected evaluation only | Official Hub card has no dataset licence; GitHub issue/PR text and contributor patches/tests are not automatically relicensed by project code MIT. Keep all 500 items and gold material out of training/tuning. |
| 331 | ToolAlpaca | CONDITIONAL/HOLD — future tool-use SFT only | Verify public-API catalogue rights and model-provider output terms; third-party mirror has 4,046 train + 68 test rows vs paper's 3,938 instances; protect evaluation data. |
| 332 | ToolQA | CONDITIONAL/HOLD — protected evaluation only | Apache-2.0 project declaration does not clear all embedded external corpora (flight, coffee, Yelp, Airbnb, GSM8K, DBLP, SciREX); keep benchmark questions/answers out of training. |
| 333 | ToolTalk samples | HOLD | Gated audio/text listing, licence tagged other; recording/participant consent, privacy/deletion controls and third-party content rights unresolved; no gated access. |
| 334 | ToolACE | CONDITIONAL/HOLD — future tool-use SFT only | Apache-2.0 card, 11,300 rows and 26,507-API pool; verify per-API provenance, third-party documentation rights and generation model/provider terms; only one train split. |
| 335 | Berkeley Function Calling Leaderboard (BFCL) | HOLD — protected evaluation only | Apache-2.0 card, but V2 Live includes real-world user-provided queries; require contributor notice/consent, partner agreements and privacy/deletion evidence; keep all versions out of training/tuning. |
| 336 | Δ-τ Bench | HOLD — protected evaluation only | 1,588 tasks (1,191 train / 397 test); linked MIT licence covers code but dataset-content licence is absent; preserve official split and reference trajectories. |
| 337 | τ-bench / τ²-bench / τ³-bench | CONDITIONAL/HOLD — protected evaluation only | Original τ-bench is MIT-licensed but marked outdated; version successors separately and preserve all benchmark tasks, policies, databases and trajectories outside training/tuning. |
| 338 | τ-bench-LILT | HOLD — gated evaluation only | MIT card but explicit access gate/non-redistribution condition and canary against pretraining; do not request access or accept terms without approval. |
| 339 | AgentSuite τ-bench trajectories | HOLD | 30 models × 165 tasks; no dataset licence declaration or provider-specific output-rights matrix; require provenance and provider-terms review. |

## Current outcome

- No source in sections 282–357 is approved for acquisition or training.
- No datasets or metadata were downloaded, copied, sampled, processed or assigned to any split.
- No access terms, gated agreements, licences or contracts were accepted.
- No permissions were requested and no payments made.
- No model, tokenizer, application, training configuration, evaluation material or infrastructure changed.


## UK and international museum research-text sources

| Section | Source | Screening status | Main unresolved gate / allowed scope if resolved |
|---:|---|---|---|
| 340 | Victoria and Albert Museum (V&A) website, collection text and APIs | HOLD / EXCLUDE absent express permission | Current website/API terms limit permitted reuse to non-commercial purposes and direct commercial API use to V&A Images; third-party rights remain separate. |
| 341 | British Museum Research Repository | CONDITIONAL by record/file; otherwise HOLD | Use only exact items/files carrying a compatible explicit licence; unlicensed items are all rights reserved and embargoed items are unavailable. |
| 342 | Getty Vocabularies AAT/TGN/ULAN | CONDITIONAL — high-priority terminology candidate | Current 2026 data designation is CC0; pin exact snapshot, preserve IDs/source references and contextual flags. Legacy ODC-By snapshots retain their own terms; CONA/IA future access remains unsettled. |



## UK museum, library and maritime collection text sources

| Section | Source | Screening status | Main unresolved gate / allowed scope if resolved |
|---:|---|---|---|
| 343 | Wellcome Collection digitised items and catalogue/API data | CONDITIONAL by exact item/field; EXCLUDE NC and subscription content | Verify item-level Public Domain/CC0/CC BY notice, source-work rights, privacy/sensitivity and takedown status; subscription resources are non-commercial research/private-study only. |
| 344 | National Museums Scotland (NMS) Public Task information and collections | CONDITIONAL only with exact compatible licence/written grant; otherwise HOLD | Commercial reuse applies to certain Public Task information, not automatically to all collection records or website content; identify creator, field scope and third-party/privacy restrictions. |
| 345 | Royal Museums Greenwich (RMG) collections and API | EXCLUDE CC BY-NC-ND material; HOLD other content/API | Collection records/images are non-commercial/no-derivatives where that licence is indicated; API access is subject to terms and is not a commercial training grant. |



## Multilingual web-crawl corpus sources

| Section | Source | Screening status | Main unresolved gate / allowed scope if resolved |
|---:|---|---|---|
| 346 | HPLT Monolingual Datasets 3.0 / HPLT Pool 4.0 | HOLD — not approved for training | v3 CC0 grant covers packaging, not underlying extracted text; source-work rights, PII/privacy, filtering and takedown propagation unresolved. v4 is a ~440 TiB raw research pool, not training-ready, and reviewed v4 page does not establish a training licence. |


## Additional multilingual web and parallel-text corpora

| Section | Source | Screening status | Main unresolved gate / allowed scope if resolved |
|---:|---|---|---|
| 347 | CC-100 | HOLD — not approved for training | HF card declares licence unknown; underlying Common Crawl source rights and terms apply; personal/sensitive information explicitly flagged; no record-level rights allowlist. |
| 348 | OPUS-100 | HOLD as aggregate | HF card declares licence unknown; mixed OPUS sources (including subtitles, software documentation and religious texts) require per-corpus/version rights and attribution; preserve train/dev/test and zero-shot boundaries. |


## Bounded CC0 sentence-text candidates

| Section | Source | Screening status | Main unresolved gate / allowed scope if resolved |
|---:|---|---|---|
| 349 | Tatoeba CC0-only sentence export | CONDITIONAL — high-priority bounded text candidate | CC0 SQL filters licence and emits ID/Lang/text/modified; `correctness > -1` is not quality review. `sentences.lang` nullable; export routes raw `\N`/empty Lang to `unknown` directory without rewriting row. API allows 3–4-char ISO 639-3 or exceptional codes; preserve raw values. `text` is `varbinary(1500)` (byte limit); `(text(767), lang)` is a non-unique index, not dedup enforcement. Strict UTF-8, exact/normalised duplicate reporting and source-ID retention required. Export omits owner/hash/creation/review metadata; community rules not systematically enforced. Pin bilingual terms and weekly correction/removal process. |


## Public-domain book collections and open textbooks

| Section | Source | Screening status | Main unresolved gate / allowed scope if resolved |
|---:|---|---|---|
| 350 | Standard Ebooks | CONDITIONAL per-work | Project's collection policy is based on US public-domain status; verify UK public-domain status for each original work and separately assess translations, annotations, illustrations and editorial contributions. |
| 351 | Project Gutenberg | HOLD | US public-domain status does not establish UK status; per-work rights, trademark/package terms and authorised bulk-access route need review. Main website restricts automated access. |
| 352 | OpenStax textbooks | EXCLUDE unless separate commercial grant | CC BY-NC-SA 4.0 NonCommercial restriction; obtain a separate written grant covering intended training/use/distribution before reconsideration. |


## UK Parliamentary records

| Section | Source | Screening status | Main unresolved gate / allowed scope if resolved |
|---:|---|---|---|
| 353 | UK Parliament OPL-labelled records / contemporary Hansard | HOLD | OPL v3.0 permits commercial adaptation with attribution, but excludes personal data and third-party rights Parliament cannot license; confirm exact record/dataset coverage and screen text, not just metadata. API access is not a licence. |
| 354 | Historic Hansard archive (1803 onward) | HOLD — do not assume OPL | Archive landing page states all Parliamentary copyrights are reserved; require explicit applicable licence or written permission for exact material and intended use. |


## UK statutory text and legal material

| Section | Source | Screening status | Main unresolved gate / allowed scope if resolved |
|---:|---|---|---|
| 355 | legislation.gov.uk statutory text | CONDITIONAL — high-priority structured-text candidate | Partial, multi-source corpus; OGL v3.0 except where otherwise stated; exclude or separately license EUR-Lex-derived and third-party material, exclude personal data, preserve Westlaw/BHO attributions, distinguish item/version/extent/language, account for historic OCR/PDF and Publication Log gaps. Official CLML schema README confirms the canonical S3 website hostname, but current availability, inventory and snapshot freshness remain unverified; historical alpha status is not proof of current operation. Bulk CLML's missing unapplied-effects metadata cannot be reconstructed mechanically from effects records, which are not amendment instructions. Publication Log has pre-5 July 2023 gaps; retain the stricter 1,500/5-minute planning ceiling until the API policy discrepancy is clarified. |


## Wikimedia text dumps

| Section | Source | Screening status | Main unresolved gate / allowed scope if resolved |
|---:|---|---|---|
| 356 | Wikipedia / Wikimedia project text dumps | HOLD | CC BY-SA 4.0/GFDL conditions, attribution and ShareAlike; obtain legal review of model training, weights, outputs and distribution before approval. Page-level imported text can have different licences. Confirm current January 2027 export format and User-Agent policy before acquisition. |


## EU legal documents

| Section | Source | Screening status | Main unresolved gate / allowed scope if resolved |
|---:|---|---|---|
| 357 | EUR-Lex EU legal documents, editorial content and metadata | CONDITIONAL — bounded multilingual legal-text candidate | Legal documents reusable commercially unless otherwise specified; CC BY 4.0 editorial/summaries/consolidated texts; CC0 metadata. Per-document special conditions, third-party/personal data and authoring-institution scope need screening. Bulk in-force legal-acts dump requires EU Login; no registration/download authorised. |

## USGS educational science text

| Section | Source | Screening status | Main unresolved gate / allowed scope if resolved |
|---:|---|---|---|
| 358 | USGS Water Science School explanatory article text | CONDITIONAL — bounded candidate | U.S. public-domain status applies to USGS-authored/produced information; page-level Public Domain notice inspected on an example article. Exclude or separately clear third-party media, outside-contributor lessons, staff likeness/voice and trademarked identifier. No complete inventory, bulk export, size or snapshot cadence established; UK territorial treatment needs review. |

| 359 | U.S. Government Accountability Office (GAO) reports | CONDITIONAL — high-priority long-form candidate | GAO expressly states products are uncopyrighted under U.S. law; UK/international and ML/downstream-weight scope unresolved. Limit to publicly released, unclassified GAO-authored report text; exclude third-party components, identifiable-person imagery, restricted products and other GAO genres. RSS is discovery only; GovInfo archive is historical/incomplete; no current complete bulk full-text route established. |

| 360 | UK National Audit Office (NAO) publications | HOLD — no corpus approved; conditional item-level OGL exceptions only | NAO-owned reports generally allow specified non-commercial reuse only; express/direct permission required for other/commercial use. Some exact publications carry Crown copyright/OGL v3.0; others carry NAO copyright. Parliamentary and third-party components need separate clearance; exclude personal data. No complete bulk full-text inventory established. |

| 361 | UK Climate Change Committee (CCC) publications | CONDITIONAL — high-priority bounded OGL text candidate | CCC site explicitly applies OGL v3.0 unless otherwise stated; excludes logos and photography, with all photography/images reserved. Third-party material and supplier-created supporting research/data need separate clearance. Restrict to verified CCC-authored text, preserve item/version/notice, and exclude personal data. No complete bulk full-text inventory established. |

| 362 | UK Office for Budget Responsibility (OBR) publications | CONDITIONAL — high-priority macroeconomic/public-finance text candidate | OBR expressly licenses website information under OGL except logos; recent reports carry Crown copyright/OGL v3.0 notices. Third-party and item-specific exclusions apply. Keep narrative and structured forecast data separate; preserve vintages, data cut-offs and outturn/estimate/forecast status. No complete bulk narrative export established. |


| 363 | IMF current policy/data terms (follow-up to section 96) | EXCLUDE publications; HOLD statistical data for training absent explicit ML permission | IMF's current policy expressly prohibits LLM training on IMF Content/Sites without explicit permission and prohibits automated bulk download without permission. Statistical data has a separate reuse clause but commercial reuse requires permission and general terms continue to apply; HOLD all IMF data for training absent explicit ML permission. Third-party material requires independent clearance. Follow-up is incorporated in docs/dataset-un-imf-wto-rights-audit-2027-01-01.md. |


| 364 | UK Health and Safety Executive (HSE) publications and research text | CONDITIONAL — high-priority bounded Crown/OGL candidate | Exact HSE-authored/Crown-owned items may be screened under OGL; HSE-led peer-reviewed articles require publisher-level CC BY verification. HSE Books' Law Poster suite and Accident Book are excluded; multimedia/consortium works, logos and third-party media are not cleared. Preserve item/version/rights evidence and review ML/weights scope. No complete bulk full-text inventory established. |


| 365 | UK Food Standards Agency (FSA) publications, research and data | CONDITIONAL — exact FSA/Crown/OGL narrative only; structured datasets separate | food.gov.uk material is Crown copyright unless otherwise stated; reviewed FSA publication examples carry OGL v3.0. Research and Evidence is not a blanket licence: third-party/contractor-owned reports require item-level rights. Keep Data Catalog datasets separate and screen privacy/confidentiality; exclude FSA/FHRS logos, imagery and third-party media. No complete bulk narrative inventory established. |


| 366 | UK Department for Transport (DfT) research, publications and transport text | CONDITIONAL — exact DfT-owned/Crown/OGL narrative; external research rights checked separately | DfT publication scheme expressly permits reuse of DfT content under OGL but is a class description, not a full item inventory; sensitive commercial/personal, security and legal-advice material excluded. DfT commissions external research and agencies publish their own research, so verify copyright ownership and each report notice. Keep STATS19/open transport datasets separate; only released open subset is a future structured-data candidate. |


| 367 | UK devolved executive publications and open-data rights | CONDITIONAL — exact authority/item Crown/OGL text; portals and mixed-rights platforms separate | Scottish Government and Welsh Government have OGL publication defaults with stated exceptions; NIO and NI Executive notices apply only to their own Crown material and preserve third-party rights. Hwb is mixed-rights/HOLD. OpenDataNI and Data about Scotland are separate dataset-level licensing surfaces, not blanket narrative licences. Verify department, item, language/version, attribution, third-party and privacy scope. |


| 368 | UK Environment Agency publications, research and environmental information | CONDITIONAL — exact Agency-authored/Crown narrative with item-level OGL; data/registers separate | Publication scheme is discovery/access, not a blanket licence. Defra DSP OGL default is subject to dataset metadata, supporting information, third-party rights and separate service terms. Conditional Licence registers may impose personal/internal, one-year or contract-only conditions; OGL excludes personal data. Keep structured environmental data separate; screen OS/Natural England/UKCEH/consultant components and commissioned reports. No complete bulk narrative inventory established. |


| 369 | UK Natural England publications and evidence-catalogue text | CONDITIONAL — exact publication-level OGL v3.0 text; maps, data and images separate | Access to Evidence catalogue includes commissioned studies and is not a blanket rights grant. Reviewed publication notices apply OGL v3.0 to text but reserve Natural England photographs for non-commercial use. Maps/data may be OGL, Non-Commercial Government Licence or bespoke according to exact record; discontinued Natural England Terms of Use references now map to Non-Commercial Government Licence. Screen contractor/co-author rights, bibliographies, annexes, third-party figures, OS/NERC/partner data and personal information. No complete bulk full-text inventory established. |


| 370 | UK Forest Research and Forestry Commission publications | CONDITIONAL — exact OGL-covered technical reports/guidance; journal, partner, imagery and datasets separate | Forest Research says most publications are OGL but excludes logos and third-party copyright, including trade-journal material. Crown Copyright page excludes logos/images and requires exact Forestry Commission attribution. Mixed catalogue includes journal articles, UKFS guidance, archive items and partner-funded outputs; check item/publisher/commissioning rights. Forestry spatial/statistical datasets are separate; data.gov.uk summary and detailed licence labels can conflict. No complete bulk full-text inventory established. |


| 371 | UK Met Office publications, data and National Meteorological Library/Archive | HOLD by default; CONDITIONAL only for exact OGL-licensed Met Office content | Website OGL v3.0 grant excludes underlying services, registered/Datapoint or other differently licensed content, paid products and third-party material; website terms prohibit automated copying except authorised APIs. Data classes are Open/OGL, Managed (research/standard/bespoke, possibly charged) and Internal. Library/Archive OGL applies to Met Office Crown material with distinct attribution, while other-publication content is private-study/non-commercial only; digital archive guide says private use. No corpus-wide licence; no bulk full-text inventory established. |


| 372 | UK Marine Management Organisation evidence publications and data | CONDITIONAL — exact MMO reports with publication-level OGL; partnerships and data separate | Multiple reports carry explicit OGL notices excluding logos and identified third-party material. MMO evidence register updated 27 Nov 2026 includes external/partner projects; catalogue presence/funding is not a licence. Partnership outputs require publisher-level rights review. Older data.gov.uk evidence register is stale (2016); Master Data Register is an internal management tool with mixed public/commercial sources. Marine licensing/fisheries/geospatial records need separate privacy, confidentiality and source-rights screening. No complete bulk full-text inventory established. |


| 373 | UK Cefas publications and marine-science data | CONDITIONAL — exact OGL v3.0 publications and Data Portal records; WaveNet segregated | Cefas Data Hub/Portal OGL v3.0 by default unless metadata says otherwise; commercial reuse permitted with detailed attribution, but personal data, third-party rights and other IP excluded. Oct 2026 CPP011 policy requires auditable exceptions, lineage, quality and sensitive-data controls. Publication terms vary: some OGL, some non-commercial-only (2013/2018 examples), journal/partner works require rights checks. WaveNet has OGL, non-commercial-only and visualisation-only classes. No complete rights-tagged full-text inventory established. |


| 374 | UK British Geological Survey (BGS) publications and geoscience data | HOLD by default; CONDITIONAL only for exact OpenGeoscience OGL records | BGS publications/general copyright permission is non-commercial only; commercial use requires prior written permission. OpenGeoscience has OGL, BGS Open, BGS Non-Commercial and BGS Viewer licences; exact product terms control. Non-Commercial licence allows AI analysis only for user's interpretation and prohibits third-party-accessible models/training without separate permission. Ordinary digital data licences explicitly prohibit AI/ML use, including reference training, absent express agreement/written authorisation. BGS Open Licence terms unverified. APIs not for whole-dataset bulk download. OS/third-party components separately screened. |


| 375 | UK Centre for Ecology & Hydrology (UKCEH) publications and environmental data | CONDITIONAL — exact EIDC OGL/CC BY records and individually licensed publications; standard click-through held | EIDC OGL v3 requires UKCEH attribution plus metadata copyright/DOI citations; deposit defaults OGL unless information product, third-party/contract constraints or depositor selects CC BY 4.0. Depositor must hold IPR. Standard click-through is personal/internal-use only, non-transferable, no data distribution, no sublicensing and no financial gain from derived products absent reseller agreement. Information products have product licences; NORA full-text does not equal open licence; confidential/contract reports require written approval. No complete rights-tagged full-text inventory. |


| 376 | UK Joint Nature Conservation Committee (JNCC) publications and biodiversity data | CONDITIONAL — exact JNCC datasets/reports with OGL v3.0 or compatible item-level licence | 2018 Open Data Policy is staff policy, not item licence; JNCC is not a Crown body. Exact dataset record, depositor authority, metadata, third-party lineage and attribution control. Report 764 (2024) and 2022–23 Annual Report carry OGL v3.0 except otherwise stated; third-party images/components need clearance. Ecological sensitivity (species/habitat/geological locations), personal/volunteer data and confidentiality are explicit risk gates. 2019 1,300+ dataset count is historical, not current. |


| 377 | Wales Natural Resources Wales (NRW) publications and environmental data | CONDITIONAL — exact NRW-authored OGL and record-level open data; sensitive/third-party held | NRW-authored webpages/documents OGL unless otherwise indicated; third-party hosted content excluded; logos restricted. DataMapWales open/OGL vs sensitive conditional licence. NBN Atlas Wales records require provider-level licence and ecological-resolution review. Third-party catalogue entries usually NRW internal-use only. Public-task statement excludes personal, third-party, FOI/EIR-exempt and non-public-task commercial information. No complete rights-tagged full-text inventory. |


| 378 | Scotland NatureScot publications and environmental data | HOLD by default; CONDITIONAL only for exact item-level open-licensed records | Official copyright pages conflict: 2025 current page limits website content to internal/personal, no commercial use; 2023 page says most information OGL. 2026 reuse page says spatial data/reports freely usable but no licence clarification. Exact metadata controls. Species at Risk database excludes for-profit commercial/revenue use. Sensitive species locations are deliberately generalised. OS/Bluesky/Getmapping/Oceanwise components need separate rights. |


| 379 | Scotland Scottish Environment Protection Agency (SEPA) publications and environmental data | CONDITIONAL — exact OGL v3.0 products; general terms non-commercial/HOLD | General Data Reuse Statement v3.1 (2016) is non-commercial only for SEPA-owned data; no third-party rights/public distribution. Explicit OGL products include public-register authorisations, hydrometric API data, exact Open Data Hub records and downloadable flood maps. Flood-map OGL excludes underlying licensed models/inputs; viewer copying restricted; third-party attribution required. General publications need item-level licence. |


| 380 | Scotland Marine Directorate (formerly Marine Scotland) data and publications | CONDITIONAL — exact item-level OGL/compatible records; FOI/EIR and third-party held | Scottish Government Crown copyright/OGL applies except logos/third-party. Marine Directorate portal says OGL “where possible”; each dataset DOI metadata/licence controls. Salmon/sea-trout statistics 2023–25, selected SMFS reports and 2024–25 portfolio annual report carry OGL. NMPi layers require per-layer rights/attribution; proprietary inputs and underlying source data excluded. FOI/EIR releases may be non-commercial-only. No complete rights-cleared corpus inventory. |


| 381 | UK British Oceanographic Data Centre (BODC) marine data | CONDITIONAL — exact records explicitly marked OGL Open Data; other holdings held/excluded | Deposit conditions require depositor ownership/authority and grant BODC perpetual dissemination rights; only exact Open Data records receive OGL. Other licences may be academic-only, require commercial permission/fees, restrict redistribution/internet use or impose royalties. Audiovisual data academic-only absent explicit waiver. Third-party ownership and originator/funder attribution remain controlling. |


| 382 | UK NERC Environmental Data Service (EDS) and environmental data | CONDITIONAL — exact record-level OGL v3 or compatible licence; other holdings held/excluded | EDS FAQ says NERC datasets default to OGL v3 unless a different licence is specified in record Use Constraints. Five data centres; third-party/statutory data and domain-specific terms remain. NERC-funded data open within two years subject to EIR/third-party/embargo exceptions. Information products differ from environmental data and may be charged/restricted. UKRI Research Data Policy published Oct 2026 applies to new in-scope opportunities from 1 Apr 2027 only. |


| 383 | UK Centre for Environmental Data Analysis (CEDA) archive | CONDITIONAL — exact commercial-capable OGL/compatible records; access and licence distinct | Each dataset has its own licence. Access types include unrestricted, registered, embargoed, authorised-only, request-only and unavailable; access is not reuse permission. CEDA licences include OGL, UK Non-Commercial OGL, CUGL (no onward sharing), restricted/embargoed and bespoke provider terms. Met Office/ECMWF and other third-party holdings may remain restricted. Catalogue metadata/DOIs do not license underlying files. |


| 384 | UK National Biodiversity Network (NBN) Atlas occurrence records | CONDITIONAL — exact CC0/CC BY/OGL records; CC BY-NC excluded; missing/other/mixed held | Data Partners retain ownership; a page can combine datasets under different licences. Record/dataset licence and Data Partner Terms control. CC BY-NC is non-commercial only and NBN warns that commercial viewing/indirect use can be covered. Sensitive-species public records are generalised; enhanced-resolution access uses Restricted Re-use Licence tied to environmental benefit and is excluded. Species lists may have no licence. |


| 385 | Global Biodiversity Information Facility (GBIF) mediated biodiversity data | CONDITIONAL — exact CC0/CC BY datasets; CC BY-NC excluded; mixed/missing rights held | GBIF is not owner/custodian; publishers warrant upstream authority. User agreement updated 15 Sep 2026 requires ownership IDs per record, publisher acknowledgement/DOI and compliance with publisher licence. Aggregate downloads must be split by publisher/dataset. Images may have separate rights. GBIF does not guarantee quality/completeness; sensitive/withheld locations must not be reconstructed. |

| 386 | UK Department for Environment, Food & Rural Affairs (Defra) research publications and evidence | CONDITIONAL — exact Defra-group-funded reports/articles with verified OGL v3.0 or CC BY; other classes held | 2024 open-access policy covers peer-reviewed articles, conference papers and final R&D reports funded by Defra group; OGL default for Civil Service authors, CC BY default for non-Civil-Service Defra-group authors. CC BY-ND may be exceptional; exemptions exist. Datasets, books, images, audio/video, websites and software are outside this policy. Exact full-text version/licence and third-party, privacy, publisher and rights-chain checks required. URN catalogue is OGL metadata, revision 2018, not full text. |

| 387 | UK Health Security Agency (UKHSA) scientific publications and open health information | CONDITIONAL — exact Crown/OGL publications and published aggregate outputs; protected data and NHS Licence Plus copies excluded | UKHSA copyright guidance says Crown-body/GOV.UK material generally OGL unless otherwise stated; author affiliation alone does not establish journal rights. NHS Licence Plus expressly grants no rights for generative-AI/LLM training. Public aggregate anonymous outputs differ from protected personal/special-category or re-identification-risk data; patient-level/clinical records and data-sharing-agreement routes excluded. Third-party/publisher components need item-level clearance. |

| 388 | UK Health and Safety Executive (HSE) research publications and website content | CONDITIONAL — exact Crown/OGL HSE reports and website text; exact CC BY open-access journal versions; excluded products/media held out | HSE copyright page says Crown website/print information is OGL v3 unless otherwise stated. Research FAQs state HSE-led papers open access where publisher permits, OA articles CC BY, and Research Reports/Insight Research open access. Contractor, HSL, academic, joint-funded and publisher versions need item-level rights-chain checks. Exclude specified poster suite, Accident Book, HSE logo and third-party images/multimedia. Research report archive is discoverable but no complete bulk rights-tagged manifest established. |

| 389 | UK Natural England research publications and evidence | CONDITIONAL — exact Access to Evidence report text with individual OGL notice; photographs, participant quotations and mixed-rights maps/data held/excluded | Catalogue copyright says site content OGL unless otherwise stated. Natural England photographs are Non-Commercial Government Licence v2.0; participant quotations are not OGL; images/data/maps have per-report licences. NEER012 shows an OGL notice alongside “Natural England and other parties” copyright and external authors. Geospatial data need dataset-metadata licence checks; NC/bespoke/third-party restricted data excluded. Free access is not reuse permission. |

| 390 | UK Environment Agency research publications and environmental data | CONDITIONAL — exact reports/text with OGL v3.0; EA Conditional Licence datasets HOLD pending retention/training-rights review | Agency has mixed report rights: EA Annual Report 2020–21 OGL v3 with third-party exceptions; “Living better with a changing climate” 2021 says all rights reserved/prior permission. DSP FAQ (17 Dec 2026) distinguishes OGL datasets from EA Conditional Licence records, which may have personal/confidential data and a one-year permitted-use period. Persistent training-corpus/derived artefact retention beyond term unresolved. Exact report notice and dataset metadata/conditions control. |

| 391 | UK Met Office research publications, library/archive content and data | CONDITIONAL — exact Met Office-originated OGL v3.0 content; Managed, registered, paid, internal and third-party items held/excluded | Website terms grant OGL v3.0 for Licensed Content but exclude third-party, registered/DataPoint/paid and underlying services; prohibit automated scraping except expressly authorised APIs. Library-originated Met Office information is OGL; other publications only private study/non-commercial research. Data policy distinguishes Open/OGL, Managed (specific/bespoke/research/chargeable terms) and Internal. Managed/historical records require item licence; third-party input rights may block OGL. No complete rights-tagged bulk manifest. |

| 392 | UK British Geological Survey (BGS) publications, OpenGeoscience and geoscience data | CONDITIONAL — exact product-level OGL v3.0 only; BGS NC licence excluded from standard corpus; licensed data and reports with no licence held | OpenGeoscience products use different terms: OGL, BGS Open Licence, NC Use Licence, Viewer Licence; item terms control. NC licence allows limited non-commercial AI analysis for licensee interpretation only, prohibits third-party-accessible models absent separate permission. BGS digital data and 12-month Exploration Licence expressly prohibit AI/ML/reference training without written authorisation. BGS Reports Collection has no licence and prior-permission metadata. API serves selected OGL data, not bulk entire datasets. OS/third-party rights need separate checks. |

| 393 | NERC Open Research Archive (NORA) research publications | CONDITIONAL — exact CC BY/OGL v3.0 or other item-level commercial-capable licences; default metadata/full-text terms not sufficient | Metadata commercial reuse requires NORA Editor permission; default full text permits single copies for personal research/education/not-for-profit only, not commercial corpus training. Robots cannot harvest full text except transient indexing/citation analysis. Item-level rights vary: examples include OGL report, CC BY-NC-ND postprint and non-commercial-only manuscript. UKRI OA applies only to defined funded outputs and does not clear third-party content or linked data. Preserve exact version/status and withdrawal history. |

| 394 | CERN Open Data Portal metadata, datasets and educational materials | CONDITIONAL — exact portal metadata/dataset objects within CC0 statement; HOLD software/docs/linked content until their own licences verified | Portal Terms state all portal metadata and datasets are CC0; other content follows its own page licence, software commonly GPL. ATLAS and CMS confirm CC0 for their open data and request DOI citation. Portal focuses on LHC event data levels 2–3, with some level 4; structured event data are low-value for a text corpus. Educational guides/exercises may be useful but are separately licensed “other content”. Experiment policies, embargoes, exact release/DOI and third-party rights matter. No general scraping prohibition found in reviewed terms; bulk downloading email addresses prohibited. |

| 395 | HEPData publication-related high-energy-physics tables | CONDITIONAL — exact tables with current CC0 licence metadata; HOLD overrides, attached resources, articles and external links | Official HEPData documentation says uploaded data default to CC0 but permits table-level alternative licences; attached resources may carry separate licences and external links are distinct. Publication metadata/abstract is drawn from INSPIRE and does not clear full articles or supplementary content. Tables are structured YAML/JSON numerical data with variables, units, qualifiers and uncertainties; potentially useful for structured science/numerical reasoning, not a general prose corpus. Preserve versioned table DOI, exact licence, record/table version and review status. Live terms page not retrievable in audit; verify current terms and each table before approval. |

| 396 | Zenodo general-purpose research repository | CONDITIONAL discovery source; metadata CC0 except email addresses; files require exact file-level licence/access review and non-military-use gate | Terms restrict use of Zenodo content to non-military purposes. Metadata CC0 except emails; file default CC BY 4.0, with custom/alternate and mixed licences supported. Depositors retain ownership and are responsible for rights/privacy. Public metadata does not imply public file access; closed/restricted/embargoed files must be excluded until lawfully open. Preserve version-specific DOI, checksums, licence, deletion/withdrawal state and source provenance. Metadata dumps/OAI-PMH are discovery/metadata routes, not blanket full-text licensing. |

| 397 | UK Data Service research collections and catalogue | CONDITIONAL exact open collections only under explicit OGL/CC-compatible item licence; HOLD safeguarded/EUL, Special Licence, Secure Access, Safe Room, Controlled, generic website content and shared-rights metadata; EXCLUDE CC BY-NC-SA guidance/training under current policy | Website content normally personal research/education only; other use including commercial/redistribution requires permission. Some guidance/training is CC BY-NC-SA 4.0. Catalogue metadata has shared copyright with source rights holders, not blanket CC0. Open collections may use OGL or CC BY 4.0 subject to record exceptions. Safeguarded collections require EUL and may need depositor permission; controlled collections use secure access and may contain personal/sensitive data. UKDS does not own the collections. Commercial classification/fees are not automatic AI training rights. |

| 398 | Open Research Europe articles and published peer reviews | HIGH-PRIORITY CONDITIONAL exact article-version CC BY; peer reviews separately conditional under CC BY; HOLD EC-owned/licensed content without grant and uncleared third-party components | Exact CC BY version is shown below each article abstract. Platform Terms restrict use to lawful, non-military purposes and prohibit redistribution/database creation by download/storage unless applicable OA CC licence covers the content or CERN authorises. Article CC BY does not clear third-party figures/tables/extended quotations. Associated datasets/software require separate licences; underlying data have CC BY/CC0 or equivalent expectation with exceptions. Articles are permanent/versioned and may be published before peer review; retain version-specific review state and deduplicate preprints. |

| 399 | PubMed Central OA Subset and article datasets | HIGH-PRIORITY CONDITIONAL exact article-level CC0/CC BY; HOLD CC BY-SA/ND pending training/model compatibility review; EXCLUDE CC BY-NC variants; HOLD custom, missing/untagged licences and author manuscripts without separate grant | PMC classifies CC0, CC BY, CC BY-SA, CC BY-ND as commercial-use licences; CC BY-NC variants as non-commercial only. Free-to-read does not imply reuse rights. Article licence may not cover third-party figures/photos/supplementary files. Author Manuscript Dataset default text-mining/fair-use statement is not a blanket commercial training grant. Track retractions/corrections, version/DOI/PMCID, privacy and sensitive health content. Automated retrieval only through current PMC Cloud, OAI-PMH, E-Utilities or BioC; legacy FTP article files removed Aug 2026; OAI 3 rps/no concurrent requests. |

| 400 | arXiv metadata and scholarly full text | HIGH-PRIORITY CONDITIONAL metadata under CC0; CONDITIONAL full text only exact version-level CC0/CC BY; HOLD CC BY-SA pending compatibility review; EXCLUDE NC; HOLD default arXiv distribution licence, custom/unclear or conflicting rights | Default arXiv perpetual non-exclusive licence grants arXiv distribution rights only and does not grant third-party reuse. Submitter-selected licence is irrevocable per version; versions may differ. Metadata (title/abstract/authors/IDs/categories) CC0. API terms prohibit storing/serving full-text on other servers absent rights-holder permission or article licence. OAI-PMH latest version plus arXivRaw history. Bulk full-text S3 requester-pays; no programmatic complete-corpus download; use dedicated export and conservative rate limits. Preserve preprint status and deduplicate versions/publisher copies. |

| 401 | OpenStax textbooks and educational content | EXCLUDE from training, large-scale ingestion, acquisition and processing unless explicit written OpenStax permission obtained | Standard textbook licence CC BY-NC-SA 4.0 (non-commercial, ShareAlike). OpenStax AI guidance explicitly distinguishes educational AI assistance from training; books may not be used to train LLMs or ingested into LLM/generative-AI offerings without OpenStax permission. Per-book licence/AI notice applies. Third-party art, images, tables and site content may have distinct rights; Terms say individual works are licensed by their authors and non-textbook site content is all-rights-reserved. Peer-reviewed, periodically updated educational prose, but excluded on rights grounds. No contact or permission request. |

| 402 | University of Minnesota Open Textbook Library catalogue metadata and linked textbook works | HIGH-PRIORITY CONDITIONAL discovery index; CC0 catalogue metadata separate candidate; exact title-level CC BY 4.0 textbook CONDITIONAL; HOLD CC BY-SA; EXCLUDE NC/ND; HOLD GNU/bespoke/mixed/unclear | OTL is a referatory, not rights-holder or blanket corpus licensor. Inclusion requires all content openly licensed, complete portable textbook, higher-ed use/affiliation and original work. CC BY recommended; no ND for new submissions. CC0 applies to OTL bibliographic records only, not underlying textbook. Per-book licence and third-party media must be verified. Around 70% faculty-reviewed; preserve edition/review/errata status. |

| 403 | BCcampus B.C. Open Collection — textbooks, courses and supplementary materials | HIGH-PRIORITY CONDITIONAL exact title-level CC BY 4.0; HOLD CC BY-SA; EXCLUDE NC/ND; HOLD mixed/unclear/public-domain status pending verification | BCcampus uses CC BY 4.0 for most resources, not all; per-book Metadata section governs. CC BY permits commercial sharing/adaptation with attribution. Third-party images/media may have different licences; inspect captions/attributions. Textbook criteria require structured learning features, accessible/editable/PDF formats, Canadian relevance, copyright-compliant third-party content and copy-editing; expert review is preferred, not universal. Separate textbooks, courses and ancillary assets. |

| 404 | Saylor University / Saylor Academy original course frameworks and learning resources | CONDITIONAL exact Saylor-original framework/framing/instructional prose only where item-level CC BY notice is clear; HOLD whole-course backups and all third-party components pending separate rights review; EXCLUDE final-exam question banks and third-party NC/ND or all-rights-reserved items | Saylor courses mix original and third-party content. Current Open Content page says most original content is CC BY 4.0, but older course/footer notices say CC BY 3.0; preserve exact item/version notice. Course-backup repository's default CC BY applies to framework/syllabus/sequence/instructions/original content, not embedded third-party resources. Saylor expressly excludes final-exam questions/answers from reuse and does not offer blanket course permission. |

| 405 | Washington State Open Course Library (OCL) — course frameworks, readings, activities and assessments | CONDITIONAL exact OCL original course-framework/SBCTC-authored text under its specific CC BY 3.0 notice; HOLD whole-course packages pending component manifest; EXCLUDE/HOLD third-party NC/ND, permission-only, link-only or unclear resources; assessments protected pending rights and leakage review | OCL homepage defaults to CC BY 3.0 unless otherwise specified. Current SBCTC policy covers SBCTC-created/funded content but does not supersede historical OCL item notices. Official OCL guide says maintenance ended March 2013 and sample resource clearinghouse distinguishes CC-SA, permission-granted and link-only items. Course package is a mixed-rights compilation; preserve per-item licence, authorship and version. |

| 406 | OER Commons — curated educational-resource index and item records | HIGH-PRIORITY CONDITIONAL discovery only; include exact item-level CC0/public-domain or CC BY with cleared components; HOLD CC BY-SA/GFDL; EXCLUDE NC/ND; HOLD “Read the Fine Print”, custom educational permissions, untagged items and metadata without separate rights basis | Each resource has its own usage-rights label and terms. Collection policy permits some resources on express educational-use permissions, which is not blanket commercial AI-training permission. The 2026 AI guidance requires disclosure of AI use and meaningful human review; preserve this as provenance, not as a licence. Collection is dynamic and resources may be deaccessioned. |

| 407 | Internet Archive / Open Library — digitised works, controlled digital lending and catalogue metadata | HOLD as a general corpus; CONDITIONAL only for individually verified public-domain or exact item-level compatible CC0/CC BY works with licensor authority and component clearance; EXCLUDE borrow-only/controlled-lending editions and incompatible NC/restricted items; HOLD catalogue metadata and mixed-rights compilations | Internet Archive disclaims guarantees about item copyright status and uploader-supplied rights labels; many holdings are non-commercial only. Open Library lending is a time-limited reading service, not a reuse licence. Catalogue openness does not establish a blanket metadata licence. Terms of Use page could not be text-inspected during this review. |


| 408 | ACL Anthology — computational linguistics, NLP and speech/language papers | HIGH-PRIORITY CONDITIONAL exact ACL papers from 2016 onward under verified CC BY 4.0; EXCLUDE pre-2016 ACL CC BY-NC-SA 3.0 under commercial-training policy; HOLD non-ACL venue papers, third-party components, attachments and metadata pending exact rights evidence | ACL FAQ's date-based policy applies only to ACL materials and excludes third-party content. The Anthology hosts non-ACL venues and may ingest older proceedings without copyright-transfer forms on file; hosting/year alone do not establish rights. Bulk BibTeX/XML export availability is not a metadata/abstract reuse licence. |


| 409 | CORE — global open-access research aggregation, database and full-text records | HIGH-PRIORITY CONDITIONAL discovery/metadata infrastructure; HOLD full text pending exact work-level licence, licensor authority and provider terms; ODC-BY applies to CORE database rights as described, not underlying content | CORE's 2023 paper states its database dumps are ODC-BY but CORE claims no rights in aggregated content itself; underlying papers, theses and abstracts require independent rights clearance. Harvesting guidelines are technical, not downstream grants. API/service terms in the paper distinguish personal/unfunded research from commercial service access; current terms/docs were not inspectable. |


| 410 | OpenStax — peer-reviewed open textbooks and educational material | EXCLUDE textbook content from LLM training absent separate explicit OpenStax permission; standard CC BY-NC-SA 4.0 also conflicts with commercial-training-compatible policy | Official OpenStax AI guidance expressly requires permission for LLM training/large-scale ingestion and distinguishes classroom AI assistance from model training. Each work has its own associated licence; third-party figures/components and service assets have separate rights. No account-gated resources or content were accessed. |


| 411 | W3C — web standards, technical reports and accessibility specifications | HIGH-PRIORITY CONDITIONAL discovery; HOLD full-text training pending legal review of copy/distribution grant versus no-general-derivatives restriction | W3C Document License 2023 permits copying/distribution for any purpose with URL, copyright and status attribution, but grants no general derivative right. It does not expressly address TDM, LLM training, tokenisation or model weights. Code components, test suites, Community/Business Group drafts and third-party components can have distinct terms. Exact linked notice/status/version required. |


| 412 | IETF RFC Series — networking and Internet-standards prose | HIGH-PRIORITY CONDITIONAL discovery; HOLD full-text training pending per-RFC review of applicable rights and training transformations | TLP 5.0 permits full unmodified reproduction and certain attributed unmodified portions, but no general derivative right outside the standards process except translations/code. Current IPMC FAQ confirms modified non-code extracts outside the standards process require author permission; Code Components are separate Revised BSD. Publication date, RFC stream, special legends and pre-5378 material change the rights analysis. TLP 6.0 remains draft on the IPMC site and its proposed 1 Dec 2026 cut-over was not officially set; the former Trust site is now historical following transfer to IPMC. No explicit TDM/LLM-training/model-weight grant was found. |


| 413 | Kubernetes documentation — cloud-native, systems and software-engineering prose | HIGH-PRIORITY CONDITIONAL English documentation candidate under CC BY 4.0; exact-file provenance, attribution and third-party review required | Repository LICENSE and live English footer identify docs as CC BY 4.0. Content guide allows some third-party project material to appear but does not grant those third parties' rights. Separate code/config examples, assets, translations and linked external content; pin commit/release and preserve attribution. |


| 414 | NIST Technical Series publications — technical reports, practice guides and standards-related prose | HIGH-PRIORITY CONDITIONAL candidate for English NIST-authored final technical prose; item-level rights, authorship, version and third-party review required | NIST grants worldwide reprint and derivative rights to the extent it may assert rights outside the US, but warns that some reports contain third-party-authored material. Preserve the requested NIST attribution, DOI/PubID/version and exclude external publisher copies or uncleared embedded content. |
| 415 | NASA STI / NTRS — public scientific and technical reports | CONDITIONAL discovery; HOLD full-text training pending exact document rights and author/contractor chain | Public availability and NASA funding do not clear all contributors' rights. Registered content includes NASA and non-NASA works and is restricted; NASA's terms require acknowledgement, prohibit endorsement implications and provide no indemnity. Third-party content, branding and media require separate treatment. |


| 416 | USGS Water Science School — water-science educational prose and Q&A | HIGH-PRIORITY CONDITIONAL for exact English USGS-authored pages with page-level rights evidence; third-party content and international rights require review | USGS-authored information is public domain in the US, but the site warns some content may have restrictions. Individual pages may contain third-party credits and media; exclude those components unless separately cleared. Preserve USGS credit and page-level provenance. |
| 417 | NWS Education / JetStream — weather and meteorology educational prose | HIGH-PRIORITY CONDITIONAL discovery for stable English NWS/NOAA-authored explanations; page-level third-party and international rights review required | NWS web information is public domain unless noted otherwise, subject to attribution, non-endorsement and no-misrepresentation conditions. Third-party resources/media remain under provider terms. Exclude operational forecasts/warnings and time-sensitive data. |


| 418 | EPA Terminology Services / EPA Enterprise Vocabulary — environmental, scientific and regulatory terminology | CONDITIONAL narrow English terminology supplement; HOLD acquisition/training pending record-level restrictions, third-party provenance and international/commercial-training legal review | EPA's specific terminology notice states U.S. public-domain status and says most terms have no copyright restrictions, with restrictions noted; attribution and bracketed source citations must be retained. This is not a blanket worldwide or commercial LLM-training grant. Exclude externally sourced definitions and restricted records; the broader EPA website disclaimer warns commercial use may be protected. |


| 419 | NCI Dictionary of Cancer Terms — biomedical terminology and explanatory definitions | HIGH-PRIORITY CONDITIONAL for English text-only entries; item-level rights, provenance and medical-currency checks plus legal review required | NCI says text in NCI products is reusable without permission unless otherwise indicated, with NCI attribution and original-product link. Dictionary reports 9,416 terms. Exclude graphics/audio, logos, PDQ trademark, third-party links and contrary item notices; preserve canonical entry URLs and alternate-name relationships. LLM training/model weights and international database rights are not expressly addressed. |


| 420 | NLM Medical Subject Headings (MeSH) — controlled biomedical vocabulary | HIGH-PRIORITY CONDITIONAL structured terminology candidate; HOLD acquisition pending explicit approval before accepting NLM download terms and legal review | U.S. Government-produced MeSH records are reusable in the U.S. with NLM attribution; third-party material may be protected. NLM FTP download terms state that downloading indicates acceptance, require conspicuous NLM credit, non-endorsement and current-version maintenance or staleness disclosure. No acceptance or data access occurred. Preserve hierarchy, record identifiers, production year and schema; review international/database rights and LLM training/model weights. |


| 421 | CDC NERD Academy Glossary — public-health educational vocabulary | CONDITIONAL discovery only; HOLD acquisition/training pending legal review of no-substantive-change, commercial-training and international-rights issues | CDC's public-domain reuse conditions require agency attribution, prominent non-endorsement, no substantive changes and a statement that the material is available free on CDC's website. The dated English/Spanish glossary defines terms in the NERD Academy curriculum context. Contractor/grantee, third-party and foreign rights require review; preserve entry and module context. |


| 422 | CDC Everyday Words for Public Health Communication — jargon-to-plain-language pairs | CONDITIONAL discovery only; HOLD acquisition/training pending no-substantive-change and upstream example-provenance legal review | CDC maps public-health terms to everyday alternatives and pairs original CDC.gov sentences with suggested rewrites. CDC requires attribution, prominent non-endorsement, no substantive changes and a free-availability statement. Exact upstream page and rights lineage must be retained; the 2016 PDF and current dynamic tool are separate versions. |


| 423 | U.S. Census Bureau Glossaries — statistical, demographic, economic and geographic terminology | HIGH-PRIORITY CONDITIONAL English terminology candidate; HOLD pending page-level authorship/provenance, international-rights and commercial-training review | Employee-created Census Bureau works are generally not subject to copyright in the U.S.; contractor works may be copyrighted/assigned to the Bureau and works may be protected abroad. The glossary hub aggregates multiple programme glossaries with differing authorship, versions and context. Preserve page/programme/author/version metadata; exclude unknown, contractor, third-party, state/local and stale entries pending clearance. |


| 424 | BLS Glossaries — labor-market, economics, productivity, prices, employment and statistical-methods terminology | HIGH-PRIORITY CONDITIONAL English terminology candidate; component-level exclusions, international rights and LLM-training legal review required | BLS states everything it publishes is public domain except previously copyrighted photographs and illustrations, and requests BLS attribution. Exclude the registered BLS emblem, external/third-party material and visual assets. Preserve survey/programme context, methodological notes, cross-references and revision/retrieval metadata. LLM training/model-weight and international database rights are not expressly addressed. |


| 425 | BEA Glossary — national-accounting, macroeconomics, trade and economic-measurement terminology | HIGH-PRIORITY CONDITIONAL English terminology candidate; verify policy currency, item-level exceptions, international rights and LLM-training/model-weight implications | BEA states that, unless otherwise noted, website information is public domain and may be reproduced without specific permission, with BEA attribution. Exclude logo/branding, external linked material and separately restricted entries. Preserve account/programme qualifiers and version metadata; official rights pages were last modified in 2018. |


| 426 | Federal Reserve Board Payment Systems Glossary — specialised financial-services terminology | EXCLUDE from current training-candidate pool; historical reference only | Board website content is public domain unless otherwise indicated, with attribution, but non-Board graphics/external material and Board seals/logos are restricted. Payment-systems glossary last updated 2013-08-02; related Regulatory Reform glossary last updated 2012-12-13. Scope is narrow and dated; do not treat as current or combine with Federal Reserve Bank content. |


| 427 | Eurostat CODED and Statistics Explained Glossaries — official-statistics, statistical-methods, economic, social, environmental and sectoral terminology | HIGH-PRIORITY CONDITIONAL English terminology candidate; record-level provenance, item-level exceptions, version/schema and LLM-training legal review required | Eurostat licenses EU-owned editorial content under CC BY 4.0 and authorises commercial/non-commercial reuse of covered statistical data and metadata with attribution. Exceptions include third-party material, non-Eurostat-origin content, co-publications and some country/trade data. Individual notices may add conditions. CODED's contributing institution/licence must be retained; Statistics Explained entry-level review deferred because the service was temporarily unavailable during audit. |


| 428 | ONS Glossary Ecosystem — official-statistics, demography, labour-market, economic, social, health, geography and methodology terminology | HIGH-PRIORITY CONDITIONAL English terminology candidate; page-level OGL marking, authorship/provenance, third-party exclusions, versioning and LLM-training legal review required | ONS says most site content is Crown copyright published under OGL. OGL 3.0 permits commercial reuse/adaptation of information expressly covered, subject to attribution and other conditions. ONS excludes some third-party photographs, illustrations and videos; personal data, third-party definitions, external sources and contrary page notices must be excluded. Glossaries are distributed across publications and methodology pages; preserve context and version metadata. |


| 429 | NHS Data Model and Dictionary — structured healthcare information, data standards and NHS operational terminology | HIGH-PRIORITY CONDITIONAL discovery; HOLD acquisition/training pending legal review and explicit permission for transformations of Information Standards | NHS England terms exclude Information Standards from OGL but permit copying/reuse while prohibiting adaptation, amendment or decompilation without prior consent. Terminology Server agreement must be accepted for every access, including public read access. Other terminology resources (SNOMED CT, ICD-10, OPCS-4, HPO, UCUM, FHIR, etc.) have separate licences and are excluded. Preserve typed relationships, release/version, retired status and attribution. |


| 430 | OECD Glossary of Statistical Terms (2008) — historical statistical concepts, terminology and acronyms | EXCLUDE from current training-candidate pool; historical reference only pending rights clearance and current replacement | Publication-specific notice permits personal use and excerpts in user's own materials but directs public/commercial use and translation requests to OECD. Most definitions are quoted from underlying international standards and third-party publications, requiring per-entry rights review. The printed edition is a spring-2007 snapshot; no extraction or access occurred. |


| 431 | Official Python Documentation Glossary (3.11–3.13) — programming-language, runtime and software-engineering terminology | HIGH-PRIORITY CONDITIONAL; legal review of training/model-weight scope and third-party provenance required | Python documentation is licensed under PSF License Version 2, permitting worldwide reproduction, derivative works and distribution subject to retaining licence/copyright notice and summarising changes to derivatives made available to others. Examples/recipes/code are additionally dual licensed under Zero-Clause BSD. Keep versions separate; exclude external PEP/package content and branding. |


| 432 | Hugging Face Transformers Glossary — ML, NLP, tokenization, transformer architecture, inference and distributed-training terminology | HIGH-PRIORITY CONDITIONAL; pin repository revision, review contributor/third-party content and obtain legal review of model-training scope | Source file is in `huggingface/transformers` under Apache License 2.0, which permits derivative works/distribution subject to licence, notice and attribution conditions. Pin exact commit; exclude video, images, branding, external linked content and code examples unless separately cleared. Preserve scope, cross-references and version metadata. |


| 433 | Google Machine Learning Glossary — machine learning, deep learning, LLM, NLP, evaluation, fairness and agentic-system terminology | HIGH-PRIORITY CONDITIONAL; glossary-specific CC BY 4.0 page notice appears to override the CC BY 3.0 ML-domain default, subject to provenance and third-party checks | The glossary footer says page content is CC BY 4.0 and code samples Apache 2.0. The ML Education Help FAQ gives CC BY 3.0 as the domain default, except where otherwise noted; Google Developers Site Policies explain page-level CC BY 4.0 notices and exclusions. Treat the glossary footer as a likely page-specific exception, not a blanket licence for other ML pages; this interpretation is not written rights-holder confirmation. Exclude images/media, external links, branding and code unless separately cleared; preserve attribution and version. |


| 434 | NIST “The Language of Trustworthy AI” Glossary — trustworthy/responsible AI, risk, assurance and interdisciplinary terminology | HIGH-PRIORITY CONDITIONAL; wait for final release and verify item-level provenance/rights before acquisition | Beta spreadsheet; 2023 methodology report describes 511 terms, 218 multi-definition terms and 379 citations. NIST general web policy permits reuse of unmarked NIST information, but report has mixed authorship and definitions draw from ISO/IEEE/ANSI standards, journals, books, arXiv, journalism and other glossaries. Preserve each definition's source lineage; exclude third-party items without clearance. No spreadsheet access/download. |


| 435 | scikit-learn Glossary of Common Terms and API Elements — classical machine learning, estimator APIs, metadata routing and evaluation terminology | HIGH-PRIORITY CONDITIONAL; pin exact release, verify file-level provenance and obtain legal review of training/model-weight scope | Stable 1.10.0 docs footer states © 2007–2026 scikit-learn developers (BSD License); repository identifies BSD 3-Clause. Preserve copyright/conditions/disclaimer; avoid endorsement. Keep version-specific API semantics; exclude external linked content, third-party material, branding and code examples unless separately cleared. |


| 436 | NumPy Glossary — numerical computing, array programming, tensor/data representation and memory-layout terminology | HIGH-PRIORITY CONDITIONAL; pin exact version, verify file-level provenance and obtain legal review of training/model-weight scope | NumPy expressly licenses source code and documentation under BSD 3-Clause, permitting modification/redistribution subject to retaining notices, conditions and disclaimer and avoiding endorsement. Preserve 1.26/2.x version context; exclude third-party linked content, branding and separately licensed material. |


| 437 | Official JAX Glossary of Terms — numerical-computing, autodiff, functional-programming, JIT and accelerator terminology | HIGH-PRIORITY CONDITIONAL; pin exact revision, verify file-level provenance and obtain legal review of training/model-weight scope | JAX docs source is in `jax-ml/jax` under Apache License 2.0; docs configuration carries an Apache 2.0 header. Preserve licence/NOTICE and modification notices; exclude external XLA/OpenXLA material, third-party packages and branding. Preserve JAX-specific scope and revision. |


| 438 | The Carpentries Glosario — multilingual computing, data-science and data-engineering terminology | HIGH-PRIORITY CONDITIONAL; validate record-level source rights, translation quality, contributor attribution and exact release | Repository-specific LICENSE.md states CC BY 4.0, permitting commercial sharing/adaptation with attribution, licence link and change indication. Master YAML schema preserves slug, related terms, language, term, acronym and definition. Exclude third-party definitions without compatible rights, unreviewed translations, assets and external linked content; pin commit/DOI version. |


| 439 | Official PyTorch Documentation — tensor computing, autograd, neural networks, optimisation and ML-systems terminology | HIGH-PRIORITY CONDITIONAL; pin stable release and immutable docs-source revision, verify page/file provenance and obtain legal review of commercial LLM-training/model-weight scope | PyTorch docs site repository states documentation is BSD licensed and carries BSD 3-Clause; PyTorch governance retains contributor copyright and permits approved alternative-licence exceptions. Preserve notices/attribution and version; exclude examples, notebooks, tutorials, diagrams, third-party and external content unless separately cleared. |


| 440 | Official Hugging Face Datasets Documentation — dataset schemas, loading, transformations, caching, streaming, Arrow and reproducible dataset engineering | HIGH-PRIORITY CONDITIONAL; pin immutable release/source revision, verify page-level provenance and obtain legal review of commercial LLM-training/model-weight scope | Official repository publishes Apache License 2.0 and contains documentation under docs/source. Preserve licence/NOTICE and modification notices; repository licence does not clear third-party embedded content or Hub-hosted datasets. Exclude dataset payloads, user content, code/notebooks/tutorials/media and external material unless separately cleared. |


| 441 | Python Packaging User Guide — Python distribution packaging, build metadata, dependency declarations and publishing workflows | CONDITIONAL / HOLD; CC BY-SA 3.0 ShareAlike implications for corpus and model/checkpoint distribution require legal review | Official PyPA repository README states CC BY-SA 3.0. Pin immutable revision, preserve attribution/change notices, and exclude third-party quotations, linked standards, code/configuration examples, package metadata and external assets unless separately cleared. |


| 442 | Official Go Documentation — language concepts, modules, concurrency, runtime, testing and toolchain | HIGH-PRIORITY CONDITIONAL; verify each documentation file's BSD-style notice and third-party provenance; legal review of commercial LLM training/model distribution required | Go project states BSD-style licensing for source files unless otherwise noted. Artwork is separately CC BY 4.0; preserve BSD notices and exclude third-party content/assets/code fixtures unless separately cleared. |
| 443 | The Rust Programming Language Book — ownership, borrowing, lifetimes, types, traits, concurrency and systems programming | HIGH-PRIORITY CONDITIONAL; verify per-file notices/provenance and obtain legal review of commercial LLM training/model distribution | Official book COPYRIGHT identifies Apache 2.0 or MIT at user's option; contributors retain copyright and files may have explicit notices. Third-party logos/assets are separately licensed. Preserve notices and exclude code/exercises/media/external works unless separately cleared. |


| 444 | Official PostgreSQL Documentation — SQL, relational databases, transactions, query planning, indexing, administration and client interfaces | HIGH-PRIORITY CONDITIONAL; pin supported stable release and exact sections; legal review of commercial LLM training/model distribution required | Official PostgreSQL License expressly covers software and documentation subject to retaining copyright notice and licence paragraphs. Preserve disclaimers and version provenance; exclude third-party quotations, linked standards, extensions, external assets and user/community content unless separately cleared. |

| 445 | Taskmaster-2 (TM-2-2020), 17,289 spoken task-oriented dialogues | CONDITIONAL research candidate; HOLD acquisition/training pending participant-consent/privacy evidence and qualified legal review of CC BY 4.0 scope | Official dataset README names Google authors and states CC BY 4.0; pin commit d92cb6af3005f1dc09c39e75e7daf4a04905e00b. User turns are transcribed from crowdsourced workers, assistant turns were written by call-centre operators, and two worker annotation streams are included. README does not document consent/notice, ethics review, PII controls or withdrawal/removal process. Preserve attribution, source IDs, annotation streams and file provenance; review commercial training/model-weight distribution scope and participant rights before acquisition. No data downloaded. |
