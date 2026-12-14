<!-- language-switch:start -->
<p align="right">
  <a href="README.md"><kbd>English ✓</kbd></a> ·
  <a href="../../../../de/records/houdini/uv-and-material-workflow/README.md"><kbd>Deutsch</kbd></a> ·
  <a href="../../../../../records/houdini/uv-and-material-workflow/README.md"><kbd>中文</kbd></a>
</p>
<!-- language-switch:end -->

# UV pipeline for animated assets: reference mapping and topology correspondence

This work addressed a Houdini–Substance Painter–UE production problem: retaining painted textures as procedural furniture and a room deform. The challenge moved from unwrap quality to correspondence between animated geometry and reference UVs.

[← Project overview](../../../projects/ein-leben-mehr/README.md) · [Houdini](../../../Houdini.md)

[Diagnosis](#pro-1) · [Pipeline: reference UVs and live geometry](#pro-2) · [Validation and iteration](#pro-3) · [Production impact](#pro-4) · [Workflow result](#pro-5)

<a id="pro-1"></a>


## UV layout stage comparison

| Early fragmented islands | Improved static layout |
| --- | --- |
| [![Early fragmented islands](../../../../../records/houdini/uv-and-material-workflow/images/07-preview.webp)](../../../../../records/houdini/uv-and-material-workflow/images/07-original.png) | [![Improved static layout](../../../../../records/houdini/uv-and-material-workflow/images/nov08-09/04-preview.webp)](../../../../../records/houdini/uv-and-material-workflow/images/nov08-09/04-original.png) |

This comparison shows improvement in the static UV layout. Texture continuity during animation additionally depends on face-corner correspondence between live geometry and the reference and requires separate validation.


## Diagnosis

| Stage | Symptom | Checks |
| --- | --- | --- |
| Painter import | Fragmented islands and insufficient paintable area | Seams, island area, texel density and material assignment |
| Wood surfaces | Inconsistent grain direction | Island orientation relative to components |
| Animation | Static textures work, moving textures misalign | Live input, attribute ownership and topology correspondence |
| Added holes/nuts | Existing textures cannot be retained reliably | Topology changes, UV transfer and reprojection |

Colour-coded wood, metal and component categories helped material selection but did not solve seams or layout. The cost of painting around fragmented islands exposed the upstream problem.

[![Diagnosis](../../../../../records/houdini/uv-and-material-workflow/images/07-preview.webp)](../../../../../records/houdini/uv-and-material-workflow/images/07-original.png)

<a id="pro-2"></a>

## Pipeline: reference UVs and live geometry

The early network used Time Shift, UV Unwrap, UV Layout and Attribute Copy to combine reference UVs with live geometry. Time Shift samples a fixed time; its presence alone is not the animation fault.

The important constraints are:

1. Keep live geometry as the final output.
2. Define the ownership and copy scope of `uv` without overwriting motion attributes.
3. Maintain reliable point, primitive and local-corner correspondence.
4. Recheck that correspondence after reduction, Booleans or regenerated topology.

Stable topology can retain unchanged UV values while the surface moves. Per-frame unwrapping is not required for attachment and can introduce layout changes and evaluation costs.

[![Pipeline: reference UVs and live geometry](../../../../../records/houdini/uv-and-material-workflow/images/08-preview.webp)](../../../../../records/houdini/uv-and-material-workflow/images/08-original.png)

<a id="pro-3"></a>

## Validation and iteration

Numbered checkers revealed distortion, orientation and density across static and moving states. Walls needed continuous paintable regions; furniture also needed consistent relative scale and wood-grain direction.

A `0–1` atlas, texture repetition and texel density solve different problems. Establishing their purpose before painting made island-area and padding decisions more useful than repeatedly repainting source errors.

[![Validation and iteration](../../../../../records/project/2026-12-14-art-and-code-props/images/04-preview.webp)](../../../../../records/project/2026-12-14-art-and-code-props/images/04-original.png)

<a id="pro-4"></a>

## Production impact

The debugging changed my sequence: resolve structure and UVs before detailed texturing, and include animation and export checks early.

A later furniture revision adding nuts/holes failed to retain the old painted mapping reliably and was stopped. Topology edits therefore need an explicit UV/texture-transfer plan. Static improvement, animated correspondence and compatibility after topology changes are separate tasks.

<a id="pro-5"></a>

## Workflow result

The reusable diagnostic order became **input and attributes → topology correspondence → layout and texture appearance**. Detailed node states, revisions and later repairs remain in the full technical notes.

---

<a id="read-1"></a>
<a id="read-2"></a>
<a id="read-3"></a>
<a id="read-4"></a>
<a id="layout-section-1"></a>
<a id="layout-section-2"></a>
<a id="layout-section-3"></a>
<a id="layout-section-4"></a>
<a id="layout-section-5"></a>
<a id="layout-section-6"></a>
<a id="nov08-09-continuation"></a>
<a id="layout-section-7"></a>
<a id="layout-section-8"></a>
<a id="layout-section-9"></a>
<a id="layout-section-10"></a>
<a id="wall-uv-and-window-integration"></a>
<a id="layout-section-11"></a>
<a id="layout-section-12"></a>
<a id="layout-section-13"></a>
<a id="checker-tests-nov19-20"></a>
<a id="layout-section-14"></a>
<a id="layout-section-15"></a>

[Full node records and process images](SOURCE_NOTES.md)
