<!-- language-switch:start -->
<p align="right">
  <a href="../../../../../records/houdini/2026-12-10-new-props-uv/README.md"><kbd>中文</kbd></a> ·
  <a href="README.md"><kbd>English ✓</kbd></a> ·
  <a href="../../../../de/records/houdini/2026-12-10-new-props-uv/README.md"><kbd>Deutsch</kbd></a>
</p>
<!-- language-switch:end -->

<a id="120hip-新增道具-uv-分离与补展范围变更及待验证方案"></a>

# Separating and completing UVs for new props in 120.hip: scope changes and a proposal awaiting validation

- Compiled on: 2026-12-12.
- The work took place in recent sessions; the exact date of each attempt is neither inferred nor invented.
- Project: `120.hip`, Houdini FX 21.0.440 / Python 3.11.
- Status: **The three source branches and export network have been read, and the proposal and delivered code have been revised; the latest local acceptance test is still incomplete.**

> Read together with the main retrospective from the same date: [Subsequent empty outputs in 120 and the scope of the stop](../../project/2026-12-12-classroom-dream-retrospective/03-imported-books-and-materials.md) also records later feedback in which the three specified branches still did not succeed. This page supplements the earlier proposals and API iterations. “Awaiting retest” must not imply that work is still continuing automatically; the overall task remains incomplete and is not being restarted.

<a id="用户改动后的任务范围"></a>

## Task scope after the user's changes

The user ended the effort to keep repairing the old desk and chair UVs and explicitly requested that the desks, chairs, and all other objects remain as they were. Only the newly added book L, post, and book L1 were to have their UVs completed, separated, and enlarged so that their materials could be painted separately in Substance 3D Painter (SP).

This work permits unwrapping the three new props again, but does not permit repacking the old atlas for the desks, chairs, or entire classroom on that basis. Its objective differs from the earlier task of restoring the original SP UVs for the desks and chairs, so it must be recorded separately.

Delivery continued to follow the user's stated requirement: provide code that can be copied directly into the Houdini Python Shell and executed. A download link or file picker cannot be treated as fulfilling that requirement; a single-line `exec(...)` form was provided this time. Some continuation code depends on functions and data retained in the same Shell. That prerequisite must be stated; such code cannot be presented as a fully standalone installer.

<a id="从工程读取的实际支线"></a>

## Actual branches read from the project

The uploaded multipart archive was extracted to obtain `120.hip`, and the HIP node structure was read. The three actual names and their main routes are:

| User's name | Original File SOP and main route | Input into `merge1` |
|---|---|---:|
| book L | `booookl → transform12 → merge8 → copytopoints9 → BOOK2` | Input 5 |
| post | `post → transform13 → merge11 → copytopoints10 → MAT_BOOK4 → BOOK3` | Input 6 |
| book L1 | `booookl1 → transform14 → merge12 → copytopoints11 → MAT_BOOK5 → BOOK4` | Input 7 |

`booookl` and `booookl1` reference `SM_BookStack_07.FBX`; `post` references `SM_PostItContainer_03.FBX`. The uploaded archive contains only the HIP; the File SOPs still reference external assets on the user's machine. Reading HIP connections does not mean those FBXs successfully cooked in the analysis environment; that environment also has no native Houdini runtime.

The previously adopted animation remains in the network:

- The target points for `copytopoints9` come from `BOOKSTACK_FOLLOW_DESK`, the existing binding that makes the stack in the desk compartment follow the desk.
- The target points for `copytopoints11` come from `BOOK_DESKTOP_RANDOM`, the earlier random placement of desktop book stacks.
- After merging with the other objects, all three branches pass through the shared final reduction and `clean1 → pack3 → rop_alembic1`.

The new UV work must not randomize those target points again or replace the existing rigid-follow chain.

<a id="texture-set-与-uv-重叠是两个问题"></a>

## Texture Sets and overlapping UVs are two different problems

It has been confirmed that the `post` and `book L1` branches are overridden to the same `/mat/MAT_BOOK_OPEN` material path through `MAT_BOOK4` and `MAT_BOOK5`. All three branch ends still use the same `MAT_BOOK1` face-group name. However, `booookl → BOOK2` does not have the same material override node, and the source FBX was not provided with the archive. The HIP structure alone therefore cannot prove that the actual material paths on every face of all three branches are identical.

