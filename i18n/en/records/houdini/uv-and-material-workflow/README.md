<!-- language-switch:start -->
<p align="right">
  <a href="../../../../../records/houdini/uv-and-material-workflow/README.md"><kbd>中文</kbd></a> ·
  <a href="README.md"><kbd>English ✓</kbd></a> ·
  <a href="../../../../de/records/houdini/uv-and-material-workflow/README.md"><kbd>Deutsch</kbd></a>
</p>
<!-- language-switch:end -->

# UVs and Materials: From Initial Unwrapping to Animated Mapping

Updated: 2026-12-14. This chapter combines my account with seventeen historical screenshots. Filenames provide a 2026-10-30 to 11-09 timeline, not exact start/end dates for every task. Material is archived before later curation; no model or repair is rerun here.

[Back to Houdini](../../../Houdini.md) · [Chapter 1: Modeling and initial motion](../modeling-and-initial-motion/README.md)

## 1. Earlier exploration: small-object animation and furniture

After the desk-motion experiments, I explored chairs, small-object animation, modeling, and materials. Although my account briefly says “UI,” the subject here is UV/material preparation, before UI interaction development.

I originally intended to animate book pages manually in Blender, then chose AI-assisted animation code and considered the result acceptable. This batch contains no page-turn images, code, or test logs; implementation and acceptance scope remain to be documented.

### 210940: the furniture prototype

The October 30 image records an important source for later systems: desks/chairs could fly apart and also be used separately. I modeled the prototype mainly by hand. I had not yet established a dependable AI modeling workflow, and generated geometry often had unsuitable fragmentation or topology.

[![UV01 | 210940: hand-modeled furniture prototype and flying scene, an important origin of later systems.](../../../../../records/houdini/uv-and-material-workflow/images/01-preview.webp)](../../../../../records/houdini/uv-and-material-workflow/images/01-original.png)

**UV01｜210940: hand-modeled furniture prototype and flying scene, an important origin of later systems.**

### 160722 and 193146: refinement and room integration

The November 2 images record further furniture development and integration with the room/building structure. They document modeling and motion exploration, not validated UVs, complete animation, or UE performance.

[![UV02 | 160722: refined furniture and node organization.](../../../../../records/houdini/uv-and-material-workflow/images/02-preview.webp)](../../../../../records/houdini/uv-and-material-workflow/images/02-original.png)

**UV02｜160722: refined furniture and node organization.**
[![UV03 | 193146: early room-structure and furniture integration.](../../../../../records/houdini/uv-and-material-workflow/images/03-preview.webp)](../../../../../records/houdini/uv-and-material-workflow/images/03-original.png)

**UV03｜193146: early room-structure and furniture integration.**

### Maintenance costs of packing, subnetworks, and transforms

I used many packing and Transform operations, initially imagining their organization like Photoshop groups. Editing an internal component often removed the surrounding visual context, while accumulated transformations complicated changes. I wanted less unnecessary encapsulation and code assistance for repetitive operations.

**Pack packages geometry, Subnet organizes networks, and Transform changes transforms.** Missing surrounding context may also depend on display flags, context, or other-object visibility; it cannot be attributed to Pack alone. Python does not automatically solve hierarchy or identity problems. Reduce overlapping nesting/adjustments while retaining useful instancing and packing.

## 2. 210415: color classification is not valid UV islands

On November 4, I distinguished parts or material categories with colors and believed preparation was progressing well. In retrospect, seams, unwrapping, and island organization had not been adequately planned during modeling.

[![UV04 | 210415: color categories in UE; color does not validate unwrapping.](../../../../../records/houdini/uv-and-material-workflow/images/04-preview.webp)](../../../../../records/houdini/uv-and-material-workflow/images/04-original.png)

**UV04｜210415: color categories in UE; color does not validate unwrapping.**

**Color, classification IDs, material assignments, and UV coordinates are different data.** Colors help inspection and IDs help stable classification; neither replaces unwrapping. The colored scene does not establish valid islands or a particular UV algorithm.

## 3. 225637 and 104548: material work preceded discovery of the UV problem

