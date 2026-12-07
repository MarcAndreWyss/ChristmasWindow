# Migration validation

The following records the initial migration baseline, not the current status of subsequent GitHub checks.

- Four input archives and nested ZIPs passed CRC validation.
- 1,110 archive entries inventoried, including nested files.
- 328 tagged application snapshots verified byte-for-byte against their recorded SHA-256 after cloning the initial bundle.
- Git fsck passed; current application matches v1.48.14.14.
- Strict TypeScript 5.8.3 and JavaScript syntax test passed after cloning.
- Original test reports are preserved; the recovered V1.26 (Animation Lab) is now available but not behaviorally validated.
- Full browser suite, CI on GitHub, Windows script execution, secret review and long-duration tests remain pending.
- Source-level changelog is automated, with editorial summaries for recent releases; historical intent and dates are not asserted.
