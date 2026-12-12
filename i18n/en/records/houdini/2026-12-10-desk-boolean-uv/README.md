<!-- language-switch:start -->
<p align="right">
  <a href="../../../../../records/houdini/2026-12-10-desk-boolean-uv/README.md"><kbd>中文</kbd></a> ·
  <a href="README.md"><kbd>English ✓</kbd></a> ·
  <a href="../../../../de/records/houdini/2026-12-10-desk-boolean-uv/README.md"><kbd>Deutsch</kbd></a>
</p>
<!-- language-switch:end -->

<a id="桌椅-boolean-后旧-uv-恢复实测分析失败回滚与暂停状态"></a>

# Restoring old UVs after desk / chair Booleans: measured analysis, failed attempts and rollback, and paused status

- Compiled on: 2026-12-12.
- The work took place in recent sessions; this record does not invent exact dates for each attempt.
- Environment: Houdini FX 21.0.440 / Python 3.11 on the user's machine.
- Status: **Part of the measured-data analysis and script revisions is complete; native installation has not received successful acceptance. The user subsequently paused desk / chair UV work and switched to handling only new props.**

<a id="问题与用户边界"></a>

## Problem and the user's boundaries

The user had already finished texturing the desks and chairs in Substance 3D Painter (SP). After Boolean holes and details such as bolts and nuts added through Merge were introduced in component branches, the original desk and chair texture mapping became disordered. The relevant network includes branches such as `STABLE`, `SETTEL`, `MOVEABLE`, and `MOVEABLE1`.

The user requested restoration of the original atlas coordinates and unwrap relationships, not a new unwrap of every old face. The following must be protected:

- Current model shape, position, animation, and existing reduction results.
- Existing material paths, material slots, group membership, and actual export chain.
- The confirmed book-stack binding in the desk compartment, desktop prop placement, and other objects' UVs.
- The old UV islands' positions and proportions on which the completed SP materials depend.

“Only a few small components were added” is not inconsistent with “UVs are widely displaced.” Boolean, Merge, and subsequent topology operations can change the counts or ordering of points, faces, and vertices. A localized modeling change does not guarantee unchanged indices across the entire mesh.

<a id="实测诊断"></a>

## Measured diagnosis

In the original network, `DESK_FINAL_UV_ON_ANIMATED_DESKS` obtains UVs from the old static reference `UV_VERIFIED_REFERENCE_1124`. That reference still exists; the reference data was not wholly lost because of this modeling change. The problem is that the current geometry has changed, so continuing to copy by old vertex indices no longer guarantees correct face-corner correspondence.

Actual cooked frame-1 data was captured on the user's machine before offline analysis, avoiding inferences about current output based only on old node caches saved in the HIP. At capture time, the actual export route was still `clean1 → pack3 → rop_alembic1`.

| Data stage | Points | Faces | Face corners |
|---|---:|---:|---:|
| Current raw desk / chair geometry at `merge4` | 887,516 | 778,701 | 3,180,850 |
| Old UV reference | 800,880 | 752,180 | 3,034,720 |
| Current final output at `clean1` | 152,760 | 281,722 | 845,166 |

These differences show why the entire old reference's vertex UV array cannot be written directly over the current geometry. Nor can every unmatched metal face be classified as a “new face,” or restoration be declared successful by projecting the current final mesh onto the nearest old surface at every frame.

<a id="已获得的离线对应证据"></a>

## Offline correspondence evidence obtained

The analysis confirms correspondence using object identity, material paths, complete directed boundaries, and local face-corner order, rather than relying only on nearby positions or matching totals.

| Current face category | Face count | Proven scope |
|---|---:|---|
| Original faces with exact correspondence to the old reference | 741,575 | Corresponding old face-corner UVs can be restored; the original corresponding corners total 2,972,450 |
| Faces whose old planar UV field remains verifiable after cutting / rebuilding | 3,901 | Uses verified old affine UV fields |
| New or rebuilt faces with no provable one-to-one correspondence to an old face | 33,225 | The proposal reuses internal samples from the existing metal / foot-pad atlas; it does not claim to preserve nonexistent old face-corner correspondence |

All 467,250 wooden faces obtained exact correspondence. Restoration data constructed from those correspondences matches the old reference's UV values corner by corner. This does not mean the on-site wooden faces' UVs were already correct after the earlier incorrect copy. The maximum UV error between float32 planar-mapping calculations and the offline reference is approximately `5.96e-8`.

The original atlas itself is not strictly confined to 0–1: U ranges approximately from `-0.07885454` to `1.14042735`, and the upper V bound is approximately `0.98948812`. Restoration must not clamp it to 0–1 merely to pass checks, because that would alter the mapping used by completed materials.

**These are offline correspondence proofs for actual captured meshes. They do not mean the repair was successfully installed in the original Houdini network, much less that SP or final engine images have passed acceptance.**

<a id="安装方案与保护思路"></a>

## Installation proposal and protection approach

The proposed approach retains the old UV Copy and reference, without replacing the moving desk and chair geometry with a static cache:

1. Create a new static UV reference matching the current source topology.
2. Keep the original animated geometry moving along its existing input; carry the repaired UVs in a temporary vertex attribute.
3. Exclude only this temporary carrier from the seam-attribute filters of the two PolyReduce nodes, retaining the original reduction ratios and seam-selection semantics.
4. After `clean1`, write repaired UVs back only to desk / chair faces, then remove temporary attributes.
5. At frames 1, 25, 48, and 240, compare positions, ordered topology, non-UV attributes, material paths, group order and membership, and every non-desk / chair UV.
6. Connect `pack3` to the repair output only after all native checks pass.

