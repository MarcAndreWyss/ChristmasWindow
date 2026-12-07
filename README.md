# Christmas Window – V1.48.14.14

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

## Test scope

- TypeScript: syntax and strict compiler diagnostics; no compiler API audit for directly any-typed identifiers.
- Colors: exact central palette and hexadecimal literal comparison, not pixel comparison.
- Animation: controlled frame timestamps and random seed; repeatability check before comparing rendered SVG attributes against previous and technical reference releases.
- Interactions: routes, manual events, stop feedback and weather triggers; not exhaustive semantic coverage.
- Browser: initialization, unique IDs, pause, language, profiles and switches. Content loading does not verify file navigation or persistence.
- Performance: Chromium CDP heap, DOM nodes, task and script time; no validated thresholds or leak conclusions.

See `docs/reports/test-report.txt` for the archived test results and GitHub Actions for fresh CI reports. Visual and extended runtime checks remain separate release requirements.

## Version history

Open `christmas-window.html` locally. See [version history](docs/VERSION_HISTORY.md), [version inventory](docs/VERSION_INVENTORY.csv) and [test history](docs/TEST_HISTORY.md).

## Repository layout

See [development rules](docs/DEVELOPMENT.md), [architecture](docs/ARCHITECTURE.md) and [version history](docs/VERSION_HISTORY.md). Active Python tests are in `tests/`; historical evidence and references remain in `history/` and `reference/`.