What can currently be confirmed is that the three independent categories requested for this task have not yet been established. Shared materials and identically named Face Sets are possible merging sources that need checking; the specific FBX materials and exported Face Set membership still require inspection on the user's machine. Merely moving UV islands does not automatically create three separately paintable material sets. An untested material inference must not be recorded as the sole root cause.

The proposal therefore addresses both:

1. Assign the three new object categories the separate material slots `SP_BOOK_L`, `SP_POST`, and `SP_BOOK_L1`.
2. Unwrap and arrange the UV islands within each category, disable stacking, and use each category's own 0–1 space.

It is normal for different Texture Sets each to use 0–1; the UVs of three materials do not need to be forced into one large atlas. Material separation and overlaps within or between islands must be checked separately.

<a id="第一版尝试及停止原因"></a>

## First attempt and why it stopped

The first version aimed to retain the existing UV seams from the imported FBX and use UV Layout only to rearrange the static prototype before copying. The rearranged result was carried in a temporary vertex attribute while the original `uv` continued to participate in the old reduction. New UVs, materials, and groups would be written to the new objects only at final output.

This approach was intended to prevent upstream UV seam changes from altering the shared QEM allocation. A temporary float3 placed before Copy to Points must also be explicitly marked as `texturecoord`; otherwise an ordinary vector attribute may transform with the copy's rotation, allowing animation to corrupt the UVs.

On the user's machine, the first version stopped at the prototype UV zero-area check without connecting the repair result. The check used a fan triangulation from the first corner for arbitrary polygons. A zero-area result has two possible explanations:

- The visible 3D face has area, but its UVs have indeed collapsed to a line or point and require unwrapping.
- An n-gon has collinear corners, so fan splitting produces a triangle with zero area in 3D as well; this cannot prove that the entire imported UV face has actually collapsed.

This error must therefore not be described as “proof that all imported UVs are broken,” nor should the zero-area check simply be removed to continue installation. Ordinary fan splitting is also not a substitute for actual triangulation of concave or nonplanar n-gons.

Another identified structural risk is that if Auto Seam / Flatten introduces new seams while reduction ignores the temporary UVs to protect the old geometry, the original QEM may still interpolate across those new seams. A valid layout on the source prototype does not guarantee valid new UVs after final reduction. This is a boundary identified by design review, not an acceptance-test observation of actual final visual damage on the user's machine.

<a id="后版改为在最终减面之后补展"></a>

## The later version unwraps after final reduction

The later version no longer changes any old reduction parameters and does not introduce new UV seams into the shared QEM:

1. Read frames 1, 40, and 240 from the original `clean1` as frozen baselines.
2. Write prop identity markers only to the three new inputs of `merge1`.
3. Recompute the current output and compare its complete geometry, attributes, and original UVs against the baselines to confirm that the markers have not changed the original result.
4. Require identical final topology at those three frames; otherwise stop rather than force a binding by old indices.
5. Build a static reference from frame 1 after final reduction, preserve the identity of each original face corner, and select the three new prop categories separately.
6. Apply Auto Seam → UV Flatten → UV Layout to each category, targeting separate 0–1 spaces with island stacking disabled, 8-pixel padding at Search Resolution 4096, and room left at the borders.
7. When writing reference UVs back to the original animated output, map “reference face number / local corner → current face corner”; do not implicitly assume that global vertex storage indices are equal.
8. Change only these three object categories' UVs, material paths, and material groups, then check the nontarget geometry, old UVs, old materials, and groups again.
9. Connect to `pack3` and output OBJ + MTL for SP only after passing the checks.

Node parameters must be confirmed for the actual version. UV Layout's `padding` uses Search Resolution pixels; changing only the value while retaining a different resolution is insufficient. Select 4096 by its menu label rather than guessing an internal `resN` token. Some parameters, including `existinguvs` and `outputgroups`, are UI folder states, not enable switches.

The later version packs the individual copies into the atlas for their category, unlike the first version's shared prototype UVs for copies of the same category. This makes separate painting easier, but more copies within a category mean less texel density per copy. It does not give every copy its own separate 4K texture. These trade-offs must not be conflated in the archive.

Stable topology is a prerequisite for this version. Comparing three frames is a planned validation point, not a completed exhaustive check of every frame. The writeback node also contains runtime topology and identity checks to prevent continued incorrect writes after model changes or topology differences between frames.

<a id="本方案中的本机失败与-api-修订"></a>

## Local failures and API revisions in this proposal

