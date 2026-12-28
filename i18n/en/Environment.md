<!-- language-switch:start -->
<p align="right">
  <a href="Environment.md"><kbd>English ✓</kbd></a> ·
  <a href="../de/Environment.md"><kbd>Deutsch</kbd></a> ·
  <a href="../../Environment.md"><kbd>中文</kbd></a>
</p>
<!-- language-switch:end -->

# Environment Art | Space, Lighting and Scene Integration

[← Portfolio](README.md) · [Main project](projects/ein-leben-mehr/README.md)

The classroom developed from a blockout into two visual states: an everyday room and a transformed environment. My work covers spatial layout, composition, lighting, asset integration and environmental motion.

## Spatial and visual development

The blockout established room proportions, navigation, interaction positions and camera framing before asset detailing. Painted colour studies and greyscale checks defined foreground framing, the middle-ground subject and the main light area. Asset detail followed this visual hierarchy.

[![Normal classroom](../../assets/previews/site/2f1739cc52aaffc9.webp)](../../records/project/2026-12-14-selected-covers/images/03-original.png)

## Lighting and asset integration

Lighting tests began during blockout. Window light and warm/cool relationships established depth. After comparing baked and dynamic approaches, the project used dynamic lighting to support repeated adjustments between environment states. Imported assets were checked for scale, pivots, collision and materials; important assets were repaired or rebuilt for the camera.

## Environmental motion

Larger cloth movements were simulated in Blender and imported through Alembic. World Position Offset provided subtle secondary motion with parameters adjustable in UE. Cache playback preserves a simulation; WPO offers a different level of runtime control.

## Production breakdowns

| Area | Case study |
| --- | --- |
| Composition and colour | [Painted studies, value checks and scene iteration](records/environment/composition-and-value-development/README.md) |
| Surface production | [Painter texturing and UE integration](records/environment/texturing-and-look-development/README.md) |
| Backgrounds and modules | [Environment extension and scene reuse](records/environment/exterior-depth-and-detail/README.md) |
| Focal assets | [Surface detail and colour finishing](records/environment/focal-detail-and-color-finishing/README.md) |
| Further environment work | [Abandoned house and daylight](projects/abandoned-house/README.md) |

The later shot review analysed images without modifying the UE scene during that session. See the [visual review record](records/unreal/2026-12-11-classroom-visual/README.md) for its scope.

---

<a id="overview"></a>
<a id="phase-1--whiteboxing--spatial-exploration"></a>
<a id="goal"></a>
<a id="workflow"></a>
<a id="result"></a>
<a id="word-20261214-lighting"></a>
<a id="phase-2--lighting-exploration"></a>
<a id="challenge"></a>
<a id="workflow-1"></a>
<a id="result-1"></a>
<a id="phase-3--large-scale-asset-integration"></a>
<a id="workflow-2"></a>
<a id="result-2"></a>
<a id="lighting-investigation"></a>
<a id="challenge-1"></a>
<a id="observation"></a>
<a id="final-decision"></a>
<a id="reasons"></a>
<a id="result-3"></a>
<a id="environmental-animation"></a>
<a id="challenge-2"></a>
<a id="solution-a--alembic-animation"></a>
<a id="advantages"></a>
<a id="limitations"></a>
<a id="solution-b--world-position-offset"></a>
<a id="final-workflow"></a>
<a id="environment-validation"></a>
<a id="challenge-3"></a>
<a id="solution"></a>
<a id="result-4"></a>
<a id="visual-storytelling"></a>
<a id="key-takeaway"></a>
<a id="2026-12-12-中文补充正常教室与梦境空间"></a>
<a id="2026-12-12近期教室镜头视觉评审"></a>

[Detailed production notes and historical screenshots](https://github.com/Linn-Qi/ue-devlog/blob/15c03396245ffd1eebace86025a138dc3fa625df/i18n/en/Environment.md) · [Source notes](Environment_SOURCE_NOTES.md)
