<!-- language-switch:start -->
<p align="right">
  <a href="../../../../../records/unreal/2026-12-11-classroom-visual/README.md"><kbd>中文</kbd></a> ·
  <a href="README.md"><kbd>English ✓</kbd></a> ·
  <a href="../../../../de/records/unreal/2026-12-11-classroom-visual/README.md"><kbd>Deutsch</kbd></a>
</p>
<!-- language-switch:end -->

<a id="常态教室与梦境解构场景视频评审和视觉迭代"></a>

# Normal classroom and dream deconstruction scene: video review and visual iteration

Compilation date: 2026-12-12. Inputs include the user-uploaded `normal.mov`, the later `20261211-0728-48.1708534.mp4`, and cloud-color blending reference images. This page records reviews, visual-direction images, and user feedback; it does not present visual suggestions as completed UE changes.

<a id="目标与输入"></a>

## Goals and inputs

The user repeatedly asked about “AAA / AAA-like” quality and “how to make it AAA,” and wanted to see the difference directly in edited images. The actual goal here was to improve material credibility, lighting layers, composition, and dream atmosphere within the shot. “AAA-like” is a visual direction and subjective assessment, not proof that the production scale, performance, or interaction standards of a complete commercial AAA game have been achieved.

Extracted frames and contact sheets were reviewed. Dates in filenames and screenshots only distinguish the source materials; they cannot establish the exact completion dates of individual production tasks.

<a id="常态教室的观察"></a>

## Observations of the normal classroom

Frames extracted from the normal-state video show clear window light and shadow layers, distinguishable wood, metal, and fabric, and spatial depth created by repeated desks and chairs and foreground occlusion. The review considered the shot to have a fairly mature real-time environment appearance; some close-up books and edges still look soft and leave room for further refinement.

These are observations of the images seen. Actual runtime frame rate, rendering times, hardware information, and full quality settings were not obtained from the video. Visual assessment therefore cannot be expanded into a claim that performance optimization is complete.

<a id="梦境教室的观察"></a>

## Observations of the dream classroom

The later clip shows tilted or distorted walls and floor, floating schoolbags and paper, moving desks and chairs, and an orange-purple palette. The surreal direction is already visible; the main opportunities for further improvement are the visual focal point, light–dark organization, and shot readability.

“Exploding classroom” was an internal name used in the session. Visible deconstruction and floating imagery alone do not prove that real-time explosion physics, rigid-body collisions, or any particular runtime system has been implemented.

<a id="提出但没有在工程实施的建议"></a>

## Suggestions proposed but not implemented in the project

| Observation and goal | Suggested direction | Current verification status |
| --- | --- | --- |
| Many bright accents in the image | Establish one visual focal point and reduce secondary highlights such as paper and light tubes | Review suggestion |
| Schoolbags partially merge into the background | Separate the forms through local contours and background-brightness relationships | Actual lighting not modified |
| Rectangular windows approach pure white | Restrain window brightness so it contributes to the tonal hierarchy instead of taking attention | Exposure / materials not modified |
| Desks and chairs in the left foreground create a large occlusion | Improve silhouette and light–dark readability, assessed together with shot composition | Models / camera position not changed |
| Opening clarity and shot ending | Check the source of blur and the camera’s eased stop | Camera or rendering settings not modified |

These directions require comparison under fixed camera and rendering conditions; a single still frame cannot validate the entire animation.

<a id="改图交付和用户反馈"></a>

## Edited-image delivery and user feedback

In response to “edit it so I can see,” two visual-direction reference images were generated during the session. They are image-level references; no UE level, material, lighting, UV, animation, or rendering configuration was changed.

The user’s feedback, “I can’t even see the difference,” shows that the comparison at that point did not clearly communicate the intended improvement. The existence of generated reference images must not be recorded directly as a final approach approved by the user.

The user then specified a more concrete goal: ceiling cloud blending close to the effect they achieved with Hard Light in PS. The discussion consequently moved to the [Hard Light material and compositing approach](../2026-12-11-ceiling-hardlight/README.md), which remains a proposal and has not been implemented in UE.

<a id="本轮成果与后续入口"></a>

## Results of this round and next steps

- Frame reviews and visual-direction discussions for the normal / dream scenes were completed, retaining the user’s feedback that the edited images did not show enough difference.
- No remodeling or takeover of the UE project occurred, and this round added no engine-side implementation results.
- If work continues, implement one comparable change for a specific shot, save before-and-after frames under the same conditions, and record separately what actually changed in materials, lighting, exposure, or composition.
- Do not treat “achieving AAA-like quality” as a technical task that can be closed on assessment alone; use specific assets, shots, and repeatable comparisons as evidence of results.

