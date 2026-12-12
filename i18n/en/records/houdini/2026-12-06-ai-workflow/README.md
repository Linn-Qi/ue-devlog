<!-- language-switch:start -->
<p align="right">
  <a href="../../../../../records/houdini/2026-12-06-ai-workflow/README.md"><kbd>中文</kbd></a> ·
  <a href="README.md"><kbd>English ✓</kbd></a> ·
  <a href="../../../../de/records/houdini/2026-12-06-ai-workflow/README.md"><kbd>Deutsch</kbd></a>
</p>
<!-- language-switch:end -->

<a id="2026-12-06ai-辅助资产工作流的五层研发"></a>

# 2026-12-06: Five Layers of R&D for an AI-Assisted Asset Workflow

> An AI workflow is not something you can build all at once.

—The developer's own words during this review.

The user emphasized that the current results came from long-term exploration, repeated failures, continual correction of the AI, and gradually organizing experience into reusable engineering rules. This process should be preserved as part of the project's R&D history, rather than omitted from the results summary so that only the final successful generation remains visible.

This record organizes the user's account of the development process and adds verification evidence from the current pavilion example. It preserves methods and facts, without including project files, complete installation scripts, disk paths, or file identity data.

<a id="1-研发者的贡献与训练-ai的含义"></a>

## 1. The Developer's Contribution and the Meaning of “Training AI”

The user described this experience as long-term “training” of the AI. Here, training means repeated feedback, error correction, establishment of standards, and accumulation of records during project collaboration; this record does not claim that the underlying model weights were fine-tuned.

The developer has continually taken responsibility for the following work:

- Exploring and comparing approaches, and identifying where direct model generation and assisted modeling are applicable in this project.
- Using actual models, texturing results, and engine images to discover problems, and pointing out broken faces, fragmented faces, disordered UVs, material assignments, and insufficient parameter control.
- Continuing after multiple attempts, and raising the requirement from “looks like it” to “usable geometry, mappable UVs, editable parameters, and reusable results.”
- Requiring the AI to read historical records and preserve failure causes, actual wiring, correct results, and completed assets to reduce repeated mistakes.
- Driving the transition from one-off code to Houdini nodes and parameter interfaces, so that artistic intent can be adjusted directly through controls.
- Continuing to handle materials, lighting, scene integration, and debugging in UE, using the final in-game image to test the production method.

The AI participated in algorithm implementation, script writing, error analysis, documentation, and result checking; the developer continually drove the choice of approach, quality requirements, feedback from actual use, and artistic judgment. These contributions should be explicitly presented in the portfolio and subsequent technical handover.

<a id="2-五层演进"></a>

## 2. Five Layers of Evolution

| Layer | Approach attempted | Problems encountered in this project | Understanding and results developed |
| --- | --- | --- | --- |
| First layer | Using online AI tools to generate 3D models directly | The user's attempted results contained fragmented faces and did not meet the asset requirements at the time; the approach was not successfully established | Generating the shape still needs to be followed by checks of topology, UVs, and engine usability |
| Second layer | Having AI assist modeling and repeatedly correct geometry | Broken and fragmented faces appeared repeatedly, and the user considered giving up; after further face adjustments, UVs were still disordered | Geometry quality and UVs are separate engineering layers that need to be solved independently; fixing the shape does not automatically produce usable texture coordinates |
| Third layer | Requiring the AI to keep reading logs and handover records before generating specified assets | Successful methods began to be reusable, but changes still depended mainly on code and were not flexible to use | Establishing a collaborative method with context and failure evidence, gradually reducing repeated trial and error |
| Fourth layer | Having AI generate Houdini nodes and parameter panels | Structural rules in scripts needed to become directly usable controls, while keeping the model and UVs usable after parameter changes | The user can control post count, dimensions, post layering, beams, supports, and entrances; the pavilion example has run natively in Houdini and passed one actual bend UV check |
| Fifth layer | Quickly using generated assets in UE game scenes | Engine-side import, materials, scale, lighting, and runtime results still require practice and debugging | Using real game scenes to verify the asset production process and continually complete the steps from generation to implementation |

The conclusions for the first and second layers describe actual attempts in this project; they do not mean that all AI modeling tools are unsuitable for production. Triangulation itself does not imply a bad model either; valid rendering triangles, broken topology, uncontrolled face fragmentation, and disconnected UV islands must be distinguished.

<a id="3-为什么这属于技术研发"></a>

## 3. Why This Is Technical R&D

This process includes exploration of approaches, analysis of failure causes, adjustment of algorithms and structural rules, engineering interface design, establishment of verification methods, and reuse of asset examples.

The problems gradually addressed span several layers:

1. **Geometry construction:** moving from difficult-to-use fragmented faces toward structural components that can be named, grouped, and inspected.
2. **UVs and materials:** distinguishing missing UVs, collapsed coordinates, texture density, atlas layout, and different objects sharing a material slot.
3. **Controllability:** turning repeated code edits into node parameters.
4. **Reproducibility of collaboration:** making logs, error evidence, actual wiring, and acceptance scope inputs for the next round of work.
5. **Production use:** extending the success criteria to actual use in Painter／UE, rather than merely a script running without errors.

An appropriate description of the result for this project is:

**Through long-term trial and error, an AI-assisted Houdini workflow for producing parametric assets was developed and verified. It can generate reusable assets with adjustable structures, UVs built alongside the geometry, and results that can be checked in the native application. Game-engine implementation continues to be verified asset by asset.**

The core method and the current asset example are working; subsequent UE work continues to improve their production maturity. A research result and further iteration can both be valid at the same time.

<a id="4-第四层的当前证据无顶棚凉亭"></a>