The November 5 Painter furniture preview looked usable enough to continue; I did not yet fully recognize the layout problem.

[![UV05 | 225637: furniture material preview in Painter, not UV acceptance.](../../../../../records/houdini/uv-and-material-workflow/images/05-preview.webp)](../../../../../records/houdini/uv-and-material-workflow/images/05-original.png)

**UV05｜225637: furniture material preview in Painter, not UV acceptance.**

I then followed tutorial material to build a broad Master Material. I called it an “SSR universal material,” but the screenshot does not establish what SSR meant here, so it is not identified as a screen-space-reflection implementation.

[![UV06 | 104548: universal Master Material graph and preview.](../../../../../records/houdini/uv-and-material-workflow/images/06-preview.webp)](../../../../../records/houdini/uv-and-material-workflow/images/06-original.png)

**UV06｜104548: universal Master Material graph and preview.**

In my implementation, dependencies and parameters accumulated, migration between directories/projects and individual adjustments became awkward, and visual realism did not improve accordingly. A master material and its instances are distinct from mesh material slots; a complex graph is not proof of quality.

I increasingly preferred **creating the main textures and appearance in Substance Painter while retaining the necessary UE material implementation**, instead of first building a universal shader. UE still needs correct texture connections, sampling, parameters, and required dynamic effects. This is my workflow choice, not proof that UE shaders are generally inefficient or folder moves inherently costly. The specific migration failure was not reproduced here.

## 4. 081224: fragmented islands became apparent in Painter

The November 8 morning image shows dense, fragmented islands and furniture texturing tests. In my account, this exposed a preparation failure: geometry could look usable while its UV structure obstructed material production.

[![UV07 | 081224: dense fragmented islands and texturing tests in Painter.](../../../../../records/houdini/uv-and-material-workflow/images/07-preview.webp)](../../../../../records/houdini/uv-and-material-workflow/images/07-original.png)

**UV07｜081224: dense fragmented islands and texturing tests in Painter.**

I spent considerable time painting small areas manually, entering a cycle of texture patching, further UV problems, and more patching. I report over two weeks of rework across this stage and subsequent mistaken approaches, with substantial stress. That duration is my account, not inferred from two images; repeated mentions of “two weeks” are not added together.

**Painting does not replace correcting the source UV structure.** Many small islands are not automatically invalid, but scale, seams, density, distortion, and correspondence must suit the goal. Validate UVs before detailed painting. I still lacked a mature, reusable general unwrapping workflow.

## 5. Moving toward code-assisted, inspectable operations

After hearing in a community group about code-assisted production, I began asking AI to inspect project data and generate or adjust operations. The spoken tool name was “Quixel”; its identity is unresolved. This does not establish that Quixel repaired UVs, and another product name is not substituted.

This changed my collaboration method: define inputs, nodes, attributes, and checks rather than ask only for an appearance. Later scoped improvements do exist, but the November 8 image remains an early attempt; later success does not retroactively validate it.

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

## 7. November 8 midday: repeated unwraps, broken-looking results, and import failures

I continued experimenting with AI and searching tutorials. I learned to assess their intended use: static procedural modeling, visual effects, and real-time game assets have different topology, animation, and performance requirements. A tutorial failing to solve my task does not necessarily make it wrong in its original context.

### 124510, 124821, 125941: unwrapped views but problematic output

124510 records another unwrap/export attempt; 124821 still shows a rest-reference unwrap/layout/copy arrangement. In 125941, Painter shows separated, missing, or broken-looking components. I also recall lost UVs and files Painter would not import. This made me reluctant to alter the frame-one setting AI had confidently recommended.

[![UVB01 | 124510: another UV unwrap/export setup.](../../../../../records/houdini/uv-and-material-workflow/images/nov08-09/01-preview.webp)](../../../../../records/houdini/uv-and-material-workflow/images/nov08-09/01-original.png)

