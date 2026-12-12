<!-- language-switch:start -->
<p align="right">
  <a href="../../../../../records/houdini/2026-12-09-desktop-books-random/README.md"><kbd>中文</kbd></a> ·
  <a href="README.md"><kbd>English ✓</kbd></a> ·
  <a href="../../../../de/records/houdini/2026-12-09-desktop-books-random/README.md"><kbd>Deutsch</kbd></a>
</p>
<!-- language-switch:end -->

<a id="桌面叠书随机摆放接触约束稳定随机与原动画保留"></a>

# Random Placement of Desktop Book Stacks: Contact Constraints, Stable Randomness, and Preservation of the Original Animation

Compiled on 2026-12-12. This records the requirements, script iterations, and feedback from the user's local machine during the recent conversation. This task is separate from the already confirmed “cubby book stacks following their desks” task.

<a id="用户要解决的问题"></a>

## The Problem the User Wanted to Solve

The user duplicated a blue stack of three books for close-up classroom shots. Placement on every desk was too orderly. Each stack needed a different position and horizontal orientation while remaining on the desktop, without crossing its edges, sinking into it, or floating above it. The original desk/chair animation, the successful cubby-stack binding, model dimensions, existing UVs, and materials all had to be preserved.

The randomization unit here is “one complete stack of three books.” This work did not separate the three books for individual randomization, simulate books sliding, or add physical collision avoidance between books and other stationery.

<a id="已核对的分支与控制"></a>

## Verified Branch and Controls

The new desktop stacks use `booookl1 → transform14 → merge12 → copytopoints11`. Template points come from `grid9`, random position/height, `group6`, `blast9`, `pointwrangle9`, and subsequent Wrangles. In the later project, the output continues through `MAT_BOOK5 → BOOK4`.

The nodes added or used are:

| Node | Purpose |
| --- | --- |
| `BOOK_DESKTOP_REST` | Stores this set of books' first-frame template points and poses |
| `BOOK_DESKTOP_TABLE_REST` | Stores the owning desks' first-frame poses |
| `BOOK_DESKTOP_RANDOM` | Generates a fixed randomized initial placement, then carries it through the original book animation |

The panel controls include random seed `layout_seed`, planar offset spread `layout_spread`, and horizontal angle range `layout_angle`. Random values are generated from both the seed and the stable identity of the owning desk, rather than relying solely on temporary point numbers after deletion. The same seed is therefore reproducible, and reordering template points does not arbitrarily produce a different result.

<a id="摆放算法"></a>

## Placement Algorithm

1. Obtain the support height and local desktop outline from the actual desk prototype, and convert them to each desk's initial local coordinates.
2. Use the complete stack's bounding box as a conservative footprint, preserving the original model size and the stacking relationship between the books.
3. Apply random offsets only within the desktop plane and rotation only around the vertical axis, without adding pitch or roll.
4. Recalculate the usable placement region from the rotated footprint, and check every bounding-box corner against the inward-offset desktop outline. The margin is approximately 2.5% of the smaller desktop dimension.
5. Align the rotated stack's lowest point to the desktop support height with a very small clearance. This is not simply setting the template point's Y to a fixed value; the prototype center and the model's bottom are usually different.
6. Retry invalid random candidates. If the model genuinely cannot fit, report an error rather than automatically shrinking or cutting it.
7. Treat the new initial placement as a fixed local offset carried by pose changes in the existing book animation chain. This desktop-book task preserves the original book motion; it does not permanently bind the books to their desks as in the cubby-book task.

“Inside the desktop on frame 1” is a support and footprint constraint, not proof of collision-free motion throughout the animation. A rectangular bounding-box check is also conservative and may reject a complex concave prop whose actual shape would fit.

<a id="实际迭代与失败"></a>

## Actual Iterations and Failures

- Early installations stopped at protected-attribute or wiring checks and restored the original connections as scripted. The appearance of new nodes alone does not prove placement took effect.
- One tuning script refused to overwrite the existing node because its code differed from the version being installed. This was a version-protection failure, not completed randomization; the protection should not simply be removed to force an overwrite.
- The later approach read and verified the existing `BOOK_DESKTOP_RANDOM`, both snapshots, the original template input, and the owning-desk relationship, then changed the parameter set on the original node instead of layering on another independent animation.
- Tuning refreshed only this desktop-stack set's initial snapshot. The already successful Stash binding for the cubby stacks was left out of the modification.

<a id="用户本机截图确认的结果"></a>

## Results Confirmed by Screenshots from the User's Machine

The last relevant native completion log shows seed **83308**, offset spread **0.24**, and horizontal angle range **22°**. On frame 1, desktop-edge and bottom-contact checks passed for **8 stacks**. The log also reports preservation of UVs, material assignments, groups, and topology, with no changes to node code or desk animation, no new nodes, and no automatic save or export.

This is evidence from native script checks and the image at frame 1. It does not confirm the actual book meshes over all 240 frames, contact of each individual book in close-up, collision avoidance with other desktop objects, or a new Alembic/SP/UE import.

The user subsequently reported UV disorder, then identified the main problem as failed old-UV correspondence after adding Boolean/Merge details to the desks and chairs. This feedback must remain in the record. A frame-1 protection log cannot certify the entire scene's subsequent UVs, and without actual difference data it is also wrong to conclude that the random placement necessarily corrupted all UVs.

<a id="离线证据与复用边界"></a>

## Offline Evidence and Reuse Limits

Pure mathematical tests cover 120 random seeds with 8 stacks each. They check reproducibility, stable-identity reordering, footprint bounds, bottom contact, preservation of whole-stack shape, the pose-carrying formula under randomized free-flight poses, and rejection of oversized models. These tests and the native nodes' frame-1 acceptance are different kinds of evidence.

Before reuse, check the desktop outline, prototype dimensions, first-frame orientation, identities before and after point deletion, and Copy to Points settings, then update the binding baseline for this set. Additional non-unit scaling, pivots, or prototype deformation require a fresh audit; the rigid-body assumption cannot simply be reused.

Related records: [the confirmed rigid cubby-follow method](../2026-12-09-rigid-follow-stash/README.md), [subsequent Boolean desk/chair UV investigation](../2026-12-10-desk-boolean-uv/README.md).

