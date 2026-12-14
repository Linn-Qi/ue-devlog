<!-- language-switch:start -->
<p align="right">
  <a href="README.md"><kbd>English ✓</kbd></a> ·
  <a href="../../../../de/records/houdini/uv-and-material-workflow/README.md"><kbd>Deutsch</kbd></a> ·
  <a href="../../../../../records/houdini/uv-and-material-workflow/README.md"><kbd>中文</kbd></a>
</p>
<!-- language-switch:end -->

# UVs and animation: rebuilding the workflow after repeated rework

Once the furniture moved, UVs became the production bottleneck. Models looked fine in the viewport but arrived in Painter with fragmented islands. After the static textures improved, animation exposed another problem. I had to rethink the order of modeling, UVs and painting.

[← Portfolio](../../../README.md) · [Process overview](../../project/classroom-process-guide/README.md)

[Material categories were ready; the UVs were not](#read-1) · [Static textures worked; movement exposed misalignment](#read-2) · [Check with a grid before detailed painting](#read-3) · [Topology edits must account for existing painted textures](#read-4)

<a id="read-1"></a>

## Material categories were ready; the UVs were not

I initially separated wood, metal and components by colour and moved on to materials. In Painter the islands were fragmented, with unsuitable scale and wood-grain orientation. Painting around them with small brushes consumed time without fixing the source. Material categories help assignment; they do not replace seams, unwrap and layout.

[![Material categories were ready; the UVs were not](../../../../../records/houdini/uv-and-material-workflow/images/07-preview.webp)](../../../../../records/houdini/uv-and-material-workflow/images/07-original.png)

<a id="read-2"></a>

## Static textures worked; movement exposed misalignment

Time Shift was the confusing part. I thought the UVs had been left on frame one and tried to make them follow the animation. The useful distinction was that Time Shift can supply a rest reference. The live geometry must keep flowing, and reference UVs must reach the right face corners. With stable topology, unchanged UV values can move correctly with the surface.

[![Static textures worked; movement exposed misalignment](../../../../../records/houdini/uv-and-material-workflow/images/08-preview.webp)](../../../../../records/houdini/uv-and-material-workflow/images/08-original.png)

<a id="read-3"></a>

## Check with a grid before detailed painting

Numbered checkers helped inspect stretch, density and orientation across animation states. Walls needed sufficiently continuous paintable areas; furniture also needed consistent grain direction and proportions. Repeating textures and unique atlases have different requirements. Filling every tile is not the goal. Painter work became more useful once these checks came first.

[![Check with a grid before detailed painting](../../../../../records/project/2026-12-14-art-and-code-props/images/04-preview.webp)](../../../../../records/project/2026-12-14-art-and-code-props/images/04-original.png)

<a id="read-4"></a>

## Topology edits must account for existing painted textures

Later attempts to add nuts and holes did not reliably preserve the furniture's painted UVs, and I stopped that revision. I now put more effort into planning deformation, future edits and texture transfer before refinement. Earlier static improvements and the later failed modification are different outcomes.



---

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

[All process images and original production notes](SOURCE_NOTES.md)
