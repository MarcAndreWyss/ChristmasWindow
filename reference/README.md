# Reference archive

This directory contains historical source material used by selected tests and
for comparison. It is not a collection of current application releases.
Preserve these files unchanged; update this inventory when references or their
test roles change.

## Animationslabor

| File | Role | Use |
|---|---|---|
| `animationslabor_v1_26.html` | Authoritative historical Animation Lab source | Used by `tests/test_historical_motion.py`; the generic gait comparison is partial, as described in [historical motion regression](../docs/HISTORICAL_MOTION.md). |


## Christmas Window V1.48.14 snapshots

| File | Role | Use |
|---|---|---|
| `christmas-window-v1.48.14.5.html` | Technical comparison baseline; not evidence of historically correct motion | Default `REF` in `tests/common.py`; used by `tests/test_animation_regression.py`. |
| `christmas-window-v1.48.14.7.html` | Historical settings comparison | Used by `tests/test_angel_settings.py`. |
| `christmas-window-v1.48.14.8.html` | Historical settings comparison | Used by `tests/test_wind_settings.py`. |
| `christmas-window-v1.48.14.9.html` | Historical intermediate snapshot | Retained for historical comparison; no direct active test reference identified. |
| `christmas-window-v1.48.14.10.html` | Historical intermediate snapshot | Retained for historical comparison; no direct active test reference identified. |
| `christmas-window-v1.48.14.11.html` | Historical intermediate snapshot | Retained for historical comparison; no direct active test reference identified. |
| `christmas-window-v1.48.14.12.html` | Historical intermediate snapshot | Retained for historical comparison; no direct active test reference identified. |
| `christmas-window-v1.48.14.13.html` | Historical snapshot and regression comparison | Used by `tests/test_animation_regression.py` as its previous-version reference. |

The `.13` snapshot is 611,592 bytes and has SHA-256
`1e748f2738478b58fbf9327a4209af02603c6d8a49fe1b1ec800ac504c67a708`.
The recovered source archive contains the same bytes and internal application
version `1.48.14.13`.

### Relationship to tag `v1.48.14.14`

The annotated tag `v1.48.14.14` points to commit
`4d0fd8ab8bb4d7b909751393bf08ecbf83ad32f1`. In that tag:

- The application file `christmas-window.html` identifies itself as
  `1.48.14.14`.
- The commit records the recovered `.14` source snapshot as 611,690 bytes,
  SHA-256
  `c8ce327a67e1b5465f67abc6dfc9796db931d7f237d020477f4c2fb955e97aa2`.
- The additional file `reference/christmas-window-v1.48.14.13.html` is the
  distinct predecessor snapshot described above; its internal version is
  `1.48.14.13`.

Thus the `.13` reference filename and internal version are intentional and
are not a mislabeled `.14` application file. The `.14` application snapshot
belongs to the tagged tree as `christmas-window.html`, not as a file in this
`reference/` directory on `main`.

## Maintenance rules

- Do not edit historical HTML snapshots to make them resemble current code.
- Do not treat a technical comparison baseline as proof of historical
  behavioral or visual fidelity.
- Keep test references and their environment-variable overrides documented
  alongside the relevant test configuration.
- Historical files outside the current `main` tree remain accessible through
  their Git tags and commits; do not copy them into `main` solely to make the
  current directory look complete.
