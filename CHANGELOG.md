# Changelog

Source-level development history. Counts describe text changes, not verified runtime behavior. Original development dates are unknown. Git tags and trees are authoritative for historical snapshots.

Version headings use version numbers only and link to the archived Git tags. Source-level changes are not necessarily user-visible features.

## [V1.50.5](../../tree/v1.50.5)

### Installation documentation and future development

- Add an exterior photograph of the actual window installation and document the projector, translucent tracing paper and rear-projection arrangement.
- Expand the roadmap with projection alignment, calibration, alternative hardware, automated operation and performance evaluation ideas.
- Finalize the release documentation and localized licensing explanations for authorized public distributions; the embedded license, additional terms and notice are unchanged.
- Update the application version identifier; no animation, artwork, styling or application logic changes.
- Release validation is tracked in the [release checklist](docs/reports/RELEASE_CHECKLIST.md) and GitHub Actions.

### Version identifiers

- Release tag: `v1.50.5`
- Source SHA-256: `74c19f9105a7e69dd389f0ba58a952a18e34bd8d0bd0475f749a5901f6436fff`

## [V1.50.4](../../tree/v1.50.4)

### Performance guidance

- Document practical observations on 4K UHD, Full HD and Windows Efficiency Mode, with user-facing troubleshooting guidance and limitations.
- Record optional future rendering performance investigation without committing to optimization work.
- Update the application version identifier only; no animation, artwork, legal text or application logic changes.
- Quality checks and public distribution approval remain pending.

### Version identifiers

- Release tag: `v1.50.4`
- Source SHA-256: `88b5e2395d7c7ce68bd0c4398e0103026d254268d98fe96ffc8c57c8afafd23d`

## [V1.50.3](../../tree/v1.50.3)

### Licensing notice synchronization

- Synchronize the revised repository NOTICE with the embedded notice and update the application version identifier.
- No animation, artwork or application logic changes.
- Quality checks and public distribution approval remain pending.

### Version identifiers

- Release tag: `v1.50.3`
- Source SHA-256: `e1d1621190e41c7776f6d82278fb367b9bbea86a053617e5df5a02ef0d11477c`

## [V1.50.2](../../tree/v1.50.2)

### Licensing notice synchronization

- Synchronize the embedded NOTICE text with the repository NOTICE file.
- Update the application version identifier; no animation, artwork or application behavior changes.
- Public distribution clearance remains pending.

### Version identifiers

- Release tag: `v1.50.2`
- Source SHA-256: `f008c2c293db433f47d58058e05bcb2636d8c73a1976c9485014643cf897de63`

## [V1.50.1](../../tree/v1.50.1)

### Public release preparation

- Bump the application version identifier in preparation for the public release.
- No animation, figure artwork, application logic or functional changes; the release contains version-identification changes only.
- Public distribution clearance remains pending.

### Version identifiers

- Release tag: `v1.50.1`
- Source SHA-256: `13f227a09a04597bd1466c651334f7f457648d7f09518aadf412fb6b5c471eec`

## [V1.50.0](../../tree/v1.50.0)

### Attribution, licensing and AI transparency

- Add a localized modal information dialog with project credits, AI disclosure and offline legal texts.
- Embed the unchanged English LICENSE, NOTICE and ADDITIONAL_TERMS.md and add an English source notice.
- Preserve scene artwork and animation logic; the administrative header intentionally changes.
- Add information dialog tests. Quality checks #91 passed all 26 tests and ten visual scenarios after deliberate baseline review. The owner supplied a zero-difference comparison between the tested CI commit and the release commit and confirmed the downloaded artifact digest. See the [release checklist](docs/reports/RELEASE_CHECKLIST.md#v1500-release-closure-2026-12-09) for scope and limitations. Public distribution clearance remains pending.

### Version identifiers

- Release tag: `v1.50.0`
- Source SHA-256: `06ae825b95bc9cc9d3a4a769d24d8a4a98096be029bac8bbcd0954f11ac76705`

## [V1.49.0](../../tree/v1.49.0)

### Stable technical baseline

- Consolidate the technical audit and owner-approved historical motion scope.
- Expand localization checks for static text, accessibility attributes, playback formatting and dynamic dashboard labels.
- Integrate Playwright 1.65.3 and the reviewed Chromium screenshot baselines, plus checkout 7.0.1, setup-node 7.2.0, setup-python 7.1.0 and upload-artifact 7.0.2.
- Refresh project documentation and extend historical digest verification through V1.48.14.25.
- Disable performance recording by default; retain optional bitmap caching and SVG rendering as the default.
- Document the original physical window and Full HD mask; retain the approved SVG regression mode and add startup validation.
- Rename the animation regression test and align its references.
- Document human-led, AI-assisted development, ChatGPT contributions and human-controlled release governance.
- Record the intended GPL v3 licensing model, attribution terms and alternative commercial licensing policy, pending publication clearance.
- Exclude experimental native visibility diagnostics from the default diagnostic matrix; report missing native coverage as inconclusive and retain failure checks for observed application regressions.
- Record four final-default 60-minute runtime reports, all three numeric limits met, and accepted manual native visibility evidence; final release acceptance remains subject to the release checklist.

### Version identifiers

- Release tag: `v1.49.0`
- Source SHA-256: `eff9a73f2bfb307d2b40d9d703d7e61708f83f892dbd987fb116bdec31e335eb`

## [V1.48.14.25](../../tree/v1.48.14.25)

### Final technical audit and consolidation

- Reassess all original audit findings and document residual release gates.
- Align active documentation and embedded developer guidance with implemented checks.
- Extend historical digest verification through V1.48.14.24.
- No executable application changes other than the version identifier.

### Version identifiers

- Release tag: `v1.48.14.25`
- Source SHA-256: `8755e9706055def3e6eed81cf5216f79e7def80da4f68c5f2ff68458a8ef21c1`

## [V1.48.14.24](../../tree/v1.48.14.24)

### Security and dependency review

- Record the Pillow 13.0.0 security update and owner-reviewed repository settings.
- Configure monthly grouped patch and minor dependency updates for pip and GitHub Actions; keep major updates separate.
- Disable checkout credential persistence in all workflows and ignore local secret files.
- Extend historical digest verification through V1.48.14.23.
- No application changes other than the version identifier. Local Gitleaks scans reported no leaks in the working directory or 353 historical commits; see `docs/SECURITY_REVIEW.md` for scope and limitations.

### Version identifiers

- Release tag: `v1.48.14.24`
- Source SHA-256: `26e624bcb60c2146e67fdf7caf08d829d022c75d1dd0ea2400eb2f9d0bf8bb7e`

## [V1.48.14.23](../../tree/v1.48.14.23)

### Background validation

- Add a manual native-browser observation and JSON export procedure with opt-in read-only simulation telemetry.
- Retain strict experimental automated visibility checks and simulated hidden-frame regression coverage.
- Document limitations of native visibility automation and manual evidence interpretation.
- Extend historical digest verification through V1.48.14.22.
- No normal application behavior changes intended.

### Version identifiers

- Release tag: `v1.48.14.23`
- Source SHA-256: `34b8ab1a8eb11dbd6de11a9783c8f1406d4de8f33c0f163f2cb983b8b18740ee`

## [V1.48.14.22](../../tree/v1.48.14.22)

### Diagnostic consolidation

- Identify diagnostic runs and artifacts by scenario, duration, recording mode and UTC launch time; record source and run metadata.
- Cache pinned Python dependencies and retain regular quality artifacts for 14 days.
- Add a simulated hidden-frame branch test and document separate native Windows visibility checks; retain strict real visibility validation.
- Extend historical digest verification through V1.48.14.21.
- No application changes other than the version identifier.

### Version identifiers

- Release tag: `v1.48.14.22`
- Source SHA-256: `7c0386c65c0ba899d8b4cdfd409dab2d67abb8aa1a8a2274708d5e0d0081e14a`

## [V1.48.14.21](../../tree/v1.48.14.21)

### Memory and resource management

- Retain bounded herd reuse and existing bitmap resource cleanup pending evidence of a leak.
- Document heap retaining paths and diagnostic limitations.
- Run automatic quality checks on pull requests to main only; retain manual dispatch and cancel superseded PR runs.
- Restore HTML SHA-256 and release tag identifiers; validate the current source digest automatically.
- Store completed performance samples as CSV strings while retaining the latest typed row for the dashboard. Preserve the history limit and CSV format.
- Try a real tab switch before window minimization; keep strict visibility validation.
- Restore historical digests from archived repository exports; verify against local Git tags before release.

### Version identifiers

- Release tag: `v1.48.14.21`
- Source SHA-256: `b0497be6ccccf6a8ab8fff151ffabf2bb0b0061d609c0cee74c49b5752774673`

## [V1.48.14.20.4](../../tree/v1.48.14.20.4)

### Background diagnostics and memory analysis

- Select application performance recording on or off and record the actual history count.
- Observe cache readiness independently of the localized performance dashboard.
- Exercise real window minimization/restoration with a window manager and verify visibility events.

### Version identifiers

- Release tag: `v1.48.14.20.4`
- Source SHA-256: `5f17acc1d97db8fbd62c54aeea1f0ba2e4d5be0b58433721c250bd1875c63076`

## [V1.48.14.20.3](../../tree/v1.48.14.20.3)

### Configurable runtime diagnostics

- Select all six isolated scenarios or one individual scenario when dispatching the workflow.
- Select a 5, 15, 30 or 60-minute diagnostic interval; retain all scenarios and 60 minutes as defaults.
- Preserve per-scenario artifacts, failure handling and application behavior.

### Version identifiers

- Release tag: `v1.48.14.20.3`
- Source SHA-256: `4bc5bed1ea06c992a09a06087d5b0b134c9a8f77d07c0b62c8602de7713f8204`

## [V1.48.14.20.2](../../tree/v1.48.14.20.2)

### Diagnostic reliability

- Record incomplete operations, cache state and browser warnings; allow a configurable cache timeout.
- Attempt endpoint snapshots and summaries on diagnostic failure.
- Fail tab diagnostics when actual visibility coverage is missing.
- No application behavior changes or new memory thresholds.

### Version identifiers

- Release tag: `v1.48.14.20.2`
- Source SHA-256: `3ecdc424746d457c313bd350a9967a3da0eb9c92eabd4cb1151012bf7563365a`

## [V1.48.14.20.1](../../tree/v1.48.14.20.1)

### Memory and runtime diagnostics

- Add six isolated opt-in runtime scenarios and endpoint heap snapshots.
- Record cache completion and observed tab visibility; retain the existing mixed runtime test.
- No validated memory or performance thresholds yet.

### Version identifiers

- Release tag: `v1.48.14.20.1`
- Source SHA-256: `6a630d55583556eaea84177f787df95e5c4a8461187957c4292fb1e246adeeb1`

## [V1.48.14.20](../../tree/v1.48.14.20)

### Runtime stability

- Add a 60-second runtime exercise and a manually dispatched 60-minute workflow.
- Record post-GC heap, DOM counters, animation frame intervals and interaction cycles.
- Publish structured measurements without claiming validated leak or performance thresholds.

### Version identifiers

- Release tag: `v1.48.14.20`
- Source SHA-256: `a6220f5e8ef5f8b8bc4879bd9939f918acbade22d9c9ac160ff92ddaae21380a`

## [V1.48.14.19](../../tree/v1.48.14.19)

### Visual regression

- Capture deterministic screenshot candidates across ten viewport, language and lighting/weather scenarios.
- Compare repeated captures and approved baselines; publish pixel differences and environment metadata.
- Require explicit baseline approval; application behavior remains unchanged.

### Version identifiers

- Release tag: `v1.48.14.19`
- Source SHA-256: `f1455c15307a3c47dac61e136902722f8ad0997f45560ea588ae8efc138652e0`

## [V1.48.14.18](../../tree/v1.48.14.18)

### Historical animation regression

- Compare historical and current generic gait solver joint angles across two cycles.
- Pin the current deformable sheep solver profile separately.
- Document historical motion mappings and remaining validation gaps.
- Preserve application behavior and historical reference files.

### Version identifiers

- Release tag: `v1.48.14.18`
- Source SHA-256: `e2264d6329d4b4c17776eccb956b9efe079fc73c92b0176114fb26b094ea99bf`

## [V1.48.14.17](../../tree/v1.48.14.17)

### Technical consolidation

- Share the sheep path drawer while preserving per-coat outlines and SVG attributes.
- Reuse the independent seeded random generator for sheep fleece artwork.
- Standardize internal bitmap-cache diagnostics in English; retain localized UI feedback.
- Extend deterministic SVG comparisons to include the grazing animal layer.
- Preserve settings, initialization order, historical references and offline runtime architecture.

### Version identifiers

- Release tag: `v1.48.14.17`
- Source SHA-256: `bc5e4d7cdf1a8d662765b3ddc5087f815fa9ab77fed331cc91d1541eb7bcea2b`

## [V1.48.14.16](../../tree/v1.48.14.16)

### Quality assurance

- Discover standalone test modules, enforce per-process timeouts and record JSON results.
- Verify TypeScript version and direct identifier types with positive and negative fixtures.
- Check locale catalog parity, placeholders, selected dynamic labels and offline file navigation.
- Validate animation capture shape and allow explicit comparison reference overrides.
- Upload structured and textual CI reports. Runtime changes are limited to the version identifier.
- Historical semantic motion, visual baselines and extended runtime validation remain open.

### Version identifiers

- Release tag: `v1.48.14.16`
- Source SHA-256: `bb1ab37ff567a554c495a115c810e8538dfe3ec88ca8eedc5a5932f33d4aaf22`

## [V1.48.14.15](../../tree/v1.48.14.15)

### Documentation

- Standardize historical tag names.
- Correct the embedded source map, historical animation reference and validation guidance.
- Align repository documentation and roadmap; remove redundant historical copies from the active tree.
- Preserve runtime behavior except for the version identifier and its derived labels and export filename.
- Historical motion, visual and extended runtime validation remain open.
- Prior V1.48.14.14 validation: deterministic SVG comparisons passed; full runner timed out during lighting browser testing. Later individual results are recorded in the consistency audit.

### Version identifiers

- Release tag: `v1.48.14.15` (created after final validation).
- Source SHA-256: `e7a595b9b5e00859c6338a8a7a5179ff9926cbf7b0478679d4db9b08a6183955`

## [V1.48.14.14](../../tree/v1.48.14.14)

### Contemporary release notes

- Standardize active English development documentation and language policy.
- Revise the SVG regression harness with a repeatability gate and attribute-level diagnostics.
- Preserve runtime logic apart from the version label; retain historical references unchanged.

### Documentation

- Standardized English developer documentation and introduced deterministic SVG regression comparisons.

### Source changes

- Compared with V1.48.14.13: 3 added/replacement and 2 removed/replaced source lines.

### Version identifiers

- Release tag: `v1.48.14.14`
- Source SHA-256: `c8ce327a67e1b5465f67abc6dfc9796db931d7f237d020477f4c2fb955e97aa2`

## [V1.48.14.13](../../tree/v1.48.14.13)

### Contemporary release notes

- Version-only HTML update. Experimental rendered SVG comparison; repeatability unresolved in this release.

### Documentation


### Testing

- Prepared regression and stability validation without changing application logic.

### Source changes

- Compared with V1.48.14.12: 1 added/replacement and 1 removed/replaced source lines.

### Version identifiers

- Release tag: `v1.48.14.13`
- Source SHA-256: `1e748f2738478b58fbf9327a4209af02603c6d8a49fe1b1ec800ac504c67a708`

## [V1.48.14.12](../../tree/v1.48.14.12)

### Contemporary release notes

- Explicit performance profile and dashboard settings; bitmap cache activation and error callback. Preserve live metrics and rendering/feedback DOM.

### Changed

- Passed performance profile, dashboard visibility and bitmap-cache settings through explicit interfaces.

### Documentation


### Source changes

- Compared with V1.48.14.11: 20 added/replacement and 13 removed/replaced source lines.
- Changed function declarations: `collectDashboardStatus`, `collectPerformanceRow`, `updateBitmapCache`.

### Version identifiers

- Release tag: `v1.48.14.12`
- Source SHA-256: `76627c69ef19d0690e05b5c2808a6a6066de4baba822ec4e26f22e8caf8d284e`

## [V1.48.14.11](../../tree/v1.48.14.11)

### Contemporary release notes

- Decouple interaction scheduling and Mary, Joseph and infant poses from direct control reads. Preserve reaction formulas and manual feedback.

### Changed

- Decoupled interaction poses from direct UI settings.

### Documentation


### Source changes

- Compared with V1.48.14.10: 19 added/replacement and 15 removed/replaced source lines.
- Changed function declarations: `updateInfantInteractionPose`, `updateInteractions`, `updateJosephInteractionPose`, `updateMaryInteractionPose`.

### Version identifiers

- Release tag: `v1.48.14.11`
- Source SHA-256: `701f0e6c9aaa99b4af0f5e2b38792fec483edd6dd04c1672f0021db91a6b6af3`

## [V1.48.14.10](../../tree/v1.48.14.10)

### Contemporary release notes

- Typed local lighting snapshot; explicit route, ambient light, halo and illuminated dust inputs. Add lighting settings and browser tests.

### Added

- Introduced explicit local lighting settings and visibility inputs.

### Documentation


### Source changes

- Compared with V1.48.14.9: 37 added/replacement and 27 removed/replaced source lines.
- Added functions: `readLocalLightingSettings`.
- Changed function declarations: `calculateLampInfluence`, `updateActorLighting`, `updateAmbientEffects`, `updateIlluminatedDust`, `updateLanternGroundGlow`, `updateSaintNimbusVisibility`.

### Version identifiers

- Release tag: `v1.48.14.10`
- Source SHA-256: `db0ee75b21b1da8802f4d4b489179608253453d3a77ebd1e1b0dbdd94728ffe3`

## [V1.48.14.9](../../tree/v1.48.14.9)

### Contemporary release notes

- Typed wind frame snapshot; explicit cloud and meteor visibility. Add targeted weather tests and archive V1.48.14.8. No intended motion, color or random sequence changes.

### Added

- Introduced a wind settings snapshot and explicit sky visibility inputs.

### Documentation


### Source changes

- Compared with V1.48.14.8: 34 added/replacement and 18 removed/replaced source lines.
- Added functions: `readWindSettings`.
- Changed function declarations: `updateMeteors`, `updateSky`.

### Version identifiers

- Release tag: `v1.48.14.9`
- Source SHA-256: `e6bd339c4624826e33932dcca2935eae3f04fcea90a8f2184cf26500cc68f695`

## [V1.48.14.8](../../tree/v1.48.14.8)

### Contemporary release notes

- Five typed angel settings at the call site; preserve motion formulas. Add targeted source comparison against V1.48.14.7.

### Changed

- Passed typed angel animation settings to pose updates.

### Documentation


### Source changes

- Compared with V1.48.14.7: 18 added/replacement and 10 removed/replaced source lines.
- Changed function declarations: `updateAngelPoses`.

### Version identifiers

- Release tag: `v1.48.14.8`
- Source SHA-256: `34cc7fdb871d868408c90fe7aa8f584ed8d58c8b3c2002c0d96b89f04f7075c5`

## [V1.48.14.7](../../tree/v1.48.14.7)

### Contemporary release notes

- Organize developer comments by decisions, debt, rules, limitations and validation. Correct outdated function reference and UI description. Align external documentation; source regression ignores leading documentation and version. No executable change apart from version; extended tests outstanding.

### Documentation

- Reorganized embedded development and architecture guidance.

### Source changes

- Compared with V1.48.14.6: 31 added/replacement and 15 removed/replaced source lines.

### Version identifiers

- Release tag: `v1.48.14.7`
- Source SHA-256: `b01100280e7e78b58317b93231d269d68bf6b72bce74bc2188e21a2ffb014cd6`

## [V1.48.14.6](../../tree/v1.48.14.6)

### Contemporary release notes

- Version-only HTML update; archive unchanged V1.48.14.5. Add six test modules, shared browser helpers, runner, installation guide, development rules, architecture and report. Historical animation comparison, compiler API audit, visual regression and extended measurement outstanding.

### Documentation


### Testing

- Introduced the packaged test suite.

### Source changes

- Compared with V1.48.14.5: 1 added/replacement and 1 removed/replaced source lines.

### Version identifiers

- Release tag: `v1.48.14.6`
- Source SHA-256: `e07b831d2f1466e393717d6113f717a1ed8c121c19251295c7d9d6e2638cba9a`

