<!-- language-switch:start -->
<p align="right">
  <a href="../../../../../records/environment/exterior-depth-and-detail/README.md"><kbd>中文</kbd></a> ·
  <a href="README.md"><kbd>English ✓</kbd></a> ·
  <a href="../../../../../i18n/de/records/environment/exterior-depth-and-detail/README.md"><kbd>Deutsch</kbd></a>
</p>
<!-- language-switch:end -->

# Background depth, foreground framing and detail refinement

Updated: 2026-12-14

[Environment](../../../Environment.md) · [Previous stage: texturing and materials](../texturing-and-look-development/README.md) · [Composition development](../composition-and-value-development/README.md) · [Earlier city/background-vegetation technical record](../../../Houdini.md#city-forest-20261129)

## 1. From interior to layered depth

Desks supply the foreground, the classroom the middle ground, and windows and light already establish space. What remained was a convincing background outside. Instead of only adding interior props, I developed buildings, vegetation and ground to connect inside and outside from the intended camera. The 14 retained screenshots are dated 29 November and 3 December 2026. The archive's AAA-themed title is a source filename, not a production-quality certification.


## 2. Houdini buildings: describe controllable modules

105307 shows a single building, 113236 the building arrangement and nodes, 115306 the buildings in UE, and 134647 their integration through the classroom windows. Houdini generates the procedural buildings; UE integrates them. This resolves my spoken self-correction about which application generated them.

My analogy is asking a robot to build with Lego: specify massing, dimensions, openings, repeated modules and independent controls. AI may create many unnecessary features, so I would start with the minimum controls needed by the current camera and extend them deliberately. Visible sliders and nodes show an interface, not validation of every function, the complete network or an HDA package. This batch delivers no new HDA or source code; earlier city-generator evidence retains its own scope.

[![DEPTH01 | 2026-11-29 105307 — Single-building procedural study](../../../../../records/project/2026-12-14-exterior-depth/images/01-preview.webp)](../../../../../records/project/2026-12-14-exterior-depth/images/01-original.png)

**DEPTH01 | 2026-11-29 105307 — Single-building procedural study**

[![DEPTH02 | 2026-11-29 113236 — Building arrangement and nodes in Houdini](../../../../../records/project/2026-12-14-exterior-depth/images/02-preview.webp)](../../../../../records/project/2026-12-14-exterior-depth/images/02-original.png)

**DEPTH02 | 2026-11-29 113236 — Building arrangement and nodes in Houdini**

[![DEPTH03 | 2026-11-29 115306 — Exterior buildings in UE](../../../../../records/project/2026-12-14-exterior-depth/images/03-preview.webp)](../../../../../records/project/2026-12-14-exterior-depth/images/03-original.png)

**DEPTH03 | 2026-11-29 115306 — Exterior buildings in UE**

[![DEPTH04 | 2026-11-29 134647 — Interior camera and buildings beyond the windows](../../../../../records/project/2026-12-14-exterior-depth/images/04-preview.webp)](../../../../../records/project/2026-12-14-exterior-depth/images/04-original.png)

**DEPTH04 | 2026-11-29 134647 — Interior camera and buildings beyond the windows**

## 3. Clay-assisted communication of spatial intent

This is my proposed communication aid: sculpt a mass in clay or sketch it, photograph front and side views, and mark dimensions, openings and relationships that must be retained. Ask AI to analyze the reference and formulate modeling requirements. Compare a simple blockout manually before expanding nodes and parameters.

The illustration below is a newly generated **AI method diagram**, not a photograph of my physical study, a software screenshot or a validated automatic reconstruction pipeline. Images reduce ambiguity but do not independently establish dimensions, hidden geometry or production topology; written constraints and human review remain necessary.

[![DEPTH15 | Generated for this record — AI method illustration: clay, annotated views, parametric blockout, human comparison](../../../../../records/project/2026-12-14-exterior-depth/images/15-preview.webp)](../../../../../records/project/2026-12-14-exterior-depth/images/15-original.png)

**DEPTH15 | Generated for this record — AI method illustration: clay, annotated views, parametric blockout, human comparison**

## 4. Separate background tree bands from foreground trees

135800 records collecting tree-image references on Pinterest. Drawing on architectural visualization, I brought tree imagery/transparent cards into Houdini and arranged a distant band: 145357 shows the arrangement and 154518 the view from inside. These references are not evidence of downloading full 3D tree meshes. Initial colours were too dark, requiring camera-based comparison with the buildings.

A nearer tree needed a different detail level. The 200921 interface explicitly reads **SpeedTree Modeler 10.0.0**, resolving the spoken name “spring tree.” I needed one usable tree model and did not deeply explore the full generation, wind or optimization workflow. The screenshot proves a tree preview in that application, not subsequent UE import, LOD, wind or performance acceptance. No separate file matches the spoken 2200748; the identifiable 200921 is used.

[![DEPTH05 | 2026-11-29 135800 — Tree-image references on Pinterest](../../../../../records/project/2026-12-14-exterior-depth/images/05-preview.webp)](../../../../../records/project/2026-12-14-exterior-depth/images/05-original.png)

**DEPTH05 | 2026-11-29 135800 — Tree-image references on Pinterest**

[![DEPTH06 | 2026-11-29 145357 — Distant tree band in Houdini](../../../../../records/project/2026-12-14-exterior-depth/images/06-preview.webp)](../../../../../records/project/2026-12-14-exterior-depth/images/06-original.png)

**DEPTH06 | 2026-11-29 145357 — Distant tree band in Houdini**

[![DEPTH07 | 2026-11-29 154518 — Classroom with the exterior background added](../../../../../records/project/2026-12-14-exterior-depth/images/07-preview.webp)](../../../../../records/project/2026-12-14-exterior-depth/images/07-original.png)

**DEPTH07 | 2026-11-29 154518 — Classroom with the exterior background added**

[![DEPTH12 | 2026-12-03 200921 — Tree-model preview in SpeedTree](../../../../../records/project/2026-12-14-exterior-depth/images/12-preview.webp)](../../../../../records/project/2026-12-14-exterior-depth/images/12-original.png)

**DEPTH12 | 2026-12-03 200921 — Tree-model preview in SpeedTree**

## 5. A sports-ground texture: spend effort by camera need

213730 shows the sports ground between buildings and its UE material graph. I used an architectural collage approach: a sports-ground image carries ground information, followed by colour/material adjustments, rather than modeling every track detail. It serves this background view, not a complete playable sports field, and no performance gain was benchmarked. A closer camera, stronger parallax or interaction would require reassessing which elements need geometry.

[![DEPTH13 | 2026-12-03 213730 — Sports-ground imagery and UE material integration](../../../../../records/project/2026-12-14-exterior-depth/images/13-preview.webp)](../../../../../records/project/2026-12-14-exterior-depth/images/13-original.png)

**DEPTH13 | 2026-12-03 213730 — Sports-ground imagery and UE material integration**

## 6. Foreground framing, surface detail and lighting iteration

In 173111, the near door and frame create foreground occlusion; bright windows, repeated desks and the distant board build depth. 173411 switches sides, using an opening to frame the brighter room and display boards. They approached my intended composition. More detail is not automatically better: foreground objects should guide attention without accidentally hiding the subject. This is visual interpretation of the screenshots, not a claim that every camera setting was recorded.

I then refined chair and other surface details and added wall notices. 185541 records Painter furniture surfaces; 224141 shows paper imagery and the 2D layout; 230818 is the textured display-board close view from 3 December, placed after the paper-making stage as requested.

I began using Height to control perceived relief. Height is data that may drive bump/normal generation or displacement; it does not automatically add real geometry. The result depends on application, channels and material settings, and this batch does not establish a complete conversion implementation.

Lighting remained iterative: each building, tree band and surface addition required checking value, colour and the subject from the final camera. Screen brightness, colour settings and viewing conditions may affect appearance, but no calibration measurement establishes the cause here. This closes this art stage before the next technical account; these images do not declare every UV, glass or flicker issue resolved.

[![DEPTH08 | 2026-11-29 173111 — Door and frame establish foreground depth](../../../../../records/project/2026-12-14-exterior-depth/images/08-preview.webp)](../../../../../records/project/2026-12-14-exterior-depth/images/08-original.png)

**DEPTH08 | 2026-11-29 173111 — Door and frame establish foreground depth**

[![DEPTH09 | 2026-11-29 173411 — Interior composition from the opposite side](../../../../../records/project/2026-12-14-exterior-depth/images/09-preview.webp)](../../../../../records/project/2026-12-14-exterior-depth/images/09-original.png)

**DEPTH09 | 2026-11-29 173411 — Interior composition from the opposite side**

[![DEPTH10 | 2026-11-29 185541 — Furniture surfaces and texture details in Painter](../../../../../records/project/2026-12-14-exterior-depth/images/10-preview.webp)](../../../../../records/project/2026-12-14-exterior-depth/images/10-original.png)

**DEPTH10 | 2026-11-29 185541 — Furniture surfaces and texture details in Painter**

[![DEPTH11 | 2026-11-29 224141 — Wall notices and 2D layout in Painter](../../../../../records/project/2026-12-14-exterior-depth/images/11-preview.webp)](../../../../../records/project/2026-12-14-exterior-depth/images/11-original.png)

**DEPTH11 | 2026-11-29 224141 — Wall notices and 2D layout in Painter**

[![DEPTH14 | 2026-12-03 230818 — Interior close view of the textured display boards](../../../../../records/project/2026-12-14-exterior-depth/images/14-preview.webp)](../../../../../records/project/2026-12-14-exterior-depth/images/14-original.png)

**DEPTH14 | 2026-12-03 230818 — Interior close view of the textured display boards**

[Source-image manifest](../../../../../records/project/2026-12-14-exterior-depth/manifest.json)
