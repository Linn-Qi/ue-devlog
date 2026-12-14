# 2024 | Real-Time Audiovisual Installation, Spatial Projection & DMX Lighting

[中文原文](https://github.com/Linn-Qi/ue-devlog/blob/main/records/virtual-production/2024-realtime-audiovisual-dmx/README.md) · [Deutsch](https://github.com/Linn-Qi/ue-devlog/blob/main/i18n/de/records/virtual-production/2024-realtime-audiovisual-dmx/README.md)

**Period:** April–May 2024 (dated project screenshots). **Category:** independent historical virtual-showcase / spatial lighting case study; separate from the 2026 *Ein Leben Mehr* project and **not** presented as AI-generated art.

**Tools:** TouchDesigner, Rhino 7, Unreal Engine, Datasmith, Unreal DMX; MagicQ as described by the author.

## Goal

Explore an immersive audiovisual space through generative particle/branch-like visuals, sculptural geometry, projection-like visual integration and virtual stage lighting. The approach treats light and moving images as part of the architectural composition, not merely content displayed on a screen.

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

## Visual development

- **Generative visual language:** particle-like and branching patterns generated and modified in TouchDesigner.
- **Sculptural spatial design:** Rhino forms translated into an Unreal environment, combined with trusses, suspended structures and depth.
- **Lighting and projection composition:** cool haze, violet wireframes, red/orange scenes, and warm imagery against architectural surfaces.
- **DMX configuration:** fixture addressing and virtual stage setup evidenced by UE editor screenshots.

## Original screenshot sequence (image uploads pending)

1. **Hero / 2024-05-02:** large amber-lit installation with figure for scale and projected-looking imagery.
2. **Cool/warm spatial states / 2024-04:** purple wireframe rig and red/orange wireframe sphere.
3. **TouchDesigner / 2024-04-04 and 04-14:** node networks and particle visualization.
4. **Rhino + Datasmith / 2024-04-11:** geometry and integration context.
5. **UE Media / 2024-04-16:** MP4/media player.
6. **UE DMX / 2024-04-25 and 04-29:** fixture patches and lighting setup.
7. **Projection scene / 2024-04-29:** bright generative content across the architectural surface.

The source screenshots were supplied in the conversation but **have not been uploaded to the repository**; no substitute or stock images are used.

## Relevance to Technical Art

This 2024 project demonstrates early cross-application thinking across spatial design, generative media and virtual lighting. It is distinct from later procedural game-environment work while showing a consistent interest in making technology serve a visual concept.

## Still to verify

MagicQ protocol and direction, live vs prerecorded TD media, trigger/timecode logic, physical vs virtual projection setup, final video, performance metrics, and precise production ownership. All are intentionally left unclaimed.
