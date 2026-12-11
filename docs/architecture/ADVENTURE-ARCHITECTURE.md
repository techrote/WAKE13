# Adventure architecture — foundation proposal

## Product boundary

WAKE13 owns adventure presentation, interaction authoring, puzzles, exploration pacing and content. It must run independently. ENTROPY STATION remains a separate product and possible supplier of reusable simulation/physical systems. No shared runtime dependency or API is asserted yet.

Reference sibling main at intake: ENTROPY STATION commit fec78b6c98a73dccdd9aba3788146ea461a96e4c, tree cb54ad3a2e657c4a6f86ae836f1ad038da82a2b5. Read its [layered environment contract](https://github.com/techrote/ENTROPY-STATION/blob/fec78b6c98a73dccdd9aba3788146ea461a96e4c/docs/architecture/layered-environments.md) before proposing code extraction. Audit active branches separately.

## Proposed layers

- **Viewpoint presentation:** authored room/view graph, fixed or panoramic views, explicit camera calibration, high-resolution plates and variable layer count.
- **Interaction:** polygons or object picking in canonical view coordinates; explicit look/use/manipulate operations; discoverable feedback; keyboard and mouse access.
- **World authority:** stable entity IDs and typed state; power, pressure, access, damage, object transforms, inventory and discovered knowledge belong to the world, not the rendered view.
- **Mechanisms:** state transitions with preconditions and effects, discrete registered swaps and continuous animation or 3D inserts when appropriate.
- **Remote exploration:** physical drone domain with command/result exchange, input ownership, lifecycle and consistent return to the adventure view. Decide 2D versus 3D from actual geometry and gameplay.
- **Persistence:** versioned save data with migration, validated world IDs, deterministic interaction transactions, and no authoritative state held only in presentation nodes.
- **Authoring:** Godot-integrated scene, hotspot and layer tools; validation of routes, registration, missing variants, dependency cycles and unreachable states.

The proposed cross-mode handoff records a stable site, entry/return anchor, controlled entity, camera/view context and world revision. Actions from both modes use one authority and produce observable consequences. Do not duplicate puzzle state between scenes and physics.

## Rendering

Use original full-resolution images, true alpha and shared reference cameras. Separate clean backing, foreground, object and shadow layers. Match dimensions, pivots and lighting; use normal/depth/emission maps only when their conventions and calibration are known. Never infer measured 3D collision geometry from an uncalibrated illustration. Preserve smooth subpixel movement and accessibility; don't introduce mandatory camera jolts.

## Initial source implementation

The Godot reference viewer uses a data-driven view graph and an in-memory optical preview state. Artwork is optionally hydrated from pinned inputs. The instrument layer is displayed independently; its 1754×897 canvas is not the 1752×897 scene canvas. No physical alignment is claimed. A production world-state interface, physics, hotspots, saves and export support are future work.

Compatibility rendering is a provisional lightweight 2D baseline. Hardware accelerated quality and later 3D rendering requirements should determine the final renderer. 
