# Christmas Window — V1.49.0

[![Quality checks](https://github.com/MarcAndreWyss/ChristmasWindow/actions/workflows/quality-checks.yml/badge.svg?branch=main)](https://github.com/MarcAndreWyss/ChristmasWindow/actions/workflows/quality-checks.yml)

An animated Christmas nativity scene for a digital window display. The self-contained HTML application combines procedural SVG artwork, moving figures, lighting, weather and interactive simulation controls. It runs locally without a server or network connection.

![Christmas Window with the nativity, shepherd and flock](docs/screenshots/main-scene.png)

*Full HD application capture with the English interface.*

## Getting started

Download `christmas-window.html` and open it in a modern Chromium-based browser. Use the playback controls to pause, reset or change simulation speed, and the settings panels to adjust the scene. Select German (Switzerland) or English in the language control. Fullscreen is available through the playback panel.

No installation is required for the application. Python, Node.js and Chromium automation are development-only dependencies.

## Features

- Animated nativity figures, walking groups and procedural landscape artwork.
- Adjustable lighting, wind, clouds, shooting stars and manual interaction events.
- SVG rendering with optional bitmap caching and a performance dashboard with CSV export.
- Swiss German and English interface; offline single-file distribution.

## Technical baseline

V1.49.0 consolidates the technical quality work. Release acceptance is tracked in the [release checklist](docs/reports/RELEASE_CHECKLIST.md); a green workflow badge alone is not proof of stable-release acceptance. Exact screenshot comparisons use the recorded CI browser and environment.

<details>
<summary>More application screenshots</summary>

**Shepherd and flock**

![Shepherd and flock](docs/screenshots/shepherd-and-flock.png)

**Three Wise Men and camels**

![Three Wise Men riding camels](docs/screenshots/three-wise-men.png)

**Settings and controls**

![English settings and playback controls](docs/screenshots/settings-and-controls.png)

These documentation captures are separate from the automated visual regression baselines.

</details>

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
- Localization: catalog key and placeholder parity, all surviving static markers, translated accessibility attributes, playback formatting, dashboard labels and selected dynamic feedback.
- Colors: exact central palette and hexadecimal literal comparison, not pixel comparison.
- Historical motion: isolated generic gait solver comparison and current sheep profile; see [mapping and limitations](docs/HISTORICAL_MOTION.md).
- Animation: controlled frame timestamps and random seed; repeatability check before comparing rendered SVG attributes against previous and technical reference releases.
- Interactions: routes, manual events, stop feedback and weather triggers; not exhaustive semantic coverage.
- Browser: initialization, unique IDs, pause, language, profiles and switches. Separate offline file navigation test; persistence is not exhaustively verified.
- Visual regression: deterministic screenshots and mandatory exact RGB comparison against ten approved baselines; see [visual test workflow](docs/VISUAL_REGRESSION.md).
- Runtime stability: 60-second exercise and manual 60-minute workflow; see [runtime testing](docs/RUNTIME_STABILITY.md).
- Performance: Chromium CDP heap, DOM nodes, task and script time; observational measurements; stable-release acceptance is tracked separately and does not establish leak freedom.

See [consistency audit](docs/reports/CONSISTENCY_AUDIT.md) and GitHub Actions for fresh CI reports. See the [final technical audit](docs/reports/FINAL_TECHNICAL_AUDIT.md) for residual release requirements.

## Version history

Open `christmas-window.html` locally. Git tags and trees provide historical snapshots; see [changelog](CHANGELOG.md) for release notes.

See the [development roadmap](docs/DEVELOPMENT.md#development-roadmap) for planned quality and stability work.

## Repository layout

See [development rules](docs/DEVELOPMENT.md), [architecture](docs/ARCHITECTURE.md). Active Python tests are in `tests/`; active regression and animation references remain in `reference/`. Historical evidence remains in prior Git commits.
