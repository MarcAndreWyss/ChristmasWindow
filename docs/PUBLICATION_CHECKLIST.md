# Publication checklist and preparation record

Initial publication preparation record: V1.50.5, updated on 2026-12-20. This document retains the preparation evidence and defines release criteria. It does not itself record or grant publication authorization. Release-specific validation results belong to the exact Git revision and GitHub release record.

## Release gates

| Gate | Preparation basis | Evidence and requirements |
|---|---|---|
| Application scope | Owner decision | Preserve the accepted functionality; defer new features and cosmetic animation refinements until separately approved. |
| Technical baseline | Release-specific verification | V1.50.5 changes the application version identifier and localized licensing explanations, together with repository documentation. The embedded license, additional terms and notice remain unchanged. Require a successful full CI run for the exact release revision before tagging; see the [release checklist](reports/RELEASE_CHECKLIST.md). |
| Security | Reviewed within scope | No open Dependabot alerts reported on 2026-12-11. This is not a comprehensive vulnerability audit. |
| Privacy and history | Reviewed within scope | Publication refs and reachable history reviewed before release. This does not guarantee the absence of all sensitive information. |
| Rights and provenance | Partially documented; assessment remains open | The owner recalls that no external visual references were directly uploaded for reproduction or adaptation, but confirms providing links to external online resources during development. Artwork was developed iteratively with ChatGPT in response to project descriptions. Whether and to what extent linked resources influenced the artwork has not been independently verified. The owner's recollection is that ChatGPT may initially have generated individual images before the HTML application was developed. ChatGPT's training sources, access to linked resources and any other external image retrieval during generation cannot be established from the available record. The provenance and rights assessment of the original embedded artwork remains open; record the owner's recollection as such, not as independently verified technical evidence. See [AI development policy](AI_ASSISTED_DEVELOPMENT.md). |
| Third-party notices | Inventory documented; limitations recorded | See [third-party notices](../THIRD_PARTY_NOTICES.md). The inventory distinguishes runtime material from development/CI tools and explicitly records verification limitations; do not describe it as a complete transitive-dependency audit. |
| Preliminary legal assessment | Owner decision recorded | External legal advice is not mandatory for the initial free publication (2026-12-10). No independent legal opinion obtained; residual uncertainty about rights, enforceability and third-party claims remains. See [licensing policy](LICENSING.md). |
| Public documentation | Scope documented | README documents download location, browser requirements, offline operation, AI assistance, test limitations and the actual installation. The exterior photograph is owner-provided and selected for inclusion; include it in the final consent and privacy review. No interior or equipment-label photographs are included. Verify the release links and downloadable archive. Application screenshots intentionally remain labelled V1.50.0. |
| Repository strategy | Owner decision | Restrict public distribution to the approved repository and version history. Preserve main and existing version tags; do not rewrite tags. |
| Repository settings | Owner-side verification | Default branch, Actions permissions and participation settings were reviewed during preparation. Confirm effective settings, including visibility, available branch protection, rulesets and private vulnerability reporting, as appropriate. External contributions remain deferred until suitable contributor terms are established. |
| Project name | Preliminary screening documented | See [trademark review](TRADEMARK_REVIEW.md); owner retained the name. Limited register screening is not legal clearance. |
| Publication authorization | Owner approval | Obtain explicit owner approval after review of the validation evidence, rights, privacy and residual risks. Only the owner authorizes publication and any visibility change. |

## Evidence handling

Record dates, scope, tool versions, results and limitations. Do not publish sensitive findings or personal information.

## Artifact identity

V1.50.5 corresponds to release tag `v1.50.5`. The HTML SHA-256 is `74c19f9105a7e69dd389f0ba58a952a18e34bd8d0bd0475f749a5901f6436fff`. The tag must identify the successfully validated revision, and the downloadable HTML must match its digest. Record release-specific CI results and artifact verification in GitHub rather than requiring a new commit just to record the validation of a prior commit. Verify the published download and retain evidence of owner authorization. Do not move or rewrite existing tags.
