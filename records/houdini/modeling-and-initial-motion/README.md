<!-- language-switch:start -->
<p align="right">
  <a href="../../../i18n/en/records/houdini/modeling-and-initial-motion/README.md"><kbd>English</kbd></a> ·
  <a href="../../../i18n/de/records/houdini/modeling-and-initial-motion/README.md"><kbd>Deutsch</kbd></a> ·
  <a href="README.md"><kbd>中文 ✓</kbd></a>
</p>
<!-- language-switch:end -->

# 程序化教室：从桌椅建模到空间运动

我想搭建一个既能保持教室秩序、又能在梦境里发生变化的空间。于是先从桌椅和房间壳体入手，逐步把尺寸、排列、开口和运动变成可以调整的规则。

[← 个人作品集](../../../README.md) · [制作过程总览](../../project/classroom-process-guide/README.md)

[先把桌椅拆成能控制的部件](#read-1) · [房间壳体与参数接口](#read-2) · [先在 Houdini 调好运动，再进入 UE](#read-3) · [这版原型留下的经验](#read-4)

<a id="read-1"></a>

## 先把桌椅拆成能控制的部件

早期桌椅由我手工连接节点制作。为了随机调整高度，我把桌面与支架分开，让每套桌椅对应一个控制点。这样可以调整整体排列，也可以让不同桌椅有不同高度。后面修改时，我发现稳定的物件身份比点号更可靠：删点、重排或合并之后，仍要知道哪一个部件属于哪张桌子。

[![先把桌椅拆成能控制的部件](../../../records/project/2026-12-14-word-process-images/images/img019-bac0e5877f92.png)](../../../records/project/2026-12-14-word-process-images/images/img019-bac0e5877f92.png)

<a id="read-2"></a>

## 房间壳体与参数接口

房间先做成可调的体块，再用 Boolean 确定门窗开口。开洞位置要同时考虑以后放什么窗框、门体，以及灯光怎样进入。参数封装进 HDA 后，我可以在 UE 里调整。联动过程中也遇到过命名与 Session 连接问题，版本匹配和重新建立 Session 是当时的重要检查步骤。

[![房间壳体与参数接口](../../../records/project/2026-12-14-word-process-images/images/img008-afd872934cfb.png)](../../../records/project/2026-12-14-word-process-images/images/img008-afd872934cfb.png)

<a id="read-3"></a>

## 先在 Houdini 调好运动，再进入 UE

桌椅的随机飞散与房间弯折逐渐形成了梦境空间。后来 Codex 协助我编写运动代码和节点连接，我继续负责运动方向、参数和效果判断。为了控制运算负担，我优先在 Houdini 调整，再通过缓存进入 UE，由 Sequencer 编排。这个阶段完成的是场景动画；游戏中的碰撞与蓝图交互是另一项工作。

[![先在 Houdini 调好运动，再进入 UE](../../../records/project/2026-12-14-word-process-images/images/img024-daf247766cf7.png)](../../../records/project/2026-12-14-word-process-images/images/img024-daf247766cf7.png)

<a id="read-4"></a>

## 这版原型留下的经验

最贵的返工来自前面没有想清楚的结构。过早细分会放大模型、UV 和导出的计算量；复杂嵌套也让局部编辑越来越难。下一次我会先定部件身份、变形方式和 UV，再增加细节。早期粒子与曲面特效因运算负担停止，但它们帮助我明确了当前项目的技术预算。



---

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

[完整过程图片与原始制作笔记](SOURCE_NOTES.md)
