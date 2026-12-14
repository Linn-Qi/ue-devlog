<!-- language-switch:start -->
<p align="right">
  <a href="README.md"><kbd>English ✓</kbd></a> ·
  <a href="../../../../de/records/houdini/code-assisted-prop-production/README.md"><kbd>Deutsch</kbd></a> ·
  <a href="../../../../../records/houdini/code-assisted-prop-production/README.md"><kbd>中文</kbd></a>
</p>
<!-- language-switch:end -->

# Code-assisted procedural assets: rules, controls and quality checks

To improve prop iteration, I translated bookcases, books, display boards and curtains into Houdini node structures and Python generation rules. Assets needed to remain editable by dimensions, count, materials and motion requirements after their initial creation.

[← Project overview](../../../projects/ein-leben-mehr/README.md) · [Houdini](../../../Houdini.md)

[Modules and asset rules](#pro-1) · [Bookcase and books: identity-based motion](#pro-2) · [Boards and curtains: parameterized revision](#pro-3) · [Quality and performance issues](#pro-4) · [Reusable method](#pro-5)

<a id="pro-1"></a>

## Modules and asset rules

| Module | Content |
| --- | --- |
| Geometry | Dimensions, hierarchy, repetition and arrangement |
| Semantic groups | Cabinet body, covers/pages, paper and attachments |
| Surface preparation | UVs, material sets and texture scale |
| Animation | Object identity, start time, displacement and variation |
| Delivery | Preview, export and UE integration |

I defined requirements, structure, parameters, visual evaluation and revision acceptance. Codex assisted with Python, node connections and repetitive operations.

<a id="pro-2"></a>

## Bookcase and books: identity-based motion

The cabinet comprised a body, shelves and books. Every component of a book needed consistent motion, so the controller operated by book identity rather than independent point randomization.

Prototype code derived random seeds from object IDs to choose participating books, start delays and movement distances. It read time through `hou.frame()` and computed current positions, producing variation within a shared rule while retaining timing controls.

Attaching an object to an already animated parent is a separate transform problem. Later work used dual Stash/rest-pose references for rigid following rather than duplicating the parent's motion code.

[![Bookcase and books: identity-based motion](../../../../../records/project/2026-12-14-art-and-code-props/images/07-preview.webp)](../../../../../records/project/2026-12-14-art-and-code-props/images/07-original.png)

<a id="pro-3"></a>

## Boards and curtains: parameterized revision

Display boards were organized as frames, paper and attachments with size, count, spacing and random-distribution controls. Curtain work focused on overall dimensions, ties and folds.

Exposing common controls reduced repeated code edits. Responsibilities still needed separation so that unrelated settings did not accumulate in one difficult-to-maintain node.

[![Boards and curtains: parameterized revision](../../../../../records/project/2026-12-14-art-and-code-props/images/08-preview.webp)](../../../../../records/project/2026-12-14-art-and-code-props/images/08-original.png)

<a id="pro-4"></a>

## Quality and performance issues

- **Geometry scale:** subdivision and repeated parts could inflate asset size.
- **Overlaps:** coplanar or intersecting components could produce UE flicker.
- **Surface organization:** visible geometry still needed usable material slots, Texture Sets and UVs.
- **Maintenance:** long code without clear parameters remained expensive to understand and revise.

A code-generated tree was rejected because its silhouette did not suit the scene. Evaluation moved from successful generation to editability, texturing, delivery and sustained use.

[![Quality and performance issues](../../../../../records/project/2026-12-14-art-and-code-props/images/06-preview.webp)](../../../../../records/project/2026-12-14-art-and-code-props/images/06-original.png)

<a id="pro-5"></a>

## Reusable method

Define geometry rules → establish object/material groups → prepare UVs → add controls → check across applications. The bookcase, book and board experiments informed later asset R&D; specific versions, parameters and images remain in the production notes.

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

[Full node records and process images](SOURCE_NOTES.md)
