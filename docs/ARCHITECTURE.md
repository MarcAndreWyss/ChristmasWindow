# Architecture overview

The application is a standalone HTML document containing CSS, static SVG and one JavaScript block. `initializeChristmasWindow` encapsulates application state; `initializeApplication` binds controls and schedules animation frames.

`COLORS` is the central palette. Specialized create functions construct figures and animals. Pose functions include `updateShepherdLegPose`, `updateShepherdStaffPose` and `updateActorSecondaryPose`. `interactionController` coordinates interactions; `updateInteractionPose` handles reactions. `animationScheduler` schedules subsystems, `bitmapCache` manages rasterized layers, and `performanceMonitor` collects runtime metrics. See the embedded DEVELOPER GUIDE for source navigation.

## Decisions and remaining coupling

Preserve the offline single-file design, SVG drawing order, random sequence, positional hot-path parameters and selected geometry literals. DOM IDs, event semantics and CSV schema are stable interfaces. Tests and references are external to the runtime.

- V1.48.14.8: `updateAngelPoses` receives five typed settings from `updateAngelsAndDust`; interaction state remains an indirect dependency.
- V1.48.14.9: private `WindSettings` snapshot refreshed before frames, on UI invalidation and weather commands. Cloud and meteor updates receive visibility parameters; wind remains dependent on simulation state.
- V1.48.14.10: typed local lighting snapshot per `updateActors` call; explicit route, ambient light, halo and illuminated dust inputs. Rendering and simulation coupling remains.
- V1.48.14.11: explicit automatic-event, reaction and halo inputs for interaction scheduling and family poses. Dispatcher reads controls; manual feedback remains coupled to the DOM.
- V1.48.14.12: explicit performance profile and dashboard inputs; bitmap cache receives activation and error callback. Diagnostics retain live simulation and DOM resource dependencies. SVG and feedback DOM remain intentional.
- V1.48.14.13–V1.48.14.15: no intended runtime architecture changes. Regression harness and documentation work.

UI reads at orchestration boundaries are intentional. Further diagnostics decoupling is optional and requires behavior and performance review.

- V1.48.14.16: test infrastructure and version identifier only.
- V1.48.14.17: shared sheep path drawer and independent seeded fleece streams; internal bitmap-cache diagnostics in English. No changes to settings or initialization order.