## [V1.48.14.5](../../tree/v1.48.14.5)

### Changed

- Established the strict TypeScript technical baseline.

### Source changes

- Compared with V1.48.14.4: 7 added/replacement and 1 removed/replaced source lines.

### Version identifiers

- Release tag: `v1.48.14.5`
- Source SHA-256: `c434c2dc2cea64e2f8c9ebbb3338cff9b69c0beb28fc0fead56997b5484717ed`

## [V1.48.14.4](../../tree/v1.48.14.4)

### Source changes

- Compared with V1.48.14.3.1: 25 added/replacement and 18 removed/replaced source lines.
- Added functions: `updateFullscreenLabel`, `updatePlaybackLabel`.

### Version identifiers

- Release tag: `v1.48.14.4`
- Source SHA-256: `349c3b9746700107faf6c144faba20beb85bfee293ba01cc50829b05ba690474`

## [V1.48.14.3.1](../../tree/v1.48.14.3.1)

### Source changes

- Compared with V1.48.14.3: 67 added/replacement and 51 removed/replaced source lines.

### Version identifiers

- Release tag: `v1.48.14.3.1`
- Source SHA-256: `d28441600e052409398e3814c307a7fceecaef0a505bb3659bc06301f988d9f4`

## [V1.48.14.3](../../tree/v1.48.14.3)

### Source changes

- Compared with V1.48.14.2.1: 53 added/replacement and 34 removed/replaced source lines.
- Changed function declarations: `calculateSheepDesiredSpeed`, `updateSheepRest`.

### Version identifiers

- Release tag: `v1.48.14.3`
- Source SHA-256: `340b1ff624c830323f24a5e1ffcf0eb0969b71d9b2bab7995232e0a6423a1b98`

## [V1.48.14.2.1](../../tree/v1.48.14.2.1)

### Source changes

- Compared with V1.48.14.2: 18 added/replacement and 16 removed/replaced source lines.

### Version identifiers

- Release tag: `v1.48.14.2.1`
- Source SHA-256: `83364e98cd65a7cb3721eb6a260aaefc3f7198abae60aaed639fe5df7b6372e4`

## [V1.48.14.2](../../tree/v1.48.14.2)

### Source changes

- Compared with V1.48.14.1: 19 added/replacement and 10 removed/replaced source lines.
- Added functions: `isMessageKey`.

### Version identifiers

- Release tag: `v1.48.14.2`
- Source SHA-256: `6ee1a113b5c120a56987265a028dd864aa7e48848b4340f3d4fa6ede1b65099b`

## [V1.48.14.1](../../tree/v1.48.14.1)

### Source changes

- Compared with V1.48.14: 41 added/replacement and 28 removed/replaced source lines.
- Added functions: `bindLanguageControls`, `formatPlaybackRate`.

### Version identifiers

- Release tag: `v1.48.14.1`
- Source SHA-256: `a37690fddf54edaea1977eb89104254ddaef82aab9bae5ce603b06b829f24ca3`

## [V1.48.14](../../tree/v1.48.14)

### Source changes

- Compared with V1.48.13.1: 1 added/replacement and 1 removed/replaced source lines.

### Version identifiers

- Release tag: `v1.48.14`
- Source SHA-256: `7f151921fd8024f5d2f3e89d00be266e69a9bd93c6e8f2ba50c196ae56f2d97f`

## [V1.48.13.1](../../tree/v1.48.13.1)

### Source changes

- Compared with V1.48.13: 301 added/replacement and 301 removed/replaced source lines.

### Version identifiers

- Release tag: `v1.48.13.1`
- Source SHA-256: `a158b405ce9fa2fd796d5675110c9036604f5224c74d39fac50bd4a45e168d68`

## [V1.48.13](../../tree/v1.48.13)

### Source changes

- Compared with V1.48.12: 276 added/replacement and 125 removed/replaced source lines.

### Version identifiers

- Release tag: `v1.48.13`
- Source SHA-256: `5ce88bbd9cc8e478d28a0e0baf5b451faac1d44d33a7b93f8a2bdd6a4ef577dd`

## [V1.48.12](../../tree/v1.48.12)

### Source changes

- Compared with V1.48.11.4: 293 added/replacement and 133 removed/replaced source lines.
- Added functions: `localizeStaticInterface`, `translate`.

### Version identifiers

- Release tag: `v1.48.12`
- Source SHA-256: `66e84e1b2202452a9f68b78d49c073f6832ac3155f8b259fa62cf3c688586467`

## [V1.48.11.4](../../tree/v1.48.11.4)

### Source changes

- Compared with V1.48.11.3.5: 29 added/replacement and 3 removed/replaced source lines.

### Version identifiers

- Release tag: `v1.48.11.4`
- Source SHA-256: `dec2383570cbc16fe7ffda0a1bcb790ed582542f6f710c2ee048b71b62a01810`

## [V1.48.11.3.5](../../tree/v1.48.11.3.5)

### Source changes

- Compared with V1.48.11.3.4: 23 added/replacement and 14 removed/replaced source lines.

### Version identifiers

- Release tag: `v1.48.11.3.5`
- Source SHA-256: `b344828bd8e39b4ff1ca50ebac87515b29af3f8ffc45830e4c98926106c5c807`

## [V1.48.11.3.4](../../tree/v1.48.11.3.4)

### Source changes

- Compared with V1.48.11.3.3: 16 added/replacement and 5 removed/replaced source lines.

### Version identifiers

- Release tag: `v1.48.11.3.4`
- Source SHA-256: `99de1693dfdc7d0bd41ae5a23d8e86bcb72b7adaa355c653fb80376e8f86d517`

## [V1.48.11.3.3](../../tree/v1.48.11.3.3)

### Source changes

- Compared with V1.48.11.3.2: 13 added/replacement and 10 removed/replaced source lines.

### Version identifiers

- Release tag: `v1.48.11.3.3`
- Source SHA-256: `b21d847f4e0d87c6df1fc6ce1e708cf38dcccca96e154fce268f839a98562976`

## [V1.48.11.3.2](../../tree/v1.48.11.3.2)

### Source changes

- Compared with V1.48.11.3.1: 16 added/replacement and 8 removed/replaced source lines.

### Version identifiers

- Release tag: `v1.48.11.3.2`
- Source SHA-256: `e9c42ee1514483097225585db0035b6f50015d968b1424a5422b38340b84bc3c`

## [V1.48.11.3.1](../../tree/v1.48.11.3.1)

### Source changes

- Compared with V1.48.11.3: 151 added/replacement and 31 removed/replaced source lines.
- Added functions: `requireElement`.

### Version identifiers

- Release tag: `v1.48.11.3.1`
- Source SHA-256: `d624a3b7bbe9628fc7e84d099a72e6a30b15a729cb8fd4d337b8f71a71eead41`

## [V1.48.11.3](../../tree/v1.48.11.3)

### Source changes

- Compared with V1.48.11.2: 19 added/replacement and 16 removed/replaced source lines.

### Version identifiers

- Release tag: `v1.48.11.3`
- Source SHA-256: `8777f43a8412a0c38f7e7ebbdd7b11568305c92a9ad2879168549508273dfa19`

## [V1.48.11.2](../../tree/v1.48.11.2)

### Source changes

- Compared with V1.48.11.1: 39 added/replacement and 27 removed/replaced source lines.

### Version identifiers

- Release tag: `v1.48.11.2`
- Source SHA-256: `e75fa3fc0e23bad7afc05d442b47ca46ad12d136e5ffdfd5649f57e902bb85dd`

## [V1.48.11.1](../../tree/v1.48.11.1)

### Source changes

- Compared with V1.48.11: 25 added/replacement and 17 removed/replaced source lines.

### Version identifiers

- Release tag: `v1.48.11.1`
- Source SHA-256: `f789c9cbb17904307a4ca2dfd28c847f96666d864b60338b1df5b23c33dcf35e`

## [V1.48.11](../../tree/v1.48.11)

### Source changes

- Compared with V1.48.10: 122 added/replacement and 14 removed/replaced source lines.

### Version identifiers

- Release tag: `v1.48.11`
- Source SHA-256: `fd2d929d2d1224faf050c4565273d557a3ad80757c0740fa1699f30438e2138e`

## [V1.48.10](../../tree/v1.48.10)

### Source changes

- Compared with V1.48.9: 123 added/replacement and 4 removed/replaced source lines.

### Version identifiers

- Release tag: `v1.48.10`
- Source SHA-256: `a36b67a9a2afab242e6bbc34794a782f22b5ddf5d3fa7a1ea0bb1d057258cb7c`

## [V1.48.9](../../tree/v1.48.9)

### Source changes

- Compared with V1.48.8: 158 added/replacement and 4 removed/replaced source lines.

### Version identifiers

- Release tag: `v1.48.9`
- Source SHA-256: `e5c7dc689eaed58ef179f4701a19f126ca6642b2649c54cdcec63a2272688741`

## [V1.48.8](../../tree/v1.48.8)

### Source changes

- Compared with V1.48.7: 120 added/replacement and 10 removed/replaced source lines.

### Version identifiers

- Release tag: `v1.48.8`
- Source SHA-256: `d94375ffb4015fc307ae4d7e58740c10a8245255643321fe0f3671f7a9592757`

## [V1.48.7](../../tree/v1.48.7)

### Source changes

- Compared with V1.48.6.1: 176 added/replacement and 8 removed/replaced source lines.

### Version identifiers

- Release tag: `v1.48.7`
- Source SHA-256: `5c3326437de3fcede1ac6d4d29f8dbd49f78c2868cb09adce7d724c057d272f4`

## [V1.48.6.1](../../tree/v1.48.6.1)

### Source changes

- Compared with V1.48.6: 72 added/replacement and 8 removed/replaced source lines.

### Version identifiers

- Release tag: `v1.48.6.1`
- Source SHA-256: `4778e702cb4a0a1a61188be25efa59f5511d0d760e63d70481eb495204d96e66`

## [V1.48.6](../../tree/v1.48.6)

### Source changes

- Compared with V1.48.5: 102 added/replacement and 4 removed/replaced source lines.

### Version identifiers

- Release tag: `v1.48.6`
- Source SHA-256: `c564eaa7f36fbdae944f2429062961bc7115c919bd287ccad4fbda28aba9da95`

## [V1.48.5](../../tree/v1.48.5)

### Source changes

- Compared with V1.48.4.2: 107 added/replacement and 2 removed/replaced source lines.

### Version identifiers

- Release tag: `v1.48.5`
- Source SHA-256: `19b1bb2f0a995fbe713e9313b4b7f36761661b1b10cfa5176741f809120c06f4`

## [V1.48.4.2](../../tree/v1.48.4.2)

### Source changes

- Compared with V1.48.4.1: 128 added/replacement and 7 removed/replaced source lines.

### Version identifiers

- Release tag: `v1.48.4.2`
- Source SHA-256: `38353d20ec493b1ffae8427f06a4314fcd445f8323ab8a79dffdb95ebf9034e2`

## [V1.48.4.1](../../tree/v1.48.4.1)

### Source changes

- Compared with V1.48.4: 146 added/replacement and 5 removed/replaced source lines.

### Version identifiers

- Release tag: `v1.48.4.1`
- Source SHA-256: `638884ec72258a294c6c53406c3ccab093a84a987e5b0963b264fcdd9b21764c`

## [V1.48.4](../../tree/v1.48.4)

### Source changes

- Compared with V1.48.3.1: 108 added/replacement and 3 removed/replaced source lines.
- Changed function declarations: `createActor`.

### Version identifiers

- Release tag: `v1.48.4`
- Source SHA-256: `65cc9b87ab89ecf1449e2b1bdf764173154788a571ec1e43272dbceb1adda211`

## [V1.48.3.1](../../tree/v1.48.3.1)

### Source changes

- Compared with V1.48.3: 25 added/replacement and 1 removed/replaced source lines.

### Version identifiers

- Release tag: `v1.48.3.1`
- Source SHA-256: `9642d5b822bae42d1888227b618fd5e41466df1616c4f9b1e547966de2240a67`

## [V1.48.3](../../tree/v1.48.3)

### Source changes

- Compared with V1.48.2: 86 added/replacement and 32 removed/replaced source lines.

### Version identifiers

- Release tag: `v1.48.3`
- Source SHA-256: `5131c3170a3f91eb7e80c57d85c521d8442b49ac6944cabdd4960f6066a0a6ed`

## [V1.48.2](../../tree/v1.48.2)

### Source changes

- Compared with V1.48.0: 83 added/replacement and 7 removed/replaced source lines.
- Changed function declarations: `cacheBitmapLayer`, `createActor`, `createBitmapSource`.

### Version identifiers

- Release tag: `v1.48.2`
- Source SHA-256: `a45053fd4b33f84a2225b6e9a22904bb4bfb58c4c9fa128ce54d3d6c48af4f30`

## [V1.48.0](../../tree/v1.48.0)

### Source changes

- Compared with V1.47.9.8: 4 added/replacement and 4 removed/replaced source lines.

### Version identifiers

- Release tag: `v1.48.0`
- Source SHA-256: `d5284e19491654515ee8b1af8bf5e08c7a3393abc332dd9edc2dd8ebdab517c8`

## [V1.47.9.8](../../tree/v1.47.9.8)

### Source changes

- Compared with V1.47.9.7: 20 added/replacement and 16 removed/replaced source lines.
- Changed function declarations: `createCityWindow`.

### Version identifiers

- Release tag: `v1.47.9.8`
- Source SHA-256: `fdf5fe36ea758fcfe0079b54ab480eb1bd3c5c874e0b7c022116f9f58ac98d63`

## [V1.47.9.7](../../tree/v1.47.9.7)

### Source changes

- Compared with V1.47.9.6: 5 added/replacement and 5 removed/replaced source lines.

### Version identifiers

- Release tag: `v1.47.9.7`
- Source SHA-256: `f7ca17a2f461ee27d24b307e6e298ad8720f35a6f7d0407af15beb678344a241`

## [V1.47.9.6](../../tree/v1.47.9.6)

### Source changes

- Compared with V1.47.9.4: 22 added/replacement and 18 removed/replaced source lines.

### Version identifiers

- Release tag: `v1.47.9.6`
- Source SHA-256: `85a5b2ea1d2503c239e3711da097724abe14972fc982d39f4f6cc65f6f7a6ddf`

## [V1.47.9.4](../../tree/v1.47.9.4)

### Source changes

- Compared with V1.47.9.3: 117 added/replacement and 71 removed/replaced source lines.
- Added functions: `collectDashboardStatus`, `createDashboardView`, `getDashboardFpsHistory`, `refreshDashboard`, `renderDashboardChart`, `renderDashboardMetrics`, `renderDashboardSubsystems`.
- Changed function declarations: `formatPerformanceRow`, `renderPerformanceDashboard`.

### Version identifiers

- Release tag: `v1.47.9.4`
- Source SHA-256: `62ec976539cd7bb89a6fdccb5c06e543462d6ed6dc5f4bfdc5421374af761f11`

## [V1.47.9.3](../../tree/v1.47.9.3)

### Source changes

- Compared with V1.47.9.2: 42 added/replacement and 32 removed/replaced source lines.
- Changed function declarations: `selectCategory`, `setPanelVisibility`.

### Version identifiers

- Release tag: `v1.47.9.3`
- Source SHA-256: `f95833fd39ed09b4c6e6839df8536b72e4bd37eefd563fca492ced867da26810`

## [V1.47.9.2](../../tree/v1.47.9.2)

### Source changes

- Compared with V1.47.9.1: 384 added/replacement and 94 removed/replaced source lines.

### Version identifiers

- Release tag: `v1.47.9.2`
- Source SHA-256: `48bd9f7191dd447f3d47b05aeddf077edfea5c905f65410bc5e32c8ae3fbd311`

## [V1.47.9.1](../../tree/v1.47.9.1)

### Source changes

- Compared with V1.47.8.6: 93 added/replacement and 54 removed/replaced source lines.

### Version identifiers

- Release tag: `v1.47.9.1`
- Source SHA-256: `584e8df840b2301854b9399e5eea21d79bb87f9206cc0c0b944e79ea938f7312`

## [V1.47.8.6](../../tree/v1.47.8.6)

### Source changes

- Compared with V1.47.8.5: 10 added/replacement and 5 removed/replaced source lines.

### Version identifiers

- Release tag: `v1.47.8.6`
- Source SHA-256: `454bc2057e4fe1fb36d5766a644b3b164b46fdfae650ef13e1ed941239e14fbc`

## [V1.47.8.5](../../tree/v1.47.8.5)

### Source changes

- Compared with V1.47.8.4: 50 added/replacement and 32 removed/replaced source lines.

### Version identifiers

- Release tag: `v1.47.8.5`
- Source SHA-256: `3518c1306eb2e70ddfbca8231ffe53e1a05985de0e6cdcd3a2a7a0809ecf7bd4`

## [V1.47.8.4](../../tree/v1.47.8.4)

### Source changes

- Compared with V1.47.8.3: 16 added/replacement and 20 removed/replaced source lines.

### Version identifiers

- Release tag: `v1.47.8.4`
- Source SHA-256: `d3b0d7a6230d61cc03a1eeeb90dc08223c256093e87f9edf63a948904f007567`

## [V1.47.8.3](../../tree/v1.47.8.3)

### Source changes

- Compared with V1.47.8.2: 91 added/replacement and 39 removed/replaced source lines.
- Added functions: `formatMeasurement`.

### Version identifiers

- Release tag: `v1.47.8.3`
- Source SHA-256: `98af81984663e5c9dda27fbf48e0c4b3bc96334f9dfb3e581e17394cc87d0f4b`

## [V1.47.8.2](../../tree/v1.47.8.2)

### Source changes

- Compared with V1.47.8: 60 added/replacement and 42 removed/replaced source lines.
- Added functions: `startLongTaskObservation`, `stopLongTaskObservation`.

### Version identifiers

- Release tag: `v1.47.8.2`
- Source SHA-256: `d11a856a49a96827238917c3dbcbee8e49299651de0a523e90ea8dd4964d1de8`

## [V1.47.8](../../tree/v1.47.8)

### Source changes

- Compared with V1.47.7: 33 added/replacement and 26 removed/replaced source lines.
- Changed function declarations: `selectCategory`.

### Version identifiers

- Release tag: `v1.47.8`
- Source SHA-256: `a2b3267825e12659096156a28ce8a4a14081dcb6a1f7f648e310ed40f6ca275c`

## [V1.47.7](../../tree/v1.47.7)

### Source changes

- Compared with V1.47.6: 25 added/replacement and 15 removed/replaced source lines.

### Version identifiers

- Release tag: `v1.47.7`
- Source SHA-256: `e25d86fe582dcac1d78c9a30ad5a3d526eccfe6abe1befd40983958aca988ba7`

## [V1.47.6](../../tree/v1.47.6)

### Source changes

- Compared with V1.47.5: 87 added/replacement and 12 removed/replaced source lines.
- Added functions: `bindWorkspaceControls`, `selectCategory`, `setPanelVisibility`.

### Version identifiers

- Release tag: `v1.47.6`
- Source SHA-256: `1b2bf166fe2af2234ef8ac834c261a9c237a10b587f0c005f99469fbbb8eb888`

## [V1.47.5](../../tree/v1.47.5)

### Source changes

- Compared with V1.47.4.1: 92 added/replacement and 5 removed/replaced source lines.
- Added functions: `renderPerformanceDashboard`.

### Version identifiers

- Release tag: `v1.47.5`
- Source SHA-256: `6225944b06f89d5e36b3ed76124e25f818d5ef3b825cfea67695a15d072c0c46`

## [V1.47.4.1](../../tree/v1.47.4.1)

### Source changes

- Compared with V1.47.4: 30 added/replacement and 2 removed/replaced source lines.

### Version identifiers

- Release tag: `v1.47.4.1`
- Source SHA-256: `6d2c2cc3485877f0593439d680fb35c7006ebfde3934083c4469df69281f5295`

## [V1.47.4](../../tree/v1.47.4)

### Source changes

- Compared with V1.47.3: 52 added/replacement and 27 removed/replaced source lines.

### Version identifiers

- Release tag: `v1.47.4`
- Source SHA-256: `4d2b1a296b92c5466e0ca8a690ff690a618e11d99e2dd3b335ae51427bba9382`

## [V1.47.3](../../tree/v1.47.3)

### Source changes

