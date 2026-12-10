# First public release checklist

Planning baseline: V1.50.2, 2026-12-10. The private technical candidate is tagged `v1.50.2`. Private technical acceptance is not public distribution clearance. This checklist records preparation, not authorization to publish.

## Release gates

| Gate | Status | Required evidence |
|---|---|---|
| Application scope | Accepted for planning | Owner approved deferring new features and cosmetic animation refinements. |
| Technical baseline | V1.50.2 privately tagged; public release not authorized | Tag `v1.50.2` is present on `main`; post-merge quality checks passed according to the owner-provided GitHub result. The exact tag commit and final artifact digest must be confirmed from the local repository before publication. |
| Security | Previously reviewed; no new audit requested | Secret scans and security-related checks of the repository/history have been performed repeatedly during project preparation. Do not repeat them without a concrete change or new finding. Retain the existing private evidence; review only newly introduced refs or changes before publication. |
| Privacy and history | Previously reviewed; final scope confirmation only | Private information, credentials, history and metadata have already been reviewed repeatedly. Do not restart the audit. Before publication, confirm that the exact public candidate refs and assets are the same scope already reviewed; investigate only newly added or changed material. |
| Rights and provenance | Partially documented; 18 original PNG images remain open | Owner reports that no external visual references were uploaded and that artwork was developed iteratively with ChatGPT from project descriptions. The owner's recollection is that ChatGPT may initially have generated individual images before the HTML application was developed. ChatGPT's training sources and any possible external image retrieval during generation cannot be established from the available record. The provenance and rights assessment of the 18 original PNG images remains open; record the owner's recollection as such, not as independently verified technical evidence. See [AI development policy](AI_ASSISTED_DEVELOPMENT.md). |
| Third-party notices | Inventory documented; limitations recorded | See [third-party notices](../THIRD_PARTY_NOTICES.md). The inventory distinguishes runtime material from development/CI tools and explicitly records verification limitations; do not describe it as a complete transitive-dependency audit. |
| Preliminary legal assessment | Owner decision recorded | External legal advice is not mandatory for the initial free publication (2026-12-10). No independent legal opinion obtained; residual uncertainty about rights, enforceability and third-party claims remains. See [licensing policy](LICENSING.md). |
| Public documentation | Open | Review README, download instructions, supported environment, limitations and contact/contribution policy. |
| Repository strategy | Implemented; final candidate confirmation required | Separate private archive and cleaned publication candidate established. Confirm the exact refs intended for publication and preserve existing tags; do not repeat the completed history/backup audit absent a scope change. |
| Public repository settings | Partially reviewed; final publication configuration required | Before making the repository public or accepting external contributions, confirm the effective settings for issues, discussions, fork/PR workflow permissions, branch/ruleset behavior, security reporting and contribution policy. Account/plan limitations on ruleset enforcement must be stated accurately. |
| Project name | Preliminary screening documented | See [trademark review](TRADEMARK_REVIEW.md); owner retained the name. Limited register screening is not legal clearance. |
| Publication authorization | Open | Explicit owner approval after reviewing the remaining evidence and unresolved risks. |

## Evidence handling

Record dates, scope, tool versions, results and limitations. Keep raw secret findings, personal information and legal correspondence private; do not commit them to a repository intended for publication. Earlier security and privacy reviews are considered completed for the reviewed scope; retain their existing private evidence rather than repeating the same audits. Reopen a review only if the publication scope changes, new material is added, or a concrete finding requires it. Confirm that the final public candidate contains no refs or assets outside the reviewed scope.

## Artifact identity

The current private technical candidate is V1.50.2, tagged `v1.50.2`. The HTML SHA-256 recorded during preparation is `f008c2c293db433f47d58058e05bcb2636d8c73a1976c9485014643cf897de63`; verify this against the exact `christmas-window.html` at the tag before publication. Record the tag's full commit ID from the local repository as part of final evidence. This does not authorize public distribution. If any blocker requires changes, apply normal versioning and release validation; do not move or rewrite existing tags. Verify the downloadable artifact after publication. Do not publish or accept external contributions merely because this checklist exists.
