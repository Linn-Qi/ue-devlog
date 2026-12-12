<!-- language-switch:start -->
<p align="right">
  <a href="../../../../../records/project/2026-12-12-classroom-dream-retrospective/06-timeline-and-evidence.md"><kbd>中文</kbd></a> ·
  <a href="06-timeline-and-evidence.md"><kbd>English ✓</kbd></a> ·
  <a href="../../../../de/records/project/2026-12-12-classroom-dream-retrospective/06-timeline-and-evidence.md"><kbd>Deutsch</kbd></a>
</p>
<!-- language-switch:end -->

<a id="06时间线证据与后续交接"></a>

# 06 | Timeline, Evidence, and Future Handoff

[Back to Overview](README.md)

<a id="1-时间线如何阅读"></a>

## 1. How to Read the Timeline

“Existing record” means the repository already has an independent log; “user feedback” means execution or visual judgment came from the author; “static check” means reading uploaded files and source; a “discussion proposal” has not directly become a completed result. Numbers in filenames are not reliable event dates. Several recent processes lack exact timestamps, so they are listed below in conversation order.

<a id="2-已有历史成果索引"></a>

## 2. Index of Existing Historical Results

| Date/Stage | Work | Existing Evidence and Scope | Entry |
| --- | --- | --- | --- |
| Early UE project | Environment, materials, interaction, dream Manager, Sequencer, packaging | Original repository logs and screenshots; not all were revalidated this time | [Environment](../../../Environment.md), [Materials](../../../Material.md), [UI](../../../UI_System.md), [Dream](../../../Dream_System.md), [Packaging](../../../Packaging.md) |
| 2026-11-18 | Installation, compilation, and exploration of WorldLook/SceneCue | User recollection and PowerShell screenshots; headers of the currently uploaded DLLs allow checking build order | [Plugin Comparison](04-worldlook-scenecue.md) |
| 2026-11-24 | UV correspondence after changing desk/chair counts; books bypassing the old whole-scene UV overwrite | Historical scoped correspondence, saving, and user preview approval; not a general repair for arbitrary topology | [Main Houdini Log](../../../Houdini.md) |
| 2026-11-25 | Correct classroom-body UVs entering the original main animation chain, preserving subdivision, etc. | User confirmed 40 frames, over 4 GB, export taking over ten minutes, and showed SP/UE; not automated certification of every face at every frame | [Main Houdini Log](../../../Houdini.md) |
| 2026-11-26 | Complete 1126 combination | Transplant of all `/obj/other` records and file checks; user confirmed shape at frame 20 | [1126 Archive](../../../../../records/houdini/2026-11-26-1126-merge/manifest.json) |
| 2026-11-26 | Painter old plaster, scripting, and save recovery | Missing-resource, API/scope problems and saving restored after placeholder PNG recovery; material-detail recovery handled separately | [Painter Log](../../../Substance_Painter_AI_Codec.md) |
| 2026-12-05 | Wallpaper spacing, bookcase rebuild, three materials | Wallpaper cooks at frames 47/1; six bookcase stages at frame 1, 462 quads, and confirmed painting in Painter | [Wallpaper and Bookcase](../../houdini/2026-12-05-paper-bookcase/README.md) |
| 2026-12-06 | AI-assisted workflow and parametric pavilion | Native execution and one bending-UV check; not extended to certification of every asset/UE scene | [AI Workflow](../../houdini/2026-12-06-ai-workflow/README.md) |
| 2026-12-06 | Corridor wall/floor/ceiling UVs | Initial user feedback indicated viewport improvement; complete final logs and export rechecks are missing | [Corridor UVs](../../houdini/2026-12-06-corridor-uv/README.md) |
| 2026-12-06 | Classroom UV correspondence after moving lights | Native V2 success at frame 1; later source editing broke it again, and new correspondence issues must be assessed separately | [Lights and UVs](../../houdini/2026-12-06-classroom-lights-uv/README.md) |
| 2026-12-09 | Door-panel UV enlargement at the center of the original atlas | 6129 corners modified at frame 240, door wood faces occupying 14.53%, and Painter user confirmation | [Door Panel](../../houdini/2026-12-09-door-uv-centered/README.md) |
| 2026-12-09 | Dual-Stash rigid following | Template points at integer frames 1–240; actual mesh at frames 1/25/48/240, with local maximum error about 1.41e-6 | [Rigid Following](../../houdini/2026-12-09-rigid-follow-stash/README.md) |

This table summarizes the original records without claiming that everything has passed again in the current project. In particular, an old successful classroom export does not replace acceptance of new desks/chairs, new books, or later material slots.

<a id="3-本次对话的后续过程"></a>

## 3. Subsequent Process in This Conversation

