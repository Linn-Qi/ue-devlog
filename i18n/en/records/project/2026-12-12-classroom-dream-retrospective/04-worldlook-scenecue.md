<!-- language-switch:start -->
<p align="right">
  <a href="../../../../../records/project/2026-12-12-classroom-dream-retrospective/04-worldlook-scenecue.md"><kbd>中文</kbd></a> ·
  <a href="04-worldlook-scenecue.md"><kbd>English ✓</kbd></a> ·
  <a href="../../../../de/records/project/2026-12-12-classroom-dream-retrospective/04-worldlook-scenecue.md"><kbd>Deutsch</kbd></a>
</p>
<!-- language-switch:end -->

<a id="04worldlook-与-scenecue两份上传包的实际差异"></a>

# 04 | WorldLook and SceneCue: Actual Differences Between Two Uploaded Packages

[Back to Overview](README.md)

<a id="1-这次到底比较了什么"></a>

## 1. What Was Actually Compared

The comparison concerns `WorldLook.7z` and `SceneCue.7z` uploaded by the author. They were extracted and checked by reading C++/Python code, plugin descriptors, and instructions, and inspecting binaries and module manifests. UE was not launched in this execution environment, neither plugin was recompiled, and neither all original chats nor the original author’s unmodified release package was obtained.

| Package | Descriptor Version | Actual Contents |
| --- | --- | --- |
| WorldLook | `0.3-standalone-source` | C++, Python generation tools, instructions, Win64 editor DLL, build caches, etc. |
| SceneCue | `0.1-source` | C++, Python generation tools, instructions, Win64 editor DLL, build caches, etc. |

WorldLook’s installation instructions describe it as a standalone source preview and state `No LightingManager installation required`. Backups containing compatibility changes also sit beside the source. This WorldLook package therefore cannot directly be identified as the other person’s initial, unmodified original. “Added” below always means **relative to this uploaded WorldLook 0.3**, not a comparison against every historical version or similar tool.

The two SceneCue archives received were byte-identical. Neither package contains `.uasset` or `.umap` files, and Content holds only instructions. They therefore cannot reconstruct the complete lighting presets, Blueprint inheritance, or level bindings with which the author is currently satisfied.

<a id="2-先用一句话说明侧重点"></a>

## 2. Their Emphases in One Sentence

**WorldLook focuses more on blending two complete environment presets, with broader parameter coverage; SceneCue focuses more on arranging transition timing by channel, offering restorable previews within a limited scope and an optional lighting Rig.**

Both coordinate lighting/post-processing with Geometry Cache progress. SceneCue makes substantive structural changes and also drops features; it cannot be described as an across-the-board enhancement of WorldLook or a complete weather simulation system.

<a id="3-三个-scenecue-类与资产的职责"></a>

## 3. Responsibilities of the Three SceneCue Classes and Assets

| Item | Responsibility | What to Inspect in UE |
| --- | --- | --- |
| `SceneCueDirector` | Playback, binding, preview restoration, endpoint capture, and status feedback | Cue, Targets, Motion, and operation buttons on the level Director |
| `SceneCueSheet` | Stores the channel array, each channel’s start/end values, curves, and duration | `DA_ClassroomCue` or a Cue data asset you create yourself |
| `SceneCueSkyRig` | Creates a set of native UE sun, skylight, atmosphere, and fog components | The SkyRig’s components and lighting settings |

The author selected SkyRig in the screenshot, so it mainly shows light color, intensity, fog, and other component parameters, consistent with the feeling of “only adjusting colors.” But this screenshot does not prove that the Director is correctly bound or that per-channel timing is being used. Demonstrating the plugin’s core requires showing the Director and Cue separately.

Another user screenshot shows the three C++ classes and the Director/SkyRig in the level, establishing that the plugin loaded, registered its classes, and was placed in the level on the user’s machine. This is newer evidence than the old status in the instructions, but it does not mean all playback, restoration, PIE, MRQ, and packaging features passed.

<!-- 图 11：C++ 三类；图 12：Director；图 13：Cue；图 14：SkyRig -->
> Images to be added: clear, separate views of all four items, so that a SkyRig-only screenshot is not mistaken for the whole feature set.

<a id="4-完整功能对照表"></a>

## 4. Full Feature Comparison

