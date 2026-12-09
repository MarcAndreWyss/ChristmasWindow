# V1.49.0 — release checklist

Preparation basis: V1.48.14.25, the five subsequent dependency updates and the V1.49.0 release candidate. See [final technical audit](FINAL_TECHNICAL_AUDIT.md) and [quality gates](QUALITY_GATES.md). Check items only with evidence for the relevant candidate.

- [x] Owner accepts A01 scope, approves A03 criteria and four runs, and requests A06 expansion; final release approval remains pending.
- [ ] Complete any additional historical motion and localization validation required by that decision.
- [ ] Repeat all four A03 runs on the final candidate with revised startup defaults (prior-default evidence is recorded in QUALITY_GATES.md) and record measurements against approved criteria; record native visibility separately from simulated coverage.
- [ ] Verify dependency/security status, repository settings and backup; repeat scans as needed for candidate scope.
- [ ] Harmonize release version, README, screenshots, changelog and exact source SHA-256.
- [ ] Verify historical identifiers in a clone containing all release tags; confirm reference bytes unchanged.
- [ ] Run full CI on exact candidate and inspect individual test results and artifacts.
- [ ] Owner approves merge and creates new release tag without rewriting existing tags.
- [ ] Publish standalone versioned HTML and release notes; verify downloaded artifact hash and offline launch.

Retain candidate commit, SHA-256, CI run identifier, test report, screenshot and motion review, performance measurements, security evidence and owner approval.
