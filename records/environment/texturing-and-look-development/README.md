<!-- language-switch:start -->
<p align="right">
  <a href="README.md"><kbd>中文 ✓</kbd></a> ·
  <a href="../../../i18n/en/records/environment/texturing-and-look-development/README.md"><kbd>English</kbd></a> ·
  <a href="../../../i18n/de/records/environment/texturing-and-look-development/README.md"><kbd>Deutsch</kbd></a>
</p>
<!-- language-switch:end -->

# 贴图、材质与环境美术整合

<!-- layout:v1:start -->
[过程总览](../../project/classroom-process-guide/README.md) · [← 构图、色彩与视觉焦点](../composition-and-value-development/README.md) · [远景、空间复用与调光 →](../exterior-depth-and-detail/README.md)
<!-- layout:v1:end -->



更新: 2026-12-14

[环境美术](../../../Environment.md) · [材质](../../../Material.md) · [UV](../../../records/houdini/uv-and-material-workflow/README.md) · [Painter Python](../../../Substance_Painter_AI_Codec.md) · [Dream System](../../../Dream_System.md)



<!-- layout:v1:start -->
**本页目录**

- [1. 阶段范围与结果](#layout-section-1)
- [2. UV、材质槽与可绘制布局](#layout-section-2)
- [3. Painter：自动化底稿，人工判断细节](#layout-section-3)
- [4. Sampler、Designer 与实际表面的预览](#layout-section-4)
- [5. UE 材质整合、光色与梦境画面](#layout-section-5)
- [6. 未解决：地板闪烁](#layout-section-6)
- [后续：远景补全与构图细化](#layout-section-7)
<!-- layout:v1:end -->



<!-- layout:v1:start -->
<a id="layout-section-1"></a>
<!-- layout:v1:end -->

## 1. 阶段范围与结果

这一阶段从快速补充资产转向教室的贴图、光色和场景整合。目标逐渐从“能不能做出来”变成“如何在有限时间内得到可控的美术效果”。以下是本人口述和 2026-11-23 至 11-28 的 15 张历史截图；静止截图只记录可见状态，不证明完整动画、导出或性能通过。先保留全部图片，之后再筛选。

11 月 8 日起的 UV 探索持续到 11 月 24–25 日左右，按本人回顾约两至三周，期间也穿插其他工作；不把多次提到的返工时间重复相加。11 月 26 日场景已形成较完整外观，但玻璃表现和地板闪烁仍需分别处理。

[![LOOK01 | 2026-11-23 225208 — 变形教室的阶段画面](../../project/2026-12-14-environment-lookdev/images/01-preview.webp)](../../project/2026-12-14-environment-lookdev/images/01-original.png)

**LOOK01 | 2026-11-23 225208 — 变形教室的阶段画面**



<!-- layout:v1:start -->
<a id="layout-section-2"></a>
<!-- layout:v1:end -->

## 2. UV、材质槽与可绘制布局

走线等程序化资产暴露了多层问题：几何是否有效、材质是否分对、Painter 的 Texture Set 是否对应，以及 UV 是否适合绘制。这些不能用一次“生成成功”代替检查。11 月 24 日的 Painter 图记录了异常外观；它不能独立确定是几何、UV、材质还是显示问题。

004520 是我认为更接近正确的一版，但画面里密集叠加的线本身不是验收证明。后续二维布局和棋盘格可用于检查岛的占用、尺度、拉伸及朝向。所谓“平铺放大占满格子”，在这里主要指把可绘制区域合理展开、放大并安排到目标图集中。**0–1 图集打包、重复平铺和纹素密度是三件事。** 要保留边距、按可见重要性分配面积；不必为了占满而破坏比例，重复材质也可以使用超出 0–1 的坐标。

143352 与 223603 提供了后续棋盘格状态。按我的反馈，观察到的贴图不再乱飞；本批没有完整逐帧测试。至于 Time Shift 当时究竟被删除还是改线，我已记不清，不能把它写成确定的修复。Time Shift 只是按指定时间取样，固定参考可用于正确的 UV 管线；关键仍是实时几何、属性级别和拓扑／面角对应。

[![LOOK02 | 2026-11-23 233650 — Houdini 房间与编号棋盘格检查](../../project/2026-12-14-environment-lookdev/images/02-preview.webp)](../../project/2026-12-14-environment-lookdev/images/02-original.png)

**LOOK02 | 2026-11-23 233650 — Houdini 房间与编号棋盘格检查**



<!-- layout:v1:start -->
<details>
<summary>更多过程图 · 5 张 · 点击展开</summary>
<!-- layout:v1:end -->

[![LOOK03 | 2026-11-24 190259 — Painter 中的异常外观与二维布局](../../project/2026-12-14-environment-lookdev/images/03-preview.webp)](../../project/2026-12-14-environment-lookdev/images/03-original.png)

**LOOK03 | 2026-11-24 190259 — Painter 中的异常外观与二维布局**

[![LOOK04 | 2026-11-25 004520 — Houdini UV 视图中的密集线条](../../project/2026-12-14-environment-lookdev/images/04-preview.webp)](../../project/2026-12-14-environment-lookdev/images/04-original.png)

**LOOK04 | 2026-11-25 004520 — Houdini UV 视图中的密集线条**

[![LOOK05 | 2026-11-25 142623 — Painter 中的房间与二维 UV 布局](../../project/2026-12-14-environment-lookdev/images/05-preview.webp)](../../project/2026-12-14-environment-lookdev/images/05-original.png)

**LOOK05 | 2026-11-25 142623 — Painter 中的房间与二维 UV 布局**

[![LOOK08 | 2026-11-26 143352 — 桌椅和房间的棋盘格检查](../../project/2026-12-14-environment-lookdev/images/08-preview.webp)](../../project/2026-12-14-environment-lookdev/images/08-original.png)

**LOOK08 | 2026-11-26 143352 — 桌椅和房间的棋盘格检查**

[![LOOK14 | 2026-11-27 223603 — 变形场景与书本／桌椅棋盘格](../../project/2026-12-14-environment-lookdev/images/14-preview.webp)](../../project/2026-12-14-environment-lookdev/images/14-original.png)

**LOOK14 | 2026-11-27 223603 — 变形场景与书本／桌椅棋盘格**

<!-- layout:v1:start -->
</details>
<!-- layout:v1:end -->





<!-- layout:v1:start -->
<a id="layout-section-3"></a>
<!-- layout:v1:end -->

## 3. Painter：自动化底稿，人工判断细节

我用 Painter Python 控制台尝试底色与批量操作，墙面和黑板区域是这一阶段的例子。180208 则记录更细的制作尝试与控制台错误。具体错误不由缩略图猜测，也不把一张结果图当作脚本全程通过。

我的实际结论是：这一套试验里，反复向 AI 解释工具位置、生成适配图片、导入与放置，再补法线／高度等通道，成本超过直接贴图拼贴。它不代表 Python 或 AI 原理上无法制作细节。此前旧灰泥脚本的成功步骤、保存失败和临时资源问题仍按独立记录保留。

因此我让 AI 辅助模型方向、底色和草稿，再以自己的审美判断整理 Pinterest 等来源的图片、投射、缩放、叠加和精修。类似建筑图板或 Photoshop 拼贴：工具帮助快速接近脑中的目标，最终颜色、比例、纹理位置由我判断。精细绘制仍依赖可用 UV，不能靠 Painter 掩盖错误的源模型。

[![LOOK06 | 2026-11-25 151314 — Painter 底色与 Python 控制台试验](../../project/2026-12-14-environment-lookdev/images/06-preview.webp)](../../project/2026-12-14-environment-lookdev/images/06-original.png)

**LOOK06 | 2026-11-25 151314 — Painter 底色与 Python 控制台试验**



<!-- layout:v1:start -->
<details>
<summary>更多过程图 · 1 张 · 点击展开</summary>
<!-- layout:v1:end -->

[![LOOK07 | 2026-11-25 180208 — 细节制作试验与控制台错误](../../project/2026-12-14-environment-lookdev/images/07-preview.webp)](../../project/2026-12-14-environment-lookdev/images/07-original.png)

**LOOK07 | 2026-11-25 180208 — 细节制作试验与控制台错误**

<!-- layout:v1:start -->
</details>
<!-- layout:v1:end -->





<!-- layout:v1:start -->
<a id="layout-section-4"></a>
<!-- layout:v1:end -->

## 4. Sampler、Designer 与实际表面的预览

212115 是 Sampler 的材质转换试验。转换之后仍要到 Painter 调整；对本项目这种有明确空间位置的图像，直接在 Painter 投射、缩放、拼贴更适合我的迭代。213840 展示另一组表面和二维布局。

球体预览可以观察材质对光的响应，但不能替代教室中具体位置、色块和比例的判断。Designer 也曾被考虑用于不同桌面的变化，最终因当时的探索成本搁置；它并不天然要求识别场景中所有相同模型，种子与参数也可生成变化。我的选择是这一项目以 Painter 为主，不是软件的普遍排名。

[![LOOK09 | 2026-11-26 212115 — Sampler 材质转换与球体预览](../../project/2026-12-14-environment-lookdev/images/09-preview.webp)](../../project/2026-12-14-environment-lookdev/images/09-original.png)

**LOOK09 | 2026-11-26 212115 — Sampler 材质转换与球体预览**



<!-- layout:v1:start -->
<details>
<summary>更多过程图 · 1 张 · 点击展开</summary>
<!-- layout:v1:end -->

[![LOOK10 | 2026-11-26 213840 — Painter 表面制作与二维布局](../../project/2026-12-14-environment-lookdev/images/10-preview.webp)](../../project/2026-12-14-environment-lookdev/images/10-original.png)

**LOOK10 | 2026-11-26 213840 — Painter 表面制作与二维布局**

<!-- layout:v1:start -->
</details>
<!-- layout:v1:end -->





<!-- layout:v1:start -->
<a id="layout-section-5"></a>
<!-- layout:v1:end -->

## 5. UE 材质整合、光色与梦境画面

215526 记录 UE 材质图，215957 展示墙面整合。共享母材质能统一逻辑，但不会自动对齐不同资产上的图案。以数字 7 为例，大小和位置取决于 UV 密度、岛朝向、坐标变换与每个实例的参数。材质实例也不等同于网格材质槽。可以建立更完整的控制，但当时的时间成本使我选择较直接的资产贴图流程。

224813 是 11 月 26 日变形教室的阶段画面，可复用到 Dream System。它呈现空间、桌椅、材质与光照的组合，不证明某个蓝图管理器或 SceneCue 的运行实现。口述中的 230064 没有对应到本包文件，不虚构该图。

玻璃和反射的跨软件差异仍需检查。几何能导入 UE，与 Blender／Painter 的着色器能否原样还原，是不同问题；透射、折射率、粗糙度、法线／切线和场景光照都会影响结果。此前搅拌机或本次玻璃的不满意结果，是个人测试反馈，不能写成“Blender 模型不能进入 UE”。

[![LOOK11 | 2026-11-26 215526 — UE 材质图与预览](../../project/2026-12-14-environment-lookdev/images/11-preview.webp)](../../project/2026-12-14-environment-lookdev/images/11-original.png)

**LOOK11 | 2026-11-26 215526 — UE 材质图与预览**



<!-- layout:v1:start -->
<details>
<summary>更多过程图 · 2 张 · 点击展开</summary>
<!-- layout:v1:end -->

[![LOOK12 | 2026-11-26 215957 — UE 墙面材质与光照整合](../../project/2026-12-14-environment-lookdev/images/12-preview.webp)](../../project/2026-12-14-environment-lookdev/images/12-original.png)

**LOOK12 | 2026-11-26 215957 — UE 墙面材质与光照整合**

[![LOOK13 | 2026-11-26 224813 — 梦境变形空间的美术阶段](../../project/2026-12-14-environment-lookdev/images/13-preview.webp)](../../project/2026-12-14-environment-lookdev/images/13-original.png)

**LOOK13 | 2026-11-26 224813 — 梦境变形空间的美术阶段**

<!-- layout:v1:start -->
</details>
<!-- layout:v1:end -->





<!-- layout:v1:start -->
<a id="layout-section-6"></a>
<!-- layout:v1:end -->

## 6. 未解决：地板闪烁

173224 对应 2026-11-28 的地板材质／场景截图。按我最新反馈，地板持续闪光，尚未解决。我怀疑偏绿的法线图，但**颜色外观不能单独证明根因**。本轮只有截图，没有该贴图原文件、材质完整参数或可运行工程，也没有实施修复。

下次排查：先确认输入真的是切线空间 Normal，而不是 Height 或打包通道；核对法线数据的 sRGB、Normalmap 压缩及采样类型，再按来源确认 DirectX／OpenGL 约定，不能盲目翻绿通道。同时隔离粗糙度／高光锯齿、法线／切线基础、重叠共面几何，以及光照、反射和时序采样。逐项对比后才能确定原因。

这一阶段的美术整理到此为止，之后继续记录技术开发；本文不会覆盖后来已经成功或被明确停止的 UV 工作。

[![LOOK15 | 2026-11-28 173224 — 地板材质检查；闪烁尚未解决](../../project/2026-12-14-environment-lookdev/images/15-preview.webp)](../../project/2026-12-14-environment-lookdev/images/15-original.png)

**LOOK15 | 2026-11-28 173224 — 地板材质检查；闪烁尚未解决**

[原图来源与校验清单](../../project/2026-12-14-environment-lookdev/manifest.json)




<!-- layout:v1:start -->
<a id="layout-section-7"></a>
<!-- layout:v1:end -->

## 后续：远景补全与构图细化

[远景补全与细节深化](../exterior-depth-and-detail/README.md) — 继续补充楼群、远景树带、近景树和操场，以门框建立前景层次，再补墙报与表面细节。原图均保留，灯光持续迭代。

[![DEPTH14 | 墙报完成贴图后的室内近景](../../project/2026-12-14-exterior-depth/images/14-preview.webp)](../../project/2026-12-14-exterior-depth/images/14-original.png)

230818（2026-12-03）：补在纸张／墙报制作之后的已贴图画面。