## 4. Current Evidence for the Fourth Layer: An Open-Roof Pavilion

For this task, the user requested an outdoor pavilion frame, initially without a roof, with controls for dimensions, post count, layered post bases and capitals, bevels, beams, supports, rails, latticework, and periodic entrances. UVs were also required to remain usable through generation and bending.

<a id="结构"></a>

### Structure

- PAVILION_GENERATOR: an independent parametric subnet exposing controls for dimensions, post grid, decoration, supports, side rails, entrances, UVs, bending, and placement in one place.
- Post bases, capitals, collars, and raised trim use actual geometric layers; main beams, top crossbeams, diagonal braces／straight supporting beams, side rails, and latticework can be controlled separately.
- Periodic entrances are controlled by “every how many bays” and the starting bay, with door frames and overhead lintels; the current version has no door leaves or roof.
- Components have stable names, categories, and UV island numbers, using three separate material semantics: Wood, Trim, and Base.
- OUT_PAVILION is the formal model output; PAVILION_UV_CHECKER is the checker preview. They were created independently and were not automatically merged into the original classroom or corridor main output.

<a id="uv-与弯折"></a>

### UVs and Bending

Geometry and UVs are built in the same generation process; uv／uv_rest are then marked as texturecoord before the separate Bend, placement Transform, and Normal stages.

- Tiling mode assigns texture coordinates according to each component's local directions and dimensions, making it suitable for repeated changes in dimensions and counts.
- Separate atlas mode arranges contiguous rectangular regions within 0–1 separately by material, retaining padding.
- In atlas mode, changes to dimensions or counts may cause repacking. It cannot promise that already hand-painted textures will still correspond pixel for pixel; the structure should be finalized before texturing, or a texture migration should be planned.
- Bending changes only spatial positions and related directional data, while UVs remain bound to the original face corners. Unchanged UVs do not replace geometric checks for component intersections at large bend angles.

<a id="已有证据"></a>

### Available Evidence

The user's native Houdini screenshot shows the model, parameter panel, and completion log together:

| Check | Evidence from this task |
| --- | --- |
| Default post count | 8 |
| Default component count | 337 |
| Default quad count | 59,674 |
| Parameter interface | The screenshot shows dimensions, post grid, and other categorized parameter panels |
| Bend check | The completion log records an actual 12° bend, unchanged UV values, and subsequent restoration to 0° |
| Original project wiring | The completion log states that the output was independent and the classroom／corridor main output was not rewired |

Offline checks additionally covered seven groups of parameter settings, checking that independent components were closed, face orientations, quad structure, non-degenerate UVs, atlas bounds, and no overlap between island rectangles; the HOM adapter used a mock interface to check attribute writes. Offline checks and the native Houdini completion screenshot are different levels of evidence and should be reported separately.

What is currently confirmed is native execution of the default shape, creation of the parameter interface, and one 12° bend UV verification. Not all parameter combinations have been individually accepted in the native application, and there is no Painter, UE, collision, LOD, or performance acceptance for this pavilion. The log shows that the script did not save automatically; the saved state on disk needs separate confirmation.

<a id="5-将已有记录作为下一次生成的输入"></a>

## 5. Using Existing Records as Input for the Next Generation

Related records:

- [Wallpaper spacing and bookcase quad, UV, and material fixes](../2026-12-05-paper-bookcase/README.md): protect already textured assets, distinguish empty output from non-quad faces, and verify against actual output.
- [Corridor wall／floor／ceiling UV debugging](../2026-12-06-corridor-uv/README.md): the current floor goes directly from merge6 into merge4; do not infer wiring from the old M_Floor name. Distinguish the presence of a UV attribute from valid coordinates.

Collaborative rules that can continue to be reused:

- Read relevant records, current connections, and accepted results first, then define the scope of changes.
- Check geometry, UVs, materials, parameters, deformation, and engine use separately, avoiding rebuilding every layer to solve one problem.
- Once a script can run, continue turning frequent adjustments into node parameters so users can control the structure directly.
- Write failures, repair methods, and verification results back into the log, preserving the user's R&D contribution through long-term trial and error.
- Accurately distinguish code delivery, passing offline checks, successful native execution, user visual confirmation, saving, and engine acceptance.

<a id="6-第五层的下一步以-ue-场景验证"></a>

## 6. The Fifth Layer's Next Step: Verification in a UE Scene

The fifth layer proposed by the developer is how to use AI-generated assets quickly in game scenes, and continue practicing and debugging in UE.

For the new pavilion, verify the export source, scale and coordinates, material slots and textures, normals／tangents, collision, lighting and shadows, LOD／Nanite, and performance as needed; then observe how it behaves in actual shots and game interactions. These are items for the next phase, not a claim that they have already been completed.

The key to completing this phase is establishing repeatable engine import and acceptance steps, and continuing to record the problems actually encountered. This lets each new asset reuse the methods accumulated through the preceding one.

<a id="7-2026-12-12-补记从现有生成器到可分享-hda"></a>

## 7. Addendum on 2026-12-12: From the Existing Generator to a Shareable HDA

The user has set the concrete goal of allowing community members to adjust length, width, and height in UE, then Cook and Bake. The existing generator has been recovered, and packaging source scripts and offline checks have been completed; see the [HDA packaging record and source](../2026-12-11-pavilion-hda/README.md). There is still no feedback confirming a real HDA export, native testing of a fresh instance, or successful UE Bake, so this release preparation cannot be included in the historical native modeling success described above.

The historical default of 337 components／59,674 quads is recorded separately from the 387 components／69,190 quads of another parameter snapshot used in this task. The native default and 12° bend evidence on this page remain preserved and are not upgraded to HDA／UE acceptance.
