# Development rules

The embedded DEVELOPMENT RULES and DEVELOPER GUIDE govern runtime engineering. This document governs repository development and release policy.

## Language policy

Use English for identifiers, comments, technical documentation, changelogs, test code, test reports and developer diagnostics. User-facing messages belong in the locale catalog, with English and Swiss Standard German (de-CH) translations. Preserve historical reference files without edits. Review new strings for localization before release.

## Engineering and release policy

Keep standalone HTML free of runtime dependencies. Preserve JSDoc, the central palette, SVG drawing order and economical DOM access. Use TypeScript 5.8.3 or a reviewed successor with strict, noUnusedLocals and noUnusedParameters. Require zero compiler diagnostics and zero directly any-typed executable identifiers; review nested types and assertions separately. Do not introduce suppression directives or explicit any.

Run the applicable quality checks before release, document actual results and perform visual review. Update regression baselines only after deliberate owner-approved review. The authoritative historical V1.26 reference (Animation Lab) is available at `reference/animationslabor_v1_26.html` and is partially covered by the [historical motion regression](HISTORICAL_MOTION.md). Technical comparison baselines do not establish historically correct motion.

Use the configured animation regression references; `CW_PREVIOUS_REF` and `CW_REF` allow explicit overrides. Do not suppress regression failures by replacing reference values. Verify repeatability before interpreting cross-version SVG comparisons. See the [consistency audit](reports/CONSISTENCY_AUDIT.md), [changelog](../CHANGELOG.md) and GitHub Actions artifacts for evidence and limitations. Explicitly record missing or inconclusive checks.

## AI-assisted development policy

Apply the same engineering, security and release requirements to AI-assisted and other changes. The project owner retains decision and release authority. Follow the [AI-assisted development policy](AI_ASSISTED_DEVELOPMENT.md) and keep the public-facing disclosure accurate as the development process evolves.

## Quality workflow policy

GitHub Actions is the primary test and validation environment. Automatic quality checks run on pull requests targeting main and pushes to main. Superseded PR runs are cancelled; manual dispatch is available. Extended runtime workflows remain manual.

Prefer pull requests for functional changes and merge after successful checks; recheck when main changes before merging. The project owner may integrate documentation-only changes directly into main. These are project policies, not a claim of enforced branch protection. Review the quality checks for the integrated state and validate the exact release artifact before creating a release tag or authorizing publication.

Follow [CONTRIBUTING.md](../CONTRIBUTING.md) and the [licensing policy](LICENSING.md) before accepting external contributions. Development rules do not imply that external patches are currently accepted.

## Repository history

Repository documentation-only changes do not require a new application version when the released HTML remains unchanged. Every version increment must include a corresponding English changelog entry documenting changes, validation and limitations. Git tags and trees are authoritative; no separate version inventory is maintained. Historical commits and tags must not be rewritten. New release entries include the SHA-256 of the exact HTML bytes and the intended release tag, not a self-referential commit hash. The current digest is checked automatically. Remove redundant copies from the active tree only after retaining unique relevant findings.

## Naming conventions

Use `Christmas Window` as the overarching project name and `V<version>` alone for numbered changelog headings and human-readable version references. Use historical project names only when discussing their historical role. If version labels collide, add a descriptive qualifier without changing the Git tag. Use lowercase `v` followed by the version number for Git tags (for example `v1.48.14.14` and `v1.26`). Preserve tag targets, paths, identifiers and checksums. The repository is `ChristmasWindow`; the application is `christmas-window.html`. Use lowercase `v` in versioned release filenames. Preserve historical evidence in Git without rewriting commits.

## Repository layout

For optional local reproduction, run `python tests/run_all_tests.py` from the repository root after installing the dependencies described in the [README](../README.md). All active Python tests and the runner live in `tests/`. Supporting documentation and actionable audit reports live in `docs/`. Paths in the embedded HTML guide are relative to the repository root. Keep active reference files unchanged; historical evidence is accessible through prior Git commits.

## Development roadmap

The [roadmap](ROADMAP.md) is the authoritative active planning and backlog document. Historical remediation and audit reports retain their original scope and evidence. Release evidence is tracked in the [release checklist](reports/RELEASE_CHECKLIST.md). Proposed thresholds require owner approval.

Before each release, verify the historical identifiers using `python tests/verify_historical_identifiers.py` in a clone containing the required historical tags. This separate check covers the historical versions selected by the script and compares recorded digests against exact Git blob bytes without changing tags or history. It is not part of the standard automated test runner. Record its result separately; if executed through CI, ensure the required tags and history are available.
