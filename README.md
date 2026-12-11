# WAKE13

**An archaeological science-fiction adventure.**

Explore ancient orbital infrastructure, understand unfamiliar machinery, reconstruct the history of lost societies and use remotely piloted devices to venture beyond the limits of human access.

**Baseline:** WAKE13-FOUNDATION-000 · 11 December 2026 · experimental / design refinement / HOLD for production admission.

WAKE13 is an independent original-IP project. Its primary direction is a cinematic first-person point-and-click adventure, with physically simulated remote exploration as a complementary mode. It may remain standalone or integrate with [ENTROPY STATION](https://github.com/techrote/ENTROPY-STATION). Artwork is sourced from the separately managed [entsta-maps](https://github.com/techrote/entsta-maps) programme; this repository does not redirect that programme.

## Start here

- [Creative charter](docs/design/WAKE13-DESIGN-000.md)
- [Provisional pilot](docs/design/NULL-ARCHIVE-PILOT-000.md)
- [Open owner decisions](docs/design/DECISIONS.md)
- [Shared-world architecture](docs/architecture/ADVENTURE-ARCHITECTURE.md)
- [Asset intake and authoring](docs/art/ASSET-INTAKE.md)
- [Development roadmap](docs/ROADMAP.md)
- [Rights and provenance](LICENSE_STATUS.md)
- [Contributor and agent rules](AGENTS.md)

## Run the reference viewer

Requirements: Godot 4.7-compatible desktop editor/runtime and Python 3.10+ for optional art intake.

1. Clone this repository.
2. Run `python tools/validate_foundation.py` from its root.
3. For local artwork inspection, run `python tools/assets.py`. This downloads six exact, commit-pinned original art studies, validates byte lengths, Git blob hashes and PNG dimensions, and stores them in ignored `assets/local/`.
4. Open `project.godot` in Godot and run the main scene. Alternatively use `godot --path .`.
5. Navigate four temporary views. At the Cartographer’s Wake, inspect and switch the independent instrument layer. The chosen state persists in memory when navigating away and back.

Missing art is explicitly reported; the navigation reference can still run without it. The images are concept plates, not spatially registered first-person viewpoints. The instrument preview is separate from its background, not a claimed in-scene registration.

This is a small executable source foundation, **not a qualified playable pilot**. No packaged Windows evaluator, verified engine execution, spatial continuity, physical drone system or final narrative is claimed by this initial commit.

No licensed adaptation, third-party endorsement, final title clearance or redistribution permission is asserted.
