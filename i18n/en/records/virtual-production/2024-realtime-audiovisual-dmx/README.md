<!-- language-switch:start -->
<p align="right">
  <a href="README.md"><kbd>English ✓</kbd></a> ·
  <a href="../../../../de/records/virtual-production/2024-realtime-audiovisual-dmx/README.md"><kbd>Deutsch</kbd></a> ·
  <a href="../../../../../records/virtual-production/2024-realtime-audiovisual-dmx/README.md"><kbd>中文</kbd></a>
</p>
<!-- language-switch:end -->

# 2024 | Audiovisual and Lighting Integration: TouchDesigner × Rhino × UE × MagicQ

> Historical graduation project · optional further reading

[![AV12 | 2024-05-03 142213 — Gold light, ramp and figure silhouette](../../../../../records/project/2026-12-14-graduation-audiovisual/images/12-preview.webp)](../../../../../records/project/2026-12-14-graduation-audiovisual/images/12-original.png)

**AV12 | 2024-05-03 142213 — Gold light, ramp and figure silhouette**


[Capabilities](../../../CAPABILITIES.md)


**Period:** April–May 2024 (dated project screenshots). **Category:** independent historical virtual-showcase / spatial lighting case study; separate from the 2026 *Ein Leben Mehr* project and **not** presented as AI-generated art.

**Tools:** TouchDesigner, Rhino 7, Unreal Engine, Datasmith, Unreal DMX; MagicQ as described by the author.

**On this page**

