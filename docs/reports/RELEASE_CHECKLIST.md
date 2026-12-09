# V1.49.0 — release checklist

Preparation basis: V1.48.14.25, the five subsequent dependency updates and the V1.49.0 release candidate. See [final technical audit](FINAL_TECHNICAL_AUDIT.md) and [quality gates](QUALITY_GATES.md). Check items only with evidence for the relevant candidate.

- [x] Owner accepts A01 scope, approves A03 criteria and four runs, and requests A06 expansion; final release approval remains pending.
- [ ] Complete any additional historical motion and localization validation required by that decision.
- [x] Collect all four final-default A03 reports on commit `7baaba2` and record numeric measurements; all three limits met.
- [x] Record manual native visibility evidence and owner-accepted limitations separately.
- [ ] Review mixed workflow logs and remaining A03 evidence; confirm final application hash and owner approval of evidence reuse after non-application changes.
- [ ] Run a short experimental tabs diagnostic and verify classification and reporting.
- [ ] Verify dependency/security status, repository settings and backup; repeat scans as needed for candidate scope.
- [ ] Harmonize release version, README, screenshots, changelog and exact source SHA-256.
- [ ] Verify historical identifiers in a clone containing all release tags; confirm reference bytes unchanged.
- [ ] Run full CI on exact candidate and inspect individual test results and artifacts.
- [ ] Owner approves merge and creates new release tag without rewriting existing tags.
- [ ] Publish standalone versioned HTML and release notes; verify downloaded artifact hash and offline launch.

Retain candidate commit, SHA-256, CI run identifier, test report, screenshot and motion review, performance measurements, security evidence and owner approval.
