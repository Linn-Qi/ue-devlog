<!-- language-switch:start -->
<p align="right">
  <a href="README.md"><kbd>English ✓</kbd></a> ·
  <a href="../../../de/projects/ein-leben-mehr/README.md"><kbd>Deutsch</kbd></a> ·
  <a href="../../../../projects/ein-leben-mehr/README.md"><kbd>中文</kbd></a>
</p>
<!-- language-switch:end -->

# Ein Leben Mehr

**Narrative environments, interaction and Technical Art · Main project**

[← Back to portfolio](../../README.md) · [Capabilities](../../CAPABILITIES.md)

[![Ein Leben Mehr — Demo](../../../../records/project/2026-12-14-selected-covers/images/01-preview.webp)](../../../../records/project/2026-12-14-selected-covers/images/01-original.png)

I develop a normal classroom and its transformed space in UE5, connecting environment art, lighting, materials, Houdini procedural assets and Blueprint interaction. Start with the two visual states, then explore production and technical records.

| Normal classroom | Transformed space |
| --- | --- |
| [![Normal classroom](../../../../records/project/2026-12-14-selected-covers/images/03-preview.webp)](../../../../records/project/2026-12-14-selected-covers/images/03-original.png) | [![Transformed classroom](../../../../records/project/2026-12-14-selected-covers/images/02-preview.webp)](../../../../records/project/2026-12-14-selected-covers/images/02-original.png) |

### Environment-art showcase

[![Ruined interior](../../../../records/project/2026-12-14-selected-covers/images/05-preview.webp)](../../Environment.md)

[Explore environment production →](../../Environment.md)

## My contribution

Spatial composition, lighting and surface colour; asset production and cross-application integration; procedural generation, UV troubleshooting and Blueprint-system R&D. AI/Codex assists some later code and node operations; I own the goals, artistic judgment, checks and workflow decisions.

## Selected technical outcomes

### 1. Parametric classroom asset system

**Goal** — Adapt furniture and the classroom shell to changes in dimensions, counts and spatial layout.

**Method** — Separate desktops, supports and shell components; use control points for placement and height; expose dimensions and openings through HDA parameters. Reuse shell rules to create a corridor.

**Result and validation** — Adjustable furniture and room shells were produced, with documented Houdini Engine parameter operations. The figure shows the room parameter panel in UE.

[![Parametric classroom asset system](../../../../records/project/2026-12-14-word-process-images/images/img017-a851ea47f401.png)](../../../../records/project/2026-12-14-word-process-images/images/img017-a851ea47f401.png)

[Method and production evidence](../../records/houdini/modeling-and-initial-motion/README.md)

### 2. Animated UVs: separating reference mapping from live geometry

**Goal** — Retain texture correspondence through deformation and manage the effect of topology edits on existing materials.

**Method** — Unwrap a static reference branch while retaining current positions on the animated branch. Validate correspondence per face and local corner before copying UVs; inspect orientation, density and stretching with a checker.

**Result and validation** — A historical classroom version restored UVs to animation and exported 40 frames. A later lamp-reference repair evaluated successfully at frame 1 with 0 out-of-range final UV corners. Another upstream lamp edit caused a regression; arbitrary topology changes remain unsupported.

[![Animated UVs: separating reference mapping from live geometry](../../../../records/project/2026-12-14-word-process-images/images/img025-e470871bcb81.png)](../../../../records/project/2026-12-14-word-process-images/images/img025-e470871bcb81.png)

[Method and production evidence](../../records/houdini/uv-and-material-workflow/README.md) · [Reference repair measurements and subsequent regression](../../records/houdini/2026-12-06-classroom-lights-uv/README.md)

### 3. Geometry Cache and UE scene integration

**Goal** — Bring Houdini motion into UE for shot assembly and the normal/transformed classroom.

**Method** — Export Alembic, import as Geometry Cache and play it through Sequencer. Align frame rate and sampling range, then assemble the scene with lighting, materials and Dream System.

**Result and validation** — Engine import and Sequencer playback are documented and were used in classroom production. Historical chair and room caches were approximately 2 GB and 4 GB, exposing the production cost of global subdivision and cache size. Gameplay collision for cached motion requires separate handling.

[![Geometry Cache and UE scene integration](../../../../records/project/2026-12-14-word-process-images/images/img024-daf247766cf7.png)](../../../../records/project/2026-12-14-word-process-images/images/img024-daf247766cf7.png)

[Method and production evidence](../../Houdini_SOURCE_NOTES.md#word-20261214-engine)

## Production and technical breakdown

| Area | Detailed records |
| --- | --- |
| Environment-art process | [Illustrated process guide](../../records/project/classroom-process-guide/README.md) |
| Procedural assets and UVs | [Houdini](../../Houdini.md) |
| Blueprint interaction and UI | [Original full development record](../../UI_System.md) |
| Dream transformation | [Dream System](../../Dream_System.md) |
| Textures and materials | [Material record](../../Material.md) · [Painter Python](../../Substance_Painter_AI_Codec.md) |
| Packaging and deployment | [Full record](../../Packaging.md) |
| Current technical status | [Results, failures and pending checks](../../RECENT_WORK.md) |

Start with the area that interests you; each case includes process images, methods and problems encountered.

[← Back to portfolio](../../README.md)
