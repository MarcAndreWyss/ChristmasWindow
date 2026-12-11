# Final technical audit and consolidation


Review basis: V1.48.14.24. This review does not replace the original consistency audit. Source inspection and owner-provided evidence are distinguished from fresh test execution. V1.48.14.25 is the consolidation candidate, not stable-release authorization.

| Finding | Disposition | Evidence and residual scope |
|---|---|---|
| A01 | Partial | Historical reference exists; `test_historical_motion.py` checks generic gait and current sheep profile. Dedicated shepherd, actual actor geometry and scene integration remain outside historical equivalence coverage; see `../HISTORICAL_MOTION.md`. |
| A02 | Addressed | `test_typescript.py` invokes `check_direct_any.cjs` with positive and negative fixtures; nested any is outside scope. |
| A03 | Partial | Ten mandatory screenshot baselines and extended runtime workflow exist; owner reports successful CI. Numeric resource acceptance and candidate-specific extended evidence remain open. |
| A04 | Addressed | Embedded source map lists 26 sections; repository policy is external. |
| A05 | Addressed | Development guide distinguishes historical evidence from fresh CI; original evidence remains in Git. |
| A06 | Partial | Catalog parity, placeholders, static markers, selected dynamic labels and language switching tested; not exhaustive dynamic localization/accessibility coverage. |
| A07 | Addressed | `test_offline.py` navigates actual file URI in offline context and checks external requests and errors. |
| A08 | Addressed | `CW_PREVIOUS_REF` and `CW_REF` overrides; deliberate reference review required by development policy. |
| A09 | Addressed with residual risk | Direct pins and monthly Dependabot configuration exist; transitive dependencies and OS packages not fully locked. Live scheduled execution not verified. |
| A10 | Addressed with residual risk | Security review records owner screenshots and local Gitleaks results; scans precede final .24 commit and do not prove absence of secrets. |
| A11 | Superseded | Import guide and separate inventory no longer active; Git history is authoritative. |
| A12 | Retain | Byte-preserving `* -text` policy retained to protect historical hashes. |
| A13 | Addressed | Runner discovers tests, records duration, timeout, exit code and status in JSON. |
| A14 | Addressed | Compiler version assertion requires TypeScript 5.8.3. |
| A15 | Defer | No broad architecture refactor justified by this review; preserve behavior. |
| A16 | Addressed | Internal diagnostics use English: `PNG encoding failed` and `Bitmap cache`. |
| A17 | Mostly addressed | Explicit frame/layer dimensions checked before zip; dedicated negative fixtures added in .25. |
| A18 | Defer | Scoped sheep helpers retained; no demonstrated benefit from consolidation sufficient to justify geometry or RNG risk. |

## Scope limitations

Historical motion, localization and native visibility coverage remain limited. See [quality gates](QUALITY_GATES.md) for recorded runtime results and [roadmap](../ROADMAP.md) for current priorities.
