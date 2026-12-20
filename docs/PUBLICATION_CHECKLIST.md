# First public release checklist

Proposed release baseline: V1.50.5. Preparation updated on 2026-12-20. Technical acceptance is not public distribution clearance. This checklist records release criteria and preparation evidence, not authorization to publish.

## Release gates

| Gate | Status | Required evidence |
|---|---|---|
| Application scope | Accepted for planning | Owner approved deferring new features and cosmetic animation refinements. |
| Technical baseline | Validation pending | V1.50.4 quality checks were reported successful by the owner. V1.50.5 changes only the application version identifier and repository documentation, including the exterior installation photograph and future roadmap. Require a successful full CI run before tagging. |
| Security | Reviewed within scope | No open Dependabot alerts reported on 2026-12-11. This is not a comprehensive vulnerability audit. |
| Privacy and history | Reviewed within scope | Publication refs and reachable history reviewed before release. This does not guarantee the absence of all sensitive information. |
| Rights and provenance | Partially documented; assessment remains open | The owner recalls that no external visual references were directly uploaded for reproduction or adaptation, but confirms providing links to external online resources during development. Artwork was developed iteratively with ChatGPT in response to project descriptions. Whether and to what extent linked resources influenced the artwork has not been independently verified. The owner's recollection is that ChatGPT may initially have generated individual images before the HTML application was developed. ChatGPT's training sources, access to linked resources and any other external image retrieval during generation cannot be established from the available record. The provenance and rights assessment of the original embedded artwork remains open; record the owner's recollection as such, not as independently verified technical evidence. See [AI development policy](AI_ASSISTED_DEVELOPMENT.md). |
| Third-party notices | Inventory documented; limitations recorded | See [third-party notices](../THIRD_PARTY_NOTICES.md). The inventory distinguishes runtime material from development/CI tools and explicitly records verification limitations; do not describe it as a complete transitive-dependency audit. |
| Preliminary legal assessment | Owner decision recorded | External legal advice is not mandatory for the initial free publication (2026-12-10). No independent legal opinion obtained; residual uncertainty about rights, enforceability and third-party claims remains. See [licensing policy](LICENSING.md). |
| Public documentation | Prepared | README documents download location, browser requirements, offline operation, AI assistance, test limitations and the actual installation. Review the exterior photograph for publication consent and privacy; no interior or equipment-label photographs are included. Recheck links and release availability after publication. Application screenshots intentionally remain labelled V1.50.0. |
| Repository strategy | Confirmed | Publish main and existing version tags without rewriting tags. |
| Public repository settings | Partially confirmed | Default branch, Actions permissions and participation settings reviewed. Confirm visibility and available branch protection, rulesets and private vulnerability reporting at publication. External contributions remain deferred until suitable contributor terms are established. |
| Project name | Preliminary screening documented | See [trademark review](TRADEMARK_REVIEW.md); owner retained the name. Limited register screening is not legal clearance. |
| Publication authorization | Required | Explicit owner approval is required before publication, after review of remaining risks. |

## Evidence handling

Record dates, scope, tool versions, results and limitations. Do not publish sensitive findings or personal information.

## Artifact identity

The proposed release baseline is V1.50.5, with intended tag `v1.50.5`. The prepared HTML SHA-256 is `334115ae5bcff371722a2f7d22211067ffa2038bd0e1ae088b5333859f4aa1bf`. Confirm the successful CI revision, tag identity and draft release asset digest before publication. Verify the downloadable artifact after publication. Do not move or rewrite existing tags. Explicit owner approval remains required.
