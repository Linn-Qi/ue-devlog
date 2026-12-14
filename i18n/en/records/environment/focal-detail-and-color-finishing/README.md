<!-- language-switch:start -->
<p align="right">
  <a href="README.md"><kbd>English ✓</kbd></a> ·
  <a href="../../../../../i18n/de/records/environment/focal-detail-and-color-finishing/README.md"><kbd>Deutsch</kbd></a> ·
  <a href="../../../../../records/environment/focal-detail-and-color-finishing/README.md"><kbd>中文</kbd></a>
</p>
<!-- language-switch:end -->

# Focal-asset refinement, warm/cool colour and final images

<!-- layout:v1:start -->
[Process overview](../../project/classroom-process-guide/README.md) · [← Background depth, spatial reuse and lighting](../exterior-depth-and-detail/README.md)
<!-- layout:v1:end -->



Updated: 2026-12-14

Based on my retrospective and 22 historical screenshots dated 9–11 December 2026. All original PNGs are retained with clickable lightweight previews, before later curation. AAA in the archive title expresses my aspiration; the record describes concrete methods and images.

[Environment](../../../Environment.md) · [Materials](../../../Material.md) · [Dream System](../../../Dream_System.md) · [Previous stage: space and lighting](../exterior-depth-and-detail/README.md#photoshop-reuse-and-lighting) · [UV issues and technical record](../../../records/houdini/uv-and-material-workflow/README.md)



<!-- layout:v1:start -->
**On this page**

- [1. Allocate refinement by camera and lighting](#layout-section-1)
- [2. UE as a palette, and authorized asset reuse](#layout-section-2)
- [3. Reuse animation logic while retaining the failed UV revision](#layout-section-3)
- [4. A Resolve smile and reuse of BP Dream System](#layout-section-4)
- [5. Adjust local colour through painterly warm/cool relationships](#layout-section-5)
- [6. An Impressionist direction: Photoshop plan to Painter textures](#layout-section-6)
- [7. Selected final images and post-production handoff](#layout-section-7)
<!-- layout:v1:end -->



<!-- layout:v1:start -->
<a id="layout-section-1"></a>
<!-- layout:v1:end -->

## 1. Allocate refinement by camera and lighting

At this stage I stopped refining every asset equally. I selected places the viewer would actually inspect: the near door, a centrally lit blue-tinted chair and a few foreground chairs. Lighting, value and colour contrast direct attention, so these areas received priority. Illumination was one criterion in this scene, alongside screen size, sharpness, silhouette and narrative role.

115842 records the door and room; 120943 shows the door surface and 2D layout in Painter; 125050 returns to the UE scene; 151715 continues furniture refinement. In my retrospective, four foreground chairs received most of the detailed work, enough for this camera. That camera-based choice does not complete every other viewpoint.

Here my spoken term “sculpting” mainly refers to refining surface textures, wear and relief. Painter views alone do not prove new geometric sculpting or displacement. 162719 shows the transformed scene at that stage for comparison.

[![FIN01 | 2026-12-09 115842 — Door and lit furniture before further refinement](../../../../../records/project/2026-12-14-focal-detail-finishing/images/01-preview.webp)](../../../../../records/project/2026-12-14-focal-detail-finishing/images/01-original.png)

**FIN01 | 2026-12-09 115842 — Door and lit furniture before further refinement**



<!-- layout:v1:start -->
<details>
<summary>More process images · 4 images · expand</summary>
<!-- layout:v1:end -->

[![FIN02 | 2026-12-09 120943 — Door surface and 2D layout in Painter](../../../../../records/project/2026-12-14-focal-detail-finishing/images/02-preview.webp)](../../../../../records/project/2026-12-14-focal-detail-finishing/images/02-original.png)

**FIN02 | 2026-12-09 120943 — Door surface and 2D layout in Painter**

[![FIN04 | 2026-12-09 125050 — Door and classroom back in UE](../../../../../records/project/2026-12-14-focal-detail-finishing/images/04-preview.webp)](../../../../../records/project/2026-12-14-focal-detail-finishing/images/04-original.png)

**FIN04 | 2026-12-09 125050 — Door and classroom back in UE**

[![FIN05 | 2026-12-09 151715 — Focal furniture refinement in Painter](../../../../../records/project/2026-12-14-focal-detail-finishing/images/05-preview.webp)](../../../../../records/project/2026-12-14-focal-detail-finishing/images/05-original.png)

**FIN05 | 2026-12-09 151715 — Focal furniture refinement in Painter**

[![FIN06 | 2026-12-09 162719 — Transformed classroom stage](../../../../../records/project/2026-12-14-focal-detail-finishing/images/06-preview.webp)](../../../../../records/project/2026-12-14-focal-detail-finishing/images/06-original.png)

**FIN06 | 2026-12-09 162719 — Transformed classroom stage**

<!-- layout:v1:start -->
</details>
<!-- layout:v1:end -->





<!-- layout:v1:start -->
<a id="layout-section-2"></a>
<!-- layout:v1:end -->

## 2. UE as a palette, and authorized asset reuse

123251 shows the UE material graph and scene. I used UE as a palette: Lerp and colour mixing helped local materials fit the overall lighting and colour rather than making each object attractive in isolation. This describes my artistic focus, not a claim that UE only mixes colours or that I used only one node.

Lerp interpolates between two inputs according to Alpha. It is a mixing tool, not automatic colour harmony. Judging value, saturation, edges and warm/cool relationships remains necessary, with masks and parameters where appropriate.

175449 records the scene after reusing models from another source. **According to my account, these models were given to me with commercial-use authorization.** Preserve that attribution rather than presenting all models as original work. Authorization documents are not included in this batch, and the screenshot alone does not identify a complete asset list.

[![FIN03 | 2026-12-09 123251 — UE scene and colour-blending material graph](../../../../../records/project/2026-12-14-focal-detail-finishing/images/03-preview.webp)](../../../../../records/project/2026-12-14-focal-detail-finishing/images/03-original.png)

**FIN03 | 2026-12-09 123251 — UE scene and colour-blending material graph**



<!-- layout:v1:start -->
<details>
<summary>More process images · 1 images · expand</summary>
<!-- layout:v1:end -->

[![FIN07 | 2026-12-09 175449 — Scene after third-party asset reuse; authorization reported by the author](../../../../../records/project/2026-12-14-focal-detail-finishing/images/07-preview.webp)](../../../../../records/project/2026-12-14-focal-detail-finishing/images/07-original.png)

**FIN07 | 2026-12-09 175449 — Scene after third-party asset reuse; authorization reported by the author**

<!-- layout:v1:start -->
</details>
<!-- layout:v1:end -->





<!-- layout:v1:start -->
<a id="layout-section-3"></a>
<!-- layout:v1:end -->

## 3. Reuse animation logic while retaining the failed UV revision

I added books through the existing nodes and scattering-motion logic. 195848 records book checkers/nodes, 112133 a desk/chair/book checker inspection, and 174317/174428 the normal and transformed views. A working logic can be extended, but identities, transforms, UVs, materials and parent relationships still require separate checks. Visible joint motion is not full-animation acceptance.

The later attempt to add nuts/holes to existing furniture failed to preserve the old UVs and painted textures and was abandoned. This agrees with the earlier record that the chair UV repair after screws/Booleans failed acceptance and was stopped. Attractive stage images do not retroactively repair it.

The lesson is not that every UV change destroys painting. Rather, changing topology, layouts or material assignment means existing texture correspondence cannot be assumed. Define the edit, later deformation and texture-preservation route first; validate transfer or reprojection separately if needed. No stopped repair is resumed here.

AI collaboration also needs visibility: it must understand the current nodes and constraints, or I must be able to inspect what it changes. Waiting blindly for opaque UV code makes diagnosis harder.

[![FIN08 | 2026-12-09 195848 — Book checkers and nodes in Houdini](../../../../../records/project/2026-12-14-focal-detail-finishing/images/08-preview.webp)](../../../../../records/project/2026-12-14-focal-detail-finishing/images/08-original.png)

**FIN08 | 2026-12-09 195848 — Book checkers and nodes in Houdini**



<!-- layout:v1:start -->
<details>
<summary>More process images · 3 images · expand</summary>
<!-- layout:v1:end -->

[![FIN09 | 2026-12-10 112133 — Furniture and book checker inspection](../../../../../records/project/2026-12-14-focal-detail-finishing/images/09-preview.webp)](../../../../../records/project/2026-12-14-focal-detail-finishing/images/09-original.png)

**FIN09 | 2026-12-10 112133 — Furniture and book checker inspection**

[![FIN10 | 2026-12-10 174317 — Normal classroom after adding books](../../../../../records/project/2026-12-14-focal-detail-finishing/images/10-preview.webp)](../../../../../records/project/2026-12-14-focal-detail-finishing/images/10-original.png)

**FIN10 | 2026-12-10 174317 — Normal classroom after adding books**

[![FIN11 | 2026-12-10 174428 — Transformed classroom after adding books](../../../../../records/project/2026-12-14-focal-detail-finishing/images/11-preview.webp)](../../../../../records/project/2026-12-14-focal-detail-finishing/images/11-original.png)

**FIN11 | 2026-12-10 174428 — Transformed classroom after adding books**

<!-- layout:v1:start -->
</details>
<!-- layout:v1:end -->





<!-- layout:v1:start -->
<a id="layout-section-4"></a>
<!-- layout:v1:end -->

## 4. A Resolve smile and reuse of BP Dream System

When the image lacked a central cue, I returned to the earlier idea of a gradually appearing smile on the board. Rather than building everything in UE, I used familiar DaVinci Resolve tools to create the smile imagery/glow, then imported it into UE. 195436 shows the Resolve interface, 200854 the UE resources/preview, and 212843 the motif in the transformed scene. They do not establish a specific final image/video format or material wiring.

I then reused the earlier BP Dream System to involve selected materials in blending and gradual appearance. The name and reuse account come from my production description. Screenshots show visual/editor states, not independent validation of triggering, continuous transitions, every Blueprint path or SceneCue plugin functions.

When several applications can achieve an effect, my choice is the familiar route that reaches the goal efficiently and transfers reliably. The final test is whether it creates a focal cue in the scene, beyond an attractive isolated smile preview.

[![FIN12 | 2026-12-10 195436 — Smile creation in DaVinci Resolve](../../../../../records/project/2026-12-14-focal-detail-finishing/images/12-preview.webp)](../../../../../records/project/2026-12-14-focal-detail-finishing/images/12-original.png)

**FIN12 | 2026-12-10 195436 — Smile creation in DaVinci Resolve**



<!-- layout:v1:start -->
<details>
<summary>More process images · 2 images · expand</summary>
<!-- layout:v1:end -->

[![FIN13 | 2026-12-10 200854 — Smile resources and preview in UE](../../../../../records/project/2026-12-14-focal-detail-finishing/images/13-preview.webp)](../../../../../records/project/2026-12-14-focal-detail-finishing/images/13-original.png)

**FIN13 | 2026-12-10 200854 — Smile resources and preview in UE**

[![FIN14 | 2026-12-10 212843 — Smile motif integrated into the transformed space](../../../../../records/project/2026-12-14-focal-detail-finishing/images/14-preview.webp)](../../../../../records/project/2026-12-14-focal-detail-finishing/images/14-original.png)

**FIN14 | 2026-12-10 212843 — Smile motif integrated into the transformed space**

<!-- layout:v1:start -->
</details>
<!-- layout:v1:end -->





<!-- layout:v1:start -->
<a id="layout-section-5"></a>
<!-- layout:v1:end -->

## 5. Adjust local colour through painterly warm/cool relationships

After the overall direction was established, I inspected local warm/cool relationships. Foreground desks and chairs can carry cool reflections and warm illumination together; hue, value and saturation help distinguish them from their surroundings, rather than tinting everything uniformly warm or cool.

234543 shows the bag being made red in Painter; 002152 shows the following normal-classroom result; 011554 continues the transformed scene with material/timeline editing. In my judgment that area had become too cool, and the red bag supplied a useful warm counterpoint. This is a composition-specific decision, not a rule that every cool area needs a red object.

My contribution is recognizing excessive similarity, deciding where contrast belongs, and choosing its colour, strength and area. Automation can execute recolouring; the reason and degree remain artistic decisions.

[![FIN15 | 2026-12-10 234543 — Red-bag adjustment in Painter](../../../../../records/project/2026-12-14-focal-detail-finishing/images/15-preview.webp)](../../../../../records/project/2026-12-14-focal-detail-finishing/images/15-original.png)

**FIN15 | 2026-12-10 234543 — Red-bag adjustment in Painter**



<!-- layout:v1:start -->
<details>
<summary>More process images · 2 images · expand</summary>
<!-- layout:v1:end -->

[![FIN16 | 2026-12-11 002152 — Normal scene with the red bag](../../../../../records/project/2026-12-14-focal-detail-finishing/images/16-preview.webp)](../../../../../records/project/2026-12-14-focal-detail-finishing/images/16-original.png)

**FIN16 | 2026-12-11 002152 — Normal scene with the red bag**

[![FIN17 | 2026-12-11 011554 — Transformed image, material graph and timeline](../../../../../records/project/2026-12-14-focal-detail-finishing/images/17-preview.webp)](../../../../../records/project/2026-12-14-focal-detail-finishing/images/17-original.png)

**FIN17 | 2026-12-11 011554 — Transformed image, material graph and timeline**

<!-- layout:v1:start -->
</details>
<!-- layout:v1:end -->





<!-- layout:v1:start -->
<a id="layout-section-6"></a>
<!-- layout:v1:end -->

## 6. An Impressionist direction: Photoshop plan to Painter textures

100506 records a further Photoshop colour plan. Inspired by Impressionism, particularly Monet's treatment of light and colour, I explored richer colour relationships in the transformed space. This records influence and direction. No identifiable, source-checked Monet original is supplied here, so no painting title is invented and reference art is not claimed as my own.

111511 shows Painter surfaces and a strip/block-like 2D layout. The existing UV separation of railings/related pieces made continuous imagery and brushwork laborious. The screenshot shows the layout, not why every island was cut that way. I continued working with the existing layout; this does not reopen or certify a stopped UV repair.

183854 presents richer warm/cool relationships and ground/surface variation. I considered the image more mature; that is an artistic assessment, not an AAA certification. The task remained comparing whole and detail, beyond adding texture noise.

[![FIN18 | 2026-12-11 100506 — Photoshop image study toward an Impressionist direction](../../../../../records/project/2026-12-14-focal-detail-finishing/images/18-preview.webp)](../../../../../records/project/2026-12-14-focal-detail-finishing/images/18-original.png)

**FIN18 | 2026-12-11 100506 — Photoshop image study toward an Impressionist direction**



<!-- layout:v1:start -->
<details>
<summary>More process images · 2 images · expand</summary>
<!-- layout:v1:end -->

[![FIN19 | 2026-12-11 111511 — Painter surface and strip/block-like 2D layout](../../../../../records/project/2026-12-14-focal-detail-finishing/images/19-preview.webp)](../../../../../records/project/2026-12-14-focal-detail-finishing/images/19-original.png)

**FIN19 | 2026-12-11 111511 — Painter surface and strip/block-like 2D layout**

[![FIN20 | 2026-12-11 183854 — Richer lighting, colour and surface stage](../../../../../records/project/2026-12-14-focal-detail-finishing/images/20-preview.webp)](../../../../../records/project/2026-12-14-focal-detail-finishing/images/20-original.png)

**FIN20 | 2026-12-11 183854 — Richer lighting, colour and surface stage**

<!-- layout:v1:start -->
</details>
<!-- layout:v1:end -->





<!-- layout:v1:start -->
<a id="layout-section-7"></a>
<!-- layout:v1:end -->

## 7. Selected final images and post-production handoff

In this account, the selected normal-classroom image is **2026-12-11 214003**. The spoken 213923 and later 214013 are resolved against that actual filename. 220359 shows the transformed classroom in Resolve's post-production interface. Returning to familiar Resolve tools closes this art workflow.

“Final” means the image state I selected for this iteration, not validation of a complete game, all viewpoints, transitions, export specifications or performance. This publication organizes documents and images without changing native models, materials or Blueprints. The portfolio can show these selections while the technical journal retains unresolved issues and failed routes.

[![FIN21 | 2026-12-11 214003 — Author-selected final normal-classroom image](../../../../../records/project/2026-12-14-focal-detail-finishing/images/21-preview.webp)](../../../../../records/project/2026-12-14-focal-detail-finishing/images/21-original.png)

**FIN21 | 2026-12-11 214003 — Author-selected final normal-classroom image**



<!-- layout:v1:start -->
<details>
<summary>More process images · 1 images · expand</summary>
<!-- layout:v1:end -->

[![FIN22 | 2026-12-11 220359 — Transformed classroom and finishing in DaVinci Resolve](../../../../../records/project/2026-12-14-focal-detail-finishing/images/22-preview.webp)](../../../../../records/project/2026-12-14-focal-detail-finishing/images/22-original.png)

**FIN22 | 2026-12-11 220359 — Transformed classroom and finishing in DaVinci Resolve**

<!-- layout:v1:start -->
</details>
<!-- layout:v1:end -->



[Source-image manifest and checksums](../../../../../records/project/2026-12-14-focal-detail-finishing/manifest.json)
