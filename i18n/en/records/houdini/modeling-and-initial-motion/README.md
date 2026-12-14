<!-- language-switch:start -->
<p align="right">
  <a href="README.md"><kbd>English ✓</kbd></a> ·
  <a href="../../../../de/records/houdini/modeling-and-initial-motion/README.md"><kbd>Deutsch</kbd></a> ·
  <a href="../../../../../records/houdini/modeling-and-initial-motion/README.md"><kbd>中文</kbd></a>
</p>
<!-- language-switch:end -->

# A procedural classroom: modeling and motion

I wanted a classroom that could feel orderly and then transform into a dream space. I started with furniture and the room shell, turning dimensions, placement, openings and motion into adjustable rules.

[← Portfolio](../../../README.md) · [Process overview](../../project/classroom-process-guide/README.md)

[Build furniture from controllable parts](#read-1) · [Room shell and parameter controls](#read-2) · [Resolve the motion in Houdini, then bring it to UE](#read-3) · [What this prototype taught me](#read-4)

<a id="read-1"></a>

## Build furniture from controllable parts

I built the early furniture by connecting nodes manually. Separating the desktop from its supports let a control point vary each set's height and placement. Later edits showed why stable object identities matter: after deletion, reordering or merging, each part still needs to belong to the right desk.

[![Build furniture from controllable parts](../../../../../records/project/2026-12-14-word-process-images/images/img019-bac0e5877f92.png)](../../../../../records/project/2026-12-14-word-process-images/images/img019-bac0e5877f92.png)

<a id="read-2"></a>

## Room shell and parameter controls

I began with an adjustable room volume and used Booleans for openings. Their positions had to accommodate later windows, doors and incoming light. Exposing parameters in an HDA made them available in UE. Version compatibility and recreating a disconnected session were important parts of getting that connection working.

[![Room shell and parameter controls](../../../../../records/project/2026-12-14-word-process-images/images/img008-afd872934cfb.png)](../../../../../records/project/2026-12-14-word-process-images/images/img008-afd872934cfb.png)

<a id="read-3"></a>

## Resolve the motion in Houdini, then bring it to UE

Random furniture motion and room bending gradually formed the dream space. Codex later helped with motion code and node connections, while I chose direction, parameters and visual results. To manage computation, I worked mainly in Houdini and brought caches into UE for Sequencer. Gameplay collision and interaction remained separate tasks.

[![Resolve the motion in Houdini, then bring it to UE](../../../../../records/project/2026-12-14-word-process-images/images/img024-daf247766cf7.png)](../../../../../records/project/2026-12-14-word-process-images/images/img024-daf247766cf7.png)

<a id="read-4"></a>

## What this prototype taught me

The costliest rework came from decisions left unresolved upstream. Early subdivision increased geometry, UV and export costs; excessive nesting made local edits harder. Next time I would establish identities, deformation and UVs before adding detail. Computationally heavy early effects were dropped and helped define the project's budget.



---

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

[All process images and original production notes](SOURCE_NOTES.md)
