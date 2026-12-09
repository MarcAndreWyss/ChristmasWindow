# Christmas Window – V1.48.14.25

The HTML file runs independently and offline. Python, Node.js and Chromium are development-only dependencies.

## Tests on Windows (PowerShell)

```powershell
py -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m playwright install chromium
npm install -g typescript@5.8.3
.\.venv\Scripts\python.exe tests/run_all_tests.py
```

On Linux/macOS use `python3` and `.venv/bin/python`. Optionally set `CHROMIUM_PATH` to an existing Chromium executable. `CW_APP` and `CW_REF` override file paths. `CW_PERF_SECONDS` controls measurement duration (default 10 seconds; e.g. 7200 for extended testing). Do not use Python `-O`, because tests use assertions.

The runner discovers `tests/test_*.py`, applies a default 120-second timeout per process (`--timeout` overrides it; performance duration is added), and writes `ci-test-report.json` (`--report` overrides the path). `CW_PREVIOUS_REF` overrides the previous animation comparison reference.

## Test scope

- TypeScript: syntax and strict compiler diagnostics; compiler API audit for directly any-typed identifiers (not nested any types).
- Localization: catalog key and placeholder parity, static markers and selected dynamic controls.
- Colors: exact central palette and hexadecimal literal comparison, not pixel comparison.
- Historical motion: isolated generic gait solver comparison and current sheep profile; see [mapping and limitations](docs/HISTORICAL_MOTION.md).
- Animation: controlled frame timestamps and random seed; repeatability check before comparing rendered SVG attributes against previous and technical reference releases.
- Interactions: routes, manual events, stop feedback and weather triggers; not exhaustive semantic coverage.
- Browser: initialization, unique IDs, pause, language, profiles and switches. Separate offline file navigation test; persistence is not exhaustively verified.
- Visual regression: deterministic screenshots and mandatory exact RGB comparison against ten approved baselines; see [visual test workflow](docs/VISUAL_REGRESSION.md).
- Runtime stability: 60-second exercise and manual 60-minute workflow; see [runtime testing](docs/RUNTIME_STABILITY.md).
- Performance: Chromium CDP heap, DOM nodes, task and script time; no validated thresholds or leak conclusions.

See [consistency audit](docs/reports/CONSISTENCY_AUDIT.md) and GitHub Actions for fresh CI reports. See the [final technical audit](docs/reports/FINAL_TECHNICAL_AUDIT.md) for residual release requirements.

## Version history

Open `christmas-window.html` locally. Git tags and trees provide historical snapshots; see [changelog](CHANGELOG.md) for release notes.

See the [development roadmap](docs/DEVELOPMENT.md#development-roadmap) for planned quality and stability work.

## Repository layout

See [development rules](docs/DEVELOPMENT.md), [architecture](docs/ARCHITECTURE.md). Active Python tests are in `tests/`; active regression and animation references remain in `reference/`. Historical evidence remains in prior Git commits.