**UVB01｜124510: another UV unwrap/export setup.**
[![UVB02 | 124821: rest UV copy followed by PolyReduce; warning details are not shown.](../../../../../records/houdini/uv-and-material-workflow/images/nov08-09/02-preview.webp)](../../../../../records/houdini/uv-and-material-workflow/images/nov08-09/02-original.png)

**UVB02｜124821: rest UV copy followed by PolyReduce; warning details are not shown.**
[![UVB03 | 125941: separated, missing, or broken-looking parts in Painter.](../../../../../records/houdini/uv-and-material-workflow/images/nov08-09/03-preview.webp)](../../../../../records/houdini/uv-and-material-workflow/images/nov08-09/03-original.png)

**UVB03｜125941: separated, missing, or broken-looking parts in Painter.**

**Disconnected geometry, normal/display problems, absent UV attributes, and import failure** are distinct symptoms. These images do not establish one shared cause or prove that unwrapping itself necessarily destroyed the geometry.

124821 shows a live route through `divide1 → attribcopy1 → polyreduce1 → rop_alembic1`, and a reference branch from Divide through `timeshift1 → uvunwrap1 → uvlayout1`. PolyReduce displays approximately 44.50% retained; Merge and export nodes have warning markers. Their full parameters and warning messages are not shown. The following are investigation paths, not findings:

| Symptom | What to inspect |
| --- | --- |
| Missing/broken-looking parts | Groups, deletions, actual export objects, geometry operations/reduction removing small components, normals, transforms, and animation |
| Missing UVs | Presence and attribute class of `uv`, copy/cleanup operations, export inclusion and importer interpretation |
| Painter rejecting a file | Exact error, format, valid geometry, completed export and readable file; missing UVs are not the only possible cause |
| Animated texture problems | Live geometry input, rest/live corner correspondence, reduction changing topology per frame, and whether only intended attributes are copied |

A version-matched HIP, actual exported file, and logs are required for a cause determination. No old installer is resumed here.

## 8. 191548, 192735, 120908: static improvement was not animation acceptance

191548 on the evening of November 8 shows a more organized UV layout. I recall repeated import checks eventually giving a more even wood-texture appearance in a static state. 120908 on November 9 records furniture/material preview in UE.

[![UVB04 | 191548: more organized static UV layout, not animation acceptance.](../../../../../records/houdini/uv-and-material-workflow/images/nov08-09/04-preview.webp)](../../../../../records/houdini/uv-and-material-workflow/images/nov08-09/04-original.png)

**UVB04｜191548: more organized static UV layout, not animation acceptance.**
[![UVB06 | 120908: November 9 UE furniture/wood-material preview; other frames not established.](../../../../../records/houdini/uv-and-material-workflow/images/nov08-09/06-preview.webp)](../../../../../records/houdini/uv-and-material-workflow/images/nov08-09/06-original.png)

**UVB06｜120908: November 9 UE furniture/wood-material preview; other frames not established.**

Wood grain orientation remained inconsistent: horizontal on some components and vertical on others, complicating further work. **Texture density, island orientation, seams, and animated attachment require separate checks.** Even-looking grain does not establish correct direction or correct later frames.

The 2D view in 192735 also shows prominent triangular/diagonal patch patterns:

[![UVB05 | 192735: triangular/diagonal patterns in the 2D view; cause unconfirmed.](../../../../../records/houdini/uv-and-material-workflow/images/nov08-09/05-preview.webp)](../../../../../records/houdini/uv-and-material-workflow/images/nov08-09/05-original.png)

**UVB05｜192735: triangular/diagonal patterns in the 2D view; cause unconfirmed.**

This corresponds to the visual problem I reported, but does not independently distinguish triangulation, UV distortion, material direction, or normals. Triangles are not universally invalid, and the image does not establish a specific newly added node.

At this November 9 stage, I considered frame one/static appearance usable, while **other animation frames still showed texture problems**. This is not full-frame, all-asset, or complete-export acceptance. I had treated AI's confident frame-one instruction as an untouchable rule and confused one-frame improvement with pipeline success. That communication lesson matters, while the distinction remains: a Time Shift reference can be correct, and the precise correspondence/output error is unresolved here.

