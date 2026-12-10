# Changelog

Source-level development history. Counts describe text changes, not verified runtime behavior. Original development dates are unknown. Git tags and trees are authoritative for historical snapshots.

Version headings use version numbers only and link to the archived Git tags. Source-level changes are not necessarily user-visible features.

## [V1.50.0](../../tree/v1.50.0)

### Attribution, licensing and AI transparency

- Add a localized modal information dialog with project credits, AI disclosure and offline legal texts.
- Embed the unchanged English LICENSE, NOTICE and ADDITIONAL_TERMS.md and add an English source notice.
- Preserve scene artwork and animation logic; the administrative header intentionally changes.
- Add information dialog tests. Quality checks #91 passed all 26 tests and ten visual scenarios after deliberate baseline review. The owner supplied a zero-difference comparison between the tested CI commit and the release commit and confirmed the downloaded artifact digest. See the [release checklist](docs/reports/RELEASE_CHECKLIST.md#v1500-release-closure-2026-12-09) for scope and limitations. Public distribution clearance remains pending.

### Version identifiers

- Source SHA-256: `06ae825b95bc9cc9d3a4a769d24d8a4a98096be029bac8bbcd0954f11ac76705`
- Release tag: `v1.50.0`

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

- Source SHA-256: `eff9a73f2bfb307d2b40d9d703d7e61708f83f892dbd987fb116bdec31e335eb`
- Release tag: `v1.49.0`

## [V1.48.14.25](../../tree/v1.48.14.25)

### Final technical audit and consolidation

- Reassess all original audit findings and document residual release gates.
- Align active documentation and embedded developer guidance with implemented checks.
- Extend historical digest verification through V1.48.14.24.
- No executable application changes other than the version identifier.

### Version identifiers

- Source SHA-256: `8755e9706055def3e6eed81cf5216f79e7def80da4f68c5f2ff68458a8ef21c1`
- Release tag: `v1.48.14.25`

## [V1.48.14.24](../../tree/v1.48.14.24)

### Security and dependency review

- Record the Pillow 13.0.0 security update and owner-reviewed repository settings.
- Configure monthly grouped patch and minor dependency updates for pip and GitHub Actions; keep major updates separate.
- Disable checkout credential persistence in all workflows and ignore local secret files.
- Extend historical digest verification through V1.48.14.23.
- No application changes other than the version identifier. Local Gitleaks scans reported no leaks in the working directory or 353 historical commits; see `docs/SECURITY_REVIEW.md` for scope and limitations.

### Version identifiers

- Source SHA-256: `26e624bcb60c2146e67fdf7caf08d829d022c75d1dd0ea2400eb2f9d0bf8bb7e`
- Release tag: `v1.48.14.24`

## [V1.48.14.23](../../tree/v1.48.14.23)

### Background validation

- Add a manual native-browser observation and JSON export procedure with opt-in read-only simulation telemetry.
- Retain strict experimental automated visibility checks and simulated hidden-frame regression coverage.
- Document limitations of native visibility automation and manual evidence interpretation.
- Extend historical digest verification through V1.48.14.22.
- No normal application behavior changes intended.

### Version identifiers

- Source SHA-256: `34b8ab1a8eb11dbd6de11a9783c8f1406d4de8f33c0f163f2cb983b8b18740ee`
- Release tag: `v1.48.14.23`

## [V1.48.14.22](../../tree/v1.48.14.22)

### Diagnostic consolidation

- Identify diagnostic runs and artifacts by scenario, duration, recording mode and UTC launch time; record source and run metadata.
- Cache pinned Python dependencies and retain regular quality artifacts for 14 days.
- Add a simulated hidden-frame branch test and document separate native Windows visibility checks; retain strict real visibility validation.
- Extend historical digest verification through V1.48.14.21.
- No application changes other than the version identifier.

### Version identifiers

- Source SHA-256: `7c0386c65c0ba899d8b4cdfd409dab2d67abb8aa1a8a2274708d5e0d0081e14a`
- Release tag: `v1.48.14.22`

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

- Source SHA-256: `b0497be6ccccf6a8ab8fff151ffabf2bb0b0061d609c0cee74c49b5752774673`
- Release tag: `v1.48.14.21`

## [V1.48.14.20.4](../../tree/v1.48.14.20.4)

### Background diagnostics and memory analysis

- Select application performance recording on or off and record the actual history count.
- Observe cache readiness independently of the localized performance dashboard.
- Exercise real window minimization/restoration with a window manager and verify visibility events.

### Version identifiers

- Source SHA-256: `5f17acc1d97db8fbd62c54aeea1f0ba2e4d5be0b58433721c250bd1875c63076`
- Release tag: `v1.48.14.20.4`

## [V1.48.14.20.3](../../tree/v1.48.14.20.3)

### Configurable runtime diagnostics

- Select all six isolated scenarios or one individual scenario when dispatching the workflow.
- Select a 5, 15, 30 or 60-minute diagnostic interval; retain all scenarios and 60 minutes as defaults.
- Preserve per-scenario artifacts, failure handling and application behavior.

### Version identifiers

- Source SHA-256: `4bc5bed1ea06c992a09a06087d5b0b134c9a8f77d07c0b62c8602de7713f8204`
- Release tag: `v1.48.14.20.3`

## [V1.48.14.20.2](../../tree/v1.48.14.20.2)

### Diagnostic reliability

- Record incomplete operations, cache state and browser warnings; allow a configurable cache timeout.
- Attempt endpoint snapshots and summaries on diagnostic failure.
- Fail tab diagnostics when actual visibility coverage is missing.
- No application behavior changes or new memory thresholds.

### Version identifiers

- Source SHA-256: `3ecdc424746d457c313bd350a9967a3da0eb9c92eabd4cb1151012bf7563365a`
- Release tag: `v1.48.14.20.2`

## [V1.48.14.20.1](../../tree/v1.48.14.20.1)

### Memory and runtime diagnostics

- Add six isolated opt-in runtime scenarios and endpoint heap snapshots.
- Record cache completion and observed tab visibility; retain the existing mixed runtime test.
- No validated memory or performance thresholds yet.

### Version identifiers

- Source SHA-256: `6a630d55583556eaea84177f787df95e5c4a8461187957c4292fb1e246adeeb1`
- Release tag: `v1.48.14.20.1`

## [V1.48.14.20](../../tree/v1.48.14.20)

### Runtime stability

- Add a 60-second runtime exercise and a manually dispatched 60-minute workflow.
- Record post-GC heap, DOM counters, animation frame intervals and interaction cycles.
- Publish structured measurements without claiming validated leak or performance thresholds.

### Version identifiers

- Source SHA-256: `a6220f5e8ef5f8b8bc4879bd9939f918acbade22d9c9ac160ff92ddaae21380a`
- Release tag: `v1.48.14.20`

## [V1.48.14.19](../../tree/v1.48.14.19)

### Visual regression

- Capture deterministic screenshot candidates across ten viewport, language and lighting/weather scenarios.
- Compare repeated captures and approved baselines; publish pixel differences and environment metadata.
- Require explicit baseline approval; application behavior remains unchanged.

### Version identifiers

- Source SHA-256: `f1455c15307a3c47dac61e136902722f8ad0997f45560ea588ae8efc138652e0`
- Release tag: `v1.48.14.19`

## [V1.48.14.18](../../tree/v1.48.14.18)

### Historical animation regression

- Compare historical and current generic gait solver joint angles across two cycles.
- Pin the current deformable sheep solver profile separately.
- Document historical motion mappings and remaining validation gaps.
- Preserve application behavior and historical reference files.

### Version identifiers

- Source SHA-256: `e2264d6329d4b4c17776eccb956b9efe079fc73c92b0176114fb26b094ea99bf`
- Release tag: `v1.48.14.18`

## [V1.48.14.17](../../tree/v1.48.14.17)

### Technical consolidation

- Share the sheep path drawer while preserving per-coat outlines and SVG attributes.
- Reuse the independent seeded random generator for sheep fleece artwork.
- Standardize internal bitmap-cache diagnostics in English; retain localized UI feedback.
- Extend deterministic SVG comparisons to include the grazing animal layer.
- Preserve settings, initialization order, historical references and offline runtime architecture.

### Version identifiers

- Source SHA-256: `bc5e4d7cdf1a8d662765b3ddc5087f815fa9ab77fed331cc91d1541eb7bcea2b`
- Release tag: `v1.48.14.17`

## [V1.48.14.16](../../tree/v1.48.14.16)

### Quality assurance

- Discover standalone test modules, enforce per-process timeouts and record JSON results.
- Verify TypeScript version and direct identifier types with positive and negative fixtures.
- Check locale catalog parity, placeholders, selected dynamic labels and offline file navigation.
- Validate animation capture shape and allow explicit comparison reference overrides.
- Upload structured and textual CI reports. Runtime changes are limited to the version identifier.
- Historical semantic motion, visual baselines and extended runtime validation remain open.

### Version identifiers

- Source SHA-256: `bb1ab37ff567a554c495a115c810e8538dfe3ec88ca8eedc5a5932f33d4aaf22`
- Release tag: `v1.48.14.16`

## [V1.48.14.15](../../tree/v1.48.14.15)

### Documentation

- Standardize historical tag names.
- Correct the embedded source map, historical animation reference and validation guidance.
- Align repository documentation and roadmap; remove redundant historical copies from the active tree.
- Preserve runtime behavior except for the version identifier and its derived labels and export filename.
- Historical motion, visual and extended runtime validation remain open.
- Prior V1.48.14.14 validation: deterministic SVG comparisons passed; full runner timed out during lighting browser testing. Later individual results are recorded in the consistency audit.

### Version identifiers

- Source SHA-256: `e7a595b9b5e00859c6338a8a7a5179ff9926cbf7b0478679d4db9b08a6183955`
- Release tag: `v1.48.14.15` (created after final validation).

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

- Source SHA-256: `c8ce327a67e1b5465f67abc6dfc9796db931d7f237d020477f4c2fb955e97aa2`
- Commit: `4d0fd8ab8bb4d7b909751393bf08ecbf83ad32f1`

## [V1.48.14.13](../../tree/v1.48.14.13)

### Contemporary release notes

- Version-only HTML update. Experimental rendered SVG comparison; repeatability unresolved in this release.

### Documentation


### Testing

- Prepared regression and stability validation without changing application logic.

### Source changes

- Compared with V1.48.14.12: 1 added/replacement and 1 removed/replaced source lines.

### Version identifiers

- Source SHA-256: `1e748f2738478b58fbf9327a4209af02603c6d8a49fe1b1ec800ac504c67a708`
- Commit: `d96d00f404ebb82b9e9982434f22a20926de539d`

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

- Source SHA-256: `76627c69ef19d0690e05b5c2808a6a6066de4baba822ec4e26f22e8caf8d284e`
- Commit: `3ed98621904ab8c96255804f77c1d79b07196c8e`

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

- Source SHA-256: `701f0e6c9aaa99b4af0f5e2b38792fec483edd6dd04c1672f0021db91a6b6af3`
- Commit: `9aef75550391ca397d884089cea680081e928f7f`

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

- Source SHA-256: `db0ee75b21b1da8802f4d4b489179608253453d3a77ebd1e1b0dbdd94728ffe3`
- Commit: `15905bd0a372649e6de19ac49f1dcf98990da36b`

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

- Source SHA-256: `e6bd339c4624826e33932dcca2935eae3f04fcea90a8f2184cf26500cc68f695`
- Commit: `800759ee04842448e8b6ccb3ad995c8baf0f8513`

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

- Source SHA-256: `34cc7fdb871d868408c90fe7aa8f584ed8d58c8b3c2002c0d96b89f04f7075c5`
- Commit: `6d430884f4dc1138405cb919c6b306cb353de02b`

## [V1.48.14.7](../../tree/v1.48.14.7)

### Contemporary release notes

- Organize developer comments by decisions, debt, rules, limitations and validation. Correct outdated function reference and UI description. Align external documentation; source regression ignores leading documentation and version. No executable change apart from version; extended tests outstanding.

### Documentation

- Reorganized embedded development and architecture guidance.

### Source changes

- Compared with V1.48.14.6: 31 added/replacement and 15 removed/replaced source lines.

### Version identifiers

- Source SHA-256: `b01100280e7e78b58317b93231d269d68bf6b72bce74bc2188e21a2ffb014cd6`
- Commit: `998aa76b7d83cc1e9a858e96746391ebc613bc86`

## [V1.48.14.6](../../tree/v1.48.14.6)

### Contemporary release notes

- Version-only HTML update; archive unchanged V1.48.14.5. Add six test modules, shared browser helpers, runner, installation guide, development rules, architecture and report. Historical animation comparison, compiler API audit, visual regression and extended measurement outstanding.

### Documentation


### Testing

- Introduced the packaged test suite.

### Source changes

- Compared with V1.48.14.5: 1 added/replacement and 1 removed/replaced source lines.

### Version identifiers

- Source SHA-256: `e07b831d2f1466e393717d6113f717a1ed8c121c19251295c7d9d6e2638cba9a`
- Commit: `aa5d8dcca90d97dd729a35efaf17992323b947ba`

## [V1.48.14.5](../../tree/v1.48.14.5)

### Changed

- Established the strict TypeScript technical baseline.

### Source changes

- Compared with V1.48.14.4: 7 added/replacement and 1 removed/replaced source lines.

### Version identifiers

- Source SHA-256: `c434c2dc2cea64e2f8c9ebbb3338cff9b69c0beb28fc0fead56997b5484717ed`
- Commit: `cc3429e4b5dd7143233536a2f6b24e83c3f7355a`

## [V1.48.14.4](../../tree/v1.48.14.4)

### Source changes

- Compared with V1.48.14.3.1: 25 added/replacement and 18 removed/replaced source lines.
- Added functions: `updateFullscreenLabel`, `updatePlaybackLabel`.

### Version identifiers

- Source SHA-256: `349c3b9746700107faf6c144faba20beb85bfee293ba01cc50829b05ba690474`
- Commit: `6b1ccd1da1b3be9f41888b1d915ee7c5d9b80bfe`

## [V1.48.14.3.1](../../tree/v1.48.14.3.1)

### Source changes

- Compared with V1.48.14.3: 67 added/replacement and 51 removed/replaced source lines.

### Version identifiers

- Source SHA-256: `d28441600e052409398e3814c307a7fceecaef0a505bb3659bc06301f988d9f4`
- Commit: `36be5643f536d1fbf3485e8aadc4ebdc8fd17e69`

## [V1.48.14.3](../../tree/v1.48.14.3)

### Source changes

- Compared with V1.48.14.2.1: 53 added/replacement and 34 removed/replaced source lines.
- Changed function declarations: `calculateSheepDesiredSpeed`, `updateSheepRest`.

### Version identifiers

- Source SHA-256: `340b1ff624c830323f24a5e1ffcf0eb0969b71d9b2bab7995232e0a6423a1b98`
- Commit: `e4dca727427d9a413116f41b09f18485efd04044`

## [V1.48.14.2.1](../../tree/v1.48.14.2.1)

### Source changes

- Compared with V1.48.14.2: 18 added/replacement and 16 removed/replaced source lines.

### Version identifiers

- Source SHA-256: `83364e98cd65a7cb3721eb6a260aaefc3f7198abae60aaed639fe5df7b6372e4`
- Commit: `6c449b2c7039a7299e79892fc939a10c6737bd30`

## [V1.48.14.2](../../tree/v1.48.14.2)

### Source changes

- Compared with V1.48.14.1: 19 added/replacement and 10 removed/replaced source lines.
- Added functions: `isMessageKey`.

### Version identifiers

- Source SHA-256: `6ee1a113b5c120a56987265a028dd864aa7e48848b4340f3d4fa6ede1b65099b`
- Commit: `cc7234c2e448c0b0cd1046523d07d22e53112bf2`

## [V1.48.14.1](../../tree/v1.48.14.1)

### Source changes

- Compared with V1.48.14: 41 added/replacement and 28 removed/replaced source lines.
- Added functions: `bindLanguageControls`, `formatPlaybackRate`.

### Version identifiers

- Source SHA-256: `a37690fddf54edaea1977eb89104254ddaef82aab9bae5ce603b06b829f24ca3`
- Commit: `512a75724de4cf3720abe5a1e7d1006f9e6b9f52`

## [V1.48.14](../../tree/v1.48.14)

### Source changes

- Compared with V1.48.13.1: 1 added/replacement and 1 removed/replaced source lines.

### Version identifiers

- Source SHA-256: `7f151921fd8024f5d2f3e89d00be266e69a9bd93c6e8f2ba50c196ae56f2d97f`
- Commit: `1f4a2085e3a9879377f7f7c9ba6ab8255be2a901`

## [V1.48.13.1](../../tree/v1.48.13.1)

### Source changes

- Compared with V1.48.13: 301 added/replacement and 301 removed/replaced source lines.

### Version identifiers

- Source SHA-256: `a158b405ce9fa2fd796d5675110c9036604f5224c74d39fac50bd4a45e168d68`
- Commit: `b52a6d48df763d9748d72e29efb6bb4f38f67078`

## [V1.48.13](../../tree/v1.48.13)

### Source changes

- Compared with V1.48.12: 276 added/replacement and 125 removed/replaced source lines.

### Version identifiers

- Source SHA-256: `5ce88bbd9cc8e478d28a0e0baf5b451faac1d44d33a7b93f8a2bdd6a4ef577dd`
- Commit: `71ae63b33e249726aaa5c45d4dd0e1fa2c72f8a7`

## [V1.48.12](../../tree/v1.48.12)

### Source changes

- Compared with V1.48.11.4: 293 added/replacement and 133 removed/replaced source lines.
- Added functions: `localizeStaticInterface`, `translate`.

### Version identifiers

- Source SHA-256: `66e84e1b2202452a9f68b78d49c073f6832ac3155f8b259fa62cf3c688586467`
- Commit: `64a9b1e5c2e7c0b5e4fbeac3e4f822a2c02bffb2`

## [V1.48.11.4](../../tree/v1.48.11.4)

### Source changes

- Compared with V1.48.11.3.5: 29 added/replacement and 3 removed/replaced source lines.

### Version identifiers

- Source SHA-256: `dec2383570cbc16fe7ffda0a1bcb790ed582542f6f710c2ee048b71b62a01810`
- Commit: `2bd724408ce1bb048d18a950afea9fa7e697075a`

## [V1.48.11.3.5](../../tree/v1.48.11.3.5)

### Source changes

- Compared with V1.48.11.3.4: 23 added/replacement and 14 removed/replaced source lines.

### Version identifiers

- Source SHA-256: `b344828bd8e39b4ff1ca50ebac87515b29af3f8ffc45830e4c98926106c5c807`
- Commit: `cfeeee0bae8c885b05541a6433dbe87b9aa7c99a`

## [V1.48.11.3.4](../../tree/v1.48.11.3.4)

### Source changes

- Compared with V1.48.11.3.3: 16 added/replacement and 5 removed/replaced source lines.

### Version identifiers

- Source SHA-256: `99de1693dfdc7d0bd41ae5a23d8e86bcb72b7adaa355c653fb80376e8f86d517`
- Commit: `cad1e880d09a031e171e50cead0791ad8c7d89f4`

## [V1.48.11.3.3](../../tree/v1.48.11.3.3)

### Source changes

- Compared with V1.48.11.3.2: 13 added/replacement and 10 removed/replaced source lines.

### Version identifiers

- Source SHA-256: `b21d847f4e0d87c6df1fc6ce1e708cf38dcccca96e154fce268f839a98562976`
- Commit: `4134888c0b390e352487dc80fe3f41d6da893e78`

## [V1.48.11.3.2](../../tree/v1.48.11.3.2)

### Source changes

- Compared with V1.48.11.3.1: 16 added/replacement and 8 removed/replaced source lines.

### Version identifiers

- Source SHA-256: `e9c42ee1514483097225585db0035b6f50015d968b1424a5422b38340b84bc3c`
- Commit: `06fb7fd7148656c0633e271d4bdc7533791752be`

## [V1.48.11.3.1](../../tree/v1.48.11.3.1)

### Source changes

- Compared with V1.48.11.3: 151 added/replacement and 31 removed/replaced source lines.
- Added functions: `requireElement`.

### Version identifiers

- Source SHA-256: `d624a3b7bbe9628fc7e84d099a72e6a30b15a729cb8fd4d337b8f71a71eead41`
- Commit: `48b1ba4bcf12f9e643e877f421b21adb0f60d1a2`

## [V1.48.11.3](../../tree/v1.48.11.3)

### Source changes

- Compared with V1.48.11.2: 19 added/replacement and 16 removed/replaced source lines.

### Version identifiers

- Source SHA-256: `8777f43a8412a0c38f7e7ebbdd7b11568305c92a9ad2879168549508273dfa19`
- Commit: `35a74a550ffb8ca4a76994beba01e535954359b6`

## [V1.48.11.2](../../tree/v1.48.11.2)

### Source changes

- Compared with V1.48.11.1: 39 added/replacement and 27 removed/replaced source lines.

### Version identifiers

- Source SHA-256: `e75fa3fc0e23bad7afc05d442b47ca46ad12d136e5ffdfd5649f57e902bb85dd`
- Commit: `59f445ae6caa0a2a5d4fa06f22c834328dfa160f`

## [V1.48.11.1](../../tree/v1.48.11.1)

### Source changes

