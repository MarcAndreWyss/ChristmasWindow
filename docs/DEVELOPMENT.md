# Development rules

The embedded DEVELOPMENT RULES and DEVELOPER GUIDE remain authoritative; this summary does not replace them.

## Language policy

Use English for identifiers, comments, technical documentation, changelogs, test code, test reports and developer diagnostics. User-facing messages belong in the locale catalog, with English and Swiss Standard German (de-CH) translations. Preserve historical reference files without edits. Review new strings for localization before release.

## Engineering and release policy

Keep standalone HTML free of runtime dependencies. Preserve JSDoc, the central palette, SVG drawing order and economical DOM access. Use TypeScript 5.8.3 with strict, noUnusedLocals and noUnusedParameters. The compiler API audit and original external release audits remain outstanding.

Run tests before release, document actual results and perform visual review. Update reference files only after deliberate review. The historical V1.26 reference (Animation Lab) is available at `reference/animationslabor_v1_26.html` but has not been behaviorally validated; V1.48.14.5 is a technical comparison baseline, not evidence of historically correct motion.

See `docs/reports/test-report.txt` for current results and `CHANGELOG.md` for history. Explicitly identify missing checks. Do not suppress regression failures by replacing reference values. Verify repeatability before interpreting cross-version SVG comparisons.

Targeted settings and browser tests cover angel, wind, lighting, interaction and diagnostics changes. Wind source tests reverse the settings-access refactor before comparing selected function bodies.

## Repository history

Every version increment must include a corresponding English changelog entry documenting changes, validation and limitations. Historical snapshots must not be rewritten.

## Naming conventions

Use `Christmas Window` as the overarching project name and `V<version>` alone for numbered changelog headings and human-readable version references. Use `Original prototype – Advent Window` and `Original prototype – Animation Lab` for the two unnumbered snapshots. Preserve historical project names in provenance and when discussing their historical role. If version labels collide, add a descriptive qualifier without changing the Git tag. Keep technical Git tags (for example `v1.48.14.14` and `animation-lab-v1.26`), link destinations, paths, identifiers and checksums unchanged. The repository is `ChristmasWindow`; the application is `christmas-window.html`. Use lowercase `v` in versioned release filenames. Preserve archived evidence without edits.

## Repository layout

Run `python tests/run_all_tests.py` from the repository root. All active Python tests and the runner live in `tests/`. Supporting documentation and the archived test report live in `docs/`. Paths in the embedded HTML guide describe the original package layout. Preserve historical evidence and references unchanged.
