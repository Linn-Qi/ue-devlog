<!-- language-switch:start -->
<p align="right">
  <a href="../../../../../records/project/2026-12-12-classroom-dream-retrospective/05-sharing-and-attribution.md"><kbd>中文</kbd></a> ·
  <a href="05-sharing-and-attribution.md"><kbd>English ✓</kbd></a> ·
  <a href="../../../../de/records/project/2026-12-12-classroom-dream-retrospective/05-sharing-and-attribution.md"><kbd>Deutsch</kbd></a>
</p>
<!-- language-switch:end -->

<a id="05找回插件打包与分享到底分享哪一部分"></a>

# 05 | Finding the Plugin Again, Packaging, and Sharing: Which Part Is Actually Being Shared?

[Back to Overview](README.md)

<a id="1-最初的混淆"></a>

## 1. The Initial Confusion

The author remembered downloading/installing through PowerShell and repeatedly troubleshooting until reaching a satisfactory result, and wanted to find that version again to share with group members. Disk screenshots showed both multiple `BP_Lighting_Dream*.uasset` files and `SceneCue`/`WorldLook` plugin directories. These are different types of files; selecting a single Blueprint does not establish that the complete installable plugin has been found.

| Name/File | What It Is | Can It Represent the Final Result Alone? |
| --- | --- | --- |
| `.uplugin` | Plugin descriptor | No; modules and corresponding resources are also needed |
| `Source/` | C++ implementation and build descriptions | Documents the implementation; the target computer may need to recompile |
| `Binaries/Win64` | Editor modules built for a particular engine build | Does not replace source, configuration, and content |
| `Tools/create_scene_cue.py` | Tool that creates Cue and Blueprint assets in the UE editor | Not the rendering itself or an installer for the whole project |
| `SceneCueSheet`/Cue asset | Data such as channel endpoints, curves, and duration | Also needs the corresponding Director, bindings, and resources |
| `BP_Lighting_Dream` and numbered versions | Blueprint assets in the user’s project | The two plugin packages did not establish their parent classes/dependencies; origin cannot be determined by name |
| Level Actors and adjusted parameters | The state actually used | Often saved in the level or assets, not automatically written back to C++ source |

Python, C++, Blueprints, and parameter adjustments can coexist: C++ defines functionality, Python builds assets, Blueprints expose or extend classes, and the author tunes the final result in instances/assets. Using Python tools does not mean there is no C++ plugin; adjusting a Blueprint does not mean those changes were automatically written back into the sharing archive.

<a id="2-查找历史记录的过程"></a>

## 2. The History Search Process

PowerShell history keyword searches were first provided for SceneCue, WorldLook, create_scene_cue, and BuildPlugin. The user’s screenshots did find installation/build fragments, including SceneCue source installed, the target plugin directory, a backup directory, and BuildPlugin.

The full release-package output location was not reliably recovered, however. Repeated history searches required multiple user operations without resolving “which package should be shared now,” so the approach shifted to inspecting the currently uploaded plugin directories and archives.

The old directory in the screenshots belonged to the November 18 project; the plugin directory in the current screenshots belonged to the later 11.30 project. A historical installation directory cannot be treated as today’s only location of use, nor can this work claim direct search access to all the user’s ChatGPT history. Available sources were the currently visible conversation, uploaded files, screenshots, and connected repository.

<a id="3-当前实际找到了什么"></a>

## 3. What Was Actually Found

- SceneCue’s descriptor, INSTALL, README, followed by the complete archive.
- The complete WorldLook archive.
- SceneCue’s three C++ classes and Director/SkyRig level objects already visible in the user’s UE.
- Source comparison showed neither package is the other’s runtime module dependency. It is therefore incorrect to say “WorldLook must also be installed for SceneCue to load.”
- Whether the current level still uses another lighting setup, an old controller, or personal Blueprints requires actual level bindings to determine; module independence does not mean complete visual independence of the scene.

The old plugin must not be deleted simply to prove independence. If a level, Blueprint, or another asset still references it, classes or references will be missing. This session performed reading and comparison, without deleting any user plugin.

<a id="4-已准备的分享整理包"></a>

## 4. The Prepared Sharing Package

A candidate ZIP was prepared from the user’s SceneCue archive. It preserved the original bytes of plugin source, Python, descriptor, instructions, DLL, and module manifest, removed Intermediate build caches and PDB debugging symbols, and added Chinese installation/scope notes and a verification list outside the plugin folder.

| Item | Result |
| --- | --- |
| Archive name | `SceneCue_UE5.6.1_Win64_review.zip` |
| Size | 88,293 bytes |
| Retained plugin files | 15, with unchanged contents verified individually |
| Excluded generated/debug files | 41; this does not affect the identity of the retained source |
| ZIP CRC | Passed |
| Recompiled? | No |
| Includes final personal Cue/Blueprint/level? | No; the original archive contained none of these uasset/umap files |
| Installation validated on another person’s computer? | No |

SHA-256 of the prepared package:

```text
9da03cd2cb2d8f3c6ff42bd87c61fec772fb66ac64ddef59db2a390ea33884da
```

