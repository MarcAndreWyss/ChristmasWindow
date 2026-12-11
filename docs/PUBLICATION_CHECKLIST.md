# First public release checklist

Release baseline: V1.50.2. Preparation reviewed on 2026-12-11. Technical acceptance is not public distribution clearance. This checklist records release criteria and preparation evidence, not authorization to publish.

## Release gates

| Gate | Status | Required evidence |
|---|---|---|
| Application scope | Accepted for planning | Owner approved deferring new features and cosmetic animation refinements. |
| Technical baseline | Verified | The HTML at tag `v1.50.2` matches the application tested on main. On 2026-12-11, all 26 quality checks and ten exact visual regression scenarios passed. See artifact identity below. |
| Security | Reviewed within scope | No open Dependabot alerts reported on 2026-12-11. This is not a comprehensive vulnerability audit. |
| Privacy and history | Reviewed within scope | Publication refs and reachable history reviewed before release. This does not guarantee the absence of all sensitive information. |
| Rights and provenance | Partially documented; assessment remains open | The owner recalls that no external visual references were directly uploaded for reproduction or adaptation, but confirms providing links to external online resources during development. Artwork was developed iteratively with ChatGPT in response to project descriptions. Whether and to what extent linked resources influenced the artwork has not been independently verified. The owner's recollection is that ChatGPT may initially have generated individual images before the HTML application was developed. ChatGPT's training sources, access to linked resources and any other external image retrieval during generation cannot be established from the available record. The provenance and rights assessment of the original embedded artwork remains open; record the owner's recollection as such, not as independently verified technical evidence. See [AI development policy](AI_ASSISTED_DEVELOPMENT.md). |
| Third-party notices | Inventory documented; limitations recorded | See [third-party notices](../THIRD_PARTY_NOTICES.md). The inventory distinguishes runtime material from development/CI tools and explicitly records verification limitations; do not describe it as a complete transitive-dependency audit. |
| Preliminary legal assessment | Owner decision recorded | External legal advice is not mandatory for the initial free publication (2026-12-10). No independent legal opinion obtained; residual uncertainty about rights, enforceability and third-party claims remains. See [licensing policy](LICENSING.md). |
| Public documentation | Prepared | README documents download location, browser requirements, offline operation, AI assistance and test limitations. Recheck links and release availability after publication. Screenshots intentionally remain labelled V1.50.0. |
| Repository strategy | Confirmed | Publish main and existing version tags without rewriting tags. |
| Public repository settings | Partially confirmed | Default branch, Actions permissions and participation settings reviewed. Confirm visibility and available branch protection, rulesets and private vulnerability reporting at publication. External contributions remain deferred until suitable contributor terms are established. |
| Project name | Preliminary screening documented | See [trademark review](TRADEMARK_REVIEW.md); owner retained the name. Limited register screening is not legal clearance. |
| Publication authorization | Required | Explicit owner approval is required before publication, after review of remaining risks. |

## Evidence handling

Record dates, scope, tool versions, results and limitations. Do not publish sensitive findings or personal information.

## Artifact identity

The release baseline is V1.50.2, tagged `v1.50.2`. The verified SHA-256 of `christmas-window.html` is `f008c2c293db433f47d58058e05bcb2636d8c73a1976c9485014643cf897de63`. The tag commit was confirmed locally and the GitHub draft release asset digest matched on 2026-12-11. Verify the downloadable artifact after publication. If changes are required, apply normal versioning and release validation; do not move or rewrite existing tags. Do not publish or accept external contributions merely because this checklist exists.
