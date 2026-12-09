# Approved screenshot baselines

The ten PNGs are the reviewed actual captures from V1.50.0 visual-regression CI run 90 (PR #29, run ID 48354968750). Each matched its repeated capture exactly in RGB. Differences from the previous references are confined to the header following the addition of the Information button. The capture environment metadata is in `environment.json`; `SHA256SUMS` records the approved PNG bytes.

Never automatically replace these files. See `docs/VISUAL_REGRESSION.md` for the review and promotion procedure. Independent CI validation is required before release.
