<!-- language-switch:start -->
<p align="right">
  <a href="../../../../../records/project/2026-12-12-classroom-dream-retrospective/01-scene-and-workflow.md"><kbd>中文</kbd></a> ·
  <a href="01-scene-and-workflow.md"><kbd>English ✓</kbd></a> ·
  <a href="../../../../de/records/project/2026-12-12-classroom-dream-retrospective/01-scene-and-workflow.md"><kbd>Deutsch</kbd></a>
</p>
<!-- language-switch:end -->

<a id="01场景与创作过程"></a>

# 01 | Scene and Creative Process

[Back to Overview](README.md)

<a id="1-从熟悉的教室到失去秩序的梦境"></a>

## 1. From a Familiar Classroom to a Dream Without Order

The latest two images establish two states of the same space. The normal classroom contains arranged desks and chairs, window frames, curtains, a blackboard, a teacher’s desk, a bookcase, and everyday objects on the desks. Yellow-green colors outside the windows and warm indoor colors create a relatively settled atmosphere; old wooden surfaces, metal, and schoolbags give the image signs of use.

The dream retains recognizable clues such as chair backs, fluorescent tubes, schoolbags, and books, but makes them float and tilt within a bent or fragmented space. A purple-blue background and strong golden light nearby create a different visual mood. The connection between the states comes from the continuity of object identity, rather than a change in light color alone.

These descriptions are based on images supplied by the user. Still frames support judgments about composition, object relationships, and color; video is still needed to show the pacing of the full spatial transformation.

<!-- 图 01 与图 02：完成画面对照，见 images/README.md -->
> To be added: side-by-side views of the normal classroom and dream classroom, retaining each full composition.

<a id="2-作者与工具分别做了什么"></a>

## 2. What the Author and the Tools Each Did

| Stage | Work Continuously Undertaken by the Author | Role of AI/Software |
| --- | --- | --- |
| Visual direction | Establishing the classroom/dream contrast, light and color, spatial mood, and selecting final images | AI helped discuss expression and shot proposals |
| Assets and scene | Choosing and adjusting models, arranging desks, chairs, books, paper, schoolbags, and environmental details | Blender/Houdini constructed, refined, or generated geometry; some objects came from external assets |
| Materials and lighting | Actual adjustment in Painter and UE, judging texture coverage, color, scale, and spatial readability | AI helped with scripts and parameter organization; the engine handled rendering and Blueprint control |
| Technical issues | Providing actual projects, running scripts, supplying screenshots and errors, and identifying ineffective or out-of-scope changes | AI analyzed archives, wrote patches, and organized evidence; its errors also needed correction |
| Quality and scope | Requiring successful results to be preserved, restricting changes to the target, and deciding when to stop a failed approach | Documentation and checks support the next handoff; they do not replace on-site judgment |
| Public presentation | Deciding which results to show, thanking reference authors and community support, and disclosing Codex involvement | AI helped prepare comparison tables, German text, and sharing instructions |

The author’s work cannot be reduced to “only adjusting colors,” nor does that justify describing every technical detail as independently hand-coded by the author. An accurate record must accommodate scene design, tool requirements, integration and troubleshooting, AI implementation, and external references together.

<a id="3-项目工作流"></a>

## 3. Project Workflow

```text
场景意图／参考
  → Blender／Houdini 资产与动画
  → 静止 UV、材质语义与导出准备
  → Substance 3D Painter 绘画
  → UE 导入、材质绑定、灯光与镜头
  → 正常／梦境状态和转场
  → 实机观察、修订、记录
```

This is not an identical production line for every asset. External FBX files, for example, come with their own UVs and materials; cached animation, procedurally page-turning books, and static bookcases need different treatment. Index-copying methods that worked early on lose their prerequisites when a new Boolean changes topology.

Houdini work also explored parametric asset generation: from directly generating models that were difficult to use, through repeated geometry and UV corrections, to node parameter panels and UE integration. The validated pavilion example and its limitations remain in the [AI Workflow Record](../../houdini/2026-12-06-ai-workflow/README.md); this summary does not add it as an asset already used in the final classroom.

<a id="4-为什么制作中有很多看起来只加一点的返工"></a>

## 4. Why “Just a Small Addition” Caused So Much Rework

In an already textured scene, adding two screws, cutting a hole, or replacing a book can simultaneously alter geometry topology, group order, material paths, and UV reference correspondence. The author sees a local detail change, while the old pipeline may depend on point/face order across the entire chain.

This development therefore involved both visual iteration and learning production constraints: which parameters can be adjusted at the end, which affect upstream reduction, and which must be decided before texturing. Failure must not be presented as the establishment of a procedural system stable under arbitrary changes.

<a id="5-展示与镜头讨论"></a>

## 5. Presentation and Shot Discussions

The user proposed using YouTube video and original shot footage as the main presentation, then deciding whether to add still images. One discussed shot outline was: schoolbag or desk detail establishing familiarity → wide view of the normal classroom → transition retaining recognizable objects → low-angle movement through the dream → details of floating objects.

This was a discussion proposal; there is no evidence that these five shots were completed in that form. Existing community screenshots confirm that the author shared normal/dream images and a video preview of about 10 seconds; this session did not read the video frame by frame.

Images and video serve different purposes: stills clarify materials, composition, and the two states; video demonstrates transformation, spatial motion, and lighting timing. A portfolio can retain a small number of comparison images and provide a video entry point without uploading many similar angles.

<!-- 图 03：材质与物件细节；图 04：社区展示或视频缩略图 -->
> To be added: desk/chair and schoolbag close-ups, public video links, and a community-showcase screenshot. Links will be added after the author confirms them.

<a id="6-当前作品表达与工具表达分开"></a>

## 6. Separate Presentation of the Work from Presentation of the Tool

The work’s identity comes from the relationship between the familiar classroom and distorted dream, and from specific arrangements of light, color, space, and objects. SceneCue’s distinguishing features concern channel timing, preview restoration within a limited scope, and its included Rig. The former concerns imagery and narrative, the latter a workflow tool. A finished image cannot prove the entire plugin implementation, and code size alone cannot assess the scene’s achievement.

A later tool demonstration should directly show the state before and after Preview, the timing of different channel curves, and which values Restore actually restores. A presentation of the artwork should let camera movement, lighting, and spatial transformation carry the main explanation.

<a id="本会话视觉评审与强光方案补记"></a>

## Addendum: Visual Review and Strong-Light Proposal in This Session

The [Normal/Dream Video Review](../../unreal/2026-12-11-classroom-visual/README.md) preserves two versions of image references and the user’s feedback that “the difference is not obvious”; [Ceiling Hard Light](../../unreal/2026-12-11-ceiling-hardlight/README.md) records formulas, nodes, and color-space limits. Neither item modified the UE project in this round or changes this page’s existing visual/presentation evidence.

