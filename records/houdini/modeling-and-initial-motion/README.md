<!-- language-switch:start -->
<p align="right">
  <a href="../../../i18n/en/records/houdini/modeling-and-initial-motion/README.md"><kbd>English</kbd></a> ·
  <a href="../../../i18n/de/records/houdini/modeling-and-initial-motion/README.md"><kbd>Deutsch</kbd></a> ·
  <a href="README.md"><kbd>中文 ✓</kbd></a>
</p>
<!-- language-switch:end -->

# 程序化教室资产系统：参数化建模与动画输出

面向常态教室与异变空间的双状态需求，我在 Houdini 中开发桌椅、房间壳体与程序化运动，并通过 HDA 和几何缓存接入 Unreal Engine。核心工作是协调模型结构、参数接口、UV 与动画数据，减少场景调整对下游制作的影响。

[← 项目介绍](../../../projects/ein-leben-mehr/README.md) · [Houdini](../../../Houdini.md)

[制作目标与技术职责](#pro-1) · [系统设计：分离结构、控制与运动](#pro-2) · [参数封装与 Houdini Engine 接入](#pro-3) · [动画与缓存输出](#pro-4) · [性能问题与流程取舍](#pro-5) · [制作结果](#pro-6)

<a id="pro-1"></a>

## 制作目标与技术职责

| 制作目标 | 实现方式 |
| --- | --- |
| 桌椅尺寸与排列变化 | 部件拆分、控制点与随机属性 |
| 房间比例及门窗调整 | 参数化壳体、Boolean 开口与 HDA 接口 |
| 大规模环境运动 | Attribute Wrangle／代码驱动位移与旋转 |
| UE 场景编排 | Geometry Cache 导入与 Sequencer 控制 |

早期模型与节点由我手工搭建；后续由 Codex 协助编写运动代码和连接节点。我负责资产结构、控制需求、参数设计、视觉判断与跨软件检查。

<a id="pro-2"></a>

## 系统设计：分离结构、控制与运动

桌椅的上部和支撑结构分别组织，通过分布点控制位置与高度。这样可以在保留基本结构的同时生成变化，避免逐件手动改模。

运动阶段需要继续识别每个部件属于哪套桌椅。早期大量 Pack、Transform 和点号依赖增加了维护难度，因此后续设计把**稳定物件身份、清晰的变换层级和控制职责**列为重点。Pack 用于几何打包，Subnet 用于节点组织；两者不承担相同职责。

[![系统设计：分离结构、控制与运动](../../project/2026-12-14-word-process-images/images/img019-bac0e5877f92.png)](../../project/2026-12-14-word-process-images/images/img019-bac0e5877f92.png)

<a id="pro-3"></a>

## 参数封装与 Houdini Engine 接入

房间先建立可调体量，再生成门窗开口。开口位置同时影响门窗安装、灯光进入和后续变形，不能只作为临时的 Boolean 切割结果。

常用尺寸与控制参数提升到 HDA 面板，并设置数值范围。接入 UE 时，版本兼容、资产命名和 Session 状态是主要排查项；连接异常时重新建立 Session，再进行 Cook／参数更新。

[![参数封装与 Houdini Engine 接入](../../project/2026-12-14-word-process-images/images/img008-afd872934cfb.png)](../../project/2026-12-14-word-process-images/images/img008-afd872934cfb.png)

<a id="pro-4"></a>

## 动画与缓存输出

桌椅飞散主要采用程序化运动，关键对象保留明确的调节入口。为降低双端求值负担，我在 Houdini 完成主要运动调整，再把几何缓存交给 UE，由 Sequencer 编排播放。

这条输出路径服务于场景动画。缓存播放与 Gameplay 碰撞、物理和交互系统需要分别设计。时间控制也需要统一场景 FPS、采样与播放速率，避免手动变换和程序化驱动重复作用。

[![动画与缓存输出](../../project/2026-12-14-word-process-images/images/img024-daf247766cf7.png)](../../project/2026-12-14-word-process-images/images/img024-daf247766cf7.png)

<a id="pro-5"></a>

## 性能问题与流程取舍

墙体弯折需要足够分段，但对整套资产统一 Subdivide 会同时增加几何、UV 求值与缓存成本。历史试验中，椅子和房间动画曾分别达到约 2 GB、4 GB，减面又影响了细小构件和轮廓。

因此后续制作优先规划变形区域、低密度参考与 UV，再增加细节；将细分限制在必要区域，避免在完成整套资产后重新处理全部几何。

[![性能问题与流程取舍](../../project/2026-12-14-word-process-images/images/img025-e470871bcb81.png)](../../project/2026-12-14-word-process-images/images/img025-e470871bcb81.png)

<a id="pro-6"></a>

## 制作结果

形成了可调桌椅、房间壳体和环境运动的原型，并打通缓存进入 UE 的场景编排路径。主要经验是：**参数化必须与资产身份、UV 和输出方式一起设计，才能支持持续迭代。**

---

<a id="read-1"></a>
<a id="read-2"></a>
<a id="read-3"></a>
<a id="read-4"></a>
<a id="layout-section-1"></a>
<a id="asset-packaging"></a>
<a id="layout-section-2"></a>
<a id="session"></a>
<a id="layout-section-3"></a>
<a id="desk-height"></a>
<a id="layout-section-4"></a>
<a id="curves"></a>
<a id="layout-section-5"></a>
<a id="boolean"></a>
<a id="layout-section-6"></a>
<a id="preview"></a>
<a id="layout-section-7"></a>
<a id="animation"></a>
<a id="layout-section-8"></a>
<a id="uv"></a>
<a id="layout-section-9"></a>
<a id="props"></a>
<a id="layout-section-10"></a>
<a id="early-effects-experiment"></a>
<a id="layout-section-11"></a>
<a id="next-time"></a>
<a id="layout-section-12"></a>

[完整节点记录与过程图片](SOURCE_NOTES.md)
