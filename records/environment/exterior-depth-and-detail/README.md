<!-- language-switch:start -->
<p align="right">
  <a href="../../../i18n/en/records/environment/exterior-depth-and-detail/README.md"><kbd>English</kbd></a> ·
  <a href="../../../i18n/de/records/environment/exterior-depth-and-detail/README.md"><kbd>Deutsch</kbd></a> ·
  <a href="README.md"><kbd>中文 ✓</kbd></a>
</p>
<!-- language-switch:end -->

# 补齐窗外世界，再回到室内构图

桌椅和教室建立了近景与中景，窗外却还是空的。我接着补楼群、树带和操场，再用 Photoshop 推敲空间关系，逐步确定最后的构图。

[← 个人作品集](../../../README.md) · [制作过程总览](../../project/classroom-process-guide/README.md)

[用程序化体块组织楼群](#read-1) · [远景用树带，近景另做树](#read-2) · [先在 Photoshop 决定，再回三维落实](#read-3) · [框景、复用与最后的调光](#read-4)

<a id="read-1"></a>

## 用程序化体块组织楼群

楼体在 Houdini 里生成，再放进 UE。描述需求时，我逐渐学会像搭积木一样拆分：先明确尺寸、开口和重复模块，只保留当前镜头需要的控制。不是参数越多越好，能快速改到想要的形体才重要。

[![用程序化体块组织楼群](../../project/2026-12-14-exterior-depth/images/02-preview.webp)](../../project/2026-12-14-exterior-depth/images/02-original.png)

<a id="read-2"></a>

## 远景用树带，近景另做树

远处植被沿用了建筑表现的做法：收集图像、制作树卡，再在 Houdini 排列。近处树木需要更完整的轮廓和层次，因此另外尝试了 SpeedTree。操场则用贴图承载大部分地面信息，把建模时间留给镜头里真正需要体积的东西。

[![远景用树带，近景另做树](../../project/2026-12-14-exterior-depth/images/06-preview.webp)](../../project/2026-12-14-exterior-depth/images/06-original.png)

<a id="read-3"></a>

## 先在 Photoshop 决定，再回三维落实

我画建筑基准线、放小贴图，比较哪些位置需要体块、哪里该留空。确定大关系后，再回场景制作，减少边想边加造成的反复。原先的教室壳体也在这时派上用场：调整长宽高，继续生成走廊。

[![先在 Photoshop 决定，再回三维落实](../../project/2026-12-14-photoshop-reuse-lighting/images/01-preview.webp)](../../project/2026-12-14-photoshop-reuse-lighting/images/01-original.png)

<a id="read-4"></a>

## 框景、复用与最后的调光

近处门框帮助建立前景，窗外景物补充纵深。我继续复用已有资产，也回 Blender 处理旧窗帘模型。最后先在较明亮的条件下看清材质和空间，再收回到需要的气氛，避免越修越暗，把问题都藏进阴影。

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
