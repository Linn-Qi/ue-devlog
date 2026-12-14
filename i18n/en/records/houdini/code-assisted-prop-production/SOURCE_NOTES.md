<!-- language-switch:start -->
<p align="right">
  <a href="README.md"><kbd>English ✓</kbd></a> ·
  <a href="../../../../de/records/houdini/code-assisted-prop-production/README.md"><kbd>Deutsch</kbd></a> ·
  <a href="../../../../../records/houdini/code-assisted-prop-production/README.md"><kbd>中文</kbd></a>
</p>
<!-- language-switch:end -->

# Code-Assisted Small-Prop Production: From One-Off Meshes to Adjustable Methods

<!-- layout:v1:start -->
[Process overview](../../project/classroom-process-guide/README.md) · [← UV and material troubleshooting](../uv-and-material-workflow/README.md)
<!-- layout:v1:end -->



Recorded: 2026-12-14; this batch mainly shows November 21–22. Experiments and feedback are not upgraded to the acceptance scope of later versions.

[Back to Houdini](../../../Houdini.md) · [Existing five-stage research account](../2026-12-06-ai-workflow/README.md) · [Parallel collage/art development](../../environment/composition-and-value-development/README.md#collage-and-ai-direction)



<!-- layout:v1:start -->
**On this page**

- [1. Why code assistance](#layout-section-1)
- [2. Bookcase and book motion: usable experiments still need maintenance](#layout-section-2)
- [3. 005733: rejecting the tree result](#layout-section-3)
- [4. Boards and small components: rules handle repetition](#layout-section-4)
- [5. Two remaining problems](#layout-section-5)
- [6. A reusable Python Shell collaboration sequence](#layout-section-6)
<!-- layout:v1:end -->



<!-- layout:v1:start -->
<a id="layout-section-1"></a>
<!-- layout:v1:end -->

## 1. Why code assistance

A generated shape could be difficult to edit structurally; improved geometry still did not guarantee usable UVs, textures, or engine integration. My criteria became **understandable structure, adjustable parameters, inspectable UVs, and reusable results**.

The existing five-stage account describes direct generation, assisted geometry repair, record-informed generation, node/parameter control, and engine validation. These are project-development stages, not universal tool rankings or proof that every asset here passed them all.

I selected methods, defined goals, and evaluated appearance/usability. AI/Codex assisted with Python and generation operations. I still needed to understand, inspect, and revise the structure; running code was not asset acceptance.



<!-- layout:v1:start -->
<a id="layout-section-2"></a>
<!-- layout:v1:end -->

## 2. Bookcase and book motion: usable experiments still need maintenance

I attempted a bookcase based on visual reference and code-driven book motion. I found the animation experiment acceptable, but understanding code and repeatedly requesting changes had a cost; it was not automatically easier than direct manipulation through clear node parameters.

[![ART4-07 | 165744: bookcase prototype/Python interface, not complete-animation acceptance.](../../../../../records/project/2026-12-14-art-and-code-props/images/07-preview.webp)](../../../../../records/project/2026-12-14-art-and-code-props/images/07-original.png)

**ART4-07｜165744: bookcase prototype/Python interface, not complete-animation acceptance.**

My account references an AI bookcase image at 003839 and an animation attempt at 004502. Those separately timestamped files are absent from this archive. The verifiable 165744 bookcase/Python interface image documents an experiment, not the whole animation range or code correctness. The later [bookcase UV/material revision](../2026-12-05-paper-bookcase/README.md) has its own scope.



<!-- layout:v1:start -->
<a id="layout-section-3"></a>
<!-- layout:v1:end -->

## 3. 005733: rejecting the tree result

[![ART4-06 | 005733: code-generated tree experiment; I rejected this version.](../../../../../records/project/2026-12-14-art-and-code-props/images/06-preview.webp)](../../../../../records/project/2026-12-14-art-and-code-props/images/06-original.png)

**ART4-06｜005733: code-generated tree experiment; I rejected this version.**

Code produced branches and leaves, but I rejected this version's shape and appearance. Script execution did not overcome an artistic failure. This does not invalidate other vegetation approaches; the [later city/tree-card work](../../../Houdini.md#city-forest-20261129) retains its own evidence.



<!-- layout:v1:start -->
<a id="layout-section-4"></a>
<!-- layout:v1:end -->

## 4. Boards and small components: rules handle repetition

Further experiments included blackboards/trays, wall displays, paper, and small components. The images show Python branches, controls, and combinations of sheets and fasteners/tape. Rules reduced repetitive production, while proportions, density, colors, and adoption remained my decisions.

[![ART4-08 | 173653: display board, paper, and generation-code experiment.](../../../../../records/project/2026-12-14-art-and-code-props/images/08-preview.webp)](../../../../../records/project/2026-12-14-art-and-code-props/images/08-original.png)

**ART4-08｜173653: display board, paper, and generation-code experiment.**


<!-- layout:v1:start -->
<details>
<summary>More process images · 2 images · expand</summary>
<!-- layout:v1:end -->

[![ART4-09 | 174020: display-board components, parameters, and node organization.](../../../../../records/project/2026-12-14-art-and-code-props/images/09-preview.webp)](../../../../../records/project/2026-12-14-art-and-code-props/images/09-original.png)

**ART4-09｜174020: display-board components, parameters, and node organization.**
[![ART4-10 | 235647: blackboard prototype and geometry information.](../../../../../records/project/2026-12-14-art-and-code-props/images/10-preview.webp)](../../../../../records/project/2026-12-14-art-and-code-props/images/10-original.png)

**ART4-10｜235647: blackboard prototype and geometry information.**

<!-- layout:v1:start -->
</details>
<!-- layout:v1:end -->



I also described curtain production through Python Shell and parameters. A chat screenshot shows controls, but the archive contains no curtain original. The exploration is recorded pending its own material and tests; success on another prop does not certify it.



<!-- layout:v1:start -->
<a id="layout-section-5"></a>
<!-- layout:v1:end -->

## 5. Two remaining problems

### Usable geometry can still be too heavy

I recall a pavilion output of several hundred MB, remaining over 100 MB after reduction/compression. No original was measured here; its data type—HIP, mesh, cache, or package—is unconfirmed. It must not be conflated with other pavilion versions.

File size, triangles, materials/textures, and actual runtime performance are separate measures. Games have no universal “a few hundred KB” limit, but generation needs a use-specific budget. Excess subdivision, repeated geometry, and animation sampling can increase cost. My practical choice was to prioritize small props or specific shot needs, not to claim procedural modeling only supports small objects.

[Existing pavilion evidence](../2026-12-06-ai-workflow/README.md) confirms its particular native result and one bend check. [Later HDA packaging](../2026-12-11-pavilion-hda/README.md) retains its unaccepted UE/Bake scope.

### Overlapping surfaces need a precise diagnosis

I reported engine artifacts on overlapping wall-display surfaces and understood them as generated faces being joined. Screenshots do not prove that AI inevitably welds overlapping geometry. Coplanar depth fighting, duplicate faces, incorrect Fuse/welding, Boolean operations, normals, and actual cracks are different possibilities.

Inspect source nodes, separation distances, duplicate topology, normals, and pre/post-export results. Do not globally Merge/Fuse or rebuild merely because a surface looks broken. This round records the issue without reproducing or repairing the original project.



<!-- layout:v1:start -->
<a id="layout-section-6"></a>
<!-- layout:v1:end -->

## 6. A reusable Python Shell collaboration sequence

1. Define dimensions, use, camera distance, quality requirements, budget, and references.
2. Read existing records and protected assets; limit the change scope.
3. Divide the object into components with names, dimensions, material categories, and stable identity.
4. Plan UVs, normals, overlap separation, and controls during generation.
5. Inspect a small sample and representative parameters before scaling complexity.
6. Expose frequent edits as node parameters and save a reusable version.
7. Validate Houdini, texturing, export, and UE separately; record failures and actual results.

This is a working method, not a universal one-click generator. Background use, close-ups, and “top-tier quality” each require shot, material, topology, and performance evidence. Further acceptance remains asset-specific.