- Compared with V1.47.2: 134 added/replacement and 116 removed/replaced source lines.

### Version identifiers

- Release tag: `v1.47.3`
- Source SHA-256: `884b7cfc327e9474eef6d66c08648ed8a7fa58b76ab3ea3f12d5bf8557ef6fbb`

## [V1.47.2](../../tree/v1.47.2)

### Source changes

- Compared with V1.47.1: 68 added/replacement and 85 removed/replaced source lines.

### Version identifiers

- Release tag: `v1.47.2`
- Source SHA-256: `7995a04b27268e3528f37b6095c68c07538f724014a52683b0c340a203df7aa5`

## [V1.47.1](../../tree/v1.47.1)

### Source changes

- Compared with V1.47.0: 90 added/replacement and 96 removed/replaced source lines.

### Version identifiers

- Release tag: `v1.47.1`
- Source SHA-256: `b9396fe7b11b9409fe70d3f3cbfc2b648b7f3ccbd2b071cb5bb0b2df166f51fc`

## [V1.47.0](../../tree/v1.47.0)

### Source changes

- Compared with V1.46.127.2: 14 added/replacement and 1 removed/replaced source lines.

### Version identifiers

- Release tag: `v1.47.0`
- Source SHA-256: `614b25ed82e2bfb34aaa5273c897a6e35f785928778a907155816db77bf9b990`

## [V1.46.127.2](../../tree/v1.46.127.2)

### Source changes

- Compared with V1.46.127.1: 56 added/replacement and 49 removed/replaced source lines.
- Added functions: `formatPerformanceRow`.
- Removed functions: `displayPerformanceRow`.
- Changed function declarations: `createActor`.

### Version identifiers

- Release tag: `v1.46.127.2`
- Source SHA-256: `905fdeb13f81c28514acc7e530877ee8941ebd7690c77beee73f4fcca0696cae`

## [V1.46.127.1](../../tree/v1.46.127.1)

### Source changes

- Compared with V1.46.127: 58 added/replacement and 58 removed/replaced source lines.
- Changed function declarations: `advanceFrameDeadline`, `consumeScheduledUpdate`, `drawSheepLeg`, `transformBodyPart`.

### Version identifiers

- Release tag: `v1.46.127.1`
- Source SHA-256: `07f6f511e48f5cdc3c71a37d808cb66193a842720c375da075e98f850a53f700`

## [V1.46.127](../../tree/v1.46.127)

### Source changes

- Compared with V1.46.126.5: 1 added/replacement and 1 removed/replaced source lines.

### Version identifiers

- Release tag: `v1.46.127`
- Source SHA-256: `65543e13f1dadf11cc44890186fa5a81815e644c22e81c6f2ba6204057be1148`

## [V1.46.126.5](../../tree/v1.46.126.5)

### Source changes

- Compared with V1.46.126.4: 47 added/replacement and 24 removed/replaced source lines.
- Changed function declarations: `cacheBitmapLayer`, `createAngelArms`, `createAngelClothing`, `createBitmapSource`.

### Version identifiers

- Release tag: `v1.46.126.5`
- Source SHA-256: `13dcd9ac3068a8e517dee0ac93620cdbae84f25f3b0a2f41956cde2ba7049d0f`

## [V1.46.126.4](../../tree/v1.46.126.4)

### Source changes

- Compared with V1.46.126.3: 24 added/replacement and 7 removed/replaced source lines.

### Version identifiers

- Release tag: `v1.46.126.4`
- Source SHA-256: `8f807375887a2c03aee1a59802266f60e418a6f667620b44850baad6ca33ed73`

## [V1.46.126.3](../../tree/v1.46.126.3)

### Source changes

- Compared with V1.46.126.2: 249 added/replacement and 163 removed/replaced source lines.

### Version identifiers

- Release tag: `v1.46.126.3`
- Source SHA-256: `54e085d77ea59cd3ab69a71bca5d474f2a02348db3edb163febd3cb75361dbe0`

## [V1.46.126.2](../../tree/v1.46.126.2)

### Source changes

- Compared with V1.46.126.1: 55 added/replacement and 37 removed/replaced source lines.
- Changed function declarations: `cacheBitmapLayer`, `createBitmapSource`.

### Version identifiers

- Release tag: `v1.46.126.2`
- Source SHA-256: `30ffc3cef3b01a69903962480e4298cdd71f336ec6f6d8e194f84389ca95ea04`

## [V1.46.126.1](../../tree/v1.46.126.1)

### Source changes

- Compared with V1.46.126: 52 added/replacement and 16 removed/replaced source lines.

### Version identifiers

- Release tag: `v1.46.126.1`
- Source SHA-256: `75ed0bfd4b9ac9d28e60e9500077232d1d78b25eed22b8f510feff218f05e42d`

## [V1.46.126](../../tree/v1.46.126)

### Source changes

- Compared with V1.46.125.1: 1 added/replacement and 1 removed/replaced source lines.

### Version identifiers

- Release tag: `v1.46.126`
- Source SHA-256: `3e85c91fa8d0965578d9ed5acc4b4e4d062bff4256442d5822676f5393be36a8`

## [V1.46.125.1](../../tree/v1.46.125.1)

### Source changes

- Compared with V1.46.125: 44 added/replacement and 24 removed/replaced source lines.

### Version identifiers

- Release tag: `v1.46.125.1`
- Source SHA-256: `460b0dd5b08697511f9e1dd1ea5984c75ac5b3b725e2ba2232443ca46def0a2a`

## [V1.46.125](../../tree/v1.46.125)

### Source changes

- Compared with V1.46.124: 47 added/replacement and 22 removed/replaced source lines.
- Added functions: `calculateCaravanGroundY`.

### Version identifiers

- Release tag: `v1.46.125`
- Source SHA-256: `a71f66ca4db24bde20ab601c6db03336b5ca2a37f7b018a48d1327701a1dcbc6`

## [V1.46.124](../../tree/v1.46.124)

### Source changes

- Compared with V1.46.123: 72 added/replacement and 59 removed/replaced source lines.
- Changed function declarations: `countUpdate`, `getInteractionEnvelope`, `updateSimulationClock`.

### Version identifiers

- Release tag: `v1.46.124`
- Source SHA-256: `71766736f1c7fdde04ff8751b6008b7acb8789db87ca6632e028209b3f0e1894`

## [V1.46.123](../../tree/v1.46.123)

### Source changes

- Compared with V1.46.122: 88 added/replacement and 61 removed/replaced source lines.
- Changed function declarations: `getWindStrengthAtPosition`.

### Version identifiers

- Release tag: `v1.46.123`
- Source SHA-256: `c0825da1a48e9da6d71927fdf7877a4d5bd5e4a104a9eaffb472254ef2f5a925`

## [V1.46.122](../../tree/v1.46.122)

### Source changes

- Compared with V1.46.121.2: 44 added/replacement and 27 removed/replaced source lines.
- Changed function declarations: `updateActorColorMatrix`, `updateActorShadows`.

### Version identifiers

- Release tag: `v1.46.122`
- Source SHA-256: `25d5f56fc24bec9f804827fa131f1787955fd83f54ff4ad480867403f610efb1`

## [V1.46.121.2](../../tree/v1.46.121.2)

### Source changes

- Compared with V1.46.121.1: 114 added/replacement and 82 removed/replaced source lines.

### Version identifiers

- Release tag: `v1.46.121.2`
- Source SHA-256: `2e35a7fe8fe5dc7bfa2af798523583bbb443873665a1b583fc2763f49206feca`

## [V1.46.121.1](../../tree/v1.46.121.1)

### Source changes

- Compared with V1.46.121: 99 added/replacement and 86 removed/replaced source lines.
- Changed function declarations: `updateActorSecondaryPose`, `updateAnimalDetailPose`.

### Version identifiers

- Release tag: `v1.46.121.1`
- Source SHA-256: `70b45c9dd89435415c4e1f16dec9ee0f95b241f762f3fea62335d18893b65fb9`

## [V1.46.121](../../tree/v1.46.121)

### Source changes

- Compared with V1.46.120: 92 added/replacement and 56 removed/replaced source lines.
- Added functions: `calculateShepherdStrideOffset`.

### Version identifiers

- Release tag: `v1.46.121`
- Source SHA-256: `8b04b75325aae01ffead3e0c9d222c7371887f5af5c8c6795cc470e32fabfbae`

## [V1.46.120](../../tree/v1.46.120)

### Source changes

- Compared with V1.46.119: 59 added/replacement and 30 removed/replaced source lines.

### Version identifiers

- Release tag: `v1.46.120`
- Source SHA-256: `15a16d05ca7e45cf77448eb99648536e01fe387192072176c256b172e5d19a84`

## [V1.46.119](../../tree/v1.46.119)

### Source changes

- Compared with V1.46.118: 1 added/replacement and 1 removed/replaced source lines.

### Version identifiers

- Release tag: `v1.46.119`
- Source SHA-256: `d1c53b16c84957f5640387a120cfb8dcda19dac205f59573c7be5e4055650269`

## [V1.46.118](../../tree/v1.46.118)

### Source changes

- Compared with V1.46.117: 38 added/replacement and 1 removed/replaced source lines.

### Version identifiers

- Release tag: `v1.46.118`
- Source SHA-256: `711214dec89dfac40d7754523e837ad2fac49bf048fb3998e9bdb9ea14cfff7f`

## [V1.46.117](../../tree/v1.46.117)

### Source changes

- Compared with V1.46.116.1: 21 added/replacement and 5 removed/replaced source lines.

### Version identifiers

- Release tag: `v1.46.117`
- Source SHA-256: `c356dcfeb44d7db8536b03a4c9e0011dbe9e76ef8f09c961f78c91ab0ca80ba4`

## [V1.46.116.1](../../tree/v1.46.116.1)

### Source changes

- Compared with V1.46.116: 210 added/replacement and 210 removed/replaced source lines.
- Added functions: `createFurTexture`.
- Removed functions: `fur`.

### Version identifiers

- Release tag: `v1.46.116.1`
- Source SHA-256: `c472bd20abd2f2a9dd64bbb80a3eac29c8446755ed3b460d9c94100d3849b073`

## [V1.46.116](../../tree/v1.46.116)

### Source changes

- Compared with V1.46.115: 27 added/replacement and 27 removed/replaced source lines.

### Version identifiers

- Release tag: `v1.46.116`
- Source SHA-256: `68214abdc7be611073185267d1ddc43a6d1e6096ac17811772ecd3be124a8ee9`

## [V1.46.115](../../tree/v1.46.115)

### Source changes

- Compared with V1.46.114: 77 added/replacement and 89 removed/replaced source lines.

### Version identifiers

- Release tag: `v1.46.115`
- Source SHA-256: `0b6e9bfd00765c930ca423ed8f067c6b4ce3b028b81e7392ff4e625df0da664e`

## [V1.46.114](../../tree/v1.46.114)

### Source changes

- Compared with V1.46.113: 50 added/replacement and 1 removed/replaced source lines.

### Version identifiers

- Release tag: `v1.46.114`
- Source SHA-256: `04db1fbc5070a94d2b3f46532dac4eb0d6490258887e7824fc29ae5e18930b02`

## [V1.46.113](../../tree/v1.46.113)

### Source changes

- Compared with V1.46.112: 1 added/replacement and 1 removed/replaced source lines.

### Version identifiers

- Release tag: `v1.46.113`
- Source SHA-256: `60f1d943eba63e62134abddc7ef8b8acd15cceca81845a84976e744fb73cd610`

## [V1.46.112](../../tree/v1.46.112)

### Source changes

- Compared with V1.46.111: 4 added/replacement and 1 removed/replaced source lines.

### Version identifiers

- Release tag: `v1.46.112`
- Source SHA-256: `25eb38b88d08b60133340fdaa3f8d24f017f54ec059d547070baac9d5c0ae3de`

## [V1.46.111](../../tree/v1.46.111)

### Source changes

- Compared with V1.46.110: 5 added/replacement and 1 removed/replaced source lines.

### Version identifiers

- Release tag: `v1.46.111`
- Source SHA-256: `47230385c136b70cc2413c8c0f7bb3c38c042cc947de73e01f49a04c5415bd49`

## [V1.46.110](../../tree/v1.46.110)

### Source changes

- Compared with V1.46.109.1: 1 added/replacement and 1 removed/replaced source lines.

### Version identifiers

- Release tag: `v1.46.110`
- Source SHA-256: `d9ae96e5ab837745539b254fb3e8e07a8f435137319df85e9f2dec4a5e525059`

## [V1.46.109.1](../../tree/v1.46.109.1)

### Source changes

- Compared with V1.46.109: 2 added/replacement and 2 removed/replaced source lines.

### Version identifiers

- Release tag: `v1.46.109.1`
- Source SHA-256: `d3617d4165bfe04ff55a259744819832f609f31326107f195228be492f702cb9`

## [V1.46.109](../../tree/v1.46.109)

### Source changes

- Compared with V1.46.108: 96 added/replacement and 86 removed/replaced source lines.
- Added functions: `initializeLightingDefinitions`.
- Changed function declarations: `initializeActorLighting`, `updateLanternGroundGlow`.

### Version identifiers

- Release tag: `v1.46.109`
- Source SHA-256: `03ccaac95934b787cd9c2a6e7cf66974cb605ea1e8bc5e62e14cbab38a805069`

## [V1.46.108](../../tree/v1.46.108)

### Source changes

- Compared with V1.46.107: 41 added/replacement and 25 removed/replaced source lines.
- Added functions: `collectPerformanceRow`, `displayPerformanceRow`, `storePerformanceRow`, `updateWalkingHerdActorPose`.

### Version identifiers

- Release tag: `v1.46.108`
- Source SHA-256: `7f340e578793c582708112f957ccb8092988c1a2c991280ebaccfea66ac8f6a7`

## [V1.46.107](../../tree/v1.46.107)

### Source changes

- Compared with V1.46.106: 46 added/replacement and 33 removed/replaced source lines.
- Added functions: `calculateSheepDesiredSpeed`, `scheduleNextMeteor`, `startMeteor`, `updateSheepRest`.

### Version identifiers

- Release tag: `v1.46.107`
- Source SHA-256: `b0a1e137956d2d96c0c524743257e20fb4c8642018f5f746849adaee457a2776`

## [V1.46.106](../../tree/v1.46.106)

### Source changes

- Compared with V1.46.105: 1 added/replacement and 1 removed/replaced source lines.

### Version identifiers

- Release tag: `v1.46.106`
- Source SHA-256: `cc4dc06039a4f1c9dd2f6e72e65a307bf5ed916c36f5fdf9eca1f11c6ac5e9a7`

## [V1.46.105](../../tree/v1.46.105)

### Source changes

- Compared with V1.46.104: 1 added/replacement and 1 removed/replaced source lines.

### Version identifiers

- Release tag: `v1.46.105`
- Source SHA-256: `aa9c56a7ed9713e9f584d0c128daa90223553b1ec826bc38d40bd6f23abe7f00`

## [V1.46.104](../../tree/v1.46.104)

### Source changes

- Compared with V1.46.103: 26 added/replacement and 30 removed/replaced source lines.
- Changed function declarations: `createArticulatedLeg`, `createCityHouse`, `createCityWindow`, `createFallbackHumanBody`, `createMasonryTexture`, `createOxHead`, `drawFleece`, `fur`.

### Version identifiers

- Release tag: `v1.46.104`
- Source SHA-256: `a791ce3636cca88a0abb0436042743be1bac1aa7573dd710e18e324c69f43b59`

## [V1.46.103](../../tree/v1.46.103)

### Source changes

- Compared with V1.46.102: 119 added/replacement and 91 removed/replaced source lines.
- Added functions: `createTerrainAndRoadTextures`, `drawForegroundTufts`, `drawGroundCover`, `drawGroundLightAndGrain`, `drawRoadGrain`, `drawRoadSurface`, `drawRoadVerge`, `drawVegetationIslands`.

### Version identifiers

- Release tag: `v1.46.103`
- Source SHA-256: `de464581319ac626013b4c72a074e1f3cf7d4e02704252875c3cce099fca013e`

## [V1.46.102](../../tree/v1.46.102)

### Source changes

- Compared with V1.46.101: 132 added/replacement and 120 removed/replaced source lines.
- Added functions: `createFallbackHumanBody`, `createFallbackHumanHead`, `createGenericAnimalBody`, `createGenericAnimalHead`.
- Changed function declarations: `createAnimalFigure`, `createHumanFigure`.

### Version identifiers

- Release tag: `v1.46.102`
- Source SHA-256: `ca67085dbfacfbd492a20be0f52bd5aa05be0f577789e9dd6732bab5e11677e7`

## [V1.46.101](../../tree/v1.46.101)

### Source changes

- Compared with V1.46.100: 26 added/replacement and 18 removed/replaced source lines.
- Added functions: `updateActorLightingFilter`, `updateActorShadows`.
- Changed function declarations: `updateActorLighting`.

### Version identifiers

- Release tag: `v1.46.101`
- Source SHA-256: `d52d68d4f8c6c508c7d4e5ac1d1a4305d76eb974b75d89991be9cf9186771c5d`

## [V1.46.100](../../tree/v1.46.100)

### Source changes

- Compared with V1.46.99: 43 added/replacement and 31 removed/replaced source lines.
- Added functions: `updateActorSecondaryPose`, `updateAnimalDetailPose`, `updateShepherdLegPose`, `updateShepherdStaffPose`.
- Changed function declarations: `renderActor`, `updateShepherdPose`.

### Version identifiers

- Release tag: `v1.46.100`
- Source SHA-256: `b7678110b28c85ae5d252e577560c2443902aa7c7e8723a9ccb9db8511e4aa1a`

## [V1.46.99](../../tree/v1.46.99)

### Source changes

- Compared with V1.46.98: 4 added/replacement and 3 removed/replaced source lines.

### Version identifiers

- Release tag: `v1.46.99`
- Source SHA-256: `353799267e9db8d7f603f65d0e6bdc1286ed17b22513a880feee74e98d9d92d7`

## [V1.46.98](../../tree/v1.46.98)

### Source changes

- Compared with V1.46.97: 1 added/replacement and 1 removed/replaced source lines.

### Version identifiers

- Release tag: `v1.46.98`
- Source SHA-256: `2bb224ac99cc6cd71c7419f56b772250a552d78779b0565ab5a273742356686e`

## [V1.46.97](../../tree/v1.46.97)

### Source changes

- Compared with V1.46.96: 278 added/replacement and 43 removed/replaced source lines.

### Version identifiers

- Release tag: `v1.46.97`
- Source SHA-256: `14fdcd1e84d33bc9adac8448a667cae382f1436ce94d427bec6118e989536121`

## [V1.46.96](../../tree/v1.46.96)

### Source changes

- Compared with V1.46.95: 21 added/replacement and 13 removed/replaced source lines.

### Version identifiers

- Release tag: `v1.46.96`
- Source SHA-256: `534e629a2b15d0b0050fed12c79789d3d4b2141c4be4bd3fc476621e53535b79`

## [V1.46.95](../../tree/v1.46.95)

### Source changes

- Compared with V1.46.94: 39 added/replacement and 20 removed/replaced source lines.
- Added functions: `bindBitmapCacheControls`, `bindControls`, `bindInteractionControls`, `bindWeatherControls`, `exportPerformanceCsv`, `handleManualDustDevil`, `handleManualWindGust`, `handlePerformanceToggle`, `handleSteadyWindChange`, `startSelectedInteraction`.

### Version identifiers

- Release tag: `v1.46.95`
- Source SHA-256: `06c098a42af944d4eb30d6ae9fff474a740189617624df326dd072c15b76fe3e`

## [V1.46.94](../../tree/v1.46.94)

### Source changes

- Compared with V1.46.93: 17 added/replacement and 13 removed/replaced source lines.
- Added functions: `calculateLightFlicker`.

### Version identifiers

- Release tag: `v1.46.94`
- Source SHA-256: `d3698bdab5dbe9f1a7940a711c5038936e5d02b9bb3ef1c8333d6e79861f52ba`

## [V1.46.93](../../tree/v1.46.93)

### Source changes

- Compared with V1.46.92: 70 added/replacement and 64 removed/replaced source lines.
- Added functions: `calculateRoadYAtSceneX`, `smoothShadowProgress`.
- Removed functions: `getRoadY`, `smoothShadow`.
- Changed function declarations: `advanceFrameDeadline`, `animationFrame`, `runAnimationFrame`.

### Version identifiers

