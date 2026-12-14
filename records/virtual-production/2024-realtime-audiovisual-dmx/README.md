<!-- language-switch:start -->
<p align="right">
  <a href="../../../i18n/en/records/virtual-production/2024-realtime-audiovisual-dmx/README.md"><kbd>English</kbd></a> ·
  <a href="../../../i18n/de/records/virtual-production/2024-realtime-audiovisual-dmx/README.md"><kbd>Deutsch</kbd></a> ·
  <a href="README.md"><kbd>中文 ✓</kbd></a>
</p>
<!-- language-switch:end -->

# 2024｜实时视听与灯光联动：TouchDesigner × Rhino × UE × MagicQ

[能力总览](../../../CAPABILITIES.md)


**时期：2024 年 4–5 月（依据原始截图日期）**  
**类型：独立历史作品案例 / 虚拟展演、空间视觉与舞台灯光**  
**工具：TouchDesigner · Rhino 7 · Unreal Engine · Datasmith · UE DMX · MagicQ（用户说明）**

> 这是 **2024 年的独立虚拟展演实践**，不是 2026 年《Ein Leben Mehr》项目，也不应被归类为 AI 生成作品。后期的程序化游戏环境制作与它在工作方法上有联系，但不能混为同一项目。

**本页目录**

- [1. 项目目标和个人工作](#case-section-1)
- [2. 工作流程与组件职责](#case-section-2)
- [3. 视觉设计：从二维生成图像到三维光空间](#case-section-3)
- [4. 截图证据目录（原图尚待入库）](#case-section-4)
- [5. 项目价值与范围](#case-section-5)
- [6. 未核对的技术细节（诚实披露）](#case-section-6)
- [7. 本次补充：从建筑形体到视听与灯光联动](#case-section-7)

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

## 4. 截图证据目录（原图尚待入库）

以下是作者本次提供的、日期为 2024 年 4–5 月的原始截图；**本次 GitHub 提交只有文字和配图位置，没有将聊天附件上传为 GitHub 图片**。

| 图位 | 画面内容 | 证据范围 |
| --- | --- | --- |
| 01 — 首屏 Hero | 2024-05-02：暖金视觉的大型黑色展演空间、中央人物尺度、地面与幕墙投影 | 空间设计 / 最终视觉方向 |
| 02 — 双状态 | 2024-04：冷紫线框舞台与暖红线框球体 | 颜色 / 视觉阶段 |
| 03 — TouchDesigner 网络 | 2024-04-04、04-14：TD 节点、粒子 / 分叉形态 | 生成视觉流程 |
| 04 — Rhino / Datasmith | 2024-04-11：Rhino 白模与 UE Datasmith 对照 | 建模与跨软件导入 |
| 05 — UE Media | 2024-04-16：Media Player 和粒子视频资源 | 媒体播放 / 影像整合 |
| 06 — DMX / Fixture Patch | 2024-04-25、04-29：UE 中的灯具分配和灯光调试 | DMX 虚拟舞台配置 |
| 07 — 投影呈现 | 2024-04-29：暖色生成视觉在高大厅墙面展示 | 场景表现 / 影像整合 |

建议补图时将原图存为同级 `images/` 下、用上述编号命名，再添加 Markdown 图片引用。此处暂不添加无法访问的图片链接，也不使用 AI 图像替代原始工程证据。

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

我提到的“泰森多边形”指 Voronoi（泰森／沃罗诺伊）形式：先在 Rhino 制作相关形体，再导入 UE 组织空间。该形式与弯曲带状草模都属于本项目的形体探索；当前六张补充图没有展示 Rhino 的生成节点或参数，不能推定使用了 Grasshopper、某一种生成算法或全自动的几何管线。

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

本次文字按聊天中可见的六张图核对；之前目录中的七个图位是早先材料的分组，不与这里一一等同。原图仍需以可读取的图片文件入库，不能把聊天显示图、旧目录占位或生成示意图冒充已上传的原始文件。

这一案例归入我的**灯光与视听系统联动**研究，与后来的游戏环境、Houdini 程序化资产记录分别保留。它体现的是早期把建筑形体、生成视觉、投影和灯具控制组合起来的实验思路。
