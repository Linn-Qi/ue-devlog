<!-- language-switch:start -->
<p align="right">
  <a href="../../RECENT_WORK.md"><kbd>中文</kbd></a> ·
  <a href="RECENT_WORK.md"><kbd>English ✓</kbd></a> ·
  <a href="../de/RECENT_WORK.md"><kbd>Deutsch</kbd></a>
</p>
<!-- language-switch:end -->

<a id="近期研发补记与状态核对截至-2026-12-12"></a>

# Recent R&D addendum and status review (through 2026-12-12)

This page adds the technical details of this session and should be read together with the [complete classroom / dream retrospective](records/project/2026-12-12-classroom-dream-retrospective/README.md) published in the repository on the same date. Preserve its SceneCue / WorldLook evidence, subsequent failures, and stop decisions; do not overwrite newer evidence with earlier sessions. The compilation date is 2026-12-12. Topic-directory dates organize the records and do not represent the exact time of every attempt within them.

The review draws on the user's requests and feedback in the session, local completion / failure screenshots, uploaded HIP structures, actual geometry collected by the user, offline analysis, and source scripts. No facts were filled in from Discord records that were never accessed, and neither generated reference images nor prepared source code were described as completed changes to the UE project.

<a id="当前状态总表"></a>

## Current status overview

| Work | Completed / provable result | Incomplete items or scope limits | Detailed record |
| --- | --- | --- | --- |
| Making the book stack in the desk compartment follow the desk | User confirmed V3 success; driver points checked across frames 1–240; actual mesh sampled at frames 1, 25, 48, 240 | No new certification of every mesh at every frame, Alembic export, or UE import | [Rigid following with two Stashes](records/houdini/2026-12-09-rigid-follow-stash/README.md) |
| Random placement of three-book desktop stacks | Local log shows desk-edge, bottom-contact, and attribute-protection checks passed for 8 stacks at frame 1; seed 83308, spread 0.24, rotation 22° | Not physical collision avoidance across the entire animation; no certification of a new export | [Desktop random placement](records/houdini/2026-12-09-desktop-books-random/README.md) |
| Restoring old UVs after adding holes / nuts to desks and chairs | Actual source and final meshes collected; many exact correspondences to old faces and offline restoration data obtained | Native installation did not pass; user asked to pause desk / chair changes | [Boolean UV investigation](records/houdini/2026-12-10-desk-boolean-uv/README.md) |
| UVs for three new prop categories in `120.hip` | Three actual sources verified, three Texture Sets proposed, approach revised to unwrap after final reduction | No success feedback for the API revision; the main retrospective from the same date also records later empty outputs; overall incomplete and not automatically restarted | [New prop UVs](records/houdini/2026-12-10-new-props-uv/README.md) |
| Follow-up on classroom lamp positions / UVs | Earlier V2 had scoped success; frame 240 capture data and a scoped offline protection proposal also exist | No new acceptance of later position changes or material-slot regressions | [Lamp UV addendum](records/houdini/2026-12-09-lamp-uv-followup/README.md) |
| Normal and dream classroom images | Review of extracted video frames, discussion of visual direction, two versions of reference images | User found little visible difference in the edits; no UE project changes in this round | [Visual review](records/unreal/2026-12-11-classroom-visual/README.md) |
| Hard Light blending of colorful clouds on the ceiling | Explanation of the Hard Light formula, UE nodes, and differences between PS and surface materials | No actual UE / Painter material created or accepted | [Hard Light blending proposal](records/unreal/2026-12-11-ceiling-hardlight/README.md) |
| SceneCue / WorldLook and community sharing | The main retrospective from the same date records static comparison of both packages, screenshots of UE classes and Actors on the user's machine, a candidate share ZIP, and a published German community post | No confirmed download link or installation on another machine; this does not certify all functions | [Plugin and sharing record](records/project/2026-12-12-classroom-dream-retrospective/05-sharing-and-attribution.md) |
| Sharing the parametric pavilion HDA | Existing generation code recovered; complete local packaging script prepared; offline syntax and dimension-response checks passed | **No native HDA binary generated, no UE Cook / Bake acceptance** | [HDA packaging record](records/houdini/2026-12-11-pavilion-hda/README.md) |

<a id="1-本轮补齐的研发过程"></a>

## 1. R&D process supplemented in this round

The work began with unsynchronized motion of a newly added book stack in a desk compartment. The user pointed out that the actual motion chains for the books and desk compartment had to be compared; saying that the Wrangle text was identical was not enough. The successful approach instead read the parent's final pose, saved the initial parent–child relationship, and bound objects using stable identities. This also became a reusable technical summary of the Stash method.

Next, close-up desktop book stacks were added, with a request for varied random placement rather than the same orderly arrangement on every desk. The script went through failed protection checks, refusal to overwrite inconsistent code, and reading existing nodes before adjusting parameters. It obtained local evidence of placement and contact at frame 1. This is a different motion constraint from permanently attaching books inside the desk compartment.

The user then reported disordered UVs and specified that Boolean holes and Merged nuts had been added within the desk and chair component branches. The requirement was to preserve the atlas already textured in SP. Several correspondence and installation versions stopped at ambiguity checks, semantic checks, intermediate references, or Stash output. Actual cooked meshes were later captured for exact offline analysis, but complete native success was still not obtained. This long sequence of trial and error cannot be reduced to a “one-click repair.”

