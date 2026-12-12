<!-- language-switch:start -->
<p align="right">
  <a href="../../../../../records/project/2026-12-12-classroom-dream-retrospective/README.md"><kbd>中文</kbd></a> ·
  <a href="README.md"><kbd>English ✓</kbd></a> ·
  <a href="../../../../de/records/project/2026-12-12-classroom-dream-retrospective/README.md"><kbd>Deutsch</kbd></a>
</p>
<!-- language-switch:end -->

<a id="教室与梦境场景制作排错工具与分享完整复盘中文初稿"></a>

# Classroom and Dream Scenes: A Full Retrospective on Production, Troubleshooting, Tools, and Sharing (Chinese First Draft)

Compiled on: 2026-12-12. Project: **Ein Leben Mehr**. This version organizes the text first; the author will add image and video links individually afterward.

This record connects previously scattered work on scene production, Houdini assets, UV and material failures, parent–child animation binding, UE lighting tools, and public sharing. It is an interim summary based on the conversation visible in this session, screenshots and logs supplied by the user, static inspection of uploaded archives, and existing repository records; it does not amount to recovering the entire chat history. Processes whose dates cannot be established are recorded in sequence without inventing specific dates.

<a id="阅读入口"></a>

## Reading Guide

| Document | Contents |
| --- | --- |
| [01 Scene and Creative Process](01-scene-and-workflow.md) | Visual goals for the normal classroom and dream, division of production work, AI collaboration, shots, and existing results |
| [02 Desks, Chairs, Books, and UV Troubleshooting](02-uv-debugging.md) | From the 1126 baseline to failed attempts after screw/Boolean changes, actual errors, and the decision to stop |
| [03 New Assets in the 120 Project](03-imported-books-and-materials.md) | Added books and stationery, three externally imported branches, material-merging problems, and unfinished status |
| [04 WorldLook and SceneCue Compared](04-worldlook-scenecue.md) | Data models, curves, preview restoration, Rig, shared features, feature trade-offs, dependencies, and attribution limits |
| [05 Plugin Positioning and Sharing](05-sharing-and-attribution.md) | Finding the plugin again, the relationship between Python and Blueprints, package checks, Google Drive, attribution, and public introductions |
| [06 Timeline and Acceptance Evidence](06-timeline-and-evidence.md) | Historical successes, later failures, current unfinished work, screenshot numbers, and handoff rules |
| [Technical Addendum and Detailed Status](../../../RECENT_WORK.md) | Random desktop placement, details of old UV correspondence, later API pitfalls, Hard Light color mixing, and the pavilion HDA; read together with this directory’s latest decision to stop |
| [Image Directory and Instructions](images/README.md) | What each image should demonstrate, suggested filenames, and how to insert them |

<a id="项目做了什么"></a>

## What the Project Does

This project transforms an everyday classroom into a dream space that loses its sense of order and gravity. The normal state establishes familiarity through warm window light, arranged desks and chairs, worn surfaces, books, and schoolbags; the dream state retains recognizable classroom objects while changing spatial orientation, scale relationships, object poses, and warm/cool color relationships. Procedural modeling, cached animation, and lighting controls serve the needs of this scene.

The work spans Blender, Houdini, Substance 3D Painter, and Unreal Engine. The author is responsible for visual goals, scene composition, asset selection and adjustment, lighting/material troubleshooting, actual execution, and judging results; AI/Codex contributes code, diagnosis, method documentation, and tool implementation. References for external assets and third-party approaches must be stated separately.

<!-- 图 01：正常教室总览，建议文件名 images/01-classroom-normal.jpg -->
> Image 01 to be added: the finished normal classroom image.

<!-- 图 02：梦境教室总览，建议文件名 images/02-classroom-dream.jpg -->
> Image 02 to be added: a dream image whose objects can be matched to the normal state.

<a id="当前结果与未完成事项"></a>

## Current Results and Unfinished Work