- Release tag: `v1.46.93`
- Source SHA-256: `be5be1f848146fa7ae324f730cc0d4989117778b88f929e344014196848a861d`

## [V1.46.92](../../tree/v1.46.92)

### Source changes

- Compared with V1.46.91: 136 added/replacement and 116 removed/replaced source lines.
- Added functions: `calculateLampInfluence`, `consumeScheduledUpdate`, `createAnimalFigure`, `createCityWindow`, `createHumanFigure`, `createRoundedStrokePath`, `getActorBaseShadowRadius`, `getOrCreateWindMetadata`.
- Removed functions: `buildAnimalFigure`, `buildHumanFigure`, `cityWindow`, `faceLine`, `getActorShadowRadius`, `getLampInfluence`, `getWindMetadata`, `isUpdateDue`.

### Version identifiers

- Release tag: `v1.46.92`
- Source SHA-256: `4a2a7a96c9c776c952d5b5e9c908e6ed7c1102e8bda06f0f03c6200463b3c700`

## [V1.46.91](../../tree/v1.46.91)

### Source changes

- Compared with V1.46.90: 584 added/replacement and 199 removed/replaced source lines.
- Added functions: `getActorShadowRadius`.

### Version identifiers

- Release tag: `v1.46.91`
- Source SHA-256: `e16ddb456ecbe48fc3e2ee851e3b52e06d6fb10df9dca90443603b0b916ace12`

## [V1.46.90](../../tree/v1.46.90)

### Source changes

- Compared with V1.46.89: 40 added/replacement and 37 removed/replaced source lines.

### Version identifiers

- Release tag: `v1.46.90`
- Source SHA-256: `5e7a7e7f7792e8b19a7b7aa26709ece57c5bb03ac60aa5915162d89e11aa6763`

## [V1.46.89](../../tree/v1.46.89)

### Source changes

- Compared with V1.46.88: 94 added/replacement and 88 removed/replaced source lines.

### Version identifiers

- Release tag: `v1.46.89`
- Source SHA-256: `e9a661447be1309c882944e3b258f9e78af15ea4fbe24c91c34609576d57c2f1`

## [V1.46.88](../../tree/v1.46.88)

### Source changes

- Compared with V1.46.87: 1 added/replacement and 1 removed/replaced source lines.

### Version identifiers

- Release tag: `v1.46.88`
- Source SHA-256: `9354623aa90f8d7528809c5ee1f976fbfdb37a2768efa12c6b88b1219e81fb63`

## [V1.46.87](../../tree/v1.46.87)

### Source changes

- Compared with V1.46.86: 62 added/replacement and 46 removed/replaced source lines.
- Added functions: `createSeededRandom`, `nextSeededRandom`, `selectRandomSource`.

### Version identifiers

- Release tag: `v1.46.87`
- Source SHA-256: `02af9f3810058aace87f9764e56ecec8546faed490b958ef14b06b9bc77bdc54`

## [V1.46.86](../../tree/v1.46.86)

### Source changes

- Compared with V1.46.85: 64 added/replacement and 132 removed/replaced source lines.
- Added functions: `initializeApplication`.
- Removed functions: `groupDeveloperControls`.

### Version identifiers

- Release tag: `v1.46.86`
- Source SHA-256: `28b801defc2dbf4e002cd5c0b769db2b6d9556528e7fd581759e26f034c4762f`

## [V1.46.85](../../tree/v1.46.85)

### Source changes

- Compared with V1.46.84: 54 added/replacement and 46 removed/replaced source lines.
- Added functions: `renderStationaryActor`, `renderWalkingActor`.
- Changed function declarations: `createArticulatedLeg`, `createStyledPathDrawer`, `updateActorLighting`, `updateAmbientEffects`, `updateSky`.

### Version identifiers

- Release tag: `v1.46.85`
- Source SHA-256: `51e9bbba3050051e01933f3211b164cfb42512e6bebf957aec8f9a4b5b383918`

## [V1.46.84](../../tree/v1.46.84)

### Source changes

- Compared with V1.46.83: 77 added/replacement and 57 removed/replaced source lines.
- Added functions: `countUpdate`.
- Changed function declarations: `getLightFlicker`, `isUpdateDue`.

### Version identifiers

- Release tag: `v1.46.84`
- Source SHA-256: `1a43768e5dc4137c87bbf6a2dc8de1cf9312b38c5dd912ca64eba5eabb5b9dc2`

## [V1.46.83](../../tree/v1.46.83)

### Source changes

- Compared with V1.46.82: 135 added/replacement and 103 removed/replaced source lines.
- Changed function declarations: `advanceFrameDeadline`, `flushPoseTransforms`.

### Version identifiers

- Release tag: `v1.46.83`
- Source SHA-256: `dfdbbd7900d7ff6b23e0fdb01b3d2b6c91556ead75a58fdb77f390f6a5fd1244`

## [V1.46.82](../../tree/v1.46.82)

### Source changes

- Compared with V1.46.81: 178 added/replacement and 148 removed/replaced source lines.
- Added functions: `cacheBitmapLayer`, `createHerdLeaderLantern`, `updateActorColorMatrix`, `updateDonkeyInteractionPose`, `updateInfantInteractionPose`, `updateJosephInteractionPose`, `updateMaryInteractionPose`, `updateOxInteractionPose`, `updateRestingLambInteractionPose`.
- Changed function declarations: `updateActorLighting`.

### Version identifiers

- Release tag: `v1.46.82`
- Source SHA-256: `b3d8139e0ab0f947514324919432662cca63c724286447d201048576c9e16e34`

## [V1.46.81](../../tree/v1.46.81)

### Source changes

- Compared with V1.46.80: 57 added/replacement and 34 removed/replaced source lines.
- Added functions: `advanceFrameDeadline`, `initializeActorLighting`, `recycleHerdActors`, `updateAngelPoses`, `updateIlluminatedDust`, `updateSaintNimbusVisibility`.
- Changed function declarations: `createShepherdGroup`, `updateAngelsAndDust`.

### Version identifiers

- Release tag: `v1.46.81`
- Source SHA-256: `6ade7dcb8cd4d171cdf440ef7b456f8ed7b0fc63bd17fb12f66c9fb7f48a6a18`

## [V1.46.80](../../tree/v1.46.80)

### Source changes

- Compared with V1.46.79: 78 added/replacement and 60 removed/replaced source lines.

### Version identifiers

- Release tag: `v1.46.80`
- Source SHA-256: `a7e884919e43fba798049c592f5fbb0c66ebfeed86030b6bba30cd00ee50d81b`

## [V1.46.79](../../tree/v1.46.79)

### Source changes

- Compared with V1.46.78: 148 added/replacement and 148 removed/replaced source lines.
- Added functions: `collectSvgDependencies`.
- Removed functions: `refs`.
- Changed function declarations: `createAngelArms`, `createAngelClothing`, `recordPerformanceSample`, `rock`, `tree`, `tuft`.

### Version identifiers

- Release tag: `v1.46.79`
- Source SHA-256: `f9c313d9926375efa6bfe50acac1904ee9e475b3cd1ac233956707c764aed194`

## [V1.46.78](../../tree/v1.46.78)

### Source changes

- Compared with V1.46.77: 300 added/replacement and 300 removed/replaced source lines.
- Added functions: `drawSheepPath`.
- Removed functions: `P`.
- Changed function declarations: `cityWindow`, `createAngel`, `createDonkey`, `createDonkeyHead`, `createGrazingSheep`, `createLamp`, `createOxHead`, `createRestingLamb`, `createWalkingSheep`, `drawFloorPath`, `drawTimber`, `getHerdPoolKey`, `getWindMetadata`, `renderActor`, `smoothShadow`, `updateActorLighting`, `updateBabyPose`, `updateCaravanPose`.

### Version identifiers

- Release tag: `v1.46.78`
- Source SHA-256: `31780b67469d4da7b49922d6000e33227a15d1ea42a3912ad2e438e434cd5736`

## [V1.46.77](../../tree/v1.46.77)

### Source changes

- Compared with V1.46.76: 47 added/replacement and 14 removed/replaced source lines.
- Added functions: `runAnimationFrame`.
- Changed function declarations: `toggleFullscreen`.

### Version identifiers

- Release tag: `v1.46.77`
- Source SHA-256: `229b56c07c13be44eb5d2f354504e3b1eddd049cf1c810ce8f1964cbed613899`

## [V1.46.76](../../tree/v1.46.76)

### Source changes

- Compared with V1.46.75: 35 added/replacement and 17 removed/replaced source lines.
- Added functions: `bindPlaybackControls`, `bindSceneInvalidationEvents`, `requestSceneUpdate`, `resetScene`, `toggleFullscreen`, `togglePlayback`.

### Version identifiers

- Release tag: `v1.46.76`
- Source SHA-256: `c1545f2ddf11e494f2fab8026dc3c2c13488bc44532f8e4b24b108a7aec2133f`

## [V1.46.75](../../tree/v1.46.75)

### Source changes

- Compared with V1.46.74: 102 added/replacement and 97 removed/replaced source lines.

### Version identifiers

- Release tag: `v1.46.75`
- Source SHA-256: `b88d159e8de78c214520211ccbbdd8fed2e34e6b477a30a1564ac2c7ca1a13a3`

## [V1.46.74](../../tree/v1.46.74)

### Source changes

- Compared with V1.46.73: 39 added/replacement and 12 removed/replaced source lines.

### Version identifiers

- Release tag: `v1.46.74`
- Source SHA-256: `a74ed2a5d46502429b8def825921598b77960985a2351792efe28328b860163e`

## [V1.46.73](../../tree/v1.46.73)

### Source changes

- Compared with V1.46.72: 89 added/replacement and 60 removed/replaced source lines.

### Version identifiers

- Release tag: `v1.46.73`
- Source SHA-256: `6e9ec51e1a8457d3f61c99fdc4e05b16c3d1b62817d3ec9ab28f1be3aab67d95`

## [V1.46.72](../../tree/v1.46.72)

### Source changes

- Compared with V1.46.71: 29 added/replacement and 21 removed/replaced source lines.

### Version identifiers

- Release tag: `v1.46.72`
- Source SHA-256: `428dd6255ffd037804728317420abeee9dccbec854cced4c2495bbbd630a9ec0`

## [V1.46.71](../../tree/v1.46.71)

### Source changes

- Compared with V1.46.70: 53 added/replacement and 11 removed/replaced source lines.

### Version identifiers

- Release tag: `v1.46.71`
- Source SHA-256: `b7e3b3b59f944cca393c49dcddd8a2df43b3f5d5e9f69d64f259cfc79459a5b6`

## [V1.46.70](../../tree/v1.46.70)

### Source changes

- Compared with V1.46.69: 46 added/replacement and 19 removed/replaced source lines.

### Version identifiers

- Release tag: `v1.46.70`
- Source SHA-256: `bef1c7c755e60003249bbdd9d183003029d1c0e2828e022961e33c08d020df68`

## [V1.46.69](../../tree/v1.46.69)

### Source changes

- Compared with V1.46.68: 59 added/replacement and 29 removed/replaced source lines.
- Changed function declarations: `updateCamelGait`.

### Version identifiers

- Release tag: `v1.46.69`
- Source SHA-256: `9225aaecc0fb7b623087483577cb7e9b638f868f31c22efb58b02c9ef5d38f26`

## [V1.46.68](../../tree/v1.46.68)

### Source changes

- Compared with V1.46.67: 39 added/replacement and 17 removed/replaced source lines.

### Version identifiers

- Release tag: `v1.46.68`
- Source SHA-256: `023dbfd9753e3bfca2a082e123f4d27c438802c090eea6641ef8dd8152f76a8c`

## [V1.46.67](../../tree/v1.46.67)

### Source changes

- Compared with V1.46.66: 3 added/replacement and 1 removed/replaced source lines.

### Version identifiers

- Release tag: `v1.46.67`
- Source SHA-256: `f2f64d9242b424921aeb2c8fa578c3f9dc39d1cae4fcd535ce325785c168da30`

## [V1.46.66](../../tree/v1.46.66)

### Source changes

- Compared with V1.46.65: 304 added/replacement and 297 removed/replaced source lines.

### Version identifiers

- Release tag: `v1.46.66`
- Source SHA-256: `ecbe8d16b9d4b4e004eefa28cc4cd63ef4b07e0304cb2bd4437bc6b2e6ab7053`

## [V1.46.65](../../tree/v1.46.65)

### Source changes

- Compared with V1.46.64.1: 463 added/replacement and 463 removed/replaced source lines.
- Changed function declarations: `createTownPath`.

### Version identifiers

- Release tag: `v1.46.65`
- Source SHA-256: `0d993d2a9e25fd14c8eb04aba588dbc9b5f3fabc503fe1538d377947aabe8369`

## [V1.46.64.1](../../tree/v1.46.64.1)

### Source changes

- Compared with V1.46.64: 208 added/replacement and 208 removed/replaced source lines.

### Version identifiers

- Release tag: `v1.46.64.1`
- Source SHA-256: `62032d10f395afb14fb26bb8567af65a4f790d71abd986ffa0a390fcc312a7b8`

## [V1.46.64](../../tree/v1.46.64)

### Source changes

- Compared with V1.46.63: 180 added/replacement and 180 removed/replaced source lines.
- Changed function declarations: `P`.

### Version identifiers

- Release tag: `v1.46.64`
- Source SHA-256: `b9ef5106bdd67f63a110d9ebc7bd44a8003d3fc1ae95ca743b94643af610bb1b`

## [V1.46.63](../../tree/v1.46.63)

### Source changes

- Compared with V1.46.62: 255 added/replacement and 255 removed/replaced source lines.

### Version identifiers

- Release tag: `v1.46.63`
- Source SHA-256: `1178c21237d025e634a4819cb4c7c7ebc886e6a605e0482de8d4eb5ea8c67a32`

## [V1.46.62](../../tree/v1.46.62)

### Source changes

- Compared with V1.46.61: 235 added/replacement and 235 removed/replaced source lines.

### Version identifiers

- Release tag: `v1.46.62`
- Source SHA-256: `9177ac43f9dd5862950c92d9013afdcefe26c5439aeffdf5d91811242f87dd1b`

## [V1.46.61](../../tree/v1.46.61)

### Source changes

- Compared with V1.46.60: 286 added/replacement and 146 removed/replaced source lines.

### Version identifiers

- Release tag: `v1.46.61`
- Source SHA-256: `9c90161d954a2886f7874d938728d2bfd4ab8d5268b8f32d9231d41c914f138d`

## [V1.46.60](../../tree/v1.46.60)

### Source changes

- Compared with V1.46.59: 499 added/replacement and 181 removed/replaced source lines.
- Changed function declarations: `createTownPath`.

### Version identifiers

- Release tag: `v1.46.60`
- Source SHA-256: `6d00040ecc9cd068b3ba822bdac99e0a647ecefb613c8855a9e3f476743658b1`

## [V1.46.59](../../tree/v1.46.59)

### Source changes

- Compared with V1.46.58: 516 added/replacement and 228 removed/replaced source lines.
- Changed function declarations: `P`.

### Version identifiers

- Release tag: `v1.46.59`
- Source SHA-256: `6187cdea04569d5941235f499e6cc8ff944bc533ce3c4aae2b462a6e40f6b7ad`

## [V1.46.58](../../tree/v1.46.58)

### Source changes

- Compared with V1.46.57: 466 added/replacement and 211 removed/replaced source lines.

### Version identifiers

- Release tag: `v1.46.58`
- Source SHA-256: `163157dec39cbb26630b8780cf23c0fe97c1cea21d982307de1a45ab7e7a03c7`

## [V1.46.57](../../tree/v1.46.57)

### Source changes

- Compared with V1.46.56: 122 added/replacement and 94 removed/replaced source lines.

### Version identifiers

- Release tag: `v1.46.57`
- Source SHA-256: `5982d0dd98d5e8493dbca15747ca0505fda5fab75141703f61c28139ffeb8327`

## [V1.46.56](../../tree/v1.46.56)

### Source changes

- Compared with V1.46.55: 151 added/replacement and 116 removed/replaced source lines.
- Added functions: `createAngelArms`, `createAngelClothing`, `createAngelHead`, `createAngelWings`, `createJosephClothing`, `createJosephStaff`, `createMaryClothing`, `createShepherdClothing`.
- Changed function declarations: `createAngel`, `createJoseph`, `createMary`, `createShepherd`.

### Version identifiers

- Release tag: `v1.46.56`
- Source SHA-256: `a25486323e2fda96f1d20d2a096c2e85b3ec9a83f35b86ba83edc2860f2a6932`

## [V1.46.55](../../tree/v1.46.55)

### Source changes

- Compared with V1.46.54: 560 added/replacement and 542 removed/replaced source lines.
- Added functions: `createDonkeyHead`, `createInfantFigure`, `createJosephHead`, `createMaryHead`, `createOxHead`, `createShepherdHead`.
- Changed function declarations: `buildHumanFigure`, `createShepherd`.

### Version identifiers

- Release tag: `v1.46.55`
- Source SHA-256: `69dd9d1c393ceaa51c628d20db013f1408575d9cd2084981233d2907440bc538`

## [V1.46.54](../../tree/v1.46.54)

### Source changes

- Compared with V1.46.53: 49 added/replacement and 43 removed/replaced source lines.
- Changed function declarations: `updateActorLighting`, `updateCamelGait`, `updateWalkingGait`.

### Version identifiers

- Release tag: `v1.46.54`
- Source SHA-256: `7d21fa9a41e4d38ca0cd68aba9fd985043fe8625f78e874993c3ce6635ffd5f4`

## [V1.46.53](../../tree/v1.46.53)

### Source changes

- Compared with V1.46.52: 71 added/replacement and 52 removed/replaced source lines.
- Added functions: `createMasonryTexture`.
- Removed functions: `masonry`.
- Changed function declarations: `createBitmapSource`, `createJar`, `createOx`, `drawFleece`, `drawSheepLeg`, `drawTimberLine`, `setCachedWindTransform`, `updateCamelGait`.

### Version identifiers

- Release tag: `v1.46.53`
- Source SHA-256: `be52ac5a0471f080637f5fbea7a1c2af02898ea425e3ca4d85bd41a8dfa28cec`

## [V1.46.52](../../tree/v1.46.52)

### Source changes

- Compared with V1.46.51: 1 added/replacement and 1 removed/replaced source lines.

### Version identifiers

- Release tag: `v1.46.52`
- Source SHA-256: `eea63aaa4e4c0a6cb780116994ba8ee5939632b5c18937f435df5a7d62e82017`

## [V1.46.51](../../tree/v1.46.51)

### Source changes

- Compared with V1.46.50: 47 added/replacement and 35 removed/replaced source lines.
- Added functions: `clamp`, `degreesToRadians`, `radiansToDegrees`.
- Changed function declarations: `getRoadY`.

### Version identifiers

- Release tag: `v1.46.51`
- Source SHA-256: `3a89b5caf5fe74440d3c106212b18965568263ce91f29c23c6c71c85ec8bc740`

## [V1.46.50](../../tree/v1.46.50)

### Source changes

- Compared with V1.46.49: 179 added/replacement and 171 removed/replaced source lines.
- Removed functions: `advanceHerdMovement`, `updateFrameActorLighting`, `updateFrameActorPoses`, `updateFrameAtmosphere`, `updateFrameCaravanPoses`, `updateFrameMeteors`, `updateFrameStarLighting`, `updateFrameStatus`, `updateFrameWindAndInteraction`, `updateWalkingRouteLayers`.

### Version identifiers

- Release tag: `v1.46.50`
- Source SHA-256: `c5f8293a1befb9fbc39e27c65546c8762add731bfb542d09c91aee09951c26a9`

## [V1.46.49](../../tree/v1.46.49)

### Source changes

- Compared with V1.46.48: 180 added/replacement and 133 removed/replaced source lines.
- Added functions: `advanceHerdMovement`, `updateFrameActorLighting`, `updateFrameActorPoses`, `updateFrameAtmosphere`, `updateFrameCaravanPoses`, `updateFrameMeteors`, `updateFrameStarLighting`, `updateFrameStatus`, `updateFrameWindAndInteraction`, `updateWalkingRouteLayers`.
- Changed function declarations: `animationFrame`.

### Version identifiers

- Release tag: `v1.46.49`
- Source SHA-256: `558564e1275378f9c02a7cd109d8bee234d7bd4f6eeeaf9d0febbe27860c6a4b`

## [V1.46.48](../../tree/v1.46.48)

