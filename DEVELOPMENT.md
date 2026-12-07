# Development rules

The embedded DEVELOPMENT RULES and DEVELOPER GUIDE remain authoritative; this summary does not replace them.

## Language policy

Use English for identifiers, comments, technical documentation, changelogs, test code, test reports and developer diagnostics. User-facing messages belong in the locale catalog, with English and Swiss Standard German (de-CH) translations. Preserve historical reference files without edits. Review new strings for localization before release.

## Engineering and release policy

Keep standalone HTML free of runtime dependencies. Preserve JSDoc, the central palette, SVG drawing order and economical DOM access. Use TypeScript 5.8.3 with strict, noUnusedLocals and noUnusedParameters. The compiler API audit and original external release audits remain outstanding.

Run tests before release, document actual results and perform visual review. Update reference files only after deliberate review. The historical Animation Lab – V1.26 reference is available at `reference/animationslabor_v1_26.html` but has not been behaviorally validated; V1.48.14.5 is a technical comparison baseline, not evidence of historically correct motion.

See `test-report.txt` for current results and `CHANGELOG.md` for history. Explicitly identify missing checks. Do not suppress regression failures by replacing reference values. Verify repeatability before interpreting cross-version SVG comparisons.

Targeted settings and browser tests cover angel, wind, lighting, interaction and diagnostics changes. Wind source tests reverse the settings-access refactor before comparing selected function bodies.

## Repository history

Every version increment must include a corresponding English changelog entry documenting changes, validation and limitations. Historical snapshots must not be rewritten.

## Naming conventions

Use `Christmas Window – V<version>` and `Animation Lab – V<version>` as human-readable version headings. Use `Advent Window – Original version` and `Animation Lab – Original version` for unnumbered original snapshots. Keep technical Git tags (for example `v1.48.14.14` and `animation-lab-v1.26`), link destinations, paths, identifiers and checksums unchanged. The repository is `ChristmasWindow`; the application is `christmas-window.html`. Use lowercase `v` in versioned release filenames. Preserve archived evidence without edits.
