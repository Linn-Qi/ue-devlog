<!-- language-switch:start -->
<p align="right">
  <a href="../../../../../records/houdini/2026-12-06-corridor-uv/README.md"><kbd>中文</kbd></a> ·
  <a href="README.md"><kbd>English ✓</kbd></a> ·
  <a href="../../../../de/records/houdini/2026-12-06-corridor-uv/README.md"><kbd>Deutsch</kbd></a>
</p>
<!-- language-switch:end -->

<a id="2026-12-06走廊墙地顶无棋盘格的-uv-debug"></a>

# 2026-12-06: UV Debugging for Corridor Walls, Floor, and Ceiling without a Checker Pattern

**Status: after running the patch revised for the actual inputs, the user's preliminary feedback was “it looks like it succeeded.”** The screenshots identifying the inputs and the failed error output are confirmed. The final patch's complete success log, repaired-face counts by category, and an independent export review have not yet been received. Record this as preliminary viewport success, not Painter, UE, or full-animation acceptance.

This record preserves only the technical method, node locations, failure lessons, and validation limits. It does not include project files, disk paths, file-identity data, or a complete installer. The current task is corridor UVs; the user asked to pause deformation work. Continue protecting the previously approved paper spacing and bookcase UVs/materials under the [December 5 record](../2026-12-05-paper-bookcase/README.md).

<a id="1-现象与判断"></a>

## 1. Symptoms and Assessment

The corridor's display board shows a checker pattern, while most walls, floor, and ceiling appear solid-colored. This indicates that at least some geometry can display the checker texture; it does not justify immediately concluding that the texture file failed to load entirely.

The priority case for this task was a Merge in which some branches had valid UVs while others lacked usable coordinates. The merged result can still possess a uv attribute, yet some faces may have default UVs or collapse to one point/a line. Such faces cannot sample a complete checker pattern and therefore look solid-colored.

This is a working assessment based on the symptoms and patch outcome. There was no isolated A/B test of every factor, so it must not be described as the sole independently proven root cause. Group restrictions, material overrides, and viewport state should also be checked separately; this task also created an independent checker preview with an empty Group field.