- Compared with V1.48.11: 25 added/replacement and 17 removed/replaced source lines.

### Version identifiers

- Source SHA-256: `f789c9cbb17904307a4ca2dfd28c847f96666d864b60338b1df5b23c33dcf35e`
- Commit: `9478375bdaa3c912227a6d8b4ac96fecbd046a34`

## [V1.48.11](../../tree/v1.48.11)

### Source changes

- Compared with V1.48.10: 122 added/replacement and 14 removed/replaced source lines.

### Version identifiers

- Source SHA-256: `fd2d929d2d1224faf050c4565273d557a3ad80757c0740fa1699f30438e2138e`
- Commit: `4b1cb09c69d835f83317df29e9204931b204cce2`

## [V1.48.10](../../tree/v1.48.10)

### Source changes

- Compared with V1.48.9: 123 added/replacement and 4 removed/replaced source lines.

### Version identifiers

- Source SHA-256: `a36b67a9a2afab242e6bbc34794a782f22b5ddf5d3fa7a1ea0bb1d057258cb7c`
- Commit: `f71f6abdb4ea38423e386f9c554e069dae3c4f64`

## [V1.48.9](../../tree/v1.48.9)

### Source changes

- Compared with V1.48.8: 158 added/replacement and 4 removed/replaced source lines.

### Version identifiers

- Source SHA-256: `e5c7dc689eaed58ef179f4701a19f126ca6642b2649c54cdcec63a2272688741`
- Commit: `a6c327ecdc18845d3b721410a0479bc2e9feed8e`

## [V1.48.8](../../tree/v1.48.8)

### Source changes

- Compared with V1.48.7: 120 added/replacement and 10 removed/replaced source lines.

### Version identifiers

- Source SHA-256: `d94375ffb4015fc307ae4d7e58740c10a8245255643321fe0f3671f7a9592757`
- Commit: `a90f51cf87edc950f5bff22c8ebb4c3d4919a4d6`

## [V1.48.7](../../tree/v1.48.7)

### Source changes

- Compared with V1.48.6.1: 176 added/replacement and 8 removed/replaced source lines.

### Version identifiers

- Source SHA-256: `5c3326437de3fcede1ac6d4d29f8dbd49f78c2868cb09adce7d724c057d272f4`
- Commit: `f7c9a50acbb885d0cb0389c0494cebfc141602d5`

## [V1.48.6.1](../../tree/v1.48.6.1)

### Source changes

- Compared with V1.48.6: 72 added/replacement and 8 removed/replaced source lines.

### Version identifiers

- Source SHA-256: `4778e702cb4a0a1a61188be25efa59f5511d0d760e63d70481eb495204d96e66`
- Commit: `dc1c14eebc6d940adeb9601a4084af6cc42cbaa5`

## [V1.48.6](../../tree/v1.48.6)

### Source changes

- Compared with V1.48.5: 102 added/replacement and 4 removed/replaced source lines.

### Version identifiers

- Source SHA-256: `c564eaa7f36fbdae944f2429062961bc7115c919bd287ccad4fbda28aba9da95`
- Commit: `64848886b620da4d947074e8ae356aef4aeaa6ca`

## [V1.48.5](../../tree/v1.48.5)

### Source changes

- Compared with V1.48.4.2: 107 added/replacement and 2 removed/replaced source lines.

### Version identifiers

- Source SHA-256: `19b1bb2f0a995fbe713e9313b4b7f36761661b1b10cfa5176741f809120c06f4`
- Commit: `8a439edb614005eccbc9ade06b8694212150e764`

## [V1.48.4.2](../../tree/v1.48.4.2)

### Source changes

- Compared with V1.48.4.1: 128 added/replacement and 7 removed/replaced source lines.

### Version identifiers

- Source SHA-256: `38353d20ec493b1ffae8427f06a4314fcd445f8323ab8a79dffdb95ebf9034e2`
- Commit: `f4633420431185f130cffcbde5349c4b3eade9b6`

## [V1.48.4.1](../../tree/v1.48.4.1)

### Source changes

- Compared with V1.48.4: 146 added/replacement and 5 removed/replaced source lines.

### Version identifiers

- Source SHA-256: `638884ec72258a294c6c53406c3ccab093a84a987e5b0963b264fcdd9b21764c`
- Commit: `a9788c1efc50e7ef4ada5e74d8c0ab6406659ffb`

## [V1.48.4](../../tree/v1.48.4)

### Source changes

- Compared with V1.48.3.1: 108 added/replacement and 3 removed/replaced source lines.
- Changed function declarations: `createActor`.

### Version identifiers

- Source SHA-256: `65cc9b87ab89ecf1449e2b1bdf764173154788a571ec1e43272dbceb1adda211`
- Commit: `2b7c6dfb92517b7460824c0857803d79b6b233c4`

## [V1.48.3.1](../../tree/v1.48.3.1)

### Source changes

- Compared with V1.48.3: 25 added/replacement and 1 removed/replaced source lines.

### Version identifiers

- Source SHA-256: `9642d5b822bae42d1888227b618fd5e41466df1616c4f9b1e547966de2240a67`
- Commit: `6a2cc04d45e1abc880a4bb1562a18950f3a41990`

## [V1.48.3](../../tree/v1.48.3)

### Source changes

- Compared with V1.48.2: 86 added/replacement and 32 removed/replaced source lines.

### Version identifiers

- Source SHA-256: `5131c3170a3f91eb7e80c57d85c521d8442b49ac6944cabdd4960f6066a0a6ed`
- Commit: `81115eed20b399d4fc1d497788e614f77b79fbe1`

## [V1.48.2](../../tree/v1.48.2)

### Source changes

- Compared with V1.48.0: 83 added/replacement and 7 removed/replaced source lines.
- Changed function declarations: `cacheBitmapLayer`, `createActor`, `createBitmapSource`.

### Version identifiers

- Source SHA-256: `a45053fd4b33f84a2225b6e9a22904bb4bfb58c4c9fa128ce54d3d6c48af4f30`
- Commit: `eb42e03ba94b11a434af79c21a435e5d2d9a613b`

## [V1.48.0](../../tree/v1.48.0)

### Source changes

- Compared with V1.47.9.8: 4 added/replacement and 4 removed/replaced source lines.

### Version identifiers

- Source SHA-256: `d5284e19491654515ee8b1af8bf5e08c7a3393abc332dd9edc2dd8ebdab517c8`
- Commit: `c03115c7e244a84a4902c4d30c4f0af5160a6621`

## [V1.47.9.8](../../tree/v1.47.9.8)

### Source changes

- Compared with V1.47.9.7: 20 added/replacement and 16 removed/replaced source lines.
- Changed function declarations: `createCityWindow`.

### Version identifiers

- Source SHA-256: `fdf5fe36ea758fcfe0079b54ab480eb1bd3c5c874e0b7c022116f9f58ac98d63`
- Commit: `03ffb404948c5b2f42ae5367dd9d72c6d5898378`

## [V1.47.9.7](../../tree/v1.47.9.7)

### Source changes

- Compared with V1.47.9.6: 5 added/replacement and 5 removed/replaced source lines.

### Version identifiers

- Source SHA-256: `f7ca17a2f461ee27d24b307e6e298ad8720f35a6f7d0407af15beb678344a241`
- Commit: `329a74d43ec07f34ea0447601b9aede0af0de245`

## [V1.47.9.6](../../tree/v1.47.9.6)

### Source changes

- Compared with V1.47.9.4: 22 added/replacement and 18 removed/replaced source lines.

### Version identifiers

- Source SHA-256: `85a5b2ea1d2503c239e3711da097724abe14972fc982d39f4f6cc65f6f7a6ddf`
- Commit: `ee408664bb2dfed17a453dfd575b53a63cfd57a7`

## [V1.47.9.4](../../tree/v1.47.9.4)

### Source changes

- Compared with V1.47.9.3: 117 added/replacement and 71 removed/replaced source lines.
- Added functions: `collectDashboardStatus`, `createDashboardView`, `getDashboardFpsHistory`, `refreshDashboard`, `renderDashboardChart`, `renderDashboardMetrics`, `renderDashboardSubsystems`.
- Changed function declarations: `formatPerformanceRow`, `renderPerformanceDashboard`.

### Version identifiers

- Source SHA-256: `62ec976539cd7bb89a6fdccb5c06e543462d6ed6dc5f4bfdc5421374af761f11`
- Commit: `7127398d8c39dbbafc08119cdda2221d825003ab`

## [V1.47.9.3](../../tree/v1.47.9.3)

### Source changes

- Compared with V1.47.9.2: 42 added/replacement and 32 removed/replaced source lines.
- Changed function declarations: `selectCategory`, `setPanelVisibility`.

### Version identifiers

- Source SHA-256: `f95833fd39ed09b4c6e6839df8536b72e4bd37eefd563fca492ced867da26810`
- Commit: `e0b5d43b8dcc505828e1d64ac0e36a0ba6e9017f`

## [V1.47.9.2](../../tree/v1.47.9.2)

### Source changes

- Compared with V1.47.9.1: 384 added/replacement and 94 removed/replaced source lines.

### Version identifiers

- Source SHA-256: `48bd9f7191dd447f3d47b05aeddf077edfea5c905f65410bc5e32c8ae3fbd311`
- Commit: `fde543244fedb7612d624e5c136ed80405e5b46b`

## [V1.47.9.1](../../tree/v1.47.9.1)

### Source changes

- Compared with V1.47.8.6: 93 added/replacement and 54 removed/replaced source lines.

### Version identifiers

- Source SHA-256: `584e8df840b2301854b9399e5eea21d79bb87f9206cc0c0b944e79ea938f7312`
- Commit: `518078a6c91b66c6c5bbb5c384b97611e6ff7f35`

## [V1.47.8.6](../../tree/v1.47.8.6)

### Source changes

- Compared with V1.47.8.5: 10 added/replacement and 5 removed/replaced source lines.

### Version identifiers

- Source SHA-256: `454bc2057e4fe1fb36d5766a644b3b164b46fdfae650ef13e1ed941239e14fbc`
- Commit: `9949355f78636cf9cd14f392a72ea285cf20de40`

## [V1.47.8.5](../../tree/v1.47.8.5)

### Source changes

- Compared with V1.47.8.4: 50 added/replacement and 32 removed/replaced source lines.

### Version identifiers

- Source SHA-256: `3518c1306eb2e70ddfbca8231ffe53e1a05985de0e6cdcd3a2a7a0809ecf7bd4`
- Commit: `f6f6847d71143ad0a0cc5e845aaf230f1f01761e`

## [V1.47.8.4](../../tree/v1.47.8.4)

### Source changes

- Compared with V1.47.8.3: 16 added/replacement and 20 removed/replaced source lines.

### Version identifiers

- Source SHA-256: `d3b0d7a6230d61cc03a1eeeb90dc08223c256093e87f9edf63a948904f007567`
- Commit: `9a34209c311056f64630d13bc3b841dbdda68359`

## [V1.47.8.3](../../tree/v1.47.8.3)

### Source changes

- Compared with V1.47.8.2: 91 added/replacement and 39 removed/replaced source lines.
- Added functions: `formatMeasurement`.

### Version identifiers

- Source SHA-256: `98af81984663e5c9dda27fbf48e0c4b3bc96334f9dfb3e581e17394cc87d0f4b`
- Commit: `1036e58e19e8190478772883e3b43d0fdfcf23d4`

## [V1.47.8.2](../../tree/v1.47.8.2)

### Source changes

- Compared with V1.47.8: 60 added/replacement and 42 removed/replaced source lines.
- Added functions: `startLongTaskObservation`, `stopLongTaskObservation`.

### Version identifiers

- Source SHA-256: `d11a856a49a96827238917c3dbcbee8e49299651de0a523e90ea8dd4964d1de8`
- Commit: `6478f7e44c1df6f81ab7954e327f3dd4a23c01cc`

## [V1.47.8](../../tree/v1.47.8)

### Source changes

- Compared with V1.47.7: 33 added/replacement and 26 removed/replaced source lines.
- Changed function declarations: `selectCategory`.

### Version identifiers

- Source SHA-256: `a2b3267825e12659096156a28ce8a4a14081dcb6a1f7f648e310ed40f6ca275c`
- Commit: `e0b7e79a49e694394dcdc7e2ef35f9d7a504fd41`

## [V1.47.7](../../tree/v1.47.7)

### Source changes

- Compared with V1.47.6: 25 added/replacement and 15 removed/replaced source lines.

### Version identifiers

- Source SHA-256: `e25d86fe582dcac1d78c9a30ad5a3d526eccfe6abe1befd40983958aca988ba7`
- Commit: `98c1b42620a7344daa6b9d02457a424ece79781d`

## [V1.47.6](../../tree/v1.47.6)

### Source changes

- Compared with V1.47.5: 87 added/replacement and 12 removed/replaced source lines.
- Added functions: `bindWorkspaceControls`, `selectCategory`, `setPanelVisibility`.

### Version identifiers

- Source SHA-256: `1b2bf166fe2af2234ef8ac834c261a9c237a10b587f0c005f99469fbbb8eb888`
- Commit: `c0386bde2c66b6e7c318e125f983c78c9ffec758`

## [V1.47.5](../../tree/v1.47.5)

### Source changes

- Compared with V1.47.4.1: 92 added/replacement and 5 removed/replaced source lines.
- Added functions: `renderPerformanceDashboard`.

### Version identifiers

- Source SHA-256: `6225944b06f89d5e36b3ed76124e25f818d5ef3b825cfea67695a15d072c0c46`
- Commit: `f419bed2eb6a50dad33d4b2a3876c39200441503`

## [V1.47.4.1](../../tree/v1.47.4.1)

### Source changes

- Compared with V1.47.4: 30 added/replacement and 2 removed/replaced source lines.

### Version identifiers

- Source SHA-256: `6d2c2cc3485877f0593439d680fb35c7006ebfde3934083c4469df69281f5295`
- Commit: `a85e6261571053ad932e3c10ec741265b114678c`

## [V1.47.4](../../tree/v1.47.4)

### Source changes

- Compared with V1.47.3: 52 added/replacement and 27 removed/replaced source lines.

### Version identifiers

- Source SHA-256: `4d2b1a296b92c5466e0ca8a690ff690a618e11d99e2dd3b335ae51427bba9382`
- Commit: `a6a5c74041594106cbad1c339ab014432c728d5c`

## [V1.47.3](../../tree/v1.47.3)

### Source changes

- Compared with V1.47.2: 134 added/replacement and 116 removed/replaced source lines.

### Version identifiers

- Source SHA-256: `884b7cfc327e9474eef6d66c08648ed8a7fa58b76ab3ea3f12d5bf8557ef6fbb`
- Commit: `e205570f503df88e9df484673d6fadc6931e4579`

## [V1.47.2](../../tree/v1.47.2)

### Source changes

- Compared with V1.47.1: 68 added/replacement and 85 removed/replaced source lines.

### Version identifiers

- Source SHA-256: `7995a04b27268e3528f37b6095c68c07538f724014a52683b0c340a203df7aa5`
- Commit: `57c8a7d943be9b13ce3dbfcf7c0d50b7fbf99ead`

## [V1.47.1](../../tree/v1.47.1)

### Source changes

- Compared with V1.47.0: 90 added/replacement and 96 removed/replaced source lines.

### Version identifiers

- Source SHA-256: `b9396fe7b11b9409fe70d3f3cbfc2b648b7f3ccbd2b071cb5bb0b2df166f51fc`
- Commit: `c65691cfd608883540843592f3cda2ea68bbd3b9`

## [V1.47.0](../../tree/v1.47.0)

### Source changes

- Compared with V1.46.127.2: 14 added/replacement and 1 removed/replaced source lines.

### Version identifiers

- Source SHA-256: `614b25ed82e2bfb34aaa5273c897a6e35f785928778a907155816db77bf9b990`
- Commit: `2243573a2a334a6444c2477eac1b2dcabe43dc92`

## [V1.46.127.2](../../tree/v1.46.127.2)

### Source changes

- Compared with V1.46.127.1: 56 added/replacement and 49 removed/replaced source lines.
- Added functions: `formatPerformanceRow`.
- Removed functions: `displayPerformanceRow`.
- Changed function declarations: `createActor`.

### Version identifiers

- Source SHA-256: `905fdeb13f81c28514acc7e530877ee8941ebd7690c77beee73f4fcca0696cae`
- Commit: `df26588ec4beeaec67d623e3ae282c580c9ab984`

## [V1.46.127.1](../../tree/v1.46.127.1)

### Source changes

- Compared with V1.46.127: 58 added/replacement and 58 removed/replaced source lines.
- Changed function declarations: `advanceFrameDeadline`, `consumeScheduledUpdate`, `drawSheepLeg`, `transformBodyPart`.

### Version identifiers

- Source SHA-256: `07f6f511e48f5cdc3c71a37d808cb66193a842720c375da075e98f850a53f700`
- Commit: `86808a133522ef43536047649514f2f348a23895`

## [V1.46.127](../../tree/v1.46.127)

### Source changes

- Compared with V1.46.126.5: 1 added/replacement and 1 removed/replaced source lines.

### Version identifiers

- Source SHA-256: `65543e13f1dadf11cc44890186fa5a81815e644c22e81c6f2ba6204057be1148`
- Commit: `e5029005f73a0cc4d24938c16f6bff20f054ba57`

## [V1.46.126.5](../../tree/v1.46.126.5)

### Source changes

- Compared with V1.46.126.4: 47 added/replacement and 24 removed/replaced source lines.
- Changed function declarations: `cacheBitmapLayer`, `createAngelArms`, `createAngelClothing`, `createBitmapSource`.

### Version identifiers

- Source SHA-256: `13dcd9ac3068a8e517dee0ac93620cdbae84f25f3b0a2f41956cde2ba7049d0f`
- Commit: `14182088c73447d1dee6c817ae711c824cd3abe8`

## [V1.46.126.4](../../tree/v1.46.126.4)

### Source changes

- Compared with V1.46.126.3: 24 added/replacement and 7 removed/replaced source lines.

### Version identifiers

- Source SHA-256: `8f807375887a2c03aee1a59802266f60e418a6f667620b44850baad6ca33ed73`
- Commit: `b817662eb1be1891a32f874d1caa58762733c464`

## [V1.46.126.3](../../tree/v1.46.126.3)

### Source changes

- Compared with V1.46.126.2: 249 added/replacement and 163 removed/replaced source lines.

### Version identifiers

- Source SHA-256: `54e085d77ea59cd3ab69a71bca5d474f2a02348db3edb163febd3cb75361dbe0`
- Commit: `843144268d5f751814e82e68d88a642e9f07aca7`

## [V1.46.126.2](../../tree/v1.46.126.2)

### Source changes

- Compared with V1.46.126.1: 55 added/replacement and 37 removed/replaced source lines.
- Changed function declarations: `cacheBitmapLayer`, `createBitmapSource`.

### Version identifiers

- Source SHA-256: `30ffc3cef3b01a69903962480e4298cdd71f336ec6f6d8e194f84389ca95ea04`
- Commit: `75a5252038679452c8521454f8f9513074b93355`

## [V1.46.126.1](../../tree/v1.46.126.1)

### Source changes

- Compared with V1.46.126: 52 added/replacement and 16 removed/replaced source lines.

### Version identifiers

- Source SHA-256: `75ed0bfd4b9ac9d28e60e9500077232d1d78b25eed22b8f510feff218f05e42d`
- Commit: `df2c77c9d358b5a268c41c0349b71e33a42589d7`

## [V1.46.126](../../tree/v1.46.126)

### Source changes

- Compared with V1.46.125.1: 1 added/replacement and 1 removed/replaced source lines.

### Version identifiers

- Source SHA-256: `3e85c91fa8d0965578d9ed5acc4b4e4d062bff4256442d5822676f5393be36a8`
- Commit: `04475030e42cff7491feef87c0e4c96b88cf713a`

## [V1.46.125.1](../../tree/v1.46.125.1)

### Source changes

- Compared with V1.46.125: 44 added/replacement and 24 removed/replaced source lines.

### Version identifiers

- Source SHA-256: `460b0dd5b08697511f9e1dd1ea5984c75ac5b3b725e2ba2232443ca46def0a2a`
- Commit: `f01945c322b93a7850af626bdf2441a069ce832e`

## [V1.46.125](../../tree/v1.46.125)

### Source changes

- Compared with V1.46.124: 47 added/replacement and 22 removed/replaced source lines.
- Added functions: `calculateCaravanGroundY`.

### Version identifiers

- Source SHA-256: `a71f66ca4db24bde20ab601c6db03336b5ca2a37f7b018a48d1327701a1dcbc6`
- Commit: `f30fae656bc44442b52b7ea869ffdea09c046ca2`

## [V1.46.124](../../tree/v1.46.124)

### Source changes

- Compared with V1.46.123: 72 added/replacement and 59 removed/replaced source lines.
- Changed function declarations: `countUpdate`, `getInteractionEnvelope`, `updateSimulationClock`.

### Version identifiers

- Source SHA-256: `71766736f1c7fdde04ff8751b6008b7acb8789db87ca6632e028209b3f0e1894`
- Commit: `bddaa08498d3b0bd0fad6a6deb2d909bde57db8c`

## [V1.46.123](../../tree/v1.46.123)

### Source changes

- Compared with V1.46.122: 88 added/replacement and 61 removed/replaced source lines.
- Changed function declarations: `getWindStrengthAtPosition`.

