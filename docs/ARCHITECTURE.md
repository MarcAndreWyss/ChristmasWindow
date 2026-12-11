# Architecture overview

This document describes the runtime architecture of V1.50.2. Christmas Window is a standalone HTML document containing CSS, localized controls, static SVG and one JavaScript application. SVG is both the artwork and the primary render target. No build step, server or external runtime library is required.

The immediately invoked `initializeChristmasWindow` function encapsulates application state. The embedded **DEVELOPER GUIDE** and `SECTION:` markers provide detailed source navigation.

## Component overview

```mermaid
flowchart TD
    Startup[Scene construction and initializeApplication] --> Controls[UI controls and localization]
    Startup --> Frame[animationFrame / runAnimationFrame]
    Controls --> State[Control values and simulation state]
    Controls --> Scheduler[Frame and subsystem scheduling]
    Frame --> Scheduler
    Frame --> State
    Frame --> Systems[Herd, caravan, atmosphere, lighting and angels]
    State --> Systems
    Systems --> Pose[Pose batching]
    Systems --> SVG[Live SVG scene]
    Pose --> SVG
    Controls --> Cache[Optional bitmap cache]
    SVG --> Cache
    Frame --> Monitor[Optional performance monitoring]
    Monitor --> Dashboard[Dashboard and CSV export]
```

This is a conceptual view of runtime responsibilities and data flow, not an exhaustive call graph. Subsystems share mutable state and DOM resources; their interfaces do not imply full isolation.

| Component | Responsibility |
| --- | --- |
| `DOM_ID`, `COLORS`, central configuration | Stable element identifiers, artwork palette, geometry, timing and other configuration |
| Figure and scene factories | Construct SVG artwork, actors, animals and scenery |
| `simulationClock` | Playback state and simulation time |
| `frameDeadline`, `animationScheduler` | Frame admission, subsystem update deadlines and counters |
| `herdSystem`, `herdState`, `herdLifecycle` | Walking actors, route layers, movement and actor reuse |
| `interactionController` | Event timing, reactions and movement speed modulation |
| `caravanSystem`, `atmosphereSystem`, `angelSystem` | Distant caravan, weather, sky, ambient effects and angels |
| `poseBatch`, `lightingSystem` | Batched joint transforms and scene and actor lighting |
| `bitmapCache` | Optional rasterization of selected SVG layers and resource lifecycle |
| `performanceMonitor`, `frameStatusSystem` | Runtime sampling, dashboard, status and diagnostics |

## Application lifecycle

The outer function resolves static palette references and constructs scene resources in source order. `initializeApplication` localizes the interface, sets version labels, binds workspace, interaction, weather, cache, diagnostics, playback and language controls, then requests the first animation frame. Controls are bound only after the scene resources and subsystems exist.

`animationFrame` wraps `runAnimationFrame` with error handling. Each frame callback refreshes wind settings, updates the meteor clock and counts the callback. Hidden frames suspend sampling, invalidate scheduling, discard buffered wind time and rebase the simulation clock and frame deadline. Visible frames are admitted according to the selected frame-rate cap.

An admitted frame advances simulation time using the playback rate, checks subsystem deadlines, updates wind and interactions, advances herd movement and updates poses. Joint transforms are flushed before actor lighting; the batch is ended even if an update throws. Angel updates, status and scheduler accounting follow, then optional performance sampling and the next animation frame request.

## State and control boundaries

State is encapsulated by the outer function but is not uniformly isolated behind subsystem interfaces. The DOM holds control values; orchestration functions read these values and pass selected settings explicitly. UI events invalidate scheduled updates through `requestSceneUpdate`. Workspace preferences are session-local; reload restores defaults.

`herdState` owns active walking actors, leader position and waiting time; `herdLifecycle` owns pooled actors and removes lighting resources when recycling. Stationary, nativity and grazing actors retain live SVG nodes and actor-local state. The interaction controller can mutate a sheep's rest timer through a borrowed actor reference. Frozen subsystem interfaces do not freeze these objects.

Wind settings are refreshed as a shared snapshot; `windUpdateBuffer` accumulates simulation time between wind updates and `windState` holds weather event state. Local lighting settings are read at the actor update boundary. Interaction scheduling and family poses receive explicit settings, while manual feedback remains coupled to the DOM.

