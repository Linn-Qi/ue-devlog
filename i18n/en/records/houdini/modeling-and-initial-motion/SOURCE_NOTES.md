<!-- language-switch:start -->
<p align="right">
  <a href="README.md"><kbd>English ✓</kbd></a> ·
  <a href="../../../../de/records/houdini/modeling-and-initial-motion/README.md"><kbd>Deutsch</kbd></a> ·
  <a href="../../../../../records/houdini/modeling-and-initial-motion/README.md"><kbd>中文</kbd></a>
</p>
<!-- language-switch:end -->

# Modeling and Initial Motion

<!-- layout:v1:start -->
[Process overview](../../project/classroom-process-guide/README.md) · [UV and material troubleshooting →](../uv-and-material-workflow/README.md)
<!-- layout:v1:end -->


Updated: 2026-12-14. Sources: my account in this conversation, earlier production records, and process images extracted from Word. Production spans several stages; this chapter is organized by topic, not by the date of documentation.

The work began with procedural desks/chairs and room blockouts, then connected parameter exposure, Houdini Engine, random motion, room deformation, and cache import. Its central question is **how model structure, part identity, UVs, and motion affect later changes**.

I defined the production goals, built the early manual node experiments, made parameter and visual decisions, and checked results in Houdini and UE. Codex subsequently assisted with Python, Attribute Wrangle, and node-connection code, with corrections driven by my feedback. Coding assistance does not replace those production decisions or mean that every attempt was validated.

[Back to Houdini topics](../../../Houdini.md) · [All 29 original images](../../project/2026-12-14-word-process-images/README.md)


<!-- layout:v1:start -->
<a id="layout-section-1"></a>
<!-- layout:v1:end -->

## Chapter navigation

