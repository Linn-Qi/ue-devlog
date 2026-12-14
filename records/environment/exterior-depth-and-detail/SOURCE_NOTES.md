<!-- language-switch:start -->
<p align="right">
  <a href="../../../i18n/en/records/environment/exterior-depth-and-detail/README.md"><kbd>English</kbd></a> ·
  <a href="../../../i18n/de/records/environment/exterior-depth-and-detail/README.md"><kbd>Deutsch</kbd></a> ·
  <a href="README.md"><kbd>中文 ✓</kbd></a>
</p>
<!-- language-switch:end -->

# 远景补全、前景框景与细节深化

<!-- layout:v1:start -->
[过程总览](../../project/classroom-process-guide/README.md) · [← 贴图、材质与场景整合](../texturing-and-look-development/README.md) · [重点精修与最终画面 →](../focal-detail-and-color-finishing/README.md)
<!-- layout:v1:end -->



更新: 2026-12-14

[返回环境美术](../../../Environment.md) · [前一阶段：贴图与材质整合](../texturing-and-look-development/README.md) · [构图发展](../composition-and-value-development/README.md) · [城市／远景植被既有技术记录](../../../Houdini.md#city-forest-20261129)



<!-- layout:v1:start -->
**本页目录**

- [1. 从室内到完整景深](#layout-section-1)
- [2. Houdini 楼体：把需求拆成可控制的积木](#layout-section-2)
- [3. 橡皮泥辅助法：把空间意图变得可见](#layout-section-3)
- [4. 远景树带与近景树分开解决](#layout-section-4)
- [5. 操场贴图：按镜头分配制作成本](#layout-section-5)
- [6. 前景框景、表面细节与持续调光](#layout-section-6)
- [7. Photoshop 空间拼贴：先决定放什么，再回到三维制作](#layout-section-7)
- [8. 第一次实际复用壳体：由教室生成走廊](#layout-section-8)
- [9. 小道具、Blender 窗帘与明亮状态下的调光](#layout-section-9)
- [10. 回到 Dream System：常态教室与异变教室并行推进](#layout-section-10)
- [后续：重点表面与最终画面](#layout-section-11)
<!-- layout:v1:end -->



<!-- layout:v1:start -->
<a id="layout-section-1"></a>
<!-- layout:v1:end -->

## 1. 从室内到完整景深

桌椅提供近景，教室形成中景，窗洞和灯光已经建立空间，但窗外缺少足够的远景。这一阶段不是继续堆满室内，而是补齐楼群、植被和地面，让相机视角中的室内外关系成立。本章前半 14 张截图为 2026-11-29 与 12-03，后半新增 11 张为 12-05 至 12-08；口述顺序据此整理。25 张历史原图全部保留，另有 1 张明确标注的 AI 方法示意图，后续再筛选。“3A美术师是如何炼成的”是上传包名，不作为已达到某种制作等级的认证。




<!-- layout:v1:start -->
<a id="layout-section-2"></a>
<!-- layout:v1:end -->

## 2. Houdini 楼体：把需求拆成可控制的积木

105307 是单体楼的制作状态，113236 是楼群与节点组织，115306 对应 UE 中的楼群，134647 记录从教室看向窗外的整合结果。楼体由 Houdini 程序化生成，再进入 UE；口述中一度说成“UE 统一生成”，这里按截图和后续纠正区分职责。

我的比喻是让机器人搭乐高：需要明确体量、长宽高、开口位置、重复模块和哪些部分独立可调。AI 容易写出过多暂时用不到的功能，所以先描述当前镜头真正需要的最小控制，再逐项增加。截图中的滑块和节点表现了控制接口，不等于所有功能、整个节点网络或 HDA 打包都已验证。本批也没有新的 HDA 或源代码交付；较早的城市生成记录保留各自的验收范围。

[![DEPTH01 | 2026-11-29 105307 — 单体楼与参数化制作](../../project/2026-12-14-exterior-depth/images/01-preview.webp)](../../project/2026-12-14-exterior-depth/images/01-original.png)

**DEPTH01 | 2026-11-29 105307 — 单体楼与参数化制作**



<!-- layout:v1:start -->
<details>
<summary>更多过程图 · 3 张 · 点击展开</summary>
<!-- layout:v1:end -->

[![DEPTH02 | 2026-11-29 113236 — Houdini 楼群排列与节点](../../project/2026-12-14-exterior-depth/images/02-preview.webp)](../../project/2026-12-14-exterior-depth/images/02-original.png)

**DEPTH02 | 2026-11-29 113236 — Houdini 楼群排列与节点**

[![DEPTH03 | 2026-11-29 115306 — UE 中的室外楼群](../../project/2026-12-14-exterior-depth/images/03-preview.webp)](../../project/2026-12-14-exterior-depth/images/03-original.png)

**DEPTH03 | 2026-11-29 115306 — UE 中的室外楼群**

[![DEPTH04 | 2026-11-29 134647 — 室内机位与窗外楼体](../../project/2026-12-14-exterior-depth/images/04-preview.webp)](../../project/2026-12-14-exterior-depth/images/04-original.png)

**DEPTH04 | 2026-11-29 134647 — 室内机位与窗外楼体**

<!-- layout:v1:start -->
</details>
<!-- layout:v1:end -->





<!-- layout:v1:start -->
<a id="layout-section-3"></a>
<!-- layout:v1:end -->

## 3. 橡皮泥辅助法：把空间意图变得可见

这是我提出的沟通办法：先用橡皮泥捏出体块或用手绘表达，再拍摄正面、侧面，标注尺寸、开口和必须保留的关系，让 AI 分析并转成建模需求。先得到简单草模，人工对照修改，再扩展节点与参数。

下图是本次新生成的 **AI 方法示意图**，不是我的实物照片，也不是软件操作截图或已经验证的自动重建流程。照片可以减少语言歧义，但不能独立确定精确尺寸、遮挡部分或生产拓扑，仍需文字约束和人工检查。

[![DEPTH15 | 本次生成 — AI 方法示意：橡皮泥—拍照标注—参数化草模—人工对照](../../project/2026-12-14-exterior-depth/images/15-preview.webp)](../../project/2026-12-14-exterior-depth/images/15-original.png)

**DEPTH15 | 本次生成 — AI 方法示意：橡皮泥—拍照标注—参数化草模—人工对照**



<!-- layout:v1:start -->
<a id="layout-section-4"></a>
<!-- layout:v1:end -->

## 4. 远景树带与近景树分开解决

135800 是 Pinterest 的树木图像参考收集。借鉴建筑表现的方法，我把树木图像／透明树卡引入 Houdini，在远处组织成树带；145357 展示排列，154518 展示从室内观察的阶段效果。这里不把参考截图误写成下载了完整三维树模型。最初颜色偏深，仍需回到相机机位判断植被和楼群的关系。

近景树需要另一种细节层级。200921 的软件界面可读到 **SpeedTree Modeler 10.0.0**，对应口述中的“spring tree”。这次我只需要一棵可用树的模型，并未深入研究其整套生成、风动或优化流程。截图只证明软件中的树预览，不证明该树后来已在 UE 完成导入、LOD、风动或性能验收。口述 2200748 没有独立对应文件，采用明确存在的 200921。

[![DEPTH05 | 2026-11-29 135800 — Pinterest 树木图像参考](../../project/2026-12-14-exterior-depth/images/05-preview.webp)](../../project/2026-12-14-exterior-depth/images/05-original.png)

**DEPTH05 | 2026-11-29 135800 — Pinterest 树木图像参考**



<!-- layout:v1:start -->
<details>
<summary>更多过程图 · 3 张 · 点击展开</summary>
<!-- layout:v1:end -->

[![DEPTH06 | 2026-11-29 145357 — Houdini 远景树带](../../project/2026-12-14-exterior-depth/images/06-preview.webp)](../../project/2026-12-14-exterior-depth/images/06-original.png)

**DEPTH06 | 2026-11-29 145357 — Houdini 远景树带**

[![DEPTH07 | 2026-11-29 154518 — 补充窗外远景后的教室](../../project/2026-12-14-exterior-depth/images/07-preview.webp)](../../project/2026-12-14-exterior-depth/images/07-original.png)

**DEPTH07 | 2026-11-29 154518 — 补充窗外远景后的教室**

[![DEPTH12 | 2026-12-03 200921 — SpeedTree 树模型预览](../../project/2026-12-14-exterior-depth/images/12-preview.webp)](../../project/2026-12-14-exterior-depth/images/12-original.png)

**DEPTH12 | 2026-12-03 200921 — SpeedTree 树模型预览**

<!-- layout:v1:start -->
</details>
<!-- layout:v1:end -->





<!-- layout:v1:start -->
<a id="layout-section-5"></a>
<!-- layout:v1:end -->

## 5. 操场贴图：按镜头分配制作成本

213730 展示楼群之间的操场与 UE 材质图。我沿用建筑效果图的拼贴思路，用操场图像承载地面信息，再调整体颜色和材质表现，避免为这段背景把所有跑道细节逐件建模。它适合本次视角所需的背景，不等于完整可游玩的操场，也没有单独证明性能收益。相机更近、视差更强或需要交互时，应重新判断哪些部分需要真实几何。

[![DEPTH13 | 2026-12-03 213730 — 操场图像与 UE 材质整合](../../project/2026-12-14-exterior-depth/images/13-preview.webp)](../../project/2026-12-14-exterior-depth/images/13-original.png)

**DEPTH13 | 2026-12-03 213730 — 操场图像与 UE 材质整合**



<!-- layout:v1:start -->
<a id="layout-section-6"></a>
<!-- layout:v1:end -->

## 6. 前景框景、表面细节与持续调光

173111 的近处门框与门扇形成前景遮挡，窗边亮区、桌椅重复和远处黑板构成纵深。173411 换到另一侧，以门窗边缘框住更明亮的室内和墙报区域。它们已接近我想要的构图，但不是“细节越多越好”：近景应帮助观看方向，不能无意遮住主体。以上是根据截图作出的画面分析，不假定每次机位变化都有已记录的参数。

之后继续补椅面等局部纹理与墙报。185541 是 Painter 桌椅表面阶段；224141 是墙报与二维布局；230818 是 12 月 3 日墙报完成贴图后的室内近景，按要求接在纸张制作后面。

这一阶段我开始使用 Height 控制表面凹凸的深浅。需区分：Height 是高度数据，可能用于凹凸／法线生成或位移；它并不自动增加真实几何，效果还取决于软件、通道和材质设置。这批截图不足以确认某一种完整转换实现。

灯光贯穿全过程：每次补楼群、树带或表面细节，都要从最终机位重新判断明暗、色彩和主体。不同屏幕的亮度、色彩设置及显示环境可能改变观感，但本批没有校色测量，不能确定差异原因。美术阶段先记录到这里，后续技术问题另接；没有将这些历史画面写成所有 UV、玻璃或闪烁问题均已解决。

[![DEPTH08 | 2026-11-29 173111 — 门框与门扇形成前景层次](../../project/2026-12-14-exterior-depth/images/08-preview.webp)](../../project/2026-12-14-exterior-depth/images/08-original.png)

**DEPTH08 | 2026-11-29 173111 — 门框与门扇形成前景层次**



<!-- layout:v1:start -->
<details>
<summary>更多过程图 · 4 张 · 点击展开</summary>
<!-- layout:v1:end -->

[![DEPTH09 | 2026-11-29 173411 — 另一侧机位的室内构图](../../project/2026-12-14-exterior-depth/images/09-preview.webp)](../../project/2026-12-14-exterior-depth/images/09-original.png)

**DEPTH09 | 2026-11-29 173411 — 另一侧机位的室内构图**

[![DEPTH10 | 2026-11-29 185541 — Painter 桌椅表面与纹理细节](../../project/2026-12-14-exterior-depth/images/10-preview.webp)](../../project/2026-12-14-exterior-depth/images/10-original.png)

**DEPTH10 | 2026-11-29 185541 — Painter 桌椅表面与纹理细节**

[![DEPTH11 | 2026-11-29 224141 — Painter 墙报与二维布局](../../project/2026-12-14-exterior-depth/images/11-preview.webp)](../../project/2026-12-14-exterior-depth/images/11-original.png)

**DEPTH11 | 2026-11-29 224141 — Painter 墙报与二维布局**

[![DEPTH14 | 2026-12-03 230818 — 墙报完成贴图后的室内近景](../../project/2026-12-14-exterior-depth/images/14-preview.webp)](../../project/2026-12-14-exterior-depth/images/14-original.png)

**DEPTH14 | 2026-12-03 230818 — 墙报完成贴图后的室内近景**

<!-- layout:v1:start -->
</details>
<!-- layout:v1:end -->



[原图与来源索引](../../project/2026-12-14-exterior-depth/manifest.json)


<a id="photoshop-reuse-and-lighting"></a>

本段新增 11 张截图，文件名日期为 2026-12-05 至 12-08；均保留原始 PNG，并提供可点击查看原图的轻量预览。图片日期用于整理顺序，不替代各项工程验收。



<!-- layout:v1:start -->
<a id="layout-section-7"></a>
<!-- layout:v1:end -->

## 7. Photoshop 空间拼贴：先决定放什么，再回到三维制作

在楼群、树带和操场建立之后，我用 Photoshop 继续推敲场景：画出建筑与透视基准线，放入小贴图，借助窗外假景判断哪里需要什么、哪些体量应该保留、哪些区域应该留空。这里既有贴图制作，也有画面上的空间方案推敲，不能把所有 Photoshop 操作都当成已经应用到模型的 UV 贴图。

这延续了我的建筑图板经验：先在二维画面里比较整体关系，确定方向，再回三维场景落实资产、位置和材料。它帮助减少“临时想到一个就加一个”的反复，而不是让拼贴替代真实的空间检查。121210 与 130921 两张 Photoshop 画面分别记录基准线／拼贴，以及进一步整合的画面方案。


[![PS01 | 2026-12-05 121210 — Photoshop 建筑基准线与室内外拼贴](../../project/2026-12-14-photoshop-reuse-lighting/images/01-preview.webp)](../../project/2026-12-14-photoshop-reuse-lighting/images/01-original.png)

**PS01 | 2026-12-05 121210 — Photoshop 建筑基准线与室内外拼贴**



<!-- layout:v1:start -->
<details>
<summary>更多过程图 · 1 张 · 点击展开</summary>
<!-- layout:v1:end -->

[![PS02 | 2026-12-05 130921 — Photoshop 中进一步整合的画面方案](../../project/2026-12-14-photoshop-reuse-lighting/images/02-preview.webp)](../../project/2026-12-14-photoshop-reuse-lighting/images/02-original.png)

**PS02 | 2026-12-05 130921 — Photoshop 中进一步整合的画面方案**

<!-- layout:v1:start -->
</details>
<!-- layout:v1:end -->





<!-- layout:v1:start -->
<a id="layout-section-8"></a>
<!-- layout:v1:end -->

## 8. 第一次实际复用壳体：由教室生成走廊

这一阶段，我把此前的教室壳体用于走廊，通过调整长、宽、高及比例，快速获得另一种空间。这对我而言是一个明确转折：之前对正方体／壳体的参数化投入，第一次在新的空间需求里被实际复用。

这里的模块化价值是保留可编辑的生成逻辑，而不只是复制最终模型。当前口述确认了走廊形体的复用；不同尺寸下的 UV、开口、碰撞和最终引擎效果仍应按具体版本检查，不由“比例能调”直接推定全部正确。

同时，我在左侧加入 AI 辅助生成的凉亭，与另一侧假景共同组织窗外层次和遮挡。按口述，凉亭当时体量／资产规模仍偏大，但已经放入场景。这是当时的场景整合反馈，不等于后来另行记录的凉亭 HDA 封装或性能测试已经完成。


[![PS03 | 2026-12-05 174924 — 走廊壳体与 Houdini 节点组织](../../project/2026-12-14-photoshop-reuse-lighting/images/03-preview.webp)](../../project/2026-12-14-photoshop-reuse-lighting/images/03-original.png)

**PS03 | 2026-12-05 174924 — 走廊壳体与 Houdini 节点组织**



<!-- layout:v1:start -->
<details>
<summary>更多过程图 · 2 张 · 点击展开</summary>
<!-- layout:v1:end -->

[![PS04 | 2026-12-06 132519 — Houdini 凉亭模型与控制界面](../../project/2026-12-14-photoshop-reuse-lighting/images/04-preview.webp)](../../project/2026-12-14-photoshop-reuse-lighting/images/04-original.png)

**PS04 | 2026-12-06 132519 — Houdini 凉亭模型与控制界面**

[![PS05 | 2026-12-06 205114 — 窗外景观与室内遮挡的阶段效果](../../project/2026-12-14-photoshop-reuse-lighting/images/05-preview.webp)](../../project/2026-12-14-photoshop-reuse-lighting/images/05-original.png)

**PS05 | 2026-12-06 205114 — 窗外景观与室内遮挡的阶段效果**

<!-- layout:v1:start -->
</details>
<!-- layout:v1:end -->





<!-- layout:v1:start -->
<a id="layout-section-9"></a>
<!-- layout:v1:end -->

## 9. 小道具、Blender 窗帘与明亮状态下的调光

接着补充包等小道具。我的这轮 AI 辅助生成在包体曲面和结构上仍不理想，需要继续判断与修整；不能据此认定 AI 无法制作任何曲面。

窗帘则复用了我此前在 Blender 制作的模型，并在 Blender 继续处理。这次选择与我已有资产、操作经验和窗帘动画目标有关，说明工作流会随任务调整，而不是永久排除某一个软件。152856 对应 12 月 8 日的 UE 画面，记录窗帘与教室的场景整合，并非 Blender 操作截图。Blender 制作路径来自本人口述；这张静止图不证明完整窗帘动画通过。

这一阶段，我发现自己容易越做越暗：暗部能强化气氛，也可能掩盖资产和表面的不足。因此我的方法是先把场景放到较明亮的日光条件下，检查模型、材质、空间层次与主体是否仍然成立，再精修最终气氛。**明亮不等于所有灯光拉满，也不等于没有明暗层次。** 判断时要一起看曝光、间接光、材质响应和最终机位，不能只凭一张暗图决定单一原因。

之后继续修改模型、制作贴图、复用其他场景资产，并反复比较整体效果。文件名现已对应：20514 为 12 月 6 日 205114；193／32／5 为 12 月 8 日 193325；21103 为同日 211003。这些图记录了外景整合到常态教室进一步精修的过程。


[![PS06 | 2026-12-07 155907 — Houdini 中的背包模型试验](../../project/2026-12-14-photoshop-reuse-lighting/images/06-preview.webp)](../../project/2026-12-14-photoshop-reuse-lighting/images/06-original.png)

**PS06 | 2026-12-07 155907 — Houdini 中的背包模型试验**



<!-- layout:v1:start -->
<details>
<summary>更多过程图 · 4 张 · 点击展开</summary>
<!-- layout:v1:end -->

[![PS07 | 2026-12-07 162557 — Painter 背包表面与二维布局](../../project/2026-12-14-photoshop-reuse-lighting/images/07-preview.webp)](../../project/2026-12-14-photoshop-reuse-lighting/images/07-original.png)

**PS07 | 2026-12-07 162557 — Painter 背包表面与二维布局**

[![PS08 | 2026-12-08 152856 — UE 窗帘与教室整合画面](../../project/2026-12-14-photoshop-reuse-lighting/images/08-preview.webp)](../../project/2026-12-14-photoshop-reuse-lighting/images/08-original.png)

**PS08 | 2026-12-08 152856 — UE 窗帘与教室整合画面**

[![PS09 | 2026-12-08 193325 — 教室表面、色彩与光照的精修阶段](../../project/2026-12-14-photoshop-reuse-lighting/images/09-preview.webp)](../../project/2026-12-14-photoshop-reuse-lighting/images/09-original.png)

**PS09 | 2026-12-08 193325 — 教室表面、色彩与光照的精修阶段**

[![PS10 | 2026-12-08 211003 — 常态教室的进一步光色整合](../../project/2026-12-14-photoshop-reuse-lighting/images/10-preview.webp)](../../project/2026-12-14-photoshop-reuse-lighting/images/10-original.png)

**PS10 | 2026-12-08 211003 — 常态教室的进一步光色整合**

<!-- layout:v1:start -->
</details>
<!-- layout:v1:end -->





<!-- layout:v1:start -->
<a id="layout-section-10"></a>
<!-- layout:v1:end -->

## 10. 回到 Dream System：常态教室与异变教室并行推进

场景基础建立之后，我开始复用此前的 Dream System 推进异变教室，同时考虑常态与异变两种画面。按我的主观评价，口述 23093 对应的画面干净、好看，但仍有精修空间。该编号现对应 2026-12-08 230903：画面可见桌椅飞散、弯折空间、局部亮区和偏蓝紫的环境色。它与 211003 常态教室形成视觉对照，但不独立证明 Dream System 的蓝图、触发、过渡或插件实现。

到这里，下一阶段的重点是**精细痕迹与局部表面塑造**：在已有构图和明暗基础上增加可信的细节，而不是把“更脏、更暗或更多面”直接当作品质。具体如何实施，留待下一段口述与图片补充。本次记录先停在这个问题的提出处，没有虚构已经完成的雕刻、磨损、材质层或运行测试。


[![PS11 | 2026-12-08 230903 — 异变教室的整体视觉阶段](../../project/2026-12-14-photoshop-reuse-lighting/images/11-preview.webp)](../../project/2026-12-14-photoshop-reuse-lighting/images/11-original.png)

**PS11 | 2026-12-08 230903 — 异变教室的整体视觉阶段**

[本批原图与校验索引](../../project/2026-12-14-photoshop-reuse-lighting/manifest.json)




<!-- layout:v1:start -->
<a id="layout-section-11"></a>
<!-- layout:v1:end -->

## 后续：重点表面与最终画面

[重点资产精修、冷暖组织与最终画面](../focal-detail-and-color-finishing/README.md) — 继续记录 12 月 9–11 日门椅精修、笑脸、冷暖分区与达芬奇后期。
