<!-- language-switch:start -->
<p align="right">
  <a href="README.md"><kbd>English ✓</kbd></a> ·
  <a href="../../../../de/records/houdini/uv-and-material-workflow/README.md"><kbd>Deutsch</kbd></a> ·
  <a href="../../../../../records/houdini/uv-and-material-workflow/README.md"><kbd>中文</kbd></a>
</p>
<!-- language-switch:end -->

# UVs and Materials: From Initial Unwrapping to Animated Mapping

<!-- layout:v1:start -->
[Process overview](../../project/classroom-process-guide/README.md) · [← Modeling and initial motion](../modeling-and-initial-motion/README.md) · [Code-assisted asset production →](../code-assisted-prop-production/README.md)
<!-- layout:v1:end -->



Updated: 2026-12-14. This chapter combines my account with twenty-seven historical screenshots. Filenames provide a 2026-10-30 to 11-20 timeline, not exact start/end dates for every task. Material is archived before later curation; no model or repair is rerun here.

[Back to Houdini](../../../Houdini.md) · [Chapter 1: Modeling and initial motion](../modeling-and-initial-motion/README.md)



<!-- layout:v1:start -->
**On this page**

- [1. Earlier exploration: small-object animation and furniture](#layout-section-1)
- [2. 210415: color classification is not valid UV islands](#layout-section-2)
- [3. 225637 and 104548: material work preceded discovery of the UV problem](#layout-section-3)
- [4. 081224: fragmented islands became apparent in Painter](#layout-section-4)
- [5. Moving toward code-assisted, inspectable operations](#layout-section-5)
- [6. 115219: organized islands do not prove correct animated mapping](#layout-section-6)
- [7. November 8 midday: repeated unwraps, broken-looking results, and import failures](#layout-section-7)
- [8. 191548, 192735, 120908: static improvement was not animation acceptance](#layout-section-8)
- [9. November 9: trying and rejecting a directly generated air-conditioner mesh](#layout-section-9)
- [10. Changing direction: code-controlled generation instead of a one-off mesh](#layout-section-10)
- [11. November 9–11: wall UVs become locally usable for painting](#layout-section-11)
- [12. Window placement needs orientation as well as identity and position](#layout-section-12)
- [13. Timeline correction: Codex was not yet used in this stage](#layout-section-13)
- [14. November 19–20: usable static checkers, unresolved animation](#layout-section-14)
- [15. Later records and a reusable check order](#layout-section-15)
<!-- layout:v1:end -->



<!-- layout:v1:start -->
<a id="layout-section-1"></a>
<!-- layout:v1:end -->

## 1. Earlier exploration: small-object animation and furniture

After the desk-motion experiments, I explored chairs, small-object animation, modeling, and materials. Although my account briefly says “UI,” the subject here is UV/material preparation, before UI interaction development.

I originally intended to animate book pages manually in Blender, then chose AI-assisted animation code and considered the result acceptable. This batch contains no page-turn images, code, or test logs; implementation and acceptance scope remain to be documented.

### 210940: the furniture prototype

The October 30 image records an important source for later systems: desks/chairs could fly apart and also be used separately. I modeled the prototype mainly by hand. I had not yet established a dependable AI modeling workflow, and generated geometry often had unsuitable fragmentation or topology.

[![UV01 | 210940: hand-modeled furniture prototype and flying scene, an important origin of later systems.](../../../../../records/houdini/uv-and-material-workflow/images/01-preview.webp)](../../../../../records/houdini/uv-and-material-workflow/images/01-original.png)

**UV01｜210940: hand-modeled furniture prototype and flying scene, an important origin of later systems.**

### 160722 and 193146: refinement and room integration

The November 2 images record further furniture development and integration with the room/building structure. They document modeling and motion exploration, not validated UVs, complete animation, or UE performance.



<!-- layout:v1:start -->
<details>
<summary>More process images · 2 images · expand</summary>
<!-- layout:v1:end -->

[![UV02 | 160722: refined furniture and node organization.](../../../../../records/houdini/uv-and-material-workflow/images/02-preview.webp)](../../../../../records/houdini/uv-and-material-workflow/images/02-original.png)

**UV02｜160722: refined furniture and node organization.**
[![UV03 | 193146: early room-structure and furniture integration.](../../../../../records/houdini/uv-and-material-workflow/images/03-preview.webp)](../../../../../records/houdini/uv-and-material-workflow/images/03-original.png)

**UV03｜193146: early room-structure and furniture integration.**

<!-- layout:v1:start -->
</details>
<!-- layout:v1:end -->



### Maintenance costs of packing, subnetworks, and transforms

I used many packing and Transform operations, initially imagining their organization like Photoshop groups. Editing an internal component often removed the surrounding visual context, while accumulated transformations complicated changes. I wanted less unnecessary encapsulation and code assistance for repetitive operations.

**Pack packages geometry, Subnet organizes networks, and Transform changes transforms.** Missing surrounding context may also depend on display flags, context, or other-object visibility; it cannot be attributed to Pack alone. Python does not automatically solve hierarchy or identity problems. Reduce overlapping nesting/adjustments while retaining useful instancing and packing.



<!-- layout:v1:start -->
<a id="layout-section-2"></a>
<!-- layout:v1:end -->

## 2. 210415: color classification is not valid UV islands

On November 4, I distinguished parts or material categories with colors and believed preparation was progressing well. In retrospect, seams, unwrapping, and island organization had not been adequately planned during modeling.

[![UV04 | 210415: color categories in UE; color does not validate unwrapping.](../../../../../records/houdini/uv-and-material-workflow/images/04-preview.webp)](../../../../../records/houdini/uv-and-material-workflow/images/04-original.png)

**UV04｜210415: color categories in UE; color does not validate unwrapping.**

**Color, classification IDs, material assignments, and UV coordinates are different data.** Colors help inspection and IDs help stable classification; neither replaces unwrapping. The colored scene does not establish valid islands or a particular UV algorithm.



<!-- layout:v1:start -->
<a id="layout-section-3"></a>
<!-- layout:v1:end -->

## 3. 225637 and 104548: material work preceded discovery of the UV problem

The November 5 Painter furniture preview looked usable enough to continue; I did not yet fully recognize the layout problem.

[![UV05 | 225637: furniture material preview in Painter, not UV acceptance.](../../../../../records/houdini/uv-and-material-workflow/images/05-preview.webp)](../../../../../records/houdini/uv-and-material-workflow/images/05-original.png)

**UV05｜225637: furniture material preview in Painter, not UV acceptance.**

I then followed tutorial material to build a broad Master Material. I called it an “SSR universal material,” but the screenshot does not establish what SSR meant here, so it is not identified as a screen-space-reflection implementation.



<!-- layout:v1:start -->
<details>
<summary>More process images · 1 images · expand</summary>
<!-- layout:v1:end -->

[![UV06 | 104548: universal Master Material graph and preview.](../../../../../records/houdini/uv-and-material-workflow/images/06-preview.webp)](../../../../../records/houdini/uv-and-material-workflow/images/06-original.png)

**UV06｜104548: universal Master Material graph and preview.**

<!-- layout:v1:start -->
</details>
<!-- layout:v1:end -->



In my implementation, dependencies and parameters accumulated, migration between directories/projects and individual adjustments became awkward, and visual realism did not improve accordingly. A master material and its instances are distinct from mesh material slots; a complex graph is not proof of quality.

I increasingly preferred **creating the main textures and appearance in Substance Painter while retaining the necessary UE material implementation**, instead of first building a universal shader. UE still needs correct texture connections, sampling, parameters, and required dynamic effects. This is my workflow choice, not proof that UE shaders are generally inefficient or folder moves inherently costly. The specific migration failure was not reproduced here.



<!-- layout:v1:start -->
<a id="layout-section-4"></a>
<!-- layout:v1:end -->

## 4. 081224: fragmented islands became apparent in Painter

The November 8 morning image shows dense, fragmented islands and furniture texturing tests. In my account, this exposed a preparation failure: geometry could look usable while its UV structure obstructed material production.

[![UV07 | 081224: dense fragmented islands and texturing tests in Painter.](../../../../../records/houdini/uv-and-material-workflow/images/07-preview.webp)](../../../../../records/houdini/uv-and-material-workflow/images/07-original.png)

**UV07｜081224: dense fragmented islands and texturing tests in Painter.**

I spent considerable time painting small areas manually, entering a cycle of texture patching, further UV problems, and more patching. I report over two weeks of rework across this stage and subsequent mistaken approaches, with substantial stress. That duration is my account, not inferred from two images; repeated mentions of “two weeks” are not added together.

**Painting does not replace correcting the source UV structure.** Many small islands are not automatically invalid, but scale, seams, density, distortion, and correspondence must suit the goal. Validate UVs before detailed painting. I still lacked a mature, reusable general unwrapping workflow.



<!-- layout:v1:start -->
<a id="layout-section-5"></a>
<!-- layout:v1:end -->

## 5. Moving toward code-assisted, inspectable operations

After hearing in a community group about code-assisted production, I began asking AI to inspect project data and generate or adjust operations. The spoken tool name was “Quixel”; its identity is unresolved. This does not establish that Quixel repaired UVs, and another product name is not substituted.

This changed my collaboration method: define inputs, nodes, attributes, and checks rather than ask only for an appearance. Later scoped improvements do exist, but the November 8 image remains an early attempt; later success does not retroactively validate it.



<!-- layout:v1:start -->
<a id="layout-section-6"></a>
<!-- layout:v1:end -->

## 6. 115219: organized islands do not prove correct animated mapping

Later that day, the islands appeared better organized and I believed the problem solved. Subsequent animation showed unexpected texture behavior.

[![UV08 | 115219: early reference setup using Time Shift, unwrapping, layout, and Attribute Copy.](../../../../../records/houdini/uv-and-material-workflow/images/08-preview.webp)](../../../../../records/houdini/uv-and-material-workflow/images/08-original.png)

**UV08｜115219: early reference setup using Time Shift, unwrapping, layout, and Attribute Copy.**

Visible elements include the Alembic node `uv_test`, `timeshift1 → uvunwrap1 → uvlayout1`, and `attribcopy1` receiving live and reference branches. The screenshot does not show the Time Shift frame value, complete copy settings, or frame-by-frame correspondence. It cannot independently identify the failing node.

I understood the issue as “UVs stayed at frame one instead of following animation.” That account is retained, with these distinctions:

- **UVs are point/corner attributes, not a 3D object that must chase geometry.** For ordinary deformation with stable topology, fixed UV values can keep textures attached.
- **Freezing a rest reference with Time Shift can be correct.** The final geometry must remain live, with UVs assigned to corresponding corners; do not freeze the output or overwrite the wrong attributes.
- A cube becoming a sphere may preserve topology or generate new topology. The former can retain attachment but stretch the texture; remeshing invalidates assumptions about old point/corner order.
- Check the live input, attribute class, copied content, point/primitive/corner correspondence, and topology changes. Animated viewport appearance, export, Painter, and UE require separate validation.

The historical conclusion is that **this early approach's animated UV result was not confirmed correct; its exact cause cannot be established from a still image**. This chapter is not a new repair-success report.

<a id="nov08-09-continuation"></a>



<!-- layout:v1:start -->
<a id="layout-section-7"></a>
<!-- layout:v1:end -->

## 7. November 8 midday: repeated unwraps, broken-looking results, and import failures

I continued experimenting with AI and searching tutorials. I learned to assess their intended use: static procedural modeling, visual effects, and real-time game assets have different topology, animation, and performance requirements. A tutorial failing to solve my task does not necessarily make it wrong in its original context.

### 124510, 124821, 125941: unwrapped views but problematic output

124510 records another unwrap/export attempt; 124821 still shows a rest-reference unwrap/layout/copy arrangement. In 125941, Painter shows separated, missing, or broken-looking components. I also recall lost UVs and files Painter would not import. This made me reluctant to alter the frame-one setting AI had confidently recommended.

[![UVB01 | 124510: another UV unwrap/export setup.](../../../../../records/houdini/uv-and-material-workflow/images/nov08-09/01-preview.webp)](../../../../../records/houdini/uv-and-material-workflow/images/nov08-09/01-original.png)

**UVB01｜124510: another UV unwrap/export setup.**


<!-- layout:v1:start -->
<details>
<summary>More process images · 2 images · expand</summary>
<!-- layout:v1:end -->

[![UVB02 | 124821: rest UV copy followed by PolyReduce; warning details are not shown.](../../../../../records/houdini/uv-and-material-workflow/images/nov08-09/02-preview.webp)](../../../../../records/houdini/uv-and-material-workflow/images/nov08-09/02-original.png)

**UVB02｜124821: rest UV copy followed by PolyReduce; warning details are not shown.**
[![UVB03 | 125941: separated, missing, or broken-looking parts in Painter.](../../../../../records/houdini/uv-and-material-workflow/images/nov08-09/03-preview.webp)](../../../../../records/houdini/uv-and-material-workflow/images/nov08-09/03-original.png)

**UVB03｜125941: separated, missing, or broken-looking parts in Painter.**

<!-- layout:v1:start -->
</details>
<!-- layout:v1:end -->



**Disconnected geometry, normal/display problems, absent UV attributes, and import failure** are distinct symptoms. These images do not establish one shared cause or prove that unwrapping itself necessarily destroyed the geometry.

124821 shows a live route through `divide1 → attribcopy1 → polyreduce1 → rop_alembic1`, and a reference branch from Divide through `timeshift1 → uvunwrap1 → uvlayout1`. PolyReduce displays approximately 44.50% retained; Merge and export nodes have warning markers. Their full parameters and warning messages are not shown. The following are investigation paths, not findings:

| Symptom | What to inspect |
| --- | --- |
| Missing/broken-looking parts | Groups, deletions, actual export objects, geometry operations/reduction removing small components, normals, transforms, and animation |
| Missing UVs | Presence and attribute class of `uv`, copy/cleanup operations, export inclusion and importer interpretation |
| Painter rejecting a file | Exact error, format, valid geometry, completed export and readable file; missing UVs are not the only possible cause |
| Animated texture problems | Live geometry input, rest/live corner correspondence, reduction changing topology per frame, and whether only intended attributes are copied |

A version-matched HIP, actual exported file, and logs are required for a cause determination. No old installer is resumed here.



<!-- layout:v1:start -->
<a id="layout-section-8"></a>
<!-- layout:v1:end -->

## 8. 191548, 192735, 120908: static improvement was not animation acceptance

191548 on the evening of November 8 shows a more organized UV layout. I recall repeated import checks eventually giving a more even wood-texture appearance in a static state. 120908 on November 9 records furniture/material preview in UE.

[![UVB04 | 191548: more organized static UV layout, not animation acceptance.](../../../../../records/houdini/uv-and-material-workflow/images/nov08-09/04-preview.webp)](../../../../../records/houdini/uv-and-material-workflow/images/nov08-09/04-original.png)

**UVB04｜191548: more organized static UV layout, not animation acceptance.**


<!-- layout:v1:start -->
<details>
<summary>More process images · 1 images · expand</summary>
<!-- layout:v1:end -->

[![UVB06 | 120908: November 9 UE furniture/wood-material preview; other frames not established.](../../../../../records/houdini/uv-and-material-workflow/images/nov08-09/06-preview.webp)](../../../../../records/houdini/uv-and-material-workflow/images/nov08-09/06-original.png)

**UVB06｜120908: November 9 UE furniture/wood-material preview; other frames not established.**

<!-- layout:v1:start -->
</details>
<!-- layout:v1:end -->



Wood grain orientation remained inconsistent: horizontal on some components and vertical on others, complicating further work. **Texture density, island orientation, seams, and animated attachment require separate checks.** Even-looking grain does not establish correct direction or correct later frames.

The 2D view in 192735 also shows prominent triangular/diagonal patch patterns:



<!-- layout:v1:start -->
<details>
<summary>More process images · 1 images · expand</summary>
<!-- layout:v1:end -->

[![UVB05 | 192735: triangular/diagonal patterns in the 2D view; cause unconfirmed.](../../../../../records/houdini/uv-and-material-workflow/images/nov08-09/05-preview.webp)](../../../../../records/houdini/uv-and-material-workflow/images/nov08-09/05-original.png)

**UVB05｜192735: triangular/diagonal patterns in the 2D view; cause unconfirmed.**

<!-- layout:v1:start -->
</details>
<!-- layout:v1:end -->



This corresponds to the visual problem I reported, but does not independently distinguish triangulation, UV distortion, material direction, or normals. Triangles are not universally invalid, and the image does not establish a specific newly added node.

At this November 9 stage, I considered frame one/static appearance usable, while **other animation frames still showed texture problems**. This is not full-frame, all-asset, or complete-export acceptance. I had treated AI's confident frame-one instruction as an untouchable rule and confused one-frame improvement with pipeline success. That communication lesson matters, while the distinction remains: a Time Shift reference can be correct, and the precise correspondence/output error is unresolved here.

The previously reported two-plus weeks and these attempts describe the same continuing frustration, not additional periods to add together. Later UV revisions also concern changed models, quantities, topology, grain density, and orientation; they cannot all be blamed on one Time Shift. Further material will preserve each version's scope.



<!-- layout:v1:start -->
<a id="layout-section-9"></a>
<!-- layout:v1:end -->

## 9. November 9: trying and rejecting a directly generated air-conditioner mesh

Furniture work had taken over a month, with repeated UV rework. I questioned whether repeating that effort for an air conditioner and every later asset was sustainable, and tried an online image/AI-to-3D generation route.

[![UVB07 | 121917: generated air-conditioner sample inspected in UE.](../../../../../records/houdini/uv-and-material-workflow/images/nov08-09/07-preview.webp)](../../../../../records/houdini/uv-and-material-workflow/images/nov08-09/07-original.png)

**UVB07｜121917: generated air-conditioner sample inspected in UE.**


<!-- layout:v1:start -->
<details>
<summary>More process images · 2 images · expand</summary>
<!-- layout:v1:end -->

[![UVB08 | 122051: generation page showing Trellis 3D and displayed statistics.](../../../../../records/houdini/uv-and-material-workflow/images/nov08-09/08-preview.webp)](../../../../../records/houdini/uv-and-material-workflow/images/nov08-09/08-original.png)

**UVB08｜122051: generation page showing Trellis 3D and displayed statistics.**
[![UVB09 | 122651: triangular wireframe inspection of the air-conditioner sample.](../../../../../records/houdini/uv-and-material-workflow/images/nov08-09/09-preview.webp)](../../../../../records/houdini/uv-and-material-workflow/images/nov08-09/09-original.png)

**UVB09｜122651: triangular wireframe inspection of the air-conditioner sample.**

<!-- layout:v1:start -->
</details>
<!-- layout:v1:end -->



The images show a UE sample, the generation page, and wireframe inspection. The page reads **Model: Trellis 3D**, with 13,639 vertices and 22,040 triangles. These are displayed figures, not an independent mesh audit. The screenshot does not establish the hosting service domain, free-tier limits, or model version. The UE wireframe shows irregular triangulation, not proof that every triangle is disconnected. Its appearance did not meet my hard-surface target.

I found this sample impractical to edit by component, unwrap, and texture within my available time, tools, and skills, and did not adopt it. That practical judgment does not prove the mesh is technically impossible to repair.

I compared this with an unsatisfactory RealityCapture experience roughly two years earlier. Photogrammetry and generative modeling are different methods; those personal samples do not establish that every free product behaves identically. The deciding issue was **lack of convenient structural control, with further credit consumption offering no guarantee of a maintainable asset**.



<!-- layout:v1:start -->
<a id="layout-section-10"></a>
<!-- layout:v1:end -->

## 10. Changing direction: code-controlled generation instead of a one-off mesh

I chose to investigate Codex/AI-assisted procedural-model development rather than make direct finished-mesh generation my main workflow. For an air conditioner, I wanted explicit controls for dimensions, component structure, and bevels, while retaining inspectable topology, UVs, and material relationships.

This was a change of production goals and research direction, **not a completed parametric air-conditioner generator at that date**. Code alone guarantees no correctness: parameters, component responsibilities, stable identity, UV planning, and validation still need to be designed. Subsequent research will be documented separately.

<a id="wall-uv-and-window-integration"></a>



<!-- layout:v1:start -->
<a id="layout-section-11"></a>
<!-- layout:v1:end -->

## 11. November 9–11: wall UVs become locally usable for painting

Filenames establish 2026-11-09; one spoken reference to January 9 is therefore recorded as November 9 here. The 144802 Painter view contains the room and a few large 2D shapes. 152616 shows walls/windows in 3D; 152848 shows large and circular UV regions in Houdini.

[![UV3-06 | 144802: room and a few large 2D shapes in Painter.](../../../../../records/project/2026-12-14-uv3-composition/images/06-preview.webp)](../../../../../records/project/2026-12-14-uv3-composition/images/06-original.png)

**UV3-06｜144802: room and a few large 2D shapes in Painter.**


<!-- layout:v1:start -->
<details>
<summary>More process images · 2 images · expand</summary>
<!-- layout:v1:end -->

[![UV3-07 | 152616: 3D preview of windows, walls, and components.](../../../../../records/project/2026-12-14-uv3-composition/images/07-preview.webp)](../../../../../records/project/2026-12-14-uv3-composition/images/07-original.png)

**UV3-07｜152616: 3D preview of windows, walls, and components.**
[![UV3-08 | 152848: large and circular UV regions in Houdini.](../../../../../records/project/2026-12-14-uv3-composition/images/08-preview.webp)](../../../../../records/project/2026-12-14-uv3-composition/images/08-original.png)

**UV3-08｜152848: large and circular UV regions in Houdini.**

<!-- layout:v1:start -->
</details>
<!-- layout:v1:end -->



I did not understand these “large white panels” and could not paint as intended. **Large islands, white display, or circular islands are not automatically wrong.** Interpretation requires selected geometry, projection, scale, distortion, and texture sets. The screenshots do not establish which part every island belongs to.

I sought AI assistance with wall-UV organization/distribution. In my account, the 170120 stage gave usable static results; 183921 in Painter and the November 10 record show more subdivided layouts. My practical assessment was that I could now paint on the surface.



<!-- layout:v1:start -->
<details>
<summary>More process images · 3 images · expand</summary>
<!-- layout:v1:end -->

[![UV3-09 | 170120: static classroom material/lighting check, not full-animation acceptance.](../../../../../records/project/2026-12-14-uv3-composition/images/09-preview.webp)](../../../../../records/project/2026-12-14-uv3-composition/images/09-original.png)

**UV3-09｜170120: static classroom material/lighting check, not full-animation acceptance.**
[![UV3-10 | 183921: room geometry and more subdivided UV layout in Painter.](../../../../../records/project/2026-12-14-uv3-composition/images/10-preview.webp)](../../../../../records/project/2026-12-14-uv3-composition/images/10-original.png)

**UV3-10｜183921: room geometry and more subdivided UV layout in Painter.**
[![UV3-11 | 083546: November 10 UV layout and inspection interface.](../../../../../records/project/2026-12-14-uv3-composition/images/11-preview.webp)](../../../../../records/project/2026-12-14-uv3-composition/images/11-original.png)

**UV3-11｜083546: November 10 UV layout and inspection interface.**

<!-- layout:v1:start -->
</details>
<!-- layout:v1:end -->



This is **my retrospective assessment of local static paintability**, not a numerical texel-density test or complete acceptance of every wall, frame, and export. I estimated about three days for this wall stage; that local recollection does not replace the earlier two-plus-week account across the broader UV work.

### An intuitive explanation of Time Shift

Time Shift evaluates upstream geometry at a specified time. A constant frame, such as frame one, produces a rest reference. With a time-varying parameter, it can also retime data; freezing is not its only use.

No additional downstream unwrap is not necessarily a problem. With valid topology and correspondence, rest UVs can be transferred to live animated geometry without changing their values every frame. Check which branch supplies final geometry rather than treating the node's presence as the cause. These images still do not independently identify the historical failure.



<!-- layout:v1:start -->
<a id="layout-section-12"></a>
<!-- layout:v1:end -->

## 12. Window placement needs orientation as well as identity and position

After wall painting improved, I investigated placing windows automatically at openings. The idea used points and stable identifiers, but some source models had an approximately minus-90-degree orientation difference requiring correction in Houdini.

[![UV3-12 | 111919: November 11 wall/window parts, category colors, and node network.](../../../../../records/project/2026-12-14-uv3-composition/images/12-preview.webp)](../../../../../records/project/2026-12-14-uv3-composition/images/12-original.png)

**UV3-12｜111919: November 11 wall/window parts, category colors, and node network.**

**An ID identifies the component, point position locates it, 3D orientation directs it, and UVs describe 2D surface texture coordinates.** IDs or UVs alone are insufficient for placement. A future pipeline could supply template orientation through `orient` or suitable `N/up`, while standardizing source forward/up axes, units, pivots, and dimensions. This is a recommendation, not a claim that those controls were all implemented then.

Match Size and Transform perform defined scale/translation/rotation operations; they do not inherently introduce erroneous offsets. Reference bounds, pivots, operation order, and expected coordinates need to agree. Expensive or high-quality assets still require axis, unit, and pivot checks.

Given workstation load and uncertainty in source assets, I preferred completing alignment, sizing, and simulation in Houdini before UE integration checks, reducing repeated adjustments across applications. This was a resource-dependent decision, not a universal pipeline rule.



<!-- layout:v1:start -->
<a id="layout-section-13"></a>
<!-- layout:v1:end -->

## 13. Timeline correction: Codex was not yet used in this stage

My latest account explicitly corrects the timeline: around November 9–11 I still relied on manual modeling and other AI experiments and **had not yet used Codex**. Earlier accounts sometimes used “AI” and “Codex” interchangeably. This correction governs attribution of the early advice; the specific earlier tools remain unconfirmed. Later Codex work is documented through its own evidence.

Attention then shifted toward color, value, and composition. See [environment art: from motion to composition and visual focus](../../environment/composition-and-value-development/README.md). Functional technology was a starting point, not a substitute for visual organization.

<a id="checker-tests-nov19-20"></a>



<!-- layout:v1:start -->
<a id="layout-section-14"></a>
<!-- layout:v1:end -->

## 14. November 19–20: usable static checkers, unresolved animation

The work did not end with the November 9 static improvement. I recall problems recurring from November 8 into November 19–20, with art and other modeling experiments in parallel. These overlapping periods are not added together, and later scoped successes are not backdated.

### 220821: UV Quick Shade makes problems visible

I learned to preview checker patterns with UV Quick Shade. Static furniture in 220821 shows their distribution, aiding inspection of scale, direction, and distortion. This is a diagnostic tool, not an automatic UV repair, and a plausible still does not validate the animation.

[![ART4-03 | 220821: static furniture and UV Quick Shade checker preview.](../../../../../records/project/2026-12-14-art-and-code-props/images/03-preview.webp)](../../../../../records/project/2026-12-14-art-and-code-props/images/03-original.png)

**ART4-03｜220821: static furniture and UV Quick Shade checker preview.**

### 222708: animated problems and a topology guard

Motion still produced stretched or confused checker appearance. The 222708 image also preserves a failed attempt's log:

> RuntimeError: UV unwrap changed topology; stopped before installing UV copy.



<!-- layout:v1:start -->
<details>
<summary>More process images · 1 images · expand</summary>
<!-- layout:v1:end -->

[![ART4-04 | 222708: motion-state checkers and topology-guard error; stopped before copy installation.](../../../../../records/project/2026-12-14-art-and-code-props/images/04-preview.webp)](../../../../../records/project/2026-12-14-art-and-code-props/images/04-original.png)

**ART4-04｜222708: motion-state checkers and topology-guard error; stopped before copy installation.**

<!-- layout:v1:start -->
</details>
<!-- layout:v1:end -->



The supported conclusion is that **this unwrap changed the topology conditions checked by the script, so installation stopped before UV copying**. Do not remove the guard to force a pass or interpret the post-stop view as a newly installed fix. Matching counts/topology summaries at a few sampled frames do not certify all frames or corner correspondence.

Check upstream animation topology, structural changes during reference unwrapping, correspondence between the geometries, and later reduction/export independently. A Time Shift rest reference is a separate question. These images do not establish every historical failure's precise cause.

### 005447: texturing continued before technical stability



<!-- layout:v1:start -->
<details>
<summary>More process images · 1 images · expand</summary>
<!-- layout:v1:end -->

[![ART4-05 | 005447: material, texture, and UV experiments in Painter.](../../../../../records/project/2026-12-14-art-and-code-props/images/05-preview.webp)](../../../../../records/project/2026-12-14-art-and-code-props/images/05-original.png)

**ART4-05｜005447: material, texture, and UV experiments in Painter.**

<!-- layout:v1:start -->
</details>
<!-- layout:v1:end -->



I continued exploring Painter materials and collage while static paintability distracted from motion problems. My current account describes progress around November 20, not complete resolution, before attention shifted toward code-assisted modeling. Later records retain their own scoped acceptance and stop decisions.



<!-- layout:v1:start -->
<a id="layout-section-15"></a>
<!-- layout:v1:end -->

## 15. Later records and a reusable check order

The later [rest-reference UV-to-animation record](../../../Houdini.md#room-uv-animation-20261125) preserves scoped success for a particular version. It does not validate every Time Shift/Attribute Copy arrangement, nor resolve the later unfinished/stopped [Boolean furniture repair](../2026-12-10-desk-boolean-uv/README.md) or [120 imported-prop UV work](../2026-12-10-new-props-uv/README.md). This chapter documents the early process without restarting those tasks.

| Stage | Question |
| --- | --- |
| Modeling/classification | Are deformation structure, part identity, and material categories clear? |
| Static UVs | Do seams, distortion, density, orientation, and padding suit the target? Is overlap intentional? |
| Material sample | Were checker patterns and simple materials checked before detailed painting? |
| Animation | Is output geometry live, and is reference correspondence still valid? |
| Export/use | Was the same version independently checked in export, Painter, and UE? |

Preserving failed approaches helps prevent confusing visible geometry, colored categories, or organized UV views with a valid material/animation pipeline. The rework identifies missing validation; self-criticism need not replace analysis. Further material will extend this topic.
