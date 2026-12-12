<!-- language-switch:start -->
<p align="right">
  <a href="../../../../../records/houdini/2026-12-05-paper-bookcase/README.md"><kbd>中文</kbd></a> ·
  <a href="README.md"><kbd>English ✓</kbd></a> ·
  <a href="../../../../de/records/houdini/2026-12-05-paper-bookcase/README.md"><kbd>Deutsch</kbd></a>
</p>
<!-- language-switch:end -->

<a id="2026-12-05墙纸间距与书柜拓扑uv材质修复"></a>

# 2026-12-05: Paper Spacing and Bookcase Topology, UV, and Material Repair

**Result: the paper-spacing patch completed cooking at Houdini frames 47 and 1. The bookcase repair passed native checks on frame 1 and was imported into Substance 3D Painter. The user approved the three independent material sets, clear square UVs, and actual color-fill results.**

This page records the methods, failure lessons, and acceptance limits. It does not contain local project paths, project files, file-identity metadata, or a complete installer. This is scoped follow-up work on the existing classroom project; it does not automatically replace the older full-merge baseline with new certification of the entire animation.

<a id="1-任务与保护范围"></a>

## 1. Tasks and Protected Scope

This work first addressed the front papers being too close to the underlying posters on wall boards, causing flicker after texturing, then addressed bookcase geometry, UVs, and material assignment.

- Paper: offset the front layer slightly outward from the board, with tape following its associated paper. Preserve the original arrangement, curling, UVs, materials, and existing animation processing.
- Bookcase: the user explicitly requested changes to both model and UVs. Simplify books and cabinet boards into clean closed boxes, with an independent square UV region for each large face.
- Materials: separate bookcase wood from the blackboard frame, book pages from wall papers, and covers/spines into another category.
- Already textured paper and other scene assets remain protected. Do not repack the whole room's UVs or modify the original rest-UV cache and complete animation for the bookcase.

After this successful work, the new bookcase UVs and materials are also approved content; later tasks must not rearrange them arbitrarily.

<a id="2-为什么不能直接改上游"></a>

## 2. Why Upstream Changes Are Unsafe

The main classroom chain first performs local reduction, then `ROOM_UV_ANIM_INPUT` copies the formal vertex UVs from a rest reference, followed by the original subdivision, deformation, Divide, PolyReduce, and material organization.

This UV correspondence depends on point counts, face counts, part names, per-face point order, and local vertex relationships. Even if generator output counts stay the same, moving P early can change downstream reduction choices. Changing the bookcase source directly from triangles to quads changes cache correspondence even more substantially.

An early paper attempt produced errors across the chain/an empty viewport, but the complete earliest upstream error text was not recorded. This is therefore recorded as a risk, not as a uniquely proven cache-mismatch root cause. The final approach was: **preserve the original chain inputs and caches, insert data at the correct stage, and apply actual displacement or geometry replacement at the end.**

<a id="3-墙纸间距先计算计划末端应用"></a>

## 3. Paper Spacing: Calculate a Plan First, Apply It at the End

The actual template structure is:

```text
WALL_DISPLAY_GENERATOR
 → WALL_DISPLAY_POSTER_LAYER
 → WALL_FASTENERS_LOW_PREVIEW
 → WALL_DISPLAY_NORMAL → OUT_WALL_DISPLAY
 → BOARD_ATTACH_GENERATOR → OUT_BOARD_ATTACH_TEST → polyreduce9
 → 原房间 UV、细分与动画处理
 → ROOM_UV_ANIM_OUT
```

The method used by `PAPER_GAP_125_V2`:

1. When creating tape, record only the relationship between tape names and owning paper names in detail data, without changing ray-test surfaces, random numbers, geometry, or UVs. Moving papers before generating tape may change ray hits and creation counts and should be avoided.
2. Compute intersections of paper-face triangles in the template's local XY plane. Compare the depth of the front paper's back surface with the lower layer's front surface using barycentric interpolation to determine the required clearance. Preserve the XY arrangement and original curls; compute only the additional outward displacement.
3. The template front is local +Z. Once attached to a wall, displacement must be converted using the wall normal and depth scaling. Do not push every wall's papers along world Z or claim a fixed millimeter distance while ignoring scale.
4. Store the displacement plan and tape ownership in detail data first. Actual P stays unchanged through local reduction and until the original UV correspondence check.
5. Add the point displacement vector `wp_gap_delta` only after the original UV check and copy complete. Explicitly mark it as vector so the original Transform/Bend carries it as a directional attribute. Formal vertex `uv` remains marked texturecoord.
6. Add displacement to P on target points only after the existing material organization at `ROOM_UV_ANIM_OUT`, then clean up temporary attributes. Preserve the existing wall-board material separation.

The project template uses clearance 0.004, base outward offset 0.003, and per-layer increment 0.001. These are **local template units** and the starting values for this case. Actual overlaps or stronger curling cause additional computed displacement; fixed layer-number offsets are not a strict non-intersection proof for every situation.

