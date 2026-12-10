# Christmas Window — Consistency Audit

The scope above records the original audit identifier. Its corresponding rewritten commit is `7e763bfb9f1519148822d7ea6200362cad9a2f8e`.

Date: 2026-12-07
Scope: exported working tree at commit `684419a8db62c672d2056298938d0ee21d912562`.
Application: V1.48.14.14. Read-only review; no source changes.
Status: extended static review and individual existing test modules completed; release validation remains incomplete.

## Executive summary

The repository layout, current application identity, reference hashes, translation catalog structure and static test suite are coherent. No critical defect was established by the checks performed. The release gate is not fully satisfied: historical animation validation, compiler API auditing, visual validation and extended runtime checks remain open. Do not interpret this report as a release certification.

## Verified checks

- ZIP CRC check passed; 212 files, including 171 historical files and nine reference HTML files.
- All 16 active Python files parse successfully; 14 test modules are registered in the runner.
- Application SHA-256 `c8ce327a67e1b5465f67abc6dfc9796db931d7f237d020477f4c2fb955e97aa2` matches the current changelog entry.
- All nine reference SHA-256 values occur in the changelog.
- 328 changelog tag links match the 328 tag names in `history/COMMIT_MAP.csv`; all mapped commit IDs and hashes occur in the changelog. This does not verify actual remote Git objects.
- Both language catalogs contain 122 keys; key sets and named placeholder sets match. No missing keys in scanned static i18n comment markers or title/aria-label attributes.
- No TypeScript suppression directives matching @ts-ignore, @ts-nocheck or @ts-expect-error found.
- Seven static test processes exited zero: typescript (5.8.3), angel_settings, wind_settings, lighting_settings, interaction_settings, diagnostics_settings, colors. The execution environment emitted unrelated startup diagnostics; exit codes were zero.
- Browser smoke test attempted with system Chromium; exceeded the 18-second audit timeout. No pass or application failure established. Other runtime tests not rerun in this audit.
- CI invokes tests/run_all_tests.py with pipefail, read-only contents permissions and four full-length action SHAs.

## Findings and recommendations

Priority is proposed: P0 critical, P1 high, P2 medium, P3 low, P4 optional. A gap is not necessarily a runtime defect.

| ID | Priority | Status | Evidence and recommended action |
|---|---|---|---|
| A01 | P1 | Confirmed documentation contradiction / validation gap | HTML developer guide says original animation reference unavailable (KNOWN LIMITATIONS); reference/animationslabor_v1_26.html exists and docs/DEVELOPMENT.md identifies it. tests/test_animation_regression.py compares only current, .13 and .5. Correct guide; build semantic historical pose comparison, not raw cross-architecture SVG equality. |
| A02 | P1 | Confirmed release gate gap | HTML DEVELOPMENT RULES require zero directly any-typed executable identifiers; tests/test_typescript.py runs node syntax and strict tsc only. Implement compiler API audit with explicit scope and fixtures. |
| A03 | P1 | Open validation | README and archived report explicitly exclude full visual and extended runtime validation. Add viewport/state screenshot baselines, long-duration measurements and reviewed thresholds before stable release. |
| A04 | P2 | Confirmed documentation drift | Embedded SOURCE MAP lists 25 sections; source has 26, including Shared JSDoc contracts. Update map and clarify repository versus runtime policy ownership. |
| A05 | P2 | Confirmed documentation ambiguity | docs/DEVELOPMENT.md calls archived report current and uses root-relative paths as plain code; report says historical reference unavailable. Preserve archived report unchanged, label it historical and link fresh CI separately. |
| A06 | P2 | Confirmed test coverage gap | tests/test_browser.py checks language attribute only, not all localized content; static catalog parity passed. Add automated key/placeholder and dynamic translation tests, accessibility labels and language switching. |
| A07 | P2 | Confirmed test design limitation | tests/common.py uses page.set_content, not file navigation; README acknowledges limitation. Add actual file:// offline launch and network request checks. Persistence is not an established requirement; no localStorage found. |
| A08 | P2 | Confirmed baseline maintenance risk | tests/test_animation_regression.py hardcodes .13 as previous release, while .5 is technical reference. Parameterize previous stable reference and document promotion policy; preserve old references. |
| A09 | P2 | Confirmed dependency management gap | requirements.txt pins Playwright 1.57.0; CI pins TypeScript 5.8.3 and action SHAs. No Dependabot config in export. Add reviewed dependency update process; consider transitive locks and version enforcement locally. |
| A10 | P2 | Confirmed security documentation scope gap | docs/SECURITY_REVIEW.md describes original import and earlier scan, not current commit or subsequent settings. Append dated evidence; independently verify live settings and scan current history. Do not overwrite historical evidence. |
| A11 | P3 | Confirmed historical wording drift | docs/IMPORT_GUIDE.md describes neutral reconstruction identity, while docs/VERSION_HISTORY.md records later attribution rewrite. Clarify original versus current history. |
| A12 | P3 | Optional configuration refinement | .gitattributes is * -text, intentionally preserving bytes. Keep historical policy; consider scoped active-file normalization only with explicit review and hash impact assessment. |
| A13 | P3 | Confirmed runner limitation | tests/run_all_tests.py has no per-test timeout and relies on process exit; CI has 30-minute job limit. Add per-test timing, timeout and structured results. |
| A14 | P3 | Confirmed version check limitation | tests/test_typescript.py prints tsc version but does not assert expected version. CI pins it; local execution can silently use a different compiler. |
| A15 | P4 | Optional architectural review | docs/ARCHITECTURE.md documents deliberate live DOM and simulation coupling. Do not refactor merely for uniformity; profile and verify behavior first. |