### Version identifiers

- Source SHA-256: `c0825da1a48e9da6d71927fdf7877a4d5bd5e4a104a9eaffb472254ef2f5a925`
- Commit: `4444ca9852087af9fe06a12ccbbd46592ccca628`

## [V1.46.122](../../tree/v1.46.122)

### Source changes

- Compared with V1.46.121.2: 44 added/replacement and 27 removed/replaced source lines.
- Changed function declarations: `updateActorColorMatrix`, `updateActorShadows`.

### Version identifiers

- Source SHA-256: `25d5f56fc24bec9f804827fa131f1787955fd83f54ff4ad480867403f610efb1`
- Commit: `d4f0f3bb3be114ca6caa3a19253d848877a51b66`

## [V1.46.121.2](../../tree/v1.46.121.2)

### Source changes

- Compared with V1.46.121.1: 114 added/replacement and 82 removed/replaced source lines.

### Version identifiers

- Source SHA-256: `2e35a7fe8fe5dc7bfa2af798523583bbb443873665a1b583fc2763f49206feca`
- Commit: `80744134e3f1cf58166e9a3165c682f175a95414`

## [V1.46.121.1](../../tree/v1.46.121.1)

### Source changes

- Compared with V1.46.121: 99 added/replacement and 86 removed/replaced source lines.
- Changed function declarations: `updateActorSecondaryPose`, `updateAnimalDetailPose`.

### Version identifiers

- Source SHA-256: `70b45c9dd89435415c4e1f16dec9ee0f95b241f762f3fea62335d18893b65fb9`
- Commit: `70cea5e464d5c140648f342677f38b2ea744a772`

## [V1.46.121](../../tree/v1.46.121)

### Source changes

- Compared with V1.46.120: 92 added/replacement and 56 removed/replaced source lines.
- Added functions: `calculateShepherdStrideOffset`.

### Version identifiers

- Source SHA-256: `8b04b75325aae01ffead3e0c9d222c7371887f5af5c8c6795cc470e32fabfbae`
- Commit: `6c63a04c2128eca8827c9a9f69c2536bb5532bcb`

## [V1.46.120](../../tree/v1.46.120)

### Source changes

- Compared with V1.46.119: 59 added/replacement and 30 removed/replaced source lines.

### Version identifiers

- Source SHA-256: `15a16d05ca7e45cf77448eb99648536e01fe387192072176c256b172e5d19a84`
- Commit: `fb6667d038e69f3fd6c9ffc8d45a5dada2b2e249`

## [V1.46.119](../../tree/v1.46.119)

### Source changes

- Compared with V1.46.118: 1 added/replacement and 1 removed/replaced source lines.

### Version identifiers

- Source SHA-256: `d1c53b16c84957f5640387a120cfb8dcda19dac205f59573c7be5e4055650269`
- Commit: `75d396b665d90e5138d554222f02ca83f645d133`

## [V1.46.118](../../tree/v1.46.118)

### Source changes

- Compared with V1.46.117: 38 added/replacement and 1 removed/replaced source lines.

### Version identifiers

- Source SHA-256: `711214dec89dfac40d7754523e837ad2fac49bf048fb3998e9bdb9ea14cfff7f`
- Commit: `cd1ef2da239c554b344d202ee6d51549d74ddad1`

## [V1.46.117](../../tree/v1.46.117)

### Source changes

- Compared with V1.46.116.1: 21 added/replacement and 5 removed/replaced source lines.

### Version identifiers

- Source SHA-256: `c356dcfeb44d7db8536b03a4c9e0011dbe9e76ef8f09c961f78c91ab0ca80ba4`
- Commit: `4a017173211b33f821e2e279605b71d632b9b873`

## [V1.46.116.1](../../tree/v1.46.116.1)

### Source changes

- Compared with V1.46.116: 210 added/replacement and 210 removed/replaced source lines.
- Added functions: `createFurTexture`.
- Removed functions: `fur`.

### Version identifiers

- Source SHA-256: `c472bd20abd2f2a9dd64bbb80a3eac29c8446755ed3b460d9c94100d3849b073`
- Commit: `492504135b8c5ce9f4d062094043c12a9e1c6c49`

## [V1.46.116](../../tree/v1.46.116)

### Source changes

- Compared with V1.46.115: 27 added/replacement and 27 removed/replaced source lines.

### Version identifiers

- Source SHA-256: `68214abdc7be611073185267d1ddc43a6d1e6096ac17811772ecd3be124a8ee9`
- Commit: `9c13d1969eb40f72c0513fe0975c07229fc6ed2b`

## [V1.46.115](../../tree/v1.46.115)

### Source changes

- Compared with V1.46.114: 77 added/replacement and 89 removed/replaced source lines.

### Version identifiers

- Source SHA-256: `0b6e9bfd00765c930ca423ed8f067c6b4ce3b028b81e7392ff4e625df0da664e`
- Commit: `eaf4b533758624e98a78ac0b4e35b0308bd92c41`

## [V1.46.114](../../tree/v1.46.114)

### Source changes

- Compared with V1.46.113: 50 added/replacement and 1 removed/replaced source lines.

### Version identifiers

- Source SHA-256: `04db1fbc5070a94d2b3f46532dac4eb0d6490258887e7824fc29ae5e18930b02`
- Commit: `77f4d0f6da087e1765e48f68c683348254634f66`

## [V1.46.113](../../tree/v1.46.113)

### Source changes

- Compared with V1.46.112: 1 added/replacement and 1 removed/replaced source lines.

### Version identifiers

- Source SHA-256: `60f1d943eba63e62134abddc7ef8b8acd15cceca81845a84976e744fb73cd610`
- Commit: `8bf3bc565c47207dbaa75aa98082d25e115e730e`

## [V1.46.112](../../tree/v1.46.112)

### Source changes

- Compared with V1.46.111: 4 added/replacement and 1 removed/replaced source lines.

### Version identifiers

- Source SHA-256: `25eb38b88d08b60133340fdaa3f8d24f017f54ec059d547070baac9d5c0ae3de`
- Commit: `eb3340345d0f9ee59e46a0b2e231e26f95ed8a77`

## [V1.46.111](../../tree/v1.46.111)

### Source changes

- Compared with V1.46.110: 5 added/replacement and 1 removed/replaced source lines.

### Version identifiers

- Source SHA-256: `47230385c136b70cc2413c8c0f7bb3c38c042cc947de73e01f49a04c5415bd49`
- Commit: `21771a109c20d5dc62ad630860700266f7e0c850`

## [V1.46.110](../../tree/v1.46.110)

### Source changes

- Compared with V1.46.109.1: 1 added/replacement and 1 removed/replaced source lines.

### Version identifiers

- Source SHA-256: `d9ae96e5ab837745539b254fb3e8e07a8f435137319df85e9f2dec4a5e525059`
- Commit: `bb5a09a02658707de155c29d935420994558e2f5`

## [V1.46.109.1](../../tree/v1.46.109.1)

### Source changes

- Compared with V1.46.109: 2 added/replacement and 2 removed/replaced source lines.

### Version identifiers

- Source SHA-256: `d3617d4165bfe04ff55a259744819832f609f31326107f195228be492f702cb9`
- Commit: `9dc7c86be5684e1f169f921d0c2079d1a58c0800`

## [V1.46.109](../../tree/v1.46.109)

### Source changes

- Compared with V1.46.108: 96 added/replacement and 86 removed/replaced source lines.
- Added functions: `initializeLightingDefinitions`.
- Changed function declarations: `initializeActorLighting`, `updateLanternGroundGlow`.

### Version identifiers

- Source SHA-256: `03ccaac95934b787cd9c2a6e7cf66974cb605ea1e8bc5e62e14cbab38a805069`
- Commit: `01d8f6056f02f5b2a10fc40b4fceb7a9c6c68cbc`

## [V1.46.108](../../tree/v1.46.108)

### Source changes

- Compared with V1.46.107: 41 added/replacement and 25 removed/replaced source lines.
- Added functions: `collectPerformanceRow`, `displayPerformanceRow`, `storePerformanceRow`, `updateWalkingHerdActorPose`.

### Version identifiers

- Source SHA-256: `7f340e578793c582708112f957ccb8092988c1a2c991280ebaccfea66ac8f6a7`
- Commit: `417cd7baacdd330bbb5bd9d9b6128169e681f91c`

## [V1.46.107](../../tree/v1.46.107)

### Source changes

- Compared with V1.46.106: 46 added/replacement and 33 removed/replaced source lines.
- Added functions: `calculateSheepDesiredSpeed`, `scheduleNextMeteor`, `startMeteor`, `updateSheepRest`.

### Version identifiers

- Source SHA-256: `b0a1e137956d2d96c0c524743257e20fb4c8642018f5f746849adaee457a2776`
- Commit: `3c75b5dc4f8165a6f0d005eb5d69c10ca67c97cf`

## [V1.46.106](../../tree/v1.46.106)

### Source changes

- Compared with V1.46.105: 1 added/replacement and 1 removed/replaced source lines.

### Version identifiers

- Source SHA-256: `cc4dc06039a4f1c9dd2f6e72e65a307bf5ed916c36f5fdf9eca1f11c6ac5e9a7`
- Commit: `2cede54556b12a3821522a1294013b9c8e69428a`

## [V1.46.105](../../tree/v1.46.105)

### Source changes

- Compared with V1.46.104: 1 added/replacement and 1 removed/replaced source lines.

### Version identifiers

- Source SHA-256: `aa9c56a7ed9713e9f584d0c128daa90223553b1ec826bc38d40bd6f23abe7f00`
- Commit: `b59ac3d6db2355e93d9eff5ace218e3e5add620f`

## [V1.46.104](../../tree/v1.46.104)

### Source changes

- Compared with V1.46.103: 26 added/replacement and 30 removed/replaced source lines.
- Changed function declarations: `createArticulatedLeg`, `createCityHouse`, `createCityWindow`, `createFallbackHumanBody`, `createMasonryTexture`, `createOxHead`, `drawFleece`, `fur`.

### Version identifiers

- Source SHA-256: `a791ce3636cca88a0abb0436042743be1bac1aa7573dd710e18e324c69f43b59`
- Commit: `1836c81dcdbce56c7b16725874b7b23dab5200fb`

## [V1.46.103](../../tree/v1.46.103)

### Source changes

- Compared with V1.46.102: 119 added/replacement and 91 removed/replaced source lines.
- Added functions: `createTerrainAndRoadTextures`, `drawForegroundTufts`, `drawGroundCover`, `drawGroundLightAndGrain`, `drawRoadGrain`, `drawRoadSurface`, `drawRoadVerge`, `drawVegetationIslands`.

### Version identifiers

- Source SHA-256: `de464581319ac626013b4c72a074e1f3cf7d4e02704252875c3cce099fca013e`
- Commit: `87b54a7c2a6f5dce4f7b1a96505b5b84f1c156c5`

## [V1.46.102](../../tree/v1.46.102)

### Source changes

- Compared with V1.46.101: 132 added/replacement and 120 removed/replaced source lines.
- Added functions: `createFallbackHumanBody`, `createFallbackHumanHead`, `createGenericAnimalBody`, `createGenericAnimalHead`.
- Changed function declarations: `createAnimalFigure`, `createHumanFigure`.

### Version identifiers

- Source SHA-256: `ca67085dbfacfbd492a20be0f52bd5aa05be0f577789e9dd6732bab5e11677e7`
- Commit: `063ece34baa42f4f0dcb84372c35d1be41b25f3b`

## [V1.46.101](../../tree/v1.46.101)

### Source changes

- Compared with V1.46.100: 26 added/replacement and 18 removed/replaced source lines.
- Added functions: `updateActorLightingFilter`, `updateActorShadows`.
- Changed function declarations: `updateActorLighting`.

### Version identifiers

- Source SHA-256: `d52d68d4f8c6c508c7d4e5ac1d1a4305d76eb974b75d89991be9cf9186771c5d`
- Commit: `03f340294d28116a5f2ef8cc25133212ccf45c9b`

## [V1.46.100](../../tree/v1.46.100)

### Source changes

- Compared with V1.46.99: 43 added/replacement and 31 removed/replaced source lines.
- Added functions: `updateActorSecondaryPose`, `updateAnimalDetailPose`, `updateShepherdLegPose`, `updateShepherdStaffPose`.
- Changed function declarations: `renderActor`, `updateShepherdPose`.

### Version identifiers

- Source SHA-256: `b7678110b28c85ae5d252e577560c2443902aa7c7e8723a9ccb9db8511e4aa1a`
- Commit: `9d8c3dfad823b296377e15e958d0db525ddffc41`

## [V1.46.99](../../tree/v1.46.99)

### Source changes

- Compared with V1.46.98: 4 added/replacement and 3 removed/replaced source lines.

### Version identifiers

- Source SHA-256: `353799267e9db8d7f603f65d0e6bdc1286ed17b22513a880feee74e98d9d92d7`
- Commit: `93f2ef46e0c47041f07054871572990a22567c67`

## [V1.46.98](../../tree/v1.46.98)

### Source changes

- Compared with V1.46.97: 1 added/replacement and 1 removed/replaced source lines.

### Version identifiers

- Source SHA-256: `2bb224ac99cc6cd71c7419f56b772250a552d78779b0565ab5a273742356686e`
- Commit: `ece20a29849940e5bf9910e3649cd8c2afb6332d`

## [V1.46.97](../../tree/v1.46.97)

### Source changes

- Compared with V1.46.96: 278 added/replacement and 43 removed/replaced source lines.

### Version identifiers

- Source SHA-256: `14fdcd1e84d33bc9adac8448a667cae382f1436ce94d427bec6118e989536121`
- Commit: `5dc3142efdda80eebb51e4fe5a536ec7c40dd7b6`

## [V1.46.96](../../tree/v1.46.96)

### Source changes

- Compared with V1.46.95: 21 added/replacement and 13 removed/replaced source lines.

### Version identifiers

- Source SHA-256: `534e629a2b15d0b0050fed12c79789d3d4b2141c4be4bd3fc476621e53535b79`
- Commit: `72bd1e87a7889611544d5333b88dacaffe040be9`

## [V1.46.95](../../tree/v1.46.95)

### Source changes

- Compared with V1.46.94: 39 added/replacement and 20 removed/replaced source lines.
- Added functions: `bindBitmapCacheControls`, `bindControls`, `bindInteractionControls`, `bindWeatherControls`, `exportPerformanceCsv`, `handleManualDustDevil`, `handleManualWindGust`, `handlePerformanceToggle`, `handleSteadyWindChange`, `startSelectedInteraction`.

### Version identifiers

- Source SHA-256: `06c098a42af944d4eb30d6ae9fff474a740189617624df326dd072c15b76fe3e`
- Commit: `31d21c259de887da5781bb73176aba9614dc1587`

## [V1.46.94](../../tree/v1.46.94)

### Source changes

- Compared with V1.46.93: 17 added/replacement and 13 removed/replaced source lines.
- Added functions: `calculateLightFlicker`.

### Version identifiers

- Source SHA-256: `d3698bdab5dbe9f1a7940a711c5038936e5d02b9bb3ef1c8333d6e79861f52ba`
- Commit: `9533341cabc70c1d20698d9b8de01fdbdf518cc6`

## [V1.46.93](../../tree/v1.46.93)

### Source changes

- Compared with V1.46.92: 70 added/replacement and 64 removed/replaced source lines.
- Added functions: `calculateRoadYAtSceneX`, `smoothShadowProgress`.
- Removed functions: `getRoadY`, `smoothShadow`.
- Changed function declarations: `advanceFrameDeadline`, `animationFrame`, `runAnimationFrame`.

### Version identifiers

- Source SHA-256: `be5be1f848146fa7ae324f730cc0d4989117778b88f929e344014196848a861d`
- Commit: `bc0bd90ca106cf124b728fdbda661bfe5bab8675`

## [V1.46.92](../../tree/v1.46.92)

### Source changes

- Compared with V1.46.91: 136 added/replacement and 116 removed/replaced source lines.
- Added functions: `calculateLampInfluence`, `consumeScheduledUpdate`, `createAnimalFigure`, `createCityWindow`, `createHumanFigure`, `createRoundedStrokePath`, `getActorBaseShadowRadius`, `getOrCreateWindMetadata`.
- Removed functions: `buildAnimalFigure`, `buildHumanFigure`, `cityWindow`, `faceLine`, `getActorShadowRadius`, `getLampInfluence`, `getWindMetadata`, `isUpdateDue`.

### Version identifiers

- Source SHA-256: `4a2a7a96c9c776c952d5b5e9c908e6ed7c1102e8bda06f0f03c6200463b3c700`
- Commit: `b5ac47e8bb814d21ba1277143e5d7ce1fb91c83a`

## [V1.46.91](../../tree/v1.46.91)

### Source changes

- Compared with V1.46.90: 584 added/replacement and 199 removed/replaced source lines.
- Added functions: `getActorShadowRadius`.

### Version identifiers

- Source SHA-256: `e16ddb456ecbe48fc3e2ee851e3b52e06d6fb10df9dca90443603b0b916ace12`
- Commit: `d6f03fb2d05491a70ce41d3c871a35cf35151540`

## [V1.46.90](../../tree/v1.46.90)

### Source changes

- Compared with V1.46.89: 40 added/replacement and 37 removed/replaced source lines.

### Version identifiers

- Source SHA-256: `5e7a7e7f7792e8b19a7b7aa26709ece57c5bb03ac60aa5915162d89e11aa6763`
- Commit: `f30dead5992cb137bb61534228fef7a7a9278bf1`

## [V1.46.89](../../tree/v1.46.89)

### Source changes

- Compared with V1.46.88: 94 added/replacement and 88 removed/replaced source lines.

### Version identifiers

- Source SHA-256: `e9a661447be1309c882944e3b258f9e78af15ea4fbe24c91c34609576d57c2f1`
- Commit: `e5b2c8e4d7ea67a587dee75bf1fdf1df4420ecf9`

## [V1.46.88](../../tree/v1.46.88)

### Source changes

- Compared with V1.46.87: 1 added/replacement and 1 removed/replaced source lines.

### Version identifiers

- Source SHA-256: `9354623aa90f8d7528809c5ee1f976fbfdb37a2768efa12c6b88b1219e81fb63`
- Commit: `24c94426dff5c22de29a10d0e67e28589c65b145`

## [V1.46.87](../../tree/v1.46.87)

### Source changes

- Compared with V1.46.86: 62 added/replacement and 46 removed/replaced source lines.
- Added functions: `createSeededRandom`, `nextSeededRandom`, `selectRandomSource`.

### Version identifiers

- Source SHA-256: `02af9f3810058aace87f9764e56ecec8546faed490b958ef14b06b9bc77bdc54`
- Commit: `561b7bc3996c7ba41c1bec8fdb78d624e1b6d64b`

## [V1.46.86](../../tree/v1.46.86)

### Source changes

- Compared with V1.46.85: 64 added/replacement and 132 removed/replaced source lines.
- Added functions: `initializeApplication`.
- Removed functions: `groupDeveloperControls`.

### Version identifiers

- Source SHA-256: `28b801defc2dbf4e002cd5c0b769db2b6d9556528e7fd581759e26f034c4762f`
- Commit: `35cd7506f8a32cb88da7b0b627f77c41b3cec38b`

## [V1.46.85](../../tree/v1.46.85)

### Source changes

- Compared with V1.46.84: 54 added/replacement and 46 removed/replaced source lines.
- Added functions: `renderStationaryActor`, `renderWalkingActor`.
- Changed function declarations: `createArticulatedLeg`, `createStyledPathDrawer`, `updateActorLighting`, `updateAmbientEffects`, `updateSky`.

### Version identifiers

- Source SHA-256: `51e9bbba3050051e01933f3211b164cfb42512e6bebf957aec8f9a4b5b383918`
- Commit: `6e456d041b3cbfc59b9d4416fca10553013098cb`

## [V1.46.84](../../tree/v1.46.84)

### Source changes

- Compared with V1.46.83: 77 added/replacement and 57 removed/replaced source lines.
- Added functions: `countUpdate`.
- Changed function declarations: `getLightFlicker`, `isUpdateDue`.

### Version identifiers

- Source SHA-256: `1a43768e5dc4137c87bbf6a2dc8de1cf9312b38c5dd912ca64eba5eabb5b9dc2`
- Commit: `cc6d1880c6f724243f1380b1d619078f181a41eb`

## [V1.46.83](../../tree/v1.46.83)

### Source changes

- Compared with V1.46.82: 135 added/replacement and 103 removed/replaced source lines.
- Changed function declarations: `advanceFrameDeadline`, `flushPoseTransforms`.

### Version identifiers

- Source SHA-256: `dfdbbd7900d7ff6b23e0fdb01b3d2b6c91556ead75a58fdb77f390f6a5fd1244`
- Commit: `4695f1c55539b6cb69e905611c00f03f5d5412e0`

## [V1.46.82](../../tree/v1.46.82)

### Source changes

- Compared with V1.46.81: 178 added/replacement and 148 removed/replaced source lines.
- Added functions: `cacheBitmapLayer`, `createHerdLeaderLantern`, `updateActorColorMatrix`, `updateDonkeyInteractionPose`, `updateInfantInteractionPose`, `updateJosephInteractionPose`, `updateMaryInteractionPose`, `updateOxInteractionPose`, `updateRestingLambInteractionPose`.
- Changed function declarations: `updateActorLighting`.