| Work | Status at the Time of This Summary | Limits of the Evidence |
| --- | --- | --- |
| Normal/dream classroom visuals | Rendered images and screenshots of video sharing supplied by the user exist | Demonstrates that visual results have been produced; does not replace acceptance of all project branches and interactions |
| 1126 desks/chairs and classroom combination | Historically confirmed successful by the user | Retain the original record’s frame 20 and file-verification scope |
| Wallpaper spacing and three bookcase materials | Historical success within a limited scope | Native bookcase checks at frame 1 and confirmation of Painter use |
| UV reference update after moving classroom lights | A limited success occurred, followed by new problems after further editing | That success cannot be extended to later versions |
| Door-panel UV enlargement | Historically confirmed successful by the user | Native current-frame and Painter checks, not acceptance of a new full animation/UE version |
| Dual-Stash rigid following | Historically confirmed successful by the user | Driver points at integer frames 1–240; mesh spot checks at four frames |
| Desk/chair UVs after new screws/Boolean changes | Failed in this round; the author explicitly stopped | Do not automatically run the old repair tools again |
| Materials and UVs for new books/stationery in 120 | Unfinished | Native scripts reported empty output; the three external-asset branches received no success confirmation |
| SceneCue and WorldLook source comparison | Static comparison completed | Not an authorship determination or a full UE runtime validation |
| SceneCue appearing in the user’s UE | Screenshots confirm the presence of C++ classes and level Actors | Shows that it was loaded and placed; does not prove that every feature passed testing |
| Cleaned SceneCue sharing package | Prepared and checked for file integrity | Not recompiled or installation-tested on another computer |
| Google Drive sharing | Instructions provided; the author chose to upload it personally | No confirmation of an upload performed on the author’s behalf or of a public link |
| German-language community showcase | The user supplied a screenshot of the published post | The author still needs to add the actual public image and video links |

<a id="与仓库旧记录的关系"></a>

## Relationship to Earlier Repository Records

This is an additional retrospective. It does not overwrite previously successful work within its scope or mistake identically named nodes for the same version.

- [Main Houdini Log](../../../Houdini.md): the 1124/1125/1126 history of source geometry, UVs, exports, and merging.
- [2026-12-05 Wallpaper and Bookcase](../../houdini/2026-12-05-paper-bookcase/README.md): scoped replacement, separate UVs, and three materials.
- [2026-12-06 Lights and UVs](../../houdini/2026-12-06-classroom-lights-uv/README.md): source/reference correspondence, material slots, and rollback.
- [2026-12-06 AI Workflow](../../houdini/2026-12-06-ai-workflow/README.md): five layers of exploration and parametric asset examples.
- [2026-12-06 Corridor UVs](../../houdini/2026-12-06-corridor-uv/README.md): local tiled UVs and initial viewport results.
- [2026-12-09 Door-Panel UVs](../../houdini/2026-12-09-door-uv-centered/README.md): final-stage per-corner transformation and the actual export chain.
- [2026-12-09 Rigid Following](../../houdini/2026-12-09-rigid-follow-stash/README.md): stable identity, dual snapshots, and actual parent transforms.
- [Original Dream System Log](../../../Dream_System.md): earlier Blueprint Manager, material, and Sequencer work; it cannot directly be treated as SceneCue implementation documentation.
- [Environment Production](../../../Environment.md), [Materials](../../../Material.md), [Painter Scripting and Recovery](../../../Substance_Painter_AI_Codec.md), [Interaction UI](../../../UI_System.md), and [Packaging](../../../Packaging.md): existing project history is preserved; not all of it was revalidated this time.

<a id="本次记录的方式"></a>

## How This Record Is Written

The structure is “goal → actual structure → operations and failures → result → acceptance limits.” The existence of code, script completion, geometry that can cook, the user seeing an effect, painting in Painter, complete export, UE use, and installation on a third-party machine are recorded separately. In particular, offline mathematical checks must not be described as native Houdini success, nor the existence of a DLL as direct compatibility with every UE version.

This submission organizes documentation. It does not publish original projects, external models, private judgments from the chat, plugin binaries, or third-party source code, and does not modify any model or plugin implementation. Unfinished work remains unfinished, and failed attempts remain failures.

