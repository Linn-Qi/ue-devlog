<!-- language-switch:start -->
<p align="right">
  <a href="Dream_System.md"><kbd>English ✓</kbd></a> ·
  <a href="../de/Dream_System.md"><kbd>Deutsch</kbd></a> ·
  <a href="../../Dream_System.md"><kbd>中文</kbd></a>
</p>
<!-- language-switch:end -->

<a id="focal-detail-dec09-11"></a>

## Focal-asset refinement, warm/cool colour and final images

[Full process and 22 screenshots](records/environment/focal-detail-and-color-finishing/README.md) — Camera- and lighting-based door/chair detail, UE colour mixing, reported commercial authorization of reused models, book-logic reuse, failed UV edits, a Resolve smile, red-bag colour contrast and Impressionist texture direction. Final selections do not override other unresolved technical issues.

[![FIN14 | 2026-12-10 212843 — Smile motif integrated into the transformed space](../../records/project/2026-12-14-focal-detail-finishing/images/14-preview.webp)](../../records/project/2026-12-14-focal-detail-finishing/images/14-original.png)

**FIN14 | 2026-12-10 212843 — Smile motif integrated into the transformed space**

[![FIN22 | 2026-12-11 220359 — Transformed classroom and finishing in DaVinci Resolve](../../records/project/2026-12-14-focal-detail-finishing/images/22-preview.webp)](../../records/project/2026-12-14-focal-detail-finishing/images/22-original.png)

**FIN22 | 2026-12-11 220359 — Transformed classroom and finishing in DaVinci Resolve**


<a id="lookdev-nov23-28"></a>

## November environment art: texturing and materials

[Full process and 15 historical screenshots](records/environment/texturing-and-look-development/README.md) — Painter collage, UV/material-slot checks, Sampler trade-offs and UE lighting integration. Floor flickering remains unresolved; later scoped acceptances and stop decisions remain unchanged.

[![LOOK13 | Art stage of the deformed dream space](../../records/project/2026-12-14-environment-lookdev/images/13-preview.webp)](../../records/project/2026-12-14-environment-lookdev/images/13-original.png)

Reused 26 November classroom image: visual-stage evidence, not Blueprint or plugin runtime acceptance.


<a id="overview"></a>

## Overview

The Dream Transformation System was developed to control large-scale environment transitions during narrative sequences.

The goal was to transform the entire scene from a normal environment into a dream state while keeping all visual changes synchronized.

The system controls:

* Material transitions
* Lighting transitions
* Sequencer events
* Environmental effects
* Story progression

through a centralized manager architecture.

<a href="https://github.com/user-attachments/assets/0be5eef6-9744-44ad-bed0-6d2f0fd630f6"><img width="960" alt="屏幕截图 2026-05-31 163612" src="../../assets/previews/site/7a6816dd0a07b67c.webp" /></a>


---

<a id="word-20261214-dream"></a>

## Word process images: dream-space geometry and visuals

These images were extracted directly from my uploaded Word document on 2026-12-14 to illustrate related production stages. The document contains no individual captions; grouping follows visible content. Production dates and versions are unconfirmed, so these screenshots do not certify a particular version discussed below. Original pixels and file bytes are preserved; small-text clarity is limited by the embedded source images.

[All 29 images and source index](records/project/2026-12-14-word-process-images/README.md)

