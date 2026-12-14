<!-- language-switch:start -->
<p align="right">
  <a href="../../../i18n/en/records/houdini/uv-and-material-workflow/README.md"><kbd>English</kbd></a> ·
  <a href="../../../i18n/de/records/houdini/uv-and-material-workflow/README.md"><kbd>Deutsch</kbd></a> ·
  <a href="README.md"><kbd>中文 ✓</kbd></a>
</p>
<!-- language-switch:end -->

# 动画资产 UV 管线：参考映射、拓扑对应与贴图连续性

这项工作围绕一个贯穿 Houdini、Substance Painter 与 UE 的问题：如何让程序化桌椅和房间在变形后，继续使用已经制作的贴图。主要难点从 UV 展开质量，逐步转向动画几何与参考 UV 的对应关系。

[← 项目介绍](../../../projects/ein-leben-mehr/README.md) · [Houdini](../../../Houdini.md)

[问题定位](#pro-1) · [管线设计：静止参考与实时几何分工](#pro-2) · [检查与迭代方法](#pro-3) · [生产影响与后续修改](#pro-4) · [流程结论](#pro-5)

<a id="pro-1"></a>


## UV 展开的阶段对照

| 早期碎岛 | 静态展开改善 |
| --- | --- |
| [![早期碎岛](images/07-preview.webp)](images/07-original.png) | [![静态展开改善](images/nov08-09/04-preview.webp)](images/nov08-09/04-original.png) |

此对照说明静态 UV 布局的改善。动画中的贴图连续性还取决于动态几何与参考的面角对应，需另行验证。


## 问题定位

| 阶段 | 现象 | 对应检查 |
| --- | --- | --- |
| Painter 导入 | UV 岛碎片化、可绘制面积不足 | 切缝、岛面积、纹素密度和材质分配 |
| 木质表面 | 纹理方向不一致 | UV 岛朝向与构件方向 |
| 动画播放 | 静态贴图正常，运动后错位 | 实时输入、UV 属性级别和拓扑对应 |
| 后期加孔／螺母 | 原贴图无法稳定保留 | 拓扑变化、旧 UV 转移与重投射方案 |

最初我通过颜色区分木材、金属和构件，但颜色分类只解决材质选择，未解决 UV 的切分和布局。进入 Painter 后，逐块手绘补救的成本暴露了上游问题。

[![问题定位](images/07-preview.webp)](images/07-original.png)

<a id="pro-2"></a>

## 管线设计：静止参考与实时几何分工

早期网络使用了 Time Shift、UV Unwrap、UV Layout 与 Attribute Copy：从参考状态取得 UV，再与实时几何结合。Time Shift 的作用是固定取样时间，不能简单地等同于“动画 UV 错误”。

这类流程的关键约束是：

1. 最终输出保持实时几何，而不是冻结后的模型。
2. 明确 `uv` 的属性级别及复制范围，避免覆盖其他动画属性。
3. 建立点、面和局部面角的可靠对应。
4. 在减面、Boolean 或重新生成拓扑后，重新检查对应关系。

拓扑稳定时，UV 数值可以保持不变；纹理会随表面运动。逐帧重新展开并不是让贴图跟随动画的必要条件，反而可能引入布局跳变和额外计算。

[![管线设计：静止参考与实时几何分工](images/08-preview.webp)](images/08-original.png)

<a id="pro-3"></a>

## 检查与迭代方法

我采用编号棋盘格检查拉伸、朝向和密度，并比较静止与运动状态。墙面重点是连续的可绘制区域，桌椅还要保持构件间的纹理比例和木纹方向。

`0–1` 图集布局、重复平铺与纹素密度分别控制不同问题。进入 Painter 前先确定用途，再分配岛面积和边距，避免通过强行放大或反复绘制掩盖源 UV 问题。

[![检查与迭代方法](../../project/2026-12-14-art-and-code-props/images/04-preview.webp)](../../project/2026-12-14-art-and-code-props/images/04-original.png)

<a id="pro-4"></a>

## 生产影响与后续修改

这段排错改变了我的制作顺序：模型结构与 UV 应在精细贴图前确定，动画和导出也要尽早纳入检查。

后来给既有桌椅增加螺母／孔洞的修订没有稳定保留旧贴图，最终停止。它说明修改完成资产时，需要同时规划拓扑、UV 和贴图转移。静态改善、动画对应和改拓扑后的兼容性是不同的技术任务。

<a id="pro-5"></a>

## 流程结论

这项研究形成了可复用的排错顺序：**先检查输入与属性，再检查拓扑对应，最后检查布局和贴图表现。** 逐次修改、节点状态与后续修复保留在完整技术记录中。

---

<a id="read-1"></a>
<a id="read-2"></a>
<a id="read-3"></a>
<a id="read-4"></a>
<a id="layout-section-1"></a>
<a id="layout-section-2"></a>
<a id="layout-section-3"></a>
<a id="layout-section-4"></a>
<a id="layout-section-5"></a>
<a id="layout-section-6"></a>
<a id="nov08-09-continuation"></a>
<a id="layout-section-7"></a>
<a id="layout-section-8"></a>
<a id="layout-section-9"></a>
<a id="layout-section-10"></a>
<a id="wall-uv-and-window-integration"></a>
<a id="layout-section-11"></a>
<a id="layout-section-12"></a>
<a id="layout-section-13"></a>
<a id="checker-tests-nov19-20"></a>
<a id="layout-section-14"></a>
<a id="layout-section-15"></a>

[完整节点记录与过程图片](SOURCE_NOTES.md)
