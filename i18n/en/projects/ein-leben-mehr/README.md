<!-- language-switch:start -->
<p align="right">
  <a href="README.md"><kbd>English ✓</kbd></a> ·
  <a href="../../../de/projects/ein-leben-mehr/README.md"><kbd>Deutsch</kbd></a> ·
  <a href="../../../../projects/ein-leben-mehr/README.md"><kbd>中文</kbd></a>
</p>
<!-- language-switch:end -->

# Ein Leben Mehr

**Environment Art, Lighting & Procedural Production**

[← Back to portfolio](../../README.md)

A narrative environment project centred on a classroom. I connect its everyday and transformed states through composition, lighting, surface materials and procedural motion.

[![Normal classroom](../../../../records/project/2026-12-14-selected-covers/images/03-preview.webp)](../../../../records/project/2026-12-14-selected-covers/images/03-original.png)

[![Transformed classroom](../../../../records/project/2026-12-14-selected-covers/images/02-preview.webp)](../../../../records/project/2026-12-14-selected-covers/images/02-original.png)

## My contribution

Scene composition, lighting and colour, asset production and integration, Painter surface work, Houdini procedural systems and UE Blueprint integration. AI/Codex assisted some later code and node operations; I directed the production goals, visual decisions and result inspection.

<a id="environment-lighting"></a>

## Environment and lighting production

### Composition and spatial depth

Painted colour studies and grayscale comparisons establish the value structure. Foreground framing, classroom furniture and exterior scenery define the viewing order. Furniture directions and curved space in the transformation are composed around the focal light area.

[View paint studies, scene iterations and final images](../../records/environment/composition-and-value-development/README.md)

### Lighting, colour and focal detail

Window light establishes the classroom's value hierarchy, with warm wood surfaces and cooler shadow areas. Finishing concentrates on the foreground door, illuminated chairs and assets near the visual focus. Painter textures and UE material colour blending unify the surface treatment.

[View focal assets and surface finishing](../../records/environment/focal-detail-and-color-finishing/README.md)

## How procedural systems support the image

Furniture and room shells are separated into adjustable components. Control points and HDA parameters govern dimensions and layout; existing shell rules also generate a corridor. Python/node rules assist prop generation, followed by selection and adjustment for the shot.

[![HDA](../../../../records/project/2026-12-14-word-process-images/images/img017-a851ea47f401.png)](../../records/houdini/modeling-and-initial-motion/README.md)

### Animation and engine integration

The deformation workflow separates static UV references from live geometry and checks texture correspondence per face corner. A documented classroom version completed a 40-frame export. Alembic Geometry Cache plays through Sequencer in UE, while Dream System organizes environment-state transitions.

## Technical breakdown

| Production area | Record |
| --- | --- |
| Parametric modeling and HDA | [Parametric modeling and HDA](../../records/houdini/modeling-and-initial-motion/README.md) |
| Animated UVs and texture continuity | [Animated UVs and texture continuity](../../records/houdini/uv-and-material-workflow/README.md) |
| Code-assisted assets | [Code-assisted assets](../../records/houdini/code-assisted-prop-production/README.md) |
| Blueprint interaction and UI | [Blueprint interaction and UI](../../UI_System.md) |
| Environment-state transitions | [Environment-state transitions](../../Dream_System.md) |

[Full production process](../../records/project/classroom-process-guide/README.md)

<details>
<summary>Production records and validation scope</summary>

Version-specific cache costs, topology-edit effects and unfinished experiments remain in the production archive for further technical reading.

[Research and production archive](../../RESEARCH_ARCHIVE.md) · [Current technical status, debugging and stopped work](../../RECENT_WORK.md)

</details>

[← Back to portfolio](../../README.md)
