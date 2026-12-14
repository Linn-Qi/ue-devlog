<!-- language-switch:start -->
<p align="right">
  <a href="README.md"><kbd>English ✓</kbd></a> ·
  <a href="../../../../../i18n/de/records/environment/exterior-depth-and-detail/README.md"><kbd>Deutsch</kbd></a> ·
  <a href="../../../../../records/environment/exterior-depth-and-detail/README.md"><kbd>中文</kbd></a>
</p>
<!-- language-switch:end -->

# Background depth, foreground framing and detail refinement

<!-- layout:v1:start -->
[Process overview](../../project/classroom-process-guide/README.md) · [← Texturing, materials and scene integration](../texturing-and-look-development/README.md) · [Focal refinement and final images →](../focal-detail-and-color-finishing/README.md)
<!-- layout:v1:end -->



Updated: 2026-12-14

[Environment](../../../Environment.md) · [Previous stage: texturing and materials](../texturing-and-look-development/README.md) · [Composition development](../composition-and-value-development/README.md) · [Earlier city/background-vegetation technical record](../../../Houdini.md#city-forest-20261129)



<!-- layout:v1:start -->
**On this page**

- [1. From interior to layered depth](#layout-section-1)
- [2. Houdini buildings: describe controllable modules](#layout-section-2)
- [3. Clay-assisted communication of spatial intent](#layout-section-3)
- [4. Separate background tree bands from foreground trees](#layout-section-4)
- [5. A sports-ground texture: spend effort by camera need](#layout-section-5)
- [6. Foreground framing, surface detail and lighting iteration](#layout-section-6)
- [7. Photoshop spatial collage: decide what belongs before building it](#layout-section-7)
- [8. First practical shell reuse: classroom to corridor](#layout-section-8)
- [9. Small props, a Blender curtain and lighting in a brighter state](#layout-section-9)
- [10. Back to Dream System: developing normal and transformed classroom views](#layout-section-10)
- [Next: focal surfaces and final images](#layout-section-11)
<!-- layout:v1:end -->



<!-- layout:v1:start -->
<a id="layout-section-1"></a>
<!-- layout:v1:end -->

## 1. From interior to layered depth

Desks supply the foreground, the classroom the middle ground, and windows and light already establish space. What remained was a convincing background outside. Instead of only adding interior props, I developed buildings, vegetation and ground to connect inside and outside from the intended camera. The first 14 screenshots are dated 29 November and 3 December 2026; eleven later additions cover 5–8 December. All 25 historical originals are retained, alongside one explicitly labeled AI method illustration. The archive's AAA-themed title is a source filename, not a production-quality certification.




<!-- layout:v1:start -->
<a id="layout-section-2"></a>
<!-- layout:v1:end -->

## 2. Houdini buildings: describe controllable modules

105307 shows a single building, 113236 the building arrangement and nodes, 115306 the buildings in UE, and 134647 their integration through the classroom windows. Houdini generates the procedural buildings; UE integrates them. This resolves my spoken self-correction about which application generated them.

My analogy is asking a robot to build with Lego: specify massing, dimensions, openings, repeated modules and independent controls. AI may create many unnecessary features, so I would start with the minimum controls needed by the current camera and extend them deliberately. Visible sliders and nodes show an interface, not validation of every function, the complete network or an HDA package. This batch delivers no new HDA or source code; earlier city-generator evidence retains its own scope.

[![DEPTH01 | 2026-11-29 105307 — Single-building procedural study](../../../../../records/project/2026-12-14-exterior-depth/images/01-preview.webp)](../../../../../records/project/2026-12-14-exterior-depth/images/01-original.png)

**DEPTH01 | 2026-11-29 105307 — Single-building procedural study**



<!-- layout:v1:start -->
<details>
<summary>More process images · 3 images · expand</summary>
<!-- layout:v1:end -->

[![DEPTH02 | 2026-11-29 113236 — Building arrangement and nodes in Houdini](../../../../../records/project/2026-12-14-exterior-depth/images/02-preview.webp)](../../../../../records/project/2026-12-14-exterior-depth/images/02-original.png)

**DEPTH02 | 2026-11-29 113236 — Building arrangement and nodes in Houdini**

[![DEPTH03 | 2026-11-29 115306 — Exterior buildings in UE](../../../../../records/project/2026-12-14-exterior-depth/images/03-preview.webp)](../../../../../records/project/2026-12-14-exterior-depth/images/03-original.png)

**DEPTH03 | 2026-11-29 115306 — Exterior buildings in UE**

[![DEPTH04 | 2026-11-29 134647 — Interior camera and buildings beyond the windows](../../../../../records/project/2026-12-14-exterior-depth/images/04-preview.webp)](../../../../../records/project/2026-12-14-exterior-depth/images/04-original.png)

**DEPTH04 | 2026-11-29 134647 — Interior camera and buildings beyond the windows**

<!-- layout:v1:start -->
</details>
<!-- layout:v1:end -->





<!-- layout:v1:start -->
<a id="layout-section-3"></a>
<!-- layout:v1:end -->

## 3. Clay-assisted communication of spatial intent

This is my proposed communication aid: sculpt a mass in clay or sketch it, photograph front and side views, and mark dimensions, openings and relationships that must be retained. Ask AI to analyze the reference and formulate modeling requirements. Compare a simple blockout manually before expanding nodes and parameters.

The illustration below is a newly generated **AI method diagram**, not a photograph of my physical study, a software screenshot or a validated automatic reconstruction pipeline. Images reduce ambiguity but do not independently establish dimensions, hidden geometry or production topology; written constraints and human review remain necessary.

[![DEPTH15 | Generated for this record — AI method illustration: clay, annotated views, parametric blockout, human comparison](../../../../../records/project/2026-12-14-exterior-depth/images/15-preview.webp)](../../../../../records/project/2026-12-14-exterior-depth/images/15-original.png)

**DEPTH15 | Generated for this record — AI method illustration: clay, annotated views, parametric blockout, human comparison**



<!-- layout:v1:start -->
<a id="layout-section-4"></a>
<!-- layout:v1:end -->

## 4. Separate background tree bands from foreground trees

135800 records collecting tree-image references on Pinterest. Drawing on architectural visualization, I brought tree imagery/transparent cards into Houdini and arranged a distant band: 145357 shows the arrangement and 154518 the view from inside. These references are not evidence of downloading full 3D tree meshes. Initial colours were too dark, requiring camera-based comparison with the buildings.

A nearer tree needed a different detail level. The 200921 interface explicitly reads **SpeedTree Modeler 10.0.0**, resolving the spoken name “spring tree.” I needed one usable tree model and did not deeply explore the full generation, wind or optimization workflow. The screenshot proves a tree preview in that application, not subsequent UE import, LOD, wind or performance acceptance. No separate file matches the spoken 2200748; the identifiable 200921 is used.

[![DEPTH05 | 2026-11-29 135800 — Tree-image references on Pinterest](../../../../../records/project/2026-12-14-exterior-depth/images/05-preview.webp)](../../../../../records/project/2026-12-14-exterior-depth/images/05-original.png)

**DEPTH05 | 2026-11-29 135800 — Tree-image references on Pinterest**



<!-- layout:v1:start -->
<details>
<summary>More process images · 3 images · expand</summary>
<!-- layout:v1:end -->

[![DEPTH06 | 2026-11-29 145357 — Distant tree band in Houdini](../../../../../records/project/2026-12-14-exterior-depth/images/06-preview.webp)](../../../../../records/project/2026-12-14-exterior-depth/images/06-original.png)

**DEPTH06 | 2026-11-29 145357 — Distant tree band in Houdini**

[![DEPTH07 | 2026-11-29 154518 — Classroom with the exterior background added](../../../../../records/project/2026-12-14-exterior-depth/images/07-preview.webp)](../../../../../records/project/2026-12-14-exterior-depth/images/07-original.png)

**DEPTH07 | 2026-11-29 154518 — Classroom with the exterior background added**

[![DEPTH12 | 2026-12-03 200921 — Tree-model preview in SpeedTree](../../../../../records/project/2026-12-14-exterior-depth/images/12-preview.webp)](../../../../../records/project/2026-12-14-exterior-depth/images/12-original.png)

**DEPTH12 | 2026-12-03 200921 — Tree-model preview in SpeedTree**

<!-- layout:v1:start -->
</details>
<!-- layout:v1:end -->





<!-- layout:v1:start -->
<a id="layout-section-5"></a>
<!-- layout:v1:end -->

## 5. A sports-ground texture: spend effort by camera need

213730 shows the sports ground between buildings and its UE material graph. I used an architectural collage approach: a sports-ground image carries ground information, followed by colour/material adjustments, rather than modeling every track detail. It serves this background view, not a complete playable sports field, and no performance gain was benchmarked. A closer camera, stronger parallax or interaction would require reassessing which elements need geometry.

[![DEPTH13 | 2026-12-03 213730 — Sports-ground imagery and UE material integration](../../../../../records/project/2026-12-14-exterior-depth/images/13-preview.webp)](../../../../../records/project/2026-12-14-exterior-depth/images/13-original.png)

**DEPTH13 | 2026-12-03 213730 — Sports-ground imagery and UE material integration**



<!-- layout:v1:start -->
<a id="layout-section-6"></a>
<!-- layout:v1:end -->

## 6. Foreground framing, surface detail and lighting iteration

In 173111, the near door and frame create foreground occlusion; bright windows, repeated desks and the distant board build depth. 173411 switches sides, using an opening to frame the brighter room and display boards. They approached my intended composition. More detail is not automatically better: foreground objects should guide attention without accidentally hiding the subject. This is visual interpretation of the screenshots, not a claim that every camera setting was recorded.

I then refined chair and other surface details and added wall notices. 185541 records Painter furniture surfaces; 224141 shows paper imagery and the 2D layout; 230818 is the textured display-board close view from 3 December, placed after the paper-making stage as requested.

I began using Height to control perceived relief. Height is data that may drive bump/normal generation or displacement; it does not automatically add real geometry. The result depends on application, channels and material settings, and this batch does not establish a complete conversion implementation.

Lighting remained iterative: each building, tree band and surface addition required checking value, colour and the subject from the final camera. Screen brightness, colour settings and viewing conditions may affect appearance, but no calibration measurement establishes the cause here. This closes this art stage before the next technical account; these images do not declare every UV, glass or flicker issue resolved.

[![DEPTH08 | 2026-11-29 173111 — Door and frame establish foreground depth](../../../../../records/project/2026-12-14-exterior-depth/images/08-preview.webp)](../../../../../records/project/2026-12-14-exterior-depth/images/08-original.png)

**DEPTH08 | 2026-11-29 173111 — Door and frame establish foreground depth**



<!-- layout:v1:start -->
<details>
<summary>More process images · 4 images · expand</summary>
<!-- layout:v1:end -->

[![DEPTH09 | 2026-11-29 173411 — Interior composition from the opposite side](../../../../../records/project/2026-12-14-exterior-depth/images/09-preview.webp)](../../../../../records/project/2026-12-14-exterior-depth/images/09-original.png)

**DEPTH09 | 2026-11-29 173411 — Interior composition from the opposite side**

[![DEPTH10 | 2026-11-29 185541 — Furniture surfaces and texture details in Painter](../../../../../records/project/2026-12-14-exterior-depth/images/10-preview.webp)](../../../../../records/project/2026-12-14-exterior-depth/images/10-original.png)

**DEPTH10 | 2026-11-29 185541 — Furniture surfaces and texture details in Painter**

[![DEPTH11 | 2026-11-29 224141 — Wall notices and 2D layout in Painter](../../../../../records/project/2026-12-14-exterior-depth/images/11-preview.webp)](../../../../../records/project/2026-12-14-exterior-depth/images/11-original.png)

**DEPTH11 | 2026-11-29 224141 — Wall notices and 2D layout in Painter**

[![DEPTH14 | 2026-12-03 230818 — Interior close view of the textured display boards](../../../../../records/project/2026-12-14-exterior-depth/images/14-preview.webp)](../../../../../records/project/2026-12-14-exterior-depth/images/14-original.png)

**DEPTH14 | 2026-12-03 230818 — Interior close view of the textured display boards**

<!-- layout:v1:start -->
</details>
<!-- layout:v1:end -->



[Source-image manifest](../../../../../records/project/2026-12-14-exterior-depth/manifest.json)


<a id="photoshop-reuse-and-lighting"></a>

Eleven screenshots dated 5–8 December 2026 have been added here. Original PNGs are retained with lightweight previews linking to them. File dates organize the sequence and do not replace project acceptance checks.



<!-- layout:v1:start -->
<a id="layout-section-7"></a>
<!-- layout:v1:end -->

## 7. Photoshop spatial collage: decide what belongs before building it

After establishing buildings, tree bands and the sports ground, I used Photoshop to draw architectural/perspective guides and arrange small images. The exterior backdrop helped me decide where objects belonged, which masses to retain and where to leave space. This included both texture creation and visual planning; not every Photoshop operation represents a UV texture already applied to a mesh.

The approach extends my architectural presentation-board experience: compare the whole image in 2D, choose a direction, then implement assets, placement and materials in 3D. It reduces adding objects one at a time without a plan, while still requiring spatial checks. The Photoshop views 121210 and 130921 record guides/collage and the further integrated image plan respectively.


[![PS01 | 2026-12-05 121210 — Photoshop architectural guides and interior/exterior collage](../../../../../records/project/2026-12-14-photoshop-reuse-lighting/images/01-preview.webp)](../../../../../records/project/2026-12-14-photoshop-reuse-lighting/images/01-original.png)

**PS01 | 2026-12-05 121210 — Photoshop architectural guides and interior/exterior collage**



<!-- layout:v1:start -->
<details>
<summary>More process images · 1 images · expand</summary>
<!-- layout:v1:end -->

[![PS02 | 2026-12-05 130921 — Further integrated image plan in Photoshop](../../../../../records/project/2026-12-14-photoshop-reuse-lighting/images/02-preview.webp)](../../../../../records/project/2026-12-14-photoshop-reuse-lighting/images/02-original.png)

**PS02 | 2026-12-05 130921 — Further integrated image plan in Photoshop**

<!-- layout:v1:start -->
</details>
<!-- layout:v1:end -->





<!-- layout:v1:start -->
<a id="layout-section-8"></a>
<!-- layout:v1:end -->

## 8. First practical shell reuse: classroom to corridor

I reused the classroom shell for a corridor by adjusting length, width, height and proportions. This was a tangible turning point: the earlier parametric box/shell work served a new spatial requirement.

The modular value lies in reusable editable logic, beyond duplicating a finished mesh. My account confirms reuse of the corridor form; UVs, openings, collision and engine results at new dimensions remain version-specific checks.

I also placed an AI-assisted pavilion on the left, complementing the opposite backdrop to organize exterior depth and occlusion. In my account its size/asset scale remained excessive, but it was in the scene. This historical integration report does not certify the separately documented later HDA packaging or performance tests.


[![PS03 | 2026-12-05 174924 — Corridor shell and Houdini node organization](../../../../../records/project/2026-12-14-photoshop-reuse-lighting/images/03-preview.webp)](../../../../../records/project/2026-12-14-photoshop-reuse-lighting/images/03-original.png)

**PS03 | 2026-12-05 174924 — Corridor shell and Houdini node organization**



<!-- layout:v1:start -->
<details>
<summary>More process images · 2 images · expand</summary>
<!-- layout:v1:end -->

[![PS04 | 2026-12-06 132519 — Pavilion model and controls in Houdini](../../../../../records/project/2026-12-14-photoshop-reuse-lighting/images/04-preview.webp)](../../../../../records/project/2026-12-14-photoshop-reuse-lighting/images/04-original.png)

**PS04 | 2026-12-06 132519 — Pavilion model and controls in Houdini**

[![PS05 | 2026-12-06 205114 — Exterior scenery and interior occlusion study](../../../../../records/project/2026-12-14-photoshop-reuse-lighting/images/05-preview.webp)](../../../../../records/project/2026-12-14-photoshop-reuse-lighting/images/05-original.png)

**PS05 | 2026-12-06 205114 — Exterior scenery and interior occlusion study**

<!-- layout:v1:start -->
</details>
<!-- layout:v1:end -->





<!-- layout:v1:start -->
<a id="layout-section-9"></a>
<!-- layout:v1:end -->

## 9. Small props, a Blender curtain and lighting in a brighter state

I added small props such as bags. My tested AI-assisted approach still struggled with their curved structure and needed judgment and revision; this is not a general claim that AI cannot produce curved surfaces.

For the curtain, I reused a model I had previously made in Blender and continued working there, drawing on an existing asset and my curtain-animation goal. Tool choices adapt to the task rather than permanently excluding an application. 152856 is a UE view from 8 December showing curtain/classroom integration, not a Blender operation screenshot. The Blender production account comes from my dictation; this still image does not certify the complete curtain animation.

I noticed a tendency to make the scene progressively darker: darkness can strengthen mood but also conceal weak assets and surfaces. My response was to inspect the scene in brighter daylight first, checking models, materials, depth and the subject before refining atmosphere. **Brighter does not mean maximizing every light or eliminating value contrast.** Exposure, indirect light, material response and the final camera need consideration together.

I continued revising models, producing textures, reusing assets from other scenes and comparing the overall result. Filenames now resolve 20514 to 6 December 205114, 193/32/5 to 8 December 193325, and 21103 to that day's 211003. They trace exterior integration and further normal-classroom refinement.


[![PS06 | 2026-12-07 155907 — Backpack-model experiment in Houdini](../../../../../records/project/2026-12-14-photoshop-reuse-lighting/images/06-preview.webp)](../../../../../records/project/2026-12-14-photoshop-reuse-lighting/images/06-original.png)

**PS06 | 2026-12-07 155907 — Backpack-model experiment in Houdini**



<!-- layout:v1:start -->
<details>
<summary>More process images · 4 images · expand</summary>
<!-- layout:v1:end -->

[![PS07 | 2026-12-07 162557 — Backpack surface and 2D layout in Painter](../../../../../records/project/2026-12-14-photoshop-reuse-lighting/images/07-preview.webp)](../../../../../records/project/2026-12-14-photoshop-reuse-lighting/images/07-original.png)

**PS07 | 2026-12-07 162557 — Backpack surface and 2D layout in Painter**

[![PS08 | 2026-12-08 152856 — Curtain and classroom integration in UE](../../../../../records/project/2026-12-14-photoshop-reuse-lighting/images/08-preview.webp)](../../../../../records/project/2026-12-14-photoshop-reuse-lighting/images/08-original.png)

**PS08 | 2026-12-08 152856 — Curtain and classroom integration in UE**

[![PS09 | 2026-12-08 193325 — Classroom surface, colour and lighting refinement](../../../../../records/project/2026-12-14-photoshop-reuse-lighting/images/09-preview.webp)](../../../../../records/project/2026-12-14-photoshop-reuse-lighting/images/09-original.png)

**PS09 | 2026-12-08 193325 — Classroom surface, colour and lighting refinement**

[![PS10 | 2026-12-08 211003 — Further lighting and colour integration of the normal classroom](../../../../../records/project/2026-12-14-photoshop-reuse-lighting/images/10-preview.webp)](../../../../../records/project/2026-12-14-photoshop-reuse-lighting/images/10-original.png)

**PS10 | 2026-12-08 211003 — Further lighting and colour integration of the normal classroom**

<!-- layout:v1:start -->
</details>
<!-- layout:v1:end -->





<!-- layout:v1:start -->
<a id="layout-section-10"></a>
<!-- layout:v1:end -->

## 10. Back to Dream System: developing normal and transformed classroom views

With the foundation established, I reused the earlier Dream System for the transformed classroom while considering both normal and transformed images. I found the view referred to as 23093 clean and attractive, yet still needing refinement. That reference now matches 2026-12-08 230903: flying furniture, curved space, local highlights and a blue-violet environment are visible. It contrasts with the normal classroom in 211003, without independently validating Dream System Blueprint, triggering, transitions or plugin implementation.

The next question is **fine surface traces and local refinement** on top of the established composition and lighting. More dirt, darkness or polygons is not automatically higher quality. The actual method belongs to the next account and images. This record stops at identifying that need, without inventing completed sculpting, wear layers or runtime tests.


[![PS11 | 2026-12-08 230903 — Overall visual stage of the transformed classroom](../../../../../records/project/2026-12-14-photoshop-reuse-lighting/images/11-preview.webp)](../../../../../records/project/2026-12-14-photoshop-reuse-lighting/images/11-original.png)

**PS11 | 2026-12-08 230903 — Overall visual stage of the transformed classroom**

[Source images and checksums for this batch](../../../../../records/project/2026-12-14-photoshop-reuse-lighting/manifest.json)




<!-- layout:v1:start -->
<a id="layout-section-11"></a>
<!-- layout:v1:end -->

## Next: focal surfaces and final images

[Focal-asset refinement, warm/cool colour and final images](../focal-detail-and-color-finishing/README.md) — Continues the 9–11 December door/chair detail, smile, warm/cool relationships and Resolve finishing.
