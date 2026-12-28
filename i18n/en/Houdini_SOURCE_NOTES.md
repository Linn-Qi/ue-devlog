<!-- language-switch:start -->
<p align="right">
  <a href="Houdini.md"><kbd>English ✓</kbd></a> ·
  <a href="../de/Houdini.md"><kbd>Deutsch</kbd></a> ·
  <a href="../../Houdini.md"><kbd>中文</kbd></a>
</p>
<!-- language-switch:end -->

<a id="exterior-depth-nov29-dec03"></a>

## Background depth and detail refinement

[Background depth and detail refinement](records/environment/exterior-depth-and-detail/README.md) — 29 Nov–3 Dec 2026: buildings, tree bands, a nearer SpeedTree, sports-ground imagery, foreground framing and wall notices; 14 historical screenshots and one newly generated clay-method illustration.


<a id="lookdev-nov23-28"></a>

## November environment art: texturing and materials

[Full process and 15 historical screenshots](records/environment/texturing-and-look-development/README.md) — Painter collage, UV/material-slot checks, Sampler trade-offs and UE lighting integration. Floor flickering remains unresolved; later scoped acceptances and stop decisions remain unchanged.


<a id="houdini-development-log"></a>

# Houdini: Development and Production

Read by production topic; dated records remain available as historical evidence. The first topic is modeling and initial motion, with later accounts added to the appropriate area.

## Chapter 1 | Modeling and Initial Motion

[Open the illustrated overview](records/houdini/modeling-and-initial-motion/README.md)

HDA naming and sessions, procedural furniture, Boolean openings, face orientation, random motion, Geometry Cache, and the costs of subdivision and UV processing. Based on the account recorded on 2026-12-14, with 21 existing original images. Geometry display, UV checking, animation playback, and Gameplay integration remain distinct.

## Chapter 2 | UV and Material Workflows

[Open the illustrated production and debugging record](records/houdini/uv-and-material-workflow/README.md)

Hand-modeled furniture, color categories, a Master Material experiment, fragmented islands in Painter, and over two weeks of rework. Twenty-seven historical screenshots now cover the November 8–9 static improvements, remaining animation problems, and the shift toward code-controlled modeling. Observations, technical interpretations, and later confirmed results remain distinct.

