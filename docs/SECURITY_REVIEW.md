# Security review

## Current policy

Keep repository access limited to authorized collaborators. Use least-privilege credentials, read-only workflow permissions where possible, and full commit SHA pins for GitHub Actions. Review dependency updates before adoption. Never commit credentials.

## Verification

A previously reported Gitleaks 8.30.1 scan on 2026-12-07 found no leaks in 329 commits (exit code 0). This is historical evidence, not a scan of the current HEAD. Pattern-based scanning does not establish absence of all secrets or privacy risks.

The current export does not contain Git objects or live GitHub settings. Current HEAD scan and owner verification remain pending; no new security clearance is claimed.

Before release, run `gitleaks git --log-opts="--all" --verbose --redact=100 .` and record the scanned commit and result. Independently verify repository access, branch and tag protection, installed apps and Actions settings. Do not assume server-side protections are enforced.
