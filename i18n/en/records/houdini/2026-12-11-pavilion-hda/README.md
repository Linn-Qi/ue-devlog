<!-- language-switch:start -->
<p align="right">
  <a href="../../../../../records/houdini/2026-12-11-pavilion-hda/README.md"><kbd>中文</kbd></a> ·
  <a href="README.md"><kbd>English ✓</kbd></a> ·
  <a href="../../../../de/records/houdini/2026-12-11-pavilion-hda/README.md"><kbd>Deutsch</kbd></a>
</p>
<!-- language-switch:end -->

<a id="参数化凉亭houdini-engine-hda-封装进展与状态更正"></a>

# Parametric pavilion: Houdini Engine HDA packaging progress and status corrections

Compiled on: **2026-12-12**. This record distinguishes the original generator, offline validation, the packaging script's planned execution flow, and the native Houdini / UE acceptance tests that have not yet been completed. The compilation date does not mean that an HDA has been exported or that UE acceptance has passed.

<a id="本次目标与目前结论"></a>

## Goal and current conclusion

The goal is to package the existing parametric pavilion generator `PAVILION_GENERATOR` as a shareable Houdini Digital Asset. After installing a matching Houdini Engine plugin in the UE editor and obtaining an applicable license, group members would be able to import the asset, adjust length, width, height, and existing structural parameters, wait for Cook, and then use Houdini Engine's Bake function to create their own static meshes.

**What is complete is the packaging source script, a version that can be copied into the Houdini Python Shell, and offline checks. There is no confirmed generated HDA binary or actual UE Cook / Bake acceptance result.** The delivered `Pavilion_HDA_Packager_Source.zip` is a source-code archive, not an HDA share package that group members can import directly into UE. It must not be described as “the plugin is finished and has passed UE testing.”

This work concerns the pavilion generator. It is not the previously discussed weather Blueprint, a UE Blueprint `.uasset`, or an independent plugin that runs in UE without Houdini Engine.

<a id="已有生成器的真实结构"></a>

## Actual structure of the existing generator

The original standalone SOP subnet read from the uploaded project contains **6 internal nodes**, with this actual main chain:

```text
PAV_BUILD
  → UV_TYPE
  → PAV_BEND
  → PAV_PLACE
  → PAV_NORMAL
  → output0
```

The responsibilities of each stage are:

| Node | Responsibility confirmed from code or node parameters |
| --- | --- |
| `PAV_BUILD` | Embedded Python geometry-generation code reads `pv_*` parameters from the parent subnet and generates components, face-corner UVs, and component / material identity attributes. |
| `UV_TYPE` | Marks vertex `uv` and `uv_rest` as `texturecoord` so subsequent deformation nodes treat them as texture coordinates. |
| `PAV_BEND` | Existing bend stage. |
| `PAV_PLACE` | Existing overall placement stage; the current node transforms the attribute range `P N`. |
| `PAV_NORMAL` | Outputs vertex normals `N`. |
| `output0` | The subnet's formal geometry output. |

The external formal output `OUT_PAVILION` receives `PAVILION_GENERATOR` directly. The additional `PAVILION_UV_CHECKER` shown in the screenshot is a UV preview branch, with `reverse2` connected after it; neither appears in the formal output main chain above. This packaging design follows the formal main chain and does not automatically include the checker preview or that Reverse node in the delivered asset.

The geometry code for `PAV_BUILD` is stored inside the node, reads this subnet's controls, and does not depend on a separate external Python module. The code also writes primitive attributes including `name`, `part`, `material_name`, `shop_materialpath`, `piece_id`, and `uv_island`, and creates groups named by component. The three material identities are:

- `PAVILION_Wood`
- `PAVILION_Trim`
- `PAVILION_Base`

Material identities and group membership can be checked by name. Some groups in the generation code are derived by iterating over a Python `set`, so group enumeration order must not be treated as a material identity that remains stable across processes.

<a id="当前读取快照与历史默认状态必须分开"></a>

## Keep the current read snapshot separate from historical defaults

The pavilion work record from 2026-12-06 preserved a historical state: 8 default posts, 337 components, and 59,674 quads. It also recorded native screenshots and a UV check after a 12° bend, followed by restoration to 0°. Those are records of the generator at that time, not test evidence for this HDA export.

The uploaded project read this time contains a different current parameter snapshot, whose main values are:

