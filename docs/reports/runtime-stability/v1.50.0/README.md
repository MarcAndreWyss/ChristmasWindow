# Extended runtime stability — V1.50.0

- Date: 2026-12-10 (UTC)
- Browser: 159.0.8154.6
- Scenario: mixed, performance recording default (artifact name)

## Results

The report records status `completed`, 3600.096789783 seconds, 72 cycles and 74 samples. Post-GC heap: initial 1.946 MiB, maximum 4.331 MiB, final 4.108 MiB. Ordinary least-squares slope excluding the first two samples: +0.406 MiB/hour. This is descriptive, not an acceptance threshold. Event listeners: 30 initially, 56 after initialization and at the end. Documents: 1 initially, maximum 2, final 1. DOM nodes: 6645 initially, maximum 7411, final 7072.

All 72 visibility pairs were visible-to-visible; native background coverage is not established. This run does not prove absence of leaks, measure total process/GPU memory or establish public release clearance. The JSON does not record an application SHA-256; the exact application bytes cannot be established from these measurements alone. The accompanying JSON retains measurements but omits historical execution identifiers.