## Remaining scope of initial audit (superseded in part by follow-up below)

No exhaustive dead-code, duplicate-function, naming, CSS/SVG, settings semantics, accessibility, memory, security or dependency vulnerability audit has been completed. No actual Git history, remote tag objects, branch protection, Actions artifacts or server settings are available in a git archive. GitHub tree links were checked against the local commit map, not fetched. No claim of full offline behavior or visual equivalence is made.

## Proposed sequence

1. Resolve documentation contradictions and add explicit release checklist without altering historical evidence.
2. Implement compiler API and localization tests, offline navigation and baseline selection.
3. Validate historical motion semantically; establish visual and long-duration baselines.
4. Review security and dependency management with owner-provided evidence.
5. Run full CI and review individual results before declaring V1.49.0.

Keep application V1.48.14.14 until actual application changes warrant a version increment. Audit documentation can be committed independently. Preserve historical tags and original files.

## Follow-up: extended source review and runtime checks

Same export and application SHA-256 as above. No source changes. TypeScript 5.8.3 compiler API traversed the script AST using strict JavaScript checking, ES2022 target and default libraries: 20,540 Identifier nodes, zero with direct TypeFlags.Any, 209 named function declarations. This is a direct identifier check, not proof against nested any types or unsafe assertions. Integrate a reproducible checker and positive/negative fixtures (A02 remains a CI gap). The only repeated declaration names are drawSheepPath and nextRandom, scoped separately in createGrazingSheep and createWalkingSheep (HTML lines 6953–7253). Their bodies are nearly identical, but outline defaults and local seed ownership differ; do not merge without deterministic regression coverage.

Static HTMLParser scan: 128 IDs, no duplicate IDs and no missing label-for targets. Dynamic DOM IDs also passed existing browser test. Accessibility beyond these checks remains open.

Resource ownership review: poseBatch (3420 onward) uses a frame-local Map and WeakMap; runAnimationFrame (11879 onward) uses finally to end the batch. Bitmap cache (10708–10865) revokes source URLs and uncommitted result URLs, clears committed URLs on invalidation, releases canvas backing stores and checks generation after awaits. These are positive design controls, not leak measurements. Hidden frame handling rebases the simulation clock; meteor update is guarded by document.hidden (11611–11617). No confirmed defect from this targeted review. Wind and local lighting settings snapshots are explicit at orchestration boundaries (3412, 8686); do not impose blanket renaming or decoupling.

### Additional findings

| ID | Priority | Evidence / action |
|---|---|---|
| A16 | P3 | Mixed-language internal diagnostics: Error('PNG fehlgeschlagen') at 10745 and console.warn('Bitmap-Cache', error) at 10858. User-facing cache feedback is translated; standardize internal diagnostic language without changing localized messages. |
| A17 | P2 | Regression compare in tests/test_animation_regression.py uses zip for frames and layers without explicit equal-length assertions. Current capture generates fixed dimensions, so no demonstrated false pass; add shape assertions and mismatch fixtures to harden future changes. |
| A18 | P3 | Scoped duplicate sheep drawing and RNG helpers (6967, 7048, 7143, 7243). Optional consolidation only if tests preserve defaults, geometry and random order. No dead-code conclusion. |

Naming note (V1.49.0): the animation regression test and its module name in this historical report have been updated to their current names; the original findings and execution results are unchanged.

### Follow-up execution results

All 14 existing test modules exited zero individually: typescript, angel_settings, angel_browser, wind_settings, weather_browser, lighting_settings, lighting_browser, interaction_settings, diagnostics_settings, colors, animation_regression, interactions, browser, performance. Playwright 1.57.0; system Chromium; TypeScript 5.8.3. Four parallel browser processes initially timed out at 25 seconds; sequential retries passed (interactions required a longer timeout). No single uninterrupted runner pass is claimed. SVG regression matched self-repeat, V1.48.14.13 and V1.48.14.5. Performance measurement ran approximately 11 seconds, with no validated thresholds. No historical V1.26 motion comparison or screenshot equivalence established.

### Residual audit scope

Targeted review is not an exhaustive semantic analysis of all functions, CSS, SVG geometry, security or accessibility. No comprehensive dead-code proof, long-duration test, actual file:// offline test, dependency vulnerability scan, or live GitHub verification was performed. A01–A15 remain tracked; A02 now has positive one-off evidence but lacks automation; A03 now has short runtime evidence only. No P0 was established, not a guarantee of absence. Stable release remains blocked pending agreed quality gates.
