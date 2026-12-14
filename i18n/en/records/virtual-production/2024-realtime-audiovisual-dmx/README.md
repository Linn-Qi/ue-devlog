<!-- language-switch:start -->
<p align="right">
  <a href="README.md"><kbd>English ✓</kbd></a> ·
  <a href="../../../../de/records/virtual-production/2024-realtime-audiovisual-dmx/README.md"><kbd>Deutsch</kbd></a> ·
  <a href="../../../../../records/virtual-production/2024-realtime-audiovisual-dmx/README.md"><kbd>中文</kbd></a>
</p>
<!-- language-switch:end -->

# 2024 | Audiovisual and Lighting Integration: TouchDesigner × Rhino × UE × MagicQ

[Capabilities](../../../CAPABILITIES.md)


**Period:** April–May 2024 (dated project screenshots). **Category:** independent historical virtual-showcase / spatial lighting case study; separate from the 2026 *Ein Leben Mehr* project and **not** presented as AI-generated art.

**Tools:** TouchDesigner, Rhino 7, Unreal Engine, Datasmith, Unreal DMX; MagicQ as described by the author.

**On this page**

- [Goal](#case-section-1)
- [Pipeline and evidence](#case-section-2)
- [Visual development](#case-section-3)
- [Original screenshot sequence (image uploads pending)](#case-section-4)
- [Relevance to Technical Art](#case-section-5)
- [Still to verify](#case-section-6)
- [Added retrospective: architectural form, visuals and lighting](#case-section-7)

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

## Original screenshot sequence (image uploads pending)

1. **Hero / 2024-05-02:** large amber-lit installation with figure for scale and projected-looking imagery.
2. **Cool/warm spatial states / 2024-04:** purple wireframe rig and red/orange wireframe sphere.
3. **TouchDesigner / 2024-04-04 and 04-14:** node networks and particle visualization.
4. **Rhino + Datasmith / 2024-04-11:** geometry and integration context.
5. **UE Media / 2024-04-16:** MP4/media player.
6. **UE DMX / 2024-04-25 and 04-29:** fixture patches and lighting setup.
7. **Projection scene / 2024-04-29:** bright generative content across the architectural surface.

The source screenshots were supplied in the conversation but **have not been uploaded to the repository**; no substitute or stock images are used.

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

My reference to “Thiessen polygons” means Voronoi forms. I made the relevant geometry in Rhino and brought it into UE. These and the previously described ribbon studies belong to the form exploration. The six images in this message do not show Rhino generation nodes or parameters, so Grasshopper, a particular algorithm or an automated geometry pipeline cannot be inferred.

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

The seven image slots in the earlier catalogue are groupings of earlier material, not seven individual originals in this message. The six chat images are visually reviewed here; readable source files are still needed for repository image upload. Chat display images, placeholders and generated illustrations are not represented as uploaded originals.

This case belongs to my **lighting and audiovisual-system integration** research, separate from the later game-environment and Houdini work. Its contribution is the early exploration of architectural form, generative media, projection and fixture control together.
