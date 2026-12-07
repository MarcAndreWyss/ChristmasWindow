# Visual regression

The test captures ten scenarios defined in `tests/visual/scenarios.json`, twice in fresh Chromium pages, using seed 12345, a controlled animation clock at 60 Hz, device scale 1, explicit locale and viewport. Captures are of the visible viewport, not fullscreen mode or the entire scrollable settings panel. The version label and live diagnostics panel are hidden without removing their layout boxes. Lighting scenarios exercise existing controls; there is no separate daylight mode. The application itself is not modified by the test on disk.

## Candidate review and baseline approval

The first CI run publishes `visual-regression` containing actual and repeated PNGs, differences where applicable, environment metadata and results. Missing baselines are reported as candidates, not as successful baseline comparisons. Nonzero repeat differences in candidate mode are recorded for investigation, not treated as a passed repeatability check. Browser errors and capture failures fail the test.

Review the images and repeat differences, including the recorded browser and fonts. Approve only suitable candidates, copy the corresponding `*-actual.png` files to `tests/visual/baselines/<scenario-id>.png`, and commit them in a separate reviewed change. Do not copy repeat or diff images. Enable `CW_VISUAL_REQUIRE_BASELINES=1` in CI once all ten are approved. Existing baselines always enforce exact RGB equality and repeatability; no tolerance is silently applied. Any future tolerance must be justified by measured variation and approved. A browser or runner image change may require a reviewed baseline refresh. Local captures on other operating systems are diagnostic only.

Run `python tests/test_visual_regression.py` independently or use the standard runner (900-second minimum timeout for this module). Outputs are ignored by Git and uploaded by CI. Red pixels in difference images mark changed RGB pixels. The stable-release visual quality gate remains open until approved baselines and repeatability are verified in CI. Fullscreen and additional animation timestamps remain future coverage.