The previously reported two-plus weeks and these attempts describe the same continuing frustration, not additional periods to add together. Later UV revisions also concern changed models, quantities, topology, grain density, and orientation; they cannot all be blamed on one Time Shift. Further material will preserve each version's scope.

## 9. November 9: trying and rejecting a directly generated air-conditioner mesh

Furniture work had taken over a month, with repeated UV rework. I questioned whether repeating that effort for an air conditioner and every later asset was sustainable, and tried an online image/AI-to-3D generation route.

[![UVB07 | 121917: generated air-conditioner sample inspected in UE.](../../../../../records/houdini/uv-and-material-workflow/images/nov08-09/07-preview.webp)](../../../../../records/houdini/uv-and-material-workflow/images/nov08-09/07-original.png)

**UVB07｜121917: generated air-conditioner sample inspected in UE.**
[![UVB08 | 122051: generation page showing Trellis 3D and displayed statistics.](../../../../../records/houdini/uv-and-material-workflow/images/nov08-09/08-preview.webp)](../../../../../records/houdini/uv-and-material-workflow/images/nov08-09/08-original.png)

**UVB08｜122051: generation page showing Trellis 3D and displayed statistics.**
[![UVB09 | 122651: triangular wireframe inspection of the air-conditioner sample.](../../../../../records/houdini/uv-and-material-workflow/images/nov08-09/09-preview.webp)](../../../../../records/houdini/uv-and-material-workflow/images/nov08-09/09-original.png)

**UVB09｜122651: triangular wireframe inspection of the air-conditioner sample.**

The images show a UE sample, the generation page, and wireframe inspection. The page reads **Model: Trellis 3D**, with 13,639 vertices and 22,040 triangles. These are displayed figures, not an independent mesh audit. The screenshot does not establish the hosting service domain, free-tier limits, or model version. The UE wireframe shows irregular triangulation, not proof that every triangle is disconnected. Its appearance did not meet my hard-surface target.

I found this sample impractical to edit by component, unwrap, and texture within my available time, tools, and skills, and did not adopt it. That practical judgment does not prove the mesh is technically impossible to repair.

I compared this with an unsatisfactory RealityCapture experience roughly two years earlier. Photogrammetry and generative modeling are different methods; those personal samples do not establish that every free product behaves identically. The deciding issue was **lack of convenient structural control, with further credit consumption offering no guarantee of a maintainable asset**.

## 10. Changing direction: code-controlled generation instead of a one-off mesh

I chose to investigate Codex/AI-assisted procedural-model development rather than make direct finished-mesh generation my main workflow. For an air conditioner, I wanted explicit controls for dimensions, component structure, and bevels, while retaining inspectable topology, UVs, and material relationships.

This was a change of production goals and research direction, **not a completed parametric air-conditioner generator at that date**. Code alone guarantees no correctness: parameters, component responsibilities, stable identity, UV planning, and validation still need to be designed. Subsequent research will be documented separately.

## 11. Later records and a reusable check order

The later [rest-reference UV-to-animation record](../../../Houdini.md#room-uv-animation-20261125) preserves scoped success for a particular version. It does not validate every Time Shift/Attribute Copy arrangement, nor resolve the later unfinished/stopped [Boolean furniture repair](../2026-12-10-desk-boolean-uv/README.md) or [120 imported-prop UV work](../2026-12-10-new-props-uv/README.md). This chapter documents the early process without restarting those tasks.

| Stage | Question |
| --- | --- |
| Modeling/classification | Are deformation structure, part identity, and material categories clear? |
| Static UVs | Do seams, distortion, density, orientation, and padding suit the target? Is overlap intentional? |
| Material sample | Were checker patterns and simple materials checked before detailed painting? |
| Animation | Is output geometry live, and is reference correspondence still valid? |
| Export/use | Was the same version independently checked in export, Painter, and UE? |

Preserving failed approaches helps prevent confusing visible geometry, colored categories, or organized UV views with a valid material/animation pipeline. The rework identifies missing validation; self-criticism need not replace analysis. Further material will extend this topic.