| Parameter or result | Value read / reproduced offline this time |
| --- | --- |
| `pv_length` | 7.33 |
| `pv_width` | 3.6 |
| `pv_height` | 2.8 |
| Post-grid parameters | `posts_x = 5`, `posts_z = 3` |
| Platform | Enabled; base height 0.22 |
| Bend angle | 0 |
| Overall placement / heading | 0 in the current snapshot |
| UV mode | `uv_mode = 0`, dimension-based tiling |
| UV tiling scale / padding | `tile_size = 0.38`, `uv_padding = 0.002` |
| Current source algorithm's offline geometry | 69,964 points, 69,190 quads, 387 components |

**69,964 / 69,190 / 387 are offline results from the current source algorithm, not statistics from a fresh HDA instance already exported in Houdini.** They must not overwrite the historical default figures of 337 / 59,674, nor may both sets be called the same default configuration.

The packaging script chooses to save the “current parameter values” at execution time. When the user runs it in their own Houdini project, the shape confirmed at that moment becomes the new asset's initial state instead of forcing it back to different historical defaults. GUI states such as Folder, Button, Label, and Separator are excluded when recording parameters.

<a id="封装脚本已经实现的流程"></a>

## Flow already implemented in the packaging script

The following logic has been written in the packaging script (`build_share_hda.py`, delivered in the session). **It is not a record of a successful native Houdini execution.**

<a id="1-在独立副本上准备资产"></a>

### 1. Prepare the asset in an isolated copy

The script finds the existing `PAVILION_GENERATOR`, verifies that it is a standalone SOP subnet with no external geometry inputs, and checks for `PAV_BUILD`, `output0`, length / width / height, and the three material parameters. It then records the current parameters and original geometry and copies the generator into a hidden temporary Geometry container. Packaging, material replacement, and fresh-instance testing all operate on that copy.

The script does not save the original HIP. The exception path is designed to remove the temporary copy and incomplete export files created by this run and restore the previous update mode / frame position. Before success, it also checks that the original generator's parameter values remain unchanged. “The original project is left untouched” here describes the script's design and checking scope; actual execution must still confirm it.

<a id="2-保留生成器参数面板并增加-ue-输出控制"></a>

### 2. Retain the generator panel and add UE output controls

The existing `pv_*` panel and geometry code are retained, including length / width / height, post grid, beams, trim, rails, entrances, UVs, bend, and placement controls. A new “UE Output and Materials” panel provides:

- Bake model name, default `Pavilion`.
- UE Bake content directory, default `/Game/PavilionGenerated`.
- Three optional UE material references for woodwork, trim, and base.

The three UE material strings use `unreal_ref` / `unreal_ref_class = MaterialInterface` tags so Houdini Engine can display the corresponding reference controls; the references may be left empty.

Primitive attributes `unreal_output_name` and `unreal_bake_folder` are appended at the output. When the user supplies UE materials, the script writes `unreal_material` according to `material_name`. These are output attributes passed to Houdini Engine; their final output names, material slots, and Bake locations still require testing in UE.

<a id="3-将三种简单材质放进发布副本"></a>

### 3. Put three simple materials inside the release copy

The original generator uses three project-level material paths. To prevent group members from receiving an asset without the original project's material network, the script creates a material network and three simple Principled Shader 2.0 materials inside the **release copy**, assigning them to woodwork, trim, and base by `material_name`.

The three old material paths in the release copy are cleared and hidden, and their template defaults are cleared as well, so new instances do not reintroduce project-level dependencies. This intentionally replaces material references in the delivered copy; it cannot be described as “all material values are preserved unchanged.” The original project's existing material parameters are outside this modification's scope.

The three embedded materials are solid-color placeholders for previewing and distinguishing components, not the original project's complete realistic texture package. UE users can choose their own materials or material instances through the three new references. Whether Houdini Engine translates / replaces those materials as intended remains part of UE acceptance testing.

<a id="4-在导出前后核对造型与-uv"></a>

### 4. Check shape and UVs before and after export

The script creates geometry fingerprints for the original generator, prepared copy, and freshly reloaded instance, checking:

- Point positions `P`.
- Point-index order for faces and face corners.
- Existing vertex `uv`, `uv_rest`, and `N` values.
- Semantic attributes such as `name`, `part`, and `material_name`.
- `piece_id` and `uv_island`.
- Primitive groups and membership sorted by group name.

It also checks that output is nonempty, vertex UVs / normals exist and contain finite values, and material paths really point inside the asset. Because material paths are intentionally replaced in the release copy, the original `shop_materialpath` strings are not included in the fingerprint items that require identical shape / UVs.

These checks are intended to demonstrate that packaging has not changed existing geometry or UVs. They do not prove that every parameter combination will preserve the same atlas layout.

<a id="5-显式审计外部依赖"></a>

### 5. Explicitly audit external dependencies

The script checks node references, file references, and project paths in string parameters, rejecting residual original-generator paths, project-directory references, or user disk paths while allowing Houdini's own resources and references to definitions inside the asset.