The user ultimately changed direction: leave desks and chairs as they were and separate only the UVs and material sets of the three new prop branches. The earlier task was therefore paused. The new-prop proposal also went through prototype zero-area checks, a design change involving shared reduction and new seams, and correction of an incorrect HOM API. Its latest state still awaits retesting.

Parallel visual work focused on bringing the normal / dream classroom closer to a “3A-like” look, then narrowed to the PS Hard Light target for colorful ceiling clouds. What was completed here was review, image references for direction, and technical explanation, not changes to the UE project.

Early in this session, community sharing was loosely referred to as the “Dream weather Blueprint.” The repository's complete retrospective from the same date further records comparison of uploaded SceneCue / WorldLook packages, classes and Actors in the user's editor, a candidate SceneCue share ZIP, and a German community post; the author planned to upload it to Drive personally. Refer to that topic for the concrete facts rather than continuing to describe the tool broadly as entirely unidentified or never publicly shown. The original reference author, current Blueprint / Cue / level bindings, valid download link, and acceptance on another machine still need to be completed. The pavilion HDA is a separate delivery task: packaging source code and offline checks exist, but there is no evidence of successful native HDA export or UE Bake. This update publishes text only, not scripts or binaries.

<a id="2-纠正和防止误读的事项"></a>

## 2. Corrections and safeguards against misreading

| Statement easily recorded incorrectly | Accurate record |
| --- | --- |
| “All UVs are fixed.” | Record each object, version, and scope separately; neither the Boolean desks / chairs nor the three new prop categories received complete successful acceptance in this round |
| “The same animation code makes them move together.” | Deleted / renumbered points, random inputs, initial positions, and chain order can all change motion; the successful binding reads the actual parent's final pose |
| “Every book mesh was checked frame by frame.” | The frame-by-frame checks covered driver points; actual meshes were checked at four representative frames |
| “Saving a Stash automatically gives correct UVs.” | Stash stores only a snapshot; identities and face-corner correspondence must first be proven, and actual cooked output must be valid |
| “Having a `uv` attribute means the model can be textured.” | Face-corner correspondence, 2D area, seams, density, and possible material-set misuse still need checking |
| “Changing UVs cannot change the reduced shape.” | UV seams may affect QEM; final actual geometry must be compared, and protection checks cannot be omitted |
| “`hou.Attrib.typeInfo()` reads type information.” | It has already failed locally; use verified methods such as `dataType/size/qualifier/options` as appropriate, and do not reuse the old audit script unchanged |
| “Three objects each using 0–1 is an overlap error.” | Different Texture Sets may each use 0–1; distinguish island overlap inside one set from separate material sets |
| “A yellow Merge warning means the UVs succeeded or failed.” | An attribute-mismatch warning indicates only differences in input attributes; it does not certify UV area, island layout, or SP material sets |
| “Providing an HDA packaging script means an HDA was generated.” | A real HDA exists only after export and fresh-instance validation finish on the user's machine; that completion log is currently absent |
| “A SceneCue showcase post means the whole tool has been released, or the HDA has been sent.” | The main retrospective contains screenshots of a published community showcase, but no confirmed SceneCue download link / acceptance on another machine, and no evidence of an actual HDA release |
| “A PS Hard Light node can reproduce the final image pixel for pixel.” | Base Color still passes through lighting and color processing; surface blending and final-image compositing must be distinguished |
| “A 3A-like look means a complete 3A game.” | This is only an assessment of the visual direction of the shots seen; it certifies no budget, gameplay, performance, or whole-project production specification |

These corrections preserve the genuine results confirmed earlier. They neither rewrite later regressions as proof that historical success never happened nor transfer earlier success to acceptance of later patches.

<a id="3-历史基线仍然有效的范围"></a>

## 3. Scope in which historical baselines remain valid

- The old desk / chair UV repair on November 24, reconnecting the classroom's original animated UVs and exporting 40 frames on November 25, and the complete merge on November 26 remain subject to the specific versions and evidence scopes in [Houdini.md](Houdini.md).
- The December 5 success in Painter for wallpaper spacing and three bookcase material categories remains protected.
- The initial scoped success for classroom lamp UVs on December 6 is separate from the regressions caused by later position edits.
- The confirmed December 9 results for enlarging the center UV area of the door panel and making desk-compartment books follow the desk are not rolled back because other UV work failed.
- The historical pavilion default is 8 posts, 337 components, and 59,674 quads; a different parameter snapshot read for this packaging task has 387 components and 69,190 quads. The parameters differ, so neither set of figures overwrites the other.

<a id="4-可继续工作的入口"></a>

## 4. Entry points for further work

This update only adds written records. It did not rerun desk / chair or new-prop patches stopped by the user, run expensive full-frame cooks or Alembic exports, or modify UE / plugin implementations. Read the supplemental material together with the later stopped state in the main retrospective.

Before continuing any single item, read its topic record, then check the actual active project, source model, input connections, and already successful patches. A script awaiting acceptance must not be layered onto an already modified scene; a differing version requires a new audit. Continue delivering complete Houdini Python Shell code that can be copied directly, with explicit success logs, output locations, and rollback.

The user has long been responsible for decomposing requirements, testing on site, locating errors, making visual judgments, and driving the workflow. Records should preserve that R&D effort and the reasons for changing direction after failures. Do not compress the whole process into a single successful AI generation, or describe accumulated feedback and rules in project collaboration as training the underlying model weights.
