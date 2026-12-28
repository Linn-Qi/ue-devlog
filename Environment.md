<!-- language-switch:start -->
<p align="right">
  <a href="i18n/en/Environment.md"><kbd>English</kbd></a> ·
  <a href="i18n/de/Environment.md"><kbd>Deutsch</kbd></a> ·
  <a href="Environment.md"><kbd>中文 ✓</kbd></a>
</p>
<!-- language-switch:end -->

# 环境美术｜空间、灯光与场景整合

[← 作品集](README.md) · [主项目](projects/ein-leben-mehr/README.md)

教室场景从白盒布局逐步发展为常态与异变两种视觉状态。我的工作集中在空间比例、构图、光色和资产整合，并用动画补充环境叙事。

## 空间与视觉开发

先用白盒检查房间比例、通行路线、交互位置与相机取景，再加入资产。手绘色稿与灰度对照用于确定前景遮挡、中景主体和主要亮区；细节制作围绕这一观看顺序展开。

[![常态教室](assets/previews/site/2f1739cc52aaffc9.webp)](records/project/2026-12-14-selected-covers/images/03-original.png)

## 灯光与资产整合

灯光在草模阶段开始测试，用窗光和冷暖对照建立空间层次。项目在比较烘焙与动态方案后采用动态灯光，以便反复调整环境状态。下载资产经过尺度、枢轴、碰撞和材质检查；重点资产按镜头需求修整或重建。

## 环境运动

布料的大幅运动在 Blender 模拟后通过 Alembic 导入 UE；轻微次级运动使用 World Position Offset。缓存适合保留模拟形态，WPO 便于实时调参，两者的控制范围不同。

## 按制作环节查看

| 环节 | 案例 |
| --- | --- |
| 构图与光色 | [色稿、灰度检查与场景迭代](records/environment/composition-and-value-development/README.md) |
| 贴图与材质 | [Painter 制作与 UE 整合](records/environment/texturing-and-look-development/README.md) |
| 远景与模块 | [环境扩展与场景复用](records/environment/exterior-depth-and-detail/README.md) |
| 重点资产 | [表面细节与色彩精修](records/environment/focal-detail-and-color-finishing/README.md) |
| 其他环境 | [废弃建筑与自然光](projects/abandoned-house/README.md) |

后续镜头评审属于画面分析，没有在该轮修改 UE 场景；对应范围见[视觉评审记录](records/unreal/2026-12-11-classroom-visual/README.md)。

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

[完整制作笔记与历史截图](https://github.com/Linn-Qi/ue-devlog/blob/15c03396245ffd1eebace86025a138dc3fa625df/Environment.md) · [原始记录](Environment_SOURCE_NOTES.md)
