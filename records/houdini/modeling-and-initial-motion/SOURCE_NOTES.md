<!-- language-switch:start -->
<p align="right">
  <a href="../../../i18n/en/records/houdini/modeling-and-initial-motion/README.md"><kbd>English</kbd></a> ·
  <a href="../../../i18n/de/records/houdini/modeling-and-initial-motion/README.md"><kbd>Deutsch</kbd></a> ·
  <a href="README.md"><kbd>中文 ✓</kbd></a>
</p>
<!-- language-switch:end -->

# 模型制作与初步运动

<!-- layout:v1:start -->
[过程总览](../../project/classroom-process-guide/README.md) · [UV 与材质排错 →](../uv-and-material-workflow/README.md)
<!-- layout:v1:end -->


记录更新：2026-12-14。来源为本次口述、此前制作记录及 Word 中提取的过程图。实际制作跨越多个阶段，本页按主题梳理，不把整理日期当成制作日期。

这项研究从程序化桌椅和墙体草模出发，逐步连接参数封装、Houdini Engine、随机运动、房间变形和缓存导入。重点是理解**模型结构、零件身份、UV 和运动如何共同影响后续修改**。

我负责制作目标、早期手工节点实验、参数与视觉判断，以及在 Houdini 和 UE 中检查结果；之后由 Codex 协助编写 Python／Attribute Wrangle 和节点连接代码。我也通过反复反馈修正方案。代码辅助不替代这些制作决策，也不代表所有尝试都已验证。

[返回 Houdini 主题入口](../../../Houdini.md) · [全部 29 张原图](../../project/2026-12-14-word-process-images/README.md)


<!-- layout:v1:start -->
<a id="layout-section-1"></a>
<!-- layout:v1:end -->

## 本章导航

