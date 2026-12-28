<!-- language-switch:start -->
<p align="right">
  <a href="Material.md"><kbd>English ✓</kbd></a> ·
  <a href="../de/Material.md"><kbd>Deutsch</kbd></a> ·
  <a href="../../Material.md"><kbd>中文</kbd></a>
</p>
<!-- language-switch:end -->

# Texturing and Materials | Asset Preparation to Engine Integration

[← Portfolio](README.md) · [Main project](projects/ein-leben-mehr/README.md)

This workflow covers the classroom and interior props: check geometry and UVs, build textures, then evaluate materials under UE lighting. Software choices reflect the task and the results obtained in this project.

| Software | Main responsibilities |
| --- | --- |
| Blender | Modelling, topology cleanup, UVs and basic animation |
| Substance 3D Painter | Surface detail, projection, PBR channels and texture export |
| Unreal Engine | Material integration, glass, colour and reflections under scene lighting |

## Geometry and UV preparation

Imported assets were checked for texture dependencies, pivots, polygon count, material assignments and UV distortion. Windows, a washing machine and selected props were repaired or rebuilt as needed. Texel density, island spacing and paintable areas were checked before Painter.

## Surface production

Selected supporting props used AI-generated reference textures, simplified geometry, UV preparation and Painter projection. I adjusted the final surfaces and scale. This was a method for specific props, rather than a claim about every asset in the scene.

Painter provided surface variation and channel export; UE was used to evaluate lighting, roughness and reflections. Glass combined rain/dirt masks, normals and roughness variation, with interior lighting adjusted to maintain visibility.

[![Glass material production record](../../assets/previews/site/07ea1929885f4a74.webp)](https://github.com/user-attachments/assets/f21df2e0-ae03-4afa-ad63-f6642ff3a20c)

## Related records and current limits

- [Painter texturing and scene integration](records/environment/texturing-and-look-development/README.md)
- [Animated UVs: reference mapping and topology correspondence](records/houdini/uv-and-material-workflow/README.md)
- [Code-assisted plaster material and save recovery](Substance_Painter_AI_Codec.md)
- [New-prop UVs and material slots](records/houdini/2026-12-10-new-props-uv/README.md): the latest proposal still requires local and Painter validation; restoration of the old desk/chair UVs after Boolean edits was stopped.
- [Ceiling Hard Light blending](records/unreal/2026-12-11-ceiling-hardlight/README.md): a documented proposal, without UE/Painter implementation or render acceptance in that session.

---

<a id="overview"></a>
<a id="asset-validation--reconstruction"></a>
<a id="challenge"></a>
<a id="solution"></a>
<a id="result"></a>
<a id="blender-modeling-workflow"></a>
<a id="challenge-1"></a>
<a id="workflow"></a>
<a id="key-lesson"></a>
<a id="result-1"></a>
<a id="uv-preparation"></a>
<a id="challenge-2"></a>
<a id="solution-1"></a>
<a id="result-2"></a>
<a id="key-takeaway"></a>
<a id="rapid-asset-production-workflow"></a>
<a id="goal"></a>
<a id="workflow-1"></a>
<a id="advantages"></a>
<a id="example-assets"></a>
<a id="result-3"></a>
<a id="substance-painter-workflow"></a>
<a id="challenge-3"></a>
<a id="solution-2"></a>
<a id="benefits"></a>
<a id="result-4"></a>
<a id="glass-material-development"></a>
<a id="challenge-4"></a>
<a id="solution-3"></a>
<a id="result-5"></a>
<a id="technical-highlights"></a>
<a id="software-responsibility-separation"></a>
<a id="blender"></a>
<a id="substance-painter"></a>
<a id="unreal-engine-5"></a>
<a id="key-takeaway-1"></a>
<a id="technical-takeaways"></a>
<a id="2026-12-12新增道具-uv-与天花板强光混色补记"></a>

[Detailed production notes and historical screenshots](https://github.com/Linn-Qi/ue-devlog/blob/15c03396245ffd1eebace86025a138dc3fa625df/i18n/en/Material.md) · [Source notes](Material_SOURCE_NOTES.md)