## Rendering and animation

The scene uses a 1920 × 1080 SVG coordinate system with two 704-unit visible window areas, a 136-unit central gap and 188-unit outer margins. See the [README](../README.md) for the original installation geometry. SVG painter order determines layering and must be preserved.

`COLORS` centralizes the palette. Specialized construction and pose functions, including `updateShepherdLegPose`, `updateShepherdStaffPose` and `updateActorSecondaryPose`, update actor geometry and transforms. `updateInteractionPose` handles reactions. The shared sheep path drawer and independent seeded fleece streams support consistent sheep construction. Actor pose batching caches applied joint values and commits pending transforms before lighting reads them.

Wall-clock milliseconds, simulation seconds and subsystem render cadence are distinct. Meteor timing is not scaled by playback rate in the same way as ordinary simulation time. Frame and subsystem deadlines limit update frequency; visibility culling and hidden-frame handling avoid unnecessary work and movement catch-up. The optional `seed` URL parameter selects a seeded random source for reproducible scene generation. Regression tests also control frame timestamps; preserve random-stream ordering and update order when refactoring.

## Bitmap cache and diagnostics

SVG rendering is the default. The optional `bitmapCache` rasterizes selected layers and owns generated image entries and their URLs. Asynchronous results must respect the generation token and release obsolete resources. Cache failures fall back to SVG rendering. The configured raw RGBA pixel budget is 96 MiB; this is not a measurement or guarantee of total browser or GPU memory usage.

Performance recording is disabled by default. `performanceMonitor` samples wall-clock timing and live runtime resources when enabled, supports dashboard reporting and CSV export, and also maintains timing used by meteor updates. Diagnostics are observational rather than proof of resource stability. The optional `runtimeDiagnostics=1` URL parameter exposes read-only performance, simulation and cache snapshots through `window.__cwRuntimeDiagnostics`; normal startup exposes no such probe.

See [runtime stability](RUNTIME_STABILITY.md) for measurement scope and limitations.

## Localization and application interfaces

`GERMAN_MESSAGES` and `ENGLISH_MESSAGES` hold the message catalogs. `translate` resolves message keys and parameters; `localizeStaticInterface` processes static markers and translated attributes. The language selector refreshes static and selected dynamic presentation, including playback labels, feedback and diagnostics. The interface supports German (Switzerland) and English.

DOM IDs, event semantics and CSV column order and value types are compatibility-sensitive interfaces. Preserve them unless an intentional change is reviewed together with its tests and consumers. The runtime diagnostics probe is opt-in; this document does not establish a general public JavaScript API.

## Architectural decisions and remaining coupling

- Preserve the offline single-file runtime; keep development tools, tests and references external to it.
- Preserve SVG painter order, random sequence and pose batching as observable dependencies.
- Retain selected geometry literals, mathematical coefficients and positional hot-path parameters where abstraction would obscure artwork or introduce unnecessary allocations.
- Keep control reads at orchestration boundaries where appropriate. Diagnostics still sample live simulation state and DOM resources; cache feedback and SVG resources remain at the cache boundary.
- Consider further input snapshots or diagnostics decoupling only after behavior and performance review. Existing coupling is not by itself a demonstrated defect.

Historical architecture changes are recorded in the [changelog](../CHANGELOG.md). The embedded developer guide provides more detailed state ownership and source navigation.

## Validation and limitations

The external test infrastructure exercises the standalone application through GitHub Actions, including strict TypeScript diagnostics, localization, motion and interaction checks, offline operation, visual regression and runtime diagnostics. See [development rules](DEVELOPMENT.md), [historical motion](HISTORICAL_MOTION.md), [visual regression](VISUAL_REGRESSION.md) and [quality gates](reports/QUALITY_GATES.md).

Animation Lab V1.26 remains the historical animation reference; historical gait coverage is partial. Technical regression references are not proof of full historical motion fidelity. Strict compiler diagnostics do not establish complete type safety. Native browser visibility behavior has limited automated coverage, and heap measurements do not measure GPU memory or establish leak freedom. Consult the [runtime stability documentation](RUNTIME_STABILITY.md) and GitHub Actions for evidence and limitations.