Adding UV seams may influence QEM reduction choices. “Only changing UVs” therefore does not automatically mean “geometry cannot change”; those comparisons are installation requirements and cannot be omitted. The workspace has no native Houdini runtime, so offline self-tests cannot replace these local checks.

<a id="实际失败与修订经过"></a>

## Actual failures and revision history

The following failures must be retained rather than condensed into one successful repair in the archive:

- Early surface comparisons and local fitting encountered unprovable correspondences and ambiguous fits to multiple distinct old UVs. The script stopped and restored wiring. “It looks like a new face” cannot substitute for correspondence proof.
- One long code paste remained at the Python Shell's `...` continuation prompt. After the user interrupted it, a short single-line diagnostic printed that the Shell was working, `pack3` was still connected to `clean1`, and the expected repair node did not exist. This is evidence that the input had not been completely submitted. That instance of “it stopped moving” must not be described directly as a frozen model cook or an installed repair.
- A material / identity / group check initially treated differences in group enumeration order as semantic differences. Later, a canonical representation based on group names and membership sets was used only when comparing reference data; the actual on-site groups were not sorted or rewritten. Protection of final output group order remained in place.
- Empty geometry and a `NoneType` `.destroy()` error occurred while constructing an intermediate reference. A proper correction cannot simply ignore a missing attribute; intermediate output, correspondence tables, and UV completeness must be verified first.
- Temporary geometry modified outside a Python SOP and then passed to a node requires data-ID updates according to the HOM documentation. Data-ID updates and complete-array checks were added later, without arbitrarily declaring this the sole cause of the empty output.
- The latest visible local check proves that geometry and correspondence tables written into cache parameters exist, but the newly created Stash SOP's actual cooked output is empty. The script stopped before connecting to the original chain, and the original wiring and reduction settings were restored.
- To bypass that cache-output stage, a new Python SOP was also supplied. It reads and outputs the static reference from its own embedded Geometry parameter, retaining the original correspondence tables, old face UVs, and geometry-protection checks. This alternative underwent offline compilation and reader tests, but **has no local success feedback yet**.

Stash stores a static geometry snapshot. Saving a correct reference does not automatically establish correspondence with new topology; replacing animated geometry with a static snapshot does not restore UVs correctly either. The reference must first have identity and face-corner mappings established before serving as a UV-data source.

<a id="未解决的表达限制"></a>

## Unresolved representation limits

If a single Boolean-rebuilt face crosses several old UV islands and its current corners cannot represent the original internal seams, the entire original internal mapping cannot be preserved without adding topology. Reusing internal samples from the existing atlas for such rebuilt faces is not equivalent to pixel-for-pixel restoration of old textures on every cut detail.

Even if every native protection check passes, actual texture previews are still needed to inspect new cut faces, nuts, and new metal faces. Forced scaling, clamping, or repacking of the old atlas must not be used to hide this limitation.

<a id="当前完成状态与后续边界"></a>

## Current completion status and further boundaries

| Item | Status |
|---|---|
| Capturing actual source / final meshes and checking old-reference identity | Data obtained and offline checks complete |
| Exact old-face correspondence and verifiable planar mappings | Offline evidence obtained |
| Installer protection checks, rollback, and single-line paste delivery | Written and revised several times |
| Latest alternative for reading cached data | Delivered; awaiting local validation |
| Success of all native Houdini stages and confirmation that the final export input is repaired | No evidence of success seen |
| Confirmation of texture results in SP / engine | No evidence of success seen |
| Desk / chair UV task | Explicitly paused by the user in favor of new-prop UVs |

The user subsequently requested “leave the desks and chairs alone now; do not change anything else.” This is a scope change, not successful acceptance of this round of desk / chair UV work. The user's earlier explicit confirmation that “the book stack in the desk compartment follows the desk” belongs to a separate rigid-binding task and cannot prove this UV repair succeeded.

The script versions in this work are designed not to save the HIP automatically or execute Alembic export. On failure they remove newly created nodes and restore this attempt's wiring and settings. A `SUCCESS` output branch in the source only means success conditions have been implemented; it cannot replace local execution logs.

<a id="归档证据索引"></a>

## Archived evidence index

Short names of analysis and delivery files are listed below to support later organization of text evidence. Model binaries, complete mapping arrays, and binding-ID tables are not published with the public record.

- `manifest.json`: counts, warnings, and connections from actual local capture.
- `semantic_cache_comparison.json`: semantic comparison of the new and old embedded references.
- `offline_validation.json`: offline mapping statistics, limitations, and explicit native-validation-pending status.
- `exact_reference_certificate.json`: counts and validation evidence for exact old face-corner correspondences.
- `reference_stage_validation.json`: offline results of intermediate-reference checks and data-ID revisions.
- `embedded_provider_validation.json`: offline tests of the embedded-parameter reader; native status remains pending validation.
- `continue_semantics_fix.py`, `continue_reference_stage_fix.py`, `continue_embedded_provider_fix.py`: source revisions for the different stages.
- `运行说明.md`: installation success conditions, protection scope, and representation limits for rebuilt faces.

This record archives the current evidence only; it does not declare desk / chair UV restoration complete.
