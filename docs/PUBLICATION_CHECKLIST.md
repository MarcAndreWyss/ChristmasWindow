# First public release checklist

Planning baseline: V1.50.0, 2026-12-09. Private technical acceptance is not public distribution clearance. This checklist records preparation, not authorization to publish.

## Release gates

| Gate | Status | Required evidence |
|---|---|---|
| Application scope | Accepted for planning | Owner approved deferring new features and cosmetic animation refinements. |
| Technical baseline | Private release accepted | See [release checklist](reports/RELEASE_CHECKLIST.md); verify exact artifact and current documentation checks. |
| Security | Open | Fresh secret scans of full local history and working tree; review findings privately, dependency alerts and workflow permissions. |
| Privacy and history | Open | Review all intended public refs, historical paths, content, author metadata, screenshots, release assets and GitHub metadata; obtain consent where required. |
| Rights and provenance | Partially documented | Owner declaration and intended historical licensing scope recorded in the [AI development policy](AI_ASSISTED_DEVELOPMENT.md) and [licensing policy](LICENSING.md); owner must review remaining rights uncertainties before authorization. |
| Third-party notices | Inventory documented | See [third-party notices](../THIRD_PARTY_NOTICES.md); review documented license verification limitations before authorization. |
| Preliminary legal assessment | Owner decision recorded | External legal advice is not mandatory for the initial free publication (2026-12-10). No independent legal opinion obtained; review residual risks before authorization. See [licensing policy](LICENSING.md). |
| Public documentation | Open | Review README, download instructions, supported environment, limitations and contact/contribution policy. |
| Repository strategy | Implemented, final review pending | Separate private archive and cleaned publication candidate established; verify all intended public refs and preserve existing tags. |
| Public repository settings | Open | Review fork/PR workflow permissions, branch protection, issue handling, security reporting and contribution policy before accepting external contributions. |
| Project name | Preliminary screening documented | See [trademark review](TRADEMARK_REVIEW.md); owner retained the name. Limited register screening is not legal clearance. |
| Publication authorization | Open | Explicit owner approval after reviewing evidence and unresolved risks. |

## Evidence handling

Record dates, scope, tool versions, results and limitations. Keep raw secret findings, personal information and legal correspondence private; do not commit them to a repository intended for publication. A clean automated scan is not proof of absence of sensitive information. The current archive contains a tracked snapshot, not the complete Git history or GitHub metadata. Review those separately in the owner's clone and GitHub account.

## Artifact identity

The intended application is V1.50.0, SHA-256 `06ae825b95bc9cc9d3a4a769d24d8a4a98096be029bac8bbcd0954f11ac76705`. A proposed V1.50.1 will update pending-clearance notices and version metadata only after authorization; no functional or animation change is planned. If legal or other blockers require changes, apply normal versioning and release validation. Verify the downloadable artifact after publication. Do not publish or accept external contributions merely because this checklist exists.
