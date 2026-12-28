<!-- language-switch:start -->
<p align="right">
  <a href="UI_System.md"><kbd>English ✓</kbd></a> ·
  <a href="../de/UI_System.md"><kbd>Deutsch</kbd></a> ·
  <a href="../../UI_System.md"><kbd>中文</kbd></a>
</p>
<!-- language-switch:end -->

# Blueprint Interaction and UI State Management

[← Portfolio](README.md) · [Main project](projects/ein-leben-mehr/README.md)

The UE5 interaction system coordinates input, the current target, UI lifetime and story stages. PlayerController owns shared state; interactive objects retain their specific animations, interfaces and story events.

## Responsibilities

| Object | Responsibility |
| --- | --- |
| PlayerController | Enhanced Input, active target, UI state and story stage |
| InteractObject | Object-specific behaviour, animation, interface and story events |
| Blueprint Interface | A shared interaction entry point that reduces dependencies on concrete object types |

[![Interaction architecture Blueprint record](../../assets/previews/site/be8c5ec6685c8f2a.webp)](https://github.com/user-attachments/assets/796a0005-78a8-4d1e-882f-e0d43a3ba403)

## Input and UI lifetime

`E` requests interaction and `ESC` closes the interface. `CurrentInteractObject` tracks the target; `CurrentUI` and `IsUIOpen` track the widget instance and its open state. Checking state before creating a widget addressed duplicate widgets and input conflicts in the project.

Interaction and UI state are maintained separately so closing an interface does not inadvertently change the target's state.

## Story stages and media

Interaction is permitted when an object's `RequiredStage` matches the controller's `CurrentStoryStage`, controlling event order.

Video follows **File Media Source → Media Player → Media Texture → UI Material → Widget**. This path was adopted after investigating a black UI video, with playback documented in the historical version.

## Scope

This page describes the project's Blueprint structure and debugging results. Future gameplay expansion remains a design direction rather than cross-project validation of a general framework. Build launch, media and progression checks are recorded under [packaging and delivery](Packaging.md).

---

<a id="gameplay-interaction-framework"></a>
<a id="overview"></a>
<a id="system-architecture"></a>
<a id="core-design"></a>
<a id="architecture-diagram"></a>
<a id="input-system"></a>
<a id="challenge"></a>
<a id="solution"></a>
<a id="result"></a>
<a id="ui-lifecycle-management"></a>
<a id="problem"></a>
<a id="solution-1"></a>
<a id="result-1"></a>
<a id="interaction-state-management"></a>
<a id="core-variables"></a>
<a id="key-design-decision"></a>
<a id="result-2"></a>
<a id="blueprint-interface-communication"></a>
<a id="goal"></a>
<a id="solution-2"></a>
<a id="benefits"></a>
<a id="stage-based-progression-system"></a>
<a id="goal-1"></a>
<a id="implementation"></a>
<a id="result-3"></a>
<a id="video-ui-integration"></a>
<a id="problem-1"></a>
<a id="investigation"></a>
<a id="final-pipeline"></a>
<a id="result-4"></a>
<a id="technical-highlights"></a>
<a id="key-takeaway"></a>

[Detailed production notes and historical screenshots](https://github.com/Linn-Qi/ue-devlog/blob/15c03396245ffd1eebace86025a138dc3fa625df/i18n/en/UI_System.md)
