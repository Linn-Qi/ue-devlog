<!-- language-switch:start -->
<p align="right">
  <a href="README.md"><kbd>English ✓</kbd></a> ·
  <a href="../de/README.md"><kbd>Deutsch</kbd></a> ·
  <a href="../../README.md"><kbd>中文</kbd></a>
</p>
<!-- language-switch:end -->

# Linn-Qi

**Technical Environment Art · Procedural Environments · Real-time Visuals**

I bring a background in lighting and spatial design to games and real-time 3D, combining environment art, Houdini procedural assets, UE Blueprints and cross-application workflows. Explore the capabilities below, then click a selected work for its methods and technical breakdown.

[Capabilities and background](CAPABILITIES.md)

## Capabilities and selected work

| Capability | Focus | Selected work |
| --- | --- | --- |
| Game and engine development | UE5 · Blueprints · interaction and dream transformation | [Ein Leben Mehr](#selected-ein-leben-mehr) |
| Procedural environments and Technical Art | Houdini · Python · UV · asset and scene integration | [Ein Leben Mehr](#selected-ein-leben-mehr) |
| Lighting and real-time audiovisual work | TouchDesigner · Rhino/Grasshopper · UE · MagicQ | [Graduation project](#selected-audiovisual) |
| Character and digital-human research | Blender · MetaHuman · Live Link Face | [Early character study](#selected-metahuman) |

## Selected work

<a id="selected-ein-leben-mehr"></a>

### 01 · Ein Leben Mehr

**Main project | Narrative environments and real-time Technical Art**

[![Ein Leben Mehr — Demo](../../records/project/2026-12-14-selected-covers/images/01-preview.webp)](projects/ein-leben-mehr/README.md)

| Normal classroom | Transformed classroom |
| --- | --- |
| [![Normal classroom](../../records/project/2026-12-14-selected-covers/images/03-preview.webp)](projects/ein-leben-mehr/README.md) | [![Transformed classroom](../../records/project/2026-12-14-selected-covers/images/02-preview.webp)](projects/ein-leben-mehr/README.md) |

**Environment art · Ruined interior**

[![Ruined environment](../../records/project/2026-12-14-selected-covers/images/05-preview.webp)](Environment.md)

A normal classroom and transformed dream space: composition, lighting, materials, procedural assets, interaction and environment transformation. I direct the visuals, production and technical integration, with AI/Codex assisting later code and node R&D.

[**Explore the project: visuals, responsibilities and technical breakdown →**](projects/ein-leben-mehr/README.md)

<a id="selected-audiovisual"></a>

### 02 · Space, generative visuals and lighting

**2024 graduation project | Earlier case study**

[![Golden audiovisual space](../../records/project/2026-12-14-selected-covers/images/04-preview.webp)](records/virtual-production/2024-realtime-audiovisual-dmx/README.md)

Independent early research combining Rhino/Grasshopper forms, TouchDesigner particle visuals and UE spatial projection with MagicQ/DMX fixture organization. Includes 27 original process images.

[**View the work and process →**](records/virtual-production/2024-realtime-audiovisual-dmx/README.md)

<a id="selected-metahuman"></a>

<details>
<summary>Further research: MetaHuman portrait and facial control</summary>



### 03 · MetaHuman portrait and facial control

**2024 character experiment | Research and decisions**

[![MetaHuman](../../records/project/2026-12-14-metahuman-study/images/04-preview.webp)](records/digital-humans/2024-metahuman-self-portrait/README.md)

From a Blender facial mesh to MetaHuman appearance and Live Link Face experiments. Includes character presentation, process images and the decision not to continue because of resource demands and control results.

[**View the study and outcome →**](records/digital-humans/2024-metahuman-self-portrait/README.md)


</details>

---

Go deeper: each case links to technical chapters, originals and production records.

<details>
<summary>Original Ein Leben Mehr introduction and technical index (preserved in full)</summary>

<!-- original-project-readme:start -->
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
<!-- original-project-readme:end -->

</details>
