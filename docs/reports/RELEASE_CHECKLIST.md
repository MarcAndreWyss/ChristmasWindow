# V1.49.0 — release checklist

Historical release, CI and backup evidence below retains its original pre-rewrite commit identifiers. The corresponding rewritten release targets are `c290a86787ba463872b75a06a3d7f025f9c64bf6` (V1.49.0) and `831f8d67aeab9a969ca5dc31539a1dfcfdc1f079` (V1.50.0). The rewritten runtime baseline is `8512f89299af0103b5574bfcae20344193267105`. This does not change the original evidence or imply new test executions.

Preparation basis: V1.48.14.25, the five subsequent dependency updates and the V1.49.0 release candidate. See [final technical audit](FINAL_TECHNICAL_AUDIT.md) and [quality gates](QUALITY_GATES.md). Check items only with evidence for the relevant candidate.

- [x] Owner accepts A01 scope, approves A03 criteria and four runs, and requests A06 expansion; final release approval remains pending.
- [ ] Complete any additional historical motion and localization validation required by that decision.
- [x] Collect all four final-default A03 reports on commit `7baaba2` and record numeric measurements; all three limits met.
- [x] Record manual native visibility evidence and owner-accepted limitations separately.
- [x] Review mixed workflow logs and remaining A03 evidence; confirm final application hash and owner approval of evidence reuse after non-application changes.
- [x] Run a short experimental tabs diagnostic and verify classification and reporting (owner-reported run #22; native coverage remains inconclusive).
- [ ] Verify dependency/security status, repository settings and backup; repeat scans as needed for candidate scope.
- [ ] Harmonize release version, README, screenshots, changelog and exact source SHA-256.
- [ ] Verify historical identifiers in a clone containing all release tags; confirm reference bytes unchanged.
- [ ] Run full CI on exact candidate and inspect individual test results and artifacts.
- [x] Owner reports completed merge and release tag creation; see closure record below.
- [x] Publish standalone versioned HTML and release notes privately; verify downloaded artifact hash and offline launch.

Retain candidate commit, SHA-256, CI run identifier, test report, screenshot and motion review, performance measurements, security evidence and owner approval.

## Post-release closure record (2026-12-09)

The owner handover identifies V1.49.0 as the accepted stable technical baseline, with tag `v1.49.0` at `7dcb54f98654b99ae0da5ebb04255f36e71f8a73`. The owner reports successful final quality checks on `73e01ef` and experimental Runtime Diagnostics run #22 on that commit. These are owner-reported results; individual CI logs and Git objects were not supplied for this review.

The supplied release export contains `christmas-window.html` with SHA-256 `eff9a73f2bfb307d2b40d9d703d7e61708f83f892dbd987fb116bdec31e335eb`, matching the changelog. The supplied tag list contains 344 unique names. The owner reports that changes after runtime commit `7baaba2` did not modify the application. Independent comparison of those Git blobs and explicit acceptance of evidence reuse remain outstanding.

A byte-identical private release artifact, `christmas-window-v1.49.0.html`, and draft release notes were prepared. Local offline testing using Chromium 144.0.7559.96 was blocked at file navigation by `ERR_BLOCKED_BY_ADMINISTRATOR`; no application verdict can be inferred. Verify offline launch in the owner environment and the hash after any private release upload. Publication remains subject to the licensing policy and explicit owner approval.

Unchecked items above remain open evidence tasks, not a reversal of the owner's technical baseline decision. Preserve the existing release tag and historical records.

## Final evidence review (2026-12-09)

This update supersedes the outstanding evidence statements in the preceding record without changing the historical tag.

- Extended runtime stability run #3 (48322128897): full workflow logs and measurement artifacts reviewed; commit `7baaba2`, 60 minutes, mixed heap growth 2.112 MiB/h. Native visibility coverage remains inconclusive.
- Owner supplied a successful `git diff --exit-code 7baaba2 v1.49.0 -- christmas-window.html` result (exit code 0) and explicitly approved reuse of all four 60-minute runtime tests on 2026-12-09.
- Quality checks #87 (48342505424): logs identify temporary PR merge commit `c529c968`, integrating `73e01ef` into `5ed646d`; 25 tests and ten visual scenarios passed. Quality checks #88 (48347947786) also passed according to supplied test artifacts; its full workflow log was not reviewed.
- Owner supplied successful Git bundle verification and restoration evidence: complete reachable history, 344 tags, 1,852 restored objects, clean `git fsck --full`, restored HEAD `c36d52df337553ff1c1562122d5d7539b0128bd4`, release commit `7dcb54f98654b99ae0da5ebb04255f36e71f8a73`, and matching HTML SHA-256. Owner confirmed independent backup storage.
- Owner confirmed successful manual offline testing of the standalone HTML in Microsoft Edge on 2026-12-09. The earlier assistant-side browser policy limitation remains part of the historical record.

The owner supplied screenshots of the private GitHub Release marked Latest and a matching SHA-256 for the downloaded HTML on 2026-12-09. The download origin is owner-reported. Security/dependency and repository-settings evidence is not newly verified by this update. Public distribution clearance remains separate.

## V1.50.0 release closure (2026-12-09)

- Quality checks #91 (48356701357): 26 tests passed; ten visual scenarios passed with zero pixel and repeatability differences. The historical motion test reported 23,490 comparisons and localization reported 140 keys. The earlier run #90 required deliberate header-only baseline updates.
- The owner supplied terminal evidence of a successful fetch and zero-exit-code full repository diff between the tested CI commit and the final merge of PR #29. The annotated tag `v1.50.0` targets `dd338c121f0c7f73e981a6723f826fa4ce13163b` and was pushed successfully.
- The owner confirmed positive manual functional feedback in Edge, without individual step records, and confirmed that the downloaded private release asset matched SHA-256 `06ae825b95bc9cc9d3a4a769d24d8a4a98096be029bac8bbcd0954f11ac76705`.
- The standard runtime test passed. Extended 60-minute tests were not repeated for this release; no animation or simulation logic changes were intended. Native visibility automation remains inconclusive. Finite tests do not establish leak freedom.
- The private technical release is accepted. Public distribution clearance remains pending. The V1.49.0 checklist above is historical; residual technical and publication tasks are tracked in [ROADMAP.md](../ROADMAP.md). No historical tag is moved by this record.
