# Quality gates

Commit identifiers in historical CI and runtime evidence below are original pre-rewrite identifiers. The corresponding rewritten commits are `d9a2634bc680877ec5bb0f85c60e41c71c0707ca` (prior defaults), `8512f89299af0103b5574bfcae20344193267105` (final defaults), `66293377e7229b0b9a55e25d5aba5ab01b22ca77` (final checks) and `c290a86787ba463872b75a06a3d7f025f9c64bf6` (V1.49.0). Temporary CI merge identifiers remain unchanged. These mappings do not represent new test executions.

These are acceptance criteria, not current test results. The owner approved the A03 runtime limits and four runs for V1.49.0.

## Every application change

- Node syntax and TypeScript 5.8.3 strict check with no unused locals/parameters; compiler API direct-any check with fixtures.
- All registered test modules pass in one CI run; report individual exit codes, duration and timeouts. Timeout is not pass.
- Catalog key and placeholder parity, dynamic language switch, valid DOM references and no unexpected browser errors.
- Deterministic SVG regression against designated technical baseline; explicit capture dimensions and seed; any intended differences reviewed.
- Preserve offline single-file architecture, public DOM IDs, CSV schema, drawing order and random sequence unless explicitly approved.
- Application identity, documentation and changelog agree; historical files and tags remain unchanged.

## Stable release additional gates

- Actual file:// launch with network blocked; no unexpected external requests.
- Existing historical motion coverage accepted by the owner for V1.49.0 (A01); residual scope is documented in FINAL_TECHNICAL_AUDIT.md.
- Reviewed screenshot baselines across representative viewport sizes, both languages and lighting/weather states. Document browser, fonts and pixel tolerance.
- Complete the four A03 runs and review their evidence against the criteria below.
- Dependency and security review, current GitHub settings verified by owner, current history scan and backup verification.
- No unresolved P0/P1 unless explicitly reclassified with evidence; remaining P2–P4 disposition documented.

## A03 — V1.49.0 runtime acceptance

Run all four workflows on the same release candidate commit, not on the previous main revision. Record run IDs, commit SHA, application version, browser version and artifact names.

| Workflow | Scenario | Duration | Recording | Maximum endpoint heap growth |
|---|---|---|---|---|
| Extended runtime stability | Mixed | 60 min | Default | No numeric heap limit specified |
| Memory and runtime diagnostics | Idle | 60 min | Off | 2 MiB/h |
| Memory and runtime diagnostics | Idle | 60 min | On | 5 MiB/h |
| Memory and runtime diagnostics | Cache | 60 min | Off | 3 MiB/h |

All runs must complete at least 3600 seconds of exercise, with no JavaScript errors, crashes or failed operations, and exactly one main SVG scene at the existing checkpoints. Performance history must not exceed 86,400 entries; recording-off diagnostic samples must contain zero entries. Review DOM and event-listener trends for evidence of unbounded growth; no numeric DOM or listener limit was approved. No simulation-time catch-up after backgrounding is permitted.

Calculate endpoint heap growth in MiB/h as `(last.heap_used_bytes_after_gc - first.heap_used_bytes_after_gc) / 1048576 * 3600 / (last.elapsed_seconds - first.elapsed_seconds)`. Use the actual sample interval, not workflow wall-clock time. Negative growth is retained. Review intermediate samples and endpoint snapshots as well; a finite run cannot prove absence of leaks or bound GPU memory.

Review `runtime.json` and the three `diagnostics.json` reports, workflow logs and available snapshots. A successful workflow alone is not numeric acceptance. The mixed report does not record performance history counts or a complete error list; use existing assertions, logs and separate targeted tests for those properties, and identify missing evidence explicitly. Native visibility and simulation catch-up are assessed separately using the manual procedure in ../RUNTIME_STABILITY.md; simulated coverage is not native evidence. The historical .23 Edge report is not a fresh candidate test. Do not infer native coverage from mixed-run visibility attempts. Missing or failed required evidence leaves the release gate open.

| Run | Run ID / commit | Result / measured growth | Disposition |
|---|---|---|---|
| Mixed | 48302628631 / 78d8d5c | Completed; +3.288 MiB/h | Prior defaults; rerun |
| Idle off | 48302698169 / 78d8d5c | Completed; +0.780 MiB/h | Prior defaults; rerun |
| Idle on | 48302771396 / 78d8d5c | Completed; +1.536 MiB/h | Prior defaults; rerun |
| Cache off | 48302842459 / 78d8d5c | Completed; +1.188 MiB/h | Prior defaults; rerun |