### Version identifiers

- Source SHA-256: `b3d8139e0ab0f947514324919432662cca63c724286447d201048576c9e16e34`
- Commit: `7e233ad88e785e43552d3d507beb9cf093f9a62b`

## [V1.46.81](../../tree/v1.46.81)

### Source changes

- Compared with V1.46.80: 57 added/replacement and 34 removed/replaced source lines.
- Added functions: `advanceFrameDeadline`, `initializeActorLighting`, `recycleHerdActors`, `updateAngelPoses`, `updateIlluminatedDust`, `updateSaintNimbusVisibility`.
- Changed function declarations: `createShepherdGroup`, `updateAngelsAndDust`.

### Version identifiers

- Source SHA-256: `6ade7dcb8cd4d171cdf440ef7b456f8ed7b0fc63bd17fb12f66c9fb7f48a6a18`
- Commit: `e2b8034dd53d2b2e51a362c64f74d605a559501e`

## [V1.46.80](../../tree/v1.46.80)

### Source changes

- Compared with V1.46.79: 78 added/replacement and 60 removed/replaced source lines.

### Version identifiers

- Source SHA-256: `a7e884919e43fba798049c592f5fbb0c66ebfeed86030b6bba30cd00ee50d81b`
- Commit: `26c7858b9283aface9e35bb2e3daa24d36de9408`

## [V1.46.79](../../tree/v1.46.79)

### Source changes

- Compared with V1.46.78: 148 added/replacement and 148 removed/replaced source lines.
- Added functions: `collectSvgDependencies`.
- Removed functions: `refs`.
- Changed function declarations: `createAngelArms`, `createAngelClothing`, `recordPerformanceSample`, `rock`, `tree`, `tuft`.

### Version identifiers

- Source SHA-256: `f9c313d9926375efa6bfe50acac1904ee9e475b3cd1ac233956707c764aed194`
- Commit: `6eb7a631a2a016a05e159f212ae7297d07220d90`

## [V1.46.78](../../tree/v1.46.78)

### Source changes

- Compared with V1.46.77: 300 added/replacement and 300 removed/replaced source lines.
- Added functions: `drawSheepPath`.
- Removed functions: `P`.
- Changed function declarations: `cityWindow`, `createAngel`, `createDonkey`, `createDonkeyHead`, `createGrazingSheep`, `createLamp`, `createOxHead`, `createRestingLamb`, `createWalkingSheep`, `drawFloorPath`, `drawTimber`, `getHerdPoolKey`, `getWindMetadata`, `renderActor`, `smoothShadow`, `updateActorLighting`, `updateBabyPose`, `updateCaravanPose`.

### Version identifiers

- Source SHA-256: `31780b67469d4da7b49922d6000e33227a15d1ea42a3912ad2e438e434cd5736`
- Commit: `e435726c065b665e58f242781897632d1991b0eb`

## [V1.46.77](../../tree/v1.46.77)

### Source changes

- Compared with V1.46.76: 47 added/replacement and 14 removed/replaced source lines.
- Added functions: `runAnimationFrame`.
- Changed function declarations: `toggleFullscreen`.

### Version identifiers

- Source SHA-256: `229b56c07c13be44eb5d2f354504e3b1eddd049cf1c810ce8f1964cbed613899`
- Commit: `500089fb0ba3ef5250e5fd7b981d2597c34f5340`

## [V1.46.76](../../tree/v1.46.76)

### Source changes

- Compared with V1.46.75: 35 added/replacement and 17 removed/replaced source lines.
- Added functions: `bindPlaybackControls`, `bindSceneInvalidationEvents`, `requestSceneUpdate`, `resetScene`, `toggleFullscreen`, `togglePlayback`.

### Version identifiers

- Source SHA-256: `c1545f2ddf11e494f2fab8026dc3c2c13488bc44532f8e4b24b108a7aec2133f`
- Commit: `407b8f8cce4ea7ba4ef219afd5d45aa515739f7c`

## [V1.46.75](../../tree/v1.46.75)

### Source changes

- Compared with V1.46.74: 102 added/replacement and 97 removed/replaced source lines.

### Version identifiers

- Source SHA-256: `b88d159e8de78c214520211ccbbdd8fed2e34e6b477a30a1564ac2c7ca1a13a3`
- Commit: `238e952f811572c398a27eccf8c9bacc31fbc0ab`

## [V1.46.74](../../tree/v1.46.74)

### Source changes

- Compared with V1.46.73: 39 added/replacement and 12 removed/replaced source lines.

### Version identifiers

- Source SHA-256: `a74ed2a5d46502429b8def825921598b77960985a2351792efe28328b860163e`
- Commit: `d198a4c32e9e575fabee026abc2130d8aef95bef`

## [V1.46.73](../../tree/v1.46.73)

### Source changes

- Compared with V1.46.72: 89 added/replacement and 60 removed/replaced source lines.

### Version identifiers

- Source SHA-256: `6e9ec51e1a8457d3f61c99fdc4e05b16c3d1b62817d3ec9ab28f1be3aab67d95`
- Commit: `1070e019b1987e0a4f8481829c0e23310f27a9c8`

## [V1.46.72](../../tree/v1.46.72)

### Source changes

- Compared with V1.46.71: 29 added/replacement and 21 removed/replaced source lines.

### Version identifiers

- Source SHA-256: `428dd6255ffd037804728317420abeee9dccbec854cced4c2495bbbd630a9ec0`
- Commit: `3c2392d18018ef6afaa525f04be568467f0433cc`

## [V1.46.71](../../tree/v1.46.71)

### Source changes

- Compared with V1.46.70: 53 added/replacement and 11 removed/replaced source lines.

### Version identifiers

- Source SHA-256: `b7e3b3b59f944cca393c49dcddd8a2df43b3f5d5e9f69d64f259cfc79459a5b6`
- Commit: `9ac1ad98930ff89059806fb8e16505d1ed92ccdf`

## [V1.46.70](../../tree/v1.46.70)

### Source changes

- Compared with V1.46.69: 46 added/replacement and 19 removed/replaced source lines.

### Version identifiers

- Source SHA-256: `bef1c7c755e60003249bbdd9d183003029d1c0e2828e022961e33c08d020df68`
- Commit: `adc009f559220d277da3f5c400cff3b17b887bd3`

## [V1.46.69](../../tree/v1.46.69)

### Source changes

- Compared with V1.46.68: 59 added/replacement and 29 removed/replaced source lines.
- Changed function declarations: `updateCamelGait`.

### Version identifiers

- Source SHA-256: `9225aaecc0fb7b623087483577cb7e9b638f868f31c22efb58b02c9ef5d38f26`
- Commit: `544269d484b1be57959ef832185d7afffba11da7`

## [V1.46.68](../../tree/v1.46.68)

### Source changes

- Compared with V1.46.67: 39 added/replacement and 17 removed/replaced source lines.

### Version identifiers

- Source SHA-256: `023dbfd9753e3bfca2a082e123f4d27c438802c090eea6641ef8dd8152f76a8c`
- Commit: `7647241b3b5a60aaebf1f773c92dc444aa6c4d4a`

## [V1.46.67](../../tree/v1.46.67)

### Source changes

- Compared with V1.46.66: 3 added/replacement and 1 removed/replaced source lines.

### Version identifiers

- Source SHA-256: `f2f64d9242b424921aeb2c8fa578c3f9dc39d1cae4fcd535ce325785c168da30`
- Commit: `406e0aee07fb0a3dc6ed60426c07395122fca99b`

## [V1.46.66](../../tree/v1.46.66)

### Source changes

- Compared with V1.46.65: 304 added/replacement and 297 removed/replaced source lines.

### Version identifiers

- Source SHA-256: `ecbe8d16b9d4b4e004eefa28cc4cd63ef4b07e0304cb2bd4437bc6b2e6ab7053`
- Commit: `2feff62762b781669382925be6c81a2f68987dc0`

## [V1.46.65](../../tree/v1.46.65)

### Source changes

- Compared with V1.46.64.1: 463 added/replacement and 463 removed/replaced source lines.
- Changed function declarations: `createTownPath`.

### Version identifiers

- Source SHA-256: `0d993d2a9e25fd14c8eb04aba588dbc9b5f3fabc503fe1538d377947aabe8369`
- Commit: `3a44731d8787242e2ac638d57f7231f894a2cddd`

## [V1.46.64.1](../../tree/v1.46.64.1)

### Source changes

- Compared with V1.46.64: 208 added/replacement and 208 removed/replaced source lines.

### Version identifiers

- Source SHA-256: `62032d10f395afb14fb26bb8567af65a4f790d71abd986ffa0a390fcc312a7b8`
- Commit: `2a652fd647857da2ac6ca24b3311fd9083d827be`

## [V1.46.64](../../tree/v1.46.64)

### Source changes

- Compared with V1.46.63: 180 added/replacement and 180 removed/replaced source lines.
- Changed function declarations: `P`.

### Version identifiers

- Source SHA-256: `b9ef5106bdd67f63a110d9ebc7bd44a8003d3fc1ae95ca743b94643af610bb1b`
- Commit: `a1879a442697696419b63999fc4a61c0f8b3799c`

## [V1.46.63](../../tree/v1.46.63)

### Source changes

- Compared with V1.46.62: 255 added/replacement and 255 removed/replaced source lines.

### Version identifiers

- Source SHA-256: `1178c21237d025e634a4819cb4c7c7ebc886e6a605e0482de8d4eb5ea8c67a32`
- Commit: `3cb370ae875ae5097c1640ca9249ac82980d26a5`

## [V1.46.62](../../tree/v1.46.62)

### Source changes

- Compared with V1.46.61: 235 added/replacement and 235 removed/replaced source lines.

### Version identifiers

- Source SHA-256: `9177ac43f9dd5862950c92d9013afdcefe26c5439aeffdf5d91811242f87dd1b`
- Commit: `9456fb032ec51a0df3b1ecafbeddb9e80a4ded3b`

## [V1.46.61](../../tree/v1.46.61)

### Source changes

- Compared with V1.46.60: 286 added/replacement and 146 removed/replaced source lines.

### Version identifiers

- Source SHA-256: `9c90161d954a2886f7874d938728d2bfd4ab8d5268b8f32d9231d41c914f138d`
- Commit: `024c0e8209fd20737990fd17996308b38ed20b3c`

## [V1.46.60](../../tree/v1.46.60)

### Source changes

- Compared with V1.46.59: 499 added/replacement and 181 removed/replaced source lines.
- Changed function declarations: `createTownPath`.

### Version identifiers

- Source SHA-256: `6d00040ecc9cd068b3ba822bdac99e0a647ecefb613c8855a9e3f476743658b1`
- Commit: `9d36e4ae1dc1484486e320b7dcefab560a6eaa24`

## [V1.46.59](../../tree/v1.46.59)

### Source changes

- Compared with V1.46.58: 516 added/replacement and 228 removed/replaced source lines.
- Changed function declarations: `P`.

### Version identifiers

- Source SHA-256: `6187cdea04569d5941235f499e6cc8ff944bc533ce3c4aae2b462a6e40f6b7ad`
- Commit: `d6a7c84dab0d263c1903a213f8995dfd0828ef16`

## [V1.46.58](../../tree/v1.46.58)

### Source changes

- Compared with V1.46.57: 466 added/replacement and 211 removed/replaced source lines.

### Version identifiers

- Source SHA-256: `163157dec39cbb26630b8780cf23c0fe97c1cea21d982307de1a45ab7e7a03c7`
- Commit: `235da6e5c36cb8407aebd915175406784f4072a7`

## [V1.46.57](../../tree/v1.46.57)

### Source changes

- Compared with V1.46.56: 122 added/replacement and 94 removed/replaced source lines.

### Version identifiers

- Source SHA-256: `5982d0dd98d5e8493dbca15747ca0505fda5fab75141703f61c28139ffeb8327`
- Commit: `d53b46a6db40b0807eeb959ea006d5a18dd857eb`

## [V1.46.56](../../tree/v1.46.56)

### Source changes

- Compared with V1.46.55: 151 added/replacement and 116 removed/replaced source lines.
- Added functions: `createAngelArms`, `createAngelClothing`, `createAngelHead`, `createAngelWings`, `createJosephClothing`, `createJosephStaff`, `createMaryClothing`, `createShepherdClothing`.
- Changed function declarations: `createAngel`, `createJoseph`, `createMary`, `createShepherd`.

### Version identifiers

- Source SHA-256: `a25486323e2fda96f1d20d2a096c2e85b3ec9a83f35b86ba83edc2860f2a6932`
- Commit: `85061d4da1f0a264030aaf2990a08a98f0695edb`

## [V1.46.55](../../tree/v1.46.55)

### Source changes

- Compared with V1.46.54: 560 added/replacement and 542 removed/replaced source lines.
- Added functions: `createDonkeyHead`, `createInfantFigure`, `createJosephHead`, `createMaryHead`, `createOxHead`, `createShepherdHead`.
- Changed function declarations: `buildHumanFigure`, `createShepherd`.

### Version identifiers

- Source SHA-256: `69dd9d1c393ceaa51c628d20db013f1408575d9cd2084981233d2907440bc538`
- Commit: `ed1bb3a846d2762de361f1950cb65a8dfb24f93f`

## [V1.46.54](../../tree/v1.46.54)

### Source changes

- Compared with V1.46.53: 49 added/replacement and 43 removed/replaced source lines.
- Changed function declarations: `updateActorLighting`, `updateCamelGait`, `updateWalkingGait`.

### Version identifiers

- Source SHA-256: `7d21fa9a41e4d38ca0cd68aba9fd985043fe8625f78e874993c3ce6635ffd5f4`
- Commit: `f8ed1e785f853e3e8bdbc8c648e2cd1d18e81747`

## [V1.46.53](../../tree/v1.46.53)

### Source changes

- Compared with V1.46.52: 71 added/replacement and 52 removed/replaced source lines.
- Added functions: `createMasonryTexture`.
- Removed functions: `masonry`.
- Changed function declarations: `createBitmapSource`, `createJar`, `createOx`, `drawFleece`, `drawSheepLeg`, `drawTimberLine`, `setCachedWindTransform`, `updateCamelGait`.

### Version identifiers

- Source SHA-256: `be52ac5a0471f080637f5fbea7a1c2af02898ea425e3ca4d85bd41a8dfa28cec`
- Commit: `3a2c356c7925b022dfb0d804f9f8bfa97d8bee34`

## [V1.46.52](../../tree/v1.46.52)

### Source changes

- Compared with V1.46.51: 1 added/replacement and 1 removed/replaced source lines.

### Version identifiers

- Source SHA-256: `eea63aaa4e4c0a6cb780116994ba8ee5939632b5c18937f435df5a7d62e82017`
- Commit: `b9b6d0e44073ee577e1a57dcf45854bd60714337`

## [V1.46.51](../../tree/v1.46.51)

### Source changes

- Compared with V1.46.50: 47 added/replacement and 35 removed/replaced source lines.
- Added functions: `clamp`, `degreesToRadians`, `radiansToDegrees`.
- Changed function declarations: `getRoadY`.

### Version identifiers

- Source SHA-256: `3a89b5caf5fe74440d3c106212b18965568263ce91f29c23c6c71c85ec8bc740`
- Commit: `0f2b8175be2c301fd39c824c78ca25476ef26cd6`

## [V1.46.50](../../tree/v1.46.50)

### Source changes

- Compared with V1.46.49: 179 added/replacement and 171 removed/replaced source lines.
- Removed functions: `advanceHerdMovement`, `updateFrameActorLighting`, `updateFrameActorPoses`, `updateFrameAtmosphere`, `updateFrameCaravanPoses`, `updateFrameMeteors`, `updateFrameStarLighting`, `updateFrameStatus`, `updateFrameWindAndInteraction`, `updateWalkingRouteLayers`.

### Version identifiers

- Source SHA-256: `c5f8293a1befb9fbc39e27c65546c8762add731bfb542d09c91aee09951c26a9`
- Commit: `40fe0299bd27e37584a6695d45028a4b0a104495`

## [V1.46.49](../../tree/v1.46.49)

### Source changes

- Compared with V1.46.48: 180 added/replacement and 133 removed/replaced source lines.
- Added functions: `advanceHerdMovement`, `updateFrameActorLighting`, `updateFrameActorPoses`, `updateFrameAtmosphere`, `updateFrameCaravanPoses`, `updateFrameMeteors`, `updateFrameStarLighting`, `updateFrameStatus`, `updateFrameWindAndInteraction`, `updateWalkingRouteLayers`.
- Changed function declarations: `animationFrame`.

### Version identifiers

- Source SHA-256: `558564e1275378f9c02a7cd109d8bee234d7bd4f6eeeaf9d0febbe27860c6a4b`
- Commit: `d5c8e6c0e8189ad14a52d103dfa67517ef1c4245`

## [V1.46.48](../../tree/v1.46.48)

### Source changes

- Compared with V1.46.47: 225 added/replacement and 260 removed/replaced source lines.
- Added functions: `createActorContext`.
- Changed function declarations: `buildAnimalFigure`, `buildHumanFigure`, `createArticulatedLeg`, `createBodyPartGroup`, `createJoseph`, `createMary`, `createShepherd`, `transformBodyPart`, `updateWalkingGait`.

### Version identifiers

- Source SHA-256: `cd10f8ea645e52baf7460201a999abf04e12288e31f7b10225cd4d79a2bf3a46`
- Commit: `f2779b7a2b51a6d4f0b0ee32a272e9c3cd54d168`

## [V1.46.47](../../tree/v1.46.47)

### Source changes

- Compared with V1.46.46: 416 added/replacement and 394 removed/replaced source lines.

### Version identifiers

- Source SHA-256: `a54af500e3bde8e49344bcbf62a7039cab3ba4d5855ecf49cce0b32050c0914b`
- Commit: `27d1c95c2afaeec178d8447c50d7e7b6378552bd`

## [V1.46.46](../../tree/v1.46.46)

### Source changes

- Compared with V1.46.45: 44 added/replacement and 44 removed/replaced source lines.
- Changed function declarations: `fur`.

### Version identifiers

- Source SHA-256: `d842eff752b78fe88dc1fc4bce85791b44f0fe3c86cffeeebe7eae727abe4675`
- Commit: `e8652d982ecb59335f00cb38dbccd94a7d547d66`

## [V1.46.45](../../tree/v1.46.45)

### Source changes

- Compared with V1.46.44: 1189 added/replacement and 568 removed/replaced source lines.

### Version identifiers

- Source SHA-256: `a1f7a8d4828abb6db363ee8c51f0aca4bcb9a17135ebd69c0e91ced135e80c05`
- Commit: `b2b9c94ae4e6df6ca5f563ef8ce15823da6b4ff9`

## [V1.46.44](../../tree/v1.46.44)

### Source changes

- Compared with V1.46.43: 2257 added/replacement and 337 removed/replaced source lines.
- Changed function declarations: `P`, `createArticulatedLeg`, `createBodyPartGroup`, `createCityPath`, `createLamp`, `createSvgCircle`, `createSvgEllipse`, `createSvgPath`, `createTownPath`, `drawFloorPath`, `drawTimberLine`, `faceLine`, `getHerdPoolKey`, `isHerdInteractionVisible`, `isWithinVisibleBounds`, `nextCityRandom`, `nextFloorRandom`, `nextPropRandom`, `nextRandom`, `nextTimberRandom`, `rock`, `smoothShadow`, `startDustDevil`, `startWindGust`, `stopInteraction`, `updateBabyPose`.

### Version identifiers

- Source SHA-256: `a6c8c37e5aa0eaed782e4d4abeb08b36462b1c08eecde8b94cf1ee7aa3679729`
- Commit: `7f8a244ba8c1c9c06848d82ae6e0fbd3dfb393d5`

## [V1.46.43](../../tree/v1.46.43)

### Source changes

- Compared with V1.46.42: 44 added/replacement and 44 removed/replaced source lines.
- Changed function declarations: `createArticulatedLeg`.

### Version identifiers

- Source SHA-256: `d9728cb6fd03b3d6ebd2a980745790da4c1c966de7f010662d9969d029b89fad`
- Commit: `52b324b993182cb64793f78fe19d290edfc9eeea`

## [V1.46.42](../../tree/v1.46.42)

### Source changes

- Compared with V1.46.41: 142 added/replacement and 142 removed/replaced source lines.
- Added functions: `buildAnimalFigure`, `buildHumanFigure`, `createArticulatedLeg`, `createCityHouse`, `createCityPath`, `createTownPath`, `nextRandom`, `updateWalkingGait`.
- Removed functions: `animal`, `cityP`, `gait`, `house`, `human`, `leg`, `rnd`, `townPath`.
- Changed function declarations: `createActor`, `createAngel`, `renderActor`, `updateInteractionPose`, `updateShepherdPose`.

### Version identifiers

- Source SHA-256: `86b8c67098c64b53a1bb7e528b1369e147301b521686bb4fb538cf69edc2d1b2`
- Commit: `6eb057c2107ac295d96aad2b0e1e337ecf39b2e6`

## [V1.46.41](../../tree/v1.46.41)

### Source changes

