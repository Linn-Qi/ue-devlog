<!-- language-switch:start -->
<p align="right">
  <a href="i18n/en/Material.md"><kbd>English</kbd></a> ·
  <a href="i18n/de/Material.md"><kbd>Deutsch</kbd></a> ·
  <a href="Material.md"><kbd>中文 ✓</kbd></a>
</p>
<!-- language-switch:end -->

# 贴图与材质｜资产准备到引擎整合

[← 作品集](README.md) · [主项目](projects/ein-leben-mehr/README.md)

这套流程用于教室与室内道具：先检查几何和 UV，再制作贴图，最后在 UE 灯光下调整材质。软件分工依据当前任务和项目中的实际结果确定。

| 软件 | 主要工作 |
| --- | --- |
| Blender | 建模、拓扑清理、UV 与基础动画 |
| Substance 3D Painter | 表面细节、投射、PBR 通道与贴图导出 |
| Unreal Engine | 材质接入、玻璃表现、灯光下的颜色和反射调整 |

## 资产与 UV 准备

导入资产先检查纹理依赖、枢轴、面数、材质分配及 UV 拉伸。窗户、洗衣机和部分小道具按需要修复或重建。进入 Painter 前检查纹素密度、岛间距和可绘制区域，避免把几何问题带入贴图阶段。

## 表面制作

部分辅助道具使用 AI 生成的参考纹理，再经简化几何、UV 和 Painter 投射整合到场景；最终表面与尺度由我调整。该方法用于指定道具，不代表所有资产都采用同一流程。

Painter 负责表面变化和通道导出；UE 中继续检查受光、粗糙度与反射。玻璃材质结合雨水／污垢遮罩、法线和粗糙度变化，并通过室内灯光保持透视可读性。

[![玻璃材质制作记录](assets/previews/site/07ea1929885f4a74.webp)](https://github.com/user-attachments/assets/f21df2e0-ae03-4afa-ad63-f6642ff3a20c)

## 专项记录与当前边界

- [Painter 贴图与场景整合](records/environment/texturing-and-look-development/README.md)
- [动画 UV：参考映射与拓扑对应](records/houdini/uv-and-material-workflow/README.md)
- [代码辅助灰泥材质与保存恢复](Substance_Painter_AI_Codec.md)
- [新增道具 UV 与材质槽](records/houdini/2026-12-10-new-props-uv/README.md)：最新方案仍待本机与 Painter 复验；桌椅 Boolean 后的旧 UV 恢复已暂停。
- [天花板 Hard Light 混色](records/unreal/2026-12-11-ceiling-hardlight/README.md)：方案记录，尚无本轮 UE／Painter 实施或渲染验收。

---

<a id="overview"></a>
<a id="asset-validation--reconstruction"></a>
<a id="challenge"></a>
<a id="solution"></a>
<a id="result"></a>
<a id="blender-modeling-workflow"></a>
<a id="challenge-1"></a>
<a id="workflow"></a>
<a id="key-lesson"></a>
<a id="result-1"></a>
<a id="uv-preparation"></a>
<a id="challenge-2"></a>
<a id="solution-1"></a>
<a id="result-2"></a>
<a id="key-takeaway"></a>
<a id="rapid-asset-production-workflow"></a>
<a id="goal"></a>
<a id="workflow-1"></a>
<a id="advantages"></a>
<a id="example-assets"></a>
<a id="result-3"></a>
<a id="substance-painter-workflow"></a>
<a id="challenge-3"></a>
<a id="solution-2"></a>
<a id="benefits"></a>
<a id="result-4"></a>
<a id="glass-material-development"></a>
<a id="challenge-4"></a>
<a id="solution-3"></a>
<a id="result-5"></a>
<a id="technical-highlights"></a>
<a id="software-responsibility-separation"></a>
<a id="blender"></a>
<a id="substance-painter"></a>
<a id="unreal-engine-5"></a>
<a id="key-takeaway-1"></a>
<a id="technical-takeaways"></a>
<a id="2026-12-12新增道具-uv-与天花板强光混色补记"></a>

[完整制作笔记与历史截图](https://github.com/Linn-Qi/ue-devlog/blob/15c03396245ffd1eebace86025a138dc3fa625df/Material.md) · [原始记录](Material_SOURCE_NOTES.md)
