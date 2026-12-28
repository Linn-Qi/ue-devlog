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

精细绘制前检查材质归属、UV 面积、朝向和拉伸。墙面与小道具分别确定纹理尺度，并区分图集打包与重复平铺，减少材质错配和可绘制面积不足。

[![先让表面适合绘制](../../project/2026-12-14-environment-lookdev/images/05-preview.webp)](../../project/2026-12-14-environment-lookdev/images/05-original.png)

<a id="read-2"></a>

## 纹理生产与自动化分工

测试过 Painter Python 与 Sampler 图片转材质，用于底色和重复操作。考虑本项目的导入与调整成本，最终以 Painter 投射、缩放、图层叠加和手工精修为主，在实际模型上检查配色。

[![让自动化做底稿，把时间留给判断](../../project/2026-12-14-environment-lookdev/images/06-preview.webp)](../../project/2026-12-14-environment-lookdev/images/06-original.png)

<a id="read-3"></a>

## UE 材质整合与渲染差异

UE 母材质统一贴图连接与参数。图案尺度和位置仍取决于各资产 UV；玻璃、反射和透明度在引擎中单独调整，以最终场景光照为准。

[![在 UE 检查最终的材质与光照关系](../../project/2026-12-14-environment-lookdev/images/12-preview.webp)](../../project/2026-12-14-environment-lookdev/images/12-original.png)

<a id="read-4"></a>

## 地板闪烁：待解决问题

地板闪烁的原因尚未确认。偏绿法线图仅是排查线索，后续需分别测试贴图通道、法线设置、粗糙度与重叠表面；当前保留为待解决问题。


---

<a id="layout-section-1"></a>
<a id="layout-section-2"></a>
<a id="layout-section-3"></a>
<a id="layout-section-4"></a>
<a id="layout-section-5"></a>
<a id="layout-section-6"></a>
<a id="layout-section-7"></a>

[完整过程图片与原始制作笔记](SOURCE_NOTES.md)
