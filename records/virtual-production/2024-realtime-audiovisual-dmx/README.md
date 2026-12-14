<!-- language-switch:start -->
<p align="right">
  <a href="../../../i18n/en/records/virtual-production/2024-realtime-audiovisual-dmx/README.md"><kbd>English</kbd></a> ·
  <a href="../../../i18n/de/records/virtual-production/2024-realtime-audiovisual-dmx/README.md"><kbd>Deutsch</kbd></a> ·
  <a href="README.md"><kbd>中文 ✓</kbd></a>
</p>
<!-- language-switch:end -->

# 2024｜实时视听与灯光联动：TouchDesigner × Rhino × UE × MagicQ

> 历史毕业作品 · 可选补充阅读

[![AV12 | 2024-05-03 142213 — 暖金灯光、坡道与人物剪影](../../project/2026-12-14-graduation-audiovisual/images/12-preview.webp)](../../project/2026-12-14-graduation-audiovisual/images/12-original.png)

**AV12 | 2024-05-03 142213 — 暖金灯光、坡道与人物剪影**


[能力总览](../../../CAPABILITIES.md)


**时期：2024 年 4–5 月（依据原始截图日期）**  
**类型：独立历史作品案例 / 虚拟展演、空间视觉与舞台灯光**  
**工具：TouchDesigner · Rhino 7 · Unreal Engine · Datasmith · UE DMX · MagicQ（用户说明）**

> 这是 **2024 年的独立虚拟展演实践**，不是 2026 年《Ein Leben Mehr》项目，也不应被归类为 AI 生成作品。后期的程序化游戏环境制作与它在工作方法上有联系，但不能混为同一项目。

**本页目录**

