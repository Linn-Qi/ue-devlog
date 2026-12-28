<!-- language-switch:start -->
<p align="right">
  <a href="i18n/en/UI_System.md"><kbd>English</kbd></a> ·
  <a href="i18n/de/UI_System.md"><kbd>Deutsch</kbd></a> ·
  <a href="UI_System.md"><kbd>中文 ✓</kbd></a>
</p>
<!-- language-switch:end -->

# 蓝图交互与 UI 状态管理

[← 作品集](README.md) · [主项目](projects/ein-leben-mehr/README.md)

UE5 交互系统将输入、当前目标、UI 生命周期和故事阶段集中管理。PlayerController 处理共用状态，交互物体保留各自的动画、界面和故事事件。

## 职责划分

| 对象 | 职责 |
| --- | --- |
| PlayerController | Enhanced Input、当前交互目标、UI 状态与故事阶段 |
| InteractObject | 物体专属行为、动画、界面及故事事件 |
| Blueprint Interface | 提供共用交互入口，减少对具体物体类型的依赖 |

[![交互架构蓝图记录](assets/previews/site/be8c5ec6685c8f2a.webp)](https://github.com/user-attachments/assets/796a0005-78a8-4d1e-882f-e0d43a3ba403)

## 输入与界面生命周期

`E` 发起交互，`ESC` 关闭界面。`CurrentInteractObject` 跟踪目标；`CurrentUI` 和 `IsUIOpen` 管理界面实例与开启状态。创建控件前先检查状态，处理此前重复创建控件和输入冲突的问题。

交互状态与 UI 状态分别维护，避免关闭界面时误改目标物体状态。

## 叙事阶段与媒体播放

物体的 `RequiredStage` 与控制器的 `CurrentStoryStage` 相等时才允许交互，用于控制事件顺序。

视频使用 **File Media Source → Media Player → Media Texture → UI Material → Widget**。排查界面黑屏后采用该路径，历史版本记录了叙事 UI 中的视频播放结果。

## 适用范围

这里记录项目中的蓝图结构与排错结果。未来玩法扩展属于设计方向，尚不能视为通用框架的跨项目测试。游戏构建的启动、媒体和流程检查见[打包与交付](Packaging.md)。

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

[完整制作笔记与历史截图](https://github.com/Linn-Qi/ue-devlog/blob/15c03396245ffd1eebace86025a138dc3fa625df/UI_System.md)
