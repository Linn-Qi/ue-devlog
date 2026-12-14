<!-- language-switch:start -->
<p align="right">
  <a href="i18n/en/CAPABILITIES.md"><kbd>English</kbd></a> ·
  <a href="i18n/de/CAPABILITIES.md"><kbd>Deutsch</kbd></a> ·
  <a href="CAPABILITIES.md"><kbd>中文 ✓</kbd></a>
</p>
<!-- language-switch:end -->

# 能力总览｜程序化环境、实时技术美术与 Cinematic

整理日期：2026-12-13。此页根据本人口述与已有项目记录持续更新。

## 职业方向与制作背景

我的求职主线是 **Technical Environment Artist — Houdini & Unreal Engine 5**。作品围绕环境制作、程序化资产和引擎实现展开，也面向技术美术、XR 与实时三维可视化方向。

较早阶段，我主要研究 Cinematic，包括灯光系统联动、MetaHuman 全流程制作，以及电影化灯光、摄影机和叙事。随后，我将研究重心转向游戏与引擎开发，逐步把空间、灯光和镜头经验用于交互环境制作。

这一经历分为两个制作领域：**游戏与实时引擎开发**、**Cinematic 制作**。为便于阅读，以下按四个能力板块组织；分类用于导航，不代表各方向已有同等深度的案例或验收。

## 1. 游戏与引擎开发

当前重点项目是 **Ein Leben Mehr**，涉及 UE 环境制作、蓝图交互、材质与梦境转换，以及 Houdini 程序化资产和跨软件流程。

可直接阅读的案例：

- [环境制作](Environment.md)：空间组织、资产摆放与场景制作流程。
- [蓝图交互系统](UI_System.md)：交互与 UI 的实现记录。
- [梦境转换系统](Dream_System.md)：材质、环境状态与 Sequencer 的协调。
- [Houdini 制作记录](Houdini.md)：程序化资产、UV 与材质流程。
- [桌椅制作与 UE 更新经验](records/houdini/2026-12-12-deskchair-production-lessons/README.md)：面朝向、Transform 职责和稳定的更新命名，附三张过程原图。
- [技术状态总表](RECENT_WORK.md)：区分已确认结果、失败尝试、停止事项和仍待验证的工作。

展示重点：从制作需求出发，说明资产如何生成、进入引擎、接受检查并持续更新。每篇案例分别说明本人职责、工具与方法、结果和限制。

## 2. 灯光与视觉系统

这一板块同时连接早期 Cinematic 研究和当前实时场景制作。

本人提及的研究包括 **TouchDesigner 与 MagicQ 等灯光软件的联动**，以及灯光、空间和视觉氛围的组织。后续将按具体案例补充联动方式、本人负责的部分和实际输出，不预先指定尚未确认的协议或设备。

当前可读：[环境制作中的灯光与氛围](Environment.md)。

待补材料：早期灯光案例、联动流程、控制界面、效果视频及个人贡献说明。

## 3. 人物与数字人

[2024 补充案例：MetaHuman 肖像角色与 Live Link Face 尝试](records/digital-humans/2024-metahuman-self-portrait/README.md) — Blender 脸部准备、角色生成与面部控制探索，附 4 张原图。因当时的资源负担和控制效果未继续采用，不作为当前完整角色管线。


本人较早研究过 **MetaHuman 全流程制作**。这一方向单独保留，便于后续展示人物制作如何与灯光、镜头和引擎呈现结合。

待补材料：具体作品、实际完成的流程阶段、输入与输出、本人负责范围及结果对照。角色绑定、动画系统等能力将按提供的案例记录，不能仅凭 MetaHuman 研究经历推定。

## 4. 电影叙事与 Cinematic

这一板块整理 **Cinematic Lighting、电影化制作、摄影机使用与叙事表达**方面的研究。

后续案例将围绕镜头目标、构图、灯光、镜头运动和最终片段展开；实际采用的软件、制作阶段和个人职责随素材补齐。

当前关联：[梦境转换与 Sequencer](Dream_System.md)。当前游戏项目中的相关记录不替代早期独立 Cinematic 作品，早期作品将另行归档。

## XR／VR：跨板块的应用方向

XR／VR 作为上述能力的应用方向单独索引。灯光、电影叙事和游戏各自都有更广的应用范围，因此不统一归入 XR／VR。

本人提及有早期 VR 研究经历，具体设备、交互方式、运行演示及项目职责仍待补充。后续根据实际案例建立从空间与视觉设计到实时交互的对应关系；Cinematic 或 UE 环境作品本身不等同于已验证的 XR 部署经验。

## 如何阅读案例

- **环境与程序化岗位**：优先看环境成果、生成规则、参数化资产及引擎整合。
- **技术美术与实时三维岗位**：优先看工具、跨软件管线、可复用系统、检查与排错。
- **Cinematic 与设计可视化岗位**：优先看镜头、灯光、材质和视觉叙事。
- **XR 岗位**：在相关视觉与技术案例之外，单独提供实际交互与设备运行证据。

每个案例逐步补齐“目标 → 本人职责 → 方法 → 结果 → 证据与限制”。已完成、尝试失败、提案与待验证事项分别标明。已有结果以具体记录为准；本轮只新增文档，没有重新运行模型、插件或引擎测试。

### 2024 年独立案例：虚拟展演、程序化视觉与 DMX 灯光

[查看完整案例：TouchDesigner × Rhino × UE × DMX / MagicQ（2024）](records/virtual-production/2024-realtime-audiovisual-dmx/README.md)。本次补入了 2024 年 4–5 月的原始截图线索、TouchDesigner 粒子生成、Rhino/Datasmith 空间资产、UE Media Player 和 UE DMX Fixture Patch，以及作者描述的 MagicQ 参与控制。MagicQ 具体信号协议、实时同步和实体灯具测试仍待原工程验证；它是独立于 2026 年游戏项目的历史作品。


### 早期独立研究 · 补充阅读

- [2024 毕业作品：空间、生成视觉与灯光联动（27 张原图）](records/virtual-production/2024-realtime-audiovisual-dmx/README.md)
- [2024 MetaHuman 人物实验（4 张原图）](records/digital-humans/2024-metahuman-self-portrait/README.md)

这两项记录保留了本人所述没有 AI 辅助时的学习与试验状态；后来 AI／Codex 协作的代码和流程研发另行记录。