- Compared with V1.46.40: 3411 added/replacement and 2960 removed/replaced source lines.
- Changed function declarations: `P`, `advanceRandomSeed`, `animal`, `animationFrame`, `cityP`, `cityWindow`, `clearBitmapCache`, `createActor`, `createAngel`, `createBitmapSource`, `createBodyPartGroup`, `createDonkey`, `createFigureGradient`, `createGrazingSheep`, `createJar`, `createJoseph`, `createLamp`, `createMary`, `createOx`, `createRestingLamb`, `createShepherd`, `createShepherdGroup`, `createStyledPathDrawer`, `createSvgCircle`, `createSvgElement`, `createSvgEllipse`, `createSvgPath`, `createWalkingSheep`, `drawFleece`, `drawFloorPath`, `drawSheepLeg`, `drawTimber`, `drawTimberLine`, `faceLine`, `flushPoseTransforms`, `fur`, `gait`, `getHerdPoolKey`, `getInteractionEnvelope`, `getLampInfluence`, `getLightFlicker`, `getRoadY`, `getWindMetadata`, `getWindStrengthAtPosition`, `grad`, `groupDeveloperControls`, `hasHerdExited`, `house`, `human`, `isHerdInteractionVisible`, `isUpdateDue`, `isWithinVisibleBounds`, `leg`, `masonry`, `nextCityRandom`, `nextFloorRandom`, `nextPropRandom`, `nextTimberRandom`, `onHerdReplaced`, `randomSeedToUnitInterval`, `recordPerformanceSample`, `refs`, `renderActor`, `resetPerformanceMetrics`, `rnd`, `rock`, `setCachedShadowAttributes`, `setCachedSvgAttribute`, `setCachedWindTransform`, `setDisplayIfChanged`, `setInputValueIfChanged`, `smoothShadow`, `startDustDevil`, `startInteraction`, `startWindGust`, `stopInteraction`, `townPath`, `transformBodyPart`, `tree`, `triggerTestMeteor`, `tuft`, `updateActorLighting`, `updateAmbientEffects`, `updateAngelsAndDust`, `updateBabyPose`, `updateBitmapCache`, `updateCamelGait`, `updateCaravanPose`, `updateInteractionPose`, `updateInteractions`, `updateLanternGroundGlow`, `updateMeteors`, `updateSheepHerd`, `updateShepherdPose`, `updateSimulationClock`, `updateSky`, `updateWind`.

### Version identifiers

- Source SHA-256: `608d64554aa184bb76d886efe4a364bfec9b12d70348ef3442c3b60e62e8f2e7`
- Commit: `7fee0c5ce37086d34fe2d8cbe3dd76e7ba266591`

## [V1.46.40](../../tree/v1.46.40)

### Source changes

- Compared with V1.46.39: 36 added/replacement and 36 removed/replaced source lines.
- Changed function declarations: `faceLine`, `getInteractionEnvelope`, `hasHerdExited`, `isUpdateDue`, `isWithinVisibleBounds`, `setCachedSvgAttribute`, `setDisplayIfChanged`, `setInputValueIfChanged`, `startInteraction`, `updateInteractions`, `updateSheepHerd`, `updateWind`.

### Version identifiers

- Source SHA-256: `339db370ec33cbbd9899067cacd3fd1b8d056501d490c9b73fe461c8b108d0fd`
- Commit: `468dd36abb3878b310b80d92aa68509cb6e6965d`

## [V1.46.39](../../tree/v1.46.39)

### Source changes

- Compared with V1.46.38: 131 added/replacement and 131 removed/replaced source lines.
- Changed function declarations: `animationFrame`, `getLightFlicker`, `isHerdInteractionVisible`, `resetPerformanceMetrics`, `startDustDevil`, `startWindGust`, `stopInteraction`, `updateInteractions`, `updateMeteors`, `updateSimulationClock`.

### Version identifiers

- Source SHA-256: `9c22ea20c9c978f9ce156d2734c2ea063a66ff1d1b715d4f98042411c6327cca`
- Commit: `2948b47abbfe5203749c3adc3370dbba55a24034`

## [V1.46.38](../../tree/v1.46.38)

### Source changes

- Compared with V1.46.37: 34 added/replacement and 37 removed/replaced source lines.

### Version identifiers

- Source SHA-256: `91a0f627afa3f54bcafcd2fd878a694178e24a952160e91f7c522fca58e8a491`
- Commit: `bacdfaae4fe570ff4efe1516066d62031369d177`

## [V1.46.37](../../tree/v1.46.37)

### Source changes

- Compared with V1.46.36: 135 added/replacement and 115 removed/replaced source lines.
- Added functions: `countFrame`, `countPause`, `onHerdReplaced`, `suspendSampling`.
- Changed function declarations: `animationFrame`, `getInteractionEnvelope`, `isHerdInteractionVisible`, `recordPerformanceSample`, `resetPerformanceMetrics`, `startInteraction`, `stopInteraction`, `updateInteractionPose`, `updateInteractions`, `updateSheepHerd`, `updateSimulationClock`.

### Version identifiers

- Source SHA-256: `cad26698adac193162cd70cbba209955bedd0477f8a1b801c7c05f8da8653d1d`
- Commit: `eb87bd312453c54f7ace151bbfaf8e46c7f3918d`

## [V1.46.36](../../tree/v1.46.36)

### Source changes

- Compared with V1.46.35: 411 added/replacement and 485 removed/replaced source lines.
- Removed functions: `createForegroundAnimal`.
- Changed function declarations: `animal`, `cityWindow`, `createActor`, `createBodyPartGroup`, `createLamp`, `createSvgElement`, `gait`, `leg`, `masonry`, `renderActor`, `transformBodyPart`, `updateAmbientEffects`, `updateBabyPose`, `updateInteractionPose`, `updateSheepHerd`.

### Version identifiers

- Source SHA-256: `d5139ec3850d82aad16a5e3899814bf2153f3b20f2d8216d596b7e1260a2a102`
- Commit: `56a265653837fffce6a843644c453f3f5d42e737`

## [V1.46.35](../../tree/v1.46.35)

### Source changes

- Compared with V1.46.34: 101 added/replacement and 54 removed/replaced source lines.
- Changed function declarations: `isUpdateDue`, `isWithinVisibleBounds`, `startDustDevil`, `startWindGust`, `stopInteraction`, `updateSheepHerd`, `updateSimulationClock`.

### Version identifiers

- Source SHA-256: `c72478861e2d46176248e8733d202d14faaff65141014152d1fbb734b9e870fa`
- Commit: `397ec08b1e6f3df5597dfbacab0314c005e09227`

## [V1.46.34](../../tree/v1.46.34)

### Source changes

- Compared with V1.46.33: 312 added/replacement and 312 removed/replaced source lines.
- Changed function declarations: `getWindStrengthAtPosition`, `stopInteraction`, `updateAmbientEffects`, `updateInteractions`, `updateLanternGroundGlow`.

### Version identifiers

- Source SHA-256: `c5b7302338a4541436af57067451e32f09ed9c964ceef67584455e74fedf7515`
- Commit: `379fefaf7cce7ba279f20c48076aa3ddc6050d8c`

## [V1.46.33](../../tree/v1.46.33)

### Source changes

- Compared with V1.46.32: 525 added/replacement and 6 removed/replaced source lines.

### Version identifiers

- Source SHA-256: `c703fde8553f2859a7c46d5a73b64b2c28d279d14970c4ee320c43581fc7c47d`
- Commit: `0d57cbbbde97d4b8fff5879d4b8ce6a3d24a3a34`

## [V1.46.32](../../tree/v1.46.32)

### Source changes

- Compared with V1.46.31: 641 added/replacement and 641 removed/replaced source lines.
- Added functions: `createBodyPartGroup`, `createSvgCircle`, `createSvgElement`, `createSvgEllipse`, `createSvgPath`, `groupDeveloperControls`, `transformBodyPart`.
- Removed functions: `circle`, `el`, `ellipse`, `g`, `groupControls4361`, `move`, `path`.
- Changed function declarations: `P`, `cityP`, `createActor`, `createLamp`, `drawFloorPath`, `drawTimberLine`, `faceLine`, `fur`, `getInteractionEnvelope`, `getLightFlicker`, `grad`, `leg`, `masonry`, `resetPerformanceMetrics`, `rock`, `startDustDevil`, `stopInteraction`, `townPath`, `tuft`, `updateInteractions`, `updateLanternGroundGlow`, `updateSheepHerd`, `updateSimulationClock`.

### Version identifiers

- Source SHA-256: `88587718e37d46ae522fe8cff6198bb44da141a61633ae18e4629a31f9f2ed0a`
- Commit: `505e8deb53bf547ec449bd5b86fb59704ba12f45`

## [V1.46.31](../../tree/v1.46.31)

### Source changes

- Compared with V1.46.30: 152 added/replacement and 131 removed/replaced source lines.
- Added functions: `initializeChristmasWindow`.
- Changed function declarations: `clearBitmapCache`, `createBitmapSource`, `getWindMetadata`, `refs`, `setCachedSvgAttribute`, `setCachedWindTransform`, `updateBitmapCache`.

### Version identifiers

- Source SHA-256: `256575fa01ed9009e85f72a017980d2de62c2649a2becb1c74aea962d9a7f67d`
- Commit: `1904f20bfd3a534a06ecda8d0c9fe767d202c41a`

## [V1.46.30](../../tree/v1.46.30)

### Source changes

- Compared with V1.46.29: 53 added/replacement and 36 removed/replaced source lines.
- Added functions: `advanceRandomSeed`, `createFigureGradient`, `createStyledPathDrawer`, `randomSeedToUnitInterval`.
- Changed function declarations: `nextCityRandom`, `nextFloorRandom`, `nextPropRandom`, `nextTimberRandom`, `rnd`.

### Version identifiers

- Source SHA-256: `46a5a114c46f41a7fc9ad459833c6b6c056fd48c58f73ee7b22209390838b547`
- Commit: `711dd87cf890f48c9f214fced3b73f4eef27d8a6`

## [V1.46.29](../../tree/v1.46.29)

### Source changes

- Compared with V1.46.28: 462 added/replacement and 462 removed/replaced source lines.
- Added functions: `animationFrame`, `clearBitmapCache`, `createActor`, `createAngel`, `createBitmapSource`, `createDonkey`, `createForegroundAnimal`, `createGrazingSheep`, `createJar`, `createJoseph`, `createLamp`, `createMary`, `createOx`, `createRestingLamb`, `createShepherd`, `createShepherdGroup`, `createWalkingSheep`, `drawFleece`, `drawFloorPath`, `drawSheepLeg`, `drawTimber`, `drawTimberLine`, `flushPoseTransforms`, `getHerdPoolKey`, `getInteractionEnvelope`, `getLampInfluence`, `getLightFlicker`, `getRoadY`, `getWindMetadata`, `getWindStrengthAtPosition`, `hasHerdExited`, `isHerdInteractionVisible`, `isUpdateDue`, `isWithinVisibleBounds`, `nextCityRandom`, `nextFloorRandom`, `nextPropRandom`, `nextTimberRandom`, `recordPerformanceSample`, `renderActor`, `resetPerformanceMetrics`, `setCachedShadowAttributes`, `setCachedSvgAttribute`, `setCachedWindTransform`, `setDisplayIfChanged`, `setInputValueIfChanged`, `smoothShadow`, `startDustDevil`, `startInteraction`, `startWindGust`, `stopInteraction`, `triggerTestMeteor`, `updateActorLighting`, `updateAmbientEffects`, `updateAngelsAndDust`, `updateBabyPose`, `updateBitmapCache`, `updateCamelGait`, `updateCaravanPose`, `updateInteractionPose`, `updateInteractions`, `updateLanternGroundGlow`, `updateMeteors`, `updateSheepHerd`, `updateShepherdPose`, `updateSimulationClock`, `updateSky`, `updateWind`.
- Removed functions: `addLamp17`, `attr436`, `babyPose433`, `cacheClear4625`, `cacheSource4625`, `cacheUpdate3714`, `camelGait36`, `caravanPose421`, `clock3715`, `display4626`, `donkey138`, `drawSheepLeg142`, `due3712`, `effects17`, `envelope129`, `fleece14618`, `flushPose377`, `frontAnimal111`, `grazer135`, `herd114`, `herdExited3713`, `herdKey4627`, `jar34`, `jose145`, `lampInfluence128`, `lanternGround128`, `lightFlicker3713`, `lighting128`, `line130`, `makeAngel113`, `mary144`, `meteorTest4367`, `ox139`, `p34`, `perfRecord343`, `perfReset343`, `pose129`, `rand130`, `restingLamb126`, `rnd132`, `rnd34`, `rnd397`, `roadY1401`, `shadowAttrs3713`, `shepherd146`, `shepherdPose146`, `smoothShadow128`, `start129`, `startDust133`, `startWind133`, `stop129`, `tick129`, `timber130`, `update113`, `updateMeteors37121`, `updateSky120`, `updateWind133`, `value4626`, `visible129`, `visible3711`, `wActor`, `wDraw`, `wFrame`, `wNew`, `walkingSheep140`, `windAt133`, `windMetaGet377`, `windTransform377`.
- Changed function declarations: `masonry`.

### Version identifiers

- Source SHA-256: `59dc944a2a7e78775d478d00254e5ee54745cc01afe7d298a02b3145dab0739f`
- Commit: `fea09a0b3a922ed3d266a3c4715d295eefc67930`

## [V1.46.28](../../tree/v1.46.28)

### Source changes

- Compared with V1.46.27: 2937 added/replacement and 1000 removed/replaced source lines.
- Changed function declarations: `P`, `addLamp17`, `animal`, `attr436`, `babyPose433`, `cacheClear4625`, `cacheSource4625`, `cacheUpdate3714`, `camelGait36`, `caravanPose421`, `circle`, `cityP`, `cityWindow`, `clock3715`, `display4626`, `donkey138`, `drawSheepLeg142`, `due3712`, `effects17`, `el`, `ellipse`, `envelope129`, `faceLine`, `fleece14618`, `flushPose377`, `frontAnimal111`, `fur`, `g`, `gait`, `grad`, `grazer135`, `groupControls4361`, `herd114`, `herdExited3713`, `herdKey4627`, `house`, `human`, `jar34`, `jose145`, `lampInfluence128`, `lanternGround128`, `leg`, `lightFlicker3713`, `lighting128`, `line130`, `makeAngel113`, `mary144`, `masonry`, `meteorTest4367`, `move`, `ox139`, `p34`, `path`, `perfRecord343`, `perfReset343`, `pose129`, `rand130`, `refs`, `restingLamb126`, `rnd`, `rnd132`, `rnd34`, `rnd397`, `roadY1401`, `rock`, `shadowAttrs3713`, `shepherd146`, `shepherdPose146`, `smoothShadow128`, `start129`, `startDust133`, `startWind133`, `stop129`, `tick129`, `timber130`, `townPath`, `tree`, `tuft`, `update113`, `updateMeteors37121`, `updateSky120`, `updateWind133`, `value4626`, `visible129`, `visible3711`, `wActor`, `wDraw`, `wFrame`, `wNew`, `walkingSheep140`, `windAt133`, `windMetaGet377`, `windTransform377`.

### Version identifiers

- Source SHA-256: `adfdf08603d89bac700fe7d67cbebb93c7aecccffbe1bbc3c350e11e7ae87059`
- Commit: `6019d0c6452dff0f61994fc8add6a2747f0ce777`

## [V1.46.27](../../tree/v1.46.27)

### Source changes

- Compared with V1.46.26: 12 added/replacement and 8 removed/replaced source lines.
- Added functions: `herdKey4627`.
- Changed function declarations: `attr436`, `circle`, `display4626`, `el`, `ellipse`, `flushPose377`, `g`, `leg`, `move`, `path`, `perfRecord343`, `perfReset343`, `value4626`, `wNew`.

### Version identifiers

- Source SHA-256: `e2bf64cad0b584c800a389133340876210eae5c86ebf5f203b09d4535930157b`
- Commit: `e6c202ce9f6edc2e96efe11715408695491621d4`

## [V1.46.26](../../tree/v1.46.26)

### Source changes

- Compared with V1.46.25: 12 added/replacement and 11 removed/replaced source lines.
- Added functions: `display4626`, `value4626`.
- Changed function declarations: `attr436`, `circle`, `effects17`, `el`, `ellipse`, `flushPose377`, `g`, `leg`, `lighting128`, `move`, `path`, `perfRecord343`, `update113`, `wFrame`.

### Version identifiers

- Source SHA-256: `a9bf960b65082bae4362881ae120254c515d095d48b88b2ee6423db5b5a78a51`
- Commit: `13b3d04d0a05e3c71005dba70180cb3035856e75`

## [V1.46.25](../../tree/v1.46.25)

### Source changes

- Compared with V1.46.24: 27 added/replacement and 6 removed/replaced source lines.
- Added functions: `cacheClear4625`, `cacheSource4625`, `refs`.
- Changed function declarations: `attr436`, `cacheUpdate3714`, `circle`, `el`, `ellipse`, `flushPose377`, `g`, `leg`, `move`, `path`.

### Version identifiers

- Source SHA-256: `d7ce216d003a97bf497c12659a29f6b9b87b7ba93a3df8a9da9c6451fe3733a0`
- Commit: `11f4f0c94ea6cc2399296ab5a636db12f1769590`

## [V1.46.24](../../tree/v1.46.24)

### Source changes

- Compared with V1.46.23: 9 added/replacement and 8 removed/replaced source lines.
- Changed function declarations: `attr436`, `circle`, `cityWindow`, `effects17`, `el`, `ellipse`, `flushPose377`, `g`, `lanternGround128`, `leg`, `move`, `path`.

### Version identifiers

- Source SHA-256: `17b8152108bcdc7fc54f5f8c5f263be140b3b8b051193a7429463dbea494d1c7`
- Commit: `22b4a134f1fa41e4b16f08035749c575105f6e79`

## [V1.46.23](../../tree/v1.46.23)

### Source changes

- Compared with V1.46.22: 24 added/replacement and 14 removed/replaced source lines.
- Changed function declarations: `attr436`, `circle`, `el`, `ellipse`, `flushPose377`, `g`, `leg`, `move`, `path`, `tree`, `tuft`.

### Version identifiers

- Source SHA-256: `50461b035e52c4904ff0f8ab8881bd21b4c3bf3a6da31c689fc7a2081a92b84e`
- Commit: `3000b524b69e4166be62215a63374a8961b47cc8`

## [V1.46.22](../../tree/v1.46.22)

### Source changes

- Compared with V1.46.21: 20 added/replacement and 15 removed/replaced source lines.
- Changed function declarations: `attr436`, `circle`, `el`, `ellipse`, `flushPose377`, `g`, `leg`, `move`, `path`.

### Version identifiers

- Source SHA-256: `ecdd758ccac25c859f7f53ee95b7da26124f154037b3c14c1a4bed234b28a2e8`
- Commit: `116db6ed5ed141350db166333aa892426df5c216`

## [V1.46.21](../../tree/v1.46.21)

### Source changes

- Compared with V1.46.20: 42 added/replacement and 21 removed/replaced source lines.
- Changed function declarations: `attr436`, `circle`, `el`, `ellipse`, `flushPose377`, `g`, `leg`, `move`, `path`.

### Version identifiers

- Source SHA-256: `f6e6227e9da794231167bce5e56d1c3d66cc6d4438331e445bcc63146ab26493`
- Commit: `2f13b9c1acc64627116179b7ce63e473b84fd3cc`

## [V1.46.20](../../tree/v1.46.20)

### Source changes

- Compared with V1.46.19: 21 added/replacement and 42 removed/replaced source lines.
- Changed function declarations: `attr436`, `circle`, `el`, `ellipse`, `flushPose377`, `g`, `leg`, `move`, `path`.

### Version identifiers

- Source SHA-256: `9fbe128ab2a22ab257e13448d7c43d669713d9640a5da4801793269a67c9f0f5`
- Commit: `30d7e1a58a2c9ce2be391c6f89ef5ec6a34b5981`

## [V1.46.19](../../tree/v1.46.19)

### Source changes

- Compared with V1.46.18: 15 added/replacement and 15 removed/replaced source lines.
- Changed function declarations: `attr436`, `circle`, `el`, `ellipse`, `flushPose377`, `g`, `leg`, `move`, `path`.

### Version identifiers

- Source SHA-256: `2048b05276fb50fc34af9491c2aa052928c9ac5149339cb022c54f2e891a192b`
- Commit: `3f5875cce725a772ce53a15c606de82e7137879b`

## [V1.46.18](../../tree/v1.46.18)

### Source changes

- Compared with V1.46.17: 23 added/replacement and 15 removed/replaced source lines.
- Added functions: `fleece14618`.
- Changed function declarations: `attr436`, `circle`, `el`, `ellipse`, `flushPose377`, `g`, `leg`, `move`, `path`.

### Version identifiers

- Source SHA-256: `881512f308802a4c14d8ccfc63ce9ec9e6f98e069507980764f45a66cc2c2010`
- Commit: `778149bf62a73f2bc412377bff2b0b7a32a33f98`

## [V1.46.17](../../tree/v1.46.17)

### Source changes

- Compared with V1.46.16: 5 added/replacement and 4 removed/replaced source lines.
- Changed function declarations: `attr436`, `circle`, `el`, `ellipse`, `flushPose377`, `g`, `leg`, `move`, `path`.

### Version identifiers