| Item | Uploaded WorldLook 0.3 | Uploaded SceneCue 0.1 | Assessment of Difference |
| --- | --- | --- | --- |
| Parameter organization | Two complete state assets, `DayPreset` and `DreamPreset` | One Cue, with Enabled, Start, and Finish set per channel | Restructured data model |
| Environment transition curves | Lighting and post-processing share `LookCurve` | Each Lane may select its own `Timing` | Per-channel timing is a clear difference |
| Global progress | 0–1 progress, duration, forward playback, and reverse playback | Likewise 0–1 `Playhead` and duration | Shared basic capability |
| Animation curve | Separate `CacheCurve` | Separate `MotionTiming` | Both have this; it cannot all be counted as new |
| Preview and restoration | `ResetToNormal` applies DayPreset | Preview records supported properties; Restore returns to pre-preview values | Added, limited restoration workflow |
| Session data | Reads current bindings and presets | Copies this session’s Targets, Lanes, and duration; blocks endpoint capture during preview | Adjusted session control; curves remain references |
| Scene binding | Strongly typed Actor references for sun, skylight, atmosphere, fog, etc. | Generic Actor binding/Override, with component lookup | Changed binding implementation |
| Included environment components | Mainly binds existing environment Actors in the level | Optional SkyRig creates four types of native components | Added Rig implementation |
| Saving current parameters | Already has SaveSceneToDayPreset/DreamPreset | CaptureStart/Finish writes Cue endpoints | Capture already existed; organization differs |
| Playback controls | Play, reverse, pause, and interpolatable progress | Provides the same | Shared capability |
| Cache trimming | CacheStartSeconds/EndSeconds | Equivalent interval trimming not implemented | SceneCue does not retain this feature |
| Endpoint replacement | Static Actors can replace initial/final cache states | This static endpoint replacement is not implemented | Reduced feature set |
| Preview cache protection | Original approach directly coordinates the cache | Checks for missing cache assets/self-playback; records time and Tick, restoring both | Added protection logic |
| Post-processing coverage | Exposure, RGBA saturation, contrast, gain, bloom, vignette | Exposure, bloom, and saturation’s W master value | Narrower scope in SceneCue |
| Fog and atmosphere | More volumetric fog, Rayleigh/Mie, anisotropy, etc. | Fog amount, fog color, atmospheric Mie concentration | Narrower scope in SceneCue |
| Sunlight | Intensity, direction, temperature, and extra scattering/light-source-angle parameters | Intensity, direction, temperature | Only the channel-supported subset |
| Skylight capture | At start/end, with optional runtime interval capture | Capture on RefreshSky/Restore; included Rig uses real-time capture | Different workflow, not a universal addition |
| Operational feedback | Mainly UE logs | Status, duplicate-channel checks, and cache-state validation | Clearly added visible feedback |
| Python asset generation | Creates two presets and BP_WorldLookDirector | Creates Cue, BP_SceneCueDirector, and BP_SceneCueSkyRig | Both have factory scripts |
| Module dependencies | Core, CoreUObject, Engine, GeometryCache | Same basic module combination | No mutual runtime dependency found |

<a id="5-每通道曲线实际意味着什么"></a>

## 5. What Per-Channel Curves Actually Mean

SceneCue does not give each channel an unrelated independent clock. All channels read the same Playhead; each uses its own curve to remap global progress to 0–1, then interpolates between Start and Finish.

For example, sunlight changes could occur in the first half, fog could appear later, and exposure could follow, with a separate motion curve for the cache. This is only an example supported by the functionality; no evidence establishes that the author’s current Cue uses this particular timing.

The direction channel uses quaternion rotation interpolation. Curve results are clamped to 0–1, so this implementation cannot be described as an arbitrary overshoot or unlimited timing editor.

<a id="6-11-个通道具体控制什么"></a>

## 6. What the 11 Channels Specifically Control

| Channel | Actual Property |
| --- | --- |
| SunEnergy | Directional Light intensity |
| SunAim | Sun direction Pitch/Yaw/Roll |
| SunWarmth | Sun color temperature, enabling UseTemperature; not arbitrary RGB Light Color |
| AmbientEnergy | Sky Light intensity |
| AmbientTint | Sky Light color |
| MistAmount | Exponential Height Fog’s FogDensity |
| MistTint | Fog scattering color |
| AirHaze | SkyAtmosphere’s MieScatteringScale |
| Exposure | AutoExposureBias on the Director’s own CameraLook |
| Bloom | CameraLook’s BloomIntensity |
| Saturation | CameraLook’s ColorSaturation.W master value |

This package does not include rain/snow, cloud assets, an HDRI library, full astronomical day/night simulation, an outdoor demonstration scene, or multiplayer weather synchronization. Informally naming the plugin a “weather system” does not make those features exist.

<a id="7-previewrestore-的准确范围"></a>

## 7. Exact Scope of Preview/Restore

Preview checks for duplicate enabled channels, whether the cache has an asset, and whether it is playing on its own; it reports status when neither usable channels nor a cache are available. On successful entry, it saves readable original channel values, the session’s bindings and duration, its own post-process settings and enabled state, whether the sun uses color temperature, and cache time and component Tick state.