**Correction: UV Quick Shade is not entirely unable to generate UVs.** According to the [official SideFX documentation](https://www.sidefx.com/docs/houdini/nodes/sop/uvquickshade.html), it uses orthographic projection when the input has no UVs. However, it cannot be relied on to repair existing but degenerate UVs face by face. The default projection behavior of Projection Axis/Texture Scale is also not a re-unwrap of existing UVs.

<a id="2-关键失败沿用旧地面入口"></a>

## 2. Key Failure: Reusing the Old Floor Input

An early script searched for the M_Floor floor branch based on an older project, then stopped before changing anything:

```text
尚未找到建筑分支：['Floor']；尚未修改。
```

The user's screenshot showed this actual input order for the current merge4:

```text
polyreduce2
merge6
M_Wall
fuse1
OUT_CONDUIT_GUIDES
polyreduce9
transform17
WIRE_COMBINED_OUT
UP1
```

The current floor enters **merge4 directly from merge6**, without passing through the old M_Floor material branch. A material node's name or a source in an old archive cannot substitute for current wiring.

The final revision matched current input names individually to obtain the real inputIndex, rather than treating old slot numbers as permanent rules. It also checked that merge6 has positive X/Z extents and an approximately zero Y extent, matching the horizontal floor expected in this case. Failed preflight creates no repair nodes and changes no connections.

<a id="3-实际加在哪里五个节点"></a>

## 3. Where the Changes Actually Go: Five Nodes

The modification scope is the three architectural input wires of merge4 inside the out_R object's geo1, plus a new preview branch:

```text
M_Wall ──→ CR_UV_Walls ──────┐
merge6 ──→ CR_UV_Floor ──────┼──→ merge4 ──→ CORRIDOR_UV_CHECKER
UP1    ──→ CR_UV_Ceiling ────┘
其他原输入 ──────────────────┘

CORRIDOR_UV_CTRL.tile_size
  └──→ 三个修复节点的平铺尺寸
```

| New node | Purpose |
| --- | --- |
| CR_UV_Walls | Repairs missing/degenerate UVs in the M_Wall input |
| CR_UV_Floor | Repairs UVs in the merge6 floor input |
| CR_UV_Ceiling | Repairs missing/degenerate UVs in the UP1 input |
| CORRIDOR_UV_CTRL | Supplies a common tile_size, initially 1.0 scene unit; smaller values produce denser checkers on repaired faces |
| CORRIDOR_UV_CHECKER | Reads the merge4 result and displays uvgrid_grey.pic; Group is empty, and this is an independent viewport preview |

UP1 identifies an input branch; its name alone does not prove that it contains only ceiling panels. In the older structure it could also include beams and lights. The algorithm projects only faces in it that have physical area but missing/degenerate UVs, retaining faces with valid UVs.

Original branches such as polyreduce9, which contains the paper, retain their original connections. The entire scene was not unwrapped again. Repair nodes do not write P or create/delete model points or faces, so this operation does not visibly change model shape. The changes are texture coordinates at face corners.

Where to inspect: enter out_R → geo1, find merge4, and follow the three input wires upward to CR_UV_*. Compare Vertex uv at the repair nodes' inputs/outputs, or inspect them in UV View.

<a id="4-修复算法"></a>

## 4. Repair Algorithm

The three nodes use Detail Attribute Wrangles on copies of their respective original geometry:

1. Prefer existing vertex uv. If it is absent, create a three-component attribute and first copy coordinates from point uv if present. Before installation, existing uv is checked to be a three-component floating-point attribute; incompatible types are not silently overwritten.
2. For every primitive with at least three face corners, read original positions and UVs, and compute the face's normal-area vector and the absolute area of its UV triangle fan.
3. Skip faces with degenerate physical area. Preserve original UVs on faces whose UV area is clearly nonzero; process only missing, collapsed, or very small coordinates below the threshold.
4. Select YZ, XZ, or XY projection from the dominant axis of the face normal, and adjust orientation using its sign. Walls, the horizontal floor, and ceiling use their suitable projection directions.
5. Divide original positions by tile_size to obtain tiling coordinates, write vertex uv, and mark the type as texturecoord. Each branch writes detail cr_uv_repaired so installation can print the actual number of repaired faces.

The thresholds are implementation choices: skip faces with physical area below 1e-16; retain UVs when their area exceeds max(1e-14, physical area × 1e-10). These are not universal degeneracy criteria for arbitrary models and units; audit them again when moving to another scale.

**This generates tiling UVs for architectural surfaces: values outside 0–1 and reused coordinates for tiling textures are allowed.** It does not create an exclusive, non-overlapping 0–1 atlas and must not be treated as unique baking UVs, lightmap UVs, or the bookcase's separate square-grid atlas.

tile_size changes only faces projected by this patch. Faces with previously valid UVs keep their original coordinates, so completely uniform texture density across the entire scene was not certified.

<a id="5-为什么棋盘会出现材质如何保留"></a>

## 5. Why the Checker Appears and How Materials Are Preserved

A checker texture is a two-dimensional image. When UVs collapse, an entire face repeatedly samples the same tiny patch of color. After projection, different corners have different U/V values, allowing the image to spread into squares across the surface.

CORRIDOR_UV_CHECKER displays the checker using a preview shader. It is a display branch, not connected back into upstream architectural inputs. Actual geometry and original material attributes still come from merge4. The preview shader's appearance cannot directly serve as acceptance of UE or Painter material binding.

This work did not reassign materials for the paper, bookcase, or blackboard frame, change paper spacing, or add deformation. Do not move the model again or rearrange already textured paper UVs to explain why “it does not look deformed.”

<a id="6-安装检查回退与后续验证"></a>

## 6. Installation Checks, Rollback, and Further Validation

The script contains the following installation checks. Complete success output was not independently obtained in this run, so do not invent printed repaired-face counts:

- Check that M_Wall, merge6, and UP1 each connect uniquely to the current merge4; verify horizontal-floor extents and existing UV types.
- Cook newly created nodes before connecting the three wires to merge4; report the specific node error if cooking fails.
- Compare all P values and primitive counts between each repair node and its source input; stop if they differ.
- Check that output vertex UV U/V extents are no longer globally collapsed. This is not complete acceptance of every face, every UV island, or overlap cases.
- Enable preview display only after its output cooks successfully. On failure, restore original input slots in reverse order, delete nodes created by that attempt, and restore display flags and update mode.
- The script does not automatically save the HIP. Viewport improvement does not mean the project on disk has been saved or that full animation/export has passed.

For manual rollback, reconnect the original M_Wall, merge6, and UP1 to their respective original merge4 input slots, then restore the old preview display. Delete the five nodes from this attempt only after confirming they have no other consumers. Preserve the original paper branch. Do not copy an old whole-scene UV cache by index onto a corridor whose outlines or counts have changed.

Priorities for further validation: final console repaired-face counts → checker appearance and direction on the new wall/floor/ceiling preview → paper UVs and materials still correct → save the current working version → necessary Painter/UE export tests. Do not resume deformation work now. If it is resumed later, verify that it actually uses the repaired geometry output.

<a id="7-可复用的-debug-规则"></a>

## 7. Reusable Debugging Rules

- Check both “does a uv attribute exist?” and “does each face have valid two-dimensional area?” Attribute presence does not make its coordinates usable.
- Identify sources from actual current inputs, not old names such as M_Floor or transform4.
- Protect textured assets. Repair UVs locally on the problematic branches and use a separate preview; do not default to whole-scene Flatten/Pack.
- Distinguish working assumptions, scripted checks, the user's preliminary observations, and saving/export evidence. Here the user's observation was preliminary success, not complete acceptance.

