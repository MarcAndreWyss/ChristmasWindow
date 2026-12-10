# First public release checklist

Planning baseline: V1.50.1, 2026-12-10. The private technical candidate is tagged `v1.50.1` at commit `b3930129e95c444fb37d9497f68b87685c9dfbe0`. Private technical acceptance is not public distribution clearance. This checklist records preparation, not authorization to publish.

## Release gates

| Gate | Status | Required evidence |
|---|---|---|
| Application scope | Accepted for planning | Owner approved deferring new features and cosmetic animation refinements. |
| Technical baseline | V1.50.1 privately tagged; public release not authorized | Tag `v1.50.1` points to `b3930129e95c444fb37d9497f68b87685c9dfbe0`. GitHub quality checks #12 (PR) and #13 (`main`) passed; see the release evidence and verify the exact artifact before publication. |
| Security | Open | Fresh secret scans of full local history and working tree; review findings privately, dependency alerts and workflow permissions. |
| Privacy and history | Open | Review all intended public refs, historical paths, content, author metadata, screenshots, release assets and GitHub metadata; obtain consent where required. |
| Rights and provenance | Partially documented; historical visual review open | Owner reports that no external visual references were uploaded and that artwork was developed iteratively with ChatGPT from project descriptions. ChatGPT's training sources and any possible external image retrieval during generation cannot be established from the available record. Inspect historical SVG/drawing-function evolution and record any evidenced external assets or unresolved similarities; see [AI development policy](AI_ASSISTED_DEVELOPMENT.md). This is not independent originality or rights verification. |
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

The current private technical candidate is V1.50.1, SHA-256 `13f227a09a04597bd1466c651334f7f457648d7f09518aadf412fb6b5c471eec`. This digest identifies the `christmas-window.html` contained in the V1.50.1 audit export. The application version and changelog are aligned with tag `v1.50.1`. This does not authorize public distribution. If legal, security or other blockers require changes, apply normal versioning and release validation; do not move or rewrite the existing tag. Verify the downloadable artifact after publication. Do not publish or accept external contributions merely because this checklist exists.
