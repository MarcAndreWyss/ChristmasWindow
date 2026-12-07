# V1.49.0 — release checklist (proposed)

No release authorization implied. Existing evidence is for V1.48.14.14, not the future release candidate.

- [ ] Owner approves remediation plan and quality gates.
- [ ] Complete residual source review and resolve or explicitly disposition findings A01–A18.
- [ ] Harmonize embedded and external documentation; preserve archived evidence.
- [ ] Implement and validate compiler API, localization, offline and regression test improvements.
- [ ] Review historical V1.26 motion mapping and screenshot baselines.
- [ ] Complete extended runtime measurements against approved thresholds.
- [ ] Verify current dependency/security status and GitHub permissions; retain verified backup.
- [ ] Set release version consistently in application and documentation; record source hash and changelog.
- [ ] Run full CI on exact release candidate; inspect individual test results and artifacts.
- [ ] Review diff against prior baseline and confirm historical refs unchanged.
- [ ] Owner approves merge and creates new release tag without rewriting existing tags.
- [ ] Publish standalone versioned HTML and release notes; verify downloaded artifact hash and offline launch.

Evidence to retain: candidate commit, SHA-256, CI run identifier, test report, screenshot and motion review, performance measurements, security review and owner approval.