The native log confirms application of paper displacement at frames 47 and 1, with 0 out-of-range UV corners in the main output. The logged output point count is not the number of papers or the repaired frame range. The logic runs on every frame; clearance after deformation over the full range and flicker under a moving UE camera still need separate acceptance.

<a id="4-书柜问题的三个层次"></a>

## 4. Three Layers of the Bookcase Problem

<a id="几何"></a>

### Geometry

The original generator creates beveled faces, then splits them into triangles in a fan loop. Books are built by layering a page block, two covers, and a spine. Local reduction and whole-room triangulation follow downstream.

The user authorized local model simplification in this task, so the new approach is more than a UV correction: each book and cabinet component becomes one closed box with eight points and six faces. Old bevels, page-block insets, and layered covers are simplified; this cannot be called lossless quadrangulation of the original topology.

<a id="uv"></a>

### UVs

The goal is one continuous, independent square UV island per large face, easy to locate and paint in Painter. It is not merely hiding wireframes or applying a global UV Flatten to the whole classroom again.

<a id="材质"></a>

### Materials

A shared material category does not imply exclusive ownership by one asset. The old Paper category included both wall papers and book pages, and the old Wood category included the bookcase and blackboard frame. This explains why selecting one Texture Set selected two different objects. Selecting book pages does not mean paper geometry was actually attached to the bookcase.

The final separation is:

| Material set | Purpose | Face count in this run |
| --- | --- | ---: |
| `BOOKCASE_Wood` | Bookcase wood, independent of the blackboard frame | 54 |
| `BOOKCASE_Covers` | Book covers and spines | 204 |
| `BOOKCASE_Pages` | Book pages, independent of wall papers | 204 |

<a id="5-书柜-v2-的结构"></a>

## 5. Bookcase V2 Structure

```text
BOOKCASE_STATIC ───────────── input 0 ┐
BC2_RESTORE_NAMES ─────────── input 1 ┴→ BC_BOX_SOURCE
 → BC_BOX_UV_TYPE
 → BC_BOX_PLACE          （引用原 transform12 参数）
 → BC_BOX_ROOM_XFORM     （引用原 transform6 参数）
 → BC_BOX_DEFORM         （引用原 bend3 参数）
 → BC_BOX_NORMAL         （引用原 normal1 参数）
                            │ input 1
ROOM_UV_ANIM_OUT ────────────┼ input 0 → OUT_ROOM_BOOKCASE_FIXED
BOOKCASE_STATIC ─────────────┘ input 2          ├→ pack1 → 原 Alembic 输出
                                             └→ EXPORT_ROOM_BOOKCASE_FBX
```

<a id="保留原摆放和位姿"></a>

### Preserve Original Placement and Poses

The new branch reads `BOOKCASE_STATIC` and `BC2_RESTORE_NAMES` without modifying the original generator or physics simulation.

- Establish rest-position correspondence from original primitive names and vertex UVs to obtain positions in the original physics output.
- Group each book's page block, covers, and spine into one body using its book name; retain each cabinet component as its own body.
- Fit rest positions to physics positions using least squares, checking rank, maximum error, and reflections. Stop explicitly on missing correspondence, degeneracy, or fit failure instead of forcing a result.
- Construct eight corners and six quads from the original rest bounds' min/max, then apply the fitted pose.
- Validate winding using the dot product between face normals and outward directions; rebuild in reverse order when necessary. Do not rely solely on a Normal SOP to hide face-orientation problems.
- Classify the two sides of upright books or top/bottom of flat books as covers, add the spine to Covers, and assign the remaining three faces to Pages.

The new branch continues to reference the original room Transform/Bend parameters rather than creating a replacement simulation. The new boxes do not pass through the old whole-room subdivision, triangulation, and reduction. Because topology and sampling changed, not every point on the old deformed surface can be promised to remain identical.

<a id="一面一格的-uv"></a>

### One UV Cell per Face

Each material set uses a separate 0–1 square-grid atlas, placed by stable name sorting and face count. Cells include margins, and islands within a material do not overlap. **One cell per face does not mean all faces are squeezed into one UV patch, nor that each face occupies all of 0–1.** Different Texture Sets can use the same UV space without conflict.

Wood uses an 8×8 grid in this run; Covers and Pages each use 15×15. There are 68 books and 9 cabinet components: 77 bodies and 462 quads. This method prioritizes clear independent square regions, not uniform texture density by physical area. Changing counts or atlas layout rules after painting requires separate texture-migration work.

<a id="6-只替换书柜验证其他内容不变"></a>

## 6. Replace Only the Bookcase and Verify Everything Else Is Preserved

`OUT_ROOM_BOOKCASE_FIXED` first copies the original final room result, removes old bookcase faces using the original source's **exact name set**, then merges the new boxes. Do not delete an entire category using fuzzy paper/wood matching.

Before and after replacement, a protection fingerprint is computed for non-bookcase faces in relative order. It covers existing name, part, material_name, shop_materialpath, face-corner counts, and P/formal vertex UVs per face and local vertex. Stop output if they differ.

