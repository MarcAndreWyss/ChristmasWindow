# Development rules

The embedded DEVELOPMENT RULES and DEVELOPER GUIDE govern runtime engineering. This document governs repository development and release policy.

## Language policy

Use English for identifiers, comments, technical documentation, changelogs, test code, test reports and developer diagnostics. User-facing messages belong in the locale catalog, with English and Swiss Standard German (de-CH) translations. Preserve historical reference files without edits. Review new strings for localization before release.

## Engineering and release policy

Keep standalone HTML free of runtime dependencies. Preserve JSDoc, the central palette, SVG drawing order and economical DOM access. Use TypeScript 5.8.3 with strict, noUnusedLocals and noUnusedParameters. The one-off compiler API audit is documented in the [consistency audit](reports/CONSISTENCY_AUDIT.md); the direct-identifier check is now automated with fixtures; original external release audits remain outstanding.

Run tests before release, document actual results and perform visual review. Update reference files only after deliberate review. The authoritative historical V1.26 reference (Animation Lab) is available at `reference/animationslabor_v1_26.html` and is partially covered by the [historical motion regression](HISTORICAL_MOTION.md); V1.48.14.5 is a technical comparison baseline, not evidence of historically correct motion.

See the [consistency audit](reports/CONSISTENCY_AUDIT.md) and [changelog](../CHANGELOG.md) for historical evidence; use GitHub Actions artifacts for fresh CI results. The regression test currently compares V1.48.14.13 and V1.48.14.5; both references can be overridden using `CW_PREVIOUS_REF` and `CW_REF`. Explicitly identify missing checks. Do not suppress regression failures by replacing reference values. Verify repeatability before interpreting cross-version SVG comparisons.

Targeted settings and browser tests cover angel, wind, lighting, interaction and diagnostics changes. Wind source tests reverse the settings-access refactor before comparing selected function bodies.

## AI-assisted development policy

Apply the same engineering, security and release requirements to AI-assisted and other changes. The project owner retains decision and release authority. Follow the [AI-assisted development policy](AI_ASSISTED_DEVELOPMENT.md) and keep the public-facing disclosure accurate as the development process evolves.

## Quality workflow policy

Automatic quality checks run on pull requests targeting main, including updates. Superseded PR runs are cancelled. Manual dispatch remains available. Do not push directly to main; merge only after successful checks and recheck if main changes before merging. This is a voluntary policy, not enforced branch protection. Release tags are created after validation. Runtime workflows remain manual.

## Repository history

Every version increment must include a corresponding English changelog entry documenting changes, validation and limitations. Git tags and trees are authoritative; no separate version inventory is maintained. Historical commits and tags must not be rewritten. New release entries include the SHA-256 of the exact HTML bytes and the intended release tag, not a self-referential commit hash. The current digest is checked automatically. Remove redundant copies from the active tree only after retaining unique relevant findings.

## Naming conventions

Use `Christmas Window` as the overarching project name and `V<version>` alone for numbered changelog headings and human-readable version references. Use historical project names only when discussing their historical role. If version labels collide, add a descriptive qualifier without changing the Git tag. Use lowercase `v` followed by the version number for Git tags (for example `v1.48.14.14` and `v1.26`). Preserve tag targets, paths, identifiers and checksums. The repository is `ChristmasWindow`; the application is `christmas-window.html`. Use lowercase `v` in versioned release filenames. Preserve historical evidence in Git without rewriting commits.

## Repository layout

Run `python tests/run_all_tests.py` from the repository root. All active Python tests and the runner live in `tests/`. Supporting documentation and actionable audit reports live in `docs/`. Paths in the embedded HTML guide are relative to the repository root. Keep active reference files unchanged; historical evidence is accessible through prior Git commits.

## Development roadmap

- V1.48.14.15 — Documentation & Consistency.
- V1.48.14.16 — Automated Quality Assurance.
- V1.48.14.17 — Technical Consolidation.
- V1.48.14.18 onward — Stability & Regression.
- V1.49.0 — Stable Technical Baseline.
- Follow-up technical task — investigate reliable native browser visibility automation; keep experimental diagnostics separate from mandatory checks.
- V1.50.0 onward — Visual & Content Development; add a localized AI-assisted development acknowledgement to the application and an English source-header acknowledgement; implement offline licensing and attribution notices before public distribution (see [licensing policy](LICENSING.md)).

See the [remediation plan](reports/REMEDIATION_PLAN.md), [proposed quality gates](reports/QUALITY_GATES.md) and [release checklist](reports/RELEASE_CHECKLIST.md). Proposed thresholds require owner approval.

Before each release, run `python tests/verify_historical_identifiers.py` in a clone containing the historical tags. This checks archived-export digests against exact Git blob bytes without changing tags or history.
