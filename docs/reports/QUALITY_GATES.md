# Proposed quality gates

These are proposed acceptance criteria, not current test results. Owner approval is required before treating new thresholds as binding.

## Every application change

- Node syntax and TypeScript 5.8.3 strict check with no unused locals/parameters; compiler API direct-any check with fixtures.
- All registered test modules pass in one CI run; report individual exit codes, duration and timeouts. Timeout is not pass.
- Catalog key and placeholder parity, dynamic language switch, valid DOM references and no unexpected browser errors.
- Deterministic SVG regression against designated technical baseline; explicit capture dimensions and seed; any intended differences reviewed.
- Preserve offline single-file architecture, public DOM IDs, CSV schema, drawing order and random sequence unless explicitly approved.
- Application identity, documentation and changelog agree; historical files and tags remain unchanged.

## Stable release additional gates

- Actual file:// launch with network blocked; no unexpected external requests.
- Semantic motion comparison with historical V1.26, with documented mapping and reviewed tolerances rather than raw cross-architecture SVG equality.
- Reviewed screenshot baselines across representative viewport sizes, both languages and lighting/weather states. Document browser, fonts and pixel tolerance.
- Proposed extended test: at least 60 minutes with representative interaction, cache toggling and visibility transitions. Record heap, nodes, frame timing and errors; establish baseline and agree numeric thresholds before declaring pass. Short performance measurement is not a leak test.
- Dependency and security review, current GitHub settings verified by owner, current history scan and backup verification.
- No unresolved P0/P1 unless explicitly reclassified with evidence; remaining P2–P4 disposition documented.