The later version computed baseline frames 1, 40, and 240 on the user's machine, then encountered the following during its protection checks: `hou.Attrib` has no `typeInfo()`. The validation code had called a nonexistent HOM API; this should not be blamed on the user's model or described as Houdini becoming unresponsive. The failure path restored the wiring for this attempt and cleaned up newly created nodes.

After consulting the official HOM documentation, the attribute type description was changed to `qualifier()`, and a small triangle-geometry preflight was added to cover reading string, integer, float, and global attributes. `numericDataType()` is used only for numeric attributes; support cannot also be assumed for string attributes.

To reduce the wait from recomputing the three expensive baseline frames, the continuation code attempted to recover the already frozen baseline geometry from the previous exception traceback:

- Only the initial three-frame baseline reads are reused.
- Subsequent marked output and final output are still retrieved again and compared strictly.
- If no frozen baseline is found, it is read again normally.
- No baseline positions, animation, or old UVs are written back, and no protection conditions are skipped.

The API revision and preflight code have been delivered. **The currently visible evidence contains no subsequent local `SUCCESS`, successful OBJ output, or SP import confirmation.** “The revision compiled / was provided” must not be recorded as “the local repair passed.”

<a id="已完成的离线工具验证"></a>

## Completed offline tool validation

A NumPy UV triangle-overlap checker was written:

- Spatial bins and bounding boxes filter candidates.
- A strict separating-axis test using the normals of the six edges of two triangles detects positive-area overlap.
- Shared edges or vertices alone are allowed; coincident triangles, containment, and small crossings can be detected.
- Nonfinite values or degenerate UV triangles produce errors.

Synthetic tests passed, and an offline check of 9800 nonoverlapping triangles took approximately 0.52 seconds. The check uses a UV distance tolerance, treating contacts far smaller than that tolerance as numerical contact. This validates the algorithm, not successful unwrapping of the three actual assets. Ordinary concave polygons cannot be passed to this checker without actual triangulation.

<a id="当前状态"></a>

## Current status

| Item | Status |
|---|---|
| Extracting `120.hip` and reading the three source branches and shared reduction chain | Structural checks complete |
| Three Texture Sets and the UV separation goal | Defined and included in the proposal |
| Layout-only version on source prototypes | Stopped at the local zero-area check and rolled back |
| Post-reduction unwrapping version | Written and delivered; native protection checks stopped at an incorrect API call |
| `qualifier()`, API preflight, and frozen-baseline reuse revisions | Delivered; awaiting local retest |
| Synthetic tests for the UV overlap algorithm | Passed offline |
| Final checks protecting the three branches' models / old UVs / materials | No complete evidence of success seen |
| Actual OBJ + MTL output and three sets displayed in SP | No evidence of success seen |

The script is designed not to save the HIP automatically or execute the existing Alembic export. OBJ filenames, Texture Set messages, and `SUCCESS` strings in the success branch are code only; they are not logs proving that files were generated or SP acceptance tests passed.

The success previously confirmed explicitly by the user was the rigid desk-follow binding for the book stack in the desk compartment, not this round of UV separation. The two records should cross-reference one another, but must not share a success status.

<a id="归档证据索引"></a>

## Archived evidence index

Only text and short source filenames are listed for later organization; model binaries, complete face-corner binding tables, and personal disk paths are not published.

- `graph.json`, `index.json`: results of reading the node and connection structure of `120.hip`.
- `install_props_uv.py` / `repair_new_props_120.py`: the initial source-prototype Layout proposal; the current local source has been revised to use `qualifier()`, which must not erase the earlier local failure caused by the incorrect API.
- `continue_after_reduce.py`: proposal for selecting the three new object categories after reduction, unwrapping, face-corner writeback, and protection checks.
- `continue_api_fix.py`: API preflight, attribute-reading revisions, and frozen-baseline reuse.
- `CONTINUE_AFTER_REDUCE_ONE_LINE.txt`, `CONTINUE_API_FIX_ONE_LINE.txt`: copyable continuation deliveries for the same Python Shell.
- `uv_overlap.py`: NumPy overlap checker and synthetic tests.
- Documentation extracts for `Attrib.txt`, `Geometry.txt`, `uvautoseam`, `uvflatten`, and `uvlayout`: the basis for checking APIs and node parameters.

Completion still requires all protection checks to pass on the user's machine and the correct three Texture Sets with usable UVs to appear in SP. This cannot currently be archived as complete.
