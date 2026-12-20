# Christmas Window

[![Quality checks](https://github.com/MarcAndreWyss/ChristmasWindow/actions/workflows/quality-checks.yml/badge.svg?branch=main)](https://github.com/MarcAndreWyss/ChristmasWindow/actions/workflows/quality-checks.yml)
![Development: AI-assisted](docs/images/ai-assisted.svg) ![AI assistant: ChatGPT](docs/images/ai-assistant.svg) ![Governance: Human-led](docs/images/human-led.svg)

An animated Christmas nativity scene for a digital window display. The self-contained HTML application combines procedural SVG artwork, moving figures, lighting, weather and interactive simulation controls. It runs locally without a server or network connection.

![Christmas Window rear-projected onto a real two-pane window, photographed from outside at night](docs/images/christmas-window-installation-exterior.jpg)

*The actual Christmas Window installation in December 2026, photographed from outside. The owner's photograph was cropped and perspective-corrected for documentation.*

## Download

The [GitHub Releases page](https://github.com/MarcAndreWyss/ChristmasWindow/releases) lists published releases. The application is distributed as the single file `christmas-window.html`; no installer or account is required. Download the GitHub-generated source archive for the README, installation photograph, full documentation and repository sources as of the release tag.

## Project origin and window geometry

Christmas Window originated as a digital Christmas decoration for a real double-sash residential window. Each visible pane measures 68.05 × 104.5 cm, with a 13.25 cm central mullion and a total width of 149.35 cm.

![Original physical window dimensions](docs/images/physical-window.svg)

The original Full HD mask maps this geometry to a continuous 1920 × 1080 SVG scene: two 704 × 1080 visible areas, a 136-unit central mask and two 188-unit outer margins. These dimensions remain in the application. They are SVG user units, equivalent to pixels at Full HD, and scale with the display. The mask represents the original installation rather than a universal window layout.

![Full HD window mask](docs/images/window-mask.svg)

### Actual projection installation

The scene is rear-projected from inside onto translucent tracing paper fitted to the window panes and viewed from outside. The application runs on a notebook in fullscreen mode at Full HD. The paper is attached around the pane edges with tape; the projector provides the image orientation needed for rear projection. Physical alignment and the projector's own adjustment controls are used to fit the image to the window.

| Component | Equipment used |
|---|---|
| Projector | BenQ SH753+ — native Full HD (1920 × 1080), DLP, 5,000 ANSI lumens (manufacturer specification). [Manufacturer datasheet](https://www.benq.com/2b/product/projector/SH753plus/datasheet/SH753plus_datasheet_2107_ENG.pdf) |
| Projection surface | Canson Smooth Tracing Paper (satin finish), highly transparent, 90–95 g/m², roll 1,100 mm × 20 m; manufacturer reference C200012129, EAN 3148950121295. [Manufacturer product family](https://en.canson.com/satin-tracing-paper). |

The paper is used here as a practical projection surface, not as a purpose-built projection screen. These are the materials used in this installation, not mandatory equipment or certified recommendations. The exact paper roll is identified by its reference and EAN; the manufacturer link describes the product family.

The fixed digital mask is based on measured window dimensions, but actual projection geometry can differ from the mathematical layout. Fine alignment, adjustable masks and an optional calibration mode are future ideas in the [roadmap](docs/ROADMAP.md), not current application features.

## Getting started

Download `christmas-window.html` from the [GitHub Releases page](https://github.com/MarcAndreWyss/ChristmasWindow/releases) and open it locally in a current Chromium-based browser (Google Chrome, Microsoft Edge or Chromium). JavaScript must be enabled. The application has no server-side component and makes no network requests at runtime.

Use the playback controls to pause, reset or change simulation speed, and the settings panels to adjust the scene. Select German (Switzerland) or English in the language control. Fullscreen is available through the playback panel.

Performance recording and bitmap caching are disabled by default. Enable performance recording in the Performance settings when diagnostics or CSV export are needed.

### Optional bitmap cache

The Graphics cache setting rasterizes selected SVG layers to reduce potential rendering overhead. Its benefit depends on the browser, hardware, graphics acceleration and display resolution. Cached images also require additional memory: the twelve layers in the Full HD diagnostic run represented approximately 95 MiB of estimated RGBA image data, not measured GPU memory. SVG rendering remains the conservative default. Enable the cache manually and compare performance on the target installation; disable it if there is no benefit. Cache generation failures fall back to the original SVG rendering.

No installation is required for the application. Python, Node.js and Chromium automation are development-only dependencies.

### Performance considerations

Rendering performance depends on hardware, display resolution, browser configuration and operating system power management. High-resolution displays, particularly 4K UHD, may increase the rendering workload of animated SVG elements and visual effects.

If animations appear sluggish or uneven:

- Reduce the display resolution to Full HD (1920 × 1080).
- Check whether browser hardware acceleration is enabled, where supported.
- On Windows, open Task Manager, expand the browser process group and check whether the browser or individual processes are running in Efficiency Mode. Efficiency Mode is not recommended for processes involved in animation rendering during dedicated display operation. Disable it for affected processes where possible and compare performance.
- Consider disabling browser energy-saving features during dedicated display operation.
- Evaluate the optional bitmap cache on the target hardware.

Full HD is a recommended starting point for systems with limited rendering performance, not a minimum hardware requirement or a guarantee of smooth playback. Higher resolutions may work well on more capable hardware. Disabling energy-saving features may increase power consumption and reduce battery life; external power is recommended for dedicated notebook display operation.

See [runtime stability](docs/RUNTIME_STABILITY.md) for practical observations and limitations.

## Features

- Animated nativity figures, walking groups and procedural landscape artwork.
- Adjustable lighting, wind, clouds, shooting stars and manual interaction events.
- SVG rendering with optional bitmap caching and a performance dashboard with CSV export.
- German (Switzerland) and English interface; offline single-file distribution.

## AI-assisted development

Christmas Window is a human-led, AI-assisted software engineering project developed by Marc André Wyss with substantial assistance from OpenAI's ChatGPT. AI has contributed to architecture, implementation, visual design, animation, refactoring, documentation, automated tests and technical reviews.

The project owner defines requirements, evaluates proposed changes, performs practical validation and retains responsibility for technical decisions and release approvals. AI-assisted contributions are integrated through version control, review and testing; these measures do not imply that every line has been manually inspected.

The application itself requires neither AI services nor an internet connection at runtime. See [AI-assisted development and governance](docs/AI_ASSISTED_DEVELOPMENT.md) for responsibilities, safeguards and limitations. The badges above are project-defined disclosures, not certifications.

## Technical baseline

Christmas Window includes automated quality checks, visual regression testing, runtime stability checks, localized project information and built-in legal and licensing notices.

Release acceptance is tracked in the [release checklist](docs/reports/RELEASE_CHECKLIST.md); a green workflow badge alone is not proof of stable-release acceptance. Exact screenshot comparisons use the recorded CI browser and environment.

Version-specific changes are documented in the [changelog](CHANGELOG.md) and the [V1.50.5 release notes](docs/reports/RELEASE_NOTES_v1.50.5.md).

<details>
<summary>Application screenshots</summary>

**Main scene**

![Christmas Window with the nativity, shepherd and flock](docs/screenshots/main-scene.png)

*V1.50.0 in fullscreen mode at 1920 × 1080, showing the original two-pane window mask.*

**Shepherd and flock**

![Shepherd and flock](docs/screenshots/shepherd-and-flock.png)

**Distant caravan of the Three Wise Men**

![Distant caravan of the Three Wise Men riding camels](docs/screenshots/three-wise-men.png)

**Settings and controls**

![English settings and playback controls](docs/screenshots/settings-and-controls.png)

**Project information and attribution**

![English information dialog with project attribution and AI assistance](docs/screenshots/information-dialog.png)

All screenshots show V1.50.0 at 1920 × 1080. The interface captures use English; the scene captures use fullscreen mode. Screenshots were captured in Chromium using a fixed random seed and controlled animation timestamps. These documentation captures are separate from the automated visual regression baselines.

</details>

Current development priorities and future ideas for projection calibration, compact playback hardware and automated installation operation are maintained in the [roadmap](docs/ROADMAP.md). These ideas are not implemented features or release commitments.

## Automated testing

The project's automated quality checks are executed through GitHub Actions. Test results and reports are available in the [Actions tab](https://github.com/MarcAndreWyss/ChristmasWindow/actions).

### Optional local testing on Windows (PowerShell)

The following instructions allow developers to reproduce the automated tests locally.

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

### Known testing limitations

Native browser visibility transitions cannot currently be reproduced reliably in the automated Playwright environment. Mandatory tests exercise the simulated background-handling logic; native behavior is validated separately in a regular desktop browser. The experimental `tabs` diagnostic is excluded from `all`. Missing native transitions are reported as `inconclusive`, not as application success or failure. See [runtime stability](docs/RUNTIME_STABILITY.md).

## Version history

Open `christmas-window.html` locally. Git tags and trees provide historical snapshots; see [changelog](CHANGELOG.md) for release notes.

See the [development roadmap](docs/ROADMAP.md) for planned quality and stability work.

## Repository layout

See the [documentation index](docs/README.md) for development rules, architecture, testing, licensing and audit evidence. Active Python tests are in `tests/`; active regression and animation references remain in `reference/`. Historical evidence remains in prior Git commits.

## Licensing and attribution

For authorized public distributions, the licensing model for original project material is GNU GPL version 3 only, with a reasonable attribution requirement under section 7(b), to the extent that the project owner holds the necessary rights. See [LICENSE](LICENSE), [additional terms](ADDITIONAL_TERMS.md) and [NOTICE](NOTICE). The acknowledgement is **Based on Christmas Window by Marc André Wyss.** GPL-compliant commercial use is permitted without a license fee. See the [licensing policy](docs/LICENSING.md) for scope, third-party terms and details.

### Dual Licensing

In addition to the selected GNU GPL v3.0 licensing model with additional attribution terms, alternative commercial licenses may be available by individual agreement, subject to rights clearance. These may be suitable for organizations and businesses seeking proprietary integration, distribution or other licensing arrangements. GPL-compliant commercial use remains permitted without a license fee.

For commercial licensing inquiries, please contact the project owner, Marc André Wyss, via his [GitHub profile](https://github.com/MarcAndreWyss). See the [licensing policy](docs/LICENSING.md) for details. No alternative license is granted by this notice.