There is an implementation boundary here: `createDigitalAsset(ignore_external_references=False)` does not itself replace a complete dependency check. The script therefore includes explicit checks, but actual execution and acceptance tests are still required to determine whether they cover every dependency encountered during native execution. Copying the subnet alone is not enough to claim that the asset is fully portable.

<a id="6-保存定义并计划用重新加载的新实例验收"></a>

### 6. Save the definition and plan acceptance tests using a freshly reloaded instance

The script calls Houdini's native `createDigitalAsset` to save parameter templates and asset contents. Save options include preserving parameters / initial contents, using current values as initial values, and locking the definition contents for new instances. Code review has addressed the lock state when saving definitions, restoration of current parameter values, and filtering GUI parameters.

The planned acceptance test does more than inspect the temporary copy: it destroys the temporary asset instance, uninstalls and reinstalls the newly written asset file, then creates a `TEST_INSTANCE` and checks:

1. Whether the current parameters have become the new instance's initial values.
2. Whether the new instance's default geometry / UVs match the original generator.
3. Whether changing length, width, and height individually changes the geometry while UVs / normals / internal materials remain valid.
4. Whether restoring the parameters restores the original geometry fingerprint.
5. Whether the fresh instance still has no detected external dependencies.

The current code perturbs the three dimensions by length ×1.12, width ×1.10, and height ×1.08. These are native tests awaiting execution; seeing the source file is not enough to record them as passed, nor may they be expanded into a claim that “all structural parameters and extreme ranges have been tested.”

The success branch writes the actual Houdini version, license category, source-code digest, saved parameters, and validation status into the asset's `PackageManifest.json`, then generates a share ZIP containing the HDA, README, and manifest. This step can be marked complete only after successful execution produces those actual artifacts.

<a id="已经完成的离线检查"></a>

## Completed offline checks

The offline validation record (`offline_validation.json`, delivered in the session) explicitly distinguishes the following states:

| Check | Conclusion supported by current evidence |
| --- | --- |
| Python syntax | Passed. |
| Reconstruction from the single-line Python Shell text | Passed; the reconstructed code matches the delivered `.py`. |
| Offline length / width / height driving checks for the current source algorithm | Passed; these are source-algorithm checks under offline / mocked HOM conditions, not native HDA Cook. |
| Current source algorithm geometry statistics | 69,964 points, 69,190 quads, 387 components. |
| Native Houdini HDA export | `pending user execution`. |
| UE Cook / Bake | `not tested`. |

The source-code ZIP's members and ZIP CRC have been checked. It contains the packaging `.py`, the copyable Python Shell text (`PASTE_HDA_PACKAGER.txt`, delivered in the session), and `offline_validation.json`. ZIP integrity proves only that the source archive is readable, not that HDA functionality has passed acceptance tests.

As of this compilation, the visible deliverables contain no `.hda`, `.hdalc`, or `.hdanc` binary, no success log for this native fresh-instance test, and no UE Bake result. The script's `SUCCESS` output text and the README template stating that fresh-instance tests have passed are preset text in the success branch, not actual execution evidence.

<a id="许可与-ue-使用边界"></a>

## Licensing and boundaries of UE usage

The HDA file extension is constrained by the Houdini license category used for creation:

| Creation license | Output selected by this script | Documentation boundary |
| --- | --- | --- |
| Commercial | `.hda` | Must be used with the recipient's Houdini Engine plugin, runtime environment, and applicable license. |
| Indie | `.hdalc` | A Limited Commercial asset; it must not be described as unconditionally interchangeable with Commercial assets in every pipeline. |
| Apprentice / noncommercial / education category | This script for ordinary UE group sharing stops packaging | This is a limitation of this script for its ordinary sharing target; it does not mean that every educational environment lacks a dedicated Engine usage route. |

Changing the extension cannot turn `.hdalc` / `.hdanc` into a commercial `.hda`. A Houdini software license is also not the same as the author's code / asset redistribution license. The publisher must still specify terms for reuse, modification, and redistribution; without an authorization basis, it cannot be described as “MIT licensed” or “unrestricted commercial use.”

The UE workflow is to Cook the Houdini Engine asset in the editor and use the component's Bake function to create static meshes. The Bake entry point comes from Houdini Engine; this work does not implement a separate Bake plugin. Dependencies and uses must be explained separately for the unbaked procedural asset and the baked static meshes.

<a id="目前未完成不能外推的内容"></a>

## Items not yet complete and claims that cannot be extrapolated