Restore writes these supported values back and clears session state; EndPlay also calls restoration. It is **not an undo system for the entire level** and does not cover arbitrary external Actor properties, every post-process volume, or the final camera-composited result. Timing saved in the session is a curve-asset reference, not a deep copy of the entire curve.

CaptureStart/Finish reads supported properties from actually bound components; post-processing is read from the Director’s own CameraLook. WorldLook likewise reads its own post-process component when saving post-processing. Neither capture can broadly be described as “copying the final screen appearance with one click.”

<a id="8-自带-rig-与已有天空系统的关系"></a>

## 8. Relationship Between the Included Rig and Existing Sky Systems

SkyRig creates Movable DirectionalLight, SkyLight, SkyAtmosphere, and ExponentialHeightFog components, useful in test levels without environment components. Alternatively, the Director alone can bind existing Actors.

The user’s screenshot contains a warning about competing Directional Lights, and the image is relatively bright. If the old sun remains after adding the included sun, multiple control/lighting systems may conflict. One screenshot cannot establish that this alone causes all overexposure; exposure, fog, and bindings also need checking. Installing the plugin should not directly delete the old system; first establish which system controls which objects in a project copy.

<a id="9-相似部分与来源边界"></a>

## 9. Similarities and Attribution Limits

Both use Actors, Tick, progress interpolatable by Sequencer, UE curves, and Geometry Cache; both create unbound post-process components. Build.cs is identical except for module/class names, a common configuration for this kind of UE module, and cannot identify origins by itself.

Some default values match: sunlight start 15000, exposure -10, skylight 1→0.45, fog density 0.0008→0.0015, and bloom 0.25→0.4. There are also differences in angles, color temperature, and the final dream-sun value. This supports continuity in scene goals and parameter choices, not a claim that there is “no relationship at all.”

SceneCue’s INSTALL describes itself as a newly authored channel/director model while explicitly stating that AI had seen third-party code and making no clean-room or legal originality guarantee. This is a statement inside the package, not a substitute for independent provenance checks.

Differences in the two backups beside WorldLook’s source include removing `Engine/SkyAtmosphere.h` and changing the `FogInscatteringColor` read to `FogInscatteringLuminance`. These are traces of compatibility patches, not complete evidence of authorship or version evolution.

An appropriate public description is therefore: **having studied/referenced an existing approach, the author used Codex to help develop and adjust a tool around the classroom/dream-transition needs of their own project, listing specific changes relative to the uploaded version.** This comparison cannot support promises that “no code was ever reused,” “every feature is a first,” or “it comprehensively surpasses the other tool.”

<a id="10-编译产物与时间线"></a>

## 10. Build Artifacts and Timeline

Both packages contain valid Windows x64 editor DLLs, and both module manifests have BuildId `43139311`. Imports include UE’s Core, CoreUObject, Engine, GeometryCache, etc.; no SceneCue import of a WorldLook DLL or reverse dependency was found.

| DLL | COFF Header UTC Time | If the Original Computer Used UTC+8 |
| --- | --- | --- |
| WorldLook | 2026-11-18 10:38:40 | 18:38:40 |
| SceneCue | 2026-11-18 11:24:01 | 19:24:01 |

The user recalls first downloading/studying the original approach on November 18, then finishing SceneCue at about 19:00. Build records broadly fit this sequence, but timestamps are not download times or complete creation evidence. “Not yet compiled” in the original installation instructions is outdated relative to the DLL now in the package. This session retained the original files and explained that in the sharing instructions, rather than silently rewriting source or DLLs.

<a id="11-可回到上传包核对的位置"></a>

## 11. Locations to Check in the Uploaded Packages

These are relative paths inside the packages; this log does not republish either codebase:

- `WorldLook/Source/WorldLook/Public/WorldLookController.h`: two presets, shared curves, cache range, and static endpoint Actors.
- `WorldLook/Source/WorldLook/Public/WorldLookPreset.h`: environment and post-process parameter structures.
- `WorldLook/Source/WorldLook/Private/WorldLookController.cpp`: ApplyState, UpdateCache, CaptureScene.
- `SceneCue/Source/SceneCue/Public/SceneCueSheet.h`: 11 channels, Lane, Timing, MotionTiming.
- `SceneCue/Source/SceneCue/Private/SceneCueDirector.cpp`: Preview, Restore, Capture, ApplyPosition, Read/Write.
- `SceneCue/Source/SceneCue/Private/SceneCueSkyRig.cpp`: creation of Rig components.
- Python in each package’s `Tools/`: generates editor assets, preserves existing assets of the same name, and does not directly place level Actors.

This static comparison is complete. Cross-computer installation, PIE, MRQ, a complete restoration demonstration, and game packaging remain separate validation work.