[![IMG024 | Desk/chair and room deformation preview in Houdini](../../assets/previews/site/7f33685e516607c8.webp)](https://github.com/Linn-Qi/ue-devlog/blob/main/records/project/2026-12-14-word-process-images/images/img024-daf247766cf7.png?raw=true)

**IMG024｜Desk/chair and room deformation preview in Houdini** · 559 × 421 px

[![IMG025 | Room-structure bending preview in Houdini](../../assets/previews/site/eec3d62f126c2a22.webp)](https://github.com/Linn-Qi/ue-devlog/blob/main/records/project/2026-12-14-word-process-images/images/img025-e470871bcb81.png?raw=true)

**IMG025｜Room-structure bending preview in Houdini** · 927 × 475 px

[![IMG026 | Deconstructed-space composition in the UE camera](../../assets/previews/site/e65a79a32952fa4d.webp)](https://github.com/Linn-Qi/ue-devlog/blob/main/records/project/2026-12-14-word-process-images/images/img026-838e20c902e5.png?raw=true)

**IMG026｜Deconstructed-space composition in the UE camera** · 780 × 452 px

[![IMG023 | Deconstructed classroom under warm lighting](../../assets/previews/site/ea9557d0fc2ad025.webp)](https://github.com/Linn-Qi/ue-devlog/blob/main/records/project/2026-12-14-word-process-images/images/img023-08437cd11245.png?raw=true)

**IMG023｜Deconstructed classroom under warm lighting** · 512 × 281 px

[![IMG027 | Floating elements and classroom view in warm light](../../assets/previews/site/b895e7a1d2505c13.webp)](https://github.com/Linn-Qi/ue-devlog/blob/main/records/project/2026-12-14-word-process-images/images/img027-3bda865cbdc7.png?raw=true)

**IMG027｜Floating elements and classroom view in warm light** · 602 × 277 px

These images show geometry and visual states, not the actual wiring of BP_DreamTransformManager, SceneCue, or another controller.

---

<a id="design-goal"></a>

## Design Goal

The transformation needed to feel like a world-scale event rather than an isolated object animation.

Requirements included:

* Multiple materials changing simultaneously
* Lighting changes occurring in sync
* Story events triggering automatically
* Future scalability for additional effects

---

<a id="dream-transformation-manager"></a>

## Dream Transformation Manager

<a id="solution"></a>

### Solution

A dedicated Blueprint Manager was created:

**BP_DreamTransformManager**

This Blueprint acts as the global controller for the transformation process.

Responsibilities:

* Start Dream Event
* Control timing
* Trigger material transitions
* Trigger lighting transitions
* Communicate with Sequencer
* Coordinate global state changes

<a id="result"></a>

### Result

All transformation logic became centralized and easier to manage.

<a href="https://github.com/user-attachments/assets/57e31d72-7a50-481d-bd85-732930c5087e"><img width="960" alt="屏幕截图 2026-06-01 102503" src="../../assets/previews/site/dab43cc1992d9a07.webp" /></a>
<a href="https://github.com/user-attachments/assets/f2102a11-ba11-420e-bdfa-72bfdfb7981e"><img width="960" alt="屏幕截图 2026-06-01 102517" src="../../assets/previews/site/80b28c0afcafe429.webp" /></a>
<a href="https://github.com/user-attachments/assets/3ef622c9-f196-47f7-a605-9bcbc936cad1"><img width="960" alt="屏幕截图 2026-06-01 102848" src="../../assets/previews/site/f55434971d725a54.webp" /></a>


---

<a id="material-transition-workflow"></a>

## Material Transition Workflow

<a id="challenge"></a>

### Challenge

Dozens of scene materials needed to change simultaneously.

Managing individual materials manually would be difficult to maintain.

<a id="solution-1"></a>

### Solution

A shared material workflow was created.

Materials expose transformation parameters and blend between two visual states.

The transition is controlled through a single global value.

<a id="result-1"></a>

### Result

Entire environments can transition using one centralized control source.

<a href="https://github.com/user-attachments/assets/edc05500-d05c-48df-bd9c-34e27c3dfd60"><img width="960" alt="屏幕截图 2026-06-01 103121" src="../../assets/previews/site/7037f812e369a77a.webp" /></a>


<a href="https://github.com/user-attachments/assets/862a8458-2cec-4b42-991d-6fac0e728f61"><img width="960" alt="屏幕截图 2026-05-28 215445" src="../../assets/previews/site/170c61946cc7ae95.webp" /></a>


---

<a id="sequencer-integration"></a>

## Sequencer Integration

<a id="goal"></a>

### Goal

Synchronize visual transformation with narrative events.

<a id="workflow"></a>

### Workflow

Sequencer was integrated into the Dream System.

This allowed:

* Video playback
* Camera events
* Lighting changes
* Material transitions

to occur at the same moment.

<a id="result-2"></a>

### Result

The transformation feels like a unified cinematic event rather than separate effects.

<a href="https://github.com/user-attachments/assets/81b09ac9-2aa0-4cf1-856d-272db88eb4f9"><img width="960" alt="屏幕截图 2026-06-01 135239" src="../../assets/previews/site/5d016c7d4e0db990.webp" /></a>


---

<a id="editor-preview-workflow"></a>

## Editor Preview Workflow

<a id="challenge-1"></a>

### Challenge

Testing the transformation required repeatedly launching the level and replaying the sequence.

This significantly slowed iteration.

<a id="solution-2"></a>

### Solution

A custom Preview function was added directly into the Dream System.

The Preview button allows the final dream state to be visualized instantly inside the editor.

<a id="benefits"></a>

### Benefits

* Faster iteration
* Faster debugging
* Easier art direction
* Immediate visual feedback

<a id="key-takeaway"></a>

### Key Takeaway

Building editor-side preview tools significantly improves production efficiency during look development.

<a href="https://github.com/user-attachments/assets/4eaf0749-cab7-4931-ae25-82b7fd555815"><img width="960" alt="屏幕截图 2026-06-01 140213" src="../../assets/previews/site/c6c0bcf5d4d49161.webp" /></a>


---

<a id="mirror-trigger-system"></a>

## Mirror Trigger System

<a id="goal-1"></a>

### Goal

Use the mirror interaction as the narrative trigger for entering the dream state.

<a id="workflow-1"></a>

### Workflow

The mirror event triggers:

* Delayed events
* Object animations
* Visibility changes
* Dream Transformation Manager

The system uses chained Blueprint events to create a staged transformation sequence.

<a id="result-3"></a>

### Result

The dream transition becomes part of the narrative experience rather than a simple visual effect.

<a href="https://github.com/user-attachments/assets/137d6404-e614-49f6-8cdd-f0723ee383d9"><img width="960" alt="屏幕截图 2026-06-01 135516" src="../../assets/previews/site/72d5a9ca35635ab1.webp" /></a>


---

<a id="state-persistence"></a>

## State Persistence

<a id="challenge-2"></a>

### Challenge

After the sequence finished, transformed objects returned to their original state.

<a id="solution-3"></a>

### Solution

Sequencer settings were modified to preserve transformed states after playback.

This allowed the environment to remain inside the dream state permanently.

<a id="result-4"></a>

### Result

The transformed world persists after the sequence completes.

<a href="https://github.com/user-attachments/assets/63df3911-a9c9-44fd-b3ba-f5b3eaa3365f"><img width="960" alt="屏幕截图 2026-06-01 135807" src="../../assets/previews/site/3afb2d38ecfdb7ad.webp" /></a>


---

<a id="technical-highlights"></a>

## Technical Highlights

* Global Blueprint Manager
* Centralized Transition Control
* Material Parameter Workflow
* Sequencer Integration
* Editor Preview Tool
* Mirror Trigger Events
* State Persistence System

---

<a id="key-takeaway-1"></a>

## Key Takeaway

The Dream Transformation System evolved beyond a simple visual effect.

It became a centralized framework for controlling environment transitions, narrative progression, material changes, and cinematic events through a single scalable system.


<a id="2026-12-12-中文补充scenecue-与现有梦境蓝图的区别"></a>

## 2026-12-12 Chinese supplement: SceneCue versus the existing dream Blueprints

[Read the complete production and plugin retrospective](records/project/2026-12-12-classroom-dream-retrospective/README.md). The preceding sections describe the repository’s existing Blueprint Manager, material, and Sequencer work; they should not be treated directly as evidence of the SceneCue C++ plugin implementation or the parent class of BP_Lighting_Dream. The new retrospective separately records Cue channel timing, limited Preview/Restore, the included SkyRig, and the WorldLook comparison. Neither uploaded plugin package contains personal uasset/umap files. The specific Blueprints, Cues, and bindings behind the currently satisfactory result still need separate archiving.

<a id="2026-12-12-技术补记原蓝图scenecue-与凉亭-hda-分开"></a>

## 2026-12-12 Technical addendum: keep the original Blueprints, SceneCue, and pavilion HDA separate

The complete retrospective from the same day records the comparison of the actual uploaded SceneCue/WorldLook packages and preparations for sharing; see [plugin positioning and source attribution](records/project/2026-12-12-classroom-dream-retrospective/05-sharing-and-attribution.md). The early spoken description “Dream weather Blueprint” in this session cannot replace these specific asset identities, nor does it automatically merge them with this page’s original `BP_DreamTransformManager`.

A separate task concerns [pavilion HDA packaging](records/houdini/2026-12-11-pavilion-hda/README.md): only source scripts and offline checks have been prepared; there is no actual HDA or UE Bake acceptance yet. SceneCue class loading, a shared ZIP, or a community presentation cannot serve as evidence that this HDA is complete.


<a id="photoshop-to-dream-art"></a>

## Spatial planning and the next refinement of the transformed classroom

[Photoshop collage, corridor reuse, Blender curtain and brighter-light inspection](records/environment/exterior-depth-and-detail/README.md#photoshop-reuse-and-lighting)。My account describes reusing the earlier Dream System while developing normal and transformed views, with fine surface refinement next. The archive is now complete. 211003 and 230903 record the normal and transformed visual states on 8 December, not complete-transition, Blueprint or plugin runtime acceptance.

[![PS10 | Further lighting and colour integration of the normal classroom](../../records/project/2026-12-14-photoshop-reuse-lighting/images/10-preview.webp)](../../records/project/2026-12-14-photoshop-reuse-lighting/images/10-original.png)

**2026-12-08 211003 — Further lighting and colour integration of the normal classroom**

[![PS11 | Overall visual stage of the transformed classroom](../../records/project/2026-12-14-photoshop-reuse-lighting/images/11-preview.webp)](../../records/project/2026-12-14-photoshop-reuse-lighting/images/11-original.png)

**2026-12-08 230903 — Overall visual stage of the transformed classroom**