### Source changes

- Compared with V1.46.47: 225 added/replacement and 260 removed/replaced source lines.
- Added functions: `createActorContext`.
- Changed function declarations: `buildAnimalFigure`, `buildHumanFigure`, `createArticulatedLeg`, `createBodyPartGroup`, `createJoseph`, `createMary`, `createShepherd`, `transformBodyPart`, `updateWalkingGait`.

### Version identifiers

- Release tag: `v1.46.48`
- Source SHA-256: `cd10f8ea645e52baf7460201a999abf04e12288e31f7b10225cd4d79a2bf3a46`

## [V1.46.47](../../tree/v1.46.47)

### Source changes

- Compared with V1.46.46: 416 added/replacement and 394 removed/replaced source lines.

### Version identifiers

- Release tag: `v1.46.47`
- Source SHA-256: `a54af500e3bde8e49344bcbf62a7039cab3ba4d5855ecf49cce0b32050c0914b`

## [V1.46.46](../../tree/v1.46.46)

### Source changes

- Compared with V1.46.45: 44 added/replacement and 44 removed/replaced source lines.
- Changed function declarations: `fur`.

### Version identifiers

- Release tag: `v1.46.46`
- Source SHA-256: `d842eff752b78fe88dc1fc4bce85791b44f0fe3c86cffeeebe7eae727abe4675`

## [V1.46.45](../../tree/v1.46.45)

### Source changes

- Compared with V1.46.44: 1189 added/replacement and 568 removed/replaced source lines.

### Version identifiers

- Release tag: `v1.46.45`
- Source SHA-256: `a1f7a8d4828abb6db363ee8c51f0aca4bcb9a17135ebd69c0e91ced135e80c05`

## [V1.46.44](../../tree/v1.46.44)

### Source changes

- Compared with V1.46.43: 2257 added/replacement and 337 removed/replaced source lines.
- Changed function declarations: `P`, `createArticulatedLeg`, `createBodyPartGroup`, `createCityPath`, `createLamp`, `createSvgCircle`, `createSvgEllipse`, `createSvgPath`, `createTownPath`, `drawFloorPath`, `drawTimberLine`, `faceLine`, `getHerdPoolKey`, `isHerdInteractionVisible`, `isWithinVisibleBounds`, `nextCityRandom`, `nextFloorRandom`, `nextPropRandom`, `nextRandom`, `nextTimberRandom`, `rock`, `smoothShadow`, `startDustDevil`, `startWindGust`, `stopInteraction`, `updateBabyPose`.

### Version identifiers

- Release tag: `v1.46.44`
- Source SHA-256: `a6c8c37e5aa0eaed782e4d4abeb08b36462b1c08eecde8b94cf1ee7aa3679729`

## [V1.46.43](../../tree/v1.46.43)

### Source changes

- Compared with V1.46.42: 44 added/replacement and 44 removed/replaced source lines.
- Changed function declarations: `createArticulatedLeg`.

### Version identifiers

- Release tag: `v1.46.43`
- Source SHA-256: `d9728cb6fd03b3d6ebd2a980745790da4c1c966de7f010662d9969d029b89fad`

## [V1.46.42](../../tree/v1.46.42)

### Source changes

- Compared with V1.46.41: 142 added/replacement and 142 removed/replaced source lines.
- Added functions: `buildAnimalFigure`, `buildHumanFigure`, `createArticulatedLeg`, `createCityHouse`, `createCityPath`, `createTownPath`, `nextRandom`, `updateWalkingGait`.
- Removed functions: `animal`, `cityP`, `gait`, `house`, `human`, `leg`, `rnd`, `townPath`.
- Changed function declarations: `createActor`, `createAngel`, `renderActor`, `updateInteractionPose`, `updateShepherdPose`.

### Version identifiers

- Release tag: `v1.46.42`
- Source SHA-256: `86b8c67098c64b53a1bb7e528b1369e147301b521686bb4fb538cf69edc2d1b2`

## [V1.46.41](../../tree/v1.46.41)

### Source changes

- Compared with V1.46.40: 3411 added/replacement and 2960 removed/replaced source lines.
- Changed function declarations: `P`, `advanceRandomSeed`, `animal`, `animationFrame`, `cityP`, `cityWindow`, `clearBitmapCache`, `createActor`, `createAngel`, `createBitmapSource`, `createBodyPartGroup`, `createDonkey`, `createFigureGradient`, `createGrazingSheep`, `createJar`, `createJoseph`, `createLamp`, `createMary`, `createOx`, `createRestingLamb`, `createShepherd`, `createShepherdGroup`, `createStyledPathDrawer`, `createSvgCircle`, `createSvgElement`, `createSvgEllipse`, `createSvgPath`, `createWalkingSheep`, `drawFleece`, `drawFloorPath`, `drawSheepLeg`, `drawTimber`, `drawTimberLine`, `faceLine`, `flushPoseTransforms`, `fur`, `gait`, `getHerdPoolKey`, `getInteractionEnvelope`, `getLampInfluence`, `getLightFlicker`, `getRoadY`, `getWindMetadata`, `getWindStrengthAtPosition`, `grad`, `groupDeveloperControls`, `hasHerdExited`, `house`, `human`, `isHerdInteractionVisible`, `isUpdateDue`, `isWithinVisibleBounds`, `leg`, `masonry`, `nextCityRandom`, `nextFloorRandom`, `nextPropRandom`, `nextTimberRandom`, `onHerdReplaced`, `randomSeedToUnitInterval`, `recordPerformanceSample`, `refs`, `renderActor`, `resetPerformanceMetrics`, `rnd`, `rock`, `setCachedShadowAttributes`, `setCachedSvgAttribute`, `setCachedWindTransform`, `setDisplayIfChanged`, `setInputValueIfChanged`, `smoothShadow`, `startDustDevil`, `startInteraction`, `startWindGust`, `stopInteraction`, `townPath`, `transformBodyPart`, `tree`, `triggerTestMeteor`, `tuft`, `updateActorLighting`, `updateAmbientEffects`, `updateAngelsAndDust`, `updateBabyPose`, `updateBitmapCache`, `updateCamelGait`, `updateCaravanPose`, `updateInteractionPose`, `updateInteractions`, `updateLanternGroundGlow`, `updateMeteors`, `updateSheepHerd`, `updateShepherdPose`, `updateSimulationClock`, `updateSky`, `updateWind`.

### Version identifiers

- Release tag: `v1.46.41`
- Source SHA-256: `608d64554aa184bb76d886efe4a364bfec9b12d70348ef3442c3b60e62e8f2e7`

## [V1.46.40](../../tree/v1.46.40)

### Source changes

- Compared with V1.46.39: 36 added/replacement and 36 removed/replaced source lines.
- Changed function declarations: `faceLine`, `getInteractionEnvelope`, `hasHerdExited`, `isUpdateDue`, `isWithinVisibleBounds`, `setCachedSvgAttribute`, `setDisplayIfChanged`, `setInputValueIfChanged`, `startInteraction`, `updateInteractions`, `updateSheepHerd`, `updateWind`.

### Version identifiers

- Release tag: `v1.46.40`
- Source SHA-256: `339db370ec33cbbd9899067cacd3fd1b8d056501d490c9b73fe461c8b108d0fd`

## [V1.46.39](../../tree/v1.46.39)

### Source changes

- Compared with V1.46.38: 131 added/replacement and 131 removed/replaced source lines.
- Changed function declarations: `animationFrame`, `getLightFlicker`, `isHerdInteractionVisible`, `resetPerformanceMetrics`, `startDustDevil`, `startWindGust`, `stopInteraction`, `updateInteractions`, `updateMeteors`, `updateSimulationClock`.

### Version identifiers

- Release tag: `v1.46.39`
- Source SHA-256: `9c22ea20c9c978f9ce156d2734c2ea063a66ff1d1b715d4f98042411c6327cca`

## [V1.46.38](../../tree/v1.46.38)

### Source changes

- Compared with V1.46.37: 34 added/replacement and 37 removed/replaced source lines.

### Version identifiers

- Release tag: `v1.46.38`
- Source SHA-256: `91a0f627afa3f54bcafcd2fd878a694178e24a952160e91f7c522fca58e8a491`

## [V1.46.37](../../tree/v1.46.37)

### Source changes

- Compared with V1.46.36: 135 added/replacement and 115 removed/replaced source lines.
- Added functions: `countFrame`, `countPause`, `onHerdReplaced`, `suspendSampling`.
- Changed function declarations: `animationFrame`, `getInteractionEnvelope`, `isHerdInteractionVisible`, `recordPerformanceSample`, `resetPerformanceMetrics`, `startInteraction`, `stopInteraction`, `updateInteractionPose`, `updateInteractions`, `updateSheepHerd`, `updateSimulationClock`.

### Version identifiers

- Release tag: `v1.46.37`
- Source SHA-256: `cad26698adac193162cd70cbba209955bedd0477f8a1b801c7c05f8da8653d1d`

## [V1.46.36](../../tree/v1.46.36)

### Source changes

- Compared with V1.46.35: 411 added/replacement and 485 removed/replaced source lines.
- Removed functions: `createForegroundAnimal`.
- Changed function declarations: `animal`, `cityWindow`, `createActor`, `createBodyPartGroup`, `createLamp`, `createSvgElement`, `gait`, `leg`, `masonry`, `renderActor`, `transformBodyPart`, `updateAmbientEffects`, `updateBabyPose`, `updateInteractionPose`, `updateSheepHerd`.

### Version identifiers

- Release tag: `v1.46.36`
- Source SHA-256: `d5139ec3850d82aad16a5e3899814bf2153f3b20f2d8216d596b7e1260a2a102`

## [V1.46.35](../../tree/v1.46.35)

### Source changes

- Compared with V1.46.34: 101 added/replacement and 54 removed/replaced source lines.
- Changed function declarations: `isUpdateDue`, `isWithinVisibleBounds`, `startDustDevil`, `startWindGust`, `stopInteraction`, `updateSheepHerd`, `updateSimulationClock`.

### Version identifiers

- Release tag: `v1.46.35`
- Source SHA-256: `c72478861e2d46176248e8733d202d14faaff65141014152d1fbb734b9e870fa`

## [V1.46.34](../../tree/v1.46.34)

### Source changes

- Compared with V1.46.33: 312 added/replacement and 312 removed/replaced source lines.
- Changed function declarations: `getWindStrengthAtPosition`, `stopInteraction`, `updateAmbientEffects`, `updateInteractions`, `updateLanternGroundGlow`.

### Version identifiers

- Release tag: `v1.46.34`
- Source SHA-256: `c5b7302338a4541436af57067451e32f09ed9c964ceef67584455e74fedf7515`

## [V1.46.33](../../tree/v1.46.33)

### Source changes

- Compared with V1.46.32: 525 added/replacement and 6 removed/replaced source lines.

### Version identifiers

- Release tag: `v1.46.33`
- Source SHA-256: `c703fde8553f2859a7c46d5a73b64b2c28d279d14970c4ee320c43581fc7c47d`

## [V1.46.32](../../tree/v1.46.32)

### Source changes

- Compared with V1.46.31: 641 added/replacement and 641 removed/replaced source lines.
- Added functions: `createBodyPartGroup`, `createSvgCircle`, `createSvgElement`, `createSvgEllipse`, `createSvgPath`, `groupDeveloperControls`, `transformBodyPart`.
- Removed functions: `circle`, `el`, `ellipse`, `g`, `groupControls4361`, `move`, `path`.
- Changed function declarations: `P`, `cityP`, `createActor`, `createLamp`, `drawFloorPath`, `drawTimberLine`, `faceLine`, `fur`, `getInteractionEnvelope`, `getLightFlicker`, `grad`, `leg`, `masonry`, `resetPerformanceMetrics`, `rock`, `startDustDevil`, `stopInteraction`, `townPath`, `tuft`, `updateInteractions`, `updateLanternGroundGlow`, `updateSheepHerd`, `updateSimulationClock`.

### Version identifiers

- Release tag: `v1.46.32`
- Source SHA-256: `88587718e37d46ae522fe8cff6198bb44da141a61633ae18e4629a31f9f2ed0a`

## [V1.46.31](../../tree/v1.46.31)

### Source changes

- Compared with V1.46.30: 152 added/replacement and 131 removed/replaced source lines.
- Added functions: `initializeChristmasWindow`.
- Changed function declarations: `clearBitmapCache`, `createBitmapSource`, `getWindMetadata`, `refs`, `setCachedSvgAttribute`, `setCachedWindTransform`, `updateBitmapCache`.

### Version identifiers

- Release tag: `v1.46.31`
- Source SHA-256: `256575fa01ed9009e85f72a017980d2de62c2649a2becb1c74aea962d9a7f67d`

## [V1.46.30](../../tree/v1.46.30)

### Source changes

- Compared with V1.46.29: 53 added/replacement and 36 removed/replaced source lines.
- Added functions: `advanceRandomSeed`, `createFigureGradient`, `createStyledPathDrawer`, `randomSeedToUnitInterval`.
- Changed function declarations: `nextCityRandom`, `nextFloorRandom`, `nextPropRandom`, `nextTimberRandom`, `rnd`.

### Version identifiers

- Release tag: `v1.46.30`
- Source SHA-256: `46a5a114c46f41a7fc9ad459833c6b6c056fd48c58f73ee7b22209390838b547`

## [V1.46.29](../../tree/v1.46.29)

### Source changes

- Compared with V1.46.28: 462 added/replacement and 462 removed/replaced source lines.
- Added functions: `animationFrame`, `clearBitmapCache`, `createActor`, `createAngel`, `createBitmapSource`, `createDonkey`, `createForegroundAnimal`, `createGrazingSheep`, `createJar`, `createJoseph`, `createLamp`, `createMary`, `createOx`, `createRestingLamb`, `createShepherd`, `createShepherdGroup`, `createWalkingSheep`, `drawFleece`, `drawFloorPath`, `drawSheepLeg`, `drawTimber`, `drawTimberLine`, `flushPoseTransforms`, `getHerdPoolKey`, `getInteractionEnvelope`, `getLampInfluence`, `getLightFlicker`, `getRoadY`, `getWindMetadata`, `getWindStrengthAtPosition`, `hasHerdExited`, `isHerdInteractionVisible`, `isUpdateDue`, `isWithinVisibleBounds`, `nextCityRandom`, `nextFloorRandom`, `nextPropRandom`, `nextTimberRandom`, `recordPerformanceSample`, `renderActor`, `resetPerformanceMetrics`, `setCachedShadowAttributes`, `setCachedSvgAttribute`, `setCachedWindTransform`, `setDisplayIfChanged`, `setInputValueIfChanged`, `smoothShadow`, `startDustDevil`, `startInteraction`, `startWindGust`, `stopInteraction`, `triggerTestMeteor`, `updateActorLighting`, `updateAmbientEffects`, `updateAngelsAndDust`, `updateBabyPose`, `updateBitmapCache`, `updateCamelGait`, `updateCaravanPose`, `updateInteractionPose`, `updateInteractions`, `updateLanternGroundGlow`, `updateMeteors`, `updateSheepHerd`, `updateShepherdPose`, `updateSimulationClock`, `updateSky`, `updateWind`.
- Removed functions: `addLamp17`, `attr436`, `babyPose433`, `cacheClear4625`, `cacheSource4625`, `cacheUpdate3714`, `camelGait36`, `caravanPose421`, `clock3715`, `display4626`, `donkey138`, `drawSheepLeg142`, `due3712`, `effects17`, `envelope129`, `fleece14618`, `flushPose377`, `frontAnimal111`, `grazer135`, `herd114`, `herdExited3713`, `herdKey4627`, `jar34`, `jose145`, `lampInfluence128`, `lanternGround128`, `lightFlicker3713`, `lighting128`, `line130`, `makeAngel113`, `mary144`, `meteorTest4367`, `ox139`, `p34`, `perfRecord343`, `perfReset343`, `pose129`, `rand130`, `restingLamb126`, `rnd132`, `rnd34`, `rnd397`, `roadY1401`, `shadowAttrs3713`, `shepherd146`, `shepherdPose146`, `smoothShadow128`, `start129`, `startDust133`, `startWind133`, `stop129`, `tick129`, `timber130`, `update113`, `updateMeteors37121`, `updateSky120`, `updateWind133`, `value4626`, `visible129`, `visible3711`, `wActor`, `wDraw`, `wFrame`, `wNew`, `walkingSheep140`, `windAt133`, `windMetaGet377`, `windTransform377`.
- Changed function declarations: `masonry`.

### Version identifiers

- Release tag: `v1.46.29`
- Source SHA-256: `59dc944a2a7e78775d478d00254e5ee54745cc01afe7d298a02b3145dab0739f`

## [V1.46.28](../../tree/v1.46.28)

### Source changes

- Compared with V1.46.27: 2937 added/replacement and 1000 removed/replaced source lines.
- Changed function declarations: `P`, `addLamp17`, `animal`, `attr436`, `babyPose433`, `cacheClear4625`, `cacheSource4625`, `cacheUpdate3714`, `camelGait36`, `caravanPose421`, `circle`, `cityP`, `cityWindow`, `clock3715`, `display4626`, `donkey138`, `drawSheepLeg142`, `due3712`, `effects17`, `el`, `ellipse`, `envelope129`, `faceLine`, `fleece14618`, `flushPose377`, `frontAnimal111`, `fur`, `g`, `gait`, `grad`, `grazer135`, `groupControls4361`, `herd114`, `herdExited3713`, `herdKey4627`, `house`, `human`, `jar34`, `jose145`, `lampInfluence128`, `lanternGround128`, `leg`, `lightFlicker3713`, `lighting128`, `line130`, `makeAngel113`, `mary144`, `masonry`, `meteorTest4367`, `move`, `ox139`, `p34`, `path`, `perfRecord343`, `perfReset343`, `pose129`, `rand130`, `refs`, `restingLamb126`, `rnd`, `rnd132`, `rnd34`, `rnd397`, `roadY1401`, `rock`, `shadowAttrs3713`, `shepherd146`, `shepherdPose146`, `smoothShadow128`, `start129`, `startDust133`, `startWind133`, `stop129`, `tick129`, `timber130`, `townPath`, `tree`, `tuft`, `update113`, `updateMeteors37121`, `updateSky120`, `updateWind133`, `value4626`, `visible129`, `visible3711`, `wActor`, `wDraw`, `wFrame`, `wNew`, `walkingSheep140`, `windAt133`, `windMetaGet377`, `windTransform377`.

### Version identifiers

- Release tag: `v1.46.28`
- Source SHA-256: `adfdf08603d89bac700fe7d67cbebb93c7aecccffbe1bbc3c350e11e7ae87059`

## [V1.46.27](../../tree/v1.46.27)

### Source changes

- Compared with V1.46.26: 12 added/replacement and 8 removed/replaced source lines.
- Added functions: `herdKey4627`.
- Changed function declarations: `attr436`, `circle`, `display4626`, `el`, `ellipse`, `flushPose377`, `g`, `leg`, `move`, `path`, `perfRecord343`, `perfReset343`, `value4626`, `wNew`.

### Version identifiers

- Release tag: `v1.46.27`
- Source SHA-256: `e2bf64cad0b584c800a389133340876210eae5c86ebf5f203b09d4535930157b`

## [V1.46.26](../../tree/v1.46.26)

### Source changes

- Compared with V1.46.25: 12 added/replacement and 11 removed/replaced source lines.
- Added functions: `display4626`, `value4626`.
- Changed function declarations: `attr436`, `circle`, `effects17`, `el`, `ellipse`, `flushPose377`, `g`, `leg`, `lighting128`, `move`, `path`, `perfRecord343`, `update113`, `wFrame`.

### Version identifiers

- Release tag: `v1.46.26`
- Source SHA-256: `a9bf960b65082bae4362881ae120254c515d095d48b88b2ee6423db5b5a78a51`

## [V1.46.25](../../tree/v1.46.25)

### Source changes

- Compared with V1.46.24: 27 added/replacement and 6 removed/replaced source lines.
- Added functions: `cacheClear4625`, `cacheSource4625`, `refs`.
- Changed function declarations: `attr436`, `cacheUpdate3714`, `circle`, `el`, `ellipse`, `flushPose377`, `g`, `leg`, `move`, `path`.

### Version identifiers

- Release tag: `v1.46.25`
- Source SHA-256: `d7ce216d003a97bf497c12659a29f6b9b87b7ba93a3df8a9da9c6451fe3733a0`

