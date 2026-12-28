<!-- language-switch:start -->
<p align="right">
  <a href="Dream_System.md"><kbd>English ✓</kbd></a> ·
  <a href="../de/Dream_System.md"><kbd>Deutsch</kbd></a> ·
  <a href="../../Dream_System.md"><kbd>中文</kbd></a>
</p>
<!-- language-switch:end -->

# Dream System | Environment States and Narrative Timing

[← Portfolio](README.md) · [Main project](projects/ein-leben-mehr/README.md)

The normal and transformed classroom differ in materials, lighting, motion and camera events. The original Blueprint system uses `BP_DreamTransformManager` to coordinate these changes within the narrative sequence.

[![Transformed classroom](../../assets/previews/site/c8534499f22cfa15.webp)](../../records/project/2026-12-14-selected-covers/images/02-original.png)

## Blueprint responsibilities

| Module | Role |
| --- | --- |
| Transformation manager | Receives dream events and triggers visual changes and timing |
| Material parameters | Blend between two surface states using a shared control value |
| Sequencer | Coordinates cameras, playback events, lighting and material changes |
| Mirror interaction | Triggers delays, object animation, visibility and the manager |
| Editor preview | Checks the target state without repeatedly replaying the sequence |
| End-of-playback settings | Retain the transformed state after the sequence |

## Connecting visual direction and implementation

Both states share a spatial foundation, with different value structures, colour relationships and object directions. Houdini geometry previews and UE images document visual development; individual images do not verify the complete animation, controller wiring or plugin execution.

[Composition and painted studies](records/environment/composition-and-value-development/README.md) · [Spatial reuse and lighting iteration](records/environment/exterior-depth-and-detail/README.md#photoshop-reuse-and-lighting)

## SceneCue and related tools

SceneCue is a separate C++ plugin effort with Cue channels, individual curves, limited Preview/Restore and an optional SkyRig. The relationship between the original manager, personal `BP_Lighting_Dream` assets and SceneCue must be established from the assets, rather than inferred from their names.

[SceneCue/WorldLook comparison and evidence](records/project/2026-12-12-classroom-dream-retrospective/04-worldlook-scenecue.md) · [Sources, responsibilities and sharing scope](records/project/2026-12-12-classroom-dream-retrospective/05-sharing-and-attribution.md)

The pavilion HDA is another task, currently supported by source scripts and offline checks only. Export and UE Bake status are documented in the [HDA record](records/houdini/2026-12-11-pavilion-hda/README.md).

---

<a id="overview"></a>
<a id="word-20261214-dream"></a>
<a id="design-goal"></a>
<a id="dream-transformation-manager"></a>
<a id="solution"></a>
<a id="result"></a>
<a id="material-transition-workflow"></a>
<a id="challenge"></a>
<a id="solution-1"></a>
<a id="result-1"></a>
<a id="sequencer-integration"></a>
<a id="goal"></a>
<a id="workflow"></a>
<a id="result-2"></a>
<a id="editor-preview-workflow"></a>
<a id="challenge-1"></a>
<a id="solution-2"></a>
<a id="benefits"></a>
<a id="key-takeaway"></a>
<a id="mirror-trigger-system"></a>
<a id="goal-1"></a>
<a id="workflow-1"></a>
<a id="result-3"></a>
<a id="state-persistence"></a>
<a id="challenge-2"></a>
<a id="solution-3"></a>
<a id="result-4"></a>
<a id="technical-highlights"></a>
<a id="key-takeaway-1"></a>
<a id="2026-12-12-中文补充scenecue-与现有梦境蓝图的区别"></a>
<a id="2026-12-12-技术补记原蓝图scenecue-与凉亭-hda-分开"></a>
<a id="photoshop-to-dream-art"></a>

[Detailed production notes and historical screenshots](https://github.com/Linn-Qi/ue-devlog/blob/15c03396245ffd1eebace86025a138dc3fa625df/i18n/en/Dream_System.md) · [Source notes](Dream_System_SOURCE_NOTES.md)
