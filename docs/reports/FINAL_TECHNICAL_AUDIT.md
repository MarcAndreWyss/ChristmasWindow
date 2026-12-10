# Final technical audit and consolidation

Commit identifiers in this report describe the original evidence before the identity rewrite. The corresponding rewritten review basis is `9291a13f9583ed603f1e25f9cdaff5881ef634c9`; the final-default runtime commit corresponds to `8512f89299af0103b5574bfcae20344193267105`.

Review basis: V1.48.14.24, tag target `a398da83f99eda725d90fafe12fda45ab4fae894` in the owner-provided tag listing. This review does not replace the original consistency audit. Source inspection and owner-provided evidence are distinguished from fresh test execution. V1.48.14.25 is the consolidation candidate, not stable-release authorization.

| Finding | Disposition | Evidence and residual scope |
|---|---|---|
| A01 | Partial | Historical reference exists; `test_historical_motion.py` checks generic gait and current sheep profile. Dedicated shepherd, actual actor geometry and scene integration remain outside historical equivalence coverage; see `../HISTORICAL_MOTION.md`. |
| A02 | Addressed | `test_typescript.py` invokes `check_direct_any.cjs` with positive and negative fixtures; nested any is outside scope. |
| A03 | Partial | Ten mandatory screenshot baselines and extended runtime workflow exist; owner reports successful PR #19 CI. Numeric resource acceptance and candidate-specific extended evidence remain open. |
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

## Release decision

No new P0 finding established by this targeted review. A01 and A03 remain partial; A06 retains coverage limitations. Do not silently close these findings. Owner must approve residual scope or require further tests before V1.49.0. Existing runtime reports are observational, not proof of leak freedom. Native Edge report for .23 contains two hidden intervals of approximately 34.6 and 35.5 seconds with unchanged simulation time at the transition boundaries and no captured errors. Automated native visibility remains experimental; simulated branch coverage is separate. No new numeric resource limits are imposed by this review.

Historical tags and reference bytes are not changed. Historical digest verification requires a real clone containing tags; the source export alone cannot provide that evidence. Full candidate CI and final release packaging remain pending.

## V1.49.0 candidate disposition

The owner accepts the existing A01 historical motion scope, approves numeric runtime criteria and four test runs for A03, and requests expanded localization tests for A06. A01 is accepted with the limitations above, not exhaustive historical equivalence. A06 adds live static marker and accessibility checks, playback formatting, dashboard meter labels and a controlled interaction-feedback fixture. Full dynamic localization and accessibility auditing remain outside this scope. Candidate CI and A03 evidence remain pending.

A03 acceptance criteria and the four-run evidence table are now recorded in [QUALITY_GATES.md](QUALITY_GATES.md). Numeric acceptance and candidate-specific evidence remain open. The five dependency updates passed the combined quality workflow #81; manual runtime workflows still require candidate execution.

The four prior-default V1.49.0 runtime reports are recorded in QUALITY_GATES.md. The startup default changes require fresh candidate evidence; native background validation and final acceptance remain open.

Final-default A03 reports on `7baaba2` complete all four runs and meet all three numeric limits. Manual native evidence for V1.49.0 is accepted with the documented limitations. See QUALITY_GATES.md for run identifiers, measurements and remaining evidence requirements. A03 final acceptance remains pending workflow log review and final CI; no application changes are proposed.