## [V1.46.24](../../tree/v1.46.24)

### Source changes

- Compared with V1.46.23: 9 added/replacement and 8 removed/replaced source lines.
- Changed function declarations: `attr436`, `circle`, `cityWindow`, `effects17`, `el`, `ellipse`, `flushPose377`, `g`, `lanternGround128`, `leg`, `move`, `path`.

### Version identifiers

- Release tag: `v1.46.24`
- Source SHA-256: `17b8152108bcdc7fc54f5f8c5f263be140b3b8b051193a7429463dbea494d1c7`

## [V1.46.23](../../tree/v1.46.23)

### Source changes

- Compared with V1.46.22: 24 added/replacement and 14 removed/replaced source lines.
- Changed function declarations: `attr436`, `circle`, `el`, `ellipse`, `flushPose377`, `g`, `leg`, `move`, `path`, `tree`, `tuft`.

### Version identifiers

- Release tag: `v1.46.23`
- Source SHA-256: `50461b035e52c4904ff0f8ab8881bd21b4c3bf3a6da31c689fc7a2081a92b84e`

## [V1.46.22](../../tree/v1.46.22)

### Source changes

- Compared with V1.46.21: 20 added/replacement and 15 removed/replaced source lines.
- Changed function declarations: `attr436`, `circle`, `el`, `ellipse`, `flushPose377`, `g`, `leg`, `move`, `path`.

### Version identifiers

- Release tag: `v1.46.22`
- Source SHA-256: `ecdd758ccac25c859f7f53ee95b7da26124f154037b3c14c1a4bed234b28a2e8`

## [V1.46.21](../../tree/v1.46.21)

### Source changes

- Compared with V1.46.20: 42 added/replacement and 21 removed/replaced source lines.
- Changed function declarations: `attr436`, `circle`, `el`, `ellipse`, `flushPose377`, `g`, `leg`, `move`, `path`.

### Version identifiers

- Release tag: `v1.46.21`
- Source SHA-256: `f6e6227e9da794231167bce5e56d1c3d66cc6d4438331e445bcc63146ab26493`

## [V1.46.20](../../tree/v1.46.20)

### Source changes

- Compared with V1.46.19: 21 added/replacement and 42 removed/replaced source lines.
- Changed function declarations: `attr436`, `circle`, `el`, `ellipse`, `flushPose377`, `g`, `leg`, `move`, `path`.

### Version identifiers

- Release tag: `v1.46.20`
- Source SHA-256: `9fbe128ab2a22ab257e13448d7c43d669713d9640a5da4801793269a67c9f0f5`

## [V1.46.19](../../tree/v1.46.19)

### Source changes

- Compared with V1.46.18: 15 added/replacement and 15 removed/replaced source lines.
- Changed function declarations: `attr436`, `circle`, `el`, `ellipse`, `flushPose377`, `g`, `leg`, `move`, `path`.

### Version identifiers

- Release tag: `v1.46.19`
- Source SHA-256: `2048b05276fb50fc34af9491c2aa052928c9ac5149339cb022c54f2e891a192b`

## [V1.46.18](../../tree/v1.46.18)

### Source changes

- Compared with V1.46.17: 23 added/replacement and 15 removed/replaced source lines.
- Added functions: `fleece14618`.
- Changed function declarations: `attr436`, `circle`, `el`, `ellipse`, `flushPose377`, `g`, `leg`, `move`, `path`.

### Version identifiers

- Release tag: `v1.46.18`
- Source SHA-256: `881512f308802a4c14d8ccfc63ce9ec9e6f98e069507980764f45a66cc2c2010`

## [V1.46.17](../../tree/v1.46.17)

### Source changes

- Compared with V1.46.16: 5 added/replacement and 4 removed/replaced source lines.
- Changed function declarations: `attr436`, `circle`, `el`, `ellipse`, `flushPose377`, `g`, `leg`, `move`, `path`.

### Version identifiers

- Release tag: `v1.46.17`
- Source SHA-256: `fbfb10e93f4cd86a693f30611ef877edaddf7adc8c21872ad526dcdfd19d77fb`

## [V1.46.16](../../tree/v1.46.16)

### Source changes

- Compared with V1.46.15: 7 added/replacement and 4 removed/replaced source lines.
- Changed function declarations: `attr436`, `circle`, `el`, `ellipse`, `flushPose377`, `g`, `leg`, `move`, `path`.

### Version identifiers

- Release tag: `v1.46.16`
- Source SHA-256: `ce66a535de7a6404a850cee0a826574dce2a8aed25b81116749bc3f9defe97ea`

## [V1.46.15](../../tree/v1.46.15)

### Source changes

- Compared with V1.46.14: 6 added/replacement and 6 removed/replaced source lines.
- Changed function declarations: `attr436`, `circle`, `el`, `ellipse`, `flushPose377`, `g`, `leg`, `move`, `path`, `wDraw`, `wFrame`.

### Version identifiers

- Release tag: `v1.46.15`
- Source SHA-256: `cbdd2b45b6908fb93850091100f88b0673bad7170125976ba0be100023b23c0b`

## [V1.46.14](../../tree/v1.46.14)

### Source changes

- Compared with V1.46.13: 7 added/replacement and 7 removed/replaced source lines.
- Removed functions: `update34`.
- Changed function declarations: `updateWind133`, `wFrame`, `windMetaGet377`, `windTransform377`.

### Version identifiers

- Release tag: `v1.46.14`
- Source SHA-256: `bae88dca2a74f985ef872efb36913dd2d56419ae521f586d9afa7283020afdb7`

## [V1.46.13](../../tree/v1.46.13)

### Source changes

- Compared with V1.46.12: 24 added/replacement and 26 removed/replaced source lines.

### Version identifiers

- Release tag: `v1.46.13`
- Source SHA-256: `882ee9477dac3866378151cced37d33bc5dbad293fd08cae843367aea98da95d`

## [V1.46.12](../../tree/v1.46.12)

### Source changes

- Compared with V1.46.11: 32 added/replacement and 4 removed/replaced source lines.
- Changed function declarations: `attr436`, `circle`, `el`, `ellipse`, `flushPose377`, `g`, `leg`, `move`, `path`.

### Version identifiers

- Release tag: `v1.46.12`
- Source SHA-256: `3ca8982219336b87ba0110be27de6fef3a5ed5b6f11be4e6bae68e080d9054c5`

## [V1.46.11](../../tree/v1.46.11)

### Source changes

- Compared with V1.46.10: 11 added/replacement and 3 removed/replaced source lines.
- Changed function declarations: `attr436`, `circle`, `el`, `ellipse`, `flushPose377`, `g`, `leg`, `move`, `path`.

### Version identifiers

- Release tag: `v1.46.11`
- Source SHA-256: `59b8f8da00ca9dd7ec97eb61f18d871b190ffa4a2d59503d44ae38e244e7bc90`

## [V1.46.10](../../tree/v1.46.10)

### Source changes

- Compared with V1.46.9: 3 added/replacement and 3 removed/replaced source lines.
- Changed function declarations: `attr436`, `circle`, `el`, `ellipse`, `flushPose377`, `g`, `leg`, `move`, `path`, `wFrame`.

### Version identifiers

- Release tag: `v1.46.10`
- Source SHA-256: `ed74862896e2451c69f254ad1b3584d243271a5405d2bf03a9a4cc207a975f41`

## [V1.46.9](../../tree/v1.46.9)

### Source changes

- Compared with V1.46.8: 12 added/replacement and 3 removed/replaced source lines.
- Changed function declarations: `house`.

### Version identifiers

- Release tag: `v1.46.9`
- Source SHA-256: `19c4f2c6606e9135b884be6e621ca8bf4931786c21067569a5231b7b3f05dc66`

## [V1.46.8](../../tree/v1.46.8)

### Source changes

- Compared with V1.46.7: 21 added/replacement and 20 removed/replaced source lines.
- Added functions: `cityP`, `cityWindow`, `masonry`.
- Removed functions: `stone132`.
- Changed function declarations: `house`.

### Version identifiers

- Release tag: `v1.46.8`
- Source SHA-256: `b524f6c3c8654bd75db3191ffc75a18ac25ff975bcd8a16da0777cf3ce985486`

## [V1.46.7](../../tree/v1.46.7)

### Source changes

- Compared with V1.46.6: 4 added/replacement and 4 removed/replaced source lines.

### Version identifiers

- Release tag: `v1.46.7`
- Source SHA-256: `e7e46b9294b949e0cb40f52e866ce05d50655682c723dbe80a367682fdb9eb8d`

## [V1.46.6](../../tree/v1.46.6)

### Source changes

- Compared with V1.46.5: 16 added/replacement and 5 removed/replaced source lines.
- Changed function declarations: `update113`.

### Version identifiers

- Release tag: `v1.46.6`
- Source SHA-256: `c55e9c6f299cd7ebc659b72d59558e07788c51bb2e46e971b23103c53ee4ffb9`

## [V1.46.5](../../tree/v1.46.5)

### Source changes

- Compared with V1.46.4: 16 added/replacement and 13 removed/replaced source lines.
- Changed function declarations: `update113`.

### Version identifiers

- Release tag: `v1.46.5`
- Source SHA-256: `17a7fca5d74686d32abf950b32f72671d5c7f6ca48eb9f4bca389d4016d3d6ef`

## [V1.46.4](../../tree/v1.46.4)

### Source changes

- Compared with V1.46.3: 16 added/replacement and 5 removed/replaced source lines.

### Version identifiers

- Release tag: `v1.46.4`
- Source SHA-256: `691a71fad0a0740094f874f60201c64e6eb0df8d92b93070de48fa0827fcaa53`

## [V1.46.3](../../tree/v1.46.3)

### Source changes

- Compared with V1.46.2: 9 added/replacement and 7 removed/replaced source lines.

### Version identifiers

- Release tag: `v1.46.3`
- Source SHA-256: `cf4679b0c6093e40deda847e7417cccaf469ebc819875105d896a2c6a36a90e4`

## [V1.46.2](../../tree/v1.46.2)

### Source changes

- Compared with V1.46.1: 9 added/replacement and 9 removed/replaced source lines.
- Changed function declarations: `attr436`, `circle`, `el`, `ellipse`, `flushPose377`, `g`, `leg`, `move`, `path`.

### Version identifiers

- Release tag: `v1.46.2`
- Source SHA-256: `5198f4c53801f4409917e04f02ffb7c94a2a5c40067bf33a5cbfd9a58a59e105`

## [V1.46.1](../../tree/v1.46.1)

### Source changes

- Compared with V1.46: 26 added/replacement and 16 removed/replaced source lines.
- Changed function declarations: `attr436`, `circle`, `el`, `ellipse`, `flushPose377`, `g`, `leg`, `move`, `path`, `wNew`.

### Version identifiers

- Release tag: `v1.46.1`
- Source SHA-256: `af562831cf4383175d7210b37c7307961e3488f7048ab7e8522d6a2bd4bd6141`

## [V1.46](../../tree/v1.46)

### Source changes

- Compared with V1.45.3: 34 added/replacement and 5 removed/replaced source lines.
- Added functions: `shepherd146`, `shepherdPose146`.
- Changed function declarations: `attr436`, `circle`, `el`, `ellipse`, `flushPose377`, `g`, `human`, `leg`, `move`, `path`, `wDraw`.

### Version identifiers

- Release tag: `v1.46`
- Source SHA-256: `2e81143751642a6f448d777d40181c4d56441b4ded5f46f5312c84438c954ded`

## [V1.45.3](../../tree/v1.45.3)

### Source changes

- Compared with V1.45.2: 10 added/replacement and 8 removed/replaced source lines.
- Changed function declarations: `attr436`, `circle`, `el`, `ellipse`, `flushPose377`, `g`, `leg`, `move`, `path`.

### Version identifiers

- Release tag: `v1.45.3`
- Source SHA-256: `18ac3dba7f5a47f7f3e8b08a8b068ed6399e2b7d30b802a86966304048030a53`

## [V1.45.2](../../tree/v1.45.2)

### Source changes

- Compared with V1.45.1: 12 added/replacement and 6 removed/replaced source lines.

### Version identifiers

- Release tag: `v1.45.2`
- Source SHA-256: `6561a38aad498539292bde0c9451084e26bff9439f8bcfab4c123870f343ee95`

## [V1.45.1](../../tree/v1.45.1)

### Source changes

- Compared with V1.45: 16 added/replacement and 12 removed/replaced source lines.

### Version identifiers

- Release tag: `v1.45.1`
- Source SHA-256: `39365e83c9ed99758fb2458f61e9e95b5a6b84203629c80178b202ec23d047b6`

## [V1.45](../../tree/v1.45)

### Source changes

- Compared with V1.44.2: 61 added/replacement and 5 removed/replaced source lines.
- Added functions: `jose145`.
- Changed function declarations: `attr436`, `circle`, `el`, `ellipse`, `flushPose377`, `g`, `human`, `leg`, `move`, `path`, `pose129`.

### Version identifiers

- Release tag: `v1.45`
- Source SHA-256: `59aa551a8fb8059c34638c61f3fb5352cdd94d947839de63c0a48629e2ad660c`

## [V1.44.2](../../tree/v1.44.2)

### Source changes

- Compared with V1.44.1: 18 added/replacement and 15 removed/replaced source lines.
- Changed function declarations: `attr436`, `circle`, `el`, `ellipse`, `flushPose377`, `g`, `leg`, `move`, `path`, `pose129`.

### Version identifiers

- Release tag: `v1.44.2`
- Source SHA-256: `979d321c30647607fba1340a2e6fa1cf77832f0ca7c07a5f67d90bedb4e311ae`

## [V1.44.1](../../tree/v1.44.1)

### Source changes

- Compared with V1.44: 34 added/replacement and 24 removed/replaced source lines.
- Changed function declarations: `attr436`, `circle`, `el`, `ellipse`, `flushPose377`, `g`, `leg`, `move`, `path`, `pose129`, `wDraw`.

### Version identifiers

- Release tag: `v1.44.1`
- Source SHA-256: `3d116c3fe403862464be691742f051f2ae14b9450cd1a831b772a1706ee798f1`

## [V1.44](../../tree/v1.44)

### Source changes

- Compared with V1.43.6.8: 32 added/replacement and 7 removed/replaced source lines.
- Added functions: `mary144`.
- Changed function declarations: `attr436`, `circle`, `el`, `ellipse`, `flushPose377`, `g`, `human`, `leg`, `move`, `path`.

### Version identifiers

- Release tag: `v1.44`
- Source SHA-256: `940c5fb25af1ab89e867686b5859530c26d3461546519483b0e98b62e07bd194`

## [V1.43.6.8](../../tree/v1.43.6.8)

### Source changes

- Compared with V1.43.6.7: 15 added/replacement and 17 removed/replaced source lines.
- Changed function declarations: `attr436`, `circle`, `effects17`, `el`, `ellipse`, `flushPose377`, `g`, `leg`, `move`, `path`, `wFrame`.

### Version identifiers

- Release tag: `v1.43.6.8`
- Source SHA-256: `5440550809cb547c6daa025d912c03925c0e6e762362abccb4429c862a98546b`

## [V1.43.6.7](../../tree/v1.43.6.7)

### Source changes

- Compared with V1.43.6.6: 31 added/replacement and 16 removed/replaced source lines.
- Added functions: `meteorTest4367`.
- Changed function declarations: `attr436`, `circle`, `el`, `ellipse`, `flushPose377`, `g`, `leg`, `move`, `path`, `perfRecord343`, `wFrame`.

### Version identifiers

- Release tag: `v1.43.6.7`
- Source SHA-256: `40db49679b1f7e34a0593af4214abac18d861c8d96b9bdf5d8eda68597c4e53a`

## [V1.43.6.6](../../tree/v1.43.6.6)

### Source changes

- Compared with V1.43.6.5: 11 added/replacement and 9 removed/replaced source lines.
- Changed function declarations: `attr436`, `circle`, `el`, `ellipse`, `flushPose377`, `g`, `leg`, `move`, `path`, `updateWind133`, `windMetaGet377`, `windTransform377`.

### Version identifiers

- Release tag: `v1.43.6.6`
- Source SHA-256: `7d15c7ee18e0696a88d3f8f45592c939ca0f507f6668a28af5245454723f0533`

## [V1.43.6.5](../../tree/v1.43.6.5)

### Source changes

- Compared with V1.43.6.4: 13 added/replacement and 5 removed/replaced source lines.
- Changed function declarations: `attr436`, `circle`, `el`, `ellipse`, `flushPose377`, `g`, `leg`, `move`, `path`, `startDust133`, `updateWind133`, `windMetaGet377`, `windTransform377`.

### Version identifiers

- Release tag: `v1.43.6.5`
- Source SHA-256: `a451da7b9e1817006fb96592b4840677947fda639b6491a0fc10368c111fa747`

## [V1.43.6.4](../../tree/v1.43.6.4)

### Source changes

- Compared with V1.43.6.3: 9 added/replacement and 9 removed/replaced source lines.
- Changed function declarations: `attr436`, `circle`, `el`, `ellipse`, `flushPose377`, `g`, `leg`, `move`, `path`, `startDust133`, `updateWind133`, `windMetaGet377`, `windTransform377`.

### Version identifiers

- Release tag: `v1.43.6.4`
- Source SHA-256: `7e49ea4a194682188bf77b266c8df32553c7f1fd570d189ff6797777ae127ec7`

## [V1.43.6.3](../../tree/v1.43.6.3)

### Source changes

- Compared with V1.43.6.2: 8 added/replacement and 9 removed/replaced source lines.
- Changed function declarations: `attr436`, `circle`, `effects17`, `el`, `ellipse`, `flushPose377`, `g`, `leg`, `move`, `path`, `visible129`, `wFrame`.

### Version identifiers

- Release tag: `v1.43.6.3`
- Source SHA-256: `9dc9e805fb936fe3b17e6fde1bee00acce613986ae1b89f831b1a8068c9afa76`

## [V1.43.6.2](../../tree/v1.43.6.2)

### Source changes

- Compared with V1.43.6.1: 5 added/replacement and 6 removed/replaced source lines.
- Changed function declarations: `attr436`, `circle`, `el`, `ellipse`, `flushPose377`, `g`, `leg`, `move`, `path`.

### Version identifiers

- Release tag: `v1.43.6.2`
- Source SHA-256: `d824920e7ae25032705915ca3b11fc95cb89e63e5679627639f24e249d5e4bc8`

## [V1.43.6.1](../../tree/v1.43.6.1)

### Source changes

- Compared with V1.43.6: 24 added/replacement and 2 removed/replaced source lines.
- Added functions: `groupControls4361`.
- Changed function declarations: `attr436`, `circle`, `el`, `ellipse`, `flushPose377`, `g`, `leg`, `move`, `path`.

### Version identifiers

- Release tag: `v1.43.6.1`
- Source SHA-256: `dc27aed43dd5d7900296563fb1c035e091a31f30b256013774a282d63b147af7`

## [V1.43.6](../../tree/v1.43.6)

### Source changes

- Compared with V1.43.5: 7 added/replacement and 7 removed/replaced source lines.
- Added functions: `attr436`.
- Changed function declarations: `circle`, `el`, `ellipse`, `flushPose377`, `g`, `lanternGround128`, `leg`, `move`, `path`, `perfRecord343`, `wFrame`.

### Version identifiers

- Release tag: `v1.43.6`
- Source SHA-256: `795579b2d8de04e0b7de6d1395d69ec29ad1ebb9ab88a56f67e7d95c7d76eced`

## [V1.43.5](../../tree/v1.43.5)

### Source changes

- Compared with V1.43.4: 4 added/replacement and 4 removed/replaced source lines.

### Version identifiers

- Release tag: `v1.43.5`
- Source SHA-256: `4d77c1df82fb68bd59c92af19145e7122ef4f6426ee72ac91a13e473538b0e79`

## [V1.43.4](../../tree/v1.43.4)

### Source changes

- Compared with V1.43.3: 6 added/replacement and 6 removed/replaced source lines.
- Changed function declarations: `pose129`.

### Version identifiers

- Release tag: `v1.43.4`
- Source SHA-256: `58afc43d0b3dfb900285e73560bf18b3cf003dbfa28b25d3ca65793d8d1920a0`

## [V1.43.3](../../tree/v1.43.3)

### Source changes

- Compared with V1.43.2: 8 added/replacement and 6 removed/replaced source lines.
- Added functions: `babyPose433`.
- Changed function declarations: `pose129`.

