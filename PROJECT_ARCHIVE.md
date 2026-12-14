<!-- language-switch:start -->
<p align="right">
  <a href="i18n/en/PROJECT_ARCHIVE.md"><kbd>English</kbd></a> ·
  <a href="i18n/de/PROJECT_ARCHIVE.md"><kbd>Deutsch</kbd></a> ·
  <a href="PROJECT_ARCHIVE.md"><kbd>中文 ✓</kbd></a>
</p>
<!-- language-switch:end -->

[← 返回作品集](README.md)

<a id="ein-leben-mehr"></a>

# Ein Leben Mehr

叙事环境与技术美术项目（UE5）

## 能力总览与作品阅读路线

[程序化环境、实时技术美术与 Cinematic](CAPABILITIES.md)：从 Cinematic 到游戏与引擎开发的经历，按游戏与引擎、灯光、数字人、电影叙事四个板块组织，XR／VR 作为跨板块应用方向。

<a id="最新中文完整复盘2026-12-12"></a>

## 最新完整复盘（2026-12-12）

[教室与梦境场景：制作、UV 排错、SceneCue／WorldLook 对比与分享记录](records/project/2026-12-12-classroom-dream-retrospective/README.md)

包含场景视觉与 AI 协作、成功基线、后来失败并停止的桌椅修复、尚未完成的三组外部书本文具材质／UV、插件源码功能比较、分享包与来源说明。已预留逐张配图位置；各项状态与验证范围分别记录。

<a id="本会话技术补记与状态核对2026-12-12"></a>

## 本会话技术补记与状态核对（2026-12-12）

[近期技术状态总表](RECENT_WORK.md)补齐桌面叠书随机摆放、Boolean 旧 UV 的实测对应、三道具补展方案与 API 失败、灯 UV 后续审计、强光混色以及凉亭 HDA 封装。它与上面的完整复盘互相补充，保留其中更新的停止决策与 SceneCue 分享事实。

桌斗刚体跟随及桌面叠书第一帧有本机成功证据；桌椅与新道具 UV 未完成且不自动重启。凉亭目前只有封装源码与离线检查，真实 HDA／UE Bake 尚未验收。天花板强光只是方案，未在本轮修改 UE 工程。

<a id="project-overview"></a>

## 项目概览

Ein Leben Mehr 是使用 Unreal Engine 5 开发的叙事环境项目，聚焦交互叙事、环境氛围和技术问题的解决。

项目最初源于灯光与环境设计背景，逐步发展为覆盖交互系统、材质开发、环境美术、调试、优化和打包的完整实时制作流程。

项目将美术方向与技术实现结合，营造以情感体验为核心的交互环境。

<a id="my-responsibilities"></a>

## 我的职责

- 环境美术
- 灯光设计
- 蓝图开发
- 材质制作
- 交互设计
- 技术调试
- 打包与部署

<a id="technical-breakdown"></a>

## 技术拆解

<a id="ui-interaction-system"></a>

### UI 交互系统

基于 PlayerController 的交互架构

由状态驱动的 UI 管理（CurrentUI／IsUIOpen）

交互对象注册系统

通过 Blueprint Interface 通信

分阶段进度控制

UI 生命周期管理

[查看完整 UI 开发日志](UI_System.md)

<a id="dream-transformation-system"></a>

### 梦境转换系统

全局梦境转换管理器

Material Parameter Collection 控制

实时环境状态切换

Sequencer 集成

集中式转场管理

编辑器预览流程

[查看梦境系统完整拆解](Dream_System.md)

<a id="environment-production-pipeline"></a>

### 环境制作流程

空间草模 → 灯光 → 资产摆放 → 材质细化

Blender＋Substance Painter＋UE5 工作流

自定义资产重建流程

碰撞检查与环境调试

场景优化流程

[查看环境开发日志](Environment.md)

<a id="material-workflow"></a>

### 材质流程

PBR 材质开发

玻璃材质排错

动态材质实例

World Position Offset 动画

梦境状态材质混合

[查看材质流程拆解](Material.md)

<a id="substance-painter-ai-codec"></a>

### Substance Painter AI Codec

旧石灰灰泥制作、Painter Python 控制台操作、贴图丢失后的工程恢复，以及与 AI 协作的技术日志。

[查看 Substance Painter AI Codec 流程](Substance_Painter_AI_Codec.md)

<a id="houdini"></a>

### Houdini

程序化教室资产、UV 与材质流程，以及城市／森林生成。

[2026-12-06：AI 辅助资产工作流的五层研发与凉亭原生验证](records/houdini/2026-12-06-ai-workflow/README.md)

[2026-12-06：走廊墙／地／顶棋盘 UV Debug（节点位置、修复原理与回退）](records/houdini/2026-12-06-corridor-uv/README.md)

[2026-12-05：墙纸间距、书柜四边面与独立 UV／材质技术总结（含 Painter 验收）](records/houdini/2026-12-05-paper-bookcase/README.md)

[查看 Houdini 开发日志](Houdini.md)

<a id="packaging--deployment"></a>

### 打包与部署

资产验证

碰撞清理

项目优化

地图配置

Visual Studio 工具链排错

最终 Windows 打包流程

[查看打包开发日志](Packaging.md)

<a id="key-technical-achievements"></a>

## 主要技术成果

搭建可扩展的交互框架

设计可复用的蓝图架构

实现全局环境转换系统

建立完整的环境美术流程

解决复杂的打包与部署问题

整合美术与技术工作流

<a id="background"></a>

## 背景

中国传媒大学灯光与环境设计相关专业学士。

在第 21 届 Asian Design Academy Awards 中，获得灯光、空间、文化和生态设计领域的金奖、银奖及优秀奖等多项奖项。

这一背景深刻影响了项目对氛围、叙事、玩家引导和环境构图的关注。

## 新增制作经验（2026-12-12）

[桌椅制作与 UE 资产更新：面朝向、Transform 与文件命名](records/houdini/2026-12-12-deskchair-production-lessons/README.md)。根据本人口述记录三点经验，区分 Pack／Reverse、Transform 职责和重新导入／Bake，并附三张已入库的过程原图。

## 历史项目｜2024 实时虚拟展演与灯光系统

[TouchDesigner × Rhino × Unreal Engine × DMX / MagicQ：生成视觉、空间投影与虚拟舞台灯光（2024）](records/virtual-production/2024-realtime-audiovisual-dmx/README.md)。独立于《Ein Leben Mehr》的早期跨软件视觉系统实践，提供原始截图证据索引、组件职责、验证边界，以及中英德三语技术案例。
