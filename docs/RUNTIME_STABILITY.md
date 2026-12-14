# Runtime stability

The regular quality suite exercises the live application for at least 60 seconds. Run `python tests/test_runtime_stability.py` directly or dispatch **Extended runtime stability** in GitHub Actions for a 3600-second run. The workflow becomes manually dispatchable once present on the default branch. The same test can be run locally with `CW_RUNTIME_SECONDS=3600` (PowerShell: `$env:CW_RUNTIME_SECONDS = '3600'`).

The test cycles routes, scene resets, wind strength, language, bitmap cache and lighting controls. It attempts tab visibility transitions and records the observed visibility states; headless Chromium may not actually hide the page. It records post-GC JavaScript heap, CDP DOM counters, document element count, task/script time and requestAnimationFrame intervals. Browser errors are checked by the shared browser helper. Reports are saved incrementally and uploaded even on failure where available.

A completed run is evidence of exercised behavior, not proof of absence of leaks. GC perturbs timing; rAF cadence is not actual rendered FPS. Cache completion is not asserted. Visibility coverage requires observed hidden/visible states or a separate headed test. The test uses the shared set_content harness; the separate offline test covers file navigation. No numeric performance or memory thresholds are enforced until representative measurements have been reviewed and approved. Compare equivalent cycle phases and environments before interpreting growth. Do not mark the extended quality gate satisfied solely from a green workflow.

## Practical observations on display resolution and power management

During manual testing reported by the project owner on 2026-12-11, the application ran smoothly on a desktop computer, while reduced animation smoothness was observed on a notebook with a 4K UHD display.

Reducing the display resolution to Full HD (1920 × 1080) improved performance. Some Chrome processes were also running in Windows Efficiency Mode. Disabling Efficiency Mode for affected processes, in combination with the reduced resolution, resulted in smooth operation on the tested notebook.

On Windows, users experiencing performance issues should check Task Manager, including individual processes in the browser process group. Efficiency Mode is not recommended for processes involved in animation rendering during dedicated display operation.

These observations are qualitative and hardware-specific. The individual effects of resolution, hardware capabilities and process power management have not been isolated through controlled benchmarking. Successful automated runtime and visual regression tests do not guarantee equivalent rendering performance across hardware, resolutions or power management settings.

