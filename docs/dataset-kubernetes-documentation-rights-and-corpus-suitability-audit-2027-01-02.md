# Kubernetes documentation — rights and corpus-suitability audit

**Audit date:** 2027-01-02  
**Source-register ID:** 431  
**Rights-triage ID:** 413  
**Scope:** Official Kubernetes documentation licensing, documentation content policy, style guidance and the website source repository's licence notice. No documentation page was scraped, downloaded in bulk, sampled or processed.

## Executive disposition

**HIGH-PRIORITY CONDITIONAL candidate for English cloud-native, systems and software-engineering prose under CC BY 4.0, subject to exact-file provenance, attribution and third-party-content review.** The Kubernetes website source repository identifies its documentation as distributed under Creative Commons Attribution 4.0 International, and the live English documentation footer also identifies the documentation as CC BY 4.0. The CC BY 4.0 licence permits reproduction and adaptation subject to attribution and other terms; it has no NonCommercial or NoDerivatives restriction.

This is a promising technical-text source, but not a blanket clearance of everything hosted at kubernetes.io or in the website repository. Kubernetes' own content guide explains that the documentation can contain content relating to third-party projects, and the site includes code samples, diagrams, images, embedded resources, translated content and links to canonical material elsewhere. The licence and provenance of each selected text file and embedded component must be verified. Keep English documentation prose separate from code/configuration examples and third-party material.

## Official evidence reviewed

1. **Kubernetes website repository — LICENSE.** The repository's LICENSE file contains the Creative Commons Attribution 4.0 International Public License. This is the source repository for the Kubernetes website and its documentation. The branch URL is mutable; any future acquisition would need a pinned commit and exact file inventory.  
   https://github.com/kubernetes/website/blob/main/LICENSE

2. **Kubernetes website — English locale footer configuration.** The English site configuration explicitly renders the footer notice: “The Kubernetes Authors | Documentation Distributed under CC BY 4.0”, linking to the website repository's LICENSE. This is direct evidence of the licence stated for the published documentation.  
   https://github.com/kubernetes/website/blob/main/i18n/en/en.toml

3. **Kubernetes — Documentation Content Guide.** The guide identifies the kubernetes/website repository as the source of the website, with documentation under content/<language_code>/docs. It says most documentation is specific to Kubernetes and describes the limited conditions under which the site includes third-party project content. This is useful for provenance screening, but the policy does not itself grant rights in third-party works.  
   https://kubernetes.io/docs/contribute/style/content-guide/

4. **Kubernetes — Documentation Style Guide.** The guide documents editorial conventions, technical terminology, code formatting, versioning and documentation structure. It supports the quality assessment and confirms that code/configuration examples are intentionally distinct from ordinary prose.  
   https://kubernetes.io/docs/contribute/style/style-guide/

5. **Kubernetes — Contributing New Content.** The contributor guide describes the contribution workflow and CNCF Contributor License Agreement process. This is relevant to contribution provenance, but a contributor agreement should not be treated as a substitute for the public documentation licence notice or per-file rights review.  
   https://kubernetes.io/docs/contribute/new-content/

6. **Kubernetes — Third-party and dual-sourced content guidance.** The historical SIG Docs explanation records the policy for third-party content and dual-sourcing. It reinforces the need to separate Kubernetes-authored explanatory text from content originating in other projects or canonical external sources.  
   https://v1-37.docs.kubernetes.io/blog/2020/05/third-party-dual-sourced-content/

7. **Creative Commons — CC BY 4.0 legal code, as included in the repository LICENSE.** CC BY 4.0 grants rights to reproduce/share the licensed material and produce/reproduce/share adapted material, subject to the licence conditions. It authorises use in all media and formats, including necessary technical modifications. Attribution, licence link and indication of changes are required as applicable.  
   https://creativecommons.org/licenses/by/4.0/

## Rights analysis

