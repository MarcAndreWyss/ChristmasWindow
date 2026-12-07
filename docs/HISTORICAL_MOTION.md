# Historical motion regression

The authoritative historical source is `reference/animationslabor_v1_26.html`.
The test executes its actual `gait` function and the current `updateWalkingGait`
function in isolated Node VM contexts, capturing joint commands instead of SVG.
No historical file or production motion code is modified.

| Historical mapping | Current mapping | Acceptance |
|---|---|---|
| `rigs`, `i`, `animal`, `l1`, `l2` | `legRigs`, `legIndex`, `isAnimal`, `upperLegLength`, `lowerLegLength` | Matched synthetic geometry (48 human / 53 animal units per segment) |
| `gait(t,k,false,0)` | `updateWalkingGait(context,t,k)` | Same time and stride multiplier |
| `move` leg/knee/foot rotation | `transformBodyPart` rotation | Absolute difference below 1e-9 degrees; finite values |
| Historical animal footfall phases | Current animal footfall phases | 0, 0.5, 0.75, 0.25 cycles |
| Historical deformable-leg predecessor | Current `drawSheepLeg` arguments | Current profile pinned separately: 0.72 lift multiplier and 0.20 radian hoof swing; not historical equality |

Sample 0–2.6 seconds inclusive at 0.01-second intervals, with stride multipliers
0.5, 1 and 1.5. The generic gait uses a 1.3-second cycle, 48-unit stride and
0.65 stance fraction. These are solver inputs, not measured scene speed.
The numerical tolerance is proposed for equivalent arithmetic, not a visual
acceptance threshold. The sheep profile records an existing difference, not
an assertion that the difference was historically approved.

## Remaining historical validation

The dedicated shepherd solver uses distance-driven phase, different leg geometry,
7-unit lift, squared-sine swing and heel/toe articulation. It is not covered by
matched generic human rigs. Actual actor geometry, scene translation and speed,
arm/head/body movement, interaction poses, wind, sheep path rendering and full
scene timing require separate semantic or rendered checks. The historical
window drives gait from distance; the test does not execute that integration.
The current sheep test captures solver arguments, not rendered hoof positions.
Existing SVG regression tests remain complementary. The stable-release historical
motion gate remains open until remaining mappings and tolerances are reviewed.
