# National Weather Service Education / JetStream — rights and corpus-suitability audit (2027-01-02)

## Scope and decision

This audit covers the National Weather Service (NWS) Education portal and its JetStream online weather-school material, as a possible source of stable educational explanations. It is a public-policy and discovery-page review only. No site crawl, API call, page export, sample download, account, contact, permission request, acquisition or processing occurred.

**Disposition: HIGH-PRIORITY CONDITIONAL discovery source for stable English NWS-authored educational prose; HOLD item-level inclusion pending third-party and international-rights checks.** The NWS disclaimer says information on NWS web pages is public domain unless specifically noted and may be used for lawful purposes, subject to attribution/ownership, non-endorsement and no-misrepresentation conditions. The same disclaimer expressly says third-party information and imagery are used under provider licences and that downstream rights must be obtained from those providers.

## Source identity and scope

- Publisher: National Weather Service (NWS), part of the U.S. National Oceanic and Atmospheric Administration (NOAA).
- The NWS Education portal provides weather, science, safety, citizen-science, careers, educator resources, classroom materials and links to other resources.
- JetStream is the NWS online weather school, now hosted under NOAA's website following the 2023 URL migration from weather.gov/jetstream to noaa.gov/jetstream.
- The portal is a directory containing both NWS/NOAA-authored content and links to external organisations, partner resources and multimedia. It is not a single homogeneous corpus.
- The NWS operational website also serves observations, forecasts, warnings, historical data and other changing products. Those operational streams are outside the proposed stable educational-text subset.

## Rights findings

1. The current NWS disclaimer states that information on NWS web pages is in the public domain unless specifically noted otherwise and may be used without charge for lawful purposes.
2. The disclaimer prohibits claiming NWS material as one's own, implying NOAA/NWS endorsement or affiliation, and modifying content and then presenting it as official government material. The NWS name and visual identifier are protected marks; factual identification of unaltered NWS content is allowed, but no endorsement implication is permitted.
3. NWS expressly states that third-party information and imagery are used under licence from their providers and directs downstream users to those providers for reuse rights. A link on an NWS education page does not transfer the external provider's licence.
4. The disclaimer asks users to pay attention to the date and time of weather information and products. This is especially important for operational products, which change frequently and are unsuitable as stable factual training examples without temporal context.
5. The reviewed notice describes public-domain status for NWS web information but does not provide a separate, explicit worldwide LLM-training or model-weight licence. This audit does not determine the treatment of every item under UK law or other foreign law.

## Suitability for IPAD LLM

- **Language:** The portal is primarily English, but linked partner resources and some material may be in other languages. Verify per page.
- **Educational value:** Stable explanatory lessons about meteorology, the atmosphere, weather systems, hydrology and climate concepts could provide accessible science prose. It is a specialist supplement, not a general conversation corpus.
- **Preferred content:** Static NWS-authored educational explanations and text-first JetStream lessons with clear NWS/NOAA provenance and no third-party rights notices.
- **Exclude:** Live forecasts, warnings, watches, advisories, current observations, operational bulletins, experimental products, user-submitted material, external partner pages, third-party images/video/audio, logos and branded assets.
- **Quality and freshness:** Preserve page dates and revision information. Separate durable scientific explanations from safety guidance that may change with policy or operational practice. Validate factual currency before any later use.
- **Provenance:** Preserve canonical URL, page title, authoring office, publication/update date, NWS/NOAA ownership evidence, page-level copyright/credit notices, third-party links, retrieval date and content hash.
- **Scale:** No authoritative eligible page count, English text volume or token count was established.
- **Model-output boundary:** Training-source status must not lead to product wording, branding or interface design that implies NOAA/NWS authorship, endorsement, operational authority or current official forecast status.

## Recommended future screening procedure

1. Inventory candidate pages using public metadata only; do not scrape or download during this research phase.
2. Restrict the candidate list to stable, static English NWS/NOAA-authored educational prose.
3. Check each page for copyright annotations, credits, external links, partner content and media. Exclude all third-party components unless their own rights are independently verified.
4. Exclude time-sensitive operational products and content whose accuracy depends on current forecasts, observations or warning status.
5. Preserve source attribution and ensure any future model outputs or product presentation cannot be mistaken for official NOAA/NWS material.
6. Obtain qualified review of international rights before any acquisition decision; then measure language, text quality, duplicate content and update frequency under a separately approved processing plan.

## Official evidence reviewed

- NWS, [Disclaimer](https://www.weather.gov/disclaimer) — public-domain default, attribution/ownership, non-endorsement, no-modification-as-official condition, time sensitivity and third-party rights.
- NWS, [Education](https://www.weather.gov/education/) — portal content categories and intended audiences.
- NOAA, [JetStream — Online School for Weather](https://www.noaa.gov/jetstream) — current educational platform.
- NWS, [Service Change Notice 23-63](https://www.weather.gov/media/notification/pdf_2023_24/scn23-63_jetstream_online_weather_school_url_change.pdf) — 2023 move of JetStream from weather.gov to noaa.gov.
- NWS, [Credits](https://www.weather.gov/credits) — third-party tools, plug-ins and services referenced by NWS.

## Final disposition

**HIGH-PRIORITY CONDITIONAL discovery — stable NWS-authored English education prose only.** NWS's public-domain default is promising, but the portal links to third-party resources and contains time-sensitive operational material. Exact page provenance, third-party exclusions, attribution, freshness and international-rights review remain mandatory. No pages or data were acquired, downloaded, processed, approved or assigned to splits.