- **English Kubernetes-authored documentation prose:** HIGH-PRIORITY CONDITIONAL under the repository's CC BY 4.0 notice, provided the exact file is within the licensed documentation scope and the authors/rights holders had authority to apply the licence. There is no NC or ND clause in CC BY 4.0.
- **AI training:** The reviewed Kubernetes documentation notice and CC BY 4.0 text do not contain a Kubernetes-specific AI-training clause. The licence's reproduction/adaptation grant is broad, but this audit does not make a final legal determination about model weights, generated outputs or whether every stage of a training pipeline is within the licensed rights. Keep the source conditional and preserve provenance/attribution; obtain legal review before final corpus approval.
- **Attribution:** Preserve the page title, exact canonical URL, author/contributor attribution, copyright notice, CC BY 4.0 link and any modification notice. Keep attribution data in the per-example manifest and provide attribution in the corpus documentation or other reasonable form required by the licence and the way the material is shared.
- **Third-party project text:** HOLD or EXCLUDE unless the original rights holder and licence are independently identified. The content guide's rules about what may be hosted on kubernetes.io are editorial/content-admission rules, not proof that Kubernetes owns or can relicense third-party prose.
- **Images, diagrams, screenshots, logos and other assets:** Exclude from the text corpus unless the exact asset notice grants compatible rights. The documentation licence should not be assumed to cover every embedded media asset, trademark or logo.
- **Code and configuration examples:** Keep separate from prose. The website source repository has a CC BY 4.0 documentation notice, but code samples may have distinct file-level notices or other licences. The separate Kubernetes software repository is Apache-2.0; that does not automatically establish the licence of every code example embedded in a documentation page.
- **Translations:** Restrict any initial candidate to the English content/en/docs tree. Other language folders contain translations with their own contributors, provenance and possible source/version differences. Do not mix translated text with the English source without separate tracking.
- **Canonical external links and dual-sourced material:** Links to third-party canonical documentation do not transfer rights in the linked page to Kubernetes. Avoid copying external content simply because a Kubernetes page links to it.
- **Versioning and accuracy:** Kubernetes documentation is version-sensitive and includes versioned documentation for multiple releases. Pin the exact Git commit, source file, documentation version, publication/update date and Kubernetes release. Deduplicate content repeated across release versions, mark deprecated APIs and remove obsolete instructions from the current knowledge subset unless historical context is intentional.
- **Quality:** The style guide provides consistent terminology, concise prose, code formatting and version-specific example guidance. Nonetheless, pages may include navigation, admonitions, shortcodes, tables, command output, YAML, shell commands and API schemas. Parse structural elements carefully and separate prose from code and structured examples.
- **Privacy and security:** Use only public documentation. Exclude private contributor discussions, account information, issue/PR comments, security-sensitive unpublished material and personal data not necessary for the text corpus.
- **Mutable repository:** main and live documentation pages change over time. A future corpus manifest must pin a repository commit SHA, exact file paths, content hashes and licence notices rather than rely on a mutable branch or current web page.

## Candidate handling rules

1. Prioritise only the English Kubernetes documentation tree, especially explanatory guides, concepts and task prose.
2. Pin the exact kubernetes/website commit and preserve each selected file's path, page title, canonical URL, copyright notice, contributors and licence.
3. Keep CC BY 4.0 prose separate from code/configuration examples, images, diagrams, logos, translations and third-party excerpts.
4. Exclude or hold content whose source/author/rights-holder cannot be established or whose individual notice differs from the repository default.
5. Preserve CC BY 4.0 attribution and indicate modifications where required; retain licence text/link and provenance in corpus manifests.
6. Deduplicate across Kubernetes release versions and retain the release/version lineage for each page.
7. Do not use the content guide's third-party inclusion rules as a substitute for the third party's own licence.
8. No website crawl, repository clone, file download, sample, account action, contributor contact or licence acceptance is implied by this audit.

## Final disposition

| Material class | Disposition | Reason |
|---|---|---|
| English Kubernetes-authored explanatory documentation prose | HIGH-PRIORITY CONDITIONAL | Repository and live English footer identify CC BY 4.0; verify exact files and attribution |
| Third-party project prose hosted or referenced by Kubernetes | HOLD / EXCLUDE | Hosting/linking does not transfer third-party rights |
| Code/configuration examples and machine-readable snippets | HOLD as separate code/data class | May carry distinct file-level notices/licences; not ordinary prose |
| Images, diagrams, screenshots and logos | EXCLUDE / HOLD | Separate asset/trademark rights may apply |
| Translated documentation | HOLD for separate review | Distinct contributor and source-version provenance |
| Versioned documentation from old releases | CONDITIONAL with version pinning | Duplicate, obsolete and deprecated content needs explicit labels |
| Public docs with clear CC BY 4.0 provenance | CONDITIONAL | Attribution, exact-file scope and legal review of AI-training/model-output questions remain |

## Acquisition and processing status

No documentation page was scraped, downloaded in bulk, sampled or processed. No repository clone, API call, account creation, contact, permission request, licence acceptance, acquisition, tokenisation, source approval or split assignment occurred. No source has been approved for training.

No model, tokenizer, training, evaluation, application, infrastructure or paid-service changes were made. Documentation-only research; no local tests run.

## Sources

- https://github.com/kubernetes/website/blob/main/LICENSE
- https://github.com/kubernetes/website/blob/main/i18n/en/en.toml
- https://kubernetes.io/docs/contribute/style/content-guide/
- https://kubernetes.io/docs/contribute/style/style-guide/
- https://kubernetes.io/docs/contribute/new-content/
- https://v1-37.docs.kubernetes.io/blog/2020/05/third-party-dual-sourced-content/
- https://creativecommons.org/licenses/by/4.0/