This identifies file integrity, not runtime quality certification. The package was prepared in this workspace; this GitHub record publishes documentation only. It does not attach the package to a Release or upload plugin source or binaries.

<a id="5-群友安装说明应包含的内容"></a>

## 5. What Installation Instructions for Group Members Should Include

1. This is a source/editor-module preview package targeting Windows and UE 5.6.1. The existing DLL remains dependent on engine BuildId and build environment; an identical version number does not guarantee direct compatibility.
2. Close the editor and place the complete `Plugins/SceneCue/` in a copy of a test project, with `SceneCue.uplugin` directly inside that directory; do not copy only the descriptor or DLL.
3. Enable SceneCue and the official Geometry Cache plugin. If modules are reported missing/mismatched, recompile against the target engine; do not change BuildId to pretend compatibility.
4. Python asset generation requires Python Editor Script Plugin and Editor Scripting Utilities. Restart as required by the editor, then run `Tools/create_scene_cue.py`.
5. The generation tool creates missing `BP_SceneCueDirector`, `BP_SceneCueSkyRig`, and `DA_ClassroomCue` assets, preserves existing assets of the same name, and does not automatically build a complete classroom level.
6. Place the Director in the level, assign the Cue, and bind existing environment objects or use the optional SkyRig. Stop the cache’s own playback before assigning Motion to prevent two systems writing to the same object.
7. Save the Cue after Capture to persist the data; use Restore at the end of testing as described in the original instructions. Default parameters need calibration; installation cannot be promised to reproduce the author’s showcased image.

This installation path was assembled from the package’s documentation and source and has not been validated on another machine. Adding final presets/demo assets requires a separate dependency check and confirmation of what may be shared.

<a id="6-google-drive-与-github-的分工"></a>

## 6. Roles of Google Drive and GitHub

GitHub Releases were discussed, but the author ultimately chose Google Drive and explicitly stated that they would upload the archive personally.

Manual sharing path: upload the prepared complete archive → right-click “Share” → set General access to “Anyone with the link” → choose Viewer → copy the link → check in a signed-out window that the intended file is accessible.

No upload was performed on the author’s behalf by AI, Drive permissions were not changed, and no valid public download link was confirmed. The placeholders below therefore do not say “already live.” GitHub stores development documentation in this session; Drive is intended for plugin downloads, with the two roles kept separate.

> Plugin download link: to be added by the author.
>
> YouTube project video: to be added by the author.
>
> Original shot footage/other demo videos: to be added by the author.
>
> Original reference post/author link: to be added by the author from the actual source.

<a id="7-如何说明借鉴与自己的工作"></a>

## 7. How to Describe References and One’s Own Work

An available Chinese first draft, translated here:

> This SceneCue tool was made around my own classroom/dream scene. I studied and referenced a C++ lighting/animation-control approach shared by the community and am grateful for the inspiration it provided. Building on that, I used Codex to help develop and adjust channel-based start/end values and curves, restorable previews, an optional sky Rig, status feedback, and other parts around actual production needs. I am responsible for scene design, requirements and visual judgment, integration, and lighting/material adjustment; AI assistance was used in the code implementation. This is a project-driven preview toolkit with remaining compatibility and functional limits.

The referenced author should be identified by their real nickname and original post; AI must not guess. It was not established whether the uploaded WorldLook was the initial original version; differences between the packages cannot replace complete creation-provenance evidence. Public sharing still requires checking provenance statements in the package and permissions for its contents.

<a id="8-德语说明与社区帖子"></a>

## 8. German Description and Community Post

The user requested a German feature table corresponding to the [Source-Difference Document](04-worldlook-scenecue.md). Wording was later clarified: shared functionality should be described with `Beide Plugins bieten diese Funktionen.`; functionality not implemented in SceneCue can be described with `Diese Funktionen sind in SceneCue nicht implementiert.`. Avoid expressions such as “retained” that imply unverified line-by-line code inheritance.

A suitable German tool introduction, rendered here in English:

> SceneCue is a tool developed with Codex for my classroom/dream transition. It emerged after studying an existing C++ approach. Its focus is on channel-based timing curves, a preview that restores supported properties, and an optional SkyRig. I carried out scene design, integration, and lighting/material adjustment in my own project. The download is intended as a preview; compatibility with other engine builds needs checking.

In the user-supplied screenshot of the published Discord post, the post shows the classroom, mentions other people’s suggestions/models and C++ inspiration, and explicitly states that Codex was used to develop a tool suited to the author’s Environment Art workflow. This records the post’s contents and public wording, without inferring the entire community’s judgment from a few emoji reactions.

<!-- 图 15：已发布社区帖；图 16：未来下载页面 -->
> To be added: the community-post screenshot; if download sharing is later completed, add download permissions and the actual file version.

<a id="9-仍缺少的发布内容"></a>

## 9. Release Contents Still Missing

- The original reference package/post and clear provenance information.
- The parent class, Cue, curves, and level bindings of the `BP_Lighting_Dream*` actually in use.
- A short plugin-operation demonstration rather than finished images alone as proof of tool functionality.
- Installation and restoration test records on another target machine.
- Confirmed download and project-video links.

These are remaining release-readiness items, not completed work. This session does not continue installing, uploading, or changing any plugin.