This proves preservation of the checked non-bookcase positions, UVs, and materials, not byte-for-byte identity of every attribute, node, or the entire project file. UV correspondence and checks should use per-face/local-vertex relationships, not assume that all bulk vertex arrays follow primitive iteration order.

Materials are assigned through primitive material names, real shader paths, and groups, not merely viewport Cd changes. Export must use the repaired formal output; an old preview or FBX node's name alone cannot establish that it includes the repair.

<a id="7-失败教训空输出与三角面必须分开报错"></a>

## 7. Failure Lesson: Empty Output and Triangles Need Separate Errors

Bookcase V1 built the entire branch in Manual mode and force-cooked only its final node. Acceptance combined “no faces at all” with “non-quad faces present” and raised the same error:

```text
Bookcase must contain only four-sided faces
```

This error does not prove that triangles were generated. No face-count histogram was preserved at failure; the script stopped and rolled back.

Subsequent native temporary tests confirmed:

| Stage | Points | Faces | Vertices-per-face histogram |
| --- | ---: | ---: | --- |
| Native Box | 8 | 6 | `{4: 6}` |
| Single Python face | 4 | 1 | `{4: 1}`, with Python execution confirmed |
| Both Transforms, Bend, and Normal stages | 4 | 1 | `{4: 1}` at every stage |

The tests used AutoUpdate and sequential per-node cooking, with no errors/warnings. Temporary nodes were deleted and mode/flags restored afterward, without saving. This proves that this local SOP workflow works; it does not prove that old Geometry Object definition contamination was repaired.

V2 follows the execution order that passed those tests:

1. Build the isolated branch in Manual mode, disable display flags on new nodes, and restore the original display target.
2. Switch to AutoUpdate and cook Source, UV marking, Transform, Transform, Bend, and Normal in sequence.
3. Print actual face counts and vertices-per-face histograms at each step, checking empty output, native errors, and non-quads separately.
4. Connect the final replacement, save the project as a new file, and display the result only after all stages pass.

The new diagnostics report `EMPTY OUTPUT at 节点` and `NON-QUAD OUTPUT at 节点: 直方图` separately instead of combining them into one message. The actual bookcase then passed all six stages. Variables were not independently isolated with exhaustive A/B tests, so this does not establish that Manual mode can never cook or that it was the sole underlying root cause.

<a id="8-实际验收与边界"></a>

## 8. Actual Acceptance and Limits

All six bookcase stages on Houdini frame 1 showed:

```text
BC_BOX_SOURCE      faces=462  vertices_per_face={4: 462}
BC_BOX_UV_TYPE     faces=462  vertices_per_face={4: 462}
BC_BOX_PLACE       faces=462  vertices_per_face={4: 462}
BC_BOX_ROOM_XFORM  faces=462  vertices_per_face={4: 462}
BC_BOX_DEFORM      faces=462  vertices_per_face={4: 462}
BC_BOX_NORMAL      faces=462  vertices_per_face={4: 462}
BOOKCASE_BOXES_V2: all other room positions, UVs and materials unchanged.
```

Square UVs, 0–1 bounds, and three-material checks passed; the project was successfully saved as a new file, and the paper-spacing patch continued to run. Log formatting was cleaned up; values and meaning are unchanged.

The latest Painter screenshot shows:

- Three Texture Sets present together: `BOOKCASE_Covers`, `BOOKCASE_Pages`, and `BOOKCASE_Wood`.
- With Wood selected, the 2D view shows separate square UV islands; different regions of the 3D bookcase and books can be filled with color independently.
- The user explicitly approved the current result. This run therefore includes evidence of Painter import and usable painting, not just installation logs.

The repair logic runs every frame, not only frame 1. **Current native bookcase and real Painter acceptance concern static frame 1.** The full animation range, complete export, new UE import, materials, and flicker during camera movement still need separate validation. Successful export of an older version cannot substitute for acceptance of this version.

UE and Painter may render internally with triangles; this should not split continuous square UV islands into disconnected triangular fragments. A Houdini quad source must not be equated with an engine that never triangulates internally.

<a id="9-后续工作规则"></a>

## 9. Rules for Further Work

1. Confirm the active project's full path and actual connections first. Continue from the latest approved local results, not an older filename.
2. Both paper and new bookcase UVs/materials remain protected. Do not unwrap the whole room, rebuild simulation, or rearrange these two assets for another task.
3. Disable automatic connections to original multi-input nodes when copying nodes, so duplicates do not unintentionally enter an old Merge. Before writing values to parameter-reference copies, confirm that following the reference will not alter the original control.
4. Distinguish SOPs from ROPs. Cook and validate geometry only on target SOPs. Roll back connections in reverse order, and remove nodes from the tracking list before deleting them.
5. Shell code must be standalone, complete, and copyable, without variables retained from a previous run or long Base64. Report successful saving, geometry validation, actual Painter use, UE acceptance, and full-animation acceptance separately.
6. Do not install the patch again on an already successful project. Inspect the current final output, version markers, and material slots first, then constrain the next authorized scope.