- [HDA 命名、参数和 Session](#asset-packaging)
- [桌椅高度与稳定身份](#desk-height)
- [曲面、面朝向与 Boolean 开洞](#curves)
- [预览方式与随机运动](#preview)
- [Geometry Cache、时间与文件更新](#animation)
- [细分、UV 和数据量](#uv)
- [书本与纸张扩展](#props)
- [早期特效实验与停止原因](#early-effects-experiment)
- [下次制作顺序与当前边界](#next-time)

<a id="asset-packaging"></a>


<!-- layout:v1:start -->
<a id="layout-section-2"></a>
<!-- layout:v1:end -->

## 1. HDA 封装：先固定命名和参数接口

创建资产时，Internal Name／命名空间设置曾带入与本机环境相关的名称。在我当时使用的配置中，需要取消默认勾选的命名空间选项；口述中称其为 **“Add Branch to Namespace”**，准确名称应以该版本界面为准。这是该次配置经验，不是所有 HDA 都必须禁用命名空间的通用规则。

为了让资产在 UE 中可调，我把所需参数提升到资产面板，并为数值设置 Range。后续应区分面板滑条范围和强制限制：如果参数关系要求门宽不超过墙宽，应加入对应约束，而不只调整显示范围。该约束是后续设计建议，不声称旧资产已有实现。

![IMG001 | HDA 创建对话框与资产节点](../../../records/project/2026-12-14-word-process-images/images/img001-3fa0a2d7d7e8.png)

**IMG001｜HDA 创建对话框与资产节点**


<!-- layout:v1:start -->
<details>
<summary>更多过程图 · 1 张 · 点击展开</summary>
<!-- layout:v1:end -->

![IMG008 | Houdini 门体控制参数的界面编辑](../../../records/project/2026-12-14-word-process-images/images/img008-afd872934cfb.png)

**IMG008｜Houdini 门体控制参数的界面编辑**

<!-- layout:v1:start -->
</details>
<!-- layout:v1:end -->


<a id="session"></a>


<!-- layout:v1:start -->
<a id="layout-section-3"></a>
<!-- layout:v1:end -->

## 2. Houdini Engine 与 Session：先核对版本，再处理连接

当时的工作流使用 UE 中的 **Houdini Engine**。我没有为这条流程启用 Houdini FX LiveLink 等其他插件；这不代表其他项目不能使用它们。

Session 连接依赖兼容的 Houdini、UE 和插件组合。遇到连接失败时，我曾通过重新创建／重启 Session 恢复连接；换版本后也需要重新核对配置。口述提到绿色与橙色按钮，但没有提供足以锁定按钮功能的近景，因此不按颜色写死操作步骤。后续排查应记录具体版本、连接状态及日志，再使用对应版本的 Session 操作。

![IMG007 | UE 插件列表中的 Houdini 相关插件](../../../records/project/2026-12-14-word-process-images/images/img007-94f58b8570a1.png)

**IMG007｜UE 插件列表中的 Houdini 相关插件**


<!-- layout:v1:start -->
<details>
<summary>更多过程图 · 1 张 · 点击展开</summary>
<!-- layout:v1:end -->

[![IMG021 | UE Message Log：诊断过程界面](../../../assets/previews/site/d4fbeb8ba3670f74.webp)](https://github.com/Linn-Qi/ue-devlog/blob/main/records/project/2026-12-14-word-process-images/images/img021-0c3d95b593e4.png?raw=true)

**IMG021｜UE Message Log：诊断过程界面**

<!-- layout:v1:start -->
</details>
<!-- layout:v1:end -->


<a id="desk-height"></a>


<!-- layout:v1:start -->
<a id="layout-section-4"></a>
<!-- layout:v1:end -->

## 3. 第一版程序化桌椅：高度控制与上下部件分离

第一版的一个核心功能是随机高度：用分布点驱动每套桌椅，把桌子上部与下部分开，使上部可以相对下部调整高度。Houdini 中可以预览结果。这是对该阶段结构的回顾，不说明每一张图都展示了相同的高度设置。

口述提到当时开发了两个系统；本次明确展开的是**高度随机控制**和后续的**随机飞散／解构运动**，暂按这两类整理。

[![IMG019 | Houdini 桌椅分布与生成网络](../../../assets/previews/site/885eea21e7c5826a.webp)](https://github.com/Linn-Qi/ue-devlog/blob/main/records/project/2026-12-14-word-process-images/images/img019-bac0e5877f92.png?raw=true)

**IMG019｜Houdini 桌椅分布与生成网络**


<!-- layout:v1:start -->
<details>
<summary>更多过程图 · 1 张 · 点击展开</summary>
<!-- layout:v1:end -->

[![IMG022 | 桌椅散布结果与参数／节点界面](../../../assets/previews/site/b3f7b1cf7981a403.webp)](https://github.com/Linn-Qi/ue-devlog/blob/main/records/project/2026-12-14-word-process-images/images/img022-a13485d2e858.png?raw=true)

**IMG022｜桌椅散布结果与参数／节点界面**

<!-- layout:v1:start -->
</details>
<!-- layout:v1:end -->


### 零件身份必须早于手动编辑建立

控制分布的模板点，与桌椅网格中成千上万的几何点，不是同一层级。后续调整点序、模型结构或合并木头与铁件时，原有点号／编码容易失去原来的含义。局部 Edit 看似可用，但上游再变化，选择可能失效或作用到别处。

我曾分别为木头、铁件编码；合并后出现选择或对应关系混乱，并观察到模型破碎。具体根因没有在本轮复现，不能仅凭现象断定是哪种属性冲突。

今后的结构设计应把**实例身份、零件身份、材质分类**分开，并在合并前验证身份不会碰撞。尽量通过稳定标识、命名分组和上游参数选择对象；不要把临时点号当成长期身份。之前“少加 Transform”的经验也应理解为减少职责重叠的累积变换，而不是禁止正常的 Transform 节点。


<!-- layout:v1:start -->
<details>
<summary>更多过程图 · 1 张 · 点击展开</summary>
<!-- layout:v1:end -->

[![IMG005 | Houdini 中的桌椅阵列与属性表](../../../assets/previews/site/02220f54fe6225ab.webp)](https://github.com/Linn-Qi/ue-devlog/blob/main/records/project/2026-12-14-word-process-images/images/img005-63b63d50dc67.png?raw=true)

**IMG005｜Houdini 中的桌椅阵列与属性表**

<!-- layout:v1:start -->
</details>
<!-- layout:v1:end -->


<a id="curves"></a>


<!-- layout:v1:start -->
<a id="layout-section-5"></a>
<!-- layout:v1:end -->

## 4. 曲面与朝向：问题不等于 UE 不支持曲面

椅子的一些面进入 UE 后显示不对，起初我怀疑程序或曲面兼容性，后来发现相关面朝向反了。**Houdini 制作的曲面可以进入 UE；该次问题需要回到源几何检查。**

我对当时曲面建模体验的评价是：从方形网格不断细分，容易让密度与结构失去控制；从 Curve 出发，在我当时的操作方式下不便精确控制长度；Bevel 的倒角效果也没有达到我期待的工业造型感。相比 Blender／Rhino，我当时觉得这种直接编辑不够方便，但 Houdini 的优势是参数可以持续调整。这是个人制作反馈，不是对这些工具能力的普遍结论。最终做出了可接受的曲面，仍有改进空间。

**Reverse 改变面绕序，Pack 打包几何，两者职责不同。** 需要在可访问内部多边形的阶段翻面，并检查法线与变换；Pack 不会自动修复法线或消除三角面。

[![IMG006 | UE 中椅子与桌腿的低视角检查](../../../assets/previews/site/384d8e56b4637e19.webp)](https://github.com/Linn-Qi/ue-devlog/blob/main/records/project/2026-12-14-word-process-images/images/img006-925643f653b3.png?raw=true)

**IMG006｜UE 中椅子与桌腿的低视角检查**

<a id="boolean"></a>


<!-- layout:v1:start -->
<a id="layout-section-6"></a>
<!-- layout:v1:end -->

## 5. 墙体草模：Boolean 开洞必须考虑后续门窗

我的流程是先做草模，再确定灯光和开口位置。最初手工连接 Boolean 节点；后来让 Codex 根据实验结构编写代码、自动连接节点。红蓝墙段是这段实验的可视化区分。

开洞之后出现新的设计问题：门窗要手动摆放，还是由开口位置驱动？下次我仍会使用开洞草模，但会提前定义开口的数据与附属物接口，让门、窗框或占位块复用同一位置和尺寸，避免开洞与放置各做一套。

![IMG010 | 分段墙体的颜色区分预览](../../../records/project/2026-12-14-word-process-images/images/img010-f4d12a073dde.png)

**IMG010｜分段墙体的颜色区分预览**


<!-- layout:v1:start -->
<details>
<summary>更多过程图 · 2 张 · 点击展开</summary>
<!-- layout:v1:end -->

![IMG012 | 门体与两侧墙段的拆分预览](../../../records/project/2026-12-14-word-process-images/images/img012-b8dfb64bd1e0.png)

**IMG012｜门体与两侧墙段的拆分预览**
[![IMG015 | 窗洞墙体与参数编辑界面](../../../assets/previews/site/8ed64082be66ea62.webp)](https://github.com/Linn-Qi/ue-devlog/blob/main/records/project/2026-12-14-word-process-images/images/img015-555e6f960da4.png?raw=true)

**IMG015｜窗洞墙体与参数编辑界面**

<!-- layout:v1:start -->
</details>
<!-- layout:v1:end -->


口述确认深蓝墙体与白色占位构件进入 UE 后在模型层面显示可用；占位块用于门窗位置实验，单张图片不能确定每个构件的最终用途。**当时尚未验证 Pack 之后的 UV 是否正确。**

另一个现象是墙面出现多条分割线／三角化显示。我当时在加入 Reverse 与 Pack 后，看到粉色房间示例的表面显示改善。由于几步处理一起发生，不能据此证明 Pack 删除了三角面，也不能把“看不到分割线”当成拓扑已变成四边面的证据。几何面、法线、导入三角化和视口显示需要分别检查。


<!-- layout:v1:start -->
<details>
<summary>更多过程图 · 2 张 · 点击展开</summary>
<!-- layout:v1:end -->

[![IMG014 | UE 中的墙体与桌椅场景预览](../../../assets/previews/site/ed650c6d19abb12e.webp)](https://github.com/Linn-Qi/ue-devlog/blob/main/records/project/2026-12-14-word-process-images/images/img014-acc6c828b42b.png?raw=true)

**IMG014｜UE 中的墙体与桌椅场景预览**
![IMG017 | UE 中的房间资产与参数面板](../../../records/project/2026-12-14-word-process-images/images/img017-a851ea47f401.png)

**IMG017｜UE 中的房间资产与参数面板**

<!-- layout:v1:start -->
</details>
<!-- layout:v1:end -->


<a id="preview"></a>


<!-- layout:v1:start -->
<a id="layout-section-7"></a>
<!-- layout:v1:end -->

## 6. 预览决策：优先在 Houdini 完成运动调节

我尝试过或考虑过 Houdini 与 UE 的实时联动预览，但同时计算的负担很高，曾出现严重卡顿。对当前以环境动画为主的工作，我选择**主要在 Houdini 调整、检查动画，再导出到 UE 验证**，不把持续双端同步当作必需流程。对于 Painter 等软件的跨软件联动，我也倾向按需要更新，而不是始终实时同步。

为了比较画面，两端需要尽量匹配机位、朝向、焦距、画幅和尺度；这有助于运动构图判断，但不能替代引擎中的材质、灯光和性能检查。本轮没有测量带宽、CPU、GPU 或内存占用，因此不将卡顿归因于某一个已证实的“隐形 bug”。

[![IMG004 | UE 场景与 Houdini 桌椅窗口对照](../../../assets/previews/site/5166a20b657281de.webp)](https://github.com/Linn-Qi/ue-devlog/blob/main/records/project/2026-12-14-word-process-images/images/img004-804682c2252b.png?raw=true)

**IMG004｜UE 场景与 Houdini 桌椅窗口对照**

<a id="animation"></a>


<!-- layout:v1:start -->
<a id="layout-section-8"></a>
<!-- layout:v1:end -->

## 7. 随机飞散与初步运动：明确时间来源与控制职责

在后续随机飞散实验中，我让 Codex 编写 Attribute Wrangle／运动计算代码，再由我调整、检查视觉效果。口述把它描述为按物理规律计算的模拟；没有求解器记录，不能直接等同于经过验证的刚体物理系统。

我还尝试给运动增加可调控制，例如让桌子飞高一些、椅子飞远一些。手调与自动计算混合后，曾观察到时间／帧率不一致。这不证明两者必然互斥；以后应先明确场景 FPS、时间步长、运动驱动、缓存采样和播放速率，避免同一运动被重复驱动。

我的制作优先级是**让大规模环境运动尽量程序化，关键对象保留少量明确控制**。评审通过后固定参数、保存版本并缓存，减少在下游逐点 Edit 后反复返工；这不是说程序化运动永远不能再调，也不是所有对象都必须完全自动。

[![IMG024 | Houdini 中的桌椅与房间变形预览](../../../assets/previews/site/7f33685e516607c8.webp)](https://github.com/Linn-Qi/ue-devlog/blob/main/records/project/2026-12-14-word-process-images/images/img024-daf247766cf7.png?raw=true)

**IMG024｜Houdini 中的桌椅与房间变形预览**


<!-- layout:v1:start -->
<details>
<summary>更多过程图 · 2 张 · 点击展开</summary>
<!-- layout:v1:end -->

[![IMG023 | 暖色灯光下的解构教室预览](../../../assets/previews/site/ea9557d0fc2ad025.webp)](https://github.com/Linn-Qi/ue-devlog/blob/main/records/project/2026-12-14-word-process-images/images/img023-08437cd11245.png?raw=true)

**IMG023｜暖色灯光下的解构教室预览**
[![IMG027 | 暖光下的悬浮构件与教室画面](../../../assets/previews/site/b895e7a1d2505c13.webp)](https://github.com/Linn-Qi/ue-devlog/blob/main/records/project/2026-12-14-word-process-images/images/img027-3bda865cbdc7.png?raw=true)

**IMG027｜暖光下的悬浮构件与教室画面**

<!-- layout:v1:start -->
</details>
<!-- layout:v1:end -->


### 缓存导入成功，不等于游戏逻辑已经接通

当时我按 Geometry Cache 路径导入，并核对固定的采样／播放帧率，通过 **Sequencer** 控制几何动画。导入选项依文件格式和版本变化，不能把某个勾选项写成所有格式的通用要求。

就本次回顾的这条缓存流程而言，**尚未接入完整的 Gameplay 蓝图、碰撞和物理交互逻辑**。几何能播放不代表这些系统已经完成；已有 UI 或梦境管理器，也不能自动证明这条缓存已与它们相连。

### 文件更新：稳定命名，同时核对更新入口

沿用基础名 `space4`，是为了让更新继续对应原资产。我倾向在 UE 中保持命名稳定；若换文件夹，应明确更新资产源路径或重新指定导入源，不能只靠同名保证替换。

在 Substance Painter 中，可以通过项目的网格更新入口重新选择文件；仍要检查材质集、UV 与已有绘制结果。UE 文件重新导入、Geometry Cache 更新、Houdini Engine Recook／Bake 是不同操作，更新前应确认实际使用哪条路径。详见[此前桌椅经验](../2026-12-12-deskchair-production-lessons/README.md)。

<a id="uv"></a>


<!-- layout:v1:start -->
<a id="layout-section-9"></a>
<!-- layout:v1:end -->

## 8. 墙体弯曲、Subdivision 与 UV：先设计变形所需结构

为让墙体弯起来，我尝试了曲线／变形控制。原几何分段不足时，变形会显得断裂或不连续，因此加入细分。但整体细分也会把不需要变形的部件一起加密，增加求值、缓存和导出成本。

我报告过椅子动画约 **2 GB**、房间动画约 **4 GB**。这是不同历史输出的体量印象，本轮未重新测量，也不能相加当作当前发行包大小。大幅减面又曾损失轮廓和构件，出现椅子破碎的观感；文件大小与视觉质量之间尚无满意的完整优化结果。

[![IMG025 | Houdini 房间结构弯曲预览](../../../assets/previews/site/eec3d62f126c2a22.webp)](https://github.com/Linn-Qi/ue-devlog/blob/main/records/project/2026-12-14-word-process-images/images/img025-e470871bcb81.png?raw=true)

**IMG025｜Houdini 房间结构弯曲预览**

早期链路还存在动画过程中重复展开 UV 的情况，造成大量运算，也让参考关系难以维护。**后来的记录已经采用静止参考 UV 与动画几何对应的改进方法**，见 [UV 接回动画的历史记录](../../../Houdini.md#room-uv-animation-20261125)；不能把早期重复展开描述成现在仍未改变的唯一方法，也不能因此宣称后来所有改拓扑版本都已修复。

我的核心教训是：**不要在没有拓扑、UV 和数据预算的情况下，对完成的整套资产随意追加 Subdivide。** 对这次视觉实验，我接受先达到画面目标；下次不希望继续依赖整房高密度网格缓存。预先规划变形段、仅对需要的区域分段、保留低密度参考，以及研究实例变换、骨骼或顶点动画等表达方式，是后续可比较的方向，尚未在本项目替换实施。

某方案可以用于短期视觉测试，不等于已适合实时游戏或 VR。VR 仍需要实际设备、帧时间和交互验证。

<a id="props"></a>


<!-- layout:v1:start -->
<a id="layout-section-10"></a>
<!-- layout:v1:end -->

## 9. 后续扩展：灯光、书本、纸张与运动关系

房间和桌椅进入 UE 后，我继续布置灯光，并通过代码扩展书本、纸张系统与部分书本动画。最后的节点图可看到资产按分支组织、桌椅及物件进入运动实验。

[![IMG003 | UE 中的日光教室与桌椅材质预览](../../../assets/previews/site/af668f923387a46e.webp)](https://github.com/Linn-Qi/ue-devlog/blob/main/records/project/2026-12-14-word-process-images/images/img003-a917a2521207.png?raw=true)

**IMG003｜UE 中的日光教室与桌椅材质预览**


<!-- layout:v1:start -->
<details>
<summary>更多过程图 · 2 张 · 点击展开</summary>
<!-- layout:v1:end -->

[![IMG028 | 桌面物件、桌椅布局与节点组织](../../../assets/previews/site/8a56f9d04cd204c5.webp)](https://github.com/Linn-Qi/ue-devlog/blob/main/records/project/2026-12-14-word-process-images/images/img028-0fd89ffece63.png?raw=true)

**IMG028｜桌面物件、桌椅布局与节点组织**
[![IMG029 | 教室资产与分类节点网络](../../../assets/previews/site/329b4e9d0da07885.webp)](https://github.com/Linn-Qi/ue-devlog/blob/main/records/project/2026-12-14-word-process-images/images/img029-60c3849a49d3.png?raw=true)

**IMG029｜教室资产与分类节点网络**

<!-- layout:v1:start -->
</details>
<!-- layout:v1:end -->


这些内容后续分别整理到道具生成、附着／运动和 UV／材质章节，避免一篇建模章节承担全部细节。已有[双 Stash 刚体跟随](../2026-12-09-rigid-follow-stash/README.md)和[桌面叠书随机摆放](../2026-12-09-desktop-books-random/README.md)的限定范围结果；它们不证明后来的桌椅 Boolean UV 或 120 新道具修复成功，后两项仍按原记录保留未完成／停止状态。

<a id="early-effects-experiment"></a>


<!-- layout:v1:start -->
<a id="layout-section-11"></a>
<!-- layout:v1:end -->

## 补充实验｜程序化气团与连线形态：两天探索后停止

本批共 9 个来源文件、8 张不同图片，均已保留对应关系，未作质量删选。正文使用轻量预览，点击图片可查看完整原图。

在早期基础探索中，我尝试用 Houdini 节点制作梦境空间中的程序化特效形态，希望得到包围教室、流动或交织的视觉元素。研究持续约两天，形成了若干造型和场景测试，但没有进入最终采用的方案。

### 从本人底稿出发，而不是由 AI 决定方向

我提供的第一张图，是这次构图探索中本人亲自绘制的第一张正式底稿。它用倾斜的桌椅、大块冷暖色和明亮区域组织梦境教室的构图。画面右上角还放有一张外部绘画参考，其来源需另行注明，不能把该参考也计为本人原创。

[![FX05 | 本人绘制的第一张正式构图底稿；右上角包含外部绘画参考。](../../../records/houdini/modeling-and-initial-motion/images/effects/05-preview.webp)](../../../records/houdini/modeling-and-initial-motion/images/effects/05-original.png)

**FX05｜本人绘制的第一张正式构图底稿；右上角包含外部绘画参考。**


当时我希望用粒子云／气团来实现这种构图，没有选用 Niagara：在我当时接触和尝试的方式下，颗粒尺度、分散方式和运动观感没有满足目标；我也认为当时考虑的蓝图方案不适合自己的迭代需求。这是项目阶段中的个人取舍，不表示 Niagara 无法制作大型云团，或蓝图天然低效。

于是我转向 Houdini，制作不规则多边形／有机气团原型。部分静态或近距离观看的造型能够成立，但动态表现显得不自然，没有达到预期；叠加长时间计算和严重卡顿，这条路线停在形态原型与场景测试阶段。约两天的研究没有转化为最终采用的特效。本人认为当时工作站已经达到实用极限，但口述中的硬件规格不够明确，本页不据此填写显卡型号、显存或内存容量。

### AI 参考工作流：描述、比较、再由本人调整

我的方法是先确定自己的构图和方向，再描述想要的效果，让 AI 协助分析并生成可比较的视觉参考。我参考这些图重新调整美术方向，类似创作前收集 Pinterest 等视觉资料；最终的选择、修改和场景制作仍由本人负责。

可复用的过程为：**本人底稿／目标 → 文字描述与分析 → AI 生成参考 → 本人比较取舍 → Houdini／UE 实验 → 依据视觉与性能结果决定继续或停止。**


<!-- layout:v1:start -->
<details>
<summary>更多过程图 · 1 张 · 点击展开</summary>
<!-- layout:v1:end -->

[![FX04 | AI 生成的视觉参考拼图；不是本人手绘或 UE 实现结果。下载 (4).png 与下载 (8).png 内容完全相同。](../../../records/houdini/modeling-and-initial-motion/images/effects/04-preview.webp)](../../../records/houdini/modeling-and-initial-motion/images/effects/04-original.png)

**FX04｜AI 生成的视觉参考拼图；不是本人手绘或 UE 实现结果。下载 (4).png 与下载 (8).png 内容完全相同。**

<!-- layout:v1:start -->
</details>
<!-- layout:v1:end -->


本次补充确认了此前多视图气团拼图是 AI 生成参考，因此应明确标注为 AI 参考图，不当作本人手绘、UE 最终渲染或已经实现的动态效果。它展示的是期望的空间分布、色彩和形态。新的 UE 截图还展示材质测试以及代理网格转换为静态网格的处理界面；界面进度显示 100% 也不能单独证明后续编辑器恢复、动画或性能检查完成。


<!-- layout:v1:start -->
<details>
<summary>更多过程图 · 2 张 · 点击展开</summary>
<!-- layout:v1:end -->

[![FX06 | UE 中有机造型的材质与场景测试。](../../../records/houdini/modeling-and-initial-motion/images/effects/06-preview.webp)](../../../records/houdini/modeling-and-initial-motion/images/effects/06-original.png)

**FX06｜UE 中有机造型的材质与场景测试。**

[![FX07 | Houdini Engine 代理网格转换为静态网格的处理界面；进度 100% 不等于完整测试通过。](../../../records/houdini/modeling-and-initial-motion/images/effects/07-preview.webp)](../../../records/houdini/modeling-and-initial-motion/images/effects/07-original.png)

**FX07｜Houdini Engine 代理网格转换为静态网格的处理界面；进度 100% 不等于完整测试通过。**

<!-- layout:v1:start -->
</details>
<!-- layout:v1:end -->


### 方法与可见结果

这次提供的截图展示了几条实验分支，而不是一条已经验证完整的连续管线：

- 球体复制到点后，经 VDB 转换、形态调整、平滑和转回多边形，形成团块；网络中还能看到随机选择和最短路径节点。


<!-- layout:v1:start -->
<details>
<summary>更多过程图 · 1 张 · 点击展开</summary>
<!-- layout:v1:end -->

[![FX09 | 球体复制、VDB 团块和随机选择的早期节点实验。](../../../records/houdini/modeling-and-initial-motion/images/effects/09-preview.webp)](../../../records/houdini/modeling-and-initial-motion/images/effects/09-original.png)

**FX09｜球体复制、VDB 团块和随机选择的早期节点实验。**

<!-- layout:v1:start -->
</details>
<!-- layout:v1:end -->


- 另一分支包含 Voronoi、Remesh、噪声与 VDB，形成带色彩变化的有机形态。


<!-- layout:v1:start -->
<details>
<summary>更多过程图 · 1 张 · 点击展开</summary>
<!-- layout:v1:end -->

[![FX01 | Houdini 有机气团造型与 VDB 节点实验。](../../../records/houdini/modeling-and-initial-motion/images/effects/01-preview.webp)](../../../records/houdini/modeling-and-initial-motion/images/effects/01-original.png)

**FX01｜Houdini 有机气团造型与 VDB 节点实验。**

<!-- layout:v1:start -->
</details>
<!-- layout:v1:end -->


- 连线形态实验使用相邻连接、PolyWire 与 VDB 等节点，尝试网状或分支结构。


<!-- layout:v1:start -->
<details>
<summary>更多过程图 · 1 张 · 点击展开</summary>
<!-- layout:v1:end -->

[![FX03 | Houdini 连线、PolyWire 与 VDB 形态实验。](../../../records/houdini/modeling-and-initial-motion/images/effects/03-preview.webp)](../../../records/houdini/modeling-and-initial-motion/images/effects/03-original.png)

**FX03｜Houdini 连线、PolyWire 与 VDB 形态实验。**

<!-- layout:v1:start -->
</details>
<!-- layout:v1:end -->


- UE 场景截图展示了形态与教室的组合测试；其中一张 Sequencer 画面可见名为 `air1` 的 Geometry Cache 轨道。这只说明有测试记录，不证明完整动画、性能或 Gameplay 已通过。


<!-- layout:v1:start -->
<details>
<summary>更多过程图 · 1 张 · 点击展开</summary>
<!-- layout:v1:end -->

[![FX02 | UE 中的教室与气团组合测试；不是最终效果。](../../../records/houdini/modeling-and-initial-motion/images/effects/02-preview.webp)](../../../records/houdini/modeling-and-initial-motion/images/effects/02-original.png)

**FX02｜UE 中的教室与气团组合测试；不是最终效果。**

<!-- layout:v1:start -->
</details>
<!-- layout:v1:end -->


- 最后一张多视图气团拼图是 AI 生成参考，用于表达两侧包围、中央留通道和高度层次，不计作本人手绘或已实现效果。

### 为什么停止

在几何和运算变复杂后，我的电脑出现严重卡顿，难以继续正常操作和迭代。因此，这次实验**没有达到可持续制作和最终采用的要求，并被停止**。我认为部分形态仍有视觉价值，保留这些结果是为了记录探索方向。

我当时判断硬件能力不足是原因之一，但没有留下 CPU／GPU、内存、体素尺寸、面数或逐节点耗时等测量。因此准确结论是“该方案在当时工作站和设置下无法有效迭代”，不能进一步断言只需换硬件就能解决，也不能认定 VDB 或节点数量本身必然有问题。

### 留给下一次的经验

这次未采用的实验提醒我：在扩展到整个教室前，先用小规模样例检查视觉效果与计算成本。若再次研究，可分别测量复制、体素化、平滑、重网格和缓存的耗时，控制体素／几何密度并保存中间结果，再决定继续优化还是换表达方式。这些是下一轮研究的建议，尚未实施或验收。

本节记录的是**视觉探索、技术试验和停止决策**，不是最终特效交付，也不作为已经完成性能优化的证明。

<a id="next-time"></a>


<!-- layout:v1:start -->
<a id="layout-section-12"></a>
<!-- layout:v1:end -->

## 10. 下次制作时的顺序

| 阶段 | 先明确什么 | 避免重复的问题 |
| --- | --- | --- |
| 草模 | 墙体形状、灯光、开口、门窗附属接口 | 开洞后再手工重建另一套放置逻辑 |
| 原型 | 上下部件职责、单位、尺寸、曲面与朝向 | 用后期补丁掩盖源模型问题 |
| 身份 | 实例、零件、材质各自的稳定标识 | 合并后编码冲突、Edit 选择错位 |
| 拓扑／UV | 变形区段、细分范围、UV 参考与传递关系 | 全场景盲目细分、逐帧重展开 |
| 运动 | 时间来源、参数、少量关键对象控制 | 自动驱动与手动修正互相覆盖 |
| 引擎接入 | 版本、Session、输出类型和更新入口 | 把连接、播放、Bake 与 Gameplay 混为一谈 |
| 交付 | 检查代表帧、文件体量、视觉与交互结果 | 未确认就重写整套 Python Shell 或宣称完整验收 |

**本章当前边界：** 完成制作过程与思路的回顾、图片对应和三语文档；没有重新运行模型或修改节点、UV、动画与 UE 工程。下一步优先把这一章补完整，再继续拆分其他 Houdini 主题。