- Source SHA-256: `fbfb10e93f4cd86a693f30611ef877edaddf7adc8c21872ad526dcdfd19d77fb`
- Commit: `5e2ae8b13c74691a4a5912fbc433e45c33d73850`

## [V1.46.16](../../tree/v1.46.16)

### Source changes

- Compared with V1.46.15: 7 added/replacement and 4 removed/replaced source lines.
- Changed function declarations: `attr436`, `circle`, `el`, `ellipse`, `flushPose377`, `g`, `leg`, `move`, `path`.

### Version identifiers

- Source SHA-256: `ce66a535de7a6404a850cee0a826574dce2a8aed25b81116749bc3f9defe97ea`
- Commit: `d622578d3d0ba8273d591da67cb67290551715f0`

## [V1.46.15](../../tree/v1.46.15)

### Source changes

- Compared with V1.46.14: 6 added/replacement and 6 removed/replaced source lines.
- Changed function declarations: `attr436`, `circle`, `el`, `ellipse`, `flushPose377`, `g`, `leg`, `move`, `path`, `wDraw`, `wFrame`.

### Version identifiers

- Source SHA-256: `cbdd2b45b6908fb93850091100f88b0673bad7170125976ba0be100023b23c0b`
- Commit: `6caa8177e3d195db9cb003853a1b05233264ed49`

## [V1.46.14](../../tree/v1.46.14)

### Source changes

- Compared with V1.46.13: 7 added/replacement and 7 removed/replaced source lines.
- Removed functions: `update34`.
- Changed function declarations: `updateWind133`, `wFrame`, `windMetaGet377`, `windTransform377`.

### Version identifiers

- Source SHA-256: `bae88dca2a74f985ef872efb36913dd2d56419ae521f586d9afa7283020afdb7`
- Commit: `bc407b478925021d7b216d4c0f819e2d62b3219a`

## [V1.46.13](../../tree/v1.46.13)

### Source changes

- Compared with V1.46.12: 24 added/replacement and 26 removed/replaced source lines.

### Version identifiers

- Source SHA-256: `882ee9477dac3866378151cced37d33bc5dbad293fd08cae843367aea98da95d`
- Commit: `b4a9517ba3c891317b1cda7b788ad7cedd8e738e`

## [V1.46.12](../../tree/v1.46.12)

### Source changes

- Compared with V1.46.11: 32 added/replacement and 4 removed/replaced source lines.
- Changed function declarations: `attr436`, `circle`, `el`, `ellipse`, `flushPose377`, `g`, `leg`, `move`, `path`.

### Version identifiers

- Source SHA-256: `3ca8982219336b87ba0110be27de6fef3a5ed5b6f11be4e6bae68e080d9054c5`
- Commit: `44c6dfad07162ac817ad55e00799c15692ac1035`

## [V1.46.11](../../tree/v1.46.11)

### Source changes

- Compared with V1.46.10: 11 added/replacement and 3 removed/replaced source lines.
- Changed function declarations: `attr436`, `circle`, `el`, `ellipse`, `flushPose377`, `g`, `leg`, `move`, `path`.

### Version identifiers

- Source SHA-256: `59b8f8da00ca9dd7ec97eb61f18d871b190ffa4a2d59503d44ae38e244e7bc90`
- Commit: `fa676306ebe14dee4545303b8cb9acc27243bbba`

## [V1.46.10](../../tree/v1.46.10)

### Source changes

- Compared with V1.46.9: 3 added/replacement and 3 removed/replaced source lines.
- Changed function declarations: `attr436`, `circle`, `el`, `ellipse`, `flushPose377`, `g`, `leg`, `move`, `path`, `wFrame`.

### Version identifiers

- Source SHA-256: `ed74862896e2451c69f254ad1b3584d243271a5405d2bf03a9a4cc207a975f41`
- Commit: `5a84800a7817504a86c60718d35a0a70d979ca53`

## [V1.46.9](../../tree/v1.46.9)

### Source changes

- Compared with V1.46.8: 12 added/replacement and 3 removed/replaced source lines.
- Changed function declarations: `house`.

### Version identifiers

- Source SHA-256: `19c4f2c6606e9135b884be6e621ca8bf4931786c21067569a5231b7b3f05dc66`
- Commit: `74189d97167f5984832ad5a6e1761dc7ab523013`

## [V1.46.8](../../tree/v1.46.8)

### Source changes

- Compared with V1.46.7: 21 added/replacement and 20 removed/replaced source lines.
- Added functions: `cityP`, `cityWindow`, `masonry`.
- Removed functions: `stone132`.
- Changed function declarations: `house`.

### Version identifiers

- Source SHA-256: `b524f6c3c8654bd75db3191ffc75a18ac25ff975bcd8a16da0777cf3ce985486`
- Commit: `0d838ee0a491b3444b7a42f82a21f0ad6f3553da`

## [V1.46.7](../../tree/v1.46.7)

### Source changes

- Compared with V1.46.6: 4 added/replacement and 4 removed/replaced source lines.

### Version identifiers

- Source SHA-256: `e7e46b9294b949e0cb40f52e866ce05d50655682c723dbe80a367682fdb9eb8d`
- Commit: `6834241ad5fea9fc85f254a865b30866fe81ca36`

## [V1.46.6](../../tree/v1.46.6)

### Source changes

- Compared with V1.46.5: 16 added/replacement and 5 removed/replaced source lines.
- Changed function declarations: `update113`.

### Version identifiers

- Source SHA-256: `c55e9c6f299cd7ebc659b72d59558e07788c51bb2e46e971b23103c53ee4ffb9`
- Commit: `12a8f04f206bd8c126da6e4fb5edb4e0c00d4a70`

## [V1.46.5](../../tree/v1.46.5)

### Source changes

- Compared with V1.46.4: 16 added/replacement and 13 removed/replaced source lines.
- Changed function declarations: `update113`.

### Version identifiers

- Source SHA-256: `17a7fca5d74686d32abf950b32f72671d5c7f6ca48eb9f4bca389d4016d3d6ef`
- Commit: `d75b5488745c5b6c829f11d954ac50843e3fceaf`

## [V1.46.4](../../tree/v1.46.4)

### Source changes

- Compared with V1.46.3: 16 added/replacement and 5 removed/replaced source lines.

### Version identifiers

- Source SHA-256: `691a71fad0a0740094f874f60201c64e6eb0df8d92b93070de48fa0827fcaa53`
- Commit: `69d6c0ceb8a0c8aa2d30e8f0bd8030a1d6ae6aec`

## [V1.46.3](../../tree/v1.46.3)

### Source changes

- Compared with V1.46.2: 9 added/replacement and 7 removed/replaced source lines.

### Version identifiers

- Source SHA-256: `cf4679b0c6093e40deda847e7417cccaf469ebc819875105d896a2c6a36a90e4`
- Commit: `df4792d7acbbd2abf3f23d909dd0bef0b22e2676`

## [V1.46.2](../../tree/v1.46.2)

### Source changes

- Compared with V1.46.1: 9 added/replacement and 9 removed/replaced source lines.
- Changed function declarations: `attr436`, `circle`, `el`, `ellipse`, `flushPose377`, `g`, `leg`, `move`, `path`.

### Version identifiers

- Source SHA-256: `5198f4c53801f4409917e04f02ffb7c94a2a5c40067bf33a5cbfd9a58a59e105`
- Commit: `4163ca8442ee64701090d5fdede735f132f95809`

## [V1.46.1](../../tree/v1.46.1)

### Source changes

- Compared with V1.46: 26 added/replacement and 16 removed/replaced source lines.
- Changed function declarations: `attr436`, `circle`, `el`, `ellipse`, `flushPose377`, `g`, `leg`, `move`, `path`, `wNew`.

### Version identifiers

- Source SHA-256: `af562831cf4383175d7210b37c7307961e3488f7048ab7e8522d6a2bd4bd6141`
- Commit: `8b0e0fde6e05069c699ead35e92db6ca14e0d377`

## [V1.46](../../tree/v1.46)

### Source changes

- Compared with V1.45.3: 34 added/replacement and 5 removed/replaced source lines.
- Added functions: `shepherd146`, `shepherdPose146`.
- Changed function declarations: `attr436`, `circle`, `el`, `ellipse`, `flushPose377`, `g`, `human`, `leg`, `move`, `path`, `wDraw`.

### Version identifiers

- Source SHA-256: `2e81143751642a6f448d777d40181c4d56441b4ded5f46f5312c84438c954ded`
- Commit: `4574f818b9a3ba35dd7272f71c54e9be429bf276`

## [V1.45.3](../../tree/v1.45.3)

### Source changes

- Compared with V1.45.2: 10 added/replacement and 8 removed/replaced source lines.
- Changed function declarations: `attr436`, `circle`, `el`, `ellipse`, `flushPose377`, `g`, `leg`, `move`, `path`.

### Version identifiers

- Source SHA-256: `18ac3dba7f5a47f7f3e8b08a8b068ed6399e2b7d30b802a86966304048030a53`
- Commit: `c1ccea8c35ea7709d830bd71402427f38028b161`

## [V1.45.2](../../tree/v1.45.2)

### Source changes

- Compared with V1.45.1: 12 added/replacement and 6 removed/replaced source lines.

### Version identifiers

- Source SHA-256: `6561a38aad498539292bde0c9451084e26bff9439f8bcfab4c123870f343ee95`
- Commit: `d9e53e5d18bac6cf68c2086d9a9411ef00f14362`

## [V1.45.1](../../tree/v1.45.1)

### Source changes

- Compared with V1.45: 16 added/replacement and 12 removed/replaced source lines.

### Version identifiers

- Source SHA-256: `39365e83c9ed99758fb2458f61e9e95b5a6b84203629c80178b202ec23d047b6`
- Commit: `cb06cb3e26f6a60df32220792f0552640ab96e83`

## [V1.45](../../tree/v1.45)

### Source changes

- Compared with V1.44.2: 61 added/replacement and 5 removed/replaced source lines.
- Added functions: `jose145`.
- Changed function declarations: `attr436`, `circle`, `el`, `ellipse`, `flushPose377`, `g`, `human`, `leg`, `move`, `path`, `pose129`.

### Version identifiers

- Source SHA-256: `59aa551a8fb8059c34638c61f3fb5352cdd94d947839de63c0a48629e2ad660c`
- Commit: `bfbdcded8fff4fe84ece9eefe0f138ed0da3a520`

## [V1.44.2](../../tree/v1.44.2)

### Source changes

- Compared with V1.44.1: 18 added/replacement and 15 removed/replaced source lines.
- Changed function declarations: `attr436`, `circle`, `el`, `ellipse`, `flushPose377`, `g`, `leg`, `move`, `path`, `pose129`.

### Version identifiers

- Source SHA-256: `979d321c30647607fba1340a2e6fa1cf77832f0ca7c07a5f67d90bedb4e311ae`
- Commit: `089ec74d37c765070798aa11b5e03a08cb7b4c2c`

## [V1.44.1](../../tree/v1.44.1)

### Source changes

- Compared with V1.44: 34 added/replacement and 24 removed/replaced source lines.
- Changed function declarations: `attr436`, `circle`, `el`, `ellipse`, `flushPose377`, `g`, `leg`, `move`, `path`, `pose129`, `wDraw`.

### Version identifiers

- Source SHA-256: `3d116c3fe403862464be691742f051f2ae14b9450cd1a831b772a1706ee798f1`
- Commit: `ec0730765badb76d4b0982fcd9a238f01758933f`

## [V1.44](../../tree/v1.44)

### Source changes

- Compared with V1.43.6.8: 32 added/replacement and 7 removed/replaced source lines.
- Added functions: `mary144`.
- Changed function declarations: `attr436`, `circle`, `el`, `ellipse`, `flushPose377`, `g`, `human`, `leg`, `move`, `path`.

### Version identifiers

- Source SHA-256: `940c5fb25af1ab89e867686b5859530c26d3461546519483b0e98b62e07bd194`
- Commit: `aba872d377c7d944d794b8ed720fe8b8b9bdaaef`

## [V1.43.6.8](../../tree/v1.43.6.8)

### Source changes

- Compared with V1.43.6.7: 15 added/replacement and 17 removed/replaced source lines.
- Changed function declarations: `attr436`, `circle`, `effects17`, `el`, `ellipse`, `flushPose377`, `g`, `leg`, `move`, `path`, `wFrame`.

### Version identifiers

- Source SHA-256: `5440550809cb547c6daa025d912c03925c0e6e762362abccb4429c862a98546b`
- Commit: `7d7afa963943e20e1c6a50e442c43ec0404e4dbc`

## [V1.43.6.7](../../tree/v1.43.6.7)

### Source changes

- Compared with V1.43.6.6: 31 added/replacement and 16 removed/replaced source lines.
- Added functions: `meteorTest4367`.
- Changed function declarations: `attr436`, `circle`, `el`, `ellipse`, `flushPose377`, `g`, `leg`, `move`, `path`, `perfRecord343`, `wFrame`.

### Version identifiers

- Source SHA-256: `40db49679b1f7e34a0593af4214abac18d861c8d96b9bdf5d8eda68597c4e53a`
- Commit: `6901ee4d679ff4ca02edb168ed6c0757773bab86`

## [V1.43.6.6](../../tree/v1.43.6.6)

### Source changes

- Compared with V1.43.6.5: 11 added/replacement and 9 removed/replaced source lines.
- Changed function declarations: `attr436`, `circle`, `el`, `ellipse`, `flushPose377`, `g`, `leg`, `move`, `path`, `updateWind133`, `windMetaGet377`, `windTransform377`.

### Version identifiers

- Source SHA-256: `7d15c7ee18e0696a88d3f8f45592c939ca0f507f6668a28af5245454723f0533`
- Commit: `7ef2bac163ebef204b622b66430993222b460c98`

## [V1.43.6.5](../../tree/v1.43.6.5)

### Source changes

- Compared with V1.43.6.4: 13 added/replacement and 5 removed/replaced source lines.
- Changed function declarations: `attr436`, `circle`, `el`, `ellipse`, `flushPose377`, `g`, `leg`, `move`, `path`, `startDust133`, `updateWind133`, `windMetaGet377`, `windTransform377`.

### Version identifiers

- Source SHA-256: `a451da7b9e1817006fb96592b4840677947fda639b6491a0fc10368c111fa747`
- Commit: `89b4d0312c1a67bcdf1d438f8ae1d7099c3adcc4`

## [V1.43.6.4](../../tree/v1.43.6.4)

### Source changes

- Compared with V1.43.6.3: 9 added/replacement and 9 removed/replaced source lines.
- Changed function declarations: `attr436`, `circle`, `el`, `ellipse`, `flushPose377`, `g`, `leg`, `move`, `path`, `startDust133`, `updateWind133`, `windMetaGet377`, `windTransform377`.

### Version identifiers

- Source SHA-256: `7e49ea4a194682188bf77b266c8df32553c7f1fd570d189ff6797777ae127ec7`
- Commit: `8e019012f481a4382c6a2f5546e521b137819f78`

## [V1.43.6.3](../../tree/v1.43.6.3)

### Source changes

- Compared with V1.43.6.2: 8 added/replacement and 9 removed/replaced source lines.
- Changed function declarations: `attr436`, `circle`, `effects17`, `el`, `ellipse`, `flushPose377`, `g`, `leg`, `move`, `path`, `visible129`, `wFrame`.

### Version identifiers

- Source SHA-256: `9dc9e805fb936fe3b17e6fde1bee00acce613986ae1b89f831b1a8068c9afa76`
- Commit: `647a24c4a12bf3fc78b3f661984472fd43307016`

## [V1.43.6.2](../../tree/v1.43.6.2)

### Source changes

- Compared with V1.43.6.1: 5 added/replacement and 6 removed/replaced source lines.
- Changed function declarations: `attr436`, `circle`, `el`, `ellipse`, `flushPose377`, `g`, `leg`, `move`, `path`.

### Version identifiers

- Source SHA-256: `d824920e7ae25032705915ca3b11fc95cb89e63e5679627639f24e249d5e4bc8`
- Commit: `058e49cea61604a6c60ed180e3695e6c89a7ce83`

## [V1.43.6.1](../../tree/v1.43.6.1)

### Source changes

- Compared with V1.43.6: 24 added/replacement and 2 removed/replaced source lines.
- Added functions: `groupControls4361`.
- Changed function declarations: `attr436`, `circle`, `el`, `ellipse`, `flushPose377`, `g`, `leg`, `move`, `path`.

### Version identifiers

- Source SHA-256: `dc27aed43dd5d7900296563fb1c035e091a31f30b256013774a282d63b147af7`
- Commit: `089ccecf17cd80e1c1b9cd69c7470a56e234daf2`

## [V1.43.6](../../tree/v1.43.6)

### Source changes

- Compared with V1.43.5: 7 added/replacement and 7 removed/replaced source lines.
- Added functions: `attr436`.
- Changed function declarations: `circle`, `el`, `ellipse`, `flushPose377`, `g`, `lanternGround128`, `leg`, `move`, `path`, `perfRecord343`, `wFrame`.

### Version identifiers

- Source SHA-256: `795579b2d8de04e0b7de6d1395d69ec29ad1ebb9ab88a56f67e7d95c7d76eced`
- Commit: `3c63f064c5b91b6738c11e68ad036b964e8c0d2b`

## [V1.43.5](../../tree/v1.43.5)

### Source changes

- Compared with V1.43.4: 4 added/replacement and 4 removed/replaced source lines.

### Version identifiers

- Source SHA-256: `4d77c1df82fb68bd59c92af19145e7122ef4f6426ee72ac91a13e473538b0e79`
- Commit: `7099d48dcb83b5424cf2afe7dc83412de79e1f3f`

## [V1.43.4](../../tree/v1.43.4)

### Source changes

- Compared with V1.43.3: 6 added/replacement and 6 removed/replaced source lines.
- Changed function declarations: `pose129`.

### Version identifiers

- Source SHA-256: `58afc43d0b3dfb900285e73560bf18b3cf003dbfa28b25d3ca65793d8d1920a0`
- Commit: `942b37bfbeb00cb263da558fef12f0fc318f1da3`

## [V1.43.3](../../tree/v1.43.3)

### Source changes

- Compared with V1.43.2: 8 added/replacement and 6 removed/replaced source lines.
- Added functions: `babyPose433`.
- Changed function declarations: `pose129`.

### Version identifiers

- Source SHA-256: `5d81b939dd3620fd805d03273772d7eaa82e083581ca9094735aca7b35b750e5`
- Commit: `278a33d6c75b790d9ba118bbb81282b527ec4b5a`

## [V1.43.2](../../tree/v1.43.2)

### Source changes

- Compared with V1.43.1: 11 added/replacement and 5 removed/replaced source lines.

### Version identifiers

- Source SHA-256: `98790ca7e6d92a93647685dad3ace7d77168e09dbbec3008cd57c293ad3188d5`
- Commit: `fd20188cbbbdd9666c0267745872114350bed714`

## [V1.43.1](../../tree/v1.43.1)

### Source changes

- Compared with V1.43: 17 added/replacement and 12 removed/replaced source lines.

### Version identifiers

- Source SHA-256: `4f211607028778e315a6cfa005ae3c2d48d99247811fb58569c1e36ebe359ea6`
- Commit: `0c5b10a428560d39e6d8686d41bdfbeb253ae13a`

## [V1.43](../../tree/v1.43)

### Source changes

- Compared with V1.42.1: 19 added/replacement and 6 removed/replaced source lines.
- Changed function declarations: `human`, `pose129`.

### Version identifiers

- Source SHA-256: `a2760aa59ba2ab43ff2c34b06662f15e66a6929d6c40ce03e98c766b0b9c4676`
- Commit: `68c12f7a740a4e2ad367dfefb8a0049950ce08a8`

## [V1.42.1](../../tree/v1.42.1)

### Source changes

- Compared with V1.42: 19 added/replacement and 6 removed/replaced source lines.
- Added functions: `caravanPose421`.
- Changed function declarations: `camelGait36`, `wFrame`.

### Version identifiers

- Source SHA-256: `30a2886e2c81490f275590365b08f755276220a460dca9379df3d82a076ecd23`
- Commit: `4d097f733c69d46ab9a7154044ff1d5b894b2503`

## [V1.42](../../tree/v1.42)

### Source changes

- Compared with V1.41.7: 19 added/replacement and 6 removed/replaced source lines.
- Added functions: `drawSheepLeg142`.
- Changed function declarations: `gait`, `perfRecord343`.

### Version identifiers

- Source SHA-256: `59141bf4c25e1d229973929b74cad6e4e310d01ce8fc59d46b9fdd5b21837534`
- Commit: `05482bff94c68722f49259b4b8f75a567aa9408c`

## [V1.41.7](../../tree/v1.41.7)

### Source changes

- Compared with V1.41.6: 15 added/replacement and 3 removed/replaced source lines.
- Changed function declarations: `perfRecord343`.

### Version identifiers

- Source SHA-256: `79cbc457445c8f7435814c72c4720da85d15b32735e1d92830b60bf1c2ad4823`
- Commit: `3d7b73cae7cd640fbd215a18ee5c6c0b8e0a2675`

## [V1.41.6](../../tree/v1.41.6)

### Source changes

- Compared with V1.41.5: 23 added/replacement and 6 removed/replaced source lines.
- Changed function declarations: `perfRecord343`.

### Version identifiers

