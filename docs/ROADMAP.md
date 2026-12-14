# Development roadmap and backlog

Planning baseline: V1.50.4, 2026-12-14. This is the active planning document, not a replacement for historical audit evidence or release acceptance records. See [development policy](DEVELOPMENT.md) and [release evidence](reports/RELEASE_CHECKLIST.md).

## Owner-approved direction

Preserve the appearance and motion of existing figures and animations for now. Defer cosmetic perfection and gait refinements; revisit them only when the owner chooses. New features and events may reuse existing assets and motion without redesigning them. Prioritize preparation of the first public release over new features. The existing V1.50.0 functionality is sufficient for that goal; defer functional and content development until after publication unless a release blocker requires a change. Preserve the standalone offline runtime, physical window mask, historical V1.26 reference, central palette, localization and existing quality gates.

## Completed milestones

- V1.49.0: stable technical baseline, reviewed runtime criteria and private release.
- V1.50.0: localized attribution, AI transparency and offline license information; prior private release.
- V1.50.2: prior technical version tagged `v1.50.2`; synchronizes the embedded NOTICE text with the repository NOTICE file and updates the application version identifier. No animation, artwork or application behavior changes. Public distribution clearance remains pending.

## Active backlog

The following priorities are proposals for owner review; no version allocation or implementation is implied.

| ID | Priority | Task | Acceptance / scope |
|---|---|---|---|
| F01 | Post-publication | Settings export/import and reset | Evaluate explicit offline JSON configuration transfer; validate schema, ranges and types before applying; preserve defaults and existing control semantics. |
| F02 | Post-publication | Scene presets | Reuse existing lighting, weather, route and interaction controls; define owner-approved presets and deterministic application order. |
| F03 | Post-publication | Coordinated scene events | Evaluate sequences of existing manual and automatic events; define timing, conflict handling, pause and cancellation before implementation. |
| F04 | Post-publication | Installation operation | Evaluate a clean display mode and optional startup configuration; preserve the physical mask and browser fullscreen restrictions. |
| F05 | Post-publication | Content and atmosphere | Explore additional events and scene elements with owner approval; no redesign of existing figures or motion. |
| T01 | Deferred | Historical motion coverage (A01) | Accepted partial scope; retain tests and document untested actor geometry and scene integration. |
| T02 | Deferred | Native visibility automation (A03) | Keep experimental diagnostics separate; manual evidence and limitations remain documented. |
| T03 | As needed | Localization and accessibility (A06) | Expand targeted coverage for new features; existing checks are not exhaustive. |
| T04 | Ongoing | Security and dependencies (A09/A10) | Review updates, scans, repository settings; retain limitations of earlier reviews. |
| T05 | As needed | Architecture and helpers (A15/A18) | Refactor only for demonstrated benefit with regression evidence. |
| P01 | Before public distribution | Publication clearance | Complete rights/provenance, history/privacy, third-party notices, preliminary legal assessment and owner approval per [licensing policy](LICENSING.md). |

### Optional future rendering performance investigation

Investigate rendering performance across hardware configurations and display resolutions only if practical demand justifies further work. Potential areas include Full HD, QHD and 4K UHD, CPU and GPU utilization, frame timing, hardware acceleration, SVG rendering versus optional bitmap caching, browser energy-saving features and operating system power management (including Windows Efficiency Mode).

Any optimization should be based on controlled measurements and preserve visual appearance, animation behavior and functional correctness. No optimization work or performance targets are currently committed. This investigation is not a prerequisite for public release.

## Next milestone: first public release

Prepare V1.50.4 for the first public release. Validate the version identifier and unchanged embedded legal texts, then obtain explicit owner approval after reviewing all publication gates and remaining risks. Follow the [publication checklist](PUBLICATION_CHECKLIST.md) and the [licensing policy](LICENSING.md). Keep the repository private until the owner explicitly approves publication. Do not rewrite historical commits or tags, including `v1.50.1` and `v1.50.2`. Documentation-only corrections may be made in separate commits without changing the application artifact or moving the tag. If a release blocker requires runtime changes, follow the normal version and quality policy.

## Maintenance of this document

Update status and evidence links when work is accepted. Keep historical audit reports intact; consult the [final technical audit](reports/FINAL_TECHNICAL_AUDIT.md), [quality gates](reports/QUALITY_GATES.md) and [remediation plan](reports/REMEDIATION_PLAN.md) for original findings. Verify historical identifiers in a clone containing the tags as required by development policy. Do not treat a deferred task as completed or private technical acceptance as public distribution clearance.