The four uploaded reports identify commit `78d8d5c12a8640feefa296c8540d25233d3ea9a1`, Chromium 159.0.8154.6 and V1.49.0. Each completed at least 3600 seconds. Diagnostic errors and warnings were empty; recording-off samples contained zero rows and idle-on ended with 3375 rows. Mixed visibility attempts did not establish native background coverage. The diagnostic heap rates meet the approved limits for that commit. Workflow logs were not included in these archives. Startup defaults subsequently changed; all four runs remain required on the final candidate under the same-commit rule.

### Final-default runtime evidence (2026-12-09)

All four reports identify V1.49.0, commit `7baaba2d7a2866ce8c6908b7619949db1a4a9dc2`, Chromium 159.0.8154.6 and attempt 1. Each reports completed status and 72 cycles or operations.

| Scenario | GitHub run ID (number) | Exercise seconds | Heap growth (MiB/h) | Artifact |
|---|---|---:|---:|---|
| Mixed | 48322128897 (#3) | 3600.10 | +2.112 | `extended-runtime-stability-20261209-141837Z-v1.49.0-mixed-60min-perf-default-run3-attempt1` |
| Idle off | 48327199977 (#19) | 3600.11 | +1.157 | `runtime-diagnostics-20261209-144333Z-v1.49.0-idle-60min-perf-off-run19-attempt1` |
| Idle on | 48327242026 (#20) | 3600.15 | +1.767 | `runtime-diagnostics-20261209-144350Z-v1.49.0-idle-60min-perf-on-run20-attempt1` |
| Cache off | 48327298297 (#21) | 3600.12 | +1.344 | `runtime-diagnostics-20261209-144413Z-v1.49.0-cache-60min-perf-off-run21-attempt1` |

All three numeric limits are met. Diagnostic errors and warnings are empty; recording-off samples contain zero rows, idle-on peaks at 3362 rows. Diagnostic listener counts remain 43, 56 and 56 respectively. Mixed listeners rise from 29 to 55; all 72 visibility attempts are visible-to-visible. Cache operations complete with SVG restoration. Heap trends are observational, not proof of leak freedom. The mixed report lacks a complete error list and recording counts; workflow logs and final CI evidence remain required. Later documentation and diagnostic-classification commits do not change the application SHA-256; final CI and a short experimental tabs run remain pending. The owner must confirm the actual final tree and approve reuse of the same-application runtime evidence.

### Manual native visibility evidence

Owner-provided `background-manual-v1.49.0-2026-12-09T14-56-10-348Z.json`: Edge 158 on Windows, V1.49.0, 505.54 seconds, 418 observations, no captured errors. Two hidden intervals of approximately 109 seconds each show unchanged simulation time and performance sample counts at transition boundaries, followed by resumed progress. The report does not identify the commit or distinguish tab switching from minimization; the owner accepted this limitation. Native manual validation is accepted separately from automated visibility coverage.

### Experimental native visibility diagnostics

The explicitly selected `tabs` scenario is not a mandatory quality gate and is excluded from `all`. An inconclusive result means native coverage is missing, even if the workflow is green. Actual diagnostic errors and observed application regressions remain failures. Manual native evidence and mandatory simulated background tests remain required; no approved runtime thresholds are changed.

### Post-release evidence update (2026-12-09)

The owner reports successful final quality checks on `73e01ef`, successful verification of experimental classification in Runtime Diagnostics run #22 on that commit, and creation of `v1.49.0` at `7dcb54f98654b99ae0da5ebb04255f36e71f8a73`. The preceding pending statements describe the earlier evidence snapshot. Native automated visibility coverage remains inconclusive. Full mixed workflow logs, individual CI results, backup evidence and independent Git blob comparison remain outstanding for this review. See [release checklist](RELEASE_CHECKLIST.md) for closure status. No acceptance thresholds have changed.

### Final evidence review (2026-12-09)

Full mixed workflow logs and individual CI results have now been reviewed. Quality checks #87 tested the temporary PR merge commit `c529c968` integrating `73e01ef`; all 25 tests and ten visual scenarios passed. The owner supplied a successful Git comparison of the runtime and release HTML, approved runtime evidence reuse, confirmed independent backup storage after a successful restore test, and confirmed manual offline launch and functionality in Edge. See the final evidence review in [release checklist](RELEASE_CHECKLIST.md). No thresholds or native visibility classifications have changed.
