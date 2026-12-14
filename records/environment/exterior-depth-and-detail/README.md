<!-- language-switch:start -->
<p align="right">
  <a href="README.md"><kbd>中文 ✓</kbd></a> ·
  <a href="../../../i18n/en/records/environment/exterior-depth-and-detail/README.md"><kbd>English</kbd></a> ·
  <a href="../../../i18n/de/records/environment/exterior-depth-and-detail/README.md"><kbd>Deutsch</kbd></a>
</p>
<!-- language-switch:end -->

# 远景补全、前景框景与细节深化

更新: 2026-12-14

[返回环境美术](../../../Environment.md) · [前一阶段：贴图与材质整合](../texturing-and-look-development/README.md) · [构图发展](../composition-and-value-development/README.md) · [城市／远景植被既有技术记录](../../../Houdini.md#city-forest-20261129)

## 1. 从室内到完整景深

桌椅提供近景，教室形成中景，窗洞和灯光已经建立空间，但窗外缺少足够的远景。这一阶段不是继续堆满室内，而是补齐楼群、植被和地面，让相机视角中的室内外关系成立。图像时间为 2026-11-29 与 12-03；口述顺序据此整理。全部 14 张原图保留，后续再筛选。“3A美术师是如何炼成的”是上传包名，不作为已达到某种制作等级的认证。


## 2. Houdini 楼体：把需求拆成可控制的积木

105307 是单体楼的制作状态，113236 是楼群与节点组织，115306 对应 UE 中的楼群，134647 记录从教室看向窗外的整合结果。楼体由 Houdini 程序化生成，再进入 UE；口述中一度说成“UE 统一生成”，这里按截图和后续纠正区分职责。

我的比喻是让机器人搭乐高：需要明确体量、长宽高、开口位置、重复模块和哪些部分独立可调。AI 容易写出过多暂时用不到的功能，所以先描述当前镜头真正需要的最小控制，再逐项增加。截图中的滑块和节点表现了控制接口，不等于所有功能、整个节点网络或 HDA 打包都已验证。本批也没有新的 HDA 或源代码交付；较早的城市生成记录保留各自的验收范围。

[![DEPTH01 | 2026-11-29 105307 — 单体楼与参数化制作](../../project/2026-12-14-exterior-depth/images/01-preview.webp)](../../project/2026-12-14-exterior-depth/images/01-original.png)

**DEPTH01 | 2026-11-29 105307 — 单体楼与参数化制作**

[![DEPTH02 | 2026-11-29 113236 — Houdini 楼群排列与节点](../../project/2026-12-14-exterior-depth/images/02-preview.webp)](../../project/2026-12-14-exterior-depth/images/02-original.png)

**DEPTH02 | 2026-11-29 113236 — Houdini 楼群排列与节点**

[![DEPTH03 | 2026-11-29 115306 — UE 中的室外楼群](../../project/2026-12-14-exterior-depth/images/03-preview.webp)](../../project/2026-12-14-exterior-depth/images/03-original.png)

**DEPTH03 | 2026-11-29 115306 — UE 中的室外楼群**

[![DEPTH04 | 2026-11-29 134647 — 室内机位与窗外楼体](../../project/2026-12-14-exterior-depth/images/04-preview.webp)](../../project/2026-12-14-exterior-depth/images/04-original.png)

**DEPTH04 | 2026-11-29 134647 — 室内机位与窗外楼体**

## 3. 橡皮泥辅助法：把空间意图变得可见

这是我提出的沟通办法：先用橡皮泥捏出体块或用手绘表达，再拍摄正面、侧面，标注尺寸、开口和必须保留的关系，让 AI 分析并转成建模需求。先得到简单草模，人工对照修改，再扩展节点与参数。

下图是本次新生成的 **AI 方法示意图**，不是我的实物照片，也不是软件操作截图或已经验证的自动重建流程。照片可以减少语言歧义，但不能独立确定精确尺寸、遮挡部分或生产拓扑，仍需文字约束和人工检查。

[![DEPTH15 | 本次生成 — AI 方法示意：橡皮泥—拍照标注—参数化草模—人工对照](../../project/2026-12-14-exterior-depth/images/15-preview.webp)](../../project/2026-12-14-exterior-depth/images/15-original.png)

**DEPTH15 | 本次生成 — AI 方法示意：橡皮泥—拍照标注—参数化草模—人工对照**

## 4. 远景树带与近景树分开解决

135800 是 Pinterest 的树木图像参考收集。借鉴建筑表现的方法，我把树木图像／透明树卡引入 Houdini，在远处组织成树带；145357 展示排列，154518 展示从室内观察的阶段效果。这里不把参考截图误写成下载了完整三维树模型。最初颜色偏深，仍需回到相机机位判断植被和楼群的关系。

近景树需要另一种细节层级。200921 的软件界面可读到 **SpeedTree Modeler 10.0.0**，对应口述中的“spring tree”。这次我只需要一棵可用树的模型，并未深入研究其整套生成、风动或优化流程。截图只证明软件中的树预览，不证明该树后来已在 UE 完成导入、LOD、风动或性能验收。口述 2200748 没有独立对应文件，采用明确存在的 200921。

[![DEPTH05 | 2026-11-29 135800 — Pinterest 树木图像参考](../../project/2026-12-14-exterior-depth/images/05-preview.webp)](../../project/2026-12-14-exterior-depth/images/05-original.png)

**DEPTH05 | 2026-11-29 135800 — Pinterest 树木图像参考**

[![DEPTH06 | 2026-11-29 145357 — Houdini 远景树带](../../project/2026-12-14-exterior-depth/images/06-preview.webp)](../../project/2026-12-14-exterior-depth/images/06-original.png)

**DEPTH06 | 2026-11-29 145357 — Houdini 远景树带**

[![DEPTH07 | 2026-11-29 154518 — 补充窗外远景后的教室](../../project/2026-12-14-exterior-depth/images/07-preview.webp)](../../project/2026-12-14-exterior-depth/images/07-original.png)

**DEPTH07 | 2026-11-29 154518 — 补充窗外远景后的教室**

[![DEPTH12 | 2026-12-03 200921 — SpeedTree 树模型预览](../../project/2026-12-14-exterior-depth/images/12-preview.webp)](../../project/2026-12-14-exterior-depth/images/12-original.png)

**DEPTH12 | 2026-12-03 200921 — SpeedTree 树模型预览**

## 5. 操场贴图：按镜头分配制作成本

213730 展示楼群之间的操场与 UE 材质图。我沿用建筑效果图的拼贴思路，用操场图像承载地面信息，再调整体颜色和材质表现，避免为这段背景把所有跑道细节逐件建模。它适合本次视角所需的背景，不等于完整可游玩的操场，也没有单独证明性能收益。相机更近、视差更强或需要交互时，应重新判断哪些部分需要真实几何。

[![DEPTH13 | 2026-12-03 213730 — 操场图像与 UE 材质整合](../../project/2026-12-14-exterior-depth/images/13-preview.webp)](../../project/2026-12-14-exterior-depth/images/13-original.png)

**DEPTH13 | 2026-12-03 213730 — 操场图像与 UE 材质整合**

## 6. 前景框景、表面细节与持续调光

173111 的近处门框与门扇形成前景遮挡，窗边亮区、桌椅重复和远处黑板构成纵深。173411 换到另一侧，以门窗边缘框住更明亮的室内和墙报区域。它们已接近我想要的构图，但不是“细节越多越好”：近景应帮助观看方向，不能无意遮住主体。以上是根据截图作出的画面分析，不假定每次机位变化都有已记录的参数。

之后继续补椅面等局部纹理与墙报。185541 是 Painter 桌椅表面阶段；224141 是墙报与二维布局；230818 是 12 月 3 日墙报完成贴图后的室内近景，按要求接在纸张制作后面。

这一阶段我开始使用 Height 控制表面凹凸的深浅。需区分：Height 是高度数据，可能用于凹凸／法线生成或位移；它并不自动增加真实几何，效果还取决于软件、通道和材质设置。这批截图不足以确认某一种完整转换实现。

灯光贯穿全过程：每次补楼群、树带或表面细节，都要从最终机位重新判断明暗、色彩和主体。不同屏幕的亮度、色彩设置及显示环境可能改变观感，但本批没有校色测量，不能确定差异原因。美术阶段先记录到这里，后续技术问题另接；没有将这些历史画面写成所有 UV、玻璃或闪烁问题均已解决。

[![DEPTH08 | 2026-11-29 173111 — 门框与门扇形成前景层次](../../project/2026-12-14-exterior-depth/images/08-preview.webp)](../../project/2026-12-14-exterior-depth/images/08-original.png)

**DEPTH08 | 2026-11-29 173111 — 门框与门扇形成前景层次**

[![DEPTH09 | 2026-11-29 173411 — 另一侧机位的室内构图](../../project/2026-12-14-exterior-depth/images/09-preview.webp)](../../project/2026-12-14-exterior-depth/images/09-original.png)

**DEPTH09 | 2026-11-29 173411 — 另一侧机位的室内构图**

[![DEPTH10 | 2026-11-29 185541 — Painter 桌椅表面与纹理细节](../../project/2026-12-14-exterior-depth/images/10-preview.webp)](../../project/2026-12-14-exterior-depth/images/10-original.png)

**DEPTH10 | 2026-11-29 185541 — Painter 桌椅表面与纹理细节**

[![DEPTH11 | 2026-11-29 224141 — Painter 墙报与二维布局](../../project/2026-12-14-exterior-depth/images/11-preview.webp)](../../project/2026-12-14-exterior-depth/images/11-original.png)

**DEPTH11 | 2026-11-29 224141 — Painter 墙报与二维布局**

[![DEPTH14 | 2026-12-03 230818 — 墙报完成贴图后的室内近景](../../project/2026-12-14-exterior-depth/images/14-preview.webp)](../../project/2026-12-14-exterior-depth/images/14-original.png)

**DEPTH14 | 2026-12-03 230818 — 墙报完成贴图后的室内近景**

[原图与来源索引](../../project/2026-12-14-exterior-depth/manifest.json)
