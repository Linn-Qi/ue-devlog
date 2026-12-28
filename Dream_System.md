<!-- language-switch:start -->
<p align="right">
  <a href="i18n/en/Dream_System.md"><kbd>English</kbd></a> ·
  <a href="i18n/de/Dream_System.md"><kbd>Deutsch</kbd></a> ·
  <a href="Dream_System.md"><kbd>中文 ✓</kbd></a>
</p>
<!-- language-switch:end -->

# Dream System｜环境状态与叙事时序

[← 作品集](README.md) · [主项目](projects/ein-leben-mehr/README.md)

教室的常态与异变涉及材质、灯光、动画和相机事件。原有蓝图系统用 `BP_DreamTransformManager` 协调这些变化，使环境转换进入叙事流程。

[![异变教室](assets/previews/site/c8534499f22cfa15.webp)](records/project/2026-12-14-selected-covers/images/02-original.png)

## 蓝图职责

| 模块 | 作用 |
| --- | --- |
| 转换管理器 | 接收梦境事件，集中触发视觉变化与时序 |
| 材质参数 | 通过共用控制值在两种表面状态之间混合 |
| Sequencer | 组织相机、播放事件、灯光与材质变化 |
| 镜子交互 | 触发延迟、物体动画、可见性变化及转换管理器 |
| 编辑器预览 | 在编辑器检查目标梦境状态，减少重复播放 |
| 播放结束设置 | 保留序列结束后的转换状态 |

## 美术与技术的衔接

常态与异变画面共享空间基础，分别调整明度、冷暖和物件方向。Houdini 几何预览与 UE 完成画面说明视觉发展；单张截图不能证明完整动画、控制器接线或插件运行。

[构图与色稿](records/environment/composition-and-value-development/README.md) · [空间复用与光色调整](records/environment/exterior-depth-and-detail/README.md#photoshop-reuse-and-lighting)

## SceneCue 与其他工具的区别

SceneCue 是另一项 C++ 插件工作，提供 Cue 通道、独立曲线、受限 Preview／Restore 和可选 SkyRig。原蓝图管理器、个人 `BP_Lighting_Dream` 资产与 SceneCue 的关系需按具体资产确认，不能仅凭名称合并。

[SceneCue／WorldLook 比较与证据](records/project/2026-12-12-classroom-dream-retrospective/04-worldlook-scenecue.md) · [来源、职责与分享范围](records/project/2026-12-12-classroom-dream-retrospective/05-sharing-and-attribution.md)

凉亭 HDA 是独立任务，目前只有源脚本与离线检查；它的导出和 UE Bake 状态见[HDA 记录](records/houdini/2026-12-11-pavilion-hda/README.md)。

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

[完整制作笔记与历史截图](https://github.com/Linn-Qi/ue-devlog/blob/15c03396245ffd1eebace86025a138dc3fa625df/Dream_System.md) · [原始记录](Dream_System_SOURCE_NOTES.md)
