# Security review


## Current policy

Restrict write access and administrative privileges to authorized collaborators, regardless of repository visibility. Use least-privilege credentials, read-only workflow permissions where possible, and full commit SHA pins for GitHub Actions. Review dependency updates before adoption. Never commit credentials.

## Historical repository settings (owner screenshots, 2026-12-09)

- Private repository; no collaborators, deploy keys, installed GitHub Apps or repository webhooks shown.
- No Actions repository/environment secrets or variables shown. Account credentials and other secret scopes were not reviewed.
- Dependency graph, Dependabot alerts, malware alerts, security updates and grouped security updates enabled. Automatic dependency submission disabled.
- GitHub-created and owner Actions allowed; no general third-party allowance; full commit SHA pins required. Default token permissions are read-only for contents and packages. Fork workflows, Actions PR creation/approval and cross-repository workflow access disabled.
- Repository retention set to 30 days in the owner screenshot; quality artifacts retain 14 days and manual diagnostics 30 days.
- Branch protection is deliberately not enforced. Owner reviews PRs and waits for passing checks against current main before merging. This is a procedural control, not a server-enforced guarantee.

## Repository configuration review (2026-12-11)

The owner-provided configuration export and subsequent verification documented the repository settings on that date. Actions were enabled with read-only default workflow permissions, full SHA pinning and GitHub-owned Actions allowed. Approval of pull requests by Actions was disabled; private-repository fork workflows were disabled. The repository-level retention setting was 90 days; the workflow files specify 14 days for quality artifacts, 30 days for runtime diagnostics and 90 days for extended runtime stability artifacts. Dependabot alerts and automated security fixes were enabled, with no open Dependabot alerts reported on the date of review. These are historical owner-provided observations, not live configuration attestation. Review current settings as part of release authorization, including any settings that differ for public repositories.

## Dependencies and workflows

Pillow was updated from 12.3.0 to 13.0.0; GitHub subsequently showed 0 open and 43 closed Dependabot alerts. This is not proof of absence of vulnerabilities. Python requirements pin Pillow and Playwright; CI pins TypeScript 5.8.3. Node/Python patch versions, OS packages and transitive dependencies are not fully locked. All three workflows declare contents: read and use full SHA pins for GitHub-created actions. Checkout credentials are not persisted. Monthly Dependabot version updates cover pip and GitHub Actions; routine minor/patch updates are grouped and major updates remain separate. Security updates remain enabled in repository settings. Review all updates before merging; no automatic merge is configured here.

## Verification

On 2026-12-09, the owner ran Gitleaks 8.30.1 locally against the V1.48.14.24 working tree.

| Check | Scope | Result |
|---|---|---|
| `gitleaks git --log-opts="--all" --verbose --redact=100 .` | 353 commits reachable from local refs; approximately 15.92 MB | No leaks found (2.24 s) |
| `gitleaks dir --redact=100 .` | Working directory with the release patch applied; approximately 21.40 MB | No leaks found (212 ms) |
| Historical release identifiers | 13 releases, V1.48.14.15 through V1.48.14.23 | Verified |
| Current release identifiers | V1.48.14.24 | Verified |
| `git diff --check` | Tracked working-tree changes | No errors reported |

Results are based on owner-provided terminal screenshots; numeric exit codes were not captured. The scans preceded this documentation update and do not attest to the final release commit. Pattern-based scanning cannot establish absence of all secrets or vulnerabilities. Do not upload unredacted findings. Quality checks for that historical revision were reported successful by the owner. At the time of those checks, live Dependabot execution had not been verified. Native background validation is outside the scope of this security review.