- Source SHA-256: `f82f008d1c7a1aba2dc7a2162b43fb20b67baf388789777debd9a2b17b5f8306`
- Commit: `68df86922b8940c22e6d5b32d84e4c52182c41d1`

## [V1.41.5](../../tree/v1.41.5)

### Source changes

- Compared with V1.41.4: 23 added/replacement and 19 removed/replaced source lines.
- Changed function declarations: `perfRecord343`.

### Version identifiers

- Source SHA-256: `f725742e733fdc6798e73a9d6ce1a114d57d56c107fa9b7a2c39e597e013a847`
- Commit: `058d88de08e29a39a10928d54e2b397c94a3b51b`

## [V1.41.4](../../tree/v1.41.4)

### Source changes

- Compared with V1.41.3: 24 added/replacement and 5 removed/replaced source lines.
- Changed function declarations: `perfRecord343`.

### Version identifiers

- Source SHA-256: `f94748e6f93e0d4b98d243c58485e8cb1abc3a7bba753446cf28d4c8d3785fbf`
- Commit: `4389f20ecb547e4b1b9b8d1bc9e7d18c5e004596`

## [V1.41.3](../../tree/v1.41.3)

### Source changes

- Compared with V1.41.2: 32 added/replacement and 37 removed/replaced source lines.
- Changed function declarations: `perfRecord343`.

### Version identifiers

- Source SHA-256: `6bccfe607a9cf6a1dc727fd8012bb8f8cec35bf87ac8cc0d8a2a2daae3132157`
- Commit: `a47b462b31ccf8c110c6a09cd401158128dc5fbf`

## [V1.41.2](../../tree/v1.41.2)

### Source changes

- Compared with V1.41.1: 30 added/replacement and 4 removed/replaced source lines.
- Changed function declarations: `perfRecord343`.

### Version identifiers

- Source SHA-256: `63c62efc36e6ce8562a40202805629cad71a9899e6e238a92482ede648275b7a`
- Commit: `86e177bd4697d7da03e0a2eb76fcc395974d769e`

## [V1.41.1](../../tree/v1.41.1)

### Source changes

- Compared with V1.41: 30 added/replacement and 2 removed/replaced source lines.
- Changed function declarations: `perfRecord343`.

### Version identifiers

- Source SHA-256: `eebcee3c733854552eca295f50d3d8b8018cfc3081a037e00687bee97a0f97f7`
- Commit: `5d4b5e14f0a59f5f4f725300fa115487deefd4fd`

## [V1.41](../../tree/v1.41)

### Source changes

- Compared with V1.40.2: 30 added/replacement and 20 removed/replaced source lines.
- Changed function declarations: `perfRecord343`.

### Version identifiers

- Source SHA-256: `28fd6e8664b8b0347664d75eed5ac5fcdf35fce13b07f8b86a9e051a3f93758c`
- Commit: `a6b9fb45c417e4426f2735053ce69be528088db4`

## [V1.40.2](../../tree/v1.40.2)

### Source changes

- Compared with V1.40.1: 4 added/replacement and 4 removed/replaced source lines.
- Changed function declarations: `herd114`, `perfRecord343`, `wNew`.

### Version identifiers

- Source SHA-256: `e07e7dab97b34e57db9e406181e7fd5df119490bc88fc200c7ba0f2bdb2f0eaf`
- Commit: `626ec9aaedc28ec5d53d3d74f0c0b3854c2d1a8a`

## [V1.40.1](../../tree/v1.40.1)

### Source changes

- Compared with V1.40: 7 added/replacement and 4 removed/replaced source lines.
- Added functions: `roadY1401`.
- Changed function declarations: `perfRecord343`, `wFrame`.

### Version identifiers

- Source SHA-256: `5bfff1d11cae055f026c88d3ce34a79f578415f0920ccb96b145ae2549195cd9`
- Commit: `87aa9937054d54c707157f15c791486ae275a3c0`

## [V1.40](../../tree/v1.40)

### Source changes

- Compared with V1.39.9: 39 added/replacement and 5 removed/replaced source lines.
- Added functions: `walkingSheep140`.
- Changed function declarations: `P`, `herd114`, `rnd`, `wDraw`, `wNew`.

### Version identifiers

- Source SHA-256: `096ee5c773c3a73d50c89cf0b86bcc0e83e42db5e4a5d1e4aa5091fea1058c97`
- Commit: `bb999eb5910f653229cdbbc3904589351936f07a`

## [V1.39.9](../../tree/v1.39.9)

### Source changes

- Compared with V1.39.8: 9 added/replacement and 1 removed/replaced source lines.

### Version identifiers

- Source SHA-256: `4a06af9a63fede043b66919b813097f18059890271a390892c599c2d628ae0a1`
- Commit: `9ef2b85daf897d07083fffc51dba0e20ff8071d0`

## [V1.39.8](../../tree/v1.39.8)

### Source changes

- Compared with V1.39.7: 14 added/replacement and 6 removed/replaced source lines.

### Version identifiers

- Source SHA-256: `ab5a7411cd13fc44bfc4674cb2ade6b3777fe15ceef4958418a0b7b20ccb2737`
- Commit: `9351b93cd4e597212efd3f049f79c0f4f0e0d2e9`

## [V1.39.7](../../tree/v1.39.7)

### Source changes

- Compared with V1.39.6: 21 added/replacement and 5 removed/replaced source lines.
- Added functions: `rnd397`.
- Changed function declarations: `jar34`.

### Version identifiers

- Source SHA-256: `bf51b0ac702462ab6bd585e31dc7f9dcacdf8f124e36039c5a30c5eb2680a84a`
- Commit: `062fbd582b152c75dc9da6c2d91a556bd546075c`

## [V1.39.6](../../tree/v1.39.6)

### Source changes

- Compared with V1.39.5: 15 added/replacement and 12 removed/replaced source lines.

### Version identifiers

- Source SHA-256: `a6f57d832e17b399c3f46917759245df1e244b6c3e52515c5b4dcd8f34f8c776`
- Commit: `c62ffc559f6d9fda8b9f68bbed5ac4032c5fc025`

## [V1.39.5](../../tree/v1.39.5)

### Source changes

- Compared with V1.39.4: 8 added/replacement and 8 removed/replaced source lines.

### Version identifiers

- Source SHA-256: `bb5632037d1f3ed5d3639df42776dffc2cb5bceab849064364c3913dbdcf9f53`
- Commit: `a88b1aaf25cc630a2588010851303e8d804b7405`

## [V1.39.4](../../tree/v1.39.4)

### Source changes

- Compared with V1.39.3: 9 added/replacement and 9 removed/replaced source lines.

### Version identifiers

- Source SHA-256: `e8acabc098b1f129e7d67eda4f88f08eb308ae88958453eda75ce2e0e1f97f4a`
- Commit: `a500d1b345996b65f3252247cc3f01386228a0a2`

## [V1.39.3](../../tree/v1.39.3)

### Source changes

- Compared with V1.39.2: 11 added/replacement and 11 removed/replaced source lines.
- Changed function declarations: `fur`.

### Version identifiers

- Source SHA-256: `b2eea02d61647a1dd2b2054ea4dcdb8a80db1680572b7b7178d94a3f1af63b1c`
- Commit: `2d0292da66206914ff027fbca9a3d453b670edbb`

## [V1.39.2](../../tree/v1.39.2)

### Source changes

- Compared with V1.39.1: 20 added/replacement and 15 removed/replaced source lines.

### Version identifiers

- Source SHA-256: `cd7125b580f2a099e1b3634b2b46a68a3720c9ecd624e69d7b142d9d9d419bdd`
- Commit: `f5db8c18dab5231543d8b2c3ca5ae25293636a9a`

## [V1.39.1](../../tree/v1.39.1)

### Source changes

- Compared with V1.39: 13 added/replacement and 8 removed/replaced source lines.

### Version identifiers

- Source SHA-256: `59dd040da734b69a43070780542a368f2baf7b64a84acb87fd04d5db2350c07b`
- Commit: `24f6a035c8bfec6d0ba9e01b90e26fe4e6d90905`

## [V1.39](../../tree/v1.39)

### Source changes

- Compared with V1.38.2: 30 added/replacement and 4 removed/replaced source lines.
- Added functions: `fur`, `grad`, `ox139`.
- Changed function declarations: `wDraw`.

### Version identifiers

- Source SHA-256: `af7259149c3d41a8f41179f5d7a7a55a469202eab5d328db085c9064ffcb3341`
- Commit: `394a065acf9deff0a7a273af479b2d8541499ead`

## [V1.38.2](../../tree/v1.38.2)

### Source changes

- Compared with V1.38.1: 6 added/replacement and 3 removed/replaced source lines.

### Version identifiers

- Source SHA-256: `677871db080cd19fc29b78b9bea59af487369420a064461f03349b1232bbb86c`
- Commit: `8250d5e1be206a79f169138f46639e47240aa356`

## [V1.38.1](../../tree/v1.38.1)

### Source changes

- Compared with V1.38: 19 added/replacement and 6 removed/replaced source lines.
- Changed function declarations: `wDraw`.

### Version identifiers

- Source SHA-256: `2426ceab8f1474c0aeecc9a93cb42411458d6d57d9dec677a629024abfddf4fd`
- Commit: `be49d34fddc71c51faed872fdac1634d86b0f4dd`

## [V1.38](../../tree/v1.38)

### Source changes

- Compared with V1.37.15: 32 added/replacement and 3 removed/replaced source lines.
- Added functions: `donkey138`.

### Version identifiers

- Source SHA-256: `8381d31416769378818714dd3afac3f989580a0e0732d44322cd10dc1b1edb54`
- Commit: `f254e37dfd789578df061d335d67759a83d33af9`

## [V1.37.15](../../tree/v1.37.15)

### Source changes

- Compared with V1.37.14.1: 15 added/replacement and 11 removed/replaced source lines.
- Added functions: `clock3715`.
- Changed function declarations: `perfRecord343`, `perfReset343`, `updateMeteors37121`, `wFrame`.

### Version identifiers

- Source SHA-256: `8c8813fafaa259c2fbb17e1f9e6b9ddefa9293c91a342c259cd0c75eae1dc30e`
- Commit: `66c38c165569c3b618dd2e3e8b1460edcb4f365d`

## [V1.37.14.1](../../tree/v1.37.14.1)

### Source changes

- Compared with V1.37.14: 16 added/replacement and 17 removed/replaced source lines.
- Removed functions: `paintMeteor37121`.

### Version identifiers

- Source SHA-256: `613a9ccfcfec554efe644ecb3fcecd63b83d2457f53427e00c4c22933255be15`
- Commit: `07864d31313abaffdd8f29c4fcfb905acc99a877`

## [V1.37.14](../../tree/v1.37.14)

### Source changes

- Compared with V1.37.13: 13 added/replacement and 5 removed/replaced source lines.
- Added functions: `cacheUpdate3714`.
- Changed function declarations: `perfRecord343`, `perfReset343`, `wFrame`.

### Version identifiers

- Source SHA-256: `9cb8007182f099c27a6a9c88fa74e4b58a47985a5fbc62d3100841b1b5b01ccb`
- Commit: `2f2bdc694c1217042ae09ea573e4d49f8e5a9165`

## [V1.37.13](../../tree/v1.37.13)

### Source changes

- Compared with V1.37.12.1: 17 added/replacement and 13 removed/replaced source lines.
- Added functions: `herdExited3713`, `lightFlicker3713`, `shadowAttrs3713`.
- Changed function declarations: `updateWind133`, `wFrame`, `windMetaGet377`, `windTransform377`.

### Version identifiers

- Source SHA-256: `4fa7cb46757b701d8d5f4e81cc768bd24a183f80c89bdce18570815392468b88`
- Commit: `4e78f262c0d3f20adccd2933ef7e78ec0cf9b6de`

## [V1.37.12.1](../../tree/v1.37.12.1)

### Source changes

- Compared with V1.37.12: 17 added/replacement and 4 removed/replaced source lines.
- Added functions: `paintMeteor37121`, `updateMeteors37121`.
- Changed function declarations: `wFrame`.

### Version identifiers

- Source SHA-256: `1c66ca729564361c2db87b7c0975c6a3e0f7850197b0fb6b29e6b43dd9ae78f4`
- Commit: `45a1206e4fa6eeb69a114ab35d009a48ad2a5e6c`

## [V1.37.12](../../tree/v1.37.12)

### Source changes

- Compared with V1.37.11: 16 added/replacement and 8 removed/replaced source lines.
- Added functions: `due3712`.
- Changed function declarations: `effects17`, `perfRecord343`, `perfReset343`, `updateSky120`, `wFrame`.

### Version identifiers

- Source SHA-256: `0476a21c04ba9a5bea3c3b64b799f46da8431fe14da4a1f3a9fcf951b4c4dd0a`
- Commit: `803b46789918ecb6aa94cfef008e49b372939e32`

## [V1.37.11](../../tree/v1.37.11)

### Source changes

- Compared with V1.37.10: 5 added/replacement and 3 removed/replaced source lines.
- Added functions: `visible3711`.
- Changed function declarations: `wFrame`.

### Version identifiers

- Source SHA-256: `cf7ab9cdd12bac90ad213fffbb93d391694823e210c9f0fa45179cb761dc525d`
- Commit: `318404e904994e403f2614d3d0ac308bbce2c322`

## [V1.37.10](../../tree/v1.37.10)

### Source changes

- Compared with V1.37.9: 19 added/replacement and 6 removed/replaced source lines.
- Added functions: `lampInfluence128`, `smoothShadow128`.
- Changed function declarations: `lanternGround128`.

### Version identifiers

- Source SHA-256: `801ae309264817acefa5b4211c1605d47b69bd85f23d87bad03d0fbfbee1bfda`
- Commit: `6e724178f80fdf92442bfb8fdaceccbff929d084`

## [V1.37.9](../../tree/v1.37.9)

### Source changes

- Compared with V1.37.8: 1 added/replacement and 1 removed/replaced source lines.

### Version identifiers

- Source SHA-256: `13c45d230dea5ffe9ccb8d4613fce822e66df718f86b47414cf564a35d2706df`
- Commit: `fc3caade3178dc20f16c6fbcd1ab2038f7f0f892`

## [V1.37.8](../../tree/v1.37.8)

### Source changes

- Compared with V1.37.7: 2 added/replacement and 2 removed/replaced source lines.

### Version identifiers

- Source SHA-256: `9add8455337f68cbecdfc78df88b8a9279cb0c0910db75852fe89ed3a40a7b8e`
- Commit: `880ef661670178718edf553d8f1c23c9a3dcb0f0`

## [V1.37.7](../../tree/v1.37.7)

### Source changes

- Compared with V1.37.6: 16 added/replacement and 16 removed/replaced source lines.
- Added functions: `flushPose377`, `windMetaGet377`, `windTransform377`.
- Changed function declarations: `addLamp17`, `camelGait36`, `circle`, `effects17`, `el`, `ellipse`, `g`, `leg`, `move`, `path`, `perfRecord343`, `update34`, `updateWind133`, `wFrame`, `wNew`.

### Version identifiers

- Source SHA-256: `a6d512fce65fa2f77cf535c4387f9399e104627354b0f2f0bd624fbafcf8a1a9`
- Commit: `5a86a2219c471e39718f12172860ecf2b8ed6893`

## [V1.37.6](../../tree/v1.37.6)

### Source changes

- Compared with V1.37.5: 6 added/replacement and 45 removed/replaced source lines.
- Removed functions: `behaviorTick`, `build`, `choices`, `frame`, `groupBuild`, `groupFrame`, `hideW`, `nextBehavior`, `projectAnimal`, `resetBehavior`, `startAllTurns`, `startTurn`, `triggerEvent`.
- Changed function declarations: `circle`, `el`, `ellipse`, `g`, `gait`, `leg`, `move`, `path`, `wFrame`.

### Version identifiers

- Source SHA-256: `fa7783720a2afa583166aab64ac6a97bb381aa83d5d3a5230f673844f5257da5`
- Commit: `8b18c5c20e220a726be1ecbe716918825a88aeb7`

## [V1.37.5](../../tree/v1.37.5)

### Source changes

- Compared with V1.37.4: 1 added/replacement and 1 removed/replaced source lines.

### Version identifiers

- Source SHA-256: `d3ff59bc1f27b3c6887a3b2552224afee0323032c181ea6bfe2dc3e51225bf22`
- Commit: `b609d3591a46494c8fad5b1160b1b628c61daf54`

## [V1.37.4](../../tree/v1.37.4)

### Source changes

- Compared with V1.37.3: 1 added/replacement and 1 removed/replaced source lines.

### Version identifiers

- Source SHA-256: `597dc175683565a7f1aaa6f516193361a5479276146db7af0e2c599fa472be62`
- Commit: `daa7447c0c047e4b4a8b415a7f866c028dbdb5dc`

## [V1.37.3](../../tree/v1.37.3)

### Source changes

- Compared with V1.37.2: 3 added/replacement and 3 removed/replaced source lines.
- Changed function declarations: `wFrame`, `wNew`.

### Version identifiers

- Source SHA-256: `9ab9666cc06afa68628da4aecb9e728a5e01236e01d0f339a4d7942f99371c44`
- Commit: `b0ef425aef7575bb3c6eec9188ae071d8f8b0ffe`

## [V1.37.2](../../tree/v1.37.2)

### Source changes

- Compared with V1.37.1: 4 added/replacement and 4 removed/replaced source lines.

### Version identifiers

- Source SHA-256: `b394099a301fc70ad05ac7f731c205ad990fe1e24ac78354d4a0e8140fcd2b9c`
- Commit: `f8f7c54b1198b787cfe5e711fe2f37e5845b7d0f`

## [V1.37.1](../../tree/v1.37.1)

### Source changes

- Compared with V1.37: 16 added/replacement and 16 removed/replaced source lines.

### Version identifiers

- Source SHA-256: `43d3c813416f2ab89bd6992bfc5b952abeb4aca375489e0b96407e990223503a`
- Commit: `dbde14ce0715c9cf135cf57af3768a67f02fe3f9`

## [V1.37](../../tree/v1.37)

### Source changes

- Compared with V1.36.2: 35 added/replacement and 2 removed/replaced source lines.
- Changed function declarations: `pose129`, `restingLamb126`.

### Version identifiers

- Source SHA-256: `c0b3b9a1bf17dd6700903e0e7407df7a089dd3e0ef592ff56af5cbd92dd0c285`
- Commit: `d2b0fbd1ec1fd2592c6a4010273d7574b5e58090`

## [V1.36.2](../../tree/v1.36.2)

### Source changes

- Compared with V1.36.1: 25 added/replacement and 7 removed/replaced source lines.

### Version identifiers

- Source SHA-256: `957df93f6a8c10bfd3d03292ae9d4ac823df0af3d47484aad293822fc9aa8fb2`
- Commit: `d3e3ec9c0bdc732c16e97a21636995586205a57a`

## [V1.36.1](../../tree/v1.36.1)

### Source changes

- Compared with V1.36: 16 added/replacement and 15 removed/replaced source lines.

### Version identifiers

- Source SHA-256: `e8ef4330993a3f4afd0be9ca277ff9c6c52bca777d6af8bc4d8975a6bef4edd5`
- Commit: `27ebd7428ab7a3457b9e18a62fe6c449c548be87`

## [V1.36](../../tree/v1.36)

### Source changes

- Compared with V1.35.8: 28 added/replacement and 7 removed/replaced source lines.
- Added functions: `camelGait36`.
- Changed function declarations: `wFrame`.

### Version identifiers

- Source SHA-256: `495206cff1238f0eb5adc119c9786fc8d3c6e329e215274505d9a100abbcd04e`
- Commit: `d186cf89cbd05a9b90df34a2065fdaa621fe2bac`

## [V1.35.8](../../tree/v1.35.8)

### Source changes

- Compared with V1.35.7: 6 added/replacement and 6 removed/replaced source lines.

### Version identifiers

- Source SHA-256: `84ead8cc5b814d060ff21ef7cd15e176a9b2c93d633124d4eb9ab38df686184f`
- Commit: `1da4c60af1e1945db1a3ab6db3ff5c7b6470b133`

## [V1.35.7](../../tree/v1.35.7)

### Source changes

- Compared with V1.35.6: 6 added/replacement and 6 removed/replaced source lines.

### Version identifiers

- Source SHA-256: `02c77883a62918157658f7bd60bb3c655ed3b06c796584909f800314e620c7e3`
- Commit: `cedfe1139871b50186217a3100157be4901c02bf`

## [V1.35.6](../../tree/v1.35.6)

### Source changes

- Compared with V1.35.5: 14 added/replacement and 10 removed/replaced source lines.
- Changed function declarations: `effects17`.

### Version identifiers

- Source SHA-256: `35b38082cd2ba8afc5724887818891247ca96474b46d5ca5fdcbef8a3f5a8cc4`
- Commit: `fc66c5cab0c984a9edc4c441e4fd4db280afaac6`

## [V1.35.5](../../tree/v1.35.5)

### Source changes

- Compared with V1.35.4: 6 added/replacement and 6 removed/replaced source lines.

### Version identifiers

- Source SHA-256: `5dc0ed05f8e5c311d471888734feadb26b9578739f9de079982db0cfcdc33ebc`
- Commit: `98dece0f1062cca1d4811bd67f97434634bb8185`

## [V1.35.4](../../tree/v1.35.4)

### Source changes

- Compared with V1.35.3: 12 added/replacement and 7 removed/replaced source lines.