### Version identifiers

- Release tag: `v1.43.3`
- Source SHA-256: `5d81b939dd3620fd805d03273772d7eaa82e083581ca9094735aca7b35b750e5`

## [V1.43.2](../../tree/v1.43.2)

### Source changes

- Compared with V1.43.1: 11 added/replacement and 5 removed/replaced source lines.

### Version identifiers

- Release tag: `v1.43.2`
- Source SHA-256: `98790ca7e6d92a93647685dad3ace7d77168e09dbbec3008cd57c293ad3188d5`

## [V1.43.1](../../tree/v1.43.1)

### Source changes

- Compared with V1.43: 17 added/replacement and 12 removed/replaced source lines.

### Version identifiers

- Release tag: `v1.43.1`
- Source SHA-256: `4f211607028778e315a6cfa005ae3c2d48d99247811fb58569c1e36ebe359ea6`

## [V1.43](../../tree/v1.43)

### Source changes

- Compared with V1.42.1: 19 added/replacement and 6 removed/replaced source lines.
- Changed function declarations: `human`, `pose129`.

### Version identifiers

- Release tag: `v1.43`
- Source SHA-256: `a2760aa59ba2ab43ff2c34b06662f15e66a6929d6c40ce03e98c766b0b9c4676`

## [V1.42.1](../../tree/v1.42.1)

### Source changes

- Compared with V1.42: 19 added/replacement and 6 removed/replaced source lines.
- Added functions: `caravanPose421`.
- Changed function declarations: `camelGait36`, `wFrame`.

### Version identifiers

- Release tag: `v1.42.1`
- Source SHA-256: `30a2886e2c81490f275590365b08f755276220a460dca9379df3d82a076ecd23`

## [V1.42](../../tree/v1.42)

### Source changes

- Compared with V1.41.7: 19 added/replacement and 6 removed/replaced source lines.
- Added functions: `drawSheepLeg142`.
- Changed function declarations: `gait`, `perfRecord343`.

### Version identifiers

- Release tag: `v1.42`
- Source SHA-256: `59141bf4c25e1d229973929b74cad6e4e310d01ce8fc59d46b9fdd5b21837534`

## [V1.41.7](../../tree/v1.41.7)

### Source changes

- Compared with V1.41.6: 15 added/replacement and 3 removed/replaced source lines.
- Changed function declarations: `perfRecord343`.

### Version identifiers

- Release tag: `v1.41.7`
- Source SHA-256: `79cbc457445c8f7435814c72c4720da85d15b32735e1d92830b60bf1c2ad4823`

## [V1.41.6](../../tree/v1.41.6)

### Source changes

- Compared with V1.41.5: 23 added/replacement and 6 removed/replaced source lines.
- Changed function declarations: `perfRecord343`.

### Version identifiers

- Release tag: `v1.41.6`
- Source SHA-256: `f82f008d1c7a1aba2dc7a2162b43fb20b67baf388789777debd9a2b17b5f8306`

## [V1.41.5](../../tree/v1.41.5)

### Source changes

- Compared with V1.41.4: 23 added/replacement and 19 removed/replaced source lines.
- Changed function declarations: `perfRecord343`.

### Version identifiers

- Release tag: `v1.41.5`
- Source SHA-256: `f725742e733fdc6798e73a9d6ce1a114d57d56c107fa9b7a2c39e597e013a847`

## [V1.41.4](../../tree/v1.41.4)

### Source changes

- Compared with V1.41.3: 24 added/replacement and 5 removed/replaced source lines.
- Changed function declarations: `perfRecord343`.

### Version identifiers

- Release tag: `v1.41.4`
- Source SHA-256: `f94748e6f93e0d4b98d243c58485e8cb1abc3a7bba753446cf28d4c8d3785fbf`

## [V1.41.3](../../tree/v1.41.3)

### Source changes

- Compared with V1.41.2: 32 added/replacement and 37 removed/replaced source lines.
- Changed function declarations: `perfRecord343`.

### Version identifiers

- Release tag: `v1.41.3`
- Source SHA-256: `6bccfe607a9cf6a1dc727fd8012bb8f8cec35bf87ac8cc0d8a2a2daae3132157`

## [V1.41.2](../../tree/v1.41.2)

### Source changes

- Compared with V1.41.1: 30 added/replacement and 4 removed/replaced source lines.
- Changed function declarations: `perfRecord343`.

### Version identifiers

- Release tag: `v1.41.2`
- Source SHA-256: `63c62efc36e6ce8562a40202805629cad71a9899e6e238a92482ede648275b7a`

## [V1.41.1](../../tree/v1.41.1)

### Source changes

- Compared with V1.41: 30 added/replacement and 2 removed/replaced source lines.
- Changed function declarations: `perfRecord343`.

### Version identifiers

- Release tag: `v1.41.1`
- Source SHA-256: `eebcee3c733854552eca295f50d3d8b8018cfc3081a037e00687bee97a0f97f7`

## [V1.41](../../tree/v1.41)

### Source changes

- Compared with V1.40.2: 30 added/replacement and 20 removed/replaced source lines.
- Changed function declarations: `perfRecord343`.

### Version identifiers

- Release tag: `v1.41`
- Source SHA-256: `28fd6e8664b8b0347664d75eed5ac5fcdf35fce13b07f8b86a9e051a3f93758c`

## [V1.40.2](../../tree/v1.40.2)

### Source changes

- Compared with V1.40.1: 4 added/replacement and 4 removed/replaced source lines.
- Changed function declarations: `herd114`, `perfRecord343`, `wNew`.

### Version identifiers

- Release tag: `v1.40.2`
- Source SHA-256: `e07e7dab97b34e57db9e406181e7fd5df119490bc88fc200c7ba0f2bdb2f0eaf`

## [V1.40.1](../../tree/v1.40.1)

### Source changes

- Compared with V1.40: 7 added/replacement and 4 removed/replaced source lines.
- Added functions: `roadY1401`.
- Changed function declarations: `perfRecord343`, `wFrame`.

### Version identifiers

- Release tag: `v1.40.1`
- Source SHA-256: `5bfff1d11cae055f026c88d3ce34a79f578415f0920ccb96b145ae2549195cd9`

## [V1.40](../../tree/v1.40)

### Source changes

- Compared with V1.39.9: 39 added/replacement and 5 removed/replaced source lines.
- Added functions: `walkingSheep140`.
- Changed function declarations: `P`, `herd114`, `rnd`, `wDraw`, `wNew`.

### Version identifiers

- Release tag: `v1.40`
- Source SHA-256: `096ee5c773c3a73d50c89cf0b86bcc0e83e42db5e4a5d1e4aa5091fea1058c97`

## [V1.39.9](../../tree/v1.39.9)

### Source changes

- Compared with V1.39.8: 9 added/replacement and 1 removed/replaced source lines.

### Version identifiers

- Release tag: `v1.39.9`
- Source SHA-256: `4a06af9a63fede043b66919b813097f18059890271a390892c599c2d628ae0a1`

## [V1.39.8](../../tree/v1.39.8)

### Source changes

- Compared with V1.39.7: 14 added/replacement and 6 removed/replaced source lines.

### Version identifiers

- Release tag: `v1.39.8`
- Source SHA-256: `ab5a7411cd13fc44bfc4674cb2ade6b3777fe15ceef4958418a0b7b20ccb2737`

## [V1.39.7](../../tree/v1.39.7)

### Source changes

- Compared with V1.39.6: 21 added/replacement and 5 removed/replaced source lines.
- Added functions: `rnd397`.
- Changed function declarations: `jar34`.

### Version identifiers

- Release tag: `v1.39.7`
- Source SHA-256: `bf51b0ac702462ab6bd585e31dc7f9dcacdf8f124e36039c5a30c5eb2680a84a`

## [V1.39.6](../../tree/v1.39.6)

### Source changes

- Compared with V1.39.5: 15 added/replacement and 12 removed/replaced source lines.

### Version identifiers

- Release tag: `v1.39.6`
- Source SHA-256: `a6f57d832e17b399c3f46917759245df1e244b6c3e52515c5b4dcd8f34f8c776`

## [V1.39.5](../../tree/v1.39.5)

### Source changes

- Compared with V1.39.4: 8 added/replacement and 8 removed/replaced source lines.

### Version identifiers

- Release tag: `v1.39.5`
- Source SHA-256: `bb5632037d1f3ed5d3639df42776dffc2cb5bceab849064364c3913dbdcf9f53`

## [V1.39.4](../../tree/v1.39.4)

### Source changes

- Compared with V1.39.3: 9 added/replacement and 9 removed/replaced source lines.

### Version identifiers

- Release tag: `v1.39.4`
- Source SHA-256: `e8acabc098b1f129e7d67eda4f88f08eb308ae88958453eda75ce2e0e1f97f4a`

## [V1.39.3](../../tree/v1.39.3)

### Source changes

- Compared with V1.39.2: 11 added/replacement and 11 removed/replaced source lines.
- Changed function declarations: `fur`.

### Version identifiers

- Release tag: `v1.39.3`
- Source SHA-256: `b2eea02d61647a1dd2b2054ea4dcdb8a80db1680572b7b7178d94a3f1af63b1c`

## [V1.39.2](../../tree/v1.39.2)

### Source changes

- Compared with V1.39.1: 20 added/replacement and 15 removed/replaced source lines.

### Version identifiers

- Release tag: `v1.39.2`
- Source SHA-256: `cd7125b580f2a099e1b3634b2b46a68a3720c9ecd624e69d7b142d9d9d419bdd`

## [V1.39.1](../../tree/v1.39.1)

### Source changes

- Compared with V1.39: 13 added/replacement and 8 removed/replaced source lines.

### Version identifiers

- Release tag: `v1.39.1`
- Source SHA-256: `59dd040da734b69a43070780542a368f2baf7b64a84acb87fd04d5db2350c07b`

## [V1.39](../../tree/v1.39)

### Source changes

- Compared with V1.38.2: 30 added/replacement and 4 removed/replaced source lines.
- Added functions: `fur`, `grad`, `ox139`.
- Changed function declarations: `wDraw`.

### Version identifiers

- Release tag: `v1.39`
- Source SHA-256: `af7259149c3d41a8f41179f5d7a7a55a469202eab5d328db085c9064ffcb3341`

## [V1.38.2](../../tree/v1.38.2)

### Source changes

- Compared with V1.38.1: 6 added/replacement and 3 removed/replaced source lines.

### Version identifiers

- Release tag: `v1.38.2`
- Source SHA-256: `677871db080cd19fc29b78b9bea59af487369420a064461f03349b1232bbb86c`

## [V1.38.1](../../tree/v1.38.1)

### Source changes

- Compared with V1.38: 19 added/replacement and 6 removed/replaced source lines.
- Changed function declarations: `wDraw`.

### Version identifiers

- Release tag: `v1.38.1`
- Source SHA-256: `2426ceab8f1474c0aeecc9a93cb42411458d6d57d9dec677a629024abfddf4fd`

## [V1.38](../../tree/v1.38)

### Source changes

- Compared with V1.37.15: 32 added/replacement and 3 removed/replaced source lines.
- Added functions: `donkey138`.

### Version identifiers

- Release tag: `v1.38`
- Source SHA-256: `8381d31416769378818714dd3afac3f989580a0e0732d44322cd10dc1b1edb54`

## [V1.37.15](../../tree/v1.37.15)

### Source changes

- Compared with V1.37.14.1: 15 added/replacement and 11 removed/replaced source lines.
- Added functions: `clock3715`.
- Changed function declarations: `perfRecord343`, `perfReset343`, `updateMeteors37121`, `wFrame`.

### Version identifiers

- Release tag: `v1.37.15`
- Source SHA-256: `8c8813fafaa259c2fbb17e1f9e6b9ddefa9293c91a342c259cd0c75eae1dc30e`

## [V1.37.14.1](../../tree/v1.37.14.1)

### Source changes

- Compared with V1.37.14: 16 added/replacement and 17 removed/replaced source lines.
- Removed functions: `paintMeteor37121`.

### Version identifiers

- Release tag: `v1.37.14.1`
- Source SHA-256: `613a9ccfcfec554efe644ecb3fcecd63b83d2457f53427e00c4c22933255be15`

## [V1.37.14](../../tree/v1.37.14)

### Source changes

- Compared with V1.37.13: 13 added/replacement and 5 removed/replaced source lines.
- Added functions: `cacheUpdate3714`.
- Changed function declarations: `perfRecord343`, `perfReset343`, `wFrame`.

### Version identifiers

- Release tag: `v1.37.14`
- Source SHA-256: `9cb8007182f099c27a6a9c88fa74e4b58a47985a5fbc62d3100841b1b5b01ccb`

## [V1.37.13](../../tree/v1.37.13)

### Source changes

- Compared with V1.37.12.1: 17 added/replacement and 13 removed/replaced source lines.
- Added functions: `herdExited3713`, `lightFlicker3713`, `shadowAttrs3713`.
- Changed function declarations: `updateWind133`, `wFrame`, `windMetaGet377`, `windTransform377`.

### Version identifiers

- Release tag: `v1.37.13`
- Source SHA-256: `4fa7cb46757b701d8d5f4e81cc768bd24a183f80c89bdce18570815392468b88`

## [V1.37.12.1](../../tree/v1.37.12.1)

### Source changes

- Compared with V1.37.12: 17 added/replacement and 4 removed/replaced source lines.
- Added functions: `paintMeteor37121`, `updateMeteors37121`.
- Changed function declarations: `wFrame`.

### Version identifiers

- Release tag: `v1.37.12.1`
- Source SHA-256: `1c66ca729564361c2db87b7c0975c6a3e0f7850197b0fb6b29e6b43dd9ae78f4`

## [V1.37.12](../../tree/v1.37.12)

### Source changes

- Compared with V1.37.11: 16 added/replacement and 8 removed/replaced source lines.
- Added functions: `due3712`.
- Changed function declarations: `effects17`, `perfRecord343`, `perfReset343`, `updateSky120`, `wFrame`.

### Version identifiers

- Release tag: `v1.37.12`
- Source SHA-256: `0476a21c04ba9a5bea3c3b64b799f46da8431fe14da4a1f3a9fcf951b4c4dd0a`

## [V1.37.11](../../tree/v1.37.11)

### Source changes

- Compared with V1.37.10: 5 added/replacement and 3 removed/replaced source lines.
- Added functions: `visible3711`.
- Changed function declarations: `wFrame`.

### Version identifiers

- Release tag: `v1.37.11`
- Source SHA-256: `cf7ab9cdd12bac90ad213fffbb93d391694823e210c9f0fa45179cb761dc525d`

## [V1.37.10](../../tree/v1.37.10)

### Source changes

- Compared with V1.37.9: 19 added/replacement and 6 removed/replaced source lines.
- Added functions: `lampInfluence128`, `smoothShadow128`.
- Changed function declarations: `lanternGround128`.

### Version identifiers

- Release tag: `v1.37.10`
- Source SHA-256: `801ae309264817acefa5b4211c1605d47b69bd85f23d87bad03d0fbfbee1bfda`

## [V1.37.9](../../tree/v1.37.9)

### Source changes

- Compared with V1.37.8: 1 added/replacement and 1 removed/replaced source lines.

### Version identifiers

- Release tag: `v1.37.9`
- Source SHA-256: `13c45d230dea5ffe9ccb8d4613fce822e66df718f86b47414cf564a35d2706df`

## [V1.37.8](../../tree/v1.37.8)

### Source changes

- Compared with V1.37.7: 2 added/replacement and 2 removed/replaced source lines.

### Version identifiers

- Release tag: `v1.37.8`
- Source SHA-256: `9add8455337f68cbecdfc78df88b8a9279cb0c0910db75852fe89ed3a40a7b8e`

## [V1.37.7](../../tree/v1.37.7)

### Source changes

- Compared with V1.37.6: 16 added/replacement and 16 removed/replaced source lines.
- Added functions: `flushPose377`, `windMetaGet377`, `windTransform377`.
- Changed function declarations: `addLamp17`, `camelGait36`, `circle`, `effects17`, `el`, `ellipse`, `g`, `leg`, `move`, `path`, `perfRecord343`, `update34`, `updateWind133`, `wFrame`, `wNew`.

### Version identifiers

- Release tag: `v1.37.7`
- Source SHA-256: `a6d512fce65fa2f77cf535c4387f9399e104627354b0f2f0bd624fbafcf8a1a9`

## [V1.37.6](../../tree/v1.37.6)

### Source changes

- Compared with V1.37.5: 6 added/replacement and 45 removed/replaced source lines.
- Removed functions: `behaviorTick`, `build`, `choices`, `frame`, `groupBuild`, `groupFrame`, `hideW`, `nextBehavior`, `projectAnimal`, `resetBehavior`, `startAllTurns`, `startTurn`, `triggerEvent`.
- Changed function declarations: `circle`, `el`, `ellipse`, `g`, `gait`, `leg`, `move`, `path`, `wFrame`.

### Version identifiers

- Release tag: `v1.37.6`
- Source SHA-256: `fa7783720a2afa583166aab64ac6a97bb381aa83d5d3a5230f673844f5257da5`

## [V1.37.5](../../tree/v1.37.5)

### Source changes

- Compared with V1.37.4: 1 added/replacement and 1 removed/replaced source lines.

### Version identifiers

- Release tag: `v1.37.5`
- Source SHA-256: `d3ff59bc1f27b3c6887a3b2552224afee0323032c181ea6bfe2dc3e51225bf22`

## [V1.37.4](../../tree/v1.37.4)

### Source changes

- Compared with V1.37.3: 1 added/replacement and 1 removed/replaced source lines.

### Version identifiers

- Release tag: `v1.37.4`
- Source SHA-256: `597dc175683565a7f1aaa6f516193361a5479276146db7af0e2c599fa472be62`

## [V1.37.3](../../tree/v1.37.3)

### Source changes

- Compared with V1.37.2: 3 added/replacement and 3 removed/replaced source lines.
- Changed function declarations: `wFrame`, `wNew`.

### Version identifiers

- Release tag: `v1.37.3`
- Source SHA-256: `9ab9666cc06afa68628da4aecb9e728a5e01236e01d0f339a4d7942f99371c44`

## [V1.37.2](../../tree/v1.37.2)

### Source changes

- Compared with V1.37.1: 4 added/replacement and 4 removed/replaced source lines.

### Version identifiers

- Release tag: `v1.37.2`
- Source SHA-256: `b394099a301fc70ad05ac7f731c205ad990fe1e24ac78354d4a0e8140fcd2b9c`

## [V1.37.1](../../tree/v1.37.1)

### Source changes

- Compared with V1.37: 16 added/replacement and 16 removed/replaced source lines.

### Version identifiers

- Release tag: `v1.37.1`
- Source SHA-256: `43d3c813416f2ab89bd6992bfc5b952abeb4aca375489e0b96407e990223503a`

## [V1.37](../../tree/v1.37)

### Source changes

- Compared with V1.36.2: 35 added/replacement and 2 removed/replaced source lines.
- Changed function declarations: `pose129`, `restingLamb126`.

### Version identifiers

- Release tag: `v1.37`
- Source SHA-256: `c0b3b9a1bf17dd6700903e0e7407df7a089dd3e0ef592ff56af5cbd92dd0c285`

## [V1.36.2](../../tree/v1.36.2)

### Source changes

- Compared with V1.36.1: 25 added/replacement and 7 removed/replaced source lines.

### Version identifiers

- Release tag: `v1.36.2`
- Source SHA-256: `957df93f6a8c10bfd3d03292ae9d4ac823df0af3d47484aad293822fc9aa8fb2`

## [V1.36.1](../../tree/v1.36.1)

### Source changes

- Compared with V1.36: 16 added/replacement and 15 removed/replaced source lines.

### Version identifiers

- Release tag: `v1.36.1`
- Source SHA-256: `e8ef4330993a3f4afd0be9ca277ff9c6c52bca777d6af8bc4d8975a6bef4edd5`

## [V1.36](../../tree/v1.36)

### Source changes

- Compared with V1.35.8: 28 added/replacement and 7 removed/replaced source lines.
- Added functions: `camelGait36`.
- Changed function declarations: `wFrame`.

### Version identifiers

- Release tag: `v1.36`
- Source SHA-256: `495206cff1238f0eb5adc119c9786fc8d3c6e329e215274505d9a100abbcd04e`

## [V1.35.8](../../tree/v1.35.8)

### Source changes

