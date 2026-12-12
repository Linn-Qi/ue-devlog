# Ein Leben Mehr

Narrative Environment & Technical Art Project (UE5)

## 最新中文完整复盘（2026-12-12）

[教室与梦境场景：制作、UV 排错、SceneCue／WorldLook 对比与分享记录](records/project/2026-12-12-classroom-dream-retrospective/README.md)

包含场景视觉与 AI 协作、成功基线、后来失败并停止的桌椅修复、尚未完成的三组外部书本文具材质／UV、插件源码功能比较、分享包与来源说明。已预留逐张配图位置；各项状态与验证范围分别记录。

## 本会话技术补记与状态核对（2026-12-12）

[近期技术状态总表](RECENT_WORK.md)补齐桌面叠书随机摆放、Boolean 旧 UV 的实测对应、三道具补展方案与 API 失败、灯 UV 后续审计、强光混色以及凉亭 HDA 封装。它与上面的完整中文复盘互相补充，保留其中更新的停止决策与 SceneCue 分享事实。

桌斗刚体跟随及桌面叠书第一帧有本机成功证据；桌椅与新道具 UV 未完成且不自动重启。凉亭目前只有封装源码与离线检查，真实 HDA／UE Bake 尚未验收。天花板强光只是方案，未在本轮修改 UE 工程。

## Project Overview

Ein Leben Mehr is a narrative environment project developed in Unreal Engine 5, focusing on interactive storytelling, environmental atmosphere, and technical problem-solving.

Originally created from a lighting and environmental design background, the project evolved into a complete real-time production workflow covering interaction systems, material development, environment art, debugging, optimization, and packaging.

The project combines artistic direction with technical implementation to create an emotionally driven interactive experience.

## My Responsibilities

- Environment Art
- Lighting Design
- Blueprint Development
- Material Creation
- Interaction Design
- Technical Debugging
- Packaging & Deployment

## Technical Breakdown

### UI Interaction System
PlayerController-based interaction architecture

State-driven UI management (CurrentUI / IsUIOpen)

Interaction object registration system

Blueprint Interface communication

Stage-based progression control

UI lifecycle management

[View Full UI Development Log](UI_System.md)

### Dream Transformation System

Global Dream Transformation Manager

Material Parameter Collection control

Real-time environment state switching

Sequencer integration

Centralized transition management

Editor Preview workflow

[View Full Dream System Breakdown](Dream_System.md)
### Environment Production Pipeline

Blockout → Lighting → Asset Placement → Material Refinement

Blender + Substance Painter + UE5 workflow

Custom asset reconstruction pipeline

Collision validation and environment debugging

Scene optimization process

[View Environment Development Log](Environment.md)

### Material Workflow

PBR material development

Glass material troubleshooting

Dynamic material instances

World Position Offset animation

Dream-state material blending

[View Material Workflow Breakdown](Material.md)

### Substance Painter AI Codec

旧石灰灰泥制作、Painter Python 控制台操作、贴图丢失后的工程恢复，以及与 AI 协作的技术日志。

[查看 Substance Painter AI Codec 流程](Substance_Painter_AI_Codec.md)

### Houdini

Procedural classroom assets, UV and material workflows, and city/forest generation.

[2026-12-06：AI 辅助资产工作流的五层研发与凉亭原生验证](records/houdini/2026-12-06-ai-workflow/README.md)

[2026-12-06：走廊墙／地／顶棋盘 UV Debug（节点位置、修复原理与回退）](records/houdini/2026-12-06-corridor-uv/README.md)

[2026-12-05：墙纸间距、书柜四边面与独立 UV／材质技术总结（含 Painter 验收）](records/houdini/2026-12-05-paper-bookcase/README.md)

[View Houdini Development Log](Houdini.md)

### Packaging & Deployment

Asset validation

Collision cleanup

Project optimization

Map configuration

Visual Studio toolchain troubleshooting

Final Windows packaging workflow

[View Packaging Development Log](Packaging.md)

## Key Technical Achievements

Built a scalable interaction framework

Designed a reusable Blueprint architecture

Implemented a global environment transformation system

Created a complete environment art pipeline

Solved complex packaging and deployment issues

Integrated artistic and technical workflows



## Background

Bachelor's degree in Lighting & Environmental Design.Communication university of China

Recipient of multiple awards at the 21st Asian Design Academy Awards, including Gold Award, Silver Award, and Excellence Awards in lighting, spatial, cultural, and ecological design.

This background strongly influences the project's focus on atmosphere, storytelling, player guidance, and environmental composition.


