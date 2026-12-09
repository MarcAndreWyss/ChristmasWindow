# V1.49.0 — release checklist

Preparation basis: V1.48.14.25, the five subsequent dependency updates and the V1.49.0 release candidate. See [final technical audit](FINAL_TECHNICAL_AUDIT.md) and [quality gates](QUALITY_GATES.md). Check items only with evidence for the relevant candidate.

- [x] Owner accepts A01 scope, approves A03 criteria and four runs, and requests A06 expansion; final release approval remains pending.
- [ ] Complete any additional historical motion and localization validation required by that decision.
- [x] Collect all four final-default A03 reports on commit `7baaba2` and record numeric measurements; all three limits met.
- [x] Record manual native visibility evidence and owner-accepted limitations separately.
- [ ] Review mixed workflow logs and remaining A03 evidence; confirm final application hash and owner approval of evidence reuse after non-application changes.
- [x] Run a short experimental tabs diagnostic and verify classification and reporting (owner-reported run #22; native coverage remains inconclusive).
- [ ] Verify dependency/security status, repository settings and backup; repeat scans as needed for candidate scope.
- [ ] Harmonize release version, README, screenshots, changelog and exact source SHA-256.
- [ ] Verify historical identifiers in a clone containing all release tags; confirm reference bytes unchanged.
- [ ] Run full CI on exact candidate and inspect individual test results and artifacts.
- [x] Owner reports completed merge and release tag creation; see closure record below.
- [ ] Publish standalone versioned HTML and release notes; verify downloaded artifact hash and offline launch.

Retain candidate commit, SHA-256, CI run identifier, test report, screenshot and motion review, performance measurements, security evidence and owner approval.

## Post-release closure record (2026-12-09)

The owner handover identifies V1.49.0 as the accepted stable technical baseline, with tag `v1.49.0` at `7dcb54f98654b99ae0da5ebb04255f36e71f8a73`. The owner reports successful final quality checks on `73e01ef` and experimental Runtime Diagnostics run #22 on that commit. These are owner-reported results; individual CI logs and Git objects were not supplied for this review.

The supplied release export contains `christmas-window.html` with SHA-256 `eff9a73f2bfb307d2b40d9d703d7e61708f83f892dbd987fb116bdec31e335eb`, matching the changelog. The supplied tag list contains 344 unique names. The owner reports that changes after runtime commit `7baaba2` did not modify the application. Independent comparison of those Git blobs and explicit acceptance of evidence reuse remain outstanding.

A byte-identical private release artifact, `christmas-window-v1.49.0.html`, and draft release notes were prepared. Local offline testing using Chromium 144.0.7559.96 was blocked at file navigation by `ERR_BLOCKED_BY_ADMINISTRATOR`; no application verdict can be inferred. Verify offline launch in the owner environment and the hash after any private release upload. Publication remains subject to the licensing policy and explicit owner approval.

Unchecked items above remain open evidence tasks, not a reversal of the owner's technical baseline decision. Preserve the existing release tag and historical records.
