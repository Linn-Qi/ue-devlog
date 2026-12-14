<!-- language-switch:start -->
<p align="right">
  <a href="README.md"><kbd>English ✓</kbd></a> ·
  <a href="../../../../de/records/houdini/code-assisted-prop-production/README.md"><kbd>Deutsch</kbd></a> ·
  <a href="../../../../../records/houdini/code-assisted-prop-production/README.md"><kbd>中文</kbd></a>
</p>
<!-- language-switch:end -->

# Code-assisted assets: from a single result to adjustable tools

As the prop list grew, I needed a faster way to build. I worked with Codex on nodes and Python, breaking bookcases, books, display boards and curtains into structures I could adjust repeatedly.

[← Portfolio](../../../README.md) · [Process overview](../../project/classroom-process-guide/README.md)

[Describe the structure, not just the appearance](#read-1) · [Not every generated result was worth keeping](#read-2) · [Keep useful controls in the working interface](#read-3) · [The reusable part is the method](#read-4)

<a id="read-1"></a>

## Describe the structure, not just the appearance

A bookcase needed shelves, books, materials and dimensions, beyond a convincing silhouette. Each book's parts also had to move together. I defined the requirements, parameters and visual checks; Codex helped turn them into code. That created a route for revision.

[![Describe the structure, not just the appearance](../../../../../records/project/2026-12-14-art-and-code-props/images/07-preview.webp)](../../../../../records/project/2026-12-14-art-and-code-props/images/07-original.png)

<a id="read-2"></a>

## Not every generated result was worth keeping

I tried a code-generated tree and rejected its shape for this scene. Generation is only the first step; silhouette, detail, UVs, materials, complexity and revision cost still matter. I preferred changing direction rather than repairing a result simply because time had already been spent.

[![Not every generated result was worth keeping](../../../../../records/project/2026-12-14-art-and-code-props/images/06-preview.webp)](../../../../../records/project/2026-12-14-art-and-code-props/images/06-original.png)

<a id="read-3"></a>

## Keep useful controls in the working interface

Display boards, paper and curtains suited controls for size, count and spacing. Exposed parameters were easier than repeatedly explaining the entire code. The new workflow still needed checks for excessive geometry, material-slot confusion, coplanar overlaps and unusable UVs before moving downstream.

[![Keep useful controls in the working interface](../../../../../records/project/2026-12-14-art-and-code-props/images/08-preview.webp)](../../../../../records/project/2026-12-14-art-and-code-props/images/08-original.png)

<a id="read-4"></a>

## The reusable part is the method

The useful result was a method for turning a visual goal into structure, parameters and checks. It required clearer judgment, not less. Later asset work continued toward explicit inputs, editable results and understandable failures.



---

<a id="layout-section-1"></a>
<a id="layout-section-2"></a>
<a id="layout-section-3"></a>
<a id="layout-section-4"></a>
<a id="layout-section-5"></a>
<a id="layout-section-6"></a>

[All process images and original production notes](SOURCE_NOTES.md)
