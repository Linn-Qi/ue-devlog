<!-- language-switch:start -->
<p align="right">
  <a href="PROJECT_ARCHIVE.md"><kbd>English ✓</kbd></a> ·
  <a href="../de/PROJECT_ARCHIVE.md"><kbd>Deutsch</kbd></a> ·
  <a href="../../PROJECT_ARCHIVE.md"><kbd>中文</kbd></a>
</p>
<!-- language-switch:end -->

[← Back to portfolio](README.md)

<a id="ein-leben-mehr"></a>

# Ein Leben Mehr

Narrative Environment & Technical Art Project (UE5)

## Capabilities and portfolio reading paths

[Procedural environments, real-time technical art, and Cinematic production](CAPABILITIES.md): the transition from Cinematic research to game and engine development, organized into game/engine, lighting, digital humans, and film storytelling, with XR/VR as a cross-disciplinary application.

<a id="最新中文完整复盘2026-12-12"></a>

## Latest Full Retrospective (2026-12-12)

[Classroom and Dream Environment: Production, UV Debugging, SceneCue/WorldLook Comparison, and Sharing](records/project/2026-12-12-classroom-dream-retrospective/README.md)

Covers scene visuals and AI collaboration, accepted baselines, later desk/chair repair attempts that failed and were stopped, unfinished material/UV work on three imported book and stationery branches, a source-level plugin feature comparison, a candidate sharing package, and attribution. Individual image positions are reserved; status and validation scope are recorded separately for each task.

<a id="本会话技术补记与状态核对2026-12-12"></a>

## Technical Supplement and Status Review for This Session (2026-12-12)

The [recent technical status ledger](RECENT_WORK.md) adds desktop book-stack randomization, measured correspondence for old UVs after Boolean edits, the three-prop unwrap plan and API failures, follow-up lamp UV audits, Hard Light blending, and pavilion HDA packaging. It complements the full retrospective above while retaining its later stop decisions and SceneCue sharing evidence.

Native evidence exists for the cubby-book rigid follow and the first frame of desktop stack placement. Desk/chair and new-prop UV work remains unfinished and will not restart automatically. Only pavilion packaging source and offline checks are available; actual HDA export and UE Bake have not been accepted. Ceiling Hard Light remains a proposal; no UE project changes were made for it in this round.

<a id="project-overview"></a>

## Project Overview

Ein Leben Mehr is a narrative environment project developed in Unreal Engine 5, focusing on interactive storytelling, environmental atmosphere, and technical problem-solving.

Originally created from a lighting and environmental design background, the project evolved into a complete real-time production workflow covering interaction systems, material development, environment art, debugging, optimization, and packaging.

The project combines artistic direction with technical implementation to create an emotionally driven interactive experience.

<a id="my-responsibilities"></a>

## My Responsibilities

- Environment Art
- Lighting Design
- Blueprint Development
- Material Creation
- Interaction Design
- Technical Debugging
- Packaging & Deployment

<a id="technical-breakdown"></a>

## Technical Breakdown

<a id="ui-interaction-system"></a>

### UI Interaction System

PlayerController-based interaction architecture

State-driven UI management (CurrentUI / IsUIOpen)

Interaction object registration system

Blueprint Interface communication

Stage-based progression control

UI lifecycle management

[View Full UI Development Log](UI_System.md)

<a id="dream-transformation-system"></a>

### Dream Transformation System

Global Dream Transformation Manager

Material Parameter Collection control

Real-time environment state switching

Sequencer integration

Centralized transition management

Editor Preview workflow

[View Full Dream System Breakdown](Dream_System.md)

<a id="environment-production-pipeline"></a>

### Environment Production Pipeline

Blockout → Lighting → Asset Placement → Material Refinement

Blender + Substance Painter + UE5 workflow

Custom asset reconstruction pipeline

Collision validation and environment debugging

Scene optimization process

[View Environment Development Log](Environment.md)

<a id="material-workflow"></a>

### Material Workflow

PBR material development

Glass material troubleshooting

Dynamic material instances

World Position Offset animation

Dream-state material blending

[View Material Workflow Breakdown](Material.md)

<a id="substance-painter-ai-codec"></a>

### Substance Painter AI Codec

A technical log covering aged lime plaster, the Painter Python console, project recovery after missing textures, and collaboration with AI.

[View the Substance Painter AI Codec Workflow](Substance_Painter_AI_Codec.md)

<a id="houdini"></a>

### Houdini

Procedural classroom assets, UV and material workflows, and city/forest generation.

[2026-12-06: Five Stages of AI-Assisted Asset Workflow R&D and Native Pavilion Validation](records/houdini/2026-12-06-ai-workflow/README.md)

[2026-12-06: Corridor Wall/Floor/Ceiling Checker-UV Debugging—Nodes, Repair Principles, and Rollback](records/houdini/2026-12-06-corridor-uv/README.md)

[2026-12-05: Paper Spacing, Quad Bookcase Geometry, and Separate UV/Material Sets—Including Painter Acceptance](records/houdini/2026-12-05-paper-bookcase/README.md)

[View Houdini Development Log](Houdini.md)

<a id="packaging--deployment"></a>

### Packaging & Deployment

Asset validation

Collision cleanup

Project optimization

Map configuration

Visual Studio toolchain troubleshooting

Final Windows packaging workflow

[View Packaging Development Log](Packaging.md)

<a id="key-technical-achievements"></a>

## Key Technical Achievements

Built a scalable interaction framework

Designed a reusable Blueprint architecture

Implemented a global environment transformation system

Created a complete environment art pipeline

Solved complex packaging and deployment issues

Integrated artistic and technical workflows

<a id="background"></a>

## Background

Bachelor's degree in Lighting & Environmental Design, Communication University of China.

Recipient of multiple awards at the 21st Asian Design Academy Awards, including Gold Award, Silver Award, and Excellence Awards in lighting, spatial, cultural, and ecological design.

This background strongly influences the project's focus on atmosphere, storytelling, player guidance, and environmental composition.

## New Production Lessons (2026-12-12)

[Desk/chair production and UE updates: face orientation, Transform nodes, and file naming](records/houdini/2026-12-12-deskchair-production-lessons/README.md). Three retrospective lessons distinguish Pack/Reverse, transform responsibilities, and reimport/Bake, with three original process screenshots embedded.

## Earlier project | 2024 real-time audiovisual installation

[TouchDesigner × Rhino × Unreal Engine × DMX / MagicQ: spatial projection and virtual stage lighting (2024)](records/virtual-production/2024-realtime-audiovisual-dmx/README.md). Independent historical case study with an evidence ledger, pipeline overview, verification boundaries and Chinese / English / German versions; not part of *Ein Leben Mehr*.