[Continue: wall UVs, window orientation, and tool timeline](records/houdini/uv-and-material-workflow/README.md#wall-uv-and-window-integration) · [Environment art: composition and value](records/environment/composition-and-value-development/README.md)

## Chapter 3 | Code-assisted small-prop production

[Bookcases, trees, boards, and the Python Shell method](records/houdini/code-assisted-prop-production/README.md): November 21–22 prototypes, adoption decisions, edit costs, geometry size, and overlapping-surface problems, linked to the five-stage research account.

## Continue by topic

| Topic | Entry |
| --- | --- |
| Modeling and motion foundations | [Full first chapter](records/houdini/modeling-and-initial-motion/README.md) |
| UV and material workflows | [Full second chapter](records/houdini/uv-and-material-workflow/README.md) · [Paper and bookcase workflow](records/houdini/2026-12-05-paper-bookcase/README.md), [scoped lamp-UV repair](records/houdini/2026-12-06-classroom-lights-uv/README.md) |
| Prop generation and following | [Dual-Stash rigid follow](records/houdini/2026-12-09-rigid-follow-stash/README.md), [desktop book-stack randomization](records/houdini/2026-12-09-desktop-books-random/README.md) |
| HDA and UE workflow | [Parameters and sessions](records/houdini/modeling-and-initial-motion/README.md#asset-packaging), [pavilion packaging status](records/houdini/2026-12-11-pavilion-hda/README.md) |

[Current technical status](RECENT_WORK.md) · [29 original Word images](records/project/2026-12-14-word-process-images/README.md)

The later desk/chair Boolean UV and 120 imported-prop repairs retain their unfinished/stopped status. This update documents the work; it does not resume installers or modify the project.

<details>
<summary>Historical development records (expand; original text and images preserved)</summary>


<a id="2026-12-12近期补记与当前任务边界"></a>

## 2026-12-12: Recent Additions and Current Task Boundaries

See [RECENT_WORK.md](RECENT_WORK.md) for the full status across topics. This round archives the work actually performed and the failed attempts; it does not resume the desk and chair changes the user paused.

| Topic | Current conclusion |
| --- | --- |
| [December 9 dual-Stash rigid-body following](records/houdini/2026-12-09-rigid-follow-stash/README.md) | User confirmed success; template points over the full range and representative mesh frames were accepted separately |
| [Random placement of stacked books on desktops](records/houdini/2026-12-09-desktop-books-random/README.md) | Frame 1 placement of 8 book stacks, desktop-edge/bottom contact, and attribute protection checks passed |
| [Restoring old UVs after desk and chair Booleans](records/houdini/2026-12-10-desk-boolean-uv/README.md) | Offline correspondence obtained; native installation failed; paused by the user |
| [UVs for three categories of new props in 120](records/houdini/2026-12-10-new-props-uv/README.md) | Only the three new object branches were handled; no success feedback for post-reduction unwrapping or API revisions; the subsequent empty output remains unresolved and must not be restarted automatically |
| [Follow-up notes on classroom light UVs](records/houdini/2026-12-09-lamp-uv-followup/README.md) | Preserve the earlier local success; later data collection and offline proposals do not mean the regression has been fixed |
| [Pavilion HDA packaging](records/houdini/2026-12-11-pavilion-hda/README.md) | Packaging source and a one-line Shell command delivered; actual HDA export and UE Cook/Bake have not yet been accepted |

Success in an older record applies only to its specific version. When new models change the topology, old face-corner arrays or instance numbers cannot be copied unchanged; UV seams may also affect shared polygon reduction. Local errors have invalidated the old audit use of `hou.Attrib.typeInfo()`; do not rerun unaccepted scripts unchanged. The historical logs remain below and are not automatically treated as full acceptance of the latest current scene.

<a id="classroom-lights-uv-20261206"></a>

<a id="2026-12-06灯下移后-uv-拓扑失配按面角接入更新参考成功"></a>

## 2026-12-06: UV Topology Mismatch After Lowering the Lights, Successfully Connected to an Updated Reference by Face Corner

**Screenshots from the user's machine confirmed that `ROOM_UV_LIGHTS_REFERENCE_V2` was connected successfully, and both `ROOM_UV_ANIM_INPUT` and `ROOM_UV_ANIM_OUT` evaluated successfully; the final UVs had 0 out-of-bounds corners at frame 1, and the original paper-spacing logic continued to run.** This change did not move the lights from their current positions or modify the original UV Python; it only replaced the second input of the UV input node with a verified reference matching the current topology, preserving the original model input and old reference.

[Full debugging and reuse rules, failed approaches, and evidence inventory](records/houdini/2026-12-06-classroom-lights-uv/README.md). For similar issues, read that record first and confirm the actual active project and connections. Do not reinstall a successful patch or unwrap the entire room again. Numerical checks use **face + actual local corner**; bulk vertex arrays from different geometry details cannot be assumed to have the same order.

The UVs of 19,707 non-light faces and 70,089 non-light corners in the updated cache were independently checked against the corresponding values in the original reference and matched; the lights' own UVs had already been updated separately during cache generation, so this cannot be described as preserving the old light texture layout. The counts of 14,813 points / 20,444 faces / 72,679 corners belong to the **low-poly model and updated-reference stage**, not the final subdivided animation/export file.

A [pre-export audit script](../../records/houdini/2026-12-06-classroom-lights-uv/audit_export_shell.py) was supplied afterward, but its native audit report has not been returned. The user also reported that about 30 frames exported in under five minutes this time; file size, the complete frame range, UE import, and the reason for this speedup remain unverified. The historical record was 40 frames, over 4 GB, and over ten minutes; this speedup cannot be attributed again to per-frame UV unwrapping that had already been removed long before.


**A new follow-up issue remains to be fixed: the problem recurred after the user changed the upstream lights' Z to 0.35 again, and the user reported changes to material-slot indices.** The old and new references have been confirmed to enumerate ROOM groups in different orders; the original UE slot baseline has not yet been obtained. The local UV success above must not be treated as acceptance of the current model or slot order.

---


<a id="ai-workflow-rd-20261206"></a>

<a id="2026-12-06ai-辅助资产工作流的五层研发与凉亭原生验证"></a>

## 2026-12-06: Five Stages of R&D for an AI-Assisted Asset Workflow and Native Pavilion Validation

> An AI workflow cannot be built all at once.

The user explicitly asked that the following be preserved: the current results came from a long R&D process of exploring approaches, repeated trial and error, correcting AI, building records, and advancing parameterization. Here, “training AI” means continuous feedback and accumulated rules in engineering collaboration, not fine-tuning the underlying model weights.

[Full R&D retrospective: from direct generation, assisted modeling, and reading records to controllable nodes and UE application](records/houdini/2026-12-06-ai-workflow/README.md).

The five stages were: direct AI model generation encountered fragmented faces → assisted modeling repeatedly repaired faces but UVs remained disordered → record-driven code generation → Houdini nodes and parametric control → actual application and debugging in UE game scenes. This process includes R&D on topology, UVs, materials, control interfaces, validation, and reuse methods; those contributions should remain visible in portfolios and handoffs.

**Native Houdini screenshots of this pavilion confirmed: 8 columns, 337 components, 59,674 quad faces, unchanged UV values after a 12° bend followed by restoration to 0°, and visible parameter panels and default model.** UE import, collision, LOD/performance, and the full deformation range of the new pavilion still require individual validation; the original classroom and corridor retain their respective existing acceptance scopes.

---


<a id="corridor-uv-20261206"></a>

<a id="2026-12-06走廊墙地顶无棋盘格的-uv-debug"></a>

## 2026-12-06: Debugging Missing UV Checkerboards on Corridor Walls/Floor/Ceiling

**The user's preliminary feedback after the revision was that it “looks as though it succeeded”; the complete run log, save, and Painter/UE exports have not been independently rechecked.** The current task prioritizes UV repair and pauses deformation work.

[Corridor UV debugging record: actual changes, principles, failures, and rollback](records/houdini/2026-12-06-corridor-uv/README.md).

- The actual current entry points are M_Wall (walls), merge6 (floor), and UP1 (upper branch), not the old M_Floor floor branch; the previous entry-point identification failure occurred before any modification.
- CR_UV_Walls, CR_UV_Floor, and CR_UV_Ceiling were added before merge4 to fill missing/collapsed vertex UVs; CORRIDOR_UV_CTRL controls tiling scale, and CORRIDOR_UV_CHECKER previews the checkerboard separately. The original paper branch is preserved; model positions and face counts are outside the UV repair scope.
- UV Quick Shade can provide a default projection when no UVs exist, but it cannot be relied on to repair existing degenerate UVs. These architectural UVs tile and may exceed 0–1; they are not a non-overlapping atlas. The previously approved wallpaper and bookcase results remain protected.

---


<a id="paper-bookcase-20261205"></a>

<a id="2026-12-05墙纸间距书柜方块拓扑与独立-uv材质"></a>

## 2026-12-05: Wallpaper Spacing, Bookcase Block Topology, and Independent UVs/Materials

**Confirmed: wallpaper spacing ran in Houdini at frames 47/1; at frame 1, the bookcase's 462 quad faces, independent square UVs, and three material sets passed native checks, then were imported into Painter and actually filled with color, receiving user approval.** UE flicker checks and the complete animation/export of the new version have not yet been accepted.

Full technical retrospective: [Wallpaper and bookcase repair record](records/houdini/2026-12-05-paper-bookcase/README.md). It records the final-stage displacement and local replacement strategy, how wallpaper UVs were protected, the distinction between empty-output and triangular-face errors, successful verification of sequential AutoUpdate evaluation, and the boundaries of later checks. This record does not include local project paths, file identity metadata, or the full installation script.

Continue wallpaper/bookcase work from the currently approved result and this record; do not roll back newer local results because an older section below calls something the “latest baseline.” Historical evidence for the November 26 full merge and November 29 city/vegetation work is retained and applies within each asset's scope.

---


<a id="city-forest-20261129"></a>

<a id="2026-11-29chapter-2-窗外城市生成器与远景植被卡片ai-交接"></a>

## 2026-11-29: Chapter 2 City Generator Outside the Windows and Distant Vegetation Cards (AI Handoff)

**Status: building generation, randomized double-row arrangement, material classification, and FBX → UE static meshes were confirmed by user screenshots; tree-card generation, continuous multi-row arrangement, and the final transparency fix were confirmed by the user.** There is no acceptance evidence yet for vegetation UE import, wind animation, final rendering, or performance. This section covers independent assets outside the windows and does not replace the November 26 classroom/desk-and-chair combined baseline.

<a id="1-目标和工作分工"></a>

### 1. Goals and Division of Work

- The goal is a convincing city environment seen from inside the classroom, rather than a fully explorable city. It needs real depth in building window openings, buildings in front and rear rows, continuous green canopies, and parallax; avoid overproducing invisible areas.
- Photoshop: cut out and assemble transparent RGBA trees/tree strips. Houdini: procedural buildings, UVs, material classification, and instance/upright-card arrangement. Substance Sampler / Painter: create or refine materials as needed. UE: final PBR, lighting, alpha cutouts, and optional WPO.
- Validate with a small number of prototypes before generating variants. Preserve correct UVs and assets; do not remodel/re-unwrap for arrangement, color, or transparency.
- Runtime environment: Houdini FX 21.0.440, Python 3.11, Y up; UE uses Z up. Scripts should be complete, directly copyable Python Shell blocks; VEX runs inside the specified Wrangle. Do not confuse these execution locations.

<a id="2-工程与版本防返工"></a>

### 2. Avoiding Rework Caused by Project and Version Confusion

| Path/object | Purpose |
| --- | --- |
| `E:/building_gen.hip` | Screenshots confirmed that city and material classification work was edited here; the title alone cannot confirm the last save |
| `E:/1126/building_gen.hip` | Another version with the same name; do not assume it matches the former |
| `E:/1126/building_tree.hip` | Active HIP when vegetation succeeded this time (screenshot title); verify this path and the nodes before continuing vegetation work |
| `E:/1126/building1.fbx` | Source file for the building-group static mesh already imported into UE |
| `/obj/geo1` | Existing building network; must not be modified during vegetation work |
| `/obj/geo2` | Current vegetation generation network |
| `/img/comp1` | Imported tree-image File COP node; references a disk image, not a 3D mesh |
| `/mat/M_Forest_Tree_00` through `04` | Five existing tree materials |

Confusion between same-named HIPs on C:, the root of E:, and E:/1126 once led to the mistaken belief that material nodes were missing. Confirm the actual path with `print(hou.hipFile.path())`; check the nodes and final image, then Save As to an explicit path. Do not overwrite unknown versions or treat an unsaved or unreloaded viewport as evidence of the disk file. Original PNGs remain external dependencies; saving the HIP does not embed textures. Preserve resource paths when migrating. The latest save status has not been independently verified.

<a id="3-楼体生成几何与-uv-一起设计"></a>

### 3. Building Generation: Design Geometry and UVs Together

The four prototypes use the same type of Python SOP generation method: `building_random_A`, `building_random_B`, `building_random_C`, and `building_test`. The original `building` / `building1` are retained as references. When the user requests changes to building masses and window relationships, retain the working UV generation rules, material classification, and texture scale.

- Combine rectangular masses for the main volumes (width, depth, floor count, floor height, upper setbacks, eaves, and canopies); smaller masses form window frames, balconies, and facade details.
- Windows must be genuinely recessed relative to the facade, with balconies projecting moderately, to create real geometry with light occlusion and parallax rather than everything lying flat on the wall. Glass Wall Inset is visible in the prototypes; not all inset controls in some variants have been proven effective, so do not claim that every slider has been validated.
- Preserve the original Python UV generation rules (including UV Meters Per Tile) and material semantics such as GLASS, METAL_FRAME, STONE_WALL, and METAL_PANEL. When dimensions change, let the existing rules calculate UVs for the new geometry instead of forcing old-topology UVs onto new topology by index.
- Copying, rotating, or translating correct buildings or packed prototypes does not require re-unwrapping; handle unique baking or independent per-building painting separately if needed.
- Avoid overwriting correct UVs without justification using Normalize UV / global UV Flatten. If outer surfaces disappear in UE while inner faces remain visible, check polygon winding first; Normal SOP only handles normals and cannot replace Reverse SOP for changing face orientation. The user identified reversed building faces this time; reversing them produced a usable appearance in UE. Do not blindly apply a global Reverse to models with mixed orientations.

<a id="4-城市排列与建筑原型生成解耦"></a>

### 4. City Arrangement: Separate It from Building Prototype Generation

Verified core structure (actual node numbers depend on the HIP):

```text
building_random_A → pack1 → primitivewrangle1 ┐
building_random_B → pack2 → primitivewrangle2 ├→ merge1 → attribwrangle2
building_random_C → pack3 → primitivewrangle3 ┤       ├→ Copy to Points input 0
building_test     → pack4 → primitivewrangle4 ┘       └→ 点排列 Wrangle 的参考输入
grid1 → attribwrangle1 (Detail only once) → Copy to Points input 1
Copy to Points → CITY_COLOR_ID → CITY_UNPACK → CITY_MATERIAL_ASSIGN
               → OUT_CITY_MATERIAL → 法线／必要的朝向修正 → null → ROP FBX
```

- First Pack each building as one piece, with an integer `city_piece` (0, 1, 2, 3) on each source piece; target points use a point attribute of the same name and type. When each independent packed primitive corresponds to a single representative point, use `i@city_piece = @ptnum;` on source points or `i@city_piece = @primnum;` on primitives. Do not blindly use ambiguous primitive numbers in a Point Wrangle. Check the Geometry Spreadsheet first to confirm four distinct IDs.
- **In Copy to Points, enable Piece Attribute and enter `city_piece`.** Leaving this switch disabled was the main reason four buildings repeatedly stacked on one point and every location had the same composite building group. Screenshots confirmed that different building types were distributed correctly after enabling it. There is no need to manually Transform each prototype away from the origin.
- Generate points in Detail (only once), instead of recreating the entire arrangement for every point. Choose IDs using a random seed, multiply actual width (read from source geometry or otherwise verified) by instance scale, and accumulate half-widths + spacing to obtain center positions. When the original manual W0–W3 values were mistakenly set to small values of 0–1, they did not represent actual building widths; do not treat probability weights as metric dimensions.
- Control Seed, Max Buildings, Gap Min/Max, Empty Probability, Empty Min/Max, Z Jitter, and Scale Min/Max; randomize the two rows independently, arrange them along X, offset them front-to-back in Z, and keep Y at ground height. Ensure sorted ranges, nonnegative spacing or explicitly permitted overlap, and positive scale. The double-row result passed the user's viewport inspection.
- Only allow volumes to intersect when composite buildings are intended; a default city arrangement should not accidentally stack all prototypes at every point.

<a id="5-城市材质与-ue-输出"></a>

### 5. City Materials and UE Output

Goal: share a white lime/plaster appearance with slight color differences between buildings; assign materials consistently by building ID after copying, rather than coloring individual faces randomly. A common wall master material with a few instance colors is suitable. Classify glass and metal separately.

`CITY_COLOR_ID` establishes building color identity at the packed stage; after `CITY_UNPACK`, confirm that identity reaches the actual polygons, then assign by wall/glass/metal semantics with `CITY_MATERIAL_ASSIGN`. Preserve `shop_materialpath` and original vertex UVs. Verify attribute transfer and material slots from the actual output; viewport Cd alone does not establish working UE materials.

UE import of `building1` was confirmed, with six slots:
`City_Wall_Cool`, `City_Glass`, `City_Metal`, `City_Wall_Green`, `City_Wall_Aged`, `City_Wall_Beige`.
Some slots still used WorldGridMaterial in the screenshots; correct slots do not mean final materials are finished. FBX is only static output; there is no acceptance evidence from this round for parametric HDA import/Bake.

At the time, the UE tooltip showed Disk Size 1.187 MiB, 98,578 triangles, 213,656 vertices, 6 materials, 1 UV channel, and Nanite enabled; it also showed Nanite triangles 264,948, estimated total compressed size 7.489 MiB, and Physics Size 5.026 MiB. These statistics measure different things; 1.187 MiB cannot be treated as runtime VRAM. The same Static Mesh asset was reused around the classroom, and screenshots confirmed visible real geometry outside the windows. A VRAM warning occurred, but its root cause was not measured; further optimization should first examine actual VRAM, textures, shadows, Nanite, and collision costs rather than blindly reducing polygons. Consider disabling unnecessary collision for unreachable distant scenery.

<a id="6-植被透明贴图不是几何"></a>

### 6. Vegetation: A Transparent Texture Is Not Geometry

Photoshop was used to make a long tree-group texture, and several different single-tree RGBA PNGs were also prepared. Dragging them into Houdini creates File COPs in `/img/comp1`; these cannot connect directly to SOP Copy to Points. The correct method is to read the disk-image parameter from the COP file node (expand variables such as $HIP and check existence), create materials in /mat, generate actual upright cards, and assign the materials. Do not treat a COP image as a SOP input.

The successfully executed V1 Python Shell:
- Reads existing PNG paths from File COPs and removes duplicates; reads PNG IHDR width/height (or QImageReader) to preserve each texture's actual aspect ratio.
- Creates five `M_Forest_Tree_*` Principled materials whose color textures reference the corresponding original PNGs.
- Uses existing `/obj/geo2/grid1` (ZX ground plane; approximately 100×20, 5 rows, 13 columns in the screenshot) as the planting area, avoiding creation of a corrupted Geometry container.
- Python SOP `FOREST_GENERATOR` reads input point positions, clears its own output, and creates upright XY cards with their bottoms at Y=ground height, 5 subdivisions along Y, 0–1 vertex UVs, primitive `shop_materialpath` and `tree_id`, and point `wind_weight=v*v`. Single-card width = height × original-image aspect ratio × Width Factor; the five segments reserve vertices for later wind animation and do not mean wind has been implemented.
- Output chain: `grid1 → FOREST_GENERATOR → FOREST_NORMAL → OUT_FOREST`; the subsequent transparency repair reused `FOREST_ALPHA_FIX`. The old grid1→uvtexture1→uvquickshade1 chain is a preview branch and must not be connected as the final planting output.
- V1 randomly chooses textures, positions, and sizes from ground points, with optional crossed double cards. This may suit close views, but exposed sides, sparse trees, and overlapping planes were obvious problems for distant scenery.

<a id="7-植被-v2按实际宽度连续种树不做十字"></a>

### 7. Vegetation V2: Continuous Planting by Actual Width, Without Crossed Cards

Retain V1's verified MATERIALS, RATIOS, make_card(), and UV rules; replace only the final arrangement loop without recreating materials. Use grid1's X/Z bounds and ground Y as the reference; give each row an independent seed.

```python
# 核心排列伪代码；依赖已有 make_card / MATERIALS / RATIOS
# 在 Python SOP 内运行，不是独立 Shell 脚本
cursor = xmin
previous_width = 0.0
while cursor < xmax and counter < 500:
    idx = rng.choice(available_ids)
    h = max(0.1, height * rng.uniform(1-variation, 1+variation))
    w = max(0.1, h * RATIOS[idx] * width_factor)
    left = cursor if counter == 0 else cursor - min(previous_width, w) * overlap
    x = left + w * 0.5
    # z 由排号、row_gap 与小幅 jitter 决定
    make_card(x, ground_y + offset, z, w, h, angle, idx)
    cursor = left + w
    previous_width = w
    counter += 1
```

The excerpt above is an algorithm fragment; the original SOP must supply the initial counter, random-number generator, row number, z/angle, and so on. It cannot be pasted directly as a complete program. Use `line_rows`, `line_gap`, `line_overlap`, and `strip_only`, along with the existing `tree_seed`, `tree_height`, `tree_width`, `tree_random`, `tree_jitter`, `tree_rotation`, and `tree_offset`. V2 no longer uses the old Density / Cross Cards controls. Wide-image filtering once used RATIOS>=2; if no wide images exist it falls back to all images, so check whether the actual strip texture was imported. An enabled checkbox does not prove a full-row image is being used.

The user's final intent: continuous canopies with left/right interpenetration, 1–3 staggered front/back rows, and no crossed cards needed in the distance. Most recent test settings: 3 rows, gap 4, overlap 0.45, height 12, size variation 0.25, position jitter 0.8, rotation 0, and all five images mixed. These are starting points rather than fixed art standards. Once arrangement succeeds, fix only materials if transparency is abnormal.

<a id="8-关键-debug透明背景必须真正不遮挡最终用户确认成功"></a>

### 8. Key Debugging: Transparent Backgrounds Must Truly Stop Occluding (Final Success Confirmed by User)

Symptoms: individual trees had rectangular translucent backgrounds, and front/back cards occluded one another; one incorrect fix produced solid dark-blue rectangles, while another clipped away almost all leaves. The goal is to retain trunks/leaves while completely removing blank backgrounds so multiple rows interweave naturally, rather than making the entire image translucent.

**Actual evidence:** QImage 96×96 samples of the five PNGs had Alpha ranges of 0–255, 0–254, 0–253, 0–253, and 0–253. This confirmed transparent and highly opaque pixels, so no new cutout work was needed; these sample ranges are not pixel-by-pixel acceptance.

| Failed attempt | Lesson |
| --- | --- |
| Calling `GeometryViewportSettings.setTransparencyCutoff(0.4)` | Raised AttributeError in the user's Houdini 21.0.440; do not use nonexistent HOM APIs or call an interrupted script successful |
| Disabling `ogl_alpha_shader` and forcing gl_alphablend plus cutoff | Produced solid dark-blue backgrounds; do not use this combination again |
| Only restoring High transparency / blend | Trees appeared, but rectangles remained visible; enabling transparency blending alone does not mean background cutout is correct |
| Also assigning the original PNG to an additional Opacity Map and disabling `basecolor_useTextureAlpha` | Nearly all foliage was clipped away; RGB grayscale may have been used as a mask, so color brightness must not replace true Alpha |
| Arbitrarily creating similarly named OpenGL spare parameters | A success printout does not mean the renderer recognizes a parameter; prioritize real existing parameters and confirmed combinations |

**Final successful combination (the user explicitly said “it worked”):**

On the five existing tree materials, set only parameters that actually exist; restore the original RGBA Alpha, disable the additional opacity texture, and restore opacity factors. The most recent successful patch used the following settings, retained for reproduction (not every parameter has been proven to exist or to be individually necessary):

```python
values = {
    "basecolor_useTexture": 1,
    "basecolor_useTextureAlpha": 1,
    "opaccolor_useTexture": 0,
    "ogl_use_opacitymap": 0,
    "ogl_alpha": 1.0,
    "ogl_alpha_para": 1.0,
    "ogl_transparency": 0.0,
    "ogl_alpha_shader": 1,
    "ogl_use_alpha_transparency": 1,
    "ogl_use_diffuse_map_alpha": 1,
    "opac": 1.0,
    "ogl_alpha_cutoff": 0.15,
}
for m in hou.node("/mat").children():
    if not m.name().startswith("M_Forest_Tree_"):
        continue
    for name, value in values.items():
        p = m.parm(name)
        if p is not None:
            p.set(value)
    p = m.parmTuple("opaccolor")
    if p is not None and len(p) == 3:
        p.set((1.0, 1.0, 1.0))
    # 原成功脚本还尝试对实际存在的 alpha mode 设 mask；
    # 不支持时捕获 hou.Error，不创建新参数。
```

The existing `FOREST_ALPHA_FIX` uses a Detail Wrangle containing only `f@gl_alphacutoff = 0.15;`; it no longer writes `gl_alphablend`. Connect `FOREST_NORMAL → FOREST_ALPHA_FIX → OUT_FOREST` and disable bypass; call `useTransparency(True)` and `setTransparencyQuality(hou.viewportTransparency.Cutout)` on the viewport. Finally display OUT_FOREST and cook. **Do not call setTransparencyCutoff or enable the additional opaccolor_useTexture again.** The user confirmed this actual combination succeeded; no independent A/B test was performed on each parameter, so no single spare parameter can be presented as the root cause or a universal fix.

At the next handoff, inspect the existing successful materials first instead of automatically rerunning old patches. Set final UE materials independently: Masked, Two Sided, RGB→Base Color, Alpha→Opacity Mask; adjust Clip Value, Roughness, and Two Sided Foliage as needed, preserving the original PNGs' valid Alpha. FBX does not guarantee transfer of Houdini viewport materials; manually bind five texture materials in UE if necessary, or separately verify the HDA's unreal_material paths. WPO can use UV height or explicit wind weights to keep roots fixed while canopies sway gently; the current wind_weight does not guarantee automatic transfer into UE through FBX and needs verification. Minimize card count for distant scenery and avoid large amounts of Masked overdraw; low geometry counts do not directly imply zero rendering cost.

<a id="9-houdini-节点定义污染不要再破坏全局-geometry"></a>

### 9. Houdini Node Definition Contamination: Do Not Damage Global Geometry Again

New Object/geo nodes were found to automatically contain classroom_generator and output0, reporting Cannot delete a node inside a locked asset. Even `createNode("geo", ..., run_init_scripts=False, exact_type_name=True)` produced classroom children, proving this was not an ordinary initialization-script issue. Diagnosis showed that the current geo definition came from `otls/OPcustom.hda` in the user configuration directory, with EDITABLE False.

OPcustom.hda was backed up and the Object/geo definition was deleted; afterward, an Embedded Object geo definition, EDITABLE False, and Unable to find dialog script for geo still appeared, and geo1 in another HIP displayed Blend. **The global definition was not fully repaired; this was not a successful solution.** Do not continue blindly destroying / uninstalling embedded definitions or entire asset libraries, and do not delete the classroom to generate trees. Retain the backup. If repair becomes necessary, first separately back up affected HIPs and HDA libraries, inspect all definitions with the same name plus existing instances and dependencies, and validate native geo in an isolated test session before migrating. Correct custom types must use independent namespace/name values (such as classroom_generator::1.0), not override Object/geo.

The actual workaround used that day: create SOPs directly in the existing editable `/obj/geo2`, without creating another Geometry Object, preserving /obj/geo1 and the classroom network. The user's successful tree-card generation proves this local workflow works, not that the global HDA environment has recovered.

<a id="10-后续-ai-工作协议与验收顺序"></a>

### 10. Subsequent AI Working Protocol and Acceptance Order

1. Read this section first, and confirm the current full HIP path and whether the nodes exist; clarify or read the current state first instead of guessing from old filenames. Preserve existing successful parts.
2. Troubleshoot by layer: shape/face orientation → UV → material classification/Alpha → arrangement → FBX/HDA → actual UE image. Repair only the faulty layer; avoid rewriting geometry to fix transparency.
3. Scripts must be independent, copyable, and limited to specified paths, with parameter types and versions checked in advance. Reuse existing nodes where possible and back up old code and connections; do not depend on memory variables from the previous Shell block. Report actual parameters set and missing items rather than printing only DONE.
4. Asset acceptance should inspect materials, front/back occlusion, moving viewpoints, and silhouettes in the target shot. The buildings are now in UE, and tree cards have been confirmed by the user in Houdini; final UE vegetation materials/wind, HDA packaging, and overall performance still need separate acceptance. Without independent on-machine reading of the current HIP, source PNGs, or UE project, this text relies on user screenshots, Shell output, and user confirmation.
5. Both distant-scenery tools should be reusable, but this round first serves Chapter 2's visible scene; do not expand temporary background needs into complete city/forest simulation. Technology serves the art.

---


<a id="word-20261214-walls"></a>

## Word process images: walls, openings, and parameter interfaces

These images were extracted directly from my uploaded Word document on 2026-12-14 to illustrate related production stages. The document contains no individual captions; grouping follows visible content. Production dates and versions are unconfirmed, so these screenshots do not certify a particular version discussed below. Original pixels and file bytes are preserved; small-text clarity is limited by the embedded source images.

[All 29 images and source index](records/project/2026-12-14-word-process-images/README.md)

![IMG001 | HDA creation dialog and asset node](../../records/project/2026-12-14-word-process-images/images/img001-3fa0a2d7d7e8.png)

**IMG001｜HDA creation dialog and asset node** · 564 × 495 px

![IMG010 | Color-coded wall segments](../../records/project/2026-12-14-word-process-images/images/img010-f4d12a073dde.png)

**IMG010｜Color-coded wall segments** · 665 × 339 px

![IMG011 | Room enclosure and doorway geometry](../../records/project/2026-12-14-word-process-images/images/img011-de1660787a8a.png)

**IMG011｜Room enclosure and doorway geometry** · 586 × 310 px

![IMG012 | Door element and separated wall segments](../../records/project/2026-12-14-word-process-images/images/img012-b8dfb64bd1e0.png)

**IMG012｜Door element and separated wall segments** · 468 × 260 px

![IMG013 | Doorway wall and node network](../../records/project/2026-12-14-word-process-images/images/img013-27cad6f93ba1.png)

**IMG013｜Doorway wall and node network** · 655 × 329 px

[![IMG015 | Window openings and parameter-editing interface](../../assets/previews/site/8ed64082be66ea62.webp)](https://github.com/Linn-Qi/ue-devlog/blob/main/records/project/2026-12-14-word-process-images/images/img015-555e6f960da4.png?raw=true)

**IMG015｜Window openings and parameter-editing interface** · 677 × 386 px

![IMG016 | Window-wall code editor and geometry preview](../../records/project/2026-12-14-word-process-images/images/img016-514ab6b9eabd.png)

**IMG016｜Window-wall code editor and geometry preview** · 541 × 382 px

![IMG018 | Window walls and room structure preview](../../records/project/2026-12-14-word-process-images/images/img018-5850b59089aa.png)

**IMG018｜Window walls and room structure preview** · 458 × 237 px

![IMG008 | Interface editing for Houdini door-control parameters](../../records/project/2026-12-14-word-process-images/images/img008-afd872934cfb.png)

**IMG008｜Interface editing for Houdini door-control parameters** · 520 × 436 px

![IMG009 | Room-wall and doorway modeling preview in Houdini](../../records/project/2026-12-14-word-process-images/images/img009-897215cb40e8.png)

**IMG009｜Room-wall and doorway modeling preview in Houdini** · 578 × 414 px

---

<a id="project-overview"></a>

## Project Overview

<a id="教室真实世界--异化世界"></a>

### Classroom: Real World → Transformed World

Updated: 2026-11-26 (Beijing time; this session's record). This document also serves as a technical handoff for subsequent Codex work.

**Latest combined baseline: `E:/1126/1126.hip`.** On 2026-11-26, the user-specified `tableright` desk-and-chair asset was fully merged while preserving the correct classroom; after actually opening the result, the user confirmed that the desk/chair and classroom forms were very close to the intended result. Sources, per-node records, executed scripts, and constraints to prevent rework are in the [1126 successful merge record](#baseline-1126-merged-20261126). The earlier classroom-only 40-frame export and SP/UE success remain a separate [November 25 historical record](#room-uv-animation-20261125), not new evidence of a full-range export from this combined file.

The goal is a continuous shot in Unreal Engine transforming a real classroom into a distorted classroom. The user has chosen two visual references: a normal classroom and the transformed state of the same space. Subsequent models, materials, animation, lighting, HDRI, and programs all serve those two target images.

- Preserve the established main camera, composition, and principal transformation motion; do not arbitrarily remake the layout for UV repair.
- The user planned to **submit on 2026-11-27**; prioritize visible parts of the shot and a verifiable finished sequence.
- The user confirmed that the Houdini → Substance 3D Painter (SP) → UE production chain works; HDRI is ready.
- There is a working process for AI + Python model generation and broken-face handling. Completion of these workflows comes from user feedback, not from the author rerunning validation in UE.

<a id="当前决策两套独立资产"></a>

### Current Decision: Two Independent Assets

| Version | Count and purpose | Current requirement |
| --- | --- | --- |
| Normal-world static version | 5×5 desks + 5×5 chairs, i.e. 25 desks and 25 chairs | First validate static meshes and materials; no Alembic required |
| Transformed-world animated version | Preserve the established composition and motion; the historical version had 25 desks and 20 chairs, with chairs changed to 4×5 for composition | Keep independent; confirm representative frames, then validate all 40 frames |

This is a production decision and **does not mean both final assets have been made, exported, and accepted**.

The two models may have different topology, but object positions, poses, counts, materials, and lighting continuity must be checked at the switch. Camera movement or occlusion can help the transition; they do not guarantee that count differences will be invisible. Leave Blueprint trigger/visibility switching logic until after asset and animation validation.

When creating the static version, isolate the source branch and check absolute path references in parameters; copied nodes do not guarantee independent expression references. Do not modify the animated version's Grid directly to make the static version.

<a id="baseline-1126-merged-20261126"></a>

<a id="2026-11-261126-桌椅与教室完整合并用户确认接近理想效果"></a>

## 2026-11-26: Full Merge of 1126 Desks/Chairs and Classroom, Confirmed by the User as Close to Ideal

> **Latest combined baseline for subsequent production: `E:/1126/1126.hip`.** The user actually opened this path and showed desks/chairs and the classroom together at Houdini frame 20, explicitly describing it as “the first desk/chair form and classroom form that are very close to perfect,” and requested a complete record of this successful method to prevent rollback and rework.
>
> **This section takes priority over the “current baseline/next steps” descriptions of older versions below.** Old `1124`, `ROOM_DIRECT_UV_*`, and failed patches are retained only as historical, algorithmic, and diagnostic references; they must not overwrite this baseline again without a basis in the current task.

<a id="1-唯一工作文件与两个受保护的正确源"></a>

### 1. The Sole Working File and Two Protected Correct Sources

| Path | Role in this round | Subsequent constraint |
| --- | --- | --- |
| `E:/1126/tableright.hip` | User-designated correct source for desks/chairs; its entire `/obj/other` was used, including desks/chairs, books/paper/pens, UV caches, and original animation | Keep the source file unchanged; do not overwrite it to reorganize or repair another part |
| `E:/1126/wallright.hip` | User-designated correct classroom/wall source | Keep the source file unchanged; it was not uploaded separately this round, so do not claim to have read that independent file |
| `E:/1126/1126.hip`, before merging | The user explicitly said it was a direct copy of `wallright.hip`; actually uploaded, read, and used as the classroom base | The only official working file authorized for replacement this round |
| **`E:/1126/1126.hip`, after merging** | **Preserves the classroom and all other contents of this base, with the complete `/obj/other` from `tableright` substituted** | **Continue production from this combined baseline, limiting changes to the authorization for each task** |
| `E:/1126/_merge_rollback/1126.hip` | A pre-merge rollback file retained by the script | **This is not the merged result; do not use it to inspect success or continue production** |

The uploads were `1126.7z.001`–`.004` and `tableright.7z.001`–`.005`. Join volumes in numeric order before extraction. The user created `E:/1126` to end the earlier version confusion; do not automatically reference an old numbered file under `E:/1120` as this round's recovery source again.

<a id="2-本次真正做了什么"></a>

### 2. What Was Actually Done This Time

This was a **file merge preserving the complete desk-and-chair asset**. It did not rebuild a UV algorithm, recalculate chairs with the wall algorithm, or change models, animation, reduction, subdivision, or UV scale to pass checks.

Both HIPs are parseable `070707` odc CPIO archives. The defined replacement scope was records whose names begin with `obj/other.` or `obj/other/`. The former includes the object's own parameters and network information; the latter includes all descendants, wiring, keyframes, caches, and display/render flags. Other objects such as `other2` must not be matched accidentally.

1. Compute full SHA-256 hashes for the uploads to confirm versions and multi-volume extraction results.
2. Check cross-asset dependencies: all material records from `tableright` exist in the base and are byte-for-byte identical; the referenced `/obj/cam1` content is identical; embedded node definitions have compatible content, with differences involving container date/index metadata. No new external resource dependencies were introduced.
3. Transplant the complete `/obj/other` archive records, including actual Stash geometry in `UV_VERIFIED_REFERENCE_1124`. Preserve the positions of the original archive's two dependency-loading blocks instead of arbitrarily moving all child nodes to the file header.
4. Outside this scope, every record uses the original pre-merge `1126` bytes; `classroom_generator`, `geo1`, cameras, materials, scene settings, and other objects were not replaced.
5. Finish writing into a temporary file, verify the whole result's hash and the source of every record, and confirm original input file hashes remain unchanged; independently verify archive readability with libarchive, then create the final compressed package and pass extraction CRC checks.
6. The independent local script given to the user was also run against the actual uploaded files and produced the same result; a repeat run recognizes the merged hash and exits immediately. The code only reads/writes files and verifies them; it does not start UV unwrapping, full-frame cooking, or export.

**This fixed byte range must not be treated as a general Houdini merge API.** The archive layout and script offsets apply only to the two exact input hashes below. Different HIPs, files resaved by Houdini, or changed node definitions require fresh parsing and verification of boundaries and dependencies; do not remove hash checks to “force continuation.” Where native node operations are required, use Houdini APIs appropriate to that file and revalidate the protected scope.

<a id="3-文件身份和实际验证结果"></a>

### 3. File Identity and Actual Validation Results

| File identity | Bytes | SHA-256 |
| --- | ---: | --- |
| Uploaded `1126.hip`, base with the correct classroom | 417,487,984 | `aa3c8d64c79c8e3e45dd095e6dc4b6215cfb30912df50c05a55cd0d5c5f7efa5` |
| Uploaded `tableright.hip`, source with the correct desks/chairs | 540,938,171 | `fba1ccd9ab7e334ccca2c632ccd3613a3a20274893aa8aaa405b56be4af81835` |
| Combined `1126.hip` generated offline | 549,322,663 | `714d5ba42c2732807220de570ec520f671a30ca7b35837656d47c830ff491c80` |

- The **1,966 original records** for `/obj/other` match `tableright`; the other **1,715 records (including the archive end marker)** match the base.
- The merged archive contains **3,680 content records** plus one end marker. Offline inventory counted **762 nodes**: **429** in the desk-and-chair scope including its root object, **274** in the classroom scope including its root object, and the remainder in materials, cameras, and other networks.
- Houdini was not run during local analysis. Native opening and the final frame 20 image were confirmed by screenshots from the user's machine and explicit feedback; the earlier `3/3 完成` indicated only that file writing and verification passed.
- These hashes identify the exact inputs and offline-generated file from this round. Normal Houdini saving may change timestamps, UI state, and archive bytes; a changed hash alone does not prove UV damage.

The reviewable archive is in [`records/houdini/2026-11-26-1126-merge/`](../../records/houdini/2026-11-26-1126-merge/): `manifest.json` stores evidence and scope; `node_snapshot.json` stores per-node types, connections, flags, and fingerprints of parameter/keyframe records; `combine_local.py` stores the independent script actually executed this time. The archive contains neither the large HIPs nor external FBXs and is not a full asset backup; without the exact source files, it cannot be used as input to reconstruct all geometry.

<a id="4-桌椅成功版本的关键实接线"></a>

### 4. Key Actual Connections in the Successful Desk-and-Chair Version

The following connections were read directly from the merged HIP, not inferred from node names:

```text
/obj/other/merge4（原动态桌椅模型）
  ↓ input 0
DESK_FINAL_UV_ON_ANIMATED_DESKS（Attribute Copy）
  ↑ input 1 = UV_VERIFIED_REFERENCE_1124（已保存几何的 Stash）
  ↓
DESK_FINAL_divide2 → DESK_FINAL_edit4
  ├─ DESK_FINAL_REDUCE_REST（Timeshift）
  ↓ input 0                     ↓ input 1
DESK_FINAL_polyreduce3
  ↓
DESK_FINAL_REPLACE_DESKS_ONLY ← DESK_FINAL_KEEP_ORIGINAL_BOOKS_AND_PENS
                               ↑ input 0 = merge1
  ├─ uvquickshade1（检查预览）
  └─ divide1 → polyreduce1 → clean1 → pack3 → rop_alembic1
```

The preserved books/paper/pens branch comes directly from `merge1` and does not pass through the old whole-scene `attribcopy1`'s erroneous UV overwrite again. This connection must remain protected. Input 0 of `DESK_FINAL_REPLACE_DESKS_ONLY` is the result preserving books/paper/pens; input 1 is the reduced result of the repaired desks/chairs.

`UV_VERIFIED_REFERENCE_1124` is a real Stash, with geometry stored in the `.parm`'s `geometry:` encoding; its parameter record is approximately 131.8 MB. The absence of a same-named `.data` file does not mean it lacks a cache. Old `DESK_FINAL_ORIGINAL_UV_LOCKED`, `DESK_FINAL_UV_LOCKED`, `WOOD_DENSITY_FIXED_UV`, `IRON_DENSITY_FIXED_UV`, and `IRON_TINY_AREA_FIXED_UV` were also preserved with the complete network; old rollback references were not deleted to shrink the project this time.

The archive still contains old `uvautoseam`, `uvflatten`, and `uvlayout` nodes; that does not mean the current official chain necessarily unwraps every frame. Check actual dependencies, hard locks/caches, and display/export flags first; do not delete nodes in bulk by name or rewrite the successful main chain merely because they exist.

<a id="5-教室成功链继续保持原样"></a>

### 5. The Successful Classroom Chain Remains Unchanged

```text
/obj/classroom_generator/geo1/merge4
  ↓ input 0
ROOM_UV_ANIM_INPUT
  ↑ input 1 = ROOM_ALL_UV_20261124_234637_284042（Stash）
  ↓
ROOM_UV_TAG_AS_TEXTURE
  ↓ 原翻面检查／修正、transform6
subdivide1 → DETAIL_SUBDIVIDE_2 → normal1 → bend3
  ↓
merge14 → divide1 → divide2
                       ↑ input 1 = timeshift1
  ↓
polyreduce1 → clean4 → ROOM_UV_ANIM_MATERIALS → ROOM_UV_ANIM_OUT
  ├─ ROOM_UV_ANIM_CHECK
  └─ pack1 → rop_alembic1
```

This main chain and all classroom parameters come from the uploaded pre-merge `1126`; the classroom was neither rewired nor recalculated this time. The principle of establishing correct static UVs on a low-poly source, saving them, and passing them along the original subdivision and animation is explained in the November 25 record below; that historical filename must not become an instruction to overwrite the current classroom again.

<a id="6-仍需保留的外部资源与查看设置"></a>

### 6. External Resources and Viewing Settings That Still Must Be Preserved

Resource paths saved in the desk-and-chair network include:

- `E:/small/Book_3_Books_Set1_0.FBX`
- `E:/small/stationery_supplies_pencil_new_b.FBX`
- `E:/uv_checker_dense.png`
- The camera-avoidance script references `/obj/cam1` and `/obj/other`.

These references match between the two inputs; no resources were rewritten or moved this round. Verify their existence when migrating the complete asset; do not claim that the HIP embeds all FBXs and textures.

The original `texture_s = (1, 240, 1)` parameter in `uvquickshade1` was inherited intact with all other parameters; this texture scale was not added this time. Historical ROPs also retain `E:/1120/animation2` and a very short export range; **no new export was executed this time, and paths or frame ranges were not changed on that basis**. Future exports must be independently checked against the user's current shot requirements.

<a id="7-文件已合并不等于窗口已加载本次实际发生的误会"></a>

### 7. A Merged File Does Not Mean the Window Has Loaded It: The Misunderstanding That Actually Occurred

After the file-level script wrote to disk, the already-open Houdini scene still held its old in-memory state. The user's first screenshot showed `3/3 完成`, but there was no evidence that the result file had been reloaded; another repair patch must not be run on the basis of the old viewport.

The user then actually opened `E:/1126/_merge_rollback/1126.hip`. The title bar clearly showed the rollback directory, and the viewport still had the old problem. Identical names for the backup and official file can cause confusion; delivery naming and instructions should improve here, without blaming the user or treating the rollback file's image as evidence that the new merge failed.

Finally, the file was opened through its explicit path:

```python
import hou
hou.hipFile.load(r"E:/1126/1126.hip")
```

If a save prompt appears, discard the old scene's unsaved state to prevent old in-memory content from overwriting the official file. The user subsequently showed the correct title bar and explicitly approved the combined forms. Always confirm the complete `hou.hipFile.path()` path in future; a basename alone is insufficient to identify a same-named version. `HIPFILE`/`HIPNAME` saved inside the uploaded base may still be `wallright`; do not infer the actual opened path from those historical save variables.

If a new backup is needed later, use a separate rollback directory and a clear `BEFORE_...` name, and give the user one explicit official working path; do not create dozens of top-level timestamp variants. **The existing rollback path from this round is listed in the table; do not move or delete user files without authorization just to organize them.**

<a id="8-后续操作约束与证据边界"></a>

### 8. Constraints for Later Operations and Evidence Boundaries

1. Read this section first, then verify the actual current project; start from the combined baseline explicitly approved by the current user, without substituting an older version or failed backup.
2. Leave the parts the user has confirmed correct unchanged. Limit modifications separately for desks, chairs, books, and walls; touching another part to fix one part requires an explicit basis in the current task.
3. When merging correct assets, preserve the actual nodes, parameters, keyframes, UV caches, original animation, materials, and external references directly, without unrelated whole-scene reprojection, unwrapping, reduction, or animation reconstruction.
4. When geometry mapping is truly necessary, first verify component and per-face corner correspondence; do not blindly copy internal vertex arrays just because point/face counts match, or gamble on nearest points.
5. Reduce repeated UV computation with caches and static references. Start with checks that resolve the specific issue; do not default to asking the user to repeatedly start Houdini, force-cook all frames, or export large ABCs to prove a file merge.
6. Protect the original working file on failure; validate scripts, protected scope, dependencies, and repeated-run behavior against the actual inputs before delivery. Supply independent, directly copyable Shell code without dependencies on old temporary Shell variables.
7. `DONE`, `3/3`, hashes, archive readability, and one preview screenshot are different levels of evidence. Until actual opening and user confirmation, disk verification must not be called visual acceptance.
8. Current acceptance is the user's explicit positive feedback on the combined forms at frame 20. **There is no new automated acceptance of all 240 frames/the complete sequence, UV quality on every book face and every desk/chair leg, or post-merge SP, UE, or ABC exports.** The historical classroom 40-frame success below remains historical fact and cannot be reused as new export evidence for this entire merged version.
9. `other` still has a yellow warning icon in the current screenshot; the specific warning text has not been read, so do not infer its cause or arbitrarily alter the user-approved network to remove the icon.

This round only added technical memory and review materials; it did not continue modifying the user's HIP, nodes, UVs, or animation. If the user identifies a specific defect later, repair it locally from this baseline while preserving the remaining approved parts.


<a id="room-uv-animation-20261125"></a>

<a id="2026-11-25教室本体的正确-uv-接回原动画完整导出成功"></a>

## 2026-11-25: Correct Classroom UVs Reconnected to the Original Animation, with Successful Full Export

> **Successful classroom-only baseline at the time, 2026-11-25: `E:/1120/ROOM_DIRECT_UV_20261125_004415_787159.hip`.** The current combined working file is defined in the [1126 success record](#baseline-1126-merged-20261126).
>
> This work concerned `/obj/classroom_generator/geo1`, not desk-and-chair repair under `/obj/other`. Correct static UVs already existed; the final task was to write them to the original animated mesh with the correct correspondence and remove old UV processing that would overwrite them. Preserve the original subdivision, deformation, and animation controls; do not copy another animation system for continued production.

<a id="1-已经确认的结果以及证据范围"></a>

### 1. Confirmed Results and Scope of Evidence

| Item | Result/evidence this round |
| --- | --- |
| Correct source UVs | Actual geometry of two Stashes was decoded from the user-uploaded HIP; walls had recognizable large faces, strips, and door/window-opening layouts |
| Animation attachment in Houdini | The user showed the resting state and distorted state at frame 46, with the checkerboard deforming along with the original classroom animation; the user confirmed this attempt was correct |
| Full-sequence export | User's actual test feedback: **40 frames in total, file over 4 GB, export completed in over ten minutes** |
| SP | The user opened the exported classroom; the Texture Set list had `ROOM_*` classifications, and input UVs were visible |
| UE | The user's latest screenshot showed walls with materials, floor, curtains, light fixtures, and other elements in the distorted bent state, and the user explicitly confirmed the result was correct |
| Automatic material script | Painter base-material trial code was supplied separately afterward; there is no feedback that it ran successfully, so it is not evidence for this UV success |

This result actually completed export and received SP/UE image feedback. It was not just preview-node creation or a DONE printout. At the same time, **there was no automated per-face acceptance across all 40 frames for zero overlap, zero out-of-bounds UVs, and zero stretching**; the final code only prints out-of-bounds corner counts and does not automatically block export when the count is nonzero.

40 is the total frame count reported by the user, not confirmation that the export range was necessarily `1–40`; exact start/end frames, frame rate, and ABC filename were not reported. Frame 46 is preview evidence and does not authorize setting the animation end to 46, 48, or the timeline default of 240.

The analysis side read and unpacked the HIP, node parameters, keyframes, and saved geometry, and tested the data correspondence logic; Houdini 21 was not launched on the analysis machine. Actual cooking, export, and SP/UE images were confirmed by runs and feedback on the user's machine.

<a id="2-文件档案哪些能作为基线哪些已经废弃"></a>

### 2. File Archive: Valid Baselines and Abandoned Versions

| File/data | Purpose and status |
| --- | --- |
| `E:/1120/1124.hip` | One of the initial projects; do not overwrite the sole original project with a new result |
| `1124_BEFORE_EXPORT_CHECK_20261124_170931_622594.hip` | Early archive for this classroom export and UV investigation |
| `E:/1120/ROOM_UV_SOURCE_20261124_225735.json` | Low-poly source diagnostic data exported from `merge4`: points, point order per face, UVs, groups, and some attributes |
| `ROOM_UV_PREVIEW_20261124_233142_413254.hip` | First saved low-poly UV/material preview |
| `ROOM_ALL_UV_PREVIEW_20261124_234637_284042.hip` | Static UV preview extended to all classroom material classifications; not an animated export result |
| `ROOM_UV_ANIMATION_20261125_000554_929626.hip` | Previously created a copied-animation branch carrying `uv_room_saved`; approach abandoned |
| `ROOM_UV_INSET_20261125_001817_905972.hip` | Previously shrank all UVs uniformly to pass the range check; isolated wall UVs were still scrambled during transfer; **not a successful version** |
| `ROOM_UV_INSET_20261125_001817_905972.7z.001`–`.004` | Four volumes re-uploaded by the user; the contained HIP was actually reread, rather than guessing from screenshots |
| `ROOM_BEFORE_DIRECT_UV_20261125_004415_787159.hip` | Automatic backup before the successful rewiring |
| **`ROOM_DIRECT_UV_20261125_004415_787159.hip`** | **Successfully saved-as file from this round; the original animation chain directly uses correct UVs** |

Join the four volumes in filename order `.001 → .004`, then extract. The resulting HIP capturing the failure state was 417,649,920 bytes; do not join volumes by upload-directory UUID order. Offline reading found 3,783 HIP archive records. The two Stashes' geometry is stored in `geometry:` encoded values in `.parm`; absence of same-named `.data` files does not mean they have no saved geometry.

The successful project saves both the Stashes containing correct UVs and the node scripts actually used. **Normal opening, playback, and export do not depend on old temporary Python Shell variables or the source JSON above.** Retain the source JSON and old projects for diagnosis and reconstruction; they are not required inputs that must be reread every time the successful project opens.

<a id="3-工程实际长什么样"></a>

### 3. What the Project Actually Looks Like

```text
/obj
├─ other
│  └─ 桌椅、书本、纸笔与此前 DESK_FINAL_* UV 修复
└─ classroom_generator
   └─ geo1
      ├─ 墙／地／顶、门窗、百叶、窗帘、灯具、空调、暖气
      ├─ 黑板、公告板、书架、书本纸张、管线等生成分支
      ├─ merge4                         # 教室本体源合并，含多类物体
      ├─ 原翻面修正、细分、法线、bend3 动画与后处理
      ├─ ROOM_UV_SOURCE_PREVIEW         # 已保存的第一份正确静态 UV
      └─ ROOM_ALL_UV_20261124_234637_284042
                                         # 最终采用的整套正确 UV 源 Stash
```

Both networks have common names such as `merge4` and `polyreduce1`. Scripts must use full paths to avoid connecting the classroom repair to the desk-and-chair network.

Correct reference geometry read from the re-uploaded HIP:

| Points | Faces | Face corners/vertices | UV |
| ---: | ---: | ---: | --- |
| 14,780 | 20,443 | 72,611 | vertex `uv`, 3 float components per face corner |

`ROOM_Walls` corresponds to 245 source faces. This count belongs only to the low-poly reference; the final model gains faces after subdivision, triangulation, and reduction, so a final wall count other than 245 does not prove duplicate generation.

<a id="两级细分是原造型动画的一部分"></a>

#### The Two Subdivision Levels Are Part of the Original Form/Animation

The version actually read includes:

```text
subdivide1
  algorithm = osdbilinear
  iterations = 3
  group = * ^WIRE_FITTING ^TIED_CURTAIN_CLOTH ^TIED_CURTAIN_BAND
          ^MAT_PAPER ^MAT_BOOK_COVER ^Ceiling ^Heater

DETAIL_SUBDIVIDE_2
  algorithm = osdbilinear
  iterations = 2
  group = WIRE_FITTING TIED_CURTAIN_CLOTH TIED_CURTAIN_BAND
          MAT_PAPER MAT_BOOK_COVER Ceiling Heater
```

The walls need these subdivisions to support distortion. The successful repair did not lower these two levels or set every object to one common level. Historical screenshots showed approximately 1,275,536 quads becoming approximately 2,551,072 triangles after Divide; those are screenshot counts from that version, not uniform face counts for every frame of the successful version.

<a id="4-先得到正确的静态展开"></a>

### 4. First Obtain a Correct Static Unwrap

Goals for a correct unwrap: large planar faces should reveal their structure; door/window openings in walls remain; strips are continuous; each material set is reasonably packed into 0–1 with margins and no accidental overlap; curved surfaces and small parts are not forced into rectangles.

This round performed the following on the low-poly `merge4` source, without running UV Layout on the million-face animation every frame:

1. Distinguish walls, floor, ceiling, wood, metal, paper, books, fabric, and other elements using existing semantic groups.
2. For hard surfaces such as walls/floor/ceiling lacking valid UVs, project using consistent planar references and organize coplanar, non-overlapping faces into readable charts; preserve wall openings.
3. Retain existing continuous UVs on paper, books, curtains, and similar parts where possible; organize other hard surfaces by plane in the complete static preview. Preserve the already completed wall unwrap.
4. Adjust chart density by surface area and pack charts. The static script uses deterministic packing with fixed orientations, placing each material set independently into 0–1, with approximately 4 pixels of margin on each side at 2048 resolution.
5. Check finite values, valid UV area, and range, and verify that source point-position bytes match before and after writing UVs. Use float64 for small-area calculations to avoid false judgments from float32 subtractive cancellation.
6. Save actual geometry and UVs in Stashes rather than retaining only Shell arrays. Inspect walls and other classifications separately, then save the preview HIP.

The initial static packing algorithm was checked offline for validity and overlap across all 20,443 faces; the complete hard-surface set was subsequently reorganized, so the initial checks cannot automatically prove the final reduced animation result. The correct wall Stash in the re-upload was actually decoded, plotted, and inspected, confirming that the earlier successful large-face layout remained.

<a id="15-个材质集与-uv-空间"></a>

#### 15 Material Sets and UV Space

| Final classification | Main original groups/purpose |
| --- | --- |
| `ROOM_Walls` | `Wall__` |
| `ROOM_Floor` | `FLOOR` |
| `ROOM_Ceiling` | Structural parts of `Ceiling`; lights classified separately |
| `ROOM_Windows` | `Window`, `BLINDS`, and 18 verified unclassified windowsill faces |
| `ROOM_Wood` | `MAT_WOOD`, `BLACKBOARD_WOOD`, `DOOR_WOOD` |
| `ROOM_Metal` | Radiators, door metal, frames, pipes and clamps, thumbtacks, conduit fittings, speaker metal, etc. |
| `ROOM_Fixtures` | `AC`, speaker bodies and grilles |
| `ROOM_Glass` | `DOOR_GLASS` |
| `ROOM_Blackboard` | Groups for blackboard back/surface, chalk, and felt |
| `ROOM_DisplayBoard` | `MAT_BOARD` |
| `ROOM_Paper` | `MAT_PAPER`, `MAT_POSTER` |
| `ROOM_Books` | `MAT_BOOK_COVER` |
| `ROOM_Tape` | `MAT_TAPE` |
| `ROOM_Curtain` | `TIED_CURTAIN_CLOTH`, `TIED_CURTAIN_BAND` |
| `ROOM_Lights` | `light`, `zhao`; previously overlapped with the Ceiling group, explicitly separated during classification |

Each material set independently uses its own 0–1 region. Thus, showing the whole room's UVs at once stacks different material sets on one canvas; this does not imply incorrect overlap within one material set. **However, this round did encounter large triangles crossing charts and wildly stretched checkerboards even with walls shown alone. That was an actual failure and cannot be explained as “just stacking.”**

Likewise, triangular geometry does not mean fragmented UV islands for every triangle; internal triangulation lines within connected charts are normal. Inspect chart boundaries, continuity, openings, and the checkerboard on the model rather than merely counting internal lines.

<a id="5-原始错误链与真正的覆盖点"></a>

### 5. The Original Faulty Chain and the Actual Overwrite Point

```text
merge4
→ BOARD_WIRE_FACE_CHECK
→ BOARD_WIRE_FACE_FIX
→ SPEAKER_FACE_FIX
→ transform6
→ subdivide1 → DETAIL_SUBDIVIDE_2
→ normal1 → bend3 → merge14
→ divide1
→ uv_SP_FIX                 # 在动画后重新写 uv
→ divide2
→ polyreduce1 → clean4 → pack1 → rop_alembic1

divide1
→ timeshift1（frame = $F，并未冻结第 1 帧）
→ uvautoseam1 → uvflatten1 → uvlayout2
→ attribcopy1 的 input 1

uv_SP_FIX → attribcopy1 的 input 0
attribcopy1 → divide2 的 input 1（参考几何）
```

The second input of `divide2` is not a disposable junk connection. SideFX Divide supports a reference-geometry input for convexity decisions, using its point positions; `timeshift1` in this file retains `$F` time semantics, and the old seam, flatten, and layout stages operate only on `uv`. Finally this positional reference was connected directly to `timeshift1`, removing intermediate old UV-layout dependencies while preserving the reference's purpose.

In the archive, `attribcopy1` has `copydata` off and `copyp` on. Do not assume that it correctly copies UVs merely from its name, and do not copy this reference-input rewiring into other projects blindly; first verify whether that project's second input changes positions or topology.

<a id="6-最终成功接线正确-uv-直接进入原动画"></a>

### 6. Final Successful Connections: Correct UVs Directly Enter the Original Animation

```text
merge4（原来的、可随时间更新的模型输入）
  ↓ input 0
ROOM_UV_ANIM_INPUT
  ↑ input 1 = ROOM_ALL_UV_20261124_234637_284042（正确 UV Stash）
  │ 只按对应面角写正式 vertex uv，不从 Stash 复制 P
  ↓
ROOM_UV_TAG_AS_TEXTURE
  │ setattribtypeinfo(0, "vertex", "uv", "texturecoord")
  ↓
BOARD_WIRE_FACE_CHECK → BOARD_WIRE_FACE_FIX → SPEAKER_FACE_FIX
  ↓
transform6 → subdivide1 → DETAIL_SUBDIVIDE_2 → normal1
  ↓
bend3（原节点、原关键帧、原控制器）→ merge14 → divide1
  ↓
divide2（input 0 = divide1；input 1 = 原 timeshift1）
  ↓
polyreduce1（原参数，seamattribs = * ^N）→ clean4
  ↓
ROOM_UV_ANIM_MATERIALS（按传下来的 15 类分配材质）
  ↓
ROOM_UV_ANIM_OUT（校验正式 UV、清理最终属性和分组；不重排、不缩放）
  ├─ ROOM_UV_ANIM_CHECK（仅棋盘格预览）
  └─ pack1 → rop_alembic1（原正式导出）
```

The `ROOM_UV_ANIM_*` names are historical; the retained nodes now only assist UVs, materials, and checks, and **do not mean a copied animation system is still in use**. The original `bend3` remains active, so future edits to the original controllers and keyframes can propagate along the same main chain.

During successful installation, before/after comparisons used raw original parameter values and serialized keyframes to verify that transforms, both subdivision levels, normals, Bend, both Divides, PolyReduce, and Clean were not rewritten. The UV-copy stage also verified that source `P` bytes remained unchanged.

**What is preserved here is the original nodes, parameters, and animation controls, not a promise that every point and face of the final mesh is byte-identical.** PolyReduce considers UV seams; after switching to correct UVs, even with the reduction retention still at 76.7%, triangle-merging choices may change. Per-frame reduction may also change topology, requiring checks against the animation and final export.

<a id="正确的-uv-复制单位是面局部面角"></a>

#### The Correct UV Copying Unit Is “Face + Local Face Corner”

```python
target = g.findVertexAttrib("uv")
reference = r.findVertexAttrib("uv")
for dst_prim, ref_prim in zip(g.prims(), r.prims()):
    dst_vertices = dst_prim.vertices()
    ref_vertices = ref_prim.vertices()
    # 实际脚本在写入前检查每面点数、逐面点序和零件顺序。
    for dst_vertex, ref_vertex in zip(dst_vertices, ref_vertices):
        dst_vertex.setAttribValue(target, ref_vertex.attribValue(reference))
```

Identical point counts, face counts, and even point order per face do not by themselves guarantee identical internal linear vertex storage order in two geometry details. The previous direct copying of entire UV byte arrays across details checked topology but lacked this guarantee. This round switched to explicit face-corner correspondence and tested with the saved 72,611 reference corners that copying remains correct when internal linear storage is shuffled.

This removes an unsafe assumption; **it does not prove that assumption was the sole cause of all damage in the actual scene**. The successful version also corrected seam protection for the official UVs, overwrites from old unwrapping, and old layout dependencies.

If the source model, copy count, face order, Boolean, or dynamically generated faces change later, recheck the correspondence. The script stops when topology or component order does not match; it does not blindly map nearest points or replace animated positions with positions from the static Stash.

<a id="分组与材质的保留顺序"></a>

#### Order for Preserving Groups and Materials

Preserve original groups in the source UV-copy node and additionally transfer the correct reference's `ROOM_*` classifications. Subdivision, reversal, and animation still use the original groups, so do not delete them early. Only after all geometry processing is complete should the final output remove old groups, retain the 15 classifications, and standardize `material_name` and `shop_materialpath`.

Remove old `unreal_material` and `material_id` from the final output to avoid conflicts between stale material identifiers and new classifications; do not delete original material nodes. Geometry groups, material paths, Alembic Face Sets, and SP Texture Sets are related but distinct mechanisms and must each be confirmed.

<a id="本次实际移除的旧处理"></a>

#### Old Processing Actually Removed This Round

- Five old UV nodes: `uv_SP_FIX`, `attribcopy1`, `uvautoseam1`, `uvflatten1`, `uvlayout2`.
- The viewing input of `uvquickshade2` was moved to `divide1` so deleting nodes would not leave stale dependencies.
- The incorrect copied main chain `ROOM_ANIM_*`, plus copied `ROOM_UV_ANIM_PACK` and `ROOM_UV_ANIM_EXPORT_TEST`.
- Temporary wall-view nodes in the incorrect branch.
- The correct static Stashes, original model branches, and original animation system were retained; `uv_room_saved` is no longer carried, and global scaling is no longer used to pass range checks.

<a id="7-本次排雷表不要重复采用的做法"></a>

### 7. Lessons from This Round: Approaches Not to Repeat

| Problem or mistaken judgment encountered | Actual evidence and correct handling |
| --- | --- |
| Lowering wall Subdivide because export was slow | The user had already shown that lower subdivision did not meet deformation requirements; preserve original subdivision and investigate repeated UV-computation dependencies first |
| Assuming a stall at Divide means Divide alone consumes the time | The forced frame 39 check became unresponsive after requesting Divide, but dependency evaluation and memory pressure were involved; this cannot isolate the cause |
| Ignoring exported UV side branches | A later crash screen explicitly showed **frame 23/40, Cooking Op = uvlayout2**; this directly proves that the old UVLayout was requested |
| Treating 0 seconds/0 faces measured in Manual as true performance | Some checks read only old caches or failed to obtain valid results; distinguish cache state from actual cooking |
| Running AutoSeam/Flatten/Layout again on millions of faces every frame | Creates repeated work and unstable unwrapping; calculate once on a static low-poly reference, store it in a Stash, and transfer by correspondence |
| Copying the entire animation as a lasting repair | Copied parameters and keyframes do not retain live links with original nodes; the final solution directly uses the original `bend3` main chain |
| Using `uv_room_saved` for new UVs and adding `^uv_room_saved` to the reduction field | The actual failed file used `* ^N ^uv_room_saved`, excluding new UV seam protection. The final version uses official `uv` and the original `* ^N` rule |
| Declaring success based only on correct UV numerical ranges | Incorrect order or connections across charts can still lie entirely within 0–1; also inspect single-material charts, checkerboards, and animation |
| Globally shrinking UVs as a shape repair | The failed version multiplied UVs by a fixed approximately 0.92357 to address range; this cannot fix scrambled connections, folds, or wrong correspondence. Walls alone still visibly failed later, and the change was ultimately reverted |
| Explaining all bad UVs as different materials stacked together | Whole-room stacking can be normal, but scrambled isolated walls are a real error requiring repair of the transfer chain |
| Checking only point/face counts and copying UVs as one byte block across details | Lacks a guarantee of face-corner/internal linear-order consistency; the final version explicitly writes by face and local vertex |
| Replacing animation input with static geometry | Stash supplies UVs only; current geometry always comes from the original `merge4`, with unchanged P verified before and after UV writing |
| Deleting all old groups too early | Original subdivision filters, reversals, and controllers still use these groups; clean the final output after geometry processing |
| Nonexistent calls such as `Geometry.deletePrimAttrib` | Actual AttributeErrors occurred; find the `hou.Attrib` and call `.destroy()`, using `group.destroy()` for groups |
| Calling `setDisplayFlag` on every node | Creating export copies actually reported that `RopNode` lacked this method; set SOP display/render/template flags only on `hou.SopNode` |
| Local incompatibility of `needsToCook(time=...)` | Houdini 21.0.440 actually rejected the keyword; use `.needsToCook()` without arguments |
| Assuming `geometry()` only reads a cache | `geometry()` and `geometryNoDep()` cook on demand; `infoTree(force_cook=False)` also does not guarantee skipping dirty nodes. For cache checks, inspect cookCount, needsToCook, and errors first |
| Long Base64 script damaged during pasting | Encoding-length errors and SyntaxError occurred; use readable Python with a whole-block `exec`, without `>>>`/`...` prompts |
| Depending on earlier Shell variables after a crash | Temporary recovery scripts apply only to that session; the successful project saves Stashes and node code, so restart does not depend on old memory |
| Looking only at script completion/successful Save As | Installation does not establish animation or export success; representative frames, full export, SP, and UE results jointly confirm the outcome |

<a id="44-个越界面角的实测记录"></a>

#### Measured Record of 44 Out-of-Bounds Face Corners

At frame 1, cache checks found:

```text
直到 ROOM_ANIM_divide2：
  UV min ≈ (0.001953125, 0.001953125)
  UV max ≈ (0.997962475, 0.997410178)
  非有限值 0，越界 0

旧副本 ROOM_ANIM_polyreduce1：
  UV min ≈ (-0.002175637, -0.019204516)
  UV max ≈ (0.997962475, 1.016657948)
  非有限值 0，越界面角 44
```

This identifies PolyReduce as the **first range anomaly** in that copy, but does not prove every chart was sound until that point or that simply correcting these 44 values would repair the UVs. Later isolated-wall views confirmed that they were still scrambled, invalidating the uniform-scaling approach.

<a id="8-以后制作正确-uv带动画模型的顺序"></a>

### 8. Future Order for Producing “Correct UVs + an Animated Model”

1. **Determine the final source structure and counts.** Keep enough subdivision for the required deformation; do not temporarily damage the form, Booleans, or animation for UVs.
2. **Unwrap on a stable static/undeformed source.** Plan charts by material, structure, and hard edges, retaining correct existing parts; check density, range, margins, and overlap per material set.
3. **Save references and correspondence.** Use Stashes or explicit geometry caches; variable-count projects need stable component IDs and local face-corner IDs. Saving arrays only in Shell is not a recoverable asset.
4. **Write only vertex UVs back to the original dynamic source.** Establish face-corner correspondence and verify unchanged positions; do not copy static reference P. Transfer before postprocessing that changes topology.
5. **Let UVs interpolate naturally through subsequent processing.** Set the type to texturecoord, retain original subdivision, reversal, normals, and animation, and delete or bypass old downstream unwrapping that would overwrite new UVs.
6. **Check the relationship between UVs and reduction.** Official UVs must participate in existing seam rules; do not tell reduction to ignore new seams while promising complete preservation of new UVs. If geometry or animation topology must be strictly locked, separately design a verified static reduction reference/cache rather than connecting blindly.
7. **Organize output materials and groups last.** Retain production groups until geometry processing ends, then standardize material paths, names, and Face Sets.
8. **Export static and animated assets from the same source.** SP uses a reference-frame model from the final chain; UE uses animation from that same final chain. Do not paint the low-poly original Stash and then send animation with inconsistent final UVs into UE.
9. **Verify representative frames, then export the full range.** Inspect the normal state, maximum distortion, and motion changes; check single-material UVs and checkerboards, then export the full range and check UE.
10. **Freeze a working baseline.** Save the successful HIP, corresponding single-frame model, animated ABC, textures, and actual export settings. Save As before changing counts, source topology, or UVs later, then recheck synchronization.

<a id="9-导出给-spue使用原正式节点"></a>

### 9. Exporting to SP/UE: Use the Original Official Nodes

The official animation path is `/obj/classroom_generator/geo1/rop_alembic1`. It now reads the repaired final output through the original `pack1`. `ROOM_UV_ANIM_CHECK` is a checkerboard preview, while static Stashes are references; neither replaces official output with a separate animated asset.

| Purpose | Example settings (not the reported actual final filenames) |
| --- | --- |
| SP reference model | Alembic single frame `1 / 1 / 1`, e.g. `E:/1120/ROOM_UV_SP_F1.abc` |
| UE animation | Actual start/end frames/step 1, e.g. `E:/1120/ROOM_UV_ANIM.abc` |

- Save the repaired HIP first. The archived original ROP range was once `1–2`; explicitly enter the true range before exporting the whole sequence rather than changing only the filename.
- Retain `Save Attributes`; vertex attribute pattern `*` includes `uv` and `N`. Use **Save Non-Empty Groups as Face Sets** for Face Sets and verify the 15 material classifications after import.
- Execute with `Save to Disk`; this repair script does not export automatically. A separate background process may consume extra memory and depends on the saved HIP, so it is not the default for initial validation.
- Painter supports Alembic input; create the project with the final frame 1 file and existing UVs, avoiding another automatic unwrap. Textures exported for the UE asset should come from these final UVs.
- For this type of deformation animation, import into UE as **Geometry Cache** and verify material slots, normals, sample timing, and texture attachment. Do not force an unverified assumption that topology is constant every frame.
- Alembic saves geometry, UVs, animation, face sets, and related data; it does not transfer Painter layers or UE material graphs. The checkerboard is only an inspection material.

<a id="10-为什么这次更快以及哪些原因还不能断言"></a>

### 10. Why This Attempt Was Faster, and Which Causes Remain Unproven

The user reported improvement from approximately one hour followed by failure to 40 frames, over 4 GB, completed in over ten minutes. The corresponding definite structural changes were:

- Correct UVs were calculated and stored on the low-poly source; animation evaluation makes an explicit correspondence copy without re-unwrapping.
- Old UV Unwrap/AutoSeam/Flatten/Layout were removed from official export dependencies.
- The original animation main chain was retained, while the failed copied animation and shadow UV-writeback branches were deleted.
- The final output uses 15 explicit material/face-set categories to prevent stale classifications mixing into output.

No new Alembic compression setting was added, and the accepted subdivision levels were not lowered for speed. **No controlled profiler/file-structure comparison has been performed; the speedup cannot be precisely apportioned among these changes, nor can the entire change in the 4 GB size be attributed to UVs, material slots, or one compression method.** The 40-frame result is a measurement for this project this time, not a timing guarantee for other computers/models.

<a id="11-留档本次成功的专用改接脚本"></a>

### 11. Archive: The Dedicated Rewiring Script That Succeeded This Time

<details>
<summary>Expand full code: migrate this ROOM_UV_INSET diagnostic project so the original animation directly uses correct UVs</summary>

**Applies only to the uploaded diagnostic project above. Do not reinstall into an already successful `ROOM_DIRECT_UV` project.** The script checks expected nodes and old connections, backs up first, saves a new file, and deletes obsolete old unwrapping and copied branches. Do not treat it as a universal UV repair tool for arbitrary Houdini projects.

Execute the whole block in Houdini Python Shell; source Stashes and dedicated nodes must come from that project. The UV-copy, material-assignment, and final-validation code needed to run are stored in the nodes of the successful HIP; this section retains the complete installer only for a one-time migration archive, not for routine reruns.

```python
exec(r"""
import hou
import json
from datetime import datetime

net = hou.node('/obj/classroom_generator/geo1')
names = ['merge4', 'BOARD_WIRE_FACE_CHECK', 'subdivide1',
         'DETAIL_SUBDIVIDE_2', 'bend3', 'divide1', 'divide2',
         'timeshift1', 'polyreduce1', 'clean4', 'pack1', 'rop_alembic1',
         'ROOM_UV_ANIM_INPUT', 'ROOM_UV_TAG_AS_TEXTURE',
         'ROOM_UV_ANIM_MATERIALS', 'ROOM_UV_ANIM_OUT', 'ROOM_UV_ANIM_CHECK']
if net is None or any(net.node(s) is None for s in names):
    raise RuntimeError('请打开刚上传的 ROOM_UV_INSET 工程，节点不匹配，停止。')
if abs(hou.frame() - 1) > 0.001:
    raise RuntimeError('请先停在第 1 帧。')
nodes = {s: net.node(s) for s in names}
if nodes['BOARD_WIRE_FACE_CHECK'].input(0) != nodes['merge4']:
    raise RuntimeError('原链已经改变或已安装，不重复修改。')
bind = nodes['ROOM_UV_ANIM_INPUT']
ref = bind.input(1)
if ref is None or ref.name() != 'ROOM_ALL_UV_20261124_234637_284042':
    raise RuntimeError('正确 UV 的来源不匹配，停止。')
old_uv_names = ['uv_SP_FIX', 'attribcopy1', 'uvlayout2', 'uvflatten1', 'uvautoseam1']
if any(net.node(s) is None for s in old_uv_names):
    raise RuntimeError('旧 UV 分支与上传文件不同，停止。')
allowed_consumers = set(old_uv_names + ['divide2', 'uvquickshade2'])
for name in old_uv_names:
    if any(n.name() not in allowed_consumers for n in net.node(name).outputs()):
        raise RuntimeError('旧 UV 节点还有其他用途，停止：' + name)

hou.setUpdateMode(hou.updateMode.Manual)
rg = ref.geometry()
labels = sorted(g.name() for g in rg.primGroups() if g.name().startswith('ROOM_'))
if len(labels) != 15 or rg.findVertexAttrib('uv') is None:
    raise RuntimeError('正确 UV 的材质分组或顶点属性不匹配。')
paths = []
for label in labels:
    values = {p.attribValue('shop_materialpath') for p in rg.findPrimGroup(label).prims()}
    if len(values) != 1 or not next(iter(values)):
        raise RuntimeError('参考材质分配不一致：' + label)
    paths.append(next(iter(values)))

# Verify that the original deformation and geometry parameters are untouched.
watch_names = ['transform6', 'subdivide1', 'DETAIL_SUBDIVIDE_2', 'normal1',
               'bend3', 'divide1', 'divide2', 'polyreduce1', 'clean4']
watched = [p for s in watch_names for p in net.node(s).parms()]
before = [(p.rawValue(), tuple(k.asCode() for k in p.keyframes())) for p in watched]

bind_code = '''import hou
n = hou.pwd()
g = n.geometry()
g.clear()
g.merge(n.input(0).geometry())
r = n.input(1).geometry()
gp, rp = g.prims(), r.prims()
if len(gp) != len(rp) or g.intrinsicValue('pointcount') != r.intrinsicValue('pointcount'):
    raise hou.NodeError('源模型拓扑改变，停止复制 UV。')
for name in ('name', 'part'):
    if g.findPrimAttrib(name) is not None and r.findPrimAttrib(name) is not None:
        if g.primStringAttribValues(name) != r.primStringAttribValues(name):
            raise hou.NodeError('零件顺序改变：' + name)
before_p = g.pointFloatAttribValuesAsString('P')
point_uv = g.findPointAttrib('uv')
if point_uv is not None:
    point_uv.destroy()
target = g.findVertexAttrib('uv')
if target is None:
    target = g.addAttrib(hou.attribType.Vertex, 'uv', (0.0, 0.0, 0.0))
reference = r.findVertexAttrib('uv')
if reference is None or target.size() != reference.size():
    raise hou.NodeError('UV 属性格式不匹配。')
for dst, src in zip(gp, rp):
    dv, sv = dst.vertices(), src.vertices()
    if tuple(v.point().number() for v in dv) != tuple(v.point().number() for v in sv):
        raise hou.NodeError('面顶点顺序改变，停止：' + str(dst.number()))
    for a, b in zip(dv, sv):
        a.setAttribValue(target, b.attribValue(reference))
for source_group in r.primGroups():
    if source_group.name().startswith('ROOM_'):
        old_group = g.findPrimGroup(source_group.name())
        if old_group is not None:
            old_group.destroy()
        group = g.createPrimGroup(source_group.name())
        group.add([gp[p.number()] for p in source_group.prims()])
if g.pointFloatAttribValuesAsString('P') != before_p:
    raise hou.NodeError('位置校验失败。')
'''

material_code = 'int slot = -1;\n'
for j, label in enumerate(labels):
    material_code += 'if (inprimgroup(0, ' + json.dumps(label) + ', @primnum)) slot = ' + str(j) + ';\n'
material_code += 'if (slot < 0) { error("Missing UV material group"); return; }\n'
material_code += 'string labels[] = array(' + ','.join(json.dumps(s) for s in labels) + ');\n'
material_code += 'string paths[] = array(' + ','.join(json.dumps(s) for s in paths) + ');\n'
material_code += 's@material_name = labels[slot];\ns@shop_materialpath = paths[slot];\n'

final_code = '''import hou, numpy as np
n = hou.pwd()
g = n.geometry()
g.clear()
g.merge(n.input(0).geometry())
if g.findVertexAttrib('uv') is None:
    raise hou.NodeError('正式 UV 缺失，停止。')
uv = np.frombuffer(g.vertexFloatAttribValuesAsString('uv'), dtype=np.float32).reshape(-1, 3)
if not uv.size or not np.isfinite(uv).all():
    raise hou.NodeError('正式 UV 数据无效，停止。')
outside = int(np.sum(((uv[:, :2] < -1e-5) | (uv[:, :2] > 1.00001)).any(axis=1)))
print('最终 UV 检查，第', hou.frame(), '帧；越界角点：', outside)
for name in ('unreal_material', 'material_id'):
    a = g.findPrimAttrib(name)
    if a is not None:
        a.destroy()
for group in list(g.primGroups()):
    if group.name() not in LABELS:
        group.destroy()
'''.replace('LABELS', repr(labels))
compile(bind_code, 'bind_uv', 'exec')
compile(final_code, 'final_uv', 'exec')

stamp = datetime.now().strftime('%Y%m%d_%H%M%S_%f')
backup = 'E:/1120/ROOM_BEFORE_DIRECT_UV_' + stamp + '.hip'
target = 'E:/1120/ROOM_DIRECT_UV_' + stamp + '.hip'
hou.hipFile.save(file_name=backup)
print('备份已保存：' + backup)
ref.setDisplayFlag(True)

bind.parm('python').set(bind_code)
bind.setInput(0, nodes['merge4'])
info = nodes['ROOM_UV_TAG_AS_TEXTURE']
info.setInput(0, bind)
info.parm('class').set('detail')
info.parm('snippet').set('setattribtypeinfo(0, "vertex", "uv", "texturecoord");')
nodes['BOARD_WIRE_FACE_CHECK'].setInput(0, info)
nodes['divide2'].setInput(0, nodes['divide1'])
nodes['divide2'].setInput(1, nodes['timeshift1'])
old_checker = net.node('uvquickshade2')
if old_checker is not None:
    old_checker.setInput(0, nodes['divide1'])

materials = nodes['ROOM_UV_ANIM_MATERIALS']
materials.setInput(0, nodes['clean4'])
materials.parm('class').set('primitive')
materials.parm('snippet').set(material_code)
out = nodes['ROOM_UV_ANIM_OUT']
out.setInput(0, materials)
out.parm('python').set(final_code)
nodes['pack1'].setInput(0, out)
nodes['ROOM_UV_ANIM_CHECK'].setInput(0, out)

if [(p.rawValue(), tuple(k.asCode() for k in p.keyframes())) for p in watched] != before:
    raise RuntimeError('原参数校验不一致，请恢复备份：' + backup)

# Save the working connections before removing obsolete nodes.
hou.hipFile.save(file_name=target)
obsolete = old_uv_names + [n.name() for n in net.children() if n.name().startswith('ROOM_ANIM_')]
obsolete += ['ROOM_UV_ANIM_PACK', 'ROOM_UV_ANIM_EXPORT_TEST',
             'ROOM_FINAL_WALLS_CHECK', 'ROOM_FINAL_WALLS_VIEW']
for name in obsolete:
    node = net.node(name)
    if node is not None:
        node.destroy()

bind.setComment('按对应面角复制正确 UV；原位置和动画输入保持。')
out.setComment('原动画链的正式 UV 输出；没有重新展开或缩放。')
check = nodes['ROOM_UV_ANIM_CHECK']
check.setRenderFlag(False)
check.setDisplayFlag(True)
check.setSelected(True, clear_all_selected=True)
hou.hipFile.save(file_name=target)
print('已另存：' + target)
print('原细分、变形、减面参数及关键帧校验一致。')
print('原动画仍使用原 bend3；正式导出仍是原 rop_alembic1。')
print('旧 UV 展开和失败副本已删除；没有执行导出。')
print('现在只更新第 1 帧的模型和 UV；未执行导出。')
hou.setUpdateMode(hou.updateMode.AutoUpdate)

""")
```

</details>

<a id="12-后续接手时的优先级"></a>

### 12. Priorities for Subsequent Handoffs

1. When the user says “classroom walls/body,” prioritize opening and verifying `ROOM_DIRECT_UV_20261125_004415_787159.hip`, and read the original main chain and this section; do not rerun copied-animation, shadow-UV, INSET-scaling, or old whole-scene unwrapping scripts.
2. Preserve correct Stashes rather than deleting every “old reference” as junk; the current successful project can continue directly after restarting without old Shell data.
3. Do material, lighting, and camera work on this proven UV/animation baseline. Judge acceptance of desks/chairs in `/obj/other` separately under the next section; the classroom body's 40-frame success does not mean every desk/chair issue is complete.
4. When new checks are needed, first read actual caches and dependencies instead of defaulting to a force-cook of the full chain at frame 39; expand tests only for a new failure or explicit validation need.

References: [SideFX Divide reference-geometry input](https://www.sidefx.com/docs/houdini/nodes/sop/divide.html), [PolyReduce vertex-attribute seams](https://www.sidefx.com/docs/houdini/nodes/sop/polyreduce.html), [VEX texturecoord type](https://www.sidefx.com/docs/houdini/vex/functions/setattribtypeinfo.html), [HOM Vertex](https://www.sidefx.com/docs/houdini/hom/hou/Vertex.html), [Painter import formats](https://experienceleague.adobe.com/en/docs/substance-3d/general-knowledge/ecosystem/import-and-export-formats).

---


<a id="2026-11-24改变椅子数量替换书本后的-uv-修复"></a>

## 2026-11-24: UV Repair After Changing Chair Counts and Replacing Books

This section records the November 24 repair of desks/chairs in `/obj/other`; see the preceding section for the latest classroom-body success. Early workflows and historical issues remain below; do not mistake an old “pending run” entry as meaning this desk-and-chair patch was not executed.

<a id="已保存版本与验收证据"></a>

### Saved Versions and Acceptance Evidence

- Original project: `E:/1120/1124.hip`, not overwritten by this successful script.
- Pre-operation backup: `E:/1120/1124_BEFORE_UV_20261124_151657_073664.hip`.
- Successfully saved-as version: `E:/1120/1124_UV_CHECK_20261124_151657_073664.hip`.
- Local diagnostic data: `E:/1120/1124_UV_remaining_two.json`.
- User screenshots showed script output `UV_APPLIED` and `BOOK_UV_CONNECTED`, plus successful saving of the new version; the user confirmed the result was usable.
- Screenshots include checkerboard previews of the resting arrangement at frame 1 and transformation motion at frame 48. The script also checked that source desks/chairs had identical per-face vertex counts and point order at frames 1 and 40.
- These are script checks, user feedback, and representative-frame image evidence; **they do not constitute acceptance of all animation frames, close views of every component, repainting in SP, or full Alembic import into UE.**

<a id="成因旧的全场景编号不能直接用于新数量"></a>

### Cause: Old Whole-Scene Numbers Cannot Be Used Directly for New Counts

The five uploaded volumes `1124.7z.001`–`.005` were joined and extracted into `1124.hip`. HIP connections, parameters, and locked geometry were parsed offline, and the user then executed the patch locally in Houdini; the analysis environment did not launch Houdini.

| Data | Points | Faces | Face corners/vertices |
| --- | ---: | ---: | ---: |
| Current `merge4` desks/chairs | 800,880 | 752,180 | 3,034,720 |
| Old `IRON_TINY_AREA_FIXED_UV` | 679,710 | 632,040 | 2,554,240 |

`DESK_FINAL_UV_ON_ANIMATED_DESKS` originally matched the current `merge4` against the old locked reference by vertex number; after count and arrangement changes, this whole-scene correspondence was invalid. Simply rebuilding a regular UV Layout with matching counts would discard earlier wood and metal unwraps and repairs, so it cannot preserve the existing work.

<a id="成功方法按独立连通零件复用已有-uv"></a>

### Successful Method: Reuse Existing UVs by Independent Connected Component

1. Obtain current source desk/chair geometry at frame 1, preserving points, faces, materials, and groups; prepare to replace only vertex `uv`.
2. Separate components by shared-point connectivity. The old locked reference contained **5,179 connected components**.
3. Build topology signatures from each component's point count, face count, per-face corner counts, and local point-connectivity sequence. First compare coordinates after removing translation, then validate rotational, scaling, and other correspondence with a least-squares affine fit; check maximum residuals and point-set rank to avoid accepting degenerate mappings.
4. Once matched, copy old UVs using explicit local face-corner correspondence; **do not run UV AutoSeam/Flatten/Layout for the entire classroom's desks/chairs**. This preserves existing tabletop and metal UV results, while repeated chair components can reuse old component UVs.
5. For two local components with different complete topology, use the partially matched faces verified offline below; do not guess nearest faces or blindly loosen tolerances.
6. Verify all corners have UVs and finite values; check source topology at representative frames, and verify unchanged source point-position bytes before and after writing UVs.
7. Save a reference with the current counts in Stash node `UV_VERIFIED_REFERENCE_1124` and connect it to input 1 of `DESK_FINAL_UV_ON_ANIMATED_DESKS`. Input 0 retains the original animated source; preserve the original Divide/Edit/PolyReduce chain and animation parameters.
8. Save a pre-operation backup first, then connect the patch, and finally Save As `1124_UV_CHECK_时间戳.hip`. On exception, restore modified input connections and remove the newly created reference.

This **rebuilds correct correspondence once** for the current version; it is not a system already proven automatically stable under arbitrary count or topology changes. The Stash is a static snapshot of current counts; future changes to source models, copy counts, or order still require rechecking and rebuilding correspondence. Reused old UVs on identical components may share UV regions; independent per-chair painting requires a separate plan for instance variations or atlases.

Protecting source geometry positions does not prove every downstream point is unchanged: UV seams may affect recalculation by the existing PolyReduce, so final reduced shapes still need preview and export validation.

<a id="两个特殊零件完整拓扑不同但剩余面仍有对应"></a>

### Two Special Components: Different Full Topology, but Remaining Faces Still Correspond

The early translation-only version left 86 unmatched components; adding affine correspondence left 2. Earlier scripts stopped before wiring because whole-scene validation failed and **did not actually apply desk/chair or book modifications**. Those stop messages must not be interpreted as completed repairs.

After the user exported point, face, original face-number, and face-corner-number data for the two local components into JSON, specific correspondence was completed offline:

| Component | Current points | Current quads | Current face corners | Old reference face-corner range (zero-based, right endpoint excluded) | Maximum coordinate-fit error |
| --- | ---: | ---: | ---: | --- | ---: |
| Local component A | 124 | 100 | 400 | `[640, 1040)` | Approximately `1.03e-6` |
| Local component B | 252 | 240 | 960 | `[55856, 56816)` | Approximately `1.12e-6` |

A uses edge adjacency and directed face-corner relationships to identify some faces of the old component, then verifies coordinate fitting; B has valid point correspondence with the old 252-point, 250-face component, retaining 240 of its faces. The repair restores only the retained corners' UVs; **it does not restore missing faces or change the current model**.

UV areas of all 340 faces across these two components were calculated in float64 and were valid and nonzero. Direct float32 area differences for small UV polygons may suffer cancellation and must not be mistaken for collapsed UVs.

The hard-coded face-corner ranges apply only to the verified `1124.hip` reference; the script must check the SHA-256 of the original reference's vertex UV data:

```text
d1bf7481a83f134fe66f17e0bf25197b48e66a027cc7cb08509930191cfbcfd3
```

Also check the current positions and order of the face corners specified in JSON. **Do not copy these two ranges into other versions.** The old reference also passed its own round-trip mapping test: mapping all 5,179 components back to themselves yielded an identical UV array. That test validates round-trip mapping only and does not replace execution and image checks in the current scene.

<a id="书本保留源-uv绕过错误的旧全场景复制"></a>

### Books: Preserve Source UVs and Bypass the Faulty Old Whole-Scene Copy

The actual old chain was:

```text
merge1（当前书本／纸笔＋被标记的原桌椅）
→ attribcopy1（从 DESK_FINAL_ORIGINAL_UV_LOCKED 按旧编号覆盖 UV）
→ DESK_FINAL_KEEP_ORIGINAL_BOOKS_AND_PENS（删除标记桌椅）
```

After replacing book models, overwriting with old UVs before separating books damages the new books' own correct UVs. The successful patch connects input 0 of the preservation node directly to `merge1` and continues deleting the `desk_uv_replace_exact` desk/chair group, thereby retaining current source books/paper/pens UVs, then merging with repaired desks/chairs into `DESK_FINAL_REPLACE_DESKS_ONLY`.

The patch checks that the source branch has vertex UVs and that the filter group exists; it does not change book models or their animation. The presence of a UV attribute alone does not establish the quality of every face; final confirmation still uses the user's preview. Do not re-unwrap desks to fix books.

<a id="可恢复脚本要求"></a>

### Requirements for Recoverable Scripts

- The user cannot download scripts directly; deliver copyable Houdini Python Shell code, or PowerShell that writes and then runs a local script.
- **The final script must run independently**, rereading data from the HIP without depending on variables such as `current`, `buckets`, or `assigned` left by earlier Shell blocks. Crashes or restarts clear those variables.
- The final version's Stash from this round was saved with the new HIP; restarting does not depend on old Shell memory.
- Keep the check JSON, which is an external input for rerunning this specific patch. Do not falsely claim the HIP includes all external resources.
- Back up/Save As only the requested HIP, not the entire resource directory. Check the existing project, reference hash, and connections before modifying anything.
- Do not change counts, layout, animation, or Booleans, or delete old rollback references to fix UVs; avoid a fresh unwrap of the entire classroom's desks/chairs again.

<a id="教室本体导出耗时11-月-24-日历史诊断已由新成功记录更新"></a>

### Classroom-Body Export Time: November 24 Historical Diagnosis, Superseded by the New Success Record

This was a separate issue in `/obj/classroom_generator/geo1`. The user initially reported export taking approximately one hour and failing near frame 39; at that point the specific costly node was unknown, and clicking the screen could not be identified as the cause of failure.

Early checks found `uv_SP_FIX` after `bend3`, `polyreduce1` retaining 76.7%, `timeshift1` using `$F` rather than a frozen frame, all four export attribute patterns set to `*`, and all nonempty groups exported as Face Sets. The early uploaded ROP had range `1–2` and path `E:/1120/space4.abc`; those are not the complete settings of the user's failed long export.

A subsequent attempt force-cooked frame 39: after requesting Divide, the app became unresponsive and memory usage rose, so the user terminated the process; no reliable complete single-frame performance breakdown was obtained. Another export later crashed at frame 23/40, with the interface explicitly showing `uvlayout2` cooking. Therefore, “stuck at Divide” must not continue to be treated as the sole root cause, and rerunning the full chain at frame 39 is no longer the default next step.

The version reread this time contains two subdivision nodes with different group responsibilities (levels 3 and 2), rather than unconditionally applying level 3 to all classroom objects; actual filters are in the [November 25 success record](#room-uv-animation-20261125). Ultimately the original subdivision and animation were preserved, old UV unwrap dependencies were removed, and correct UVs entered the original main chain directly. The user completed an export of **40 frames, over 4 GB, in over ten minutes** and showed SP/UE results. The old “not yet accelerated/no complete export” status described only that earlier point and is superseded by this result.

---

<a id="word-20261214-desks"></a>

## Word process images: desk/chair generation, scattering, and nodes

These images were extracted directly from my uploaded Word document on 2026-12-14 to illustrate related production stages. The document contains no individual captions; grouping follows visible content. Production dates and versions are unconfirmed, so these screenshots do not certify a particular version discussed below. Original pixels and file bytes are preserved; small-text clarity is limited by the embedded source images.

[All 29 images and source index](records/project/2026-12-14-word-process-images/README.md)

[![IMG019 | Desk/chair distribution and generation network in Houdini](../../assets/previews/site/885eea21e7c5826a.webp)](https://github.com/Linn-Qi/ue-devlog/blob/main/records/project/2026-12-14-word-process-images/images/img019-bac0e5877f92.png?raw=true)

**IMG019｜Desk/chair distribution and generation network in Houdini** · 626 × 342 px

[![IMG022 | Desk/chair scatter with parameters and nodes](../../assets/previews/site/b3f7b1cf7981a403.webp)](https://github.com/Linn-Qi/ue-devlog/blob/main/records/project/2026-12-14-word-process-images/images/img022-a13485d2e858.png?raw=true)

**IMG022｜Desk/chair scatter with parameters and nodes** · 569 × 273 px

[![IMG028 | Desktop props, desk/chair layout, and node organization](../../assets/previews/site/8a56f9d04cd204c5.webp)](https://github.com/Linn-Qi/ue-devlog/blob/main/records/project/2026-12-14-word-process-images/images/img028-0fd89ffece63.png?raw=true)

**IMG028｜Desktop props, desk/chair layout, and node organization** · 1268 × 808 px

[![IMG029 | Classroom assets and organized node network](../../assets/previews/site/329b4e9d0da07885.webp)](https://github.com/Linn-Qi/ue-devlog/blob/main/records/project/2026-12-14-word-process-images/images/img029-60c3849a49d3.png?raw=true)

**IMG029｜Classroom assets and organized node network** · 1267 × 817 px

[![IMG005 | Desk/chair array and attribute table in Houdini](../../assets/previews/site/02220f54fe6225ab.webp)](https://github.com/Linn-Qi/ue-devlog/blob/main/records/project/2026-12-14-word-process-images/images/img005-63b63d50dc67.png?raw=true)

**IMG005｜Desk/chair array and attribute table in Houdini** · 706 × 363 px

---

<a id="procedural-workflow"></a>

## Procedural Workflow

<a id="1-静止参考-uv--动画几何"></a>

### 1. Static Reference UVs → Animated Geometry

The workflow already adopted:

1. Obtain a static reference at frame 1 from the merged desk-and-chair geometry.
2. Create seams, unwrap, and pack vertex UVs.
3. Lock the reference result.
4. Copy vertex `uv` onto animated geometry with matching topology and vertex correspondence.
5. Let UVs pass through existing position animation and subsequent geometry processing instead of re-unwrapping every animation frame.

Desks/chairs: the user observed that wood and some metal parts could be painted in SP, with textures generally attached across multiple moving frames; books already had correct UVs and should be protected. **Full-sequence export of that desk-and-chair patch still requires acceptance based on its own independent evidence.** The classroom body completed its 40-frame export on November 25; see the success record above.

<a id="重要边界这是按顺序复制不是稳定-id-匹配"></a>

#### Important Boundary: This Copies by Order, Not Stable-ID Matching

This method depends on matching point counts, face counts, vertex counts, per-face point order, and vertex correspondence.

- It does not repair only one animation frame.
- It has not already implemented “automatic UV matching for every desk/chair by independent ID.”
- Equal counts do not prove equal order.
- Changing copy counts, order, source-model structure, or Boolean topology may invalidate the old reference.
- Changing from 20 chairs to 25 requires rebuilding the corresponding static UV reference and checking topology-dependent Edit and reduction references. On 2026-11-24 the current reference was rebuilt by reusing old UVs component by component; see the latest record. The entire classroom's desks/chairs were not re-unwrapped.
- If variable counts are required later, establish stable `piece_id` and local vertex IDs before copying and deforming, then map explicitly.

<a id="2-统一纹理密度"></a>

### 2. Unifying Texel Density

Add UV Layout after the locked static reference, process only specified material groups, and enable **Scale Islands to Match Their Surface Areas** (internal parameter `correctareas` in the current version). Lock again after evaluation, then reconnect to the animated UV reference input.

| Group | Current use |
| --- | --- |
| `MAT_WOOD` | Wood |
| `MAT_IRON` | Metal parts |
| `MAT_DOWN` | Foot pads/lower-section group; actual material needs checking |

User run records confirm completion of density adjustments for both wood and metal; wood checkerboards and SP material appearance improved visibly.

**Limit:** Equalizing average island density does not automatically fix stretching, collapse, or incorrect seams within islands, nor does it align wood-grain directions automatically. Small islands from bevels, screws, and hooks are normal and do not mean extra models were generated.

Reference: [SideFX UV Layout](https://www.sidefx.com/docs/houdini/nodes/sop/uvlayout.html).

<a id="3-在进入减面前携带正确-uv"></a>

### 3. Carry Correct UVs Before Polygon Reduction

The following is the historical desk-and-chair approach in `/obj/other`: earlier checks observed matching counts for `merge4`, `divide2`, and `edit4` across the checked frames, while original `polyreduce3` output counts changed. The desk-and-chair repair branch transfers UVs before reduction and supplies a static reference to a cloned reduction node. The classroom body ultimately uses the original animation main chain; do not mechanically apply this desk-and-chair approach to the classroom.

Count changes alone do not necessarily prove UV errors, but without confirmed correspondence, UVs from a static reduced output must not be forced by index onto a different animated reduced output.

Reference: [SideFX PolyReduce](https://www.sidefx.com/docs/houdini/nodes/sop/polyreduce.html).

<a id="node-breakdown"></a>

## Node Breakdown

The table below lists key names from the analyzed desk-and-chair version in `/obj/other`; see the successful main chain above for the classroom body. **At a new handoff, read actual connections rather than guessing versions from project filenames.**

| Node/path | Role |
| --- | --- |
| `/obj/other` | Main object network |
| `merge4` | Source desk-and-chair merge |
| `MOVEABLE` | Movable desk structure, containing `METAL_CUBBY`, `LEG_UP`, `WOOD`, holes, screws, and Booleans |
| `STABLE`, `SETTEL`, `MOVEABLE1`, `subnet1` | Other fixed/movable source structures; actual responsibilities depend on connections |
| `DESK_FINAL_REST_1` | Static reference |
| `DESK_FINAL_SEAMS` | Seams |
| `DESK_FINAL_FLATTEN` | Unwrap |
| `DESK_FINAL_UV_LOCKED` | Locked desk-and-chair UVs |
| `WOOD_DENSITY_FIXED_UV` | Reference after wood density adjustment |
| `IRON_DENSITY_FIXED_UV` | Reference after metal density adjustment |
| `IRON_SIDES_FIXED_UV` | Side-repair reference in some later projects; does not prove all outer shells were repaired |
| `DESK_FINAL_UV_ON_ANIMATED_DESKS` | Vertex UV transfer; input 0 is animated geometry, input 1 is the current locked reference |
| `DESK_FINAL_divide2`, `DESK_FINAL_edit4`, `DESK_FINAL_polyreduce3` | Subsequent processing for repaired desks/chairs |
| `DESK_FINAL_REDUCE_REST` | Static reference for cloned reduction |
| `DESK_FINAL_MARK_OLD_DESKS` | Marks original desk-and-chair branch with `desk_uv_replace_exact` |
| `DESK_FINAL_KEEP_ORIGINAL_BOOKS_AND_PENS` | Preserves non-desk/chair geometry from the original workflow |
| `DESK_FINAL_REPLACE_DESKS_ONLY` | Merges preserved content with repaired desks/chairs |
| `uvquickshade1` | Usually the final preview |
| `IRON_SIDES_REFERENCE_PREVIEW` | Temporary static-reference preview, not an animation-export node |

The user's original `edit4` contains shape edits/removal of extra chairs. Those selections may also become invalid after copy counts change; do not blindly delete or keep using them.

The historical export chain includes:

```text
最终修复结果
→ divide1
→ polyreduce1
→ clean1
→ pack3
→ rop_alembic1
```

Verify actual connections before export. Upstream `uvquickshade3`, without actual UVs, once showed automatic projection; this cannot prove final UV stability.

<a id="troubleshooting"></a>

## Troubleshooting

<a id="金属外壳上段杆uv-没消失而是过小"></a>

### Metal Outer Shell/Upper Rod Sections: UVs Were Not Missing, but Too Small

Symptoms: the inside of desk cubbies, upper/lower surfaces, and some crossbars showed checks, while left/right outer side panels and some upper rod sections lacked normal checks and were difficult to paint in SP.

<a id="文件与证据来源"></a>

#### Files and Evidence Sources

The four `UV.7z` volumes were successfully joined and extracted. The actual file inside the archive was:

```text
final_R_IRON_UNIFORM_20261120_004535.hip
```

This is the version with unified metal density, **earlier than the later `IRON_SIDES_FIXED` version**.

The execution environment did not launch Houdini; it parsed the locked geometry data saved in the HIP. The static desk-and-chair reference contains:

- 679,710 points;
- 632,040 faces;
- 2,554,240 vertices.

Example face numbers apply only to the topology of this archive:

| Face number | Actual area | UV area | UV area/actual area |
| --- | ---: | ---: | ---: |
| 115036 | Approximately 0.698602 | Approximately 3.76048e-10 | Approximately 5.38286e-10 |
| 115039 | Approximately 0.698602 | Approximately 3.73846e-10 | Approximately 5.35134e-10 |
| 115054 | Approximately 0.358679 | Approximately 4.75220e-12 | Approximately 1.32492e-11 |

Normal large metal pieces have an area ratio of approximately `0.00114`. The example side panel's ratio is approximately two million times smaller.

**The old check only tested for UV area below `1e-12`, missing faces with large actual areas but tiny nonzero UV areas.**

The new patch's detection principle is:

```text
实际面积有效，并且：
UV 绝对面积极小，或 UV 面积／实际面积极小
→ 在静止参考中重新投影异常铁面
→ 重排铁件 UV
→ 锁定并沿用原动画传递
```

The current patch's relative density threshold is `1e-7`, a repair parameter for this project rather than a universal standard. Tiny bevels, nearly degenerate faces, and floating-point errors must be considered.

<a id="验证状态"></a>

#### Validation Status

- Numerical checks of the archived data prove that the new condition detects the side panels and rods above.
- Old `IRON SIDES DONE` proves only that the old script finished, not that all outer shells were fixed.
- **No user confirmation has been received yet that the latest tiny UV patch ran successfully or that the complete animated export passed.**
- Do not describe the current metal issue as “fully fixed.”
- Booleans may affect topology and attributes, but they are not currently proven to be the sole cause; do not directly delete the outer box or Boolean nodes.

<a id="木头密度与朝向是两件事"></a>

### Wood: Density and Orientation Are Separate Issues

Density has improved; some main tabletop UV islands remain diagonal.

Rotated UV islands do not mean the model is tilted, nor do they necessarily imply stretching, but they affect 2D painting and consistent wood-grain direction. Next, align the main islands to each tabletop's local direction, then pack while preserving orientation; do not force every small bevel island into a square.

<a id="defaultmaterial-与材质归属"></a>

### DefaultMaterial and Material Ownership

Material groups, `shop_materialpath`, export material slots, and Painter Texture Sets are different concepts and must be checked separately.

The archive does contain some `/shop` material paths. Do not assign every DefaultMaterial face to metal or identify components by name alone. Temporarily fill with a vivid solid color in SP to locate them, then remove the test layer.

Any UV update should synchronize Painter's input mesh and the corresponding UE static/animated assets. Existing brush strokes may need reprojection; do not promise automatic preservation. Do not change UVs only in Painter while continuing to use UE animation with old UVs.

<a id="脚本与操作经验"></a>

### Scripting and Operation Lessons

- Delivery method: **provide directly copyable Houdini Python Shell code, or PowerShell that writes and executes a local script**. The user cannot directly download script files; scripts must support independent recovery and execution.
- The PowerShell prompt is `PS C:\...>`; the Houdini Python Shell prompt is `>>>`. Specify the execution location for each block.
- Do not repeatedly run `open` when a file has not been generated; confirm the generation step first.
- Put multiple PowerShell commands inside a single `& { ... }` block and set `$ErrorActionPreference='Stop'` to avoid continuing after errors and writing an incomplete script.
- Patches must verify match counts; avoid fragile unchecked text replacement.
- A subnetwork input connection's `inputNode()` may be `None`.
- Child nodes include `RopNode`; do not call SOP-only methods on all nodes.
- Ramp parameters cannot be directly JSON-serialized; convert them explicitly in reports or use `default=str`.
- Remove a `hou.Node` from lists before deleting it; equality comparisons involving deleted nodes may raise `ObjectWasDeleted`.
- Back up first and Save As with a short filename; restore original connections when checks fail.
- “Script finished” does not mean “final image and full-sequence animation passed.”

<a id="word-20261214-engine"></a>

## Word process images: Houdini–UE integration and inspection

These images were extracted directly from my uploaded Word document on 2026-12-14 to illustrate related production stages. The document contains no individual captions; grouping follows visible content. Production dates and versions are unconfirmed, so these screenshots do not certify a particular version discussed below. Original pixels and file bytes are preserved; small-text clarity is limited by the embedded source images.

[All 29 images and source index](records/project/2026-12-14-word-process-images/README.md)

[![IMG002 | Houdini asset and basic geometry in UE](../../assets/previews/site/ea23b5285e71fd58.webp)](https://github.com/Linn-Qi/ue-devlog/blob/main/records/project/2026-12-14-word-process-images/images/img002-6143351455d8.png?raw=true)

**IMG002｜Houdini asset and basic geometry in UE** · 583 × 344 px

[![IMG020 | Desk/chair array and display colors in UE](../../assets/previews/site/5f4b6ff5b96abaea.webp)](https://github.com/Linn-Qi/ue-devlog/blob/main/records/project/2026-12-14-word-process-images/images/img020-a4e23a6121e6.png?raw=true)

**IMG020｜Desk/chair array and display colors in UE** · 577 × 310 px

[![IMG004 | UE scene alongside the Houdini desk/chair window](../../assets/previews/site/5166a20b657281de.webp)](https://github.com/Linn-Qi/ue-devlog/blob/main/records/project/2026-12-14-word-process-images/images/img004-804682c2252b.png?raw=true)

**IMG004｜UE scene alongside the Houdini desk/chair window** · 645 × 327 px

[![IMG006 | Low-angle chair and desk-leg inspection in UE](../../assets/previews/site/384d8e56b4637e19.webp)](https://github.com/Linn-Qi/ue-devlog/blob/main/records/project/2026-12-14-word-process-images/images/img006-925643f653b3.png?raw=true)

**IMG006｜Low-angle chair and desk-leg inspection in UE** · 427 × 410 px

![IMG017 | Room asset and parameter panel in UE](../../records/project/2026-12-14-word-process-images/images/img017-a851ea47f401.png)

**IMG017｜Room asset and parameter panel in UE** · 469 × 212 px

![IMG007 | Houdini-related entries in the UE plugin list](../../records/project/2026-12-14-word-process-images/images/img007-94f58b8570a1.png)

**IMG007｜Houdini-related entries in the UE plugin list** · 611 × 365 px

[![IMG021 | UE Message Log: diagnostic interface](../../assets/previews/site/d4fbeb8ba3670f74.webp)](https://github.com/Linn-Qi/ue-devlog/blob/main/records/project/2026-12-14-word-process-images/images/img021-0c3d95b593e4.png?raw=true)

**IMG021｜UE Message Log: diagnostic interface** · 594 × 346 px

The plugin list and Message Log record configuration and diagnostic views only; they do not validate every plugin feature or packaging workflow.

---

<a id="unreal-engine-integration"></a>

## Unreal Engine Integration

<a id="桌椅与静态动画切换的后续验收顺序"></a>

### Subsequent Acceptance Order for Desks/Chairs and Static/Animated Switching

The classroom body completed this round's full export and SP/UE image confirmation; the following tasks mainly concern desks/chairs and switching across the whole shot, without reverting the classroom body's confirmed success.

1. **Metal repair:** inspect close views of left/right outer desk-cubby sides, inner surfaces, upper/lower surfaces, upper rod sections, crossbars, and hooks; check coverage, density, and stretching rather than only DONE.
2. **Static version:** confirm 25 desks + 25 chairs with its own valid UVs; import one frame into SP and inspect material slots, painting coverage, UV area, and wood-grain direction.
3. **Animated version:** preserve the camera and motion, test representative frames first, then export the complete 40 frames to UE.
4. **UE checks:** UV sliding, topology jumps, intersections, missing materials, and visible discontinuities at static/animated switching.
5. **Switching logic:** connect Blueprint triggers after assets and shots pass.

The actual Sequencer setup determines start/end range, frame rate, and endpoint inclusion for the 40 frames. Passing one SP frame does not establish that the entire animation passes.

<a id="性能现状"></a>

### Current Performance

**Latest actual classroom-body measurement: 40 frames, over 4 GB, completed in over ten minutes; no alternative animation system and no lowering of the original subdivision.** See the success record above for structural changes and attribution limits.

The following retains earlier historical records of desks/chairs/the old chain: the user once reported approximately doubled per-frame export time, without profiling confirmation at that point.

Duplicate computation of the old desk-and-chair chain and cloned repair chain may exist, but must not be asserted without measurement. The archive contains four large locked geometry snapshots, one reason the HIP is large; do not delete the sole rollback reference to save space.

Locked UVs should avoid per-frame re-unwrapping. Measure cooking and disk-writing times before choosing a cache strategy. Initial cache generation plus export is not necessarily faster; caching mainly benefits subsequent reuse.

<a id="results--next-steps"></a>

## Results & Next Steps

<a id="状态总表"></a>

### Status Overview

> The table below preserves historical states from earlier stages; current scope and acceptance status are defined by the 2026-12-12 addition at the top of this page and the latest individual topics. Do not use it to resume paused tasks.

| Item | Current status |
| --- | --- |
| Latest combined desks/chairs + classroom | `E:/1126/1126.hip` from 2026-11-26; the user opened the correct file and confirmed the combined forms at frame 20 were close to ideal; see the latest record |
| Full asset merge this round | All 1,966 `/obj/other` records come from tableright; the other 1,715 records including the end marker retain the base; per-record and whole-file verification passed |
| Full sequence/export of this combined version | No new acceptance of a complete sequence, all UVs, SP/UE, or ABC export; historical classroom-body export success does not replace this acceptance |
| Houdini → SP → UE chain, HDRI | User confirmed working/ready |
| Correct classroom-body UVs | Written directly into the original dynamic source on 2026-11-25; original subdivision, Bend, geometry-processing parameters, and keyframes preserved; successful baseline ROOM_DIRECT_UV |
| Classroom-body material classification | Final 15 ROOM_* classifications; confirmed by the user's SP list and UE image with materials |
| Complete classroom-body 40 frames | User confirmed export of over 4 GB in over ten minutes and showed the bent state in UE; no automated per-frame/per-face acceptance |
| Book source UVs | Old whole-scene UV overwrite bypassed on 2026-11-24; user confirmed usable preview; new SP/UE version still needs validation |
| Desk-and-chair UVs after count changes | Old UVs reused by component on 2026-11-24, two partial-face correspondences completed, and Save As succeeded; frame 1/48 screenshots and user feedback confirmed the current preview is usable |
| Static desk-and-chair reference UV transfer to animation | User observed attachment over multiple frames; desk-and-chair full-sequence status is independent of the classroom body |
| Wood texel density | Executed and visibly improved |
| Some metal parts and crossbars | Improved |
| Outer desk-cubby side panels and some upper rod sections | Tiny UV cause confirmed from archived data; latest patch awaits execution and image acceptance |
| Orientation of main wood UV islands | Pending |
| Static version with 25 desks + 25 chairs | Production decision established; final export and materials await acceptance |
| Complete 40-frame desk-and-chair animated version | Its own export and close-view issues still need independent confirmation; classroom-body success cannot substitute |
| Blueprint switching | Future work |

<a id="后续-codex-接手顺序"></a>

### Handoff Order for Subsequent Codex Work

1. Read the [1126 successful merge record](#baseline-1126-merged-20261126) first, use `E:/1126/1126.hip` as the latest user-approved combined baseline, and verify the complete opened path and the modification scope authorized for this task.
2. Consult the source manifest, per-node snapshot, and executed script in `records/houdini/2026-11-26-1126-merge/`. Keep the two correct sources `tableright.hip` and `wallright.hip` unchanged; do not accidentally use `_merge_rollback/1126.hip`.
3. Continue local refinements or materials, lighting, and camera work according to the current task. Old 1124 desk-and-chair and November 25 classroom records explain the technology; they do not automatically replace the current baseline or prove that this round's full-sequence export passed.
4. Diagnose a scope only when the user actually identifies a new defect; do not re-unwrap the entire classroom's desks/chairs, rebuild animation, modify another approved part, or rerun old failed patches.

<a id="墙体沿用的原则"></a>

### Principles Retained for Walls

This principle was used in the successful classroom repair above: establish UVs on the chosen low-poly source and write official UVs back by correspondence before original subdivision and deformation, without repeated unwrapping between animation frames. Recheck correspondence when changing source topology later.

If walls undergo per-frame Booleans, cutting, or new-face generation, first design stable partitions, precut models, or verifiable mapping; **UVs from a frozen frame cannot be copied directly by vertex order onto changing topology.**


</details>
