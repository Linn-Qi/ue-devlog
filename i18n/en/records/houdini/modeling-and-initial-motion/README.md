<!-- language-switch:start -->
<p align="right">
  <a href="README.md"><kbd>English ✓</kbd></a> ·
  <a href="../../../../de/records/houdini/modeling-and-initial-motion/README.md"><kbd>Deutsch</kbd></a> ·
  <a href="../../../../../records/houdini/modeling-and-initial-motion/README.md"><kbd>中文</kbd></a>
</p>
<!-- language-switch:end -->

# Procedural classroom assets: parametric modeling and animation output

For the normal classroom and transformed dream space, I developed furniture, a room shell and procedural motion in Houdini, connected to Unreal Engine through HDA controls and geometry caches. The central task was coordinating asset structure, parameters, UVs and animation data across production stages.

[← Project overview](../../../projects/ein-leben-mehr/README.md) · [Houdini](../../../Houdini.md)

[Objectives and responsibilities](#pro-1) · [System design: structure, controls and motion](#pro-2) · [Parameter interface and Houdini Engine](#pro-3) · [Animation and cache delivery](#pro-4) · [Performance constraints and decisions](#pro-5) · [Outcome](#pro-6)

<a id="pro-1"></a>

## Objectives and responsibilities

| Objective | Implementation |
| --- | --- |
| Furniture dimensions and placement | Component separation, control points and random attributes |
| Room proportions and openings | Parametric shell, Boolean openings and HDA controls |
| Environment motion | Attribute Wrangle / code-driven translation and rotation |
| UE scene sequencing | Geometry Cache import and Sequencer |

I built the early geometry and networks manually. Codex later assisted with motion code and node connections; I defined structure, controls, parameters, visual direction and cross-application checks.

<a id="pro-2"></a>

## System design: structure, controls and motion

Furniture tops and supporting structures were organized separately. Distribution points controlled placement and height, allowing variation without editing each object individually.

Animation also needed to retain each component's association with its furniture set. Extensive Pack/Transform nesting and point-number dependencies increased maintenance cost. Stable object identity, clear transform hierarchy and explicit control responsibilities became priorities. Pack handles geometry representation; Subnet organizes the network.

[![System design: structure, controls and motion](../../../../../records/project/2026-12-14-word-process-images/images/img019-bac0e5877f92.png)](../../../../../records/project/2026-12-14-word-process-images/images/img019-bac0e5877f92.png)

<a id="pro-3"></a>

## Parameter interface and Houdini Engine

The room began as an adjustable volume with generated openings. Openings affected window/door placement, light entry and later deformation, so they needed a durable role in the asset.

Common dimensions and controls were exposed in an HDA with ranges. UE integration required compatible versions, consistent naming and a working session. Connection failures were addressed by recreating the session before cooking and updating parameters.

[![Parameter interface and Houdini Engine](../../../../../records/project/2026-12-14-word-process-images/images/img008-afd872934cfb.png)](../../../../../records/project/2026-12-14-word-process-images/images/img008-afd872934cfb.png)

<a id="pro-4"></a>

## Animation and cache delivery

Procedural motion drove furniture scattering, with explicit controls for important objects. I resolved most animation in Houdini to avoid continuous dual-application evaluation, then used geometry caches in UE Sequencer.

This was a scene-animation path. Gameplay collision, physics and interaction require their own implementation. Scene FPS, cache sampling and playback rate also need consistent time handling to avoid overlapping manual and procedural drivers.

[![Animation and cache delivery](../../../../../records/project/2026-12-14-word-process-images/images/img024-daf247766cf7.png)](../../../../../records/project/2026-12-14-word-process-images/images/img024-daf247766cf7.png)

<a id="pro-5"></a>

## Performance constraints and decisions

Wall bending required segmentation, but subdividing the entire asset increased geometry, UV evaluation and cache costs. Historical tests produced chair and room animation files of roughly 2 GB and 4 GB; aggressive reduction damaged small parts and silhouettes.

The resulting priority was to plan deformation regions, low-density references and UVs before detail, and restrict subdivision to necessary geometry.

[![Performance constraints and decisions](../../../../../records/project/2026-12-14-word-process-images/images/img025-e470871bcb81.png)](../../../../../records/project/2026-12-14-word-process-images/images/img025-e470871bcb81.png)

<a id="pro-6"></a>

## Outcome

The work produced adjustable furniture, a room shell, environmental motion prototypes and a cache-based UE sequencing path. The central lesson was to design parameters together with object identity, UVs and delivery requirements.

---

<a id="read-1"></a>
<a id="read-2"></a>
<a id="read-3"></a>
<a id="read-4"></a>
<a id="layout-section-1"></a>
<a id="asset-packaging"></a>
<a id="layout-section-2"></a>
<a id="session"></a>
<a id="layout-section-3"></a>
<a id="desk-height"></a>
<a id="layout-section-4"></a>
<a id="curves"></a>
<a id="layout-section-5"></a>
<a id="boolean"></a>
<a id="layout-section-6"></a>
<a id="preview"></a>
<a id="layout-section-7"></a>
<a id="animation"></a>
<a id="layout-section-8"></a>
<a id="uv"></a>
<a id="layout-section-9"></a>
<a id="props"></a>
<a id="layout-section-10"></a>
<a id="early-effects-experiment"></a>
<a id="layout-section-11"></a>
<a id="next-time"></a>
<a id="layout-section-12"></a>

[Full node records and process images](SOURCE_NOTES.md)
