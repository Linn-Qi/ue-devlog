<!-- language-switch:start -->
<p align="right">
  <a href="../../../i18n/en/records/houdini/uv-and-material-workflow/README.md"><kbd>English</kbd></a> ·
  <a href="../../../i18n/de/records/houdini/uv-and-material-workflow/README.md"><kbd>Deutsch</kbd></a> ·
  <a href="README.md"><kbd>中文 ✓</kbd></a>
</p>
<!-- language-switch:end -->

# UV 与动画：一次反复返工后的流程调整

桌椅能飞起来之后，真正拖慢制作的是 UV。模型在视口里看着没问题，一进 Painter 就出现碎岛；静态贴图好不容易成立，动画又把问题暴露出来。我因此重新调整了建模、UV 和贴图之间的顺序。

[← 个人作品集](../../../README.md) · [制作过程总览](../../project/classroom-process-guide/README.md)

[材质颜色分好了，UV 还没有准备好](#read-1) · [静态正常，动起来却错位](#read-2) · [用棋盘格检查，再投入精细贴图](#read-3) · [后期改拓扑，必须考虑已经画好的贴图](#read-4)

<a id="read-1"></a>

## 材质颜色分好了，UV 还没有准备好

我起初用颜色区分木头、金属和不同构件，以为已经可以进入材质制作。到了 Painter 才发现，UV 岛太碎、尺度和木纹方向也不合适。我曾用小笔刷逐块补救，花了很多时间，最后还是要回到源模型处理。颜色分类能帮助选材质，却不能代替切缝、展开和合理的岛布局。

[![材质颜色分好了，UV 还没有准备好](images/07-preview.webp)](images/07-original.png)

<a id="read-2"></a>

## 静态正常，动起来却错位

这段最容易误解的是 Time Shift。我当时把问题理解为“UV 被留在第一帧”，所以一直试着让 UV 跟动画跑。后来才理清：Time Shift 可以用来取一份静止参考；真正要检查的是实时几何有没有继续输出，以及参考 UV 是否复制到正确的面角。拓扑稳定时，UV 数值保持不变也能贴着表面运动。

[![静态正常，动起来却错位](images/08-preview.webp)](images/08-original.png)

<a id="read-3"></a>

## 用棋盘格检查，再投入精细贴图

我开始用编号棋盘格检查拉伸、密度和朝向，并在不同动画状态下比较。墙面需要足够连续、适合画图的区域；桌椅还要考虑木纹方向和部件比例。平铺材质与独立图集有不同要求，不能只追求把每个格子塞满。之后再进入 Painter，调整才更有效率。

[![用棋盘格检查，再投入精细贴图](../../../records/project/2026-12-14-art-and-code-props/images/04-preview.webp)](../../../records/project/2026-12-14-art-and-code-props/images/04-original.png)

<a id="read-4"></a>

## 后期改拓扑，必须考虑已经画好的贴图

后来给桌椅增加螺母和孔洞时，我没能稳定保留旧 UV 与手绘贴图，最终停下了这项修改。它让我更重视先规划再细化：提前想清楚模型以后怎样变、哪些部位会继续改，以及贴图能否转移。这让我把“后续还要怎样修改”也放进最初的建模计划。



---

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

[完整过程图片与原始制作笔记](SOURCE_NOTES.md)