### Version identifiers

- Source SHA-256: `8de4a911f46800b47d9c47739963cb973a33f8fc14c2053bb67476b5a8022810`
- Commit: `b28cad5efaf74eab777c1f5c0ea68aadb2db7791`

## [V1.35.3](../../tree/v1.35.3)

### Source changes

- Compared with V1.35.2: 10 added/replacement and 10 removed/replaced source lines.

### Version identifiers

- Source SHA-256: `82684f14215bd28d29d4a24bca0ee55cc3ed95796f0f36755a577aaa5991431e`
- Commit: `607a93407de239562be3621fb1f557a0ad67765d`

## [V1.35.2](../../tree/v1.35.2)

### Source changes

- Compared with V1.35.1: 14 added/replacement and 9 removed/replaced source lines.
- Changed function declarations: `effects17`.

### Version identifiers

- Source SHA-256: `2694aab08b67a719bfee71ecc300922613df215c8018990bd0b9821588b51680`
- Commit: `eac87daceab62de438f131267477c120ef6ea457`

## [V1.35.1](../../tree/v1.35.1)

### Source changes

- Compared with V1.35: 19 added/replacement and 10 removed/replaced source lines.
- Changed function declarations: `effects17`.

### Version identifiers

- Source SHA-256: `687452326500d65e56d96dc094fc7377737e8a8b3123dfe11a6855e8df7e77d7`
- Commit: `8a9d5dab8b5e0e2c81ea9ce769512f8b915f73ec`

## [V1.35](../../tree/v1.35)

### Source changes

- Compared with V1.34.6: 23 added/replacement and 6 removed/replaced source lines.
- Added functions: `P`, `grazer135`, `rnd`.
- Changed function declarations: `effects17`.

### Version identifiers

- Source SHA-256: `070e3b672b56aa4d8628c6bbc1d01b0bff8739113258d522e2d3c39e97ab5b9c`
- Commit: `e4f1b9a734f061c20defe209c893927022f1586b`

## [V1.34.6](../../tree/v1.34.6)

### Source changes

- Compared with V1.34.5: 22 added/replacement and 8 removed/replaced source lines.
- Changed function declarations: `timber130`.

### Version identifiers

- Source SHA-256: `6df0c77238969da68c497495aca181c40e25a9ad65de8b7f3b708b0d2d2e4150`
- Commit: `72cf6c22e94adfe07eed42a31cc485f2b482b687`

## [V1.34.5](../../tree/v1.34.5)

### Source changes

- Compared with V1.34.4: 8 added/replacement and 7 removed/replaced source lines.

### Version identifiers

- Source SHA-256: `7ce5b0a8116a44fa3c627313f96173a9dea096f3e7a0e1e217d23142cc1b014e`
- Commit: `6cc164e18b44fd588fff65db18ffd77119e0116d`

## [V1.34.4](../../tree/v1.34.4)

### Source changes

- Compared with V1.34.3: 22 added/replacement and 5 removed/replaced source lines.

### Version identifiers

- Source SHA-256: `1cf9d9b7567d5e8753385770cf703f22a020bdc53a16ef8cd9630304c99e0a02`
- Commit: `77d9f5b95105b86be720bee5fcb8eeaa9ba39e09`

## [V1.34.3](../../tree/v1.34.3)

### Source changes

- Compared with V1.34.2: 12 added/replacement and 4 removed/replaced source lines.
- Added functions: `perfRecord343`, `perfReset343`.
- Changed function declarations: `frame`, `wFrame`.

### Version identifiers

- Source SHA-256: `113c3951d807df6926693798d855ef83e44b503c6f8e47faa0240eedc092c4e9`
- Commit: `8825584131aab3c8652b7626ff44072d5ca3e96d`

## [V1.34.2](../../tree/v1.34.2)

### Source changes

- Compared with V1.34.1: 5 added/replacement and 3 removed/replaced source lines.

### Version identifiers

- Source SHA-256: `66d51234204fd9c75738c5574e4798136379066be6f0bbeafd4f88555a5ac504`
- Commit: `2fa51506a6c8b5ea835559525219d429ce3d989c`

## [V1.34.1](../../tree/v1.34.1)

### Source changes

- Compared with V1.34: 15 added/replacement and 7 removed/replaced source lines.
- Changed function declarations: `jar34`.

### Version identifiers

- Source SHA-256: `2dd3798476bf5499d8a9253705141407eabaf8c99b0e322ee667c983162bd0b5`
- Commit: `129b710e2b2930fdf9fa2ca24c787a8a04d9b2ed`

## [V1.34](../../tree/v1.34)

### Source changes

- Compared with V1.33.1: 24 added/replacement and 2 removed/replaced source lines.
- Added functions: `jar34`, `p34`, `rnd34`, `update34`.
- Changed function declarations: `wFrame`.

### Version identifiers

- Source SHA-256: `fc0c6f2f296c9baae8424095f211f8dd16950d5b8e4c4265e77b4bedcdaeb40d`
- Commit: `bf655149e16fa45a62bc6512ef8aaaa12928a97f`

## [V1.33.1](../../tree/v1.33.1)

### Source changes

- Compared with V1.33: 9 added/replacement and 8 removed/replaced source lines.
- Changed function declarations: `tree`, `updateWind133`, `wDraw`, `windAt133`.

### Version identifiers

- Source SHA-256: `cc8afb4770cee664f4e491115715e0c1d9ae618d061dae74b79969bcc639af89`
- Commit: `a8ab737a5289c1f8a54e54eaafc1c0c37f76ab58`

## [V1.33](../../tree/v1.33)

### Source changes

- Compared with V1.32: 21 added/replacement and 8 removed/replaced source lines.
- Added functions: `startDust133`, `startWind133`, `updateWind133`, `windAt133`.
- Changed function declarations: `tree`, `tuft`, `update113`, `wDraw`, `wFrame`.

### Version identifiers

- Source SHA-256: `5c5522500d71db2aeb1566fa6955abd8db46193b8eaf70a23ae134ffbe966cac`
- Commit: `aeb403ffd0dd3d4e5ff0a0ad8c8f0ec77690511c`

## [V1.32](../../tree/v1.32)

### Source changes

- Compared with V1.31: 19 added/replacement and 4 removed/replaced source lines.
- Added functions: `rnd132`, `stone132`.
- Changed function declarations: `house`.

### Version identifiers

- Source SHA-256: `1a6ffd3c63e1f88c9d8ce1a58b4df8fd8ed342959cdca80f814a2aeaf5e9966f`
- Commit: `892ba295de91354d3ad6aa5c4436adbdc8eb9efd`

## [V1.31](../../tree/v1.31)

### Source changes

- Compared with V1.30.1: 22 added/replacement and 1 removed/replaced source lines.
- Added functions: `rock`, `tree`, `tuft`.

### Version identifiers

- Source SHA-256: `450c7ba1aa9907f4af84b04aa8cf30935e9685337da33445771fe1b50e29674b`
- Commit: `f5ea1900060bdaf87ebf92e37ebb5ae377e0cc26`

## [V1.30.1](../../tree/v1.30.1)

### Source changes

- Compared with V1.30: 2 added/replacement and 2 removed/replaced source lines.
- Changed function declarations: `wFrame`.

### Version identifiers

- Source SHA-256: `030466b2edc2ff400d6c6d9861ec99f1c15b53be7630cc8951f6ab12a4871636`
- Commit: `915f536173d51ebed22bf25a8b53ad66bd477047`

## [V1.30](../../tree/v1.30)

### Source changes

- Compared with V1.29: 11 added/replacement and 6 removed/replaced source lines.
- Added functions: `line130`, `rand130`, `timber130`.

### Version identifiers

- Source SHA-256: `38c586e3d7f61284734f7dc75af134b4ee423964c77f25ca0d61cc95c0e3f48d`
- Commit: `f191eb2d9e54dc3d5eef41354e1a5538f82e5595`

## [V1.29](../../tree/v1.29)

### Source changes

- Compared with V1.28: 17 added/replacement and 6 removed/replaced source lines.
- Added functions: `envelope129`, `pose129`, `start129`, `stop129`, `tick129`, `visible129`.
- Changed function declarations: `herd114`, `hideW`, `update113`, `wDraw`, `wFrame`.

### Version identifiers

- Source SHA-256: `a20655c02659c87b3465368ba33d365082e2d7ef7187abceacf8846d2c277868`
- Commit: `5b679b0ae7365a9bda1ba451e2da7b9a4264fd7e`

## [V1.28](../../tree/v1.28)

### Source changes

- Compared with V1.26: 27 added/replacement and 3 removed/replaced source lines.
- Added functions: `lanternGround128`, `lighting128`.
- Changed function declarations: `wFrame`, `wNew`.

### Version identifiers

- Source SHA-256: `b8cbea2965d44a56d8f14453a5b37b4c770c5ded097c869ff6215b71ef4af07d`
- Commit: `81063b43e2c43262e497e43758cecb337447b0c1`

## [V1.26](../../tree/v1.26)

### Source changes

- Compared with V1.25: 11 added/replacement and 10 removed/replaced source lines.
- Added functions: `restingLamb126`.
- Changed function declarations: `animal`, `wActor`, `wDraw`, `wFrame`.

### Version identifiers

- Source SHA-256: `4c93c9970f4ae43970da3050dbd4a0753ccec91d7487baca0ebf4202bdadc18c`
- Commit: `54b0c48b91835c6d438efea378f040ab97c1d580`

## [V1.25](../../tree/v1.25)

### Source changes

- Compared with V1.24: 3 added/replacement and 3 removed/replaced source lines.
- Changed function declarations: `human`, `wDraw`.

### Version identifiers

- Source SHA-256: `00b15baac51e8909a0ef073e2282fba617320de2bf35d29c5d5b9e4e6768e55b`
- Commit: `19c69c53b766a16a43480c29309d1a0c6c67da15`

## [V1.24](../../tree/v1.24)

### Source changes

- Compared with V1.23: 15 added/replacement and 4 removed/replaced source lines.
- Changed function declarations: `makeAngel113`, `update113`.

### Version identifiers

- Source SHA-256: `c71648f404a4e796993d9631d8e090bdb9c9ea16491f0718602202cfd37ae965`
- Commit: `e4e0f208bec786b4a8f6114852758c886e5f7db7`

## [V1.23](../../tree/v1.23)

### Source changes

- Compared with V1.22: 2 added/replacement and 2 removed/replaced source lines.
- Changed function declarations: `wFrame`.

### Version identifiers

- Source SHA-256: `2222fba33ab36a270bdf3ee839de2c4188360afa1a1cb99d00066862437f30fb`
- Commit: `0c409ea66b6112e669ba28de18369941addf57ad`

## [V1.22](../../tree/v1.22)

### Source changes

- Compared with V1.21: 4 added/replacement and 4 removed/replaced source lines.
- Changed function declarations: `animal`, `wActor`, `wFrame`.

### Version identifiers

- Source SHA-256: `00adb686e1ae3de200e7aa77e9554fd55b9a6d5c42f66257d4eb8963a222f265`
- Commit: `62d2da91ba5a84bf0c385dda1d1136fe2627e205`

## [V1.21](../../tree/v1.21)

### Source changes

- Compared with V1.20: 15 added/replacement and 2 removed/replaced source lines.
- Changed function declarations: `updateSky120`.

### Version identifiers

- Source SHA-256: `030a6b6fa54dfcf01c61d76bd132dc57e6732cf788c03e3c908038dcae3a7831`
- Commit: `ff184b5ad52905791bedd180440b8ec7571327ad`

## [V1.20](../../tree/v1.20)

### Source changes

- Compared with V1.19: 3 added/replacement and 3 removed/replaced source lines.
- Added functions: `updateSky120`.
- Changed function declarations: `wFrame`.

### Version identifiers

- Source SHA-256: `61f9dd680a4b58121652925c570866e1687732f57a7b1ebe8d7a046dd35b059f`
- Commit: `4022a9e74c8f93989e7b71b9bf085504f614d4f4`

## [V1.19](../../tree/v1.19)

### Source changes

- Compared with V1.18: 4 added/replacement and 4 removed/replaced source lines.
- Changed function declarations: `wFrame`.

### Version identifiers

- Source SHA-256: `72f9b4c3242aa890fa526fe3419533b2cfc5d2dba5b73f0b310fd4f1340a2c20`
- Commit: `9e75de03ad3f3033c17ee0312c09c31acf8b680a`

## [V1.18](../../tree/v1.18)

### Source changes

- Compared with V1.17: 5 added/replacement and 5 removed/replaced source lines.
- Changed function declarations: `effects17`.

### Version identifiers

- Source SHA-256: `77732351dbd049516d0ca2587290b5f54cf66bf5b18f457b1770446a651cd416`
- Commit: `fe9bef41f55a57a942753b8a3af81cc0422d0e5f`

## [V1.17](../../tree/v1.17)

### Source changes

- Compared with V1.16: 1 added/replacement and 1 removed/replaced source lines.

### Version identifiers

- Source SHA-256: `e39db0286884cf6e784b2b0ec0299977c05654a77f385c938c65a4702be5ec03`
- Commit: `c49968024d9271d24ac610e5652555a5510d9079`

## [V1.16](../../tree/v1.16)

### Source changes

- Compared with V1.15: 2 added/replacement and 2 removed/replaced source lines.
- Changed function declarations: `wFrame`.

### Version identifiers

- Source SHA-256: `faeebb77440cd7b2e15beed32c5fd43181990937d2c0244ad666b8296472b81e`
- Commit: `201723f5d4ac9fa70a99efbdfd5fc730c824d2ef`

## [V1.15](../../tree/v1.15)

### Source changes

- Compared with V1.14: 2 added/replacement and 2 removed/replaced source lines.
- Changed function declarations: `wNew`.

### Version identifiers

- Source SHA-256: `f6b84fabd0ecc49d6950fd8948e5f8eb5cb6c0a31f36ca7442e657e25cdff00c`
- Commit: `75c8a7462dcb6fad3fc9804a165c113dfdd6c1ac`

## [V1.14](../../tree/v1.14)

### Source changes

- Compared with V1.13: 6 added/replacement and 4 removed/replaced source lines.
- Added functions: `herd114`.
- Changed function declarations: `wDraw`, `wFrame`, `wNew`.

### Version identifiers

- Source SHA-256: `b533dc2ecd84bc41f2b84ffede400ff987a53b57ab8cb819bc4b7473efc568c6`
- Commit: `025961479f3ab271081f5a8ef83c064eec35b0c2`

## [V1.13](../../tree/v1.13)

### Source changes

- Compared with V1.12: 19 added/replacement and 2 removed/replaced source lines.
- Added functions: `makeAngel113`, `update113`.
- Changed function declarations: `wFrame`.

### Version identifiers

- Source SHA-256: `75f11f079d93c7edddebe0c9c7d23f1f49c1c07912b6bcfa02c3166ea5a36baf`
- Commit: `ef10b39fba51664bab428630b6afebf236c6be23`

## [V1.12](../../tree/v1.12)

### Source changes

- Compared with V1.11: 6 added/replacement and 5 removed/replaced source lines.
- Added functions: `faceLine`.
- Changed function declarations: `frame`, `groupFrame`, `human`, `wDraw`.

### Version identifiers

- Source SHA-256: `be89cd10d1577026964fa70ffdcc926b1afd430ce85ed5d8d02abf4dfb2e9cd1`
- Commit: `caed53cfeb716436a1f0a6a1517ce1b65bb7a41f`

## [V1.11](../../tree/v1.11)

### Source changes

- Compared with V1.10: 9 added/replacement and 3 removed/replaced source lines.
- Added functions: `frontAnimal111`.
- Removed functions: `restingOx110`.

### Version identifiers

- Source SHA-256: `8fd8261ca00d4bd8185c6c4fac224d48f9fe9ad2bdb7daab99ede4c91b0b070f`
- Commit: `76512547c38f4a31f71ba2dc10a992c867e987b4`

## [V1.10](../../tree/v1.10)

### Source changes

- Compared with V1.9: 6 added/replacement and 4 removed/replaced source lines.
- Added functions: `restingOx110`.
- Changed function declarations: `wFrame`.

### Version identifiers

- Source SHA-256: `abc56c15c7bfa2df06c65a216b958a143ad63d423a167cdb8523e4da8ef01882`
- Commit: `3f5bb627e92155dd8163a7e44f76b229325f80b1`

## [V1.9](../../tree/v1.9)

### Source changes

- Compared with V1.8: 6 added/replacement and 8 removed/replaced source lines.
- Changed function declarations: `wFrame`.

### Version identifiers

- Source SHA-256: `1436b5879129f8bfc04116223651a0f5af2747062109f9327623abb8bdda12b1`
- Commit: `9c4750ee3280b80e795986cfbfa31a04a6ce114e`

## [V1.8](../../tree/v1.8)

### Source changes

- Compared with V1.7: 18 added/replacement and 4 removed/replaced source lines.
- Added functions: `house`, `townPath`.
- Changed function declarations: `effects17`.

### Version identifiers

- Source SHA-256: `4a0aebfdbc8a145cd8b541a0374fe09587c5c0cd847f8962884807f51c815b0b`
- Commit: `aa611e711842c60c0989eca62f31d26bb77e7464`

## [V1.7](../../tree/v1.7)

### Source changes

- Compared with V1.6: 9 added/replacement and 4 removed/replaced source lines.
- Added functions: `addLamp17`, `effects17`.
- Changed function declarations: `wFrame`, `wNew`.

### Version identifiers

- Source SHA-256: `b59c1395b42c074e1ce1ca804b860944931cbd47e89d5634c0c986222f162ef4`
- Commit: `6759925859a0d27e587031129cb28cf475c15c86`

## [V1.6](../../tree/v1.6)

### Source changes

- Compared with V1.5: 11 added/replacement and 1 removed/replaced source lines.
- Added functions: `hideW`, `wActor`, `wDraw`, `wFrame`, `wNew`.

### Version identifiers

- Source SHA-256: `e4a8bc3d91f6120748b4c0dbd805aeeb0db7c1722a979ed335d1476641433b87`
- Commit: `1a275ec84865f9a7e4a2587b3f02c738c156bb6b`

## [V1.5](../../tree/v1.5)

### Source changes

- Compared with V1.4: 18 added/replacement and 6 removed/replaced source lines.
- Added functions: `projectAnimal`, `startAllTurns`, `startTurn`.
- Changed function declarations: `groupBuild`, `groupFrame`, `triggerEvent`.

### Version identifiers

- Source SHA-256: `2e7fa25e7c2ee240ed3fa777d6b2e14a4127db92231d14fd5ea4c20bc2ae10e7`
- Commit: `62374ec6b3e6cff4a70f92e7409c274129901d37`

## [V1.4](../../tree/v1.4)

### Source changes

- Compared with V1.3: 11 added/replacement and 4 removed/replaced source lines.
- Added functions: `groupBuild`, `groupFrame`, `triggerEvent`.
- Changed function declarations: `circle`, `el`, `ellipse`, `frame`, `g`, `gait`, `leg`, `move`, `path`.

### Version identifiers

- Source SHA-256: `ad4c4caf44bc3a21210ad562aaa5c8b7c31ae8bb677221e72f6f5990317b110d`
- Commit: `0ecf7c4d8df6931ac6c4e7c93e47b60a8f01de29`

## [V1.3](../../tree/v1.3)

### Source changes

- Compared with V1.2: 20 added/replacement and 5 removed/replaced source lines.
- Added functions: `behaviorTick`, `nextBehavior`, `resetBehavior`.
- Changed function declarations: `choices`, `frame`, `gait`.

### Version identifiers

- Source SHA-256: `669c20508da440a21c0b7770f86422c75f53fbc667b550e707ba1050729de1bd`
- Commit: `71673c1c7cbbd7a7b4b917c090af1cae52f28b08`

## [V1.2](../../tree/v1.2)

### Source changes

- Compared with V1.1: 6 added/replacement and 3 removed/replaced source lines.
- Changed function declarations: `build`, `choices`, `frame`, `gait`.

### Version identifiers

- Source SHA-256: `4c4ed2890bde2a6788d3dc2fddddb9b50e5aec0cc6b667ef4a5bfc545118e169`
- Commit: `40d01d36d64bda24ee11ea3803ed5a9655332d23`

## [V1.1](../../tree/v1.1)

### Source changes

- Compared with Original prototype – Animation Lab: 6 added/replacement and 4 removed/replaced source lines.
- Added functions: `gait`, `leg`.
- Changed function declarations: `animal`, `build`, `choices`, `circle`, `el`, `ellipse`, `frame`, `g`, `human`, `move`, `path`.

### Version identifiers

- Source SHA-256: `8e2691bcd39f6d37ab985e12e09e4076f5e35e7009837e6c12772f6f01134ce8`
- Commit: `7cf1174c89420fea6096af443df90b8ac5ddf329`

## [V1.0](../../tree/v1.0)

Original Animation Lab prototype.

### Source changes

- Added functions: `animal`, `build`, `choices`, `circle`, `el`, `ellipse`, `g`, `human`, `move`, `path`.
- Removed functions: `glow`.
- Changed function declarations: `frame`.

### Version identifiers

- Source SHA-256: `68213ea6e25463da25c35e9086e6af5b37f430ca1df362c3ee343e6187a205a3`
- Commit: `5537796c23a2913c1cd3e654492bd91424a764e9`

