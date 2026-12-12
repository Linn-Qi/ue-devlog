<!-- language-switch:start -->
<p align="right">
  <a href="../../../../../records/houdini/2026-12-09-rigid-follow-stash/README.md"><kbd>中文</kbd></a> ·
  <a href="README.md"><kbd>English ✓</kbd></a> ·
  <a href="../../../../de/records/houdini/2026-12-09-rigid-follow-stash/README.md"><kbd>Deutsch</kbd></a>
</p>
<!-- language-switch:end -->

<a id="2026-12-09用双-stash-与稳定-id-实现刚体跟随"></a>

# 2026-12-09: Rigid Following with Two Stash Snapshots and Stable IDs

The user confirmed the correct result after running it natively in Houdini. This article records a reusable general method; it does not include a specific project structure, node paths, instance mapping tables, model files, or a project-specific installer.

<a id="要解决的问题"></a>

## The Problem

A child object is already placed inside its parent on the first frame. As the parent subsequently translates or flips, the child should retain its initial relative position and orientation while preserving existing UVs and materials.

Copying the parent's random-animation code does not guarantee following. If the child branch deletes or renumbers points, starts from a different initial position, or uses a different random distribution, identical code still produces different random results. The parent's actual final transform should be the sole source of motion.

<a id="stash-的作用"></a>

## What Stash Does

Stash is Houdini's geometry snapshot node. It stores geometry and attributes at a particular moment, and its data can be saved with the HIP.

This method uses two first-frame snapshots:

- The child's initial template points and poses.
- The parent's initial template points, poses, and stable identities.

The live parent input continues to change every frame. The two Stash nodes provide only a fixed binding baseline: they do not freeze parent animation and do not require caching the entire animation or the whole scene's mesh. Save the HIP after confirming the installation to retain the new nodes and snapshots in the project file.

<a id="跟随的计算"></a>

## Following Calculation

1. Audit the actual driver chains used by the parent and child, and find the parent's template points after its final translation, flipping, and other corrections.
2. Establish a unique parent–child relationship using stable IDs. Temporary point numbers after deletion cannot directly represent the original parent identities; ideally preserve an identity attribute before deleting points.
3. Store both parent and child Stash snapshots at an explicit initial frame, preserving the user's original placement.
4. On every frame, read the same parent's live pose and drive the child from the change between current and initial parent poses.
5. Replace only the target child's driver input, retaining the original parent animation and other object branches.

Using a column-vector rotation convention:

```text
父级初始位置／旋转：d0、qd0
父级当前位置／旋转：dt、qdt
子级初始位置／旋转：b0、qb0

q_delta = qdt * inverse(qd0)
b(t)    = dt + R(q_delta) * (b0 - d0)
qb(t)   = q_delta * qb0
```

This rotates both the positional offset and orientation together. Copying translation or orientation alone is insufficient to preserve the complete relative pose. In implementation, verify the quaternion and matrix conventions of Houdini and the math library in use, and validate against native transform results.

<a id="保护与验证"></a>

## Protection and Validation

- Preserve the original initial-frame position and orientation. Look up parents by stable ID, not current point order.
- Compare against the initial frame to check that the child's position remains constant in parent-local coordinates.
- Compare UVs by actual face and local corner. Do not assume identical internal vertex storage order across different geometry data.
- UV coordinates remain unchanged; normals and tangents are geometric directions and must be compared against their expected rigidly rotated values.
- In particular, do not treat tangentu/tangentv as stationary UV coordinates, and do not simply skip their checks.
- Preserve material face assignments and the enumeration order and membership of material-related face groups. Comparing name sets alone or alphabetically reordering them is insufficient.
- Verify original parameters and wiring to ensure that only the target driver changes and the actual output chain uses the new result.
- On failure, restore original connections and remove nodes added by that attempt. Avoid installing again after success.

A previous check passed at the initial frame, then mistakenly treated tangents rotating with the object as immutable attributes and triggered rollback. The final successful version validates tangents against the correct rotated result while retaining genuine UV, material, and topology protection.

<a id="本次确认的验证范围"></a>

## Scope Confirmed in This Run

The user's native log and viewport confirm success: driver template points passed checks at every integer frame from 1–240; actual meshes were sampled at frames 1, 25, 48, and 240. Initial-frame local-position error was 0, and the maximum local-position error was approximately 1.41e-6 in scene-coordinate units.

Do not present frame-by-frame template-point checks as frame-by-frame checks of every mesh corner. This record does not represent renewed acceptance of exported files or game-engine imports.

<a id="以后复用"></a>

## Future Reuse

Reuse the principle “stable identity correspondence + two first-frame snapshots + the actual complete parent transform” first. Audit drivers and relationships again when changing projects; do not copy old indices or remove checks.

This method applies to rigid following. Extra parent scaling, non-default pivots, additional transform matrices, or deformation of the prototype itself require an extended transform model. If initial placement changes, deliberately update the binding baseline; do not casually overwrite Stash mid-animation. The binding also does not automatically fix intersections already present in the initial geometry.