- No HDA binary and successful manifest produced by actually running this script have been obtained.
- Native Houdini acceptance tests for reloading the definition, creating a fresh instance, perturbing the three dimensions, and restoring them have not been completed.
- UE acceptance tests for import, Cook, dimension adjustment, material references, material slots, output names, Bake directory, and baked static meshes have not been completed.
- Installation has not been tested on another group member's machine; it cannot be claimed that the asset “works directly in any UE environment after download.”
- The asset is currently an open-roof pavilion framework, without realistic textures, automatic collision, or LOD. There are no corresponding Nanite, collision, LOD, or performance test results.
- UVs offer dimension-based tiling and an independent atlas approach. Atlas mode may repack after structural dimensions or component counts change; unchanged pixel positions in a painted atlas cannot be promised after arbitrary edits. Unique hand-painted textures should be made after confirming the structure.
- No native tests cover every structural parameter, extreme dimension, and combination. The dimensional framework may include overhangs or trim, so a parameter-response check cannot be reduced to “the final bounding box must exactly equal a slider value.”
- The whole model has not been forcibly Packed, and the historical 337 components have not caused 337 extra UE outputs to be created; actual final splitting and material behavior remain subject to UE testing.
- There is no evidence of a successfully published, directly usable HDA Release from this work. Source-script upload, source-archive download, and HDA asset publication must be recorded separately.

<a id="需要纠正的表述"></a>

## Statements requiring correction

| Easily misrecorded statement | Accurate wording to use |
| --- | --- |
| “The pavilion HDA is finished and ready to send to the group.” | “The pavilion HDA packaging source script has been delivered; native export and UE acceptance remain pending.” |
| “An HDA download package has been sent.” | “The current delivery is a source-script archive; the actual HDA share ZIP must be generated by a successful script run in Houdini.” |
| “The original subnet has 7 internal nodes.” | “The original subnet has 6 internal nodes, with the main chain from `PAV_BUILD` to `output0`.” |
| “Reverse is required for the formal output.” | “In the current project, `reverse2` follows the UV checker preview branch and is not included in the formal `OUT_PAVILION` main chain.” |
| “337 components and 69,190 faces are the same default configuration.” | “337 / 59,674 is the historical default record; 387 / 69,190 is the offline result for this different parameter snapshot.” |
| “Fresh-instance and length / width / height tests have passed.” | “The corresponding acceptance logic is written in the script; a native success log for this run has not been obtained. Offline source-algorithm dimension checks have passed.” |
| “All materials and paths are packaged unchanged.” | “The original project remains unchanged; the release copy uses three internal placeholder materials and provides optional UE material references.” |
| “An HDA is a UE Blueprint / standalone runtime plugin.” | “It is a Houdini Digital Asset cooked by Houdini Engine in the UE editor, which can then be baked into static meshes.” |
| “Changing the suffix makes Indie / noncommercial assets universal.” | “The extension reflects the license category; renaming cannot convert the license.” |
| “UVs never move after any parameter changes.” | “The default packaged shape is intended to be checked value by value against the original UVs; the atlas may still repack after structural edits.” |

<a id="下一次更新应补入的实际证据"></a>

## Actual evidence to add in the next update

After running this script in Houdini, record the native version / license, actual generated HDA filename, successful manifest, and fresh-instance and dimension-test logs. On failure, record the specific stage and error and retain the incomplete status. Then record the UE and Houdini Engine plugin versions, import / Cook screenshots, parameter response, material results, and checks on baked static meshes. Until those results are obtained, retain the conclusion: “source script complete; native and UE acceptance pending.”

<a id="参考"></a>

## References

This GitHub update publishes text records only. The session-delivered filenames below are an index; script source, models, and asset binaries are not uploaded in this commit.

- Packaging source script (`build_share_hda.py`, delivered in the session)
- Copyable Python Shell text (`PASTE_HDA_PACKAGER.txt`, delivered in the session)
- Offline validation status (`offline_validation.json`, delivered in the session)
- [SideFX: SopNode / createDigitalAsset](https://www.sidefx.com/docs/houdini/hom/hou/SopNode.html)
- [SideFX: HDADefinition](https://www.sidefx.com/docs/houdini/hom/hou/HDADefinition.html)
- [SideFX: HDAOptions](https://www.sidefx.com/docs/houdini/hom/hou/HDAOptions.html)
- [SideFX: Houdini Engine for Unreal materials](https://www.sidefx.com/docs/houdini/unreal/materials.html)
- [SideFX: Houdini Engine for Unreal parameters](https://www.sidefx.com/docs/houdini/unreal/parameters.html)
- [SideFX: Houdini Engine FAQ and licensing](https://www.sidefx.com/faq/houdini-engine-faq/)
