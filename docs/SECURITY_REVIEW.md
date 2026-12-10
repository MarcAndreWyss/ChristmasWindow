# Security review

The commit identifiers in this review refer to the original, pre-rewrite evidence. The corresponding rewritten baseline is `575e81426f4d86ecde96cf342dd46853672b6599`.

## Current policy

Keep repository access limited to authorized collaborators. Use least-privilege credentials, read-only workflow permissions where possible, and full commit SHA pins for GitHub Actions. Review dependency updates before adoption. Never commit credentials.

## Repository settings (owner screenshots, 2026-12-09)

- Private repository; no collaborators, deploy keys, installed GitHub Apps or repository webhooks shown.
- No Actions repository/environment secrets or variables shown. Account credentials and other secret scopes were not reviewed.
- Dependency graph, Dependabot alerts, malware alerts, security updates and grouped security updates enabled. Automatic dependency submission disabled.
- GitHub-created and owner Actions allowed; no general third-party allowance; full commit SHA pins required. Default token permissions are read-only for contents and packages. Fork workflows, Actions PR creation/approval and cross-repository workflow access disabled.
- Repository retention set to 30 days in the owner screenshot; quality artifacts retain 14 days and manual diagnostics 30 days.
- Branch protection is deliberately not enforced. Owner reviews PRs and waits for passing checks against current main before merging. This is a procedural control, not a server-enforced guarantee.

## Dependencies and workflows

Pillow was updated from 12.3.0 to 13.0.0 in PR #10; GitHub subsequently showed 0 open and 43 closed Dependabot alerts. This is not proof of absence of vulnerabilities. Python requirements pin Pillow and Playwright; CI pins TypeScript 5.8.3. Node/Python patch versions, OS packages and transitive dependencies are not fully locked. All three workflows declare contents: read and use full SHA pins for GitHub-created actions. Checkout credentials are not persisted. Monthly Dependabot version updates cover pip and GitHub Actions; routine minor/patch updates are grouped and major updates remain separate. Security updates remain enabled in repository settings. Review all updates before merging; no automatic merge is configured here.

## Verification

On 2026-12-09, the owner ran Gitleaks 8.30.1 locally against the release/v1.48.14.24 working tree, based on commit `f4656162f7c5befd8e3c6b7ee4a67b67d039d6c4`.

| Check | Scope | Result |
|---|---|---|
| `gitleaks git --log-opts="--all" --verbose --redact=100 .` | 353 commits reachable from local refs; approximately 15.92 MB | No leaks found (2.24 s) |
| `gitleaks dir --redact=100 .` | Working directory with the release patch applied; approximately 21.40 MB | No leaks found (212 ms) |
| Historical release identifiers | 13 releases, V1.48.14.15 through V1.48.14.23 | Verified |
| Current release identifiers | V1.48.14.24 | Verified |
| `git diff --check` | Tracked working-tree changes | No errors reported |

Results are based on owner-provided terminal screenshots; numeric exit codes were not captured. The scans preceded this documentation update and do not attest to the final release commit. Pattern-based scanning cannot establish absence of all secrets or vulnerabilities. Do not upload unredacted findings. PR #19 quality checks passed according to the owner screenshot. Live Dependabot configuration execution remains unverified. Native background validation is outside the scope of this security review.
