# First public release checklist

Planning baseline: V1.50.2, 2026-12-10. The private technical candidate is tagged `v1.50.2`. Private technical acceptance is not public distribution clearance. This checklist records preparation, not authorization to publish.

## Release gates

| Gate | Status | Required evidence |
|---|---|---|
| Application scope | Accepted for planning | Owner approved deferring new features and cosmetic animation refinements. |
| Technical baseline | V1.50.2 privately tagged; public release not authorized | Tag `v1.50.2` is present on `main`; post-merge quality checks passed according to the owner-provided GitHub result. The exact tag commit and final artifact digest must be confirmed from the local repository before publication. |
| Security | Review current scope | Confirm security checks for the intended distribution. |
| Privacy and history | Review current scope | Confirm that published material contains no private information or credentials. |
| Rights and provenance | Partially documented; assessment remains open | Owner reports that no external visual references were uploaded and that artwork was developed iteratively with ChatGPT from project descriptions. The owner's recollection is that ChatGPT may initially have generated individual images before the HTML application was developed. ChatGPT's training sources and any possible external image retrieval during generation cannot be established from the available record. The provenance and rights assessment of the original embedded artwork remains open; record the owner's recollection as such, not as independently verified technical evidence. See [AI development policy](AI_ASSISTED_DEVELOPMENT.md). |
| Third-party notices | Inventory documented; limitations recorded | See [third-party notices](../THIRD_PARTY_NOTICES.md). The inventory distinguishes runtime material from development/CI tools and explicitly records verification limitations; do not describe it as a complete transitive-dependency audit. |
| Preliminary legal assessment | Owner decision recorded | External legal advice is not mandatory for the initial free publication (2026-12-10). No independent legal opinion obtained; residual uncertainty about rights, enforceability and third-party claims remains. See [licensing policy](LICENSING.md). |
| Public documentation | Reviewed in current main export; no further content changes identified | README documents the standalone HTML, browser requirements, offline operation, download location after authorization, application limitations, AI-assisted development and test scope. `CONTRIBUTING.md` and `SECURITY.md` define the current participation and vulnerability-reporting policies. Recheck links and displayed release availability when publication is authorized. Screenshots intentionally remain labelled V1.50.0 because they depict that captured version. |
| Repository strategy | Confirm scope | Confirm intended publication refs and preserve existing tags. |
| Public repository settings | Owner-side confirmation required; not verifiable from ZIP | The repository files contain `SECURITY.md` and `CONTRIBUTING.md`, and the workflow configuration is included in the export. The ZIP does not expose effective GitHub account/repository settings. Before publication, the owner must confirm repository visibility, default branch, rulesets/branch protection, Actions permissions, Issues/Discussions and private vulnerability reporting. External contributions remain deferred until suitable contributor terms are established. |
| Project name | Preliminary screening documented | See [trademark review](TRADEMARK_REVIEW.md); owner retained the name. Limited register screening is not legal clearance. |
| Publication authorization | Open | Explicit owner approval after reviewing the remaining evidence and unresolved risks. |

## Evidence handling

Record dates, scope, tool versions, results and limitations. Do not publish sensitive findings or personal information.

## Artifact identity

The current private technical candidate is V1.50.2, tagged `v1.50.2`. The HTML SHA-256 recorded during preparation is `f008c2c293db433f47d58058e05bcb2636d8c73a1976c9485014643cf897de63`; verify this against the exact `christmas-window.html` at the tag before publication. Record the tag's full commit ID from the local repository as part of final evidence. This does not authorize public distribution. If any blocker requires changes, apply normal versioning and release validation; do not move or rewrite existing tags. Verify the downloadable artifact after publication. Do not publish or accept external contributions merely because this checklist exists.
