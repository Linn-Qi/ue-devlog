<!-- language-switch:start -->
<p align="right">
  <a href="CAPABILITIES.md"><kbd>English ✓</kbd></a> ·
  <a href="../de/CAPABILITIES.md"><kbd>Deutsch</kbd></a> ·
  <a href="../../CAPABILITIES.md"><kbd>中文</kbd></a>
</p>
<!-- language-switch:end -->

# Capabilities

**Technical Environment Artist / Procedural Environment & Real-Time Visual Systems**

My background in lighting and spatial design informs workflows connecting environment art, procedural assets, animation, materials and engine integration. **Ein Leben Mehr** is the main project; the 2024 graduation work and MetaHuman experiment document earlier independent research.

[← Portfolio](README.md) · [Main project and technical outcomes](projects/ein-leben-mehr/README.md)

## Procedural environments and asset pipelines

**Production problem:** Keeping object organization, animation, UVs and export consistent when asset parameters change.

I build furniture, classroom shells and props through Houdini component structures, control points, HDA parameters and Python/node rules. I investigate face-corner correspondence between reference UVs and live geometry and bring animation into UE through Geometry Cache. The records include the practical costs of cache size, topology changes and material-slot regressions.

[Parametric assets and animation export](records/houdini/modeling-and-initial-motion/README.md) · [Animated UV pipeline](records/houdini/uv-and-material-workflow/README.md) · [Code-assisted props](records/houdini/code-assisted-prop-production/README.md)

## Environment art and visual development

**Production problem:** Organizing space, lighting, colour and focal assets into a readable image within limited production time.

Painted colour studies, grayscale checks and architectural collage establish the viewing order. I develop surface textures in Painter and tune lighting and warm/cool relationships in UE. Finishing targets the foreground and focal light areas; distant assets and scenic backdrops are chosen for the shot.

[Paint study, UE iteration and final comparison](records/environment/composition-and-value-development/README.md) · [Environment production](Environment.md)

## UE Blueprints and real-time scene systems

**Production problem:** Organizing scene states, interaction UI, material transitions and shot playback into reusable systems.

The project includes a PlayerController interaction architecture, Blueprint Interface communication, UI state management and Dream System environment transitions. Geometry Cache handles cached animation playback. Implementation and current status are documented in the corresponding technical records.

[Handwritten UI and interaction records](UI_System.md) · [Dream System](Dream_System.md) · [Packaging and deployment](Packaging.md) · [Recent validation results](RECENT_WORK.md)

## Cross-application visuals and lighting | 2024 graduation project

**Production problem:** Combining parametric space, generative visuals and lighting in one real-time performance environment.

Rhino/Grasshopper provided spatial forms, TouchDesigner particle visuals, and UE model integration, media projection and DMX Fixture Patch, alongside experiments with MagicQ lighting control. The case contains **27 original process images**. The original project is lost; recordings and screenshots document the historical result. The exact control protocol and real-time synchronization cannot be rerun from the surviving material.

[Graduation work and implementation](records/virtual-production/2024-realtime-audiovisual-dmx/README.md)

## Digital-human research | MetaHuman self-portrait

I developed a MetaHuman appearance from a Blender facial model and tested Live Link Face facial driving. The case contains **4 original images**. Resource demands and control quality led me to discontinue this character workflow.

[Character experiment and production decision](records/digital-humans/2024-metahuman-self-portrait/README.md)

## Responsibilities and collaboration

I own visual direction, composition, lighting, asset selection, result inspection and workflow decisions. Earlier audiovisual and digital-human experiments were independent learning; later code and node development partly used AI/Codex assistance. Each case states its actual completion scope.

[Archived capabilities and background](CAPABILITIES_ARCHIVE.md)