See the [README](../README.md#performance-considerations) for user-facing recommendations.

## Isolated memory diagnostics (V1.48.14.20.1)

Dispatch **Memory and runtime diagnostics** on `main`. By default, six independent jobs run for 3600 seconds each, with a target 50-second sampling/operation interval, separate browser instances and headed Chromium under Xvfb. The existing mixed runtime workflow and regular quality suite are unchanged. Expect at least 360 runner minutes; wall-clock duration depends on concurrency. Each job uploads its own JSON report, endpoint V8 heap snapshots and a summary of node counts/self-size changes. Download all six artifacts for comparison.

| Scenario | Exercise |
| --- | --- |
| idle | Application with default settings, no control changes |
| reset | Scene reset only |
| cache | English cache status, enable and wait for ready, disable and wait for original SVG status |
| settings | Route, wind, language and lighting changes, without explicit reset |
| tabs | Open and close a second page in the same browser context; record actual visibility states |
| control | Blank page with the same external sampling and rAF probe |

Local example: `python tests/runtime_diagnostics.py idle --seconds 60 --interval 10`. Add `--headed` for a graphical browser, or `--no-snapshots` for a quick probe. Run `python tests/heap_snapshot_summary.py runtime-diagnostics-output/idle` to summarize endpoint snapshots. Snapshots can contain page strings and should be treated as diagnostic artifacts, not committed. A cache status timeout fails the scenario. Cache completion is based on the application's dashboard status, not direct GPU memory measurement. The cache scenario uses English and ensures performance measurement is enabled; these are potential confounders. The control does not reproduce application-specific instrumentation or rendering. Headed mode does not guarantee visibility transitions: `visibility_validated: false` explicitly means coverage is missing; since V1.48.14.20.2 this fails the tabs scenario. The tabs scenario differs from the previous mixed test (same context rather than separate contexts).

Endpoint snapshots perturb execution; the timed interval starts after the initial snapshot and ends before the final snapshot. Self-size changes are not retained sizes or proof of a leak; inspect retaining paths in Chromium DevTools if needed. Detachedness counts use V8's snapshot metadata when available. Compare post-warm-up trends, equivalent operation phases and environment; repeat with snapshots disabled if needed. No numeric thresholds or application fixes are introduced.

## Diagnostic reliability (V1.48.14.20.2)

Cache waits default to 120 seconds per phase (`--cache-timeout`); the localized dashboard remains the readiness indicator. Incomplete operations and warnings are recorded. Endpoint snapshots are attempted on failure and summarized when both files exist. Missing hidden/visible coverage fails the tabs scenario rather than silently passing. These changes do not establish a leak threshold or guarantee that the browser supports background visibility transitions.

## Configurable runtime diagnostics (V1.48.14.20.3)

In GitHub Actions, select **Memory and runtime diagnostics**, then **Run workflow** on `main`. Choose `all` (default) or one of `control`, `idle`, `reset`, `settings`, `tabs`, `cache`, and a duration of 5, 15, 30 or 60 minutes (default). Only the selected scenarios create runner jobs. The duration is passed in seconds and recorded in each existing `diagnostics.json` as `requested_seconds`, alongside `scenario`. Artifact names and failure handling are unchanged. Setup, snapshots and in-flight operations can add time beyond the requested interval. Short runs are diagnostic probes, not substitutes for the full comparable 60-minute suite.

## Background diagnostics and memory analysis (V1.48.14.20.4)

Select performance recording `on` (default) or `off` in the manual workflow. Each application sample records the actual enabled state and history length; control samples use null. Cache readiness uses read-only internal phase and entry count rather than dashboard text, so recording can remain off. The tabs scenario now minimizes and restores the actual browser window under Openbox/Xvfb and checks observed visibility events. This attempts window-background coverage, not proof of same-window tab switching or native browser throttling. The local Chromium 144 smoke test still reported visible throughout; CI coverage remains unverified. The diagnostic harness enables the read-only probe in its in-memory HTML copy, preserving normal startup. Missing coverage still fails. Local headed tests require a functioning window manager.

The application retains up to 86,400 performance rows at a nominal one-second sampling interval. Compare independent idle runs with recording on and off before attributing heap growth to leaks. Detached SVG nodes in the prior cache snapshot include references from objects with skin, light, hoof and split properties, consistent with deformable sheep legs; ultimate retaining roots have not been established. No application resource cleanup is changed.

## V1.48.14.21 investigation

Strong-edge retaining paths in the V1.48.14.20.4 cache and idle endpoint snapshots connect detached SVG elements through actor body parts to the herd lifecycle Map. The source intentionally retains one shepherd and up to eight sheep variants. These paths explain intentional retention, not all detached nodes; they do not establish an unbounded leak. Preserve reuse pending stronger evidence.

The bitmap cache already removes generated images, revokes owned object URLs, invalidates superseded requests and resets temporary canvas dimensions in finally. JavaScript heap snapshots do not measure physical bitmap or GPU allocations. The observed idle history growth is consistent with bounded performance recording; no storage format change is made without CSV equivalence and memory validation. Actual hidden/visible transitions remain unverified in CI; minimization alone is not evidence of visibility coverage.

Completed performance samples are retained as CSV strings, with only the latest typed row retained for dashboard refresh. The 86,400-sample limit and chronological export are unchanged. A focused ring test covers wrap and CSV representation; long-run memory savings require measurement. The tab scenario now tries a real tab switch before minimizing the window. Actual hidden/visible events remain mandatory; no simulated visibility is accepted as evidence.

## Diagnostic consolidation (V1.48.14.22)

Workflow titles identify scenario, requested duration and recording mode. Diagnostic artifact names include UTC launch time (immediately before the test), source application version, scenario, duration, recording mode, workflow run number and attempt. GitHub adds the ZIP extension. The JSON report records its own UTC start/end timestamps, source version, commit SHA and GitHub run identifiers; local runs have null GitHub identifiers unless supplied. Mixed stability tests label recording as `default`, not a controlled on/off experiment.

The regular suite now includes a simulated hidden-frame branch test using the actual source function with mocked dependencies. It verifies sampling suspension, scheduler invalidation, wind-buffer reset, clock rebasing and frame rescheduling, plus visible frame admission. It does not prove native visibility, throttling or full rendering recovery. The real tabs diagnostic remains strict and may fail in CI because Chromium does not report hidden under Xvfb.

For a Windows desktop check, open the HTML directly in a normal Chromium-based browser, enable performance recording, and use DevTools Console to run `document.addEventListener('visibilitychange', () => console.log(new Date().toISOString(), document.visibilityState))`. Switch to another tab in the same window for at least 30 seconds, return, then minimize and restore the window. Confirm actual hidden/visible events, resumed animation without a large movement jump, and no console errors. Record browser version, OS, observed events and results. This manual check is separate from the simulated test; do not mark native coverage complete without observations. The automated headed probe can also be attempted locally with `python tests/runtime_diagnostics.py tabs --seconds 300 --headed` after installing Playwright Chromium.

Python dependency caching uses the pinned requirements file; Chromium and OS packages are not cached. Quality artifacts are retained for 14 days, manual diagnostic artifacts for 30 days. Download evidence needed for longer retention. PR-only automatic quality checks remain unchanged; verify actual triggers in GitHub after merging.

## Background validation (V1.48.14.23)

Native visibility was observed manually in normal Edge on Windows. Isolated Playwright Chromium 143 probes on Windows did not observe transitions with default flags, diagnostic flags, or removal of the automation flag; manual interaction in the automated browser also failed to establish a complete transition. The root cause is unresolved. Keep the strict automated tabs scenario as an experimental diagnostic; a failure is missing coverage, not proof of an application defect. The simulated branch test remains mandatory.

For native functional acceptance, open `christmas-window.html?runtimeDiagnostics=1` as a local file in normal Edge (not Playwright). Enable performance recording, keep playback running at a fixed rate, and wait for samples. Review `tests/manual_background.js`, then execute it in the DevTools console (or as a DevTools snippet). Do not disable browser security protections. Wait five seconds, switch to another tab for at least 30 seconds, return for five seconds, minimize for at least 30 seconds, restore and wait five seconds. Observe whether animation resumes without a conspicuous jump. Execute `cwBackgroundFinish()` to download JSON. Record which action corresponds to each transition and any visual anomalies separately. Do not reload during recording.

Review both hidden/visible pairs, monotonic timestamps, enabled recording, playback rate and simulation time, sample counts before/after hidden periods, resumed visible progress and captured errors. A hidden interval may contain no timer callbacks because browsers throttle or suspend them. Compare boundary observations rather than requiring hidden samples; event delivery and resumed frames can introduce small differences. A long hidden interval must not be reflected as equivalent simulation progress or a backlog of performance samples. The report is observational, not an automatic pass verdict, and does not capture all console warnings or prove every rendering property. No numeric acceptance threshold is imposed without review. The opt-in simulation getter is read-only; normal startup does not expose it. Keep exported reports outside Git.

## Experimental visibility classification (V1.49.0)

The historical strict failure policy above is superseded. `all` now runs control, idle, reset, settings and cache only. Select `tabs` explicitly for experimental native visibility diagnostics. No native hidden state or event, with normal foreground recovery and no other errors, produces `status: inconclusive` in JSON, a workflow warning and a job summary; the process exits successfully but does not establish coverage. Observed incomplete transitions, browser errors and failed application assertions remain failures. During a sustained observed hidden interval, the diagnostic checks simulation time and performance sample count, then checks simulation progress after restoration. These checks do not replace manual visual acceptance. The mandatory simulated hidden-frame test and separate manual native release gate remain unchanged.

## Release evidence retention

Extended runtime stability artifacts are configured for 90-day retention, subject to repository and platform limits. Earlier runs and other manual diagnostics retain their original retention settings. Download release-relevant artifacts before expiry; retain the original ZIP and its SHA-256 securely. Record the tested commit, application SHA-256, run identifier, environment, measured results and limitations in a versioned release report. Reviewed, non-sensitive measurement files may accompany the report. Keep heap snapshots and potentially sensitive raw diagnostics outside the public repository. A workflow link alone is not durable evidence, and a successful run does not prove absence of memory leaks.

## Archived extended runtime stability evidence

- [V1.50.0 — 60-minute mixed-scenario run (10 December 2026)](reports/runtime-stability/v1.50.0/README.md): reviewed report and [JSON measurements](reports/runtime-stability/v1.50.0/runtime.json). Native visibility transitions were not established.