- [Goal](#case-section-1)
- [Pipeline and evidence](#case-section-2)
- [Visual development](#case-section-3)
- [Earlier screenshot grouping](#case-section-4)
- [Relevance to Technical Art](#case-section-5)
- [Still to verify](#case-section-6)
- [Added retrospective: architectural form, visuals and lighting](#case-section-7)

- [Graduation-project retrospective](#graduation-retrospective)
- [Original-image archive](#original-image-archive)

<a id="case-section-1"></a>

## Goal

Explore an immersive audiovisual space through generative particle/branch-like visuals, sculptural geometry, projection-like visual integration and virtual stage lighting. The approach treats light and moving images as part of the architectural composition, not merely content displayed on a screen.

<a id="case-section-2"></a>

## Pipeline and evidence

| Area | Tool | Supported observations |
| --- | --- | --- |
| Generative visuals | TouchDesigner | Node networks including Noise, Threshold, Math and Point Transform; dense, branching orange/yellow particles. |
| Spatial modelling | Rhino 7 | Curved ribbon-like geometry and a Datasmith Rhino–Unreal workflow visible in the screenshots. |
| Spatial visualization | Unreal Engine | Truss structures, suspended wireframe forms, warm projected-looking media, cool blue and red scenes. |
| Media | UE Media Player | Media source / MP4 preview visible. This does not prove a live TouchDesigner video connection. |
| Virtual stage lighting | UE DMX | Fixture Patch with universes and WashLED / Pyro fixtures visible. |
| Lighting control | MagicQ | Author reports integrating MagicQ, but screenshots do not establish protocol, direction or synchronization. |
| Timeline | UE Sequencer | Sequencer-related UI visible; coordinated timecode with MagicQ remains unverified. |

```text
TouchDesigner → visual assets/media → Unreal Engine visual staging
Rhino 7 ──Datasmith───────────→ Unreal Engine spatial geometry
MagicQ ⇄ [connection not yet documented] ⇄ UE DMX / fixture setup
```

This is an **architectural overview**, not a verified wiring or protocol diagram. No claim is made about tested Art-Net/sACN, real physical fixtures, audio reactivity, performance or real-time frame synchronization.

<a id="case-section-3"></a>

## Visual development

- **Generative visual language:** particle-like and branching patterns generated and modified in TouchDesigner.
- **Sculptural spatial design:** Rhino forms translated into an Unreal environment, combined with trusses, suspended structures and depth.
- **Lighting and projection composition:** cool haze, violet wireframes, red/orange scenes, and warm imagery against architectural surfaces.
- **DMX configuration:** fixture addressing and virtual stage setup evidenced by UE editor screenshots.

<a id="case-section-4"></a>

## Earlier screenshot grouping

1. **Hero / 2024-05-02:** large amber-lit installation with figure for scale and projected-looking imagery.
2. **Cool/warm spatial states / 2024-04:** purple wireframe rig and red/orange wireframe sphere.
3. **TouchDesigner / 2024-04-04 and 04-14:** node networks and particle visualization.
4. **Rhino + Datasmith / 2024-04-11:** geometry and integration context.
5. **UE Media / 2024-04-16:** MP4/media player.
6. **UE DMX / 2024-04-25 and 04-29:** fixture patches and lighting setup.
7. **Projection scene / 2024-04-29:** bright generative content across the architectural surface.

The complete archive is now supplied: 27 originals and shared previews are included in section 9. The seven entries above preserve earlier groupings, not a count of individual source images. No substitute images are used.

<a id="case-section-5"></a>

## Relevance to Technical Art

This 2024 project demonstrates early cross-application thinking across spatial design, generative media and virtual lighting. It is distinct from later procedural game-environment work while showing a consistent interest in making technology serve a visual concept.

<a id="case-section-6"></a>

## Still to verify

MagicQ protocol and direction, live vs prerecorded TD media, trigger/timecode logic, physical vs virtual projection setup, final video, performance metrics, and precise production ownership. All are intentionally left unclaimed.

<a id="author-retrospective-update"></a>

<a id="case-section-7"></a>

## Added retrospective: architectural form, visuals and lighting

This early experiment did not use Houdini. In my current account, the core was **Unreal Engine, TouchDesigner and MagicQ working together, with spatial forms made in Rhino**. I originally wanted to explore parametric generation in Rhino but was still learning; this was an experiment, not an established production tool.

My reference to “Thiessen polygons” means Voronoi forms. I made the relevant geometry in Rhino and brought it into UE. These and the previously described ribbon studies belong to the form exploration. The earlier six images did not show Rhino generation nodes. The newly supplied 162832 explicitly shows Grasshopper; section 8 updates this evidence without claiming a recovered runnable definition.

TouchDesigner produced the particle/line visuals. According to my recollection, I brought the content into UE and projected it onto surfaces using projection lights. Images show warm patterns across walls, columns and the floor, as well as similar content in UE Media Player. They support media integration and a spatial projection effect, without establishing the exact light-material wiring or whether every segment used a live stream. Media, lighting control and geometry should not automatically be described as one continuously synchronized system.

MagicQ participated in fixture numbering and control organization. **Fixture IDs and DMX addresses/universes/channel ranges are related but distinct.** MagicQ is more than a numbering tool. The UE image visibly contains a DMX Library, Fixture Patch, Local Universe, Starting Channel, washlight entries and BP_WashLED actors. Protocol, direction, console settings and synchronization were not fully recorded.

### The six images in this message

| Image | Visible content | Scope |
| --- | --- | --- |
| 1 | Gold/orange particle/line visual and TouchDesigner network | Generative process; no proof of timing or audio response |
| 2 | Point Transform, Noise, Threshold, Math and white point-like forms | Node/parameter exploration; TouchDesigner 2023.11600 and system date 2024-04-04 are visible |
| 3 | Red space, trusses, polygonal structure and suspended wire spheres | Spatial and lighting composition; not an attribution of every mesh to Rhino |
| 4 | Warm visual on a large wall, columns and floor reflections | Relationship between media and architectural surfaces |
| 5 | UE scene and Media Player with gold visual content | Media integration, not proof of a live TD stream |
| 6 | UE DMX Fixture Patch, entries and BP_WashLED actors | Virtual fixture/address organization, not a physical-lamp test |

The seven image slots in the earlier catalogue are groupings of earlier material, not seven individual originals in this message. The six earlier chat images are now archived: table rows 1–6 map to AV05, AV06, AV01, AV02, AV03 and AV04 respectively.

This case belongs to my **lighting and audiovisual-system integration** research, separate from the later game-environment and Houdini work. Its contribution is the early exploration of architectural form, generative media, projection and fixture control together.


<a id="graduation-retrospective"></a>

## 8. Graduation-project retrospective: early procedural work and surviving evidence

This was my university graduation project, retained as an optional historical case study. In my account I learned modeling, node-based visuals, early Blueprints, lighting and materials independently without AI assistance, then combined them. It is not an early version of the later Houdini classroom project.

The recovered **2024-05-02 162832** shows a Grasshopper network with parameters, connections and geometry operations. It establishes that my early procedural interest had already become practical Rhino/Grasshopper exploration. Coordinates, radii, counts, curve/extrusion and Pipe-related components are visible; without the definition file, it is not a certified runnable or reusable tool. My later preference for Houdini's organization does not erase this earlier work.

**2024-05-05 094250** is a spatial white-model/polygonal-form study, not a Rhino editing screenshot. **2024-05-03 161409** records gold light, truss/wire structures and reflective surfaces. Other images explore warm/cool states, fragmented or mosaic-like visuals, spots, linear beams and what I described as “holographic projection.” This records virtual visual experiments, not verified physical holographic equipment.

142006 shows BP_MovingMirror's Event Graph and a DMX Component update node, documenting early Blueprint/fixture-logic exploration. A fog material and another translucent/emissive material graph also survive. They are distinct from today's Dream System and cannot reconstruct complete Blueprint behavior from stills.

Hardware limitations led me to preserve the effect mainly through screen recording rather than the intended high-quality offline render. I can no longer locate the original project. These screenshots support a retrospective, not promises of rerunning, re-rendering or performance tests; stronger present hardware does not replace the missing project and dependencies.

<a id="original-image-archive"></a>

## 9. Original-image archive and reading groups

All 27 originals are retained with shared lightweight previews; click for the original PNG. They are grouped by content before later curation. The six earlier chat images now have explicit source-file matches, preserving correspondence despite filename changes.

### A. Rhino/Grasshopper, white model and early Blueprints

[![AV09 | 2024-05-02 162832 — Grasshopper parametric geometry network](../../../../../records/project/2026-12-14-graduation-audiovisual/images/09-preview.webp)](../../../../../records/project/2026-12-14-graduation-audiovisual/images/09-original.png)

**AV09 | 2024-05-02 162832 — Grasshopper parametric geometry network**

<details>
<summary>More process images · 3</summary>

[![AV19 | 2024-05-05 094250 — 094250: spatial white model and polygonal form](../../../../../records/project/2026-12-14-graduation-audiovisual/images/19-preview.webp)](../../../../../records/project/2026-12-14-graduation-audiovisual/images/19-original.png)

**AV19 | 2024-05-05 094250 — 094250: spatial white model and polygonal form**

[![AV07 | 2024-05-02 140851 — Colour-block inspection of spatial surfaces](../../../../../records/project/2026-12-14-graduation-audiovisual/images/07-preview.webp)](../../../../../records/project/2026-12-14-graduation-audiovisual/images/07-original.png)

**AV07 | 2024-05-02 140851 — Colour-block inspection of spatial surfaces**

[![AV08 | 2024-05-02 142006 — BP_MovingMirror Blueprint and DMX Component](../../../../../records/project/2026-12-14-graduation-audiovisual/images/08-preview.webp)](../../../../../records/project/2026-12-14-graduation-audiovisual/images/08-original.png)

**AV08 | 2024-05-02 142006 — BP_MovingMirror Blueprint and DMX Component**

</details>

### B. TouchDesigner visual generation

[![AV05 | 下载 (5) — Gold/orange TouchDesigner visual and network](../../../../../records/project/2026-12-14-graduation-audiovisual/images/05-preview.webp)](../../../../../records/project/2026-12-14-graduation-audiovisual/images/05-original.png)

**AV05 | 下载 (5) — Gold/orange TouchDesigner visual and network**

<details>
<summary>More process images · 2</summary>

[![AV06 | 下载 — TouchDesigner point-like form and nodes](../../../../../records/project/2026-12-14-graduation-audiovisual/images/06-preview.webp)](../../../../../records/project/2026-12-14-graduation-audiovisual/images/06-original.png)

**AV06 | 下载 — TouchDesigner point-like form and nodes**

[![AV10 | 2024-05-02 163049 — TouchDesigner particle-visual network](../../../../../records/project/2026-12-14-graduation-audiovisual/images/10-preview.webp)](../../../../../records/project/2026-12-14-graduation-audiovisual/images/10-original.png)

**AV10 | 2024-05-02 163049 — TouchDesigner particle-visual network**

</details>

### C. Media and spatial lighting/colour

[![AV02 | 下载 (2) — Warm generative visual on architectural surfaces](../../../../../records/project/2026-12-14-graduation-audiovisual/images/02-preview.webp)](../../../../../records/project/2026-12-14-graduation-audiovisual/images/02-original.png)

**AV02 | 下载 (2) — Warm generative visual on architectural surfaces**

<details>
<summary>More process images · 6</summary>

[![AV03 | 下载 (3) — UE Media Player and spatial media integration](../../../../../records/project/2026-12-14-graduation-audiovisual/images/03-preview.webp)](../../../../../records/project/2026-12-14-graduation-audiovisual/images/03-original.png)

**AV03 | 下载 (3) — UE Media Player and spatial media integration**

[![AV11 | 2024-05-03 114918 — Warm/cool imagery and figure for scale](../../../../../records/project/2026-12-14-graduation-audiovisual/images/11-preview.webp)](../../../../../records/project/2026-12-14-graduation-audiovisual/images/11-original.png)

**AV11 | 2024-05-03 114918 — Warm/cool imagery and figure for scale**

[![AV12 | 2024-05-03 142213 — Gold light, ramp and figure silhouette](../../../../../records/project/2026-12-14-graduation-audiovisual/images/12-preview.webp)](../../../../../records/project/2026-12-14-graduation-audiovisual/images/12-original.png)

**AV12 | 2024-05-03 142213 — Gold light, ramp and figure silhouette**

[![AV13 | 2024-05-03 153948 — Red/warm space and ground imagery](../../../../../records/project/2026-12-14-graduation-audiovisual/images/13-preview.webp)](../../../../../records/project/2026-12-14-graduation-audiovisual/images/13-original.png)

**AV13 | 2024-05-03 153948 — Red/warm space and ground imagery**

[![AV14 | 2024-05-03 161409 — 161409: gold space and wire structure](../../../../../records/project/2026-12-14-graduation-audiovisual/images/14-preview.webp)](../../../../../records/project/2026-12-14-graduation-audiovisual/images/14-original.png)

**AV14 | 2024-05-03 161409 — 161409: gold space and wire structure**

[![AV15 | 2024-05-03 182842 — Blue-violet fragmented/mosaic-like spatial visual](../../../../../records/project/2026-12-14-graduation-audiovisual/images/15-preview.webp)](../../../../../records/project/2026-12-14-graduation-audiovisual/images/15-original.png)

**AV15 | 2024-05-03 182842 — Blue-violet fragmented/mosaic-like spatial visual**

</details>

### D. Fixtures, beams and patching

[![AV01 | 下载 (1) — Red space and suspended wire spheres](../../../../../records/project/2026-12-14-graduation-audiovisual/images/01-preview.webp)](../../../../../records/project/2026-12-14-graduation-audiovisual/images/01-original.png)

**AV01 | 下载 (1) — Red space and suspended wire spheres**

<details>
<summary>More process images · 6</summary>

[![AV04 | 下载 (4) — UE DMX Fixture Patch and WashLED](../../../../../records/project/2026-12-14-graduation-audiovisual/images/04-preview.webp)](../../../../../records/project/2026-12-14-graduation-audiovisual/images/04-original.png)

**AV04 | 下载 (4) — UE DMX Fixture Patch and WashLED**

[![AV16 | 2024-05-04 014026 — Crossing linear beams in the space](../../../../../records/project/2026-12-14-graduation-audiovisual/images/16-preview.webp)](../../../../../records/project/2026-12-14-graduation-audiovisual/images/16-original.png)

**AV16 | 2024-05-04 014026 — Crossing linear beams in the space**

[![AV17 | 2024-05-04 095534 — Radial beams and spatial background](../../../../../records/project/2026-12-14-graduation-audiovisual/images/17-preview.webp)](../../../../../records/project/2026-12-14-graduation-audiovisual/images/17-original.png)

**AV17 | 2024-05-04 095534 — Radial beams and spatial background**

[![AV18 | 2024-05-04 160703 — Intersecting beams and reflective surfaces](../../../../../records/project/2026-12-14-graduation-audiovisual/images/18-preview.webp)](../../../../../records/project/2026-12-14-graduation-audiovisual/images/18-original.png)

**AV18 | 2024-05-04 160703 — Intersecting beams and reflective surfaces**

[![AV20 | 2024-05-10 213158 — Green and warm-white linear-light experiment](../../../../../records/project/2026-12-14-graduation-audiovisual/images/20-preview.webp)](../../../../../records/project/2026-12-14-graduation-audiovisual/images/20-original.png)

**AV20 | 2024-05-10 213158 — Green and warm-white linear-light experiment**

[![AV26 | 2024-05-13 020232 — Cyan spots and visible beams](../../../../../records/project/2026-12-14-graduation-audiovisual/images/26-preview.webp)](../../../../../records/project/2026-12-14-graduation-audiovisual/images/26-original.png)

**AV26 | 2024-05-13 020232 — Cyan spots and visible beams**

</details>

### E. UE material experiments

[![AV22 | 2024-05-11 113918 — fog material graph and translucency settings](../../../../../records/project/2026-12-14-graduation-audiovisual/images/22-preview.webp)](../../../../../records/project/2026-12-14-graduation-audiovisual/images/22-original.png)

**AV22 | 2024-05-11 113918 — fog material graph and translucency settings**

<details>
<summary>More process images · 1</summary>

[![AV24 | 2024-05-11 200004 — UE translucent/emissive material experiment](../../../../../records/project/2026-12-14-graduation-audiovisual/images/24-preview.webp)](../../../../../records/project/2026-12-14-graduation-audiovisual/images/24-original.png)

**AV24 | 2024-05-11 200004 — UE translucent/emissive material experiment**

</details>

### F. Recording and further visual states

[![AV21 | 2024-05-11 095442 — Colour-light state in a recording/video interface](../../../../../records/project/2026-12-14-graduation-audiovisual/images/21-preview.webp)](../../../../../records/project/2026-12-14-graduation-audiovisual/images/21-original.png)

**AV21 | 2024-05-11 095442 — Colour-light state in a recording/video interface**

<details>
<summary>More process images · 3</summary>

[![AV23 | 2024-05-11 140411 — Gold spatial depth and figure for scale](../../../../../records/project/2026-12-14-graduation-audiovisual/images/23-preview.webp)](../../../../../records/project/2026-12-14-graduation-audiovisual/images/23-original.png)

**AV23 | 2024-05-11 140411 — Gold spatial depth and figure for scale**

[![AV25 | 2024-05-12 233533 — Blue-violet volumetric-fragment visual study](../../../../../records/project/2026-12-14-graduation-audiovisual/images/25-preview.webp)](../../../../../records/project/2026-12-14-graduation-audiovisual/images/25-original.png)

**AV25 | 2024-05-12 233533 — Blue-violet volumetric-fragment visual study**

[![AV27 | 2024-05-13 101527 — Pink projection, columns and floor reflections](../../../../../records/project/2026-12-14-graduation-audiovisual/images/27-preview.webp)](../../../../../records/project/2026-12-14-graduation-audiovisual/images/27-original.png)

**AV27 | 2024-05-13 101527 — Pink projection, columns and floor reflections**

</details>

[Source-image manifest and checksums](../../../../../records/project/2026-12-14-graduation-audiovisual/manifest.json)
