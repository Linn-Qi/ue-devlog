<!-- language-switch:start -->
<p align="right">
  <a href="../../../i18n/en/records/environment/texturing-and-look-development/README.md"><kbd>English</kbd></a> ·
  <a href="../../../i18n/de/records/environment/texturing-and-look-development/README.md"><kbd>Deutsch</kbd></a> ·
  <a href="README.md"><kbd>中文 ✓</kbd></a>
</p>
<!-- language-switch:end -->

# 表面制作管线：UV 准备、Painter 贴图与 UE 材质整合

我将表面制作分为 UV／材质组织、纹理生产和引擎整合三个阶段。Painter 承担主要绘制与投射，Python 辅助重复操作，UE 负责最终光照下的材质连接与参数调整。

**技术重点**：Texture Set · UV 投射与尺度 · Python 底色处理 · 材质参数

[← 个人作品集](../../../README.md) · [制作过程总览](../../project/classroom-process-guide/README.md)

[UV 与材质分组准备](#read-1) · [纹理生产与自动化分工](#read-2) · [UE 材质整合与渲染差异](#read-3) · [地板闪烁：待解决问题](#read-4)

<a id="read-1"></a>

## UV 与材质分组准备

我遇到过材质分配混乱、岛太小和纹理错位。进入精细绘制前，需要检查每类表面的材质归属，以及 UV 的面积、方向和拉伸。大墙面与小道具不能机械地共用同一套缩放；图集打包和重复平铺也要分别处理。

[![先让表面适合绘制](../../project/2026-12-14-environment-lookdev/images/05-preview.webp)](../../project/2026-12-14-environment-lookdev/images/05-original.png)

<a id="read-2"></a>

## 纹理生产与自动化分工

我试过 Painter Python，也试过 Sampler 的图片转材质。它们能帮助搭底色和处理重复步骤，但这次项目中，解释、导入和调整的总成本往往高于直接拼贴。因此主要在 Painter 投射、缩放、叠加和精修，在真实模型上判断哪块该是什么颜色。

[![让自动化做底稿，把时间留给判断](../../project/2026-12-14-environment-lookdev/images/06-preview.webp)](../../project/2026-12-14-environment-lookdev/images/06-original.png)

<a id="read-3"></a>

## UE 材质整合与渲染差异

UE 的母材质用于组织贴图和必要参数。共享材质可以统一逻辑，但图案大小与位置仍受各资产的 UV 影响。玻璃、反射和透明效果也要回 UE 单独调，不能期待每款软件里的预览完全一致。

[![在 UE 检查最终的材质与光照关系](../../project/2026-12-14-environment-lookdev/images/12-preview.webp)](../../project/2026-12-14-environment-lookdev/images/12-original.png)

<a id="read-4"></a>

## 地板闪烁：待解决问题

地板在场景里出现闪光，我当时怀疑过偏绿的法线图，但还没有找到可靠原因。下一步需要把贴图通道、法线设置、粗糙度和重叠表面分开测试。这项问题继续保留，避免以后把猜测当成已经修好的方法。



---

<a id="layout-section-1"></a>
<a id="layout-section-2"></a>
<a id="layout-section-3"></a>
<a id="layout-section-4"></a>
<a id="layout-section-5"></a>
<a id="layout-section-6"></a>
<a id="layout-section-7"></a>

[完整过程图片与原始制作笔记](SOURCE_NOTES.md)
