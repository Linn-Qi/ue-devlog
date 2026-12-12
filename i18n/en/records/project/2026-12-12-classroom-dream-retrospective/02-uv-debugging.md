<!-- language-switch:start -->
<p align="right">
  <a href="../../../../../records/project/2026-12-12-classroom-dream-retrospective/02-uv-debugging.md"><kbd>中文</kbd></a> ·
  <a href="02-uv-debugging.md"><kbd>English ✓</kbd></a> ·
  <a href="../../../../de/records/project/2026-12-12-classroom-dream-retrospective/02-uv-debugging.md"><kbd>Deutsch</kbd></a>
</p>
<!-- language-switch:end -->

<a id="02桌椅书本与-uv-排错成功基线失败尝试与停止"></a>

# 02 | Desks, Chairs, Books, and UV Troubleshooting: Successful Baselines, Failed Attempts, and Stopping

[Back to Overview](README.md)

**Conclusion of this round: the desk/chair UV repair after adding hardware/Boolean changes did not pass user acceptance. The user explicitly stopped this round and moved to another, more stable project. Do not treat the following as a successful tutorial that can simply be rerun.**

<a id="1-先保护已经成功的历史结果"></a>

## 1. First Protect Historically Successful Results

The repository’s [Main Houdini Log](../../../Houdini.md) records that the complete 1126 combination came from the correct desk/chair and classroom sources. At the time, complete asset records were transplanted while other project contents were protected; all UVs were not regenerated. The user approved the combined shape at frame 20.

There were later separate scopes of success: wallpaper spacing and the bookcase, the corresponding light reference, door-panel UVs, and rigid following. Every success concerns one version and a defined scope; later model replacements or Boolean changes do not automatically inherit all acceptance from earlier versions.

An early conversation also requested “lower the chair a little, like the desk.” This was a scale/position adjustment, separate from the later UV failure. The evidence visible in this session does not establish the final value or acceptance of that adjustment, so it is not recorded as an independently completed result.

<a id="2-书本闪烁从-uv-怀疑回到生成代码"></a>

## 2. Book Flickering: From Suspecting UVs Back to the Generator Code

During the 1126 stage, the user reported flickering desktop books in UE and suspected that the cover and bottom formed two nested shells. Temporarily hiding the old `chair` and keeping only `chairuv` did not stop the flickering. This means that this hiding operation did not eliminate the symptom; it does not rule out duplicate faces or other overlaps inside an individual asset.

The initial attempt changed a final replacement branch, but the Shell repeatedly reported:

```text
hou.InvalidInput: Invalid input.
```

Later diagnosis showed that one error occurred at `setInput` in `install_book_fix`: the attempted input port was 1, the source was `attribwrangle6`, and the receiving node had been deleted or could not be obtained. The production chain at the time remained:

```text
BOOK_FIRST_FRAME_REPLACEMENT → pack3 → rop_alembic1
```

This only proves an error during wiring and installation at that time, not a repaired book UV layout. Connecting a newly named node at the end is no substitute for checking the source code.

The user then explicitly corrected the scope: the largest book looked relatively normal in UE, while the main problems were the medium and smaller books. `python2` and `BF2_python2` should be inspected, preserving dimensions, original animation, and overall appearance while fixing the generating logic individually. The user subsequently requested rebuilding a simple book that could bend without overlapping surfaces. This stage lacks final native and UE success confirmation and cannot be recorded as “flickering completely resolved.”

The principle is that moving UV islands does not move 3D surfaces when coplanar or nearly coplanar shells exist. Resolving geometric overlap requires checking how the generator constructs the cover, page block, edges, and thickness. Screenshots cannot uniquely establish that all flickering comes from coplanarity; isolated asset validation is still needed.

<!-- 图 05：书本原始闪烁或重叠；图 06：源 Python 节点及报错 -->
> Images to be added: the original book problem, the two Python branches, and wiring-error logs.

<a id="3-新螺丝和开孔后的桌椅问题"></a>

## 3. Desk/Chair Problems After New Screws and Holes

The user added small parts and holes to existing desks and chairs, describing leg structures, screws/nuts, hardware slots, and Boolean operations. The relevant network contained branches such as `STABLE`, `SETTEL`, `MOVEABLE`, `MOVEABLE1`, and `subnet1`; some screenshots showed `LEG_DOWN`, `BOLT_NUT`, `CUTTERS_6`, `boolean1`, `mirror1`, and multiple Merges.

The user first supplied a multipart `outside` archive, later a multipart `uv_fix` archive, and explained that contents had been copied from `other` to `UVFix`. Object names, saved filenames, and variables retained in an old Shell therefore cannot identify the current project.

The constraint remained clear throughout: preserve existing materials, animation, and the main model, and repair problems caused by the new operations. In the final request, the user narrowed the scope further: focus on the two new chair screws and related holes; if there was no improvement, stop rather than spend more production time on these details.

<a id="4-为什么旧参考容易失效"></a>

## 4. Why the Old Reference Easily Becomes Invalid

Transferring rest-reference UVs to animated geometry requires correspondence between actual faces and local face corners. Equal point counts or face counts alone do not prove correspondence; Boolean operations can also create new faces, split old faces, change order, or affect reduction.

In one offline/log record, statistics for the current geometry and old reference were:

| Data | Points | Faces | Face Corners |
| --- | ---: | ---: | ---: |
| Current geometry | 887,516 | 778,701 | 3,180,850 |
| Old reference | 800,880 | 752,180 | 3,034,720 |

These numbers describe only that inspected version; they must not be reused as fixed counts for all `uv_fix` projects. They show that UVs could not then be overwritten directly by old global indices.

