# Visual regression

The test captures ten scenarios defined in `tests/visual/scenarios.json`, twice in fresh Chromium pages, using seed 12345, a controlled animation clock at 60 Hz, device scale 1, explicit locale and viewport. Captures are of the visible viewport, not fullscreen mode or the entire scrollable settings panel. The version label and live diagnostics panel are hidden without removing their layout boxes. Lighting scenarios exercise existing controls; there is no separate daylight mode. The application itself is not modified by the test on disk.

## Candidate review and baseline approval

The initial candidate CI run published `visual-regression` containing actual and repeated PNGs, differences where applicable, environment metadata and results. During initial candidate collection, missing baselines were reported as candidates, not as successful baseline comparisons. Nonzero repeat differences now fail the test. Browser errors and capture failures fail the test.

Review the images and repeat differences, including the recorded browser and fonts. Approve only suitable candidates, copy the corresponding `*-actual.png` files to `tests/visual/baselines/<scenario-id>.png`, and commit them in a separate reviewed change. Do not copy repeat or diff images. Update `SHA256SUMS` and `environment.json` in the same reviewed change. All ten approved baselines are now mandatory in local tests and CI; missing, unexpected or modified PNGs fail checksum validation before capture. Existing baselines always enforce exact RGB equality and repeatability; no tolerance is silently applied. Any future tolerance must be justified by measured variation and approved. A browser or runner image change may require a reviewed baseline refresh. Local captures on other operating systems are diagnostic only.

Run `python tests/test_visual_regression.py` independently or use the standard runner (900-second minimum timeout for this module). Outputs are ignored by Git and uploaded by CI. Red pixels in difference images mark changed RGB pixels. The approved baselines are mandatory in CI. Repeat the checks on the intended release revision. Fullscreen and additional animation timestamps remain future coverage.

## Playwright 1.65.3 baseline migration

The dependency update from Playwright 1.57.0 to 1.65.3 changes Chromium from 143.0.7499.4 to 159.0.8154.6. Historical CI produced ten deterministic candidate captures with small RGB differences from the previous references. The reviewed candidates replace the ten baseline PNGs together with their checksums and environment metadata. Exact RGB equality and repeatability remain mandatory; no tolerance or application change is introduced. The refreshed baselines require successful CI verification before merge.

## V1.50.0 information button baseline refresh

Historical CI produced ten repeatable candidate captures. The previous reference PNGs in the artifact match the repository baseline bytes. Eight scenarios changed by 6,090 pixels and two English scenarios by 5,964 pixels; all changes are confined to header rows 12–42 (zero-based coordinates). All repeated captures match exactly in RGB. The reviewed actual captures replace the ten baseline PNGs with updated checksums and capture environment metadata. The application and test tolerance remain unchanged. Subsequent V1.50.2 CI passed exact comparisons; V1.50.3 quality checks were reported successful by the owner; V1.50.4 quality checks were reported successful by the owner. For V1.50.5 and later releases, consult the quality-check results for the exact release revision. The exterior installation photograph in the README is documentation, not a regression baseline.
