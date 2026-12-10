# Extended runtime stability — V1.50.0

- Date: 2026-12-10 (UTC)
- Source commit: `8cf3dcf28abf0706365bc421f8a6761c80aa4ba7`
- GitHub run: [48478353234](https://github.com/MarcAndreWyss/ChristmasWindow/actions/runs/48478353234), run 1, attempt 1
- Browser: 159.0.8154.6
- Scenario: mixed, performance recording default (artifact name)
- Original artifact: `ChristmasWindow-v1.50.0-run1-attempt1-8cf3dcf-extended-runtime-stability-20261210-051743Z-mixed-60min-perf-default.zip`
- Artifact SHA-256: `f41af5b8c643883e24145f75079c511ea28e02bc819456cc38079ff6d83f44c8`
- Raw JSON SHA-256: `c9c0eb6a2e2ff88510ff69c07d70dccc3a377073cd54cb17812f0ac0bda5112a`

## Results

The report records status `completed`, 3600.096789783 seconds, 72 cycles and 74 samples. Post-GC heap: initial 1.946 MiB, maximum 4.331 MiB, final 4.108 MiB. Ordinary least-squares slope excluding the first two samples: +0.406 MiB/hour. This is descriptive, not an acceptance threshold. Event listeners: 30 initially, 56 after initialization and at the end. Documents: 1 initially, maximum 2, final 1. DOM nodes: 6645 initially, maximum 7411, final 7072.

All 72 visibility pairs were visible-to-visible; native background coverage is not established. This run does not prove absence of leaks, measure total process/GPU memory or establish public release clearance. The JSON does not record an application SHA-256; the source commit identifies the tested revision. The original ZIP should be retained separately. The JSON is preserved unchanged alongside this report.