- [1. 项目目标和个人工作](#case-section-1)
- [2. 工作流程与组件职责](#case-section-2)
- [3. 视觉设计：从二维生成图像到三维光空间](#case-section-3)
- [4. 早期截图分组索引](#case-section-4)
- [5. 项目价值与范围](#case-section-5)
- [6. 未核对的技术细节（诚实披露）](#case-section-6)
- [7. 本次补充：从建筑形体到视听与灯光联动](#case-section-7)

- [8. 毕业作品与早期研究补记](#graduation-retrospective)
- [9. 原图归档](#original-image-archive)

<a id="case-section-1"></a>

## 1. 项目目标和个人工作

目标是通过建筑空间、程序化粒子/线性图像、实时投影视觉与舞台灯光创造可随视觉状态变化的沉浸式光空间。用户说明本人负责了 TouchDesigner 视效、Rhino 空间/带状形态、Unreal Engine 展演场景与灯光控制联动的整合实践。

这一项目重视**影像与实体/虚拟建筑表面之间的关系**：图像不只作为屏幕内容呈现，也作为空间材质、照明氛围和观看路径的一部分。

<a id="case-section-2"></a>

## 2. 工作流程与组件职责

| 环节 | 工具 | 2024 年截图或本人描述所支持的内容 |
| --- | --- | --- |
| 生成视觉 | TouchDesigner | 可见 TOP/CHOP 类节点网络、Noise / Threshold / Math / Point Transform 等节点，以及颗粒状、枝状、线状的动态画面；用户描述以 TD 负责视效。 |
| 几何与空间 | Rhino 7 | 可见带状/曲线型几何草模及多视图；通过 Datasmith 与 UE 场景形成跨软件资产工作流。 |
| 实时布景 / 投影效果 | Unreal Engine | 可见大型空间、结构桁架、悬浮的线框装置、Media Player / 媒体文件资源和投射在建筑表面的暖色视觉。 |
| 虚拟舞台灯光 | Unreal Engine DMX | 可见 DMX Fixture Patch、Universe、WashLED、Pyro / 激光相关灯具条目与灯具蓝图。 |
| 灯光台 / 控制思路 | MagicQ | 用户明确描述了 MagicQ 参与灯光控制；本批截图未展示 MagicQ 软件界面、信号链或控制协议。 |
| 时间编排 | Unreal Sequencer（待进一步核对） | 可见 Sequence / Sequencer 相关编辑器内容；尚不能仅凭截图确认 MagicQ、媒体播放与 Sequencer 是否由同一时钟同步。 |

### 高层系统关系（概念图，不是已验证的信号接线图）

```text
TouchDesigner (procedural visuals)
         │  audiovisual / media content
         ▼
Unreal Engine (media playback / projection / spatial preview)
         ▲
         │
Rhino geometry ──Datasmith──► UE geometry / spatial staging

MagicQ (lighting-control workflow, described by author)
         ⇄  [protocol / direction / synchronization unverified]
Unreal Engine DMX fixtures / lighting preview
```

**重要：**以上只表达职责关系。不主张已经证实 TouchDesigner 直接向 UE 实时发送纹理、MagicQ 双向通信、Art-Net/sACN、实体灯具实测、完整自动同步或任何具体帧同步精度。截图中可以看到 `F0.mp4` 作为 UE Media Source 的相关资源，但不足以将所有演出段落认定为同一种实时连接方式。

<a id="case-section-3"></a>

## 3. 视觉设计：从二维生成图像到三维光空间

### A. 粒子 / 枝状图案（TouchDesigner）

黑底上高密度的金红色线条、细粒子和分叉运动形成具有生长感的图案。节点网络体现了通过噪声、阈值、数学处理、点位置变换来调节视觉生成的尝试。不能从静帧断言最终输出的算法细节与音频反应性。

### B. Rhino 空间形体与 UE 布景

Rhino 中的弯曲带状模型，与 Unreal 的桁架、悬浮多面体/网格球体及光照一起组成空间层次。Datasmith 截图支持存在 Rhino→Unreal 的导入链路，但不证明所有舞台资产都源自 Rhino。

### C. 投影和颜色状态

UE 视图中可以看到蓝白色雾化空间、粉紫色线性结构、红色空间以及暖色火焰状投影。暖色影像出现在大型墙面和部分空间表面；投影的具体实现方式（投影灯材质、媒体纹理、灯具投射或组合）需以原始工程节点和参数复核，避免从效果图倒推出唯一技术实现。

### D. DMX 控制结构

UE 界面中的 Fixture Patch 表列展示多个 Universe、WashLED、Pyro 等灯具配置。它是**虚拟灯光系统搭建与可视化**的直接证据，而不是现场真实灯具实际输出记录；用户描述的 MagicQ 配合需要后续补充控台截图或工程文件。

<a id="case-section-4"></a>

## 4. 早期截图分组索引

早期材料按下列七个图位归组。现已收到完整压缩包，27 张原图及预览见第 9 节；日期依据文件名或可见界面，未命名下载图不额外推定日期。

| 图位 | 画面内容 | 证据范围 |
| --- | --- | --- |
| 01 — 首屏 Hero | 2024-05-02：暖金视觉的大型黑色展演空间、中央人物尺度、地面与幕墙投影 | 空间设计 / 最终视觉方向 |
| 02 — 双状态 | 2024-04：冷紫线框舞台与暖红线框球体 | 颜色 / 视觉阶段 |
| 03 — TouchDesigner 网络 | 2024-04-04、04-14：TD 节点、粒子 / 分叉形态 | 生成视觉流程 |
| 04 — Rhino / Datasmith | 2024-04-11：Rhino 白模与 UE Datasmith 对照 | 建模与跨软件导入 |
| 05 — UE Media | 2024-04-16：Media Player 和粒子视频资源 | 媒体播放 / 影像整合 |
| 06 — DMX / Fixture Patch | 2024-04-25、04-29：UE 中的灯具分配和灯光调试 | DMX 虚拟舞台配置 |
| 07 — 投影呈现 | 2024-04-29：暖色生成视觉在高大厅墙面展示 | 场景表现 / 影像整合 |

原始 PNG 与共享 WebP 预览现已归档；这张表保留原有分组思路，不把七个图位当成七张单独图片。

<a id="case-section-5"></a>

## 5. 项目价值与范围

- **程序化视觉设计：**以生成式节点流程而非逐帧绘画探索动态影像。
- **跨软件技术协调：**在 Rhino、TD、Unreal 之间划分内容制作与空间展示职责。
- **灯光空间叙事：**把舞台桁架、虚拟灯具、投影画面、色温与视觉焦点作为整体设计。
- **可迁移的技术美术经验：**2024 年的空间/视效整合经验，为后来研究游戏环境、电影化照明和程序化资产提供了方法上的基础，而不是相同的生产系统。

<a id="case-section-6"></a>

## 6. 未核对的技术细节（诚实披露）

- MagicQ 与 Unreal DMX 的实际传输协议、控制方向、硬件或虚拟灯具范围。
- TouchDesigner 是实时联机输出，还是向 UE 提供预渲染媒体；是否存在音频驱动。
- Sequencer、MagicQ、媒体资源之间的触发与同步方式。
- 当时是否进行了现场投影映射、实体放映或仅完成了 UE 虚拟预演。
- 场景最终演示视频、帧率、延迟、真实设备和个人工作分工的精确验收范围。

这些内容留给原工程与后续补充材料验证。本文是基于作者口述与 2024 年截图的**可追溯技术案例复盘**，不把推测当成已交付功能。

<a id="author-retrospective-update"></a>

<a id="case-section-7"></a>

## 7. 本次补充：从建筑形体到视听与灯光联动

这项早期实验没有使用 Houdini。按我本次回顾，核心是 **Unreal Engine、TouchDesigner 与 MagicQ 的联动，再结合 Rhino 制作的空间形体**。当时我希望在 Rhino 探索参数化生成，但经验尚浅，属于方法探索，不将它描述为已经成熟的参数化工具。

我提到的“泰森多边形”指 Voronoi（泰森／沃罗诺伊）形式：先在 Rhino 制作相关形体，再导入 UE 组织空间。该形式与弯曲带状草模都属于本项目的形体探索；早先六张图没有 Rhino 生成网络；新提供的 162832 已明确展示 Grasshopper 节点，更新见第 8 节，具体源定义及完整运行仍未恢复。

TouchDesigner 负责粒子／线性视觉的制作。我将这些视觉内容带入 UE，并据本人的描述，以投影灯的方式投放到空间表面。截图能看到暖色图案覆盖墙面、立柱和地面，也能看到 UE Media Player 播放相似内容。这支持“媒体整合与空间投影效果”的记录，但不足以确认投影灯材质接线，或判定所有段落都采用实时传输。视觉内容、灯具控制与场景建模应分开描述，不自动推导为三个软件全程实时同步。

MagicQ 在我的流程中参与灯具编号与控制组织。这里需区分 **灯具编号／Fixture ID** 与 **DMX 地址／Universe／通道范围**：它们相关，但不是同一个字段；MagicQ 也不只是编号工具。本次 UE 截图可直接辨认 DMX Library、Fixture Patch、Local Universe、Starting Channel、washlight 条目以及场景中的 BP_WashLED Actor。具体收发方向、协议、控台设置和同步方式没有被我完整记录，继续保留为待复核内容。

### 本次六张图的对应关系

| 聊天图片顺序 | 可见内容 | 本次记录方式 |
| --- | --- | --- |
| 1 | 金橙色粒子／线性视觉与 TouchDesigner 节点网络 | 生成视觉过程；静帧不能证明运动节奏或音频响应 |
| 2 | TouchDesigner Point Transform、Noise、Threshold、Math 等节点与白色点状形体 | 节点制作与参数探索；界面显示 TouchDesigner 2023.11600，系统日期可见 2024-04-04 |
| 3 | 红色空间、桁架、多边形结构与悬浮线框球体 | 形体、结构与光色组合，不凭画面指定每个物件的软件来源 |
| 4 | 大型墙面上的暖色生成视觉、柱体与地面反射 | 视觉内容和建筑空间表面的关系 |
| 5 | UE 场景与 Media Player 中的金色视觉内容 | 媒体资源与空间效果的整合；不直接认定为 TD 实时串流 |
| 6 | UE DMX Fixture Patch、灯具条目与 BP_WashLED | 虚拟灯光配置与地址组织；不是实体灯具实测记录 |

此前六张聊天图现已入库，按本段表格 1–6 顺序对应 AV05、AV06、AV01、AV02、AV03、AV04。之前目录的七个图位仍作为分组，不与六张图一一等同。

这一案例归入我的**灯光与视听系统联动**研究，与后来的游戏环境、Houdini 程序化资产记录分别保留。它体现的是早期把建筑形体、生成视觉、投影和灯具控制组合起来的实验思路。


<a id="graduation-retrospective"></a>

## 8. 毕业作品补记：早期程序化、空间实验与保存边界

这是我的大学毕业作品，作为可选阅读的历史补充案例保留。按我本次回顾，当时没有 AI 辅助，主要靠自己逐步学习建模、节点视觉、初步蓝图、灯光和材料，再把它们组合起来；不是后来 Houdini 教室项目的早期版本。

新找回的 **2024-05-02 162832** 展示 Grasshopper 的参数、连线及几何操作网络。这补充了真实的早期程序化证据：当时并非只有参数化的想法，已经在 Rhino／Grasshopper 中搭建和探索。可辨认坐标、半径、数量、曲线／拉伸和 Pipe 等构件，但缺少源定义文件，不能把截图解释成完整可运行或可复用工具。现在我觉得 Houdini 的组织方式更适合自己，这是后来的个人工作流偏好，不改写早期已经做过的探索。

**2024-05-05 094250** 是空间白模和多边形结构的造型记录，不是 Rhino 操作界面。**2024-05-03 161409** 则记录金色光照、桁架／线框和反射表面的空间组合。其他图还包含冷暖切换、碎片／马赛克式视觉、射灯与线性光束，以及我称为“全息投影”的视觉实验。这里记录的是虚拟空间的视觉尝试，不把“全息”直接当作已完成的实体全息设备。

142006 中可见 BP_MovingMirror 的 Event Graph 与 DMX Component 更新节点，表明当时已有初步蓝图与灯具逻辑探索；后续还留下 fog 材质图和另一张半透明／发光材质图。它们不等于现在的 Dream System，也不足以从截图恢复完整蓝图行为。

当时的电脑性能限制了我的输出选择，所以主要通过录屏保留效果，而不是完成预期的高质量离线渲染。按我目前的情况，原工程已经找不到；现有截图用于回顾，不能据此承诺恢复运行、重渲染或性能测试。更强的当前硬件也不能替代丢失的工程与依赖。

<a id="original-image-archive"></a>

## 9. 原图归档与阅读分组

本批 27 张原图全部保留，共用轻量预览；点击图片查看原始 PNG。先按内容分组，后续仍可筛选。此前六张聊天图现已与实际文件对应，文件名变化不会丢失这层对应关系。

### A. Rhino／Grasshopper、白模与初步蓝图

[![AV09 | 2024-05-02 162832 — Grasshopper 参数化生成节点网络](../../project/2026-12-14-graduation-audiovisual/images/09-preview.webp)](../../project/2026-12-14-graduation-audiovisual/images/09-original.png)

**AV09 | 2024-05-02 162832 — Grasshopper 参数化生成节点网络**

<details>
<summary>更多过程图 · 3</summary>

[![AV19 | 2024-05-05 094250 — 094250：空间白模与多边形结构](../../project/2026-12-14-graduation-audiovisual/images/19-preview.webp)](../../project/2026-12-14-graduation-audiovisual/images/19-original.png)

**AV19 | 2024-05-05 094250 — 094250：空间白模与多边形结构**

[![AV07 | 2024-05-02 140851 — 空间表面的彩色区块检查视图](../../project/2026-12-14-graduation-audiovisual/images/07-preview.webp)](../../project/2026-12-14-graduation-audiovisual/images/07-original.png)

**AV07 | 2024-05-02 140851 — 空间表面的彩色区块检查视图**

[![AV08 | 2024-05-02 142006 — BP_MovingMirror 蓝图与 DMX Component](../../project/2026-12-14-graduation-audiovisual/images/08-preview.webp)](../../project/2026-12-14-graduation-audiovisual/images/08-original.png)

**AV08 | 2024-05-02 142006 — BP_MovingMirror 蓝图与 DMX Component**

</details>

### B. TouchDesigner 视觉生成

[![AV05 | 下载 (5) — TouchDesigner 金橙色视觉与网络](../../project/2026-12-14-graduation-audiovisual/images/05-preview.webp)](../../project/2026-12-14-graduation-audiovisual/images/05-original.png)

**AV05 | 下载 (5) — TouchDesigner 金橙色视觉与网络**

<details>
<summary>更多过程图 · 2</summary>

[![AV06 | 下载 — TouchDesigner 点状形体与节点](../../project/2026-12-14-graduation-audiovisual/images/06-preview.webp)](../../project/2026-12-14-graduation-audiovisual/images/06-original.png)

**AV06 | 下载 — TouchDesigner 点状形体与节点**

[![AV10 | 2024-05-02 163049 — TouchDesigner 粒子视觉网络](../../project/2026-12-14-graduation-audiovisual/images/10-preview.webp)](../../project/2026-12-14-graduation-audiovisual/images/10-original.png)

**AV10 | 2024-05-02 163049 — TouchDesigner 粒子视觉网络**

</details>

### C. 媒体投放与空间光色

[![AV02 | 下载 (2) — 暖色生成视觉与建筑表面](../../project/2026-12-14-graduation-audiovisual/images/02-preview.webp)](../../project/2026-12-14-graduation-audiovisual/images/02-original.png)

**AV02 | 下载 (2) — 暖色生成视觉与建筑表面**

<details>
<summary>更多过程图 · 6</summary>

[![AV03 | 下载 (3) — UE Media Player 与空间媒体整合](../../project/2026-12-14-graduation-audiovisual/images/03-preview.webp)](../../project/2026-12-14-graduation-audiovisual/images/03-original.png)

**AV03 | 下载 (3) — UE Media Player 与空间媒体整合**

[![AV11 | 2024-05-03 114918 — 冷暖影像覆盖与人物尺度](../../project/2026-12-14-graduation-audiovisual/images/11-preview.webp)](../../project/2026-12-14-graduation-audiovisual/images/11-original.png)

**AV11 | 2024-05-03 114918 — 冷暖影像覆盖与人物尺度**

[![AV12 | 2024-05-03 142213 — 暖金灯光、坡道与人物剪影](../../project/2026-12-14-graduation-audiovisual/images/12-preview.webp)](../../project/2026-12-14-graduation-audiovisual/images/12-original.png)

**AV12 | 2024-05-03 142213 — 暖金灯光、坡道与人物剪影**

[![AV13 | 2024-05-03 153948 — 红暖空间与地面影像](../../project/2026-12-14-graduation-audiovisual/images/13-preview.webp)](../../project/2026-12-14-graduation-audiovisual/images/13-original.png)

**AV13 | 2024-05-03 153948 — 红暖空间与地面影像**

[![AV14 | 2024-05-03 161409 — 161409：金色空间与线框结构](../../project/2026-12-14-graduation-audiovisual/images/14-preview.webp)](../../project/2026-12-14-graduation-audiovisual/images/14-original.png)

**AV14 | 2024-05-03 161409 — 161409：金色空间与线框结构**

[![AV15 | 2024-05-03 182842 — 蓝紫碎片／马赛克式空间视觉](../../project/2026-12-14-graduation-audiovisual/images/15-preview.webp)](../../project/2026-12-14-graduation-audiovisual/images/15-original.png)

**AV15 | 2024-05-03 182842 — 蓝紫碎片／马赛克式空间视觉**

</details>

### D. 灯具、光束与编号

[![AV01 | 下载 (1) — 红色空间与悬浮线框球体](../../project/2026-12-14-graduation-audiovisual/images/01-preview.webp)](../../project/2026-12-14-graduation-audiovisual/images/01-original.png)

**AV01 | 下载 (1) — 红色空间与悬浮线框球体**

<details>
<summary>更多过程图 · 6</summary>

[![AV04 | 下载 (4) — UE DMX Fixture Patch 与 WashLED](../../project/2026-12-14-graduation-audiovisual/images/04-preview.webp)](../../project/2026-12-14-graduation-audiovisual/images/04-original.png)

**AV04 | 下载 (4) — UE DMX Fixture Patch 与 WashLED**

[![AV16 | 2024-05-04 014026 — 空间中的交叉线性光束](../../project/2026-12-14-graduation-audiovisual/images/16-preview.webp)](../../project/2026-12-14-graduation-audiovisual/images/16-original.png)

**AV16 | 2024-05-04 014026 — 空间中的交叉线性光束**

[![AV17 | 2024-05-04 095534 — 放射状线束与空间背景](../../project/2026-12-14-graduation-audiovisual/images/17-preview.webp)](../../project/2026-12-14-graduation-audiovisual/images/17-original.png)

**AV17 | 2024-05-04 095534 — 放射状线束与空间背景**

[![AV18 | 2024-05-04 160703 — 线束交汇与反射表面](../../project/2026-12-14-graduation-audiovisual/images/18-preview.webp)](../../project/2026-12-14-graduation-audiovisual/images/18-original.png)

**AV18 | 2024-05-04 160703 — 线束交汇与反射表面**

[![AV20 | 2024-05-10 213158 — 绿色与暖白灯条实验](../../project/2026-12-14-graduation-audiovisual/images/20-preview.webp)](../../project/2026-12-14-graduation-audiovisual/images/20-original.png)

**AV20 | 2024-05-10 213158 — 绿色与暖白灯条实验**

[![AV26 | 2024-05-13 020232 — 青色射灯与可见光束](../../project/2026-12-14-graduation-audiovisual/images/26-preview.webp)](../../project/2026-12-14-graduation-audiovisual/images/26-original.png)

**AV26 | 2024-05-13 020232 — 青色射灯与可见光束**

</details>

### E. UE 材质试验

[![AV22 | 2024-05-11 113918 — fog 材质图与半透明设置](../../project/2026-12-14-graduation-audiovisual/images/22-preview.webp)](../../project/2026-12-14-graduation-audiovisual/images/22-original.png)

**AV22 | 2024-05-11 113918 — fog 材质图与半透明设置**

<details>
<summary>更多过程图 · 1</summary>

[![AV24 | 2024-05-11 200004 — UE 半透明／发光材质实验](../../project/2026-12-14-graduation-audiovisual/images/24-preview.webp)](../../project/2026-12-14-graduation-audiovisual/images/24-original.png)

**AV24 | 2024-05-11 200004 — UE 半透明／发光材质实验**

</details>

### F. 录屏与其他视觉状态

[![AV21 | 2024-05-11 095442 — 录屏／视频界面的彩色灯光状态](../../project/2026-12-14-graduation-audiovisual/images/21-preview.webp)](../../project/2026-12-14-graduation-audiovisual/images/21-original.png)

**AV21 | 2024-05-11 095442 — 录屏／视频界面的彩色灯光状态**

<details>
<summary>更多过程图 · 3</summary>

[![AV23 | 2024-05-11 140411 — 金色空间纵深与人物尺度](../../project/2026-12-14-graduation-audiovisual/images/23-preview.webp)](../../project/2026-12-14-graduation-audiovisual/images/23-original.png)

**AV23 | 2024-05-11 140411 — 金色空间纵深与人物尺度**

[![AV25 | 2024-05-12 233533 — 蓝紫立体碎片的视觉探索](../../project/2026-12-14-graduation-audiovisual/images/25-preview.webp)](../../project/2026-12-14-graduation-audiovisual/images/25-original.png)

**AV25 | 2024-05-12 233533 — 蓝紫立体碎片的视觉探索**

[![AV27 | 2024-05-13 101527 — 粉红投影、立柱与地面反射](../../project/2026-12-14-graduation-audiovisual/images/27-preview.webp)](../../project/2026-12-14-graduation-audiovisual/images/27-original.png)

**AV27 | 2024-05-13 101527 — 粉红投影、立柱与地面反射**

</details>

[原图来源与校验清单](../../project/2026-12-14-graduation-audiovisual/manifest.json)
