<!-- language-switch:start -->
<p align="right">
  <a href="README.md"><kbd>中文 ✓</kbd></a> ·
  <a href="../../../i18n/en/records/environment/focal-detail-and-color-finishing/README.md"><kbd>English</kbd></a> ·
  <a href="../../../i18n/de/records/environment/focal-detail-and-color-finishing/README.md"><kbd>Deutsch</kbd></a>
</p>
<!-- language-switch:end -->

# 重点资产精修、冷暖组织与最终画面

<!-- layout:v1:start -->
[过程总览](../../project/classroom-process-guide/README.md) · [← 远景、空间复用与调光](../exterior-depth-and-detail/README.md)
<!-- layout:v1:end -->



更新: 2026-12-14

根据本人口述与 2026-12-09 至 12-11 的 22 张历史截图整理。全部原始 PNG 保留，轻量预览可点击查看原图；先完整记录，后续再筛选。压缩包标题中的 AAA 表达我的制作目标和个人语气，正文用具体方法与画面说明成果。

[环境美术](../../../Environment.md) · [材质](../../../Material.md) · [Dream System](../../../Dream_System.md) · [前一阶段：空间与调光](../exterior-depth-and-detail/README.md#photoshop-reuse-and-lighting) · [UV 问题与技术记录](../../../records/houdini/uv-and-material-workflow/README.md)



<!-- layout:v1:start -->
**本页目录**

- [1. 按镜头与受光位置分配精修预算](#layout-section-1)
- [2. UE 作为调色板，以及有授权的资产复用](#layout-section-2)
- [3. 复用动画逻辑，也保留修改 UV 的失败](#layout-section-3)
- [4. 达芬奇笑脸与 BP Dream System 的复用](#layout-section-4)
- [5. 以油画的冷暖关系校正局部颜色](#layout-section-5)
- [6. 印象派方向：从 PS 方案到 Painter 贴图](#layout-section-6)
- [7. 定稿画面与后期交接](#layout-section-7)
<!-- layout:v1:end -->



<!-- layout:v1:start -->
<a id="layout-section-1"></a>
<!-- layout:v1:end -->

## 1. 按镜头与受光位置分配精修预算

这一阶段，我不再平均细化所有资产，而是挑出观众真正会看的位置：近处的门、画面中受光且泛蓝的椅子，以及前景几把椅子。灯光、明暗和色彩对比会引导注意力，所以这些位置优先投入时间。受光只是本场景的判断依据之一，还需结合画面占比、清晰度、轮廓和叙事作用。

115842 记录前景门与室内，120943 是 Painter 门表面与二维布局，125050 是回到 UE 后的整体画面；151715 继续处理桌椅。按我的制作回顾，前景主要精修了四把椅子，就足以服务这个机位。这是按可见贡献取舍，不意味着其他机位也已经完成。

我口述的“雕刻”在此主要指表面纹理、磨损和凹凸细节的精修。Painter 画面不能单独证明新增了几何雕刻或位移。162719 展示当时的异变场景，便于比较细节在不同画面状态中的作用。

[![FIN01 | 2026-12-09 115842 — 前景门与受光桌椅的精修前状态](../../project/2026-12-14-focal-detail-finishing/images/01-preview.webp)](../../project/2026-12-14-focal-detail-finishing/images/01-original.png)

**FIN01 | 2026-12-09 115842 — 前景门与受光桌椅的精修前状态**



<!-- layout:v1:start -->
<details>
<summary>更多过程图 · 4 张 · 点击展开</summary>
<!-- layout:v1:end -->

[![FIN02 | 2026-12-09 120943 — Painter 门表面与二维布局](../../project/2026-12-14-focal-detail-finishing/images/02-preview.webp)](../../project/2026-12-14-focal-detail-finishing/images/02-original.png)

**FIN02 | 2026-12-09 120943 — Painter 门表面与二维布局**

[![FIN04 | 2026-12-09 125050 — 门与教室回到 UE 后的画面](../../project/2026-12-14-focal-detail-finishing/images/04-preview.webp)](../../project/2026-12-14-focal-detail-finishing/images/04-original.png)

**FIN04 | 2026-12-09 125050 — 门与教室回到 UE 后的画面**

[![FIN05 | 2026-12-09 151715 — Painter 桌椅重点区域精修](../../project/2026-12-14-focal-detail-finishing/images/05-preview.webp)](../../project/2026-12-14-focal-detail-finishing/images/05-original.png)

**FIN05 | 2026-12-09 151715 — Painter 桌椅重点区域精修**

[![FIN06 | 2026-12-09 162719 — 异变教室的阶段效果](../../project/2026-12-14-focal-detail-finishing/images/06-preview.webp)](../../project/2026-12-14-focal-detail-finishing/images/06-original.png)

**FIN06 | 2026-12-09 162719 — 异变教室的阶段效果**

<!-- layout:v1:start -->
</details>
<!-- layout:v1:end -->





<!-- layout:v1:start -->
<a id="layout-section-2"></a>
<!-- layout:v1:end -->

## 2. UE 作为调色板，以及有授权的资产复用

123251 展示 UE 材质图和场景。我把 UE 当作调色板：借助 Lerp 和颜色混合，让局部材质接近整体光色，而不只逐件追求孤立的“好看”。这是我强调的美术职责，不是说 UE 只能用于混色，或我只使用了一个节点。

Lerp 按 Alpha 在两个输入之间插值；它是混合的工具，不会自动协调画面。要判断各区域的明暗、饱和度、边缘和冷暖，必要时用遮罩与参数控制。避免过暗、过亮、过灰或过分跳出的区域，仍是人的判断。

175449 对应复用其他来源模型后的场景。**据本人说明，相关模型由他人赠予，已获得商业使用授权。** 这一来源和授权说明必须保留，不把第三方模型写成全部由我原创；本批没有附授权文件，也不能只从场景截图确定具体资产清单。

[![FIN03 | 2026-12-09 123251 — UE 场景与颜色混合材质图](../../project/2026-12-14-focal-detail-finishing/images/03-preview.webp)](../../project/2026-12-14-focal-detail-finishing/images/03-original.png)

**FIN03 | 2026-12-09 123251 — UE 场景与颜色混合材质图**



<!-- layout:v1:start -->
<details>
<summary>更多过程图 · 1 张 · 点击展开</summary>
<!-- layout:v1:end -->

[![FIN07 | 2026-12-09 175449 — 复用第三方模型后的场景；授权据作者说明](../../project/2026-12-14-focal-detail-finishing/images/07-preview.webp)](../../project/2026-12-14-focal-detail-finishing/images/07-original.png)

**FIN07 | 2026-12-09 175449 — 复用第三方模型后的场景；授权据作者说明**

<!-- layout:v1:start -->
</details>
<!-- layout:v1:end -->





<!-- layout:v1:start -->
<a id="layout-section-3"></a>
<!-- layout:v1:end -->

## 3. 复用动画逻辑，也保留修改 UV 的失败

我继续加入书本，把新资产接入此前的节点与飞散逻辑。195848 是书本棋盘格／节点画面，112133 是桌椅及书本的棋盘格检查；174317 与 174428 分别展示常态和异变效果。已经打通的逻辑可以成为扩展基础，但新物体的身份、变换、UV、材质和父子关系仍需分别确认，不能仅因看起来一起飞散就假定完整动画通过。

另一方面，后来给既有桌椅补螺母／孔洞的尝试没有成功保留旧 UV 和手绘贴图，最终被我放弃。它与已有记录中“新增螺丝／Boolean 后的椅子 UV 修复未通过并停止”一致，不应被这些较好看的阶段图改写为已修复。

教训不是所有改 UV 都必然破坏手绘，而是拓扑、UV 布局、材质分配改变后，已有贴图的对应关系不能默认继续成立。先明确修改目标、后续变形和贴图保留方式；若需转移或重投射，要单独验证。本轮不重启已停止的修复。

我也意识到 AI 协作必须可检查：要么让它掌握当前节点和约束，要么让我能看懂它改了什么。只盲等一段不透明的 UV 代码，不利于定位问题。

[![FIN08 | 2026-12-09 195848 — Houdini 书本棋盘格与节点](../../project/2026-12-14-focal-detail-finishing/images/08-preview.webp)](../../project/2026-12-14-focal-detail-finishing/images/08-original.png)

**FIN08 | 2026-12-09 195848 — Houdini 书本棋盘格与节点**



<!-- layout:v1:start -->
<details>
<summary>更多过程图 · 3 张 · 点击展开</summary>
<!-- layout:v1:end -->

[![FIN09 | 2026-12-10 112133 — 桌椅与书本的棋盘格检查](../../project/2026-12-14-focal-detail-finishing/images/09-preview.webp)](../../project/2026-12-14-focal-detail-finishing/images/09-original.png)

**FIN09 | 2026-12-10 112133 — 桌椅与书本的棋盘格检查**

[![FIN10 | 2026-12-10 174317 — 加入书本后的常态教室](../../project/2026-12-14-focal-detail-finishing/images/10-preview.webp)](../../project/2026-12-14-focal-detail-finishing/images/10-original.png)

**FIN10 | 2026-12-10 174317 — 加入书本后的常态教室**

[![FIN11 | 2026-12-10 174428 — 加入书本后的异变教室](../../project/2026-12-14-focal-detail-finishing/images/11-preview.webp)](../../project/2026-12-14-focal-detail-finishing/images/11-original.png)

**FIN11 | 2026-12-10 174428 — 加入书本后的异变教室**

<!-- layout:v1:start -->
</details>
<!-- layout:v1:end -->





<!-- layout:v1:start -->
<a id="layout-section-4"></a>
<!-- layout:v1:end -->

## 4. 达芬奇笑脸与 BP Dream System 的复用

当画面缺少中心线索时，我想起此前在黑板上渐显笑脸的构想。与其把所有制作都放进 UE，我先用自己熟悉的 DaVinci Resolve 做笑脸图像／发光表现，再导入 UE。195436 是达芬奇制作界面，200854 是 UE 内相关资源和预览，212843 是笑脸进入异变场景后的画面。它们不说明最终一定使用哪种图片、视频格式或材质接法。

随后复用此前的 BP Dream System，让重点材质参与渐变与混合。系统名称和复用方式来自我的制作说明；截图展示视觉和编辑器阶段，不能独立认证完整触发、连续过渡、全部蓝图路径或 SceneCue 插件功能。

核心取舍是：当多款软件都能实现一个效果，优先选择当前最熟悉、最快达到目标且能顺利交接的方法。最后再回 UE 判断它是否真正建立了视觉焦点，而不只看单独的笑脸预览。

[![FIN12 | 2026-12-10 195436 — DaVinci Resolve 笑脸制作](../../project/2026-12-14-focal-detail-finishing/images/12-preview.webp)](../../project/2026-12-14-focal-detail-finishing/images/12-original.png)

**FIN12 | 2026-12-10 195436 — DaVinci Resolve 笑脸制作**



<!-- layout:v1:start -->
<details>
<summary>更多过程图 · 2 张 · 点击展开</summary>
<!-- layout:v1:end -->

[![FIN13 | 2026-12-10 200854 — UE 中的笑脸资源与预览](../../project/2026-12-14-focal-detail-finishing/images/13-preview.webp)](../../project/2026-12-14-focal-detail-finishing/images/13-original.png)

**FIN13 | 2026-12-10 200854 — UE 中的笑脸资源与预览**

[![FIN14 | 2026-12-10 212843 — 笑脸进入异变空间后的画面](../../project/2026-12-14-focal-detail-finishing/images/14-preview.webp)](../../project/2026-12-14-focal-detail-finishing/images/14-original.png)

**FIN14 | 2026-12-10 212843 — 笑脸进入异变空间后的画面**

<!-- layout:v1:start -->
</details>
<!-- layout:v1:end -->





<!-- layout:v1:start -->
<a id="layout-section-5"></a>
<!-- layout:v1:end -->

## 5. 以油画的冷暖关系校正局部颜色

整体色调接近目标后，我继续检查局部冷暖。前景桌面与椅子可以同时存在冷反光和暖受光；色相、明度与饱和度共同帮助它们从环境里分离，而不是给所有东西统一刷一层暖色或冷色。

234543 展示我在 Painter 将包调整为红色的阶段，002152 是随后常态教室的结果；011554 继续展示异变场景与材质／时间线编辑。按我的判断，包所在区域原先偏冷，红色包提供了需要的暖色对照。这是具体构图中的取舍，不是“任何冷区都必须放红色”的公式。

这也是我的美术贡献：观察画面哪里过于同质、哪里应该对比，再选择颜色、强度和面积。自动化可以执行改色，是否该改、改到什么程度仍由我判断。

[![FIN15 | 2026-12-10 234543 — 红书包的 Painter 调整](../../project/2026-12-14-focal-detail-finishing/images/15-preview.webp)](../../project/2026-12-14-focal-detail-finishing/images/15-original.png)

**FIN15 | 2026-12-10 234543 — 红书包的 Painter 调整**



<!-- layout:v1:start -->
<details>
<summary>更多过程图 · 2 张 · 点击展开</summary>
<!-- layout:v1:end -->

[![FIN16 | 2026-12-11 002152 — 红书包加入后的常态画面](../../project/2026-12-14-focal-detail-finishing/images/16-preview.webp)](../../project/2026-12-14-focal-detail-finishing/images/16-original.png)

**FIN16 | 2026-12-11 002152 — 红书包加入后的常态画面**

[![FIN17 | 2026-12-11 011554 — 异变画面、材质图与时间线](../../project/2026-12-14-focal-detail-finishing/images/17-preview.webp)](../../project/2026-12-14-focal-detail-finishing/images/17-original.png)

**FIN17 | 2026-12-11 011554 — 异变画面、材质图与时间线**

<!-- layout:v1:start -->
</details>
<!-- layout:v1:end -->





<!-- layout:v1:start -->
<a id="layout-section-6"></a>
<!-- layout:v1:end -->

## 6. 印象派方向：从 PS 方案到 Painter 贴图

100506 是我在 Photoshop 继续推敲的色彩方案：借鉴印象派、特别是莫奈带给我的光色启发，把更丰富的色块关系带进异变空间。这里记录影响与方向；本包没有可明确辨认并核对出处的莫奈原作，不随意补写作品名，也不把参考画归为我的原创。

111511 展示 Painter 中的表面与分成条块的二维布局。既有栏杆／相关部件的 UV 被拆成许多块，连续的图像与笔触难以一次铺开，导致精修更费力。截图可以显示布局形态，但不能独立判断每个岛为何这样切开。本段沿现有布局继续制作，没有声称重新展开或修复了此前已停止的 UV 任务。

183854 已呈现更丰富的冷暖、地面与空间表面变化。按我的回顾，画面比之前更成熟；这是美术阶段的主观评价，不是某种“AAA”等级的认证。关键在于继续比较整体和局部，而不是只增加纹理噪点。

[![FIN18 | 2026-12-11 100506 — Photoshop 印象派方向的画面推敲](../../project/2026-12-14-focal-detail-finishing/images/18-preview.webp)](../../project/2026-12-14-focal-detail-finishing/images/18-original.png)

**FIN18 | 2026-12-11 100506 — Photoshop 印象派方向的画面推敲**



<!-- layout:v1:start -->
<details>
<summary>更多过程图 · 2 张 · 点击展开</summary>
<!-- layout:v1:end -->

[![FIN19 | 2026-12-11 111511 — Painter 表面与条块状二维布局](../../project/2026-12-14-focal-detail-finishing/images/19-preview.webp)](../../project/2026-12-14-focal-detail-finishing/images/19-original.png)

**FIN19 | 2026-12-11 111511 — Painter 表面与条块状二维布局**

[![FIN20 | 2026-12-11 183854 — 更丰富的光色与表面阶段](../../project/2026-12-14-focal-detail-finishing/images/20-preview.webp)](../../project/2026-12-14-focal-detail-finishing/images/20-original.png)

**FIN20 | 2026-12-11 183854 — 更丰富的光色与表面阶段**

<!-- layout:v1:start -->
</details>
<!-- layout:v1:end -->





<!-- layout:v1:start -->
<a id="layout-section-7"></a>
<!-- layout:v1:end -->

## 7. 定稿画面与后期交接

按本次口述，常态教室定稿对应文件 **2026-12-11 214003**；口述先提到 213923、后改口为 214013，均以实际文件名为准。220359 是达芬奇中的异变教室与后期界面。最后回到熟悉的达芬奇做后期，是这段美术流程的收束。

“定稿”表示我在这一轮选定的画面状态，不等于完整游戏、所有机位、全部过渡、导出规格或性能均已验证。本轮只整理文档与图像，没有修改原生模型、材质或蓝图。作品集可以展示这些选定画面；个人技术记录继续保留未解决问题和失败路线。

[![FIN21 | 2026-12-11 214003 — 作者选定的常态教室定稿画面](../../project/2026-12-14-focal-detail-finishing/images/21-preview.webp)](../../project/2026-12-14-focal-detail-finishing/images/21-original.png)

**FIN21 | 2026-12-11 214003 — 作者选定的常态教室定稿画面**



<!-- layout:v1:start -->
<details>
<summary>更多过程图 · 1 张 · 点击展开</summary>
<!-- layout:v1:end -->

[![FIN22 | 2026-12-11 220359 — DaVinci Resolve 中的异变教室与后期](../../project/2026-12-14-focal-detail-finishing/images/22-preview.webp)](../../project/2026-12-14-focal-detail-finishing/images/22-original.png)

**FIN22 | 2026-12-11 220359 — DaVinci Resolve 中的异变教室与后期**

<!-- layout:v1:start -->
</details>
<!-- layout:v1:end -->



[本批原图与来源校验清单](../../project/2026-12-14-focal-detail-finishing/manifest.json)
