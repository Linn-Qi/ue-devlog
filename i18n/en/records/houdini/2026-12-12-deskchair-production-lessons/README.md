<!-- language-switch:start -->
<p align="right">
  <a href="README.md"><kbd>English ✓</kbd></a> ·
  <a href="../../../../de/records/houdini/2026-12-12-deskchair-production-lessons/README.md"><kbd>Deutsch</kbd></a> ·
  <a href="../../../../../records/houdini/2026-12-12-deskchair-production-lessons/README.md"><kbd>中文</kbd></a>
</p>
<!-- language-switch:end -->

# Desk/Chair Production and UE Asset Updates: Face Orientation, Transform Nodes, and File Naming

Recorded: 2026-12-12  
Production date: retrospective account; exact date not supplied  
Category: Houdini and procedural assets  
Related topics: environment art, export and asset updates  
Source: my account in this conversation and three process screenshots  
Status: production lessons recorded; no new model, export, Bake, or import test was run in this round

While building desks and chairs in Houdini and using them in UE, I encountered three issues affecting iteration: face orientation, maintainability of the transform chain, and naming during later updates. Building the shape also meant considering how easily it could be checked, edited, and updated.

## 1. Check face orientation before export and use Reverse where needed

While making the chairs, some curved surfaces and intermediate faces appeared reversed after entering UE. Troubleshooting took considerable time.

My practical approach was to return to Houdini, inspect face orientation before output, use **Reverse** on the parts that actually needed it, and check the result again in UE. If the pipeline uses packed geometry, orientation should be corrected at the appropriate geometry-processing stage.

The operations have different roles: **Pack packages geometry; Reverse changes polygon vertex winding/orientation.** Work at a stage where the polygon faces are accessible. Operating only on the outer packed primitive does not necessarily reverse the internal mesh. Check normals against the resulting geometry and recalculate them where necessary.

The lesson is to **address orientation in the source model before output and verify it in UE**. Diagnosis still depends on winding, normals, and transforms; this is not a rule to Reverse every imported curved surface. This entry records the approach I used, without independently reproducing the cause in this round.

[![Houdini desk/chair generation and node network](../../../../../assets/previews/site/372fb03a6dae0700.webp)](https://github.com/Linn-Qi/ue-devlog/blob/main/records/houdini/2026-12-12-deskchair-production-lessons/images/01-houdini-deskchair.png?raw=true)

**Figure 01 | Houdini desk/chair generation and node network.** Shows prototypes, copied layout, and node organization as modeling-stage context. The exact Reverse connection and before/after orientation comparison can be added later.

## 2. Reduce redundant, scattered Transform nodes to keep the source editable

Although the models were built, repeated Transform adjustments made their original dimensions, positions, and transform relationships increasingly difficult to track. Later structural edits became harder because it was unclear which node to adjust, and local corrections could affect downstream results.

My lesson is to **reduce repeated transforms without a clear responsibility and separate prototype modeling from overall placement**. Establish dimensions and directions in the source model or centralized controls, then keep placement and instance-copy transforms in identifiable stages.

Each transform should have a clear purpose. Transform is a normal procedural modeling tool; fewer nodes do not automatically mean a cleaner model. Avoid accumulated adjustments with overlapping responsibilities and relationships that are hard to trace. Check existing animation, expressions, and pivot dependencies before reorganizing nodes.

The principle is to **keep prototype structure and transform responsibilities clear so later changes remain manageable**.

[![Desk/chair layout and Houdini asset parameters in UE](../../../../../assets/previews/site/8e5c168a5d463859.webp)](https://github.com/Linn-Qi/ue-devlog/blob/main/records/houdini/2026-12-12-deskchair-production-lessons/images/02-ue-deskchair-layout.png?raw=true)

**Figure 02 | Desk/chair layout and Houdini asset parameters in UE.** Records scene adjustment after import and illustrates why source-model controls and scene placement need distinct responsibilities.

## 3. Keep output naming stable and update through the existing asset

During export, import, or asset updates, I found that output naming should remain stable. If the original workflow uses the base filename **`space4`**, subsequent output intended to update that asset should retain `space4` so it can follow the existing update route.

The aim is to maintain the relationship between the source file and the UE asset, reducing duplicate imports and the need to reconnect references when another name creates a different asset.

Besides the filename, verify **the output location, the source path stored by the UE asset, and the update mechanism**. File-based assets generally use the existing asset's reimport workflow. Houdini Engine Bake also requires checking the output asset and overwrite settings. Matching names alone do not prove that replacement will happen automatically.

The convention is to **keep output naming and the source-to-asset relationship stable within the same update workflow, then update the existing asset**. `space4` is retained as the spoken base name; the extension, output node, and exact interface can be added when corresponding material is available.

[![Houdini assets and a camera preview in the UE level](../../../../../assets/previews/site/b9a8e80997de95fc.webp)](https://github.com/Linn-Qi/ue-devlog/blob/main/records/houdini/2026-12-12-deskchair-production-lessons/images/03-ue-houdini-camera-preview.png?raw=true)

**Figure 03 | Houdini assets and a camera preview in the UE level.** Shows engine integration, but not the `space4` filename or reimport operation.

## Summary

1. Check source face orientation, Reverse the faces that need it, and verify in UE.
2. Give Transform nodes clear responsibilities and reduce redundant accumulation.
3. Preserve output naming, paths, and asset correspondence during updates; distinguish reimport from Bake.

These are retrospective production lessons. This round documents the experience; the screenshots provide process context. Orientation comparisons, transform-chain comparisons, and the `space4` update interface can be added when discussed or supplied.

Image status: all three process screenshots are archived as original PNG files and embedded in the corresponding sections.
