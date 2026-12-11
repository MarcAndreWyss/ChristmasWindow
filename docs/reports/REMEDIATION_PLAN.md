# Historical remediation plan

Baseline: V1.48.14.14. This plan records historical proposals; current priorities are in the roadmap.


| Stage | Findings | Deliverable and acceptance |
|---|---|---|
| 1 — documentation (.15 if HTML changes) | A01, A04, A05, A10, A11 | Correct embedded guide and source map; distinguish historical evidence from current policy; owner verifies security settings. Compare executable script/CSS/SVG before and after documentation edits. |
| 2 — test infrastructure (.16 if application changes) | A02, A06, A07, A08, A13, A14, A17 | Compiler API check with fixtures; language parity and dynamic labels; file navigation offline; configurable baseline; timeout and structured reports; compiler version assertion; regression shape checks. Run full CI. |
| 3 — targeted code review (.17 onward if needed) | A15, A16, A18 | Standardize internal diagnostics; inspect remaining function and settings semantics; only consolidate helpers with demonstrated benefit and deterministic equivalence. |
| 4 — release validation | A01, A03 | Semantic historical motion mapping to V1.26; screenshot baselines; extended runtime and resource measurements with reviewed thresholds. |
| 5 — maintenance | A09, A12 | Review dependency updates and vulnerability evidence; preserve byte-oriented Git attributes unless owner approves scoped change. |

Do not increment the application version for external-only documentation or test changes unless owner chooses otherwise. Do not promote a reference until reviewed. No historical tag rewrite. Re-audit findings after each stage and record evidence, not just status labels.