- Compared with V1.35.7: 6 added/replacement and 6 removed/replaced source lines.

### Version identifiers

- Release tag: `v1.35.8`
- Source SHA-256: `84ead8cc5b814d060ff21ef7cd15e176a9b2c93d633124d4eb9ab38df686184f`

## [V1.35.7](../../tree/v1.35.7)

### Source changes

- Compared with V1.35.6: 6 added/replacement and 6 removed/replaced source lines.

### Version identifiers

- Release tag: `v1.35.7`
- Source SHA-256: `02c77883a62918157658f7bd60bb3c655ed3b06c796584909f800314e620c7e3`

## [V1.35.6](../../tree/v1.35.6)

### Source changes

- Compared with V1.35.5: 14 added/replacement and 10 removed/replaced source lines.
- Changed function declarations: `effects17`.

### Version identifiers

- Release tag: `v1.35.6`
- Source SHA-256: `35b38082cd2ba8afc5724887818891247ca96474b46d5ca5fdcbef8a3f5a8cc4`

## [V1.35.5](../../tree/v1.35.5)

### Source changes

- Compared with V1.35.4: 6 added/replacement and 6 removed/replaced source lines.

### Version identifiers

- Release tag: `v1.35.5`
- Source SHA-256: `5dc0ed05f8e5c311d471888734feadb26b9578739f9de079982db0cfcdc33ebc`

## [V1.35.4](../../tree/v1.35.4)

### Source changes

- Compared with V1.35.3: 12 added/replacement and 7 removed/replaced source lines.

### Version identifiers

- Release tag: `v1.35.4`
- Source SHA-256: `8de4a911f46800b47d9c47739963cb973a33f8fc14c2053bb67476b5a8022810`

## [V1.35.3](../../tree/v1.35.3)

### Source changes

- Compared with V1.35.2: 10 added/replacement and 10 removed/replaced source lines.

### Version identifiers

- Release tag: `v1.35.3`
- Source SHA-256: `82684f14215bd28d29d4a24bca0ee55cc3ed95796f0f36755a577aaa5991431e`

## [V1.35.2](../../tree/v1.35.2)

### Source changes

- Compared with V1.35.1: 14 added/replacement and 9 removed/replaced source lines.
- Changed function declarations: `effects17`.

### Version identifiers

- Release tag: `v1.35.2`
- Source SHA-256: `2694aab08b67a719bfee71ecc300922613df215c8018990bd0b9821588b51680`

## [V1.35.1](../../tree/v1.35.1)

### Source changes

- Compared with V1.35: 19 added/replacement and 10 removed/replaced source lines.
- Changed function declarations: `effects17`.

### Version identifiers

- Release tag: `v1.35.1`
- Source SHA-256: `687452326500d65e56d96dc094fc7377737e8a8b3123dfe11a6855e8df7e77d7`

## [V1.35](../../tree/v1.35)

### Source changes

- Compared with V1.34.6: 23 added/replacement and 6 removed/replaced source lines.
- Added functions: `P`, `grazer135`, `rnd`.
- Changed function declarations: `effects17`.

### Version identifiers

- Release tag: `v1.35`
- Source SHA-256: `070e3b672b56aa4d8628c6bbc1d01b0bff8739113258d522e2d3c39e97ab5b9c`

## [V1.34.6](../../tree/v1.34.6)

### Source changes

- Compared with V1.34.5: 22 added/replacement and 8 removed/replaced source lines.
- Changed function declarations: `timber130`.

### Version identifiers

- Release tag: `v1.34.6`
- Source SHA-256: `6df0c77238969da68c497495aca181c40e25a9ad65de8b7f3b708b0d2d2e4150`

## [V1.34.5](../../tree/v1.34.5)

### Source changes

- Compared with V1.34.4: 8 added/replacement and 7 removed/replaced source lines.

### Version identifiers

- Release tag: `v1.34.5`
- Source SHA-256: `7ce5b0a8116a44fa3c627313f96173a9dea096f3e7a0e1e217d23142cc1b014e`

## [V1.34.4](../../tree/v1.34.4)

### Source changes

- Compared with V1.34.3: 22 added/replacement and 5 removed/replaced source lines.

### Version identifiers

- Release tag: `v1.34.4`
- Source SHA-256: `1cf9d9b7567d5e8753385770cf703f22a020bdc53a16ef8cd9630304c99e0a02`

## [V1.34.3](../../tree/v1.34.3)

### Source changes

- Compared with V1.34.2: 12 added/replacement and 4 removed/replaced source lines.
- Added functions: `perfRecord343`, `perfReset343`.
- Changed function declarations: `frame`, `wFrame`.

### Version identifiers

- Release tag: `v1.34.3`
- Source SHA-256: `113c3951d807df6926693798d855ef83e44b503c6f8e47faa0240eedc092c4e9`

## [V1.34.2](../../tree/v1.34.2)

### Source changes

- Compared with V1.34.1: 5 added/replacement and 3 removed/replaced source lines.

### Version identifiers

- Release tag: `v1.34.2`
- Source SHA-256: `66d51234204fd9c75738c5574e4798136379066be6f0bbeafd4f88555a5ac504`

## [V1.34.1](../../tree/v1.34.1)

### Source changes

- Compared with V1.34: 15 added/replacement and 7 removed/replaced source lines.
- Changed function declarations: `jar34`.

### Version identifiers

- Release tag: `v1.34.1`
- Source SHA-256: `2dd3798476bf5499d8a9253705141407eabaf8c99b0e322ee667c983162bd0b5`

## [V1.34](../../tree/v1.34)

### Source changes

- Compared with V1.33.1: 24 added/replacement and 2 removed/replaced source lines.
- Added functions: `jar34`, `p34`, `rnd34`, `update34`.
- Changed function declarations: `wFrame`.

### Version identifiers

- Release tag: `v1.34`
- Source SHA-256: `fc0c6f2f296c9baae8424095f211f8dd16950d5b8e4c4265e77b4bedcdaeb40d`

## [V1.33.1](../../tree/v1.33.1)

### Source changes

- Compared with V1.33: 9 added/replacement and 8 removed/replaced source lines.
- Changed function declarations: `tree`, `updateWind133`, `wDraw`, `windAt133`.

### Version identifiers

- Release tag: `v1.33.1`
- Source SHA-256: `cc8afb4770cee664f4e491115715e0c1d9ae618d061dae74b79969bcc639af89`

## [V1.33](../../tree/v1.33)

### Source changes

- Compared with V1.32: 21 added/replacement and 8 removed/replaced source lines.
- Added functions: `startDust133`, `startWind133`, `updateWind133`, `windAt133`.
- Changed function declarations: `tree`, `tuft`, `update113`, `wDraw`, `wFrame`.

### Version identifiers

- Release tag: `v1.33`
- Source SHA-256: `5c5522500d71db2aeb1566fa6955abd8db46193b8eaf70a23ae134ffbe966cac`

## [V1.32](../../tree/v1.32)

### Source changes

- Compared with V1.31: 19 added/replacement and 4 removed/replaced source lines.
- Added functions: `rnd132`, `stone132`.
- Changed function declarations: `house`.

### Version identifiers

- Release tag: `v1.32`
- Source SHA-256: `1a6ffd3c63e1f88c9d8ce1a58b4df8fd8ed342959cdca80f814a2aeaf5e9966f`

## [V1.31](../../tree/v1.31)

### Source changes

- Compared with V1.30.1: 22 added/replacement and 1 removed/replaced source lines.
- Added functions: `rock`, `tree`, `tuft`.

### Version identifiers

- Release tag: `v1.31`
- Source SHA-256: `450c7ba1aa9907f4af84b04aa8cf30935e9685337da33445771fe1b50e29674b`

## [V1.30.1](../../tree/v1.30.1)

### Source changes

- Compared with V1.30: 2 added/replacement and 2 removed/replaced source lines.
- Changed function declarations: `wFrame`.

### Version identifiers

- Release tag: `v1.30.1`
- Source SHA-256: `030466b2edc2ff400d6c6d9861ec99f1c15b53be7630cc8951f6ab12a4871636`

## [V1.30](../../tree/v1.30)

### Source changes

- Compared with V1.29: 11 added/replacement and 6 removed/replaced source lines.
- Added functions: `line130`, `rand130`, `timber130`.

### Version identifiers

- Release tag: `v1.30`
- Source SHA-256: `38c586e3d7f61284734f7dc75af134b4ee423964c77f25ca0d61cc95c0e3f48d`

## [V1.29](../../tree/v1.29)

### Source changes

- Compared with V1.28: 17 added/replacement and 6 removed/replaced source lines.
- Added functions: `envelope129`, `pose129`, `start129`, `stop129`, `tick129`, `visible129`.
- Changed function declarations: `herd114`, `hideW`, `update113`, `wDraw`, `wFrame`.

### Version identifiers

- Release tag: `v1.29`
- Source SHA-256: `a20655c02659c87b3465368ba33d365082e2d7ef7187abceacf8846d2c277868`

## [V1.28](../../tree/v1.28)

### Source changes

- Compared with V1.26: 27 added/replacement and 3 removed/replaced source lines.
- Added functions: `lanternGround128`, `lighting128`.
- Changed function declarations: `wFrame`, `wNew`.

### Version identifiers

- Release tag: `v1.28`
- Source SHA-256: `b8cbea2965d44a56d8f14453a5b37b4c770c5ded097c869ff6215b71ef4af07d`

## [V1.26](../../tree/v1.26)

### Source changes

- Compared with V1.25: 11 added/replacement and 10 removed/replaced source lines.
- Added functions: `restingLamb126`.
- Changed function declarations: `animal`, `wActor`, `wDraw`, `wFrame`.

### Version identifiers

- Release tag: `v1.26`
- Source SHA-256: `4c93c9970f4ae43970da3050dbd4a0753ccec91d7487baca0ebf4202bdadc18c`

## [V1.25](../../tree/v1.25)

### Source changes

- Compared with V1.24: 3 added/replacement and 3 removed/replaced source lines.
- Changed function declarations: `human`, `wDraw`.

### Version identifiers

- Release tag: `v1.25`
- Source SHA-256: `00b15baac51e8909a0ef073e2282fba617320de2bf35d29c5d5b9e4e6768e55b`

## [V1.24](../../tree/v1.24)

### Source changes

- Compared with V1.23: 15 added/replacement and 4 removed/replaced source lines.
- Changed function declarations: `makeAngel113`, `update113`.

### Version identifiers

- Release tag: `v1.24`
- Source SHA-256: `c71648f404a4e796993d9631d8e090bdb9c9ea16491f0718602202cfd37ae965`

## [V1.23](../../tree/v1.23)

### Source changes

- Compared with V1.22: 2 added/replacement and 2 removed/replaced source lines.
- Changed function declarations: `wFrame`.

### Version identifiers

- Release tag: `v1.23`
- Source SHA-256: `2222fba33ab36a270bdf3ee839de2c4188360afa1a1cb99d00066862437f30fb`

## [V1.22](../../tree/v1.22)

### Source changes

- Compared with V1.21: 4 added/replacement and 4 removed/replaced source lines.
- Changed function declarations: `animal`, `wActor`, `wFrame`.

### Version identifiers

- Release tag: `v1.22`
- Source SHA-256: `00adb686e1ae3de200e7aa77e9554fd55b9a6d5c42f66257d4eb8963a222f265`

## [V1.21](../../tree/v1.21)

### Source changes

- Compared with V1.20: 15 added/replacement and 2 removed/replaced source lines.
- Changed function declarations: `updateSky120`.

### Version identifiers

- Release tag: `v1.21`
- Source SHA-256: `030a6b6fa54dfcf01c61d76bd132dc57e6732cf788c03e3c908038dcae3a7831`

## [V1.20](../../tree/v1.20)

### Source changes

- Compared with V1.19: 3 added/replacement and 3 removed/replaced source lines.
- Added functions: `updateSky120`.
- Changed function declarations: `wFrame`.

### Version identifiers

- Release tag: `v1.20`
- Source SHA-256: `61f9dd680a4b58121652925c570866e1687732f57a7b1ebe8d7a046dd35b059f`

## [V1.19](../../tree/v1.19)

### Source changes

- Compared with V1.18: 4 added/replacement and 4 removed/replaced source lines.
- Changed function declarations: `wFrame`.

### Version identifiers

- Release tag: `v1.19`
- Source SHA-256: `72f9b4c3242aa890fa526fe3419533b2cfc5d2dba5b73f0b310fd4f1340a2c20`

## [V1.18](../../tree/v1.18)

### Source changes

- Compared with V1.17: 5 added/replacement and 5 removed/replaced source lines.
- Changed function declarations: `effects17`.

### Version identifiers

- Release tag: `v1.18`
- Source SHA-256: `77732351dbd049516d0ca2587290b5f54cf66bf5b18f457b1770446a651cd416`

## [V1.17](../../tree/v1.17)

### Source changes

- Compared with V1.16: 1 added/replacement and 1 removed/replaced source lines.

### Version identifiers

- Release tag: `v1.17`
- Source SHA-256: `e39db0286884cf6e784b2b0ec0299977c05654a77f385c938c65a4702be5ec03`

## [V1.16](../../tree/v1.16)

### Source changes

- Compared with V1.15: 2 added/replacement and 2 removed/replaced source lines.
- Changed function declarations: `wFrame`.

### Version identifiers

- Release tag: `v1.16`
- Source SHA-256: `faeebb77440cd7b2e15beed32c5fd43181990937d2c0244ad666b8296472b81e`

## [V1.15](../../tree/v1.15)

### Source changes

- Compared with V1.14: 2 added/replacement and 2 removed/replaced source lines.
- Changed function declarations: `wNew`.

### Version identifiers

- Release tag: `v1.15`
- Source SHA-256: `f6b84fabd0ecc49d6950fd8948e5f8eb5cb6c0a31f36ca7442e657e25cdff00c`

## [V1.14](../../tree/v1.14)

### Source changes

- Compared with V1.13: 6 added/replacement and 4 removed/replaced source lines.
- Added functions: `herd114`.
- Changed function declarations: `wDraw`, `wFrame`, `wNew`.

### Version identifiers

- Release tag: `v1.14`
- Source SHA-256: `b533dc2ecd84bc41f2b84ffede400ff987a53b57ab8cb819bc4b7473efc568c6`

## [V1.13](../../tree/v1.13)

### Source changes

- Compared with V1.12: 19 added/replacement and 2 removed/replaced source lines.
- Added functions: `makeAngel113`, `update113`.
- Changed function declarations: `wFrame`.

### Version identifiers

- Release tag: `v1.13`
- Source SHA-256: `75f11f079d93c7edddebe0c9c7d23f1f49c1c07912b6bcfa02c3166ea5a36baf`

## [V1.12](../../tree/v1.12)

### Source changes

- Compared with V1.11: 6 added/replacement and 5 removed/replaced source lines.
- Added functions: `faceLine`.
- Changed function declarations: `frame`, `groupFrame`, `human`, `wDraw`.

### Version identifiers

- Release tag: `v1.12`
- Source SHA-256: `be89cd10d1577026964fa70ffdcc926b1afd430ce85ed5d8d02abf4dfb2e9cd1`

## [V1.11](../../tree/v1.11)

### Source changes

- Compared with V1.10: 9 added/replacement and 3 removed/replaced source lines.
- Added functions: `frontAnimal111`.
- Removed functions: `restingOx110`.

### Version identifiers

- Release tag: `v1.11`
- Source SHA-256: `8fd8261ca00d4bd8185c6c4fac224d48f9fe9ad2bdb7daab99ede4c91b0b070f`

## [V1.10](../../tree/v1.10)

### Source changes

- Compared with V1.9: 6 added/replacement and 4 removed/replaced source lines.
- Added functions: `restingOx110`.
- Changed function declarations: `wFrame`.

### Version identifiers

- Release tag: `v1.10`
- Source SHA-256: `abc56c15c7bfa2df06c65a216b958a143ad63d423a167cdb8523e4da8ef01882`

## [V1.9](../../tree/v1.9)

### Source changes

- Compared with V1.8: 6 added/replacement and 8 removed/replaced source lines.
- Changed function declarations: `wFrame`.

### Version identifiers

- Release tag: `v1.9`
- Source SHA-256: `1436b5879129f8bfc04116223651a0f5af2747062109f9327623abb8bdda12b1`

## [V1.8](../../tree/v1.8)

### Source changes

- Compared with V1.7: 18 added/replacement and 4 removed/replaced source lines.
- Added functions: `house`, `townPath`.
- Changed function declarations: `effects17`.

### Version identifiers

- Release tag: `v1.8`
- Source SHA-256: `4a0aebfdbc8a145cd8b541a0374fe09587c5c0cd847f8962884807f51c815b0b`

## [V1.7](../../tree/v1.7)

### Source changes

- Compared with V1.6: 9 added/replacement and 4 removed/replaced source lines.
- Added functions: `addLamp17`, `effects17`.
- Changed function declarations: `wFrame`, `wNew`.

### Version identifiers

- Release tag: `v1.7`
- Source SHA-256: `b59c1395b42c074e1ce1ca804b860944931cbd47e89d5634c0c986222f162ef4`

## [V1.6](../../tree/v1.6)

### Source changes

- Compared with V1.5: 11 added/replacement and 1 removed/replaced source lines.
- Added functions: `hideW`, `wActor`, `wDraw`, `wFrame`, `wNew`.

### Version identifiers

- Release tag: `v1.6`
- Source SHA-256: `e4a8bc3d91f6120748b4c0dbd805aeeb0db7c1722a979ed335d1476641433b87`

## [V1.5](../../tree/v1.5)

### Source changes

- Compared with V1.4: 18 added/replacement and 6 removed/replaced source lines.
- Added functions: `projectAnimal`, `startAllTurns`, `startTurn`.
- Changed function declarations: `groupBuild`, `groupFrame`, `triggerEvent`.

### Version identifiers

- Release tag: `v1.5`
- Source SHA-256: `2e7fa25e7c2ee240ed3fa777d6b2e14a4127db92231d14fd5ea4c20bc2ae10e7`

## [V1.4](../../tree/v1.4)

### Source changes

- Compared with V1.3: 11 added/replacement and 4 removed/replaced source lines.
- Added functions: `groupBuild`, `groupFrame`, `triggerEvent`.
- Changed function declarations: `circle`, `el`, `ellipse`, `frame`, `g`, `gait`, `leg`, `move`, `path`.

### Version identifiers

- Release tag: `v1.4`
- Source SHA-256: `ad4c4caf44bc3a21210ad562aaa5c8b7c31ae8bb677221e72f6f5990317b110d`

## [V1.3](../../tree/v1.3)

### Source changes

- Compared with V1.2: 20 added/replacement and 5 removed/replaced source lines.
- Added functions: `behaviorTick`, `nextBehavior`, `resetBehavior`.
- Changed function declarations: `choices`, `frame`, `gait`.

### Version identifiers

- Release tag: `v1.3`
- Source SHA-256: `669c20508da440a21c0b7770f86422c75f53fbc667b550e707ba1050729de1bd`

## [V1.2](../../tree/v1.2)

### Source changes

- Compared with V1.1: 6 added/replacement and 3 removed/replaced source lines.
- Changed function declarations: `build`, `choices`, `frame`, `gait`.

### Version identifiers

- Release tag: `v1.2`
- Source SHA-256: `4c4ed2890bde2a6788d3dc2fddddb9b50e5aec0cc6b667ef4a5bfc545118e169`

## [V1.1](../../tree/v1.1)

### Source changes

- Compared with Original prototype – Animation Lab: 6 added/replacement and 4 removed/replaced source lines.
- Added functions: `gait`, `leg`.
- Changed function declarations: `animal`, `build`, `choices`, `circle`, `el`, `ellipse`, `frame`, `g`, `human`, `move`, `path`.

### Version identifiers

- Release tag: `v1.1`
- Source SHA-256: `8e2691bcd39f6d37ab985e12e09e4076f5e35e7009837e6c12772f6f01134ce8`

## [V1.0](../../tree/v1.0)

Original Animation Lab prototype.

### Source changes

- Added functions: `animal`, `build`, `choices`, `circle`, `el`, `ellipse`, `g`, `human`, `move`, `path`.
- Removed functions: `glow`.
- Changed function declarations: `frame`.

### Version identifiers

- Release tag: `v1.0`
- Source SHA-256: `68213ea6e25463da25c35e9086e6af5b37f430ca1df362c3ee343e6187a205a3`