- [HDA naming, parameters, and sessions](#asset-packaging)
- [Desk/chair height and stable identity](#desk-height)
- [Surfaces, face orientation, and Boolean openings](#curves)
- [Preview strategy and random motion](#preview)
- [Geometry Cache, timing, and asset updates](#animation)
- [Subdivision, UVs, and data size](#uv)
- [Books and paper extensions](#props)
- [Early effects experiment and stop decision](#early-effects-experiment)
- [Next production sequence and current scope](#next-time)

<a id="asset-packaging"></a>


<!-- layout:v1:start -->
<a id="layout-section-2"></a>
<!-- layout:v1:end -->

## 1. HDA packaging: establish names and the parameter interface first

During asset creation, Internal Name/namespace settings included a name associated with the local machine environment. In the configuration I used, I needed to disable the namespace option that was checked by default. I referred to it as **“Add Branch to Namespace”**; the exact label should be checked in that version's interface. This records one configuration experience, not a universal rule to disable namespaces for every HDA.

To make the asset adjustable in UE, I promoted the required parameters and configured their ranges. Future interfaces should distinguish slider ranges from enforced limits. If a door's width must not exceed its wall's width, that relationship needs an explicit constraint rather than only a display range. This is a design recommendation, not a claim that the old asset already implements it.

![IMG001 | HDA creation dialog and asset node](../../../../../records/project/2026-12-14-word-process-images/images/img001-3fa0a2d7d7e8.png)

**IMG001｜HDA creation dialog and asset node**


<!-- layout:v1:start -->
<details>
<summary>More process images · 1 images · expand</summary>
<!-- layout:v1:end -->

![IMG008 | Interface editing for Houdini door-control parameters](../../../../../records/project/2026-12-14-word-process-images/images/img008-afd872934cfb.png)

**IMG008｜Interface editing for Houdini door-control parameters**

<!-- layout:v1:start -->
</details>
<!-- layout:v1:end -->


<a id="session"></a>


<!-- layout:v1:start -->
<a id="layout-section-3"></a>
<!-- layout:v1:end -->

## 2. Houdini Engine and sessions: check versions before reconnecting

This workflow used **Houdini Engine** in UE. I did not enable additional plugins such as Houdini FX LiveLink for this route; other projects may use them.

Session connectivity depends on a compatible Houdini, UE, and plugin combination. Recreating/restarting a session sometimes restored a failed connection, and changing versions required checking configuration again. My account mentions green and orange buttons, but no close-up establishes their exact functions, so the procedure is not specified by button color. Record versions, connection state, and logs, then use the session controls appropriate to that version.

![IMG007 | Houdini-related entries in the UE plugin list](../../../../../records/project/2026-12-14-word-process-images/images/img007-94f58b8570a1.png)

**IMG007｜Houdini-related entries in the UE plugin list**


<!-- layout:v1:start -->
<details>
<summary>More process images · 1 images · expand</summary>
<!-- layout:v1:end -->

[![IMG021 | UE Message Log: diagnostic interface](../../../../../assets/previews/site/d4fbeb8ba3670f74.webp)](https://github.com/Linn-Qi/ue-devlog/blob/main/records/project/2026-12-14-word-process-images/images/img021-0c3d95b593e4.png?raw=true)

**IMG021｜UE Message Log: diagnostic interface**

<!-- layout:v1:start -->
</details>
<!-- layout:v1:end -->


<a id="desk-height"></a>


<!-- layout:v1:start -->
<a id="layout-section-4"></a>
<!-- layout:v1:end -->

## 3. First procedural desk/chair version: random height and separated components

One core feature was random height. Distribution points drove desk/chair sets, while the upper and lower desk components were separated so that the upper part could move relative to the lower structure. Results could be previewed in Houdini. This describes that stage's design, not an assertion that every image shows the same height settings.

I mentioned two systems. The two developed in this account are **random height control** and the later **random flying/deconstruction motion**, so they are organized that way here.

[![IMG019 | Desk/chair distribution and generation network in Houdini](../../../../../assets/previews/site/885eea21e7c5826a.webp)](https://github.com/Linn-Qi/ue-devlog/blob/main/records/project/2026-12-14-word-process-images/images/img019-bac0e5877f92.png?raw=true)

**IMG019｜Desk/chair distribution and generation network in Houdini**


<!-- layout:v1:start -->
<details>
<summary>More process images · 1 images · expand</summary>
<!-- layout:v1:end -->

[![IMG022 | Desk/chair scatter with parameters and nodes](../../../../../assets/previews/site/b3f7b1cf7981a403.webp)](https://github.com/Linn-Qi/ue-devlog/blob/main/records/project/2026-12-14-word-process-images/images/img022-a13485d2e858.png?raw=true)

**IMG022｜Desk/chair scatter with parameters and nodes**

<!-- layout:v1:start -->
</details>
<!-- layout:v1:end -->


### Establish part identity before local edits

Distribution/template points and the thousands of mesh points inside each desk/chair belong to different levels. Changes to point order, geometry, or merged wood/metal branches can invalidate the meaning of old point numbers and identifiers. A local Edit may work initially, then select something else after an upstream change.

I had assigned identifiers to wood and metal separately. After merging, selections or correspondences became confused, and I observed broken geometry. The cause was not reproduced in this round, so a specific attribute conflict is not asserted.

Future designs should distinguish **instance identity, part identity, and material classification**, checking for collisions before merging. Prefer stable identifiers, named groups, and upstream parameters over temporary point numbers. Likewise, the earlier advice to use fewer Transform nodes means reducing overlapping accumulated adjustments, not prohibiting ordinary Transform nodes.


<!-- layout:v1:start -->
<details>
<summary>More process images · 1 images · expand</summary>
<!-- layout:v1:end -->

[![IMG005 | Desk/chair array and attribute table in Houdini](../../../../../assets/previews/site/02220f54fe6225ab.webp)](https://github.com/Linn-Qi/ue-devlog/blob/main/records/project/2026-12-14-word-process-images/images/img005-63b63d50dc67.png?raw=true)

**IMG005｜Desk/chair array and attribute table in Houdini**

<!-- layout:v1:start -->
</details>
<!-- layout:v1:end -->


<a id="curves"></a>


<!-- layout:v1:start -->
<a id="layout-section-5"></a>
<!-- layout:v1:end -->

## 4. Surfaces and orientation: UE surface support was not the problem

Some chair faces displayed incorrectly in UE. I initially suspected the program or surface compatibility, then found that the relevant faces were reversed. **Surfaces modeled in Houdini can be used in UE; this incident required checking the source geometry.**

My experience of the modeling methods was mixed: repeated subdivision of a square mesh made density and structure harder to manage; my Curve workflow made precise length control awkward; and Bevel did not produce the industrial form I wanted. Compared with Blender/Rhino, I found this direct editing less convenient at that time, while Houdini offered continued parametric adjustment. These are personal production observations, not universal limitations of those tools. I ultimately produced an acceptable surface with room for improvement.

**Reverse changes polygon winding; Pack packages geometry.** Reverse faces at a stage where the internal polygons are accessible, and check normals and transforms. Pack does not automatically fix normals or remove triangles.

[![IMG006 | Low-angle chair and desk-leg inspection in UE](../../../../../assets/previews/site/384d8e56b4637e19.webp)](https://github.com/Linn-Qi/ue-devlog/blob/main/records/project/2026-12-14-word-process-images/images/img006-925643f653b3.png?raw=true)

**IMG006｜Low-angle chair and desk-leg inspection in UE**

<a id="boolean"></a>


<!-- layout:v1:start -->
<a id="layout-section-6"></a>
<!-- layout:v1:end -->

## 5. Wall blockouts: Boolean openings need a plan for doors and windows

My process starts with a blockout to establish lighting and opening positions. I first connected Boolean nodes manually, then asked Codex to generate code and node connections based on those experiments. Red/blue wall segments visualize that stage.

After cutting an opening, a new question emerged: should a door/window be placed manually or driven by the opening? I would retain this blockout approach, but define opening data and attachment interfaces earlier, allowing doors, frames, and placeholder blocks to share positions and dimensions instead of maintaining two separate placement systems.

![IMG010 | Color-coded wall segments](../../../../../records/project/2026-12-14-word-process-images/images/img010-f4d12a073dde.png)

**IMG010｜Color-coded wall segments**


<!-- layout:v1:start -->
<details>
<summary>More process images · 2 images · expand</summary>
<!-- layout:v1:end -->

![IMG012 | Door element and separated wall segments](../../../../../records/project/2026-12-14-word-process-images/images/img012-b8dfb64bd1e0.png)

**IMG012｜Door element and separated wall segments**
[![IMG015 | Window openings and parameter-editing interface](../../../../../assets/previews/site/8ed64082be66ea62.webp)](https://github.com/Linn-Qi/ue-devlog/blob/main/records/project/2026-12-14-word-process-images/images/img015-555e6f960da4.png?raw=true)

**IMG015｜Window openings and parameter-editing interface**

<!-- layout:v1:start -->
</details>
<!-- layout:v1:end -->


In my account, the dark-blue wall and white placeholder displayed successfully in UE at the geometry level. The blocks were used for door/window placement experiments; a single screenshot does not establish every element's final purpose. **UV correctness after Pack had not been checked at that stage.**

I also saw multiple division lines or triangulation across walls. After adding Reverse and Pack, the pink-room example appeared visually improved. Because multiple changes happened together, this does not show that Pack removed triangles. Hidden division lines are not proof of quad topology. Geometry, normals, import triangulation, and viewport display need separate inspection.


<!-- layout:v1:start -->
<details>
<summary>More process images · 2 images · expand</summary>
<!-- layout:v1:end -->

[![IMG014 | Wall and desk/chair scene preview in UE](../../../../../assets/previews/site/ed650c6d19abb12e.webp)](https://github.com/Linn-Qi/ue-devlog/blob/main/records/project/2026-12-14-word-process-images/images/img014-acc6c828b42b.png?raw=true)

**IMG014｜Wall and desk/chair scene preview in UE**
![IMG017 | Room asset and parameter panel in UE](../../../../../records/project/2026-12-14-word-process-images/images/img017-a851ea47f401.png)

**IMG017｜Room asset and parameter panel in UE**

<!-- layout:v1:start -->
</details>
<!-- layout:v1:end -->


<a id="preview"></a>


<!-- layout:v1:start -->
<a id="layout-section-7"></a>
<!-- layout:v1:end -->

## 6. Preview strategy: adjust motion mainly in Houdini

I tried or considered real-time Houdini–UE preview, but simultaneous evaluation was costly and produced severe stalls. For this environment-animation workflow, I chose to **adjust and review motion mainly in Houdini, then export and verify in UE**, rather than require continuous synchronization. I also favor updates when needed over constant synchronization with applications such as Painter.

For comparison, match camera position, orientation, focal length, aspect ratio, and scene scale as closely as possible. This helps evaluate motion composition, but does not replace engine-side material, lighting, or performance checks. No bandwidth, CPU, GPU, or memory measurements were taken in this round, so a specific hidden bug is not established as the cause of the stalls.

[![IMG004 | UE scene alongside the Houdini desk/chair window](../../../../../assets/previews/site/5166a20b657281de.webp)](https://github.com/Linn-Qi/ue-devlog/blob/main/records/project/2026-12-14-word-process-images/images/img004-804682c2252b.png?raw=true)

**IMG004｜UE scene alongside the Houdini desk/chair window**

<a id="animation"></a>


<!-- layout:v1:start -->
<a id="layout-section-8"></a>
<!-- layout:v1:end -->

## 7. Random flying motion: define timing and control responsibilities

For later flying/deconstruction experiments, Codex assisted with Attribute Wrangle/motion-calculation code, and I adjusted and evaluated the visual result. I described it as motion based on physical rules; without solver records, it should not be equated with a validated rigid-body physics system.

I also tried adjustable controls, such as making desks fly higher or chairs travel farther. Mixed manual and automatic adjustments produced an apparent timing/frame-rate mismatch. That observation does not prove the approaches are incompatible. Future work should establish scene FPS, time steps, motion drivers, cache sampling, and playback rate, avoiding duplicate control of the same motion.

My priority is **procedural control for large-scale environment motion, with a few explicit controls for important objects**. Once reviewed, save parameters and a version, then cache the result to reduce repeated downstream point edits. This does not mean procedural motion can never be revised or that every object must be fully automatic.

[![IMG024 | Desk/chair and room deformation preview in Houdini](../../../../../assets/previews/site/7f33685e516607c8.webp)](https://github.com/Linn-Qi/ue-devlog/blob/main/records/project/2026-12-14-word-process-images/images/img024-daf247766cf7.png?raw=true)

**IMG024｜Desk/chair and room deformation preview in Houdini**


<!-- layout:v1:start -->
<details>
<summary>More process images · 2 images · expand</summary>
<!-- layout:v1:end -->

[![IMG023 | Deconstructed classroom under warm lighting](../../../../../assets/previews/site/ea9557d0fc2ad025.webp)](https://github.com/Linn-Qi/ue-devlog/blob/main/records/project/2026-12-14-word-process-images/images/img023-08437cd11245.png?raw=true)

**IMG023｜Deconstructed classroom under warm lighting**
[![IMG027 | Floating elements and classroom view in warm light](../../../../../assets/previews/site/b895e7a1d2505c13.webp)](https://github.com/Linn-Qi/ue-devlog/blob/main/records/project/2026-12-14-word-process-images/images/img027-3bda865cbdc7.png?raw=true)

**IMG027｜Floating elements and classroom view in warm light**

<!-- layout:v1:start -->
</details>
<!-- layout:v1:end -->


### Cache import does not complete gameplay integration

I imported through the Geometry Cache route, checked fixed sampling/playback timing, and controlled the geometry animation through **Sequencer**. Import options depend on format and version; one checkbox is not a universal requirement for every format.

For the cache workflow described here, **complete Gameplay Blueprint, collision, and physics-interaction integration remains unfinished**. Geometry playback does not demonstrate those systems. Existing UI or dream-manager work does not automatically prove that this cache is connected to it.

### Updating files: stable names plus the correct update route

I retain the base name `space4` to maintain correspondence with the existing asset, particularly in UE. If the folder changes, explicitly update the source path or select a new import source; the same name alone does not guarantee replacement.

Substance Painter allows selecting a replacement mesh through project mesh-update settings, but material sets, UVs, and existing paint still need checking. UE reimport, Geometry Cache updates, and Houdini Engine Recook/Bake are distinct operations. Confirm which route is being used. See the [earlier desk/chair lessons](../2026-12-12-deskchair-production-lessons/README.md).

<a id="uv"></a>


<!-- layout:v1:start -->
<a id="layout-section-9"></a>
<!-- layout:v1:end -->

## 8. Wall bending, subdivision, and UVs: design the deformation structure early

I experimented with curve/deformation controls to bend walls. Insufficient segmentation produced broken-looking or discontinuous deformation, so I added subdivision. Broad subdivision also increased density in parts that did not need it, raising evaluation, cache, and export costs.

I reported chair animation files of about **2 GB** and room animation files of about **4 GB**. These are recollections of different historical outputs, not new measurements or figures to add together as the current release size. Aggressive reduction damaged silhouettes and components, making chairs look broken. A satisfactory overall balance between size and visual quality has not yet been demonstrated.

[![IMG025 | Room-structure bending preview in Houdini](../../../../../assets/previews/site/eec3d62f126c2a22.webp)](https://github.com/Linn-Qi/ue-devlog/blob/main/records/project/2026-12-14-word-process-images/images/img025-e470871bcb81.png?raw=true)

**IMG025｜Room-structure bending preview in Houdini**

An early chain repeatedly unwrapped UVs during animation, adding substantial computation and complicating reference relationships. **Later records describe the improved rest-reference UV-to-animation method**; see the [historical UV/animation record](../../../Houdini.md#room-uv-animation-20261125). Repeated unwrapping should not be described as the only method still in use, nor does that improvement establish success for every later topology change.

My main lesson is: **do not append Subdivide indiscriminately to a finished asset without a topology, UV, and data budget.** For this visual experiment, I accepted achieving the intended image; for future work, I do not want to rely on dense whole-room geometry caches. Planned deformation segments, selective density, low-density references, and alternative representations such as instance transforms, skeletal motion, or vertex animation are candidates for future comparison, not replacements already implemented here.

A method suitable for a short visual test is not automatically suitable for a real-time game or VR. VR still requires device, frame-time, and interaction validation.

<a id="props"></a>


<!-- layout:v1:start -->
<a id="layout-section-10"></a>
<!-- layout:v1:end -->

## 9. Extensions: lighting, books, paper, and motion relationships

After importing the room and desks/chairs into UE, I added lighting and used code to expand book/paper systems and some book animation. The later node views show branches organizing assets and the environment-motion experiments.

[![IMG003 | Daylit classroom and desk/chair material preview in UE](../../../../../assets/previews/site/af668f923387a46e.webp)](https://github.com/Linn-Qi/ue-devlog/blob/main/records/project/2026-12-14-word-process-images/images/img003-a917a2521207.png?raw=true)

**IMG003｜Daylit classroom and desk/chair material preview in UE**


<!-- layout:v1:start -->
<details>
<summary>More process images · 2 images · expand</summary>
<!-- layout:v1:end -->

[![IMG028 | Desktop props, desk/chair layout, and node organization](../../../../../assets/previews/site/8a56f9d04cd204c5.webp)](https://github.com/Linn-Qi/ue-devlog/blob/main/records/project/2026-12-14-word-process-images/images/img028-0fd89ffece63.png?raw=true)

**IMG028｜Desktop props, desk/chair layout, and node organization**
[![IMG029 | Classroom assets and organized node network](../../../../../assets/previews/site/329b4e9d0da07885.webp)](https://github.com/Linn-Qi/ue-devlog/blob/main/records/project/2026-12-14-word-process-images/images/img029-60c3849a49d3.png?raw=true)

**IMG029｜Classroom assets and organized node network**

<!-- layout:v1:start -->
</details>
<!-- layout:v1:end -->


Further details belong in prop generation, attachment/motion, and UV/material topics. The existing [dual-Stash rigid-follow](../2026-12-09-rigid-follow-stash/README.md) and [desktop book-stack randomization](../2026-12-09-desktop-books-random/README.md) records contain scoped results. They do not establish success for the later desk/chair Boolean UV or 120 imported-prop repairs, which retain their unfinished/stopped status.

<a id="early-effects-experiment"></a>


<!-- layout:v1:start -->
<a id="layout-section-11"></a>
<!-- layout:v1:end -->

## Supplementary experiment | Procedural cloud-like and connected forms: stopped after two days

This batch contains 9 source files and 8 distinct images. All source mappings are retained without quality-based selection. Lightweight previews link to full-resolution originals.

During early exploration, I used Houdini nodes to investigate procedural effects for the dream environment: surrounding, flowing, or interwoven forms within the classroom. About two days produced several shape studies and scene tests, but the approach was not used in the final selected solution.

### Starting from my painted composition, not an AI-defined direction

The first image I supplied is my first formal painted composition study for this exploration. Tilted furniture, large warm/cool color areas, and a bright region organize the dream-classroom image. An external painting reference is visible at the upper right; its source still needs attribution and it is not part of my original authorship.

[![FX05 | My first formal painted composition study; an external painting reference appears at the upper right.](../../../../../records/houdini/modeling-and-initial-motion/images/effects/05-preview.webp)](../../../../../records/houdini/modeling-and-initial-motion/images/effects/05-original.png)

**FX05｜My first formal painted composition study; an external painting reference appears at the upper right.**


I wanted particle/cloud-like forms to realize that composition. I did not choose Niagara because the particle scale, distribution, and motion in the approaches I encountered or tried did not meet my intent. I also considered the Blueprint approach available to me unsuitable for my iteration needs. These were personal project decisions, not evidence that Niagara cannot make large cloud forms or that Blueprints are inherently inefficient.

I therefore explored irregular polygonal/organic forms in Houdini. Some static or close-up shapes worked visually, but motion looked unnatural and fell short of the target. Long computations and severe stalls compounded this problem, and the route stopped at shape prototypes and scene tests. About two days of research did not produce an adopted final effect. I considered the workstation at its practical limit, but the spoken hardware description is ambiguous; no GPU model, VRAM, or RAM capacity is inferred.

### AI reference workflow: describe, compare, then make my own adjustments

I establish my own composition and intent first, then describe the effect and use AI for analysis and generated visual references. I compare those images and adjust my art direction, much as artists collect visual material from Pinterest or other sources. Selection, modification, and scene production remain my responsibility.

The reusable sequence is **my study/goal → description and analysis → AI-generated references → my evaluation and choices → Houdini/UE experiments → continue or stop based on visual and practical results**.


<!-- layout:v1:start -->
<details>
<summary>More process images · 1 images · expand</summary>
<!-- layout:v1:end -->

[![FX04 | AI-generated visual reference collage, not my painting or a UE implementation. 下载 (4).png and 下载 (8).png are identical.](../../../../../records/houdini/modeling-and-initial-motion/images/effects/04-preview.webp)](../../../../../records/houdini/modeling-and-initial-motion/images/effects/04-original.png)

**FX04｜AI-generated visual reference collage, not my painting or a UE implementation. 下载 (4).png and 下载 (8).png are identical.**

<!-- layout:v1:start -->
</details>
<!-- layout:v1:end -->


This update confirms that the earlier multi-view cloud collage was AI-generated. It must be labeled as an AI reference, not my painting, a final UE render, or an implemented animated effect. It illustrates intended spatial distribution, color, and form. The newer UE screenshots also show material tests and a proxy-to-static-mesh processing dialog. A displayed 100% progress value alone does not establish editor recovery or completed animation/performance checks.


<!-- layout:v1:start -->
<details>
<summary>More process images · 2 images · expand</summary>
<!-- layout:v1:end -->

[![FX06 | Material and scene test of organic forms in UE.](../../../../../records/houdini/modeling-and-initial-motion/images/effects/06-preview.webp)](../../../../../records/houdini/modeling-and-initial-motion/images/effects/06-original.png)

**FX06｜Material and scene test of organic forms in UE.**

[![FX07 | Houdini Engine proxy-to-static-mesh processing dialog; 100% progress does not certify complete validation.](../../../../../records/houdini/modeling-and-initial-motion/images/effects/07-preview.webp)](../../../../../records/houdini/modeling-and-initial-motion/images/effects/07-original.png)

**FX07｜Houdini Engine proxy-to-static-mesh processing dialog; 100% progress does not certify complete validation.**

<!-- layout:v1:start -->
</details>
<!-- layout:v1:end -->


### Methods and visible results

The supplied screenshots show several experimental branches, not a single fully validated pipeline:

- Spheres copied to points, followed by VDB conversion, reshaping, smoothing, and conversion back to polygons produced clustered forms. Random selection and shortest-path nodes are also visible.


<!-- layout:v1:start -->
<details>
<summary>More process images · 1 images · expand</summary>
<!-- layout:v1:end -->

[![FX09 | Early sphere-copying, VDB-cluster, and random-selection node experiment.](../../../../../records/houdini/modeling-and-initial-motion/images/effects/09-preview.webp)](../../../../../records/houdini/modeling-and-initial-motion/images/effects/09-original.png)

**FX09｜Early sphere-copying, VDB-cluster, and random-selection node experiment.**

<!-- layout:v1:start -->
</details>
<!-- layout:v1:end -->


- Another branch includes Voronoi, Remesh, noise, and VDB operations, producing colored organic forms.


<!-- layout:v1:start -->
<details>
<summary>More process images · 1 images · expand</summary>
<!-- layout:v1:end -->

[![FX01 | Organic cloud-form and VDB node experiment in Houdini.](../../../../../records/houdini/modeling-and-initial-motion/images/effects/01-preview.webp)](../../../../../records/houdini/modeling-and-initial-motion/images/effects/01-original.png)

**FX01｜Organic cloud-form and VDB node experiment in Houdini.**

<!-- layout:v1:start -->
</details>
<!-- layout:v1:end -->


- A connected-form experiment uses adjacency connections, PolyWire, and VDB nodes to explore net-like or branching structures.


<!-- layout:v1:start -->
<details>
<summary>More process images · 1 images · expand</summary>
<!-- layout:v1:end -->

[![FX03 | Connection, PolyWire, and VDB form experiment in Houdini.](../../../../../records/houdini/modeling-and-initial-motion/images/effects/03-preview.webp)](../../../../../records/houdini/modeling-and-initial-motion/images/effects/03-original.png)

**FX03｜Connection, PolyWire, and VDB form experiment in Houdini.**

<!-- layout:v1:start -->
</details>
<!-- layout:v1:end -->


- UE screenshots show classroom integration tests. One Sequencer view contains a Geometry Cache track named `air1`. This records a test, not validated complete animation, performance, or Gameplay.


<!-- layout:v1:start -->
<details>
<summary>More process images · 1 images · expand</summary>
<!-- layout:v1:end -->

[![FX02 | Classroom/cloud-form test in UE; not the final effect.](../../../../../records/houdini/modeling-and-initial-motion/images/effects/02-preview.webp)](../../../../../records/houdini/modeling-and-initial-motion/images/effects/02-original.png)

**FX02｜Classroom/cloud-form test in UE; not the final effect.**

<!-- layout:v1:start -->
</details>
<!-- layout:v1:end -->


- The final multi-view cloud collage is an AI-generated reference for side forms, a central route, and height layers, not my painting or an implemented result.

### Why I stopped

As geometry and computation grew more complex, my workstation stalled severely, making normal operation and iteration impractical. The experiment **failed to reach a sustainable production workflow or final adoption and was stopped**. Some shapes retained visual value, so the exploration is worth preserving.

I suspected insufficient hardware, but recorded no CPU/GPU, memory, voxel-size, polygon-count, or per-node timing measurements. The supported conclusion is that the approach was impractical to iterate on that workstation with those settings. It does not establish that a hardware upgrade alone would solve it, or that VDB or node count is inherently the problem.

### Lessons for another attempt

Before expanding to an entire classroom, evaluate both appearance and computation on a small sample. A future study could time copying, voxelization, smoothing, remeshing, and caching separately, control voxel/geometry density, and save intermediate results before deciding whether to optimize or change representation. These are proposed next steps, not completed optimizations.

This section documents **visual exploration, a technical experiment, and a stop decision**, not a delivered final effect or validated performance optimization.

<a id="next-time"></a>


<!-- layout:v1:start -->
<a id="layout-section-12"></a>
<!-- layout:v1:end -->

## 10. Sequence for the next production

| Stage | Establish first | Repeated problem to avoid |
| --- | --- | --- |
| Blockout | Wall form, lighting, openings, attachment interfaces | A separate manual placement system after cutting openings |
| Prototype | Upper/lower responsibilities, units, dimensions, surfaces, orientation | Downstream patches hiding source-model problems |
| Identity | Separate stable instance, part, and material identifiers | Identifier collisions and displaced Edit selections after merging |
| Topology/UV | Deformation segments, subdivision scope, UV reference and transfer | Indiscriminate global subdivision and per-frame unwrapping |
| Motion | Timing source, parameters, limited key-object controls | Automatic drivers and manual corrections overwriting each other |
| Engine integration | Versions, session, output type, update route | Treating connection, playback, Bake, and Gameplay as equivalent |
| Delivery | Representative frames, data size, visual and interaction results | Rewriting whole Python Shell installers or claiming full acceptance prematurely |

**Current scope:** production retrospective, matched images, and trilingual documentation. No model was rerun and no nodes, UVs, animation, or UE project were modified. Complete this topic before expanding the other Houdini chapters.
