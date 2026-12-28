<!-- language-switch:start -->
<p align="right">
  <a href="../../../i18n/en/records/environment/exterior-depth-and-detail/README.md"><kbd>English</kbd></a> ·
  <a href="../../../i18n/de/records/environment/exterior-depth-and-detail/README.md"><kbd>Deutsch</kbd></a> ·
  <a href="README.md"><kbd>中文 ✓</kbd></a>
</p>
<!-- language-switch:end -->

# 环境扩展：远景构建、模块复用与场景整合

为补齐教室镜头的空间层次，我制作窗外楼群与植被，结合图像式地面、模块化壳体和 Photoshop 空间推敲。制作投入按相机距离与实际可见内容分配。

**技术重点**：Houdini 楼群 · 树卡与 SpeedTree · Photoshop 拼贴 · 壳体参数化

[← 个人作品集](../../../README.md) · [制作过程总览](../../project/classroom-process-guide/README.md)

[参数化楼群与控制范围](#read-1) · [植被层级与图像式远景](#read-2) · [空间预演与壳体复用](#read-3) · [前景框景、资产复用与光照调整](#read-4)

<a id="read-1"></a>

## 参数化楼群与控制范围

在 Houdini 中生成楼体并导入 UE，将控制拆分为尺寸、开口与重复模块。参数范围围绕当前镜头设置，以支持快速调整体量和排列。

[![用程序化体块组织楼群](../../project/2026-12-14-exterior-depth/images/02-preview.webp)](../../project/2026-12-14-exterior-depth/images/02-original.png)

<a id="read-2"></a>

## 植被层级与图像式远景

远景植被由图像树卡在 Houdini 中排列，近景树木另用 SpeedTree 测试完整轮廓。操场主要以贴图表达地面信息，将建模投入集中在镜头需要的体积上。

[![远景用树带，近景另做树](../../project/2026-12-14-exterior-depth/images/06-preview.webp)](../../project/2026-12-14-exterior-depth/images/06-original.png)

<a id="read-3"></a>

## 空间预演与壳体复用

通过建筑基准线与图像拼贴确定体块、留白和空间比例，再进入三维制作。已有教室壳体通过长宽高参数调整，复用于走廊。

[![先在 Photoshop 决定，再回三维落实](../../project/2026-12-14-photoshop-reuse-lighting/images/01-preview.webp)](../../project/2026-12-14-photoshop-reuse-lighting/images/01-original.png)

<a id="read-4"></a>

## 前景框景、资产复用与光照调整

门框建立前景遮挡，窗外景物补充纵深；既有资产继续复用，窗帘在 Blender 中修整。材质与空间先在较亮条件下检查，再收敛到目标氛围。

[![框景、复用与最后的调光](../../project/2026-12-14-photoshop-reuse-lighting/images/10-preview.webp)](../../project/2026-12-14-photoshop-reuse-lighting/images/10-original.png)


---

<a id="layout-section-1"></a>
<a id="layout-section-2"></a>
<a id="layout-section-3"></a>
<a id="layout-section-4"></a>
<a id="layout-section-5"></a>
<a id="layout-section-6"></a>
<a id="photoshop-reuse-and-lighting"></a>
<a id="layout-section-7"></a>
<a id="layout-section-8"></a>
<a id="layout-section-9"></a>
<a id="layout-section-10"></a>
<a id="layout-section-11"></a>

[完整过程图片与原始制作笔记](SOURCE_NOTES.md)