Verified old faces can reuse old UVs; new cuts and new parts need their own layouts and material assignments. But “finding the nearest surface” does not automatically guarantee finding the same chair back, instance, or face corner, especially with repeated desks/chairs, thin shells, upper/lower surfaces, and animated poses.

<a id="5-真实失败记录"></a>

## 5. Actual Failure Records

| Observed Symptom/Error | What Can Be Confirmed | What Cannot Be Claimed from It |
| --- | --- | --- |
| `'NoneType' object has no attribute 'destroy'` | Cleanup attempted deletion through an empty node reference; the script failed | That the UV algorithm had run or the displayed result had updated |
| `DESK_UV_TEMP_INPUT 输出为空` | The temporary input received no usable geometry in that run; the script stopped | That the original project model did not exist or all branches were broken |
| `有1254个面找不到可靠旧表面，未接入` | Mapping checks failed and production wiring was not completed | That it was merely an ignorable warning or the rest of the final image was already repaired |
| `hou.OperationFailed: Error while cooking` | A node cook failed; the specific node error is needed for attribution | That the sole cause must be the UV type, Manual mode, or one fixed node |
| The Shell showed consecutive `...` prompts | Python was at a multiline/continuation prompt | That the dots alone show repair in progress or a frozen application |
| Retries depended on `repair()` in memory | The code depended on prior Shell state and might run an old function or have no function at all | That this was a complete, standalone repair tool runnable after restart |

Examples in the log for the 1254 unmatched faces had empty material paths, while the nearest old face used `/mat/IRON`, at a distance of about 0.12 scene units. This proves distance and material differences for those examples; it does not justify changing every face with an empty material to IRON or assuming old UVs are safe to reuse just because they are “nearest.”

<a id="6-一次关键的连接审计"></a>

## 6. One Key Connection Audit

The current connection report supplied by the user showed:

```text
edit5 + edit2 → merge4
merge4 + UV_VERIFIED_REFERENCE_1124
  → DESK_FINAL_UV_ON_ANIMATED_DESKS
  → DESK_FINAL_divide2 → 后续桌椅处理

保留书纸笔分支 + 桌椅减面结果
  → DESK_FINAL_REPLACE_DESKS_ONLY
  → uvquickshade1（显示）
  → divide1 → 后续导出链
```

The report contained no `UVF_FIXED_REFERENCE`, `UVF_UV_ON_CURRENT_ANIMATION`, or `UVF_CLEAN_BIND_METADATA`. The original UV node still used the old reference. One concrete explanation for “lots of code ran, but nothing happened” is therefore that, at least when this report was made, the proposed repair had not successfully entered the active chain.

The texture scale on `uvquickshade1` was `(1, 240, 1)`. This value already appears in an earlier approved baseline; it cannot be treated as a new root cause simply because it looks unusual, nor changed without authorization while repairing the chair.

<!-- 图 07：桌椅棋盘破碎；图 08：实际活动链与日志 -->
> Images to be added: the broken checker pattern on the chair back/seat after adding hardware, the current display node, and the old reference connection.

<a id="7-最后一次有限尝试与停止"></a>

## 7. The Final Limited Attempt and Decision to Stop

The user requested rereading the GitHub history and then the current archive, with only one more attempt. Offline inspection could read saved HIP node records and some locked geometry, checking historical correspondence methods, metadata, and connections; the execution environment lacked Houdini/hython and could not perform a native cook.

No success confirmation was received in the end. The user explicitly reported failure and switched to another file with more stable UVs. **This was a decision to stop, not an invitation to keep extending the debugging.** Old repair code from this round should not run automatically in subsequent projects, nor should failure evidence be removed and the result rewritten as “finally resolved.”

<a id="8-本轮暴露出的脚本问题"></a>

## 8. Script Problems Exposed in This Round

- `hou.Attrib.typeInfo()` and `setTypeInfo()` were unavailable; an earlier mock environment incorrectly allowed nonexistent APIs. The repository’s door-panel record had already identified this, and it should not recur in this round. Mock checks cannot replace actual HOM.
- Bulk vertex-array order across geometry details cannot be assumed to match traversal by primitive/local corner. UV protection and correspondence should use actual face corners.
- When mapping fails, clearly print “not connected,” rather than imply the effect is active with DONE or successful node creation.
- Report empty output, missing nodes, geometry cook failures, correspondence failures, and material problems separately; do not combine them into one generic error.
- Scripts must be self-contained and explicitly target the Houdini Python Shell; do not rely on old `repair()`, variables from a preceding fragment, or repeated patching.
- On failure, restore connections, display state, and update mode; deleting the original reference is not cleanup.
- Broad geometry protection is necessary, but if delivery keeps turning into long scripts and diagnostic loops without visible improvement, stop promptly and recheck the target input and technical direction.

<a id="9-未来若重新授权才采用的路径"></a>

## 9. A Future Path Only If Newly Authorized

First validate on one uninstanced, unreduced chair prototype: accurately compare before and after the Boolean, identify preserved old faces and new cuts, retain original UVs on old faces, and handle new parts/cuts separately. Accept the single object, representative animation frames, and export in stages. These are handoff principles only; no repair has been restarted, and no new automatic repair tool has passed.

<a id="10-本会话实测细节补充"></a>

## 10. Additional Measured Details from This Session

Also see [Measured Old-UV Correspondence and Cache Failures After Boolean Changes](../../houdini/2026-12-10-desk-boolean-uv/README.md) and [Random Desktop Book-Stack Placement](../../houdini/2026-12-09-desktop-books-random/README.md). Their many exact face-corner correspondences are offline data and do not change this page’s final failure and stopping conclusion.

