<!-- language-switch:start -->
<p align="right">
  <a href="../../../../../records/houdini/2026-12-09-lamp-uv-followup/README.md"><kbd>中文</kbd></a> ·
  <a href="README.md"><kbd>English ✓</kbd></a> ·
  <a href="../../../../de/records/houdini/2026-12-09-lamp-uv-followup/README.md"><kbd>Deutsch</kbd></a>
</p>
<!-- language-switch:end -->

<a id="教室灯-uv-与位置调整后续审计补记"></a>

# Classroom Light UVs and Position Changes: Follow-up Audit Notes

Compiled on 2026-12-12. This page adds light-UV audit material that had not yet been archived. **It does not replace the December 6 record of local success or claim that the subsequent regression has been fixed.**

<a id="旧成功与后续回归应分开"></a>

## Separate the Earlier Success from the Later Regression

The [December 6 record](../2026-12-06-classroom-lights-uv/README.md) confirms connection of the new V2 UV reference on frame 1 at that time, 0 out-of-range final UV corners, and preservation of paper spacing. The user later changed the upstream light position again and reported another UV problem plus changed UE material-slot indices. The latter remains a separate unresolved issue.

The user's original 18 UE slot indices remain protected against the [original material-slot manifest](../../../../../records/houdini/2026-12-06-classroom-lights-uv/material_slots.json). Do not infer UE slots from the enumeration order of new groups or equate the same set of material names with identical imported indices.

<a id="补充审计的实际数据"></a>

## Actual Data from the Supplemental Audit

The existing audit summary concerns inputs captured at frame **240**:

| Data | Current input | Original reference |
| --- | ---: | ---: |
| Points | 18,889 | 14,813 |
| Faces | 24,145 | 20,444 |
| Face corners | 88,033 | 72,679 |
| Light faces | 3,820 | 737 |

A further 618 non-light ceiling faces were identified, and ordered topology and label checks were completed for 19,263 other input faces. The audit plan preserves the bookcase's existing position offset of approximately 0.04 rather than reverting an approved bookcase placement for the light-UV task.

These are captured inputs and offline correspondence data. They must not be presented as final subdivided, reduced, or exported mesh counts, and they do not certify that the native final output at frame 240 passed validation.

<a id="准备的处理方案和已做检查"></a>

## Prepared Approach and Checks Performed

Scripts were prepared for local light-UV writing and final replacement, intended to affect only lights and protect non-light geometry, UVs, materials, and group order. The offline summary records 2,519 light UV charts, with separate 2048-pixel raster overlap tests for the housings and tubes, both returning 0.

Mock HOM write tests cover the actual captured light geometry, protection of non-light objects, and rejection when changes to non-light positions, UVs, materials, or group order are injected. These are offline algorithm and protection tests. Raster overlap detection also does not prove that continuous geometry is intersection-free at arbitrary precision.

The current environment has no native Houdini. Actual cloning of the deformation chain, final cooking, full-animation checks, formal export, and UE acceptance have not been completed. Prepared scripts or the status `prepared_pending_native_Houdini` must not be recorded as a successful repair.

<a id="已发现的归档兼容性问题"></a>

## Identified Compatibility Issue in the Archive

The archived `audit_export_shell.py` still calls `hou.Attrib.typeInfo()`. Later documentation checks and a native error show that it cannot be treated as an available HOM API. This audit script has no native success evidence and should not be pasted and executed unchanged.

Read attribute metadata with verified methods such as `dataType()`, `size()`, `qualifier()`, and `options()`, as appropriate to the actual task. When setting UV texturecoord semantics, use a confirmed VEX/HOM route. Do not remove UV, material, or topology protection to bypass an API error.

This record corrects the usage notes while preserving the historical script. It does not claim that the old script was rewritten or that native regression testing was completed as part of this archival update.

