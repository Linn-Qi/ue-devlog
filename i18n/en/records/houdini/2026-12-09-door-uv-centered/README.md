<!-- language-switch:start -->
<p align="right">
  <a href="../../../../../records/houdini/2026-12-09-door-uv-centered/README.md"><kbd>中文</kbd></a> ·
  <a href="README.md"><kbd>English ✓</kbd></a> ·
  <a href="../../../../de/records/houdini/2026-12-09-door-uv-centered/README.md"><kbd>Deutsch</kbd></a>
</p>
<!-- language-switch:end -->

<a id="2026-12-09门板-uv-局部放大到图集中央"></a>

# 2026-12-09: Enlarging Door-Panel UVs Locally at the Center of the Atlas

The user confirmed that the Houdini and Substance 3D Painter results were correct and asked to reuse this method. The goal was to make the UV outlines of four complete door panels visibly larger within the existing wood atlas, making details easier to paint while preserving the other parts.

<a id="已确认结果"></a>

## Confirmed Results

- Houdini's current frame 240: each panel's UV height is 0.28; the wooden panel faces occupy 14.53% of the full atlas in total; 6,129 actual corners were modified.
- The native installation log shows that checks passed for other UVs, model positions, normals, topology, material attributes, and group order; the actual main export passes through the added UV node.
- Painter displays four clearly enlarged vertical panel outlines side by side at the center, with the glass openings preserved. The user approved the result.
- Acceptance covers the current native frame and Painter. The full animation range, the identity of the final saved file, and material-slot indices after a new UE import were not independently certified.

<a id="以后复用的步骤"></a>

## Steps for Future Reuse

1. **Find the actual export route first.** Trace the current final model backward from the export node in use, preserving existing approved results. Do not switch back to an earlier branch based only on an old node name.
2. **Identify the main door-panel faces precisely.** Combine existing material face groups, part identity, and verified UV regions to select the wooden faces that form each complete panel outline. Preserve frames, side faces, and other wooden objects.
3. **Reuse the existing unwrap and transform only the target UVs.** Apply a common uniform scale, rotation, and translation to all parts of the same outline to form a complete vertical panel. Preserve glass openings and correspondence, without reprojecting or rebuilding the model.
4. **Place the four outlines in available central space.** Use non-target UV bounding boxes to mark protected regions, reserve gaps, and search for space in a single central row. Try a shared height of 0.28 first; gradually reduce it if necessary. If space is still insufficient, stop rather than displacing other islands.
5. **Place the Python SOP at the end of the original geometry processing, before the actual packing/export stage.** On the inherited input geometry, write only the target UVs at each actual vertex corner. Do not clear and rebuild the geometry or create/reorder material face groups. This keeps the UV modification from influencing upstream reduction decisions.
6. **Connect to the main export only after validation passes.** Check that the new node is actually on the export chain in use. Re-export that chain's file, then update the project mesh in Painter. Changes to a preview branch alone do not change the exported UVs.

Each frame uses the existing UVs and the same layout plan. It does not reproject from deformed positions or unwrap again every frame. Layout and connection backups are stored in the node; complete Python Shell code should not depend on temporary variables from a previous run.

<a id="必须保留的检查"></a>

## Checks That Must Be Preserved

- Point, face, and corner counts and connectivity order remain identical; positions, normals, other attributes, and material face assignments remain unchanged.
- All non-target UVs and the third UV component remain unchanged. Target UVs match the plan, corners actually change, and area is measured.
- Preserve primitive-group enumeration order and membership, not just the set of material names. Do not alphabetize groups or apply an old slot table over later approved materials.
- Verify UV correspondence by face and actual local corner. Do not assume that bulk vertex arrays in different geometry details have the same storage order.
- Do not modify the original UV reference, topology guards, paper spacing, lights, animation, subdivision, reduction, or export parameters.
- Do not stack the installation again after success; inspect the existing result first. On failure, restore original connections and delete nodes created by that attempt. Bypassing a successful patch restores the pre-installation UVs. The script does not automatically save or export.

If an older local UV patch exists, reverse its transformation to recover identity only when its transform and wiring can be verified, then position the new layout absolutely. All other current UVs remain unchanged. Stop for unknown patches, ambiguous identities, changed references, or insufficient space. Old UV-region constants apply only to the audited version; audit again when changing projects.

<a id="这次踩过的坑"></a>

## Pitfalls Encountered

- Enlarging the entire door-wood group's area tenfold is not the requested “four main door panels enlarged at the center.” Including frames and side faces, or placing them in a corner, does not satisfy the target layout.
- A previous export audit showed that the actual main export bypassed the patch. Creating a node or changing the viewport therefore does not prove that the export was modified, nor does it justify immediately blaming a stale Painter mesh.
- An older VEX approach reported a UV correspondence error and rolled back. Its underlying cause was not uniquely established; the finally accepted method reads and writes actual local corners in a Python SOP.
- `hou.Attrib.typeInfo()` and `setTypeInfo()` are unavailable. Read UV metadata with `dataType()`, `size()`, `qualifier()`, and `options()`. Preserve protective checks; do not hide API errors by removing checks or applying a global patch.
- An early mock environment invented an API that does not exist, allowing the issue to escape detection. The mock was corrected and tests rerun. Mock tests and the user's native acceptance must be recorded separately.
- UV Transform on Painter fill layers, viewport zoom, and higher texture resolution do not substitute for changing the mesh's UV share of the atlas.
- Existing brush strokes on modified door-panel UVs may need reprojection. Preserving other UVs does not guarantee automatic migration of existing painting on the target panels.

**Reuse principle: locate the real export → identify targets precisely → transform corners at the end of the chain → protect other UVs, the model, materials, and group order → measure area → verify the export chain → update the Painter mesh.**