| Order | Goal and Input | What Happened | Final Status |
| --- | --- | --- | --- |
| A | 1126 book flickering | Hiding old chair was ineffective; wiring script produced InvalidInput; user requested changes to python2/BF2_python2 source generators | No final repair confirmation |
| B | New hardware/holes on outside desks/chairs | Five archive volumes provided and nodes read; repeated temporary-input/mapping/cook failures | Unsuccessful |
| C | Final uv_fix attempt | User requested reading history first, then targeting only the new chair screws and holes | User confirmed failure and requested stopping |
| D | Switch to project 120 | Preserve existing desks/chairs; only new book/stationery materials and UVs | Scope later narrowed |
| E | Three externally imported assets | Read booookl, post, booookl1; found clues to downstream material merging; native execution reported empty output | Unfinished, not restarted |
| F | Recover a satisfactory lighting/weather tool | Moved from multiple BPs in Content to SceneCue/WorldLook in Plugins; searched history fragments | Confirmed multiple layers of assets and implementation |
| G | Upload instructions and complete SceneCue | Read documentation, C++, Python, DLL; prepared candidate package | Static checks completed, not cross-machine installation validation |
| H | Upload WorldLook and SceneCue together | Compared structure, features, dependencies, defaults, and times | Comparison of the two specific uploaded packages completed |
| I | Share with group members | Discussed GitHub and Drive; author chose to upload to Drive personally; Chinese/German introductions and tables | Text prepared; download link unconfirmed |
| J | Normal and dream showcase | User supplied finished-image screenshots, video preview, and German community post | Visual and public-presentation evidence exists |
| K | This record | Author requested detailed documentation on GitHub, first in Chinese, with images to follow individually | Documentation task for this directory |

<a id="4-哪些事情不能混成一个成功"></a>

## 4. What Must Not Be Collapsed into One “Success”

| Evidence Level | What It Proves | Example in This Project |
| --- | --- | --- |
| Source reading | Data structures and code paths exist | SceneCue Lane, Preview/Restore, Rig |
| File integrity | Identity of retained content, archives, or DLLs | Per-file package hashes, ZIP CRC |
| Offline mathematics/simulation | Some behavior of the tested algorithm and synthetic data | Book face counts and UV rectangle layout; a counterexample where mocks previously allowed nonexistent APIs |
| Native node execution | Actual execution for specified frames/inputs | Six bookcase stages and the door panel’s current frame |
| User approval of an image | The specific observed content meets the requirement | Normal classroom, dream image, Painter door-panel layout |
| Export/downstream use | The corresponding file passed through the actual output chain and was usable | Historical 40-frame classroom export; not a substitute for new assets in 120 |
| Third-party installation | The other person’s environment can load it and operate as instructed | No such confirmation currently exists for SceneCue |

Any new record should preserve these distinctions. Mere “execution completed” or node creation does not prove that the repair affects the current display/export chain.

<a id="5-源文件与产物身份"></a>

## 5. Identity of Source Files and Outputs

These are checksums of archives analyzed in this session, provided for people holding the same files to compare. They are not download addresses, author identity evidence, or runtime guarantees. These large files were not uploaded in this session.

| File/Output | SHA-256 |
| --- | --- |
| SceneCue.7z (identical in both uploads) | `43a2f35216989ae53b8748c3d65c6f0b7bd5be1b02ed12e7ce7980e9ae585974` |
| WorldLook.7z | `94612901dd024f1788845fa0215814db8910442b0fb2b6a4c4c8d4974725189f` |
| SceneCue_UE5.6.1_Win64_review.zip | `9da03cd2cb2d8f3c6ff42bd87c61fec772fb66ac64ddef59db2a390ea33884da` |

Houdini-specific face numbers, old UV ranges, full project paths, and non-general installers are not published here as reusable interfaces. A different project requires a new audit; a matching filename or old hash cannot bypass checks.

<a id="6-以后继续时保留的规则"></a>

## 6. Rules to Preserve When Continuing

1. First confirm exactly which task is being resumed. Neither the last failed desk/chair task nor the 120 books task has automatically restarted.
2. Check the latest relevant success record, then read the actual active project and final output; do not overwrite newer results with an earlier correct source.
3. Strictly protect completed materials, UVs, animation, paper spacing, the bookcase, and material-slot/group order; do not unwrap the entire scene again for one local problem.
4. Provide self-contained code with an explicit execution environment, one target, and a rollback; the user needs a complete copyable block independent of old Shell variables.
5. Report native empty output separately, naming the specific node and actual error; do not say a model visibly present to the user does not exist.
6. Compare UVs using actual primitives/local face corners; validate normals and tangents against expected motion, without confusing them with UV coordinates.
7. Check material groups, face material paths, Painter Texture Sets, and UE slots separately; do not merely change Cd or reorder existing slots alphabetically.
8. For SceneCue, record C++, generation scripts, Blueprints, Cue, curves, level instances, and dependencies separately; do not infer containment from names.
9. Do not exaggerate reference relationships, tool maturity, or failure status beyond the evidence to encourage the author; likewise, do not turn technical faults into judgments of personal ability.
10. Routes explicitly stopped by the user remain stopped. New troubleshooting, plugin deletion, publication, or project changes require a new explicit task.

<a id="7-当前可选择的后续事项"></a>

## 7. Currently Optional Follow-Up Work

- Add images, captions, and project-video links individually to this Chinese retrospective.
- Add actual reference sources and download links, clarifying whether the shared material is the plugin implementation or final visual presets.
- If SceneCue is demonstrated later, record actual Director/Cue operations: capture endpoints, different channel timing, Preview/Restore, and actual results item by item.
- If changing target UE versions, compile and installation-test for that environment; do not falsify the module BuildId.

These items are for handoff only and were not performed during this documentation work.

