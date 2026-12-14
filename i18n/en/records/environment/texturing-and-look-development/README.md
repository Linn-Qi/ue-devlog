<!-- language-switch:start -->
<p align="right">
  <a href="README.md"><kbd>English ✓</kbd></a> ·
  <a href="../../../../../i18n/de/records/environment/texturing-and-look-development/README.md"><kbd>Deutsch</kbd></a> ·
  <a href="../../../../../records/environment/texturing-and-look-development/README.md"><kbd>中文</kbd></a>
</p>
<!-- language-switch:end -->

# Surface pipeline: UV preparation, Painter texturing and UE integration

I organized surface production into UV/material preparation, texture creation and engine integration. Painter handled painting and projection, Python assisted repetitive operations, and UE provided final material connections and lighting-based adjustment.

**Technical focus:** Texture Sets · UV projection/scale · Python base colours · material parameters

[← Portfolio](../../../README.md) · [Process overview](../../project/classroom-process-guide/README.md)

[UV and material-group preparation](#read-1) · [Texture production and automation](#read-2) · [UE material integration and rendering differences](#read-3) · [Floor flicker: unresolved issue](#read-4)

<a id="read-1"></a>

## UV and material-group preparation

Material assignments, tiny islands and misaligned textures caused repeated problems. Before detailed painting, I checked each surface's material and the UV area, orientation and distortion. Large walls and small props needed deliberate scale decisions; atlas packing and repeating textures served different purposes.

[![Make the surfaces paintable first](../../../../../records/project/2026-12-14-environment-lookdev/images/05-preview.webp)](../../../../../records/project/2026-12-14-environment-lookdev/images/05-original.png)

<a id="read-2"></a>

## Texture production and automation

I tried Painter Python and Sampler's image-to-material route. They helped with base colours and repeated operations, but the combined explanation, import and adjustment cost often exceeded direct collage in this project. I worked mainly with projection, scaling, layers and refinement in Painter, judging colour on the actual model.

[![Automate the base and spend time on judgment](../../../../../records/project/2026-12-14-environment-lookdev/images/06-preview.webp)](../../../../../records/project/2026-12-14-environment-lookdev/images/06-original.png)

<a id="read-3"></a>

## UE material integration and rendering differences

UE master materials organized textures and required parameters. Shared logic did not automatically align pattern scale or placement across different UVs. Glass, reflection and transparency also needed adjustment in UE rather than relying on identical previews across applications.

[![Check materials under the scene's UE lighting](../../../../../records/project/2026-12-14-environment-lookdev/images/12-preview.webp)](../../../../../records/project/2026-12-14-environment-lookdev/images/12-original.png)

<a id="read-4"></a>

## Floor flicker: unresolved issue

The floor sparkled in the scene. I suspected the green-looking normal map but did not establish a reliable cause. Texture channels, normal settings, roughness and overlapping surfaces need separate tests. I keep this issue open rather than turning a guess into a repair recipe.



---

<a id="layout-section-1"></a>
<a id="layout-section-2"></a>
<a id="layout-section-3"></a>
<a id="layout-section-4"></a>
<a id="layout-section-5"></a>
<a id="layout-section-6"></a>
<a id="layout-section-7"></a>

[All process images and original production notes](SOURCE_NOTES.md)
