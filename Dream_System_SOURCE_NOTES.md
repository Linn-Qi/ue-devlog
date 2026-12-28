<!-- language-switch:start -->
<p align="right">
  <a href="i18n/en/Dream_System.md"><kbd>English</kbd></a> ·
  <a href="i18n/de/Dream_System.md"><kbd>Deutsch</kbd></a> ·
  <a href="Dream_System.md"><kbd>中文 ✓</kbd></a>
</p>
<!-- language-switch:end -->

<a id="focal-detail-dec09-11"></a>

## 重点资产精修、冷暖组织与最终画面

[完整过程与 22 张截图](records/environment/focal-detail-and-color-finishing/README.md) — 按镜头与受光区域细化门椅、UE 混色、商业授权模型的来源说明、书本逻辑复用、失败 UV 修改、达芬奇笑脸、红书包冷暖调整及印象派贴图方向。定稿指本轮选定画面，未覆盖其他未解决技术问题。

[![FIN14 | 2026-12-10 212843 — 笑脸进入异变空间后的画面](records/project/2026-12-14-focal-detail-finishing/images/14-preview.webp)](records/project/2026-12-14-focal-detail-finishing/images/14-original.png)

**FIN14 | 2026-12-10 212843 — 笑脸进入异变空间后的画面**

[![FIN22 | 2026-12-11 220359 — DaVinci Resolve 中的异变教室与后期](records/project/2026-12-14-focal-detail-finishing/images/22-preview.webp)](records/project/2026-12-14-focal-detail-finishing/images/22-original.png)

**FIN22 | 2026-12-11 220359 — DaVinci Resolve 中的异变教室与后期**


<a id="lookdev-nov23-28"></a>

## 11 月环境美术：贴图与材质整合

[完整过程与 15 张历史截图](records/environment/texturing-and-look-development/README.md) — Painter 拼贴、UV／材质槽检查、Sampler 取舍与 UE 光照整合；地板闪烁仍未解决。本记录不覆盖后来限定范围的成功或停止决定。

[![LOOK13 | 梦境变形空间的美术阶段](records/project/2026-12-14-environment-lookdev/images/13-preview.webp)](records/project/2026-12-14-environment-lookdev/images/13-original.png)

复用 11 月 26 日的变形教室画面，只作视觉阶段证据，不代表蓝图或插件运行验收。


<a id="overview"></a>

## 概述

梦境转换系统用于在叙事序列中控制大范围的环境转换。

目标是在保持所有视觉变化同步的同时，将整个场景从常态环境转换为梦境状态。

该系统控制：

* 材质转换
* 灯光转换
* Sequencer 事件
* 环境效果
* 故事推进

并通过集中式管理器架构统一协调。

<a href="https://github.com/user-attachments/assets/0be5eef6-9744-44ad-bed0-6d2f0fd630f6"><img width="960" alt="屏幕截图 2026-05-31 163612" src="assets/previews/site/7a6816dd0a07b67c.webp" /></a>


---

<a id="word-20261214-dream"></a>

## Word 过程图：梦境空间的几何与画面

本组图片于 2026-12-14 从本人上传的 Word 文档中直接提取，用于展示相关制作阶段。原文没有逐图说明，分组依据画面内容；具体制作日期与版本尚未确认，不将这些截图视为下文某个特定版本的验收。保留原始像素与文件字节；小字清晰度受 Word 内嵌原图限制。

[全部 29 张图片与来源索引](records/project/2026-12-14-word-process-images/README.md)

[![IMG024 | Houdini 中的桌椅与房间变形预览](assets/previews/site/7f33685e516607c8.webp)](https://github.com/Linn-Qi/ue-devlog/blob/main/records/project/2026-12-14-word-process-images/images/img024-daf247766cf7.png?raw=true)

**IMG024｜Houdini 中的桌椅与房间变形预览** · 559 × 421 px

[![IMG025 | Houdini 房间结构弯曲预览](assets/previews/site/eec3d62f126c2a22.webp)](https://github.com/Linn-Qi/ue-devlog/blob/main/records/project/2026-12-14-word-process-images/images/img025-e470871bcb81.png?raw=true)

**IMG025｜Houdini 房间结构弯曲预览** · 927 × 475 px

[![IMG026 | UE 摄影机中的解构空间构图](assets/previews/site/e65a79a32952fa4d.webp)](https://github.com/Linn-Qi/ue-devlog/blob/main/records/project/2026-12-14-word-process-images/images/img026-838e20c902e5.png?raw=true)

**IMG026｜UE 摄影机中的解构空间构图** · 780 × 452 px

[![IMG023 | 暖色灯光下的解构教室预览](assets/previews/site/ea9557d0fc2ad025.webp)](https://github.com/Linn-Qi/ue-devlog/blob/main/records/project/2026-12-14-word-process-images/images/img023-08437cd11245.png?raw=true)

**IMG023｜暖色灯光下的解构教室预览** · 512 × 281 px

[![IMG027 | 暖光下的悬浮构件与教室画面](assets/previews/site/b895e7a1d2505c13.webp)](https://github.com/Linn-Qi/ue-devlog/blob/main/records/project/2026-12-14-word-process-images/images/img027-3bda865cbdc7.png?raw=true)

**IMG027｜暖光下的悬浮构件与教室画面** · 602 × 277 px

这些图展示几何与视觉状态，不单独证明 BP_DreamTransformManager、SceneCue 或其他控制器的实际接线。

---

<a id="design-goal"></a>

## 设计目标

转换需要呈现整个世界发生变化的感觉，而不是一个孤立物体的动画。

需求包括：

* 多种材质同时变化
* 灯光变化保持同步
* 故事事件自动触发
* 为后续扩展更多效果保留空间

---

<a id="dream-transformation-manager"></a>

## 梦境转换管理器

<a id="solution"></a>

### 解决方案

创建了专用的蓝图管理器：

**BP_DreamTransformManager**

该蓝图作为转换过程的全局控制器。

职责包括：

* 启动梦境事件
* 控制时序
* 触发材质转换
* 触发灯光转换
* 与 Sequencer 通信
* 协调全局状态变化

<a id="result"></a>

### 结果

所有转换逻辑得以集中管理，也更容易维护。

<a href="https://github.com/user-attachments/assets/57e31d72-7a50-481d-bd85-732930c5087e"><img width="960" alt="屏幕截图 2026-06-01 102503" src="assets/previews/site/dab43cc1992d9a07.webp" /></a>
<a href="https://github.com/user-attachments/assets/f2102a11-ba11-420e-bdfa-72bfdfb7981e"><img width="960" alt="屏幕截图 2026-06-01 102517" src="assets/previews/site/80b28c0afcafe429.webp" /></a>
<a href="https://github.com/user-attachments/assets/3ef622c9-f196-47f7-a605-9bcbc936cad1"><img width="960" alt="屏幕截图 2026-06-01 102848" src="assets/previews/site/f55434971d725a54.webp" /></a>


---

<a id="material-transition-workflow"></a>

## 材质转换工作流

<a id="challenge"></a>

### 挑战

场景中的数十种材质需要同时变化。

逐一手动管理材质会难以维护。

<a id="solution-1"></a>

### 解决方案

建立了共用的材质工作流。

材质暴露转换参数，并在两种视觉状态之间混合。

整个转换由一个全局数值控制。

<a id="result-1"></a>

### 结果

整个环境可以通过一个集中的控制源完成转换。

<a href="https://github.com/user-attachments/assets/edc05500-d05c-48df-bd9c-34e27c3dfd60"><img width="960" alt="屏幕截图 2026-06-01 103121" src="assets/previews/site/7037f812e369a77a.webp" /></a>


<a href="https://github.com/user-attachments/assets/862a8458-2cec-4b42-991d-6fac0e728f61"><img width="960" alt="屏幕截图 2026-05-28 215445" src="assets/previews/site/170c61946cc7ae95.webp" /></a>


---

<a id="sequencer-integration"></a>

## Sequencer 集成

<a id="goal"></a>

### 目标

让视觉转换与叙事事件同步。

<a id="workflow"></a>

### 工作流

将 Sequencer 集成到了梦境系统中。

由此可以让：

* 视频播放
* 相机事件
* 灯光变化
* 材质转换

在同一时刻发生。

<a id="result-2"></a>

### 结果

转换呈现为统一的电影化事件，而不是彼此独立的效果。

<a href="https://github.com/user-attachments/assets/81b09ac9-2aa0-4cf1-856d-272db88eb4f9"><img width="960" alt="屏幕截图 2026-06-01 135239" src="assets/previews/site/5d016c7d4e0db990.webp" /></a>


---

<a id="editor-preview-workflow"></a>

## 编辑器预览工作流

<a id="challenge-1"></a>

### 挑战

测试转换需要反复启动关卡并重播序列。

这明显拖慢了迭代速度。

<a id="solution-2"></a>

### 解决方案

直接在梦境系统中加入了自定义预览函数。

通过预览按钮，可以在编辑器中即时查看最终梦境状态。

<a id="benefits"></a>

### 优势

* 加快迭代
* 加快调试
* 更便于美术指导
* 即时获得视觉反馈

<a id="key-takeaway"></a>

### 核心经验

在视觉开发阶段，制作编辑器侧预览工具可以显著提高生产效率。

<a href="https://github.com/user-attachments/assets/4eaf0749-cab7-4931-ae25-82b7fd555815"><img width="960" alt="屏幕截图 2026-06-01 140213" src="assets/previews/site/c6c0bcf5d4d49161.webp" /></a>


---

<a id="mirror-trigger-system"></a>

## 镜子触发系统

<a id="goal-1"></a>

### 目标

以镜子交互作为进入梦境状态的叙事触发点。

<a id="workflow-1"></a>

### 工作流

镜子事件会触发：

* 延迟事件
* 物体动画
* 可见性变化
* 梦境转换管理器

系统通过串联蓝图事件，形成分阶段的转换序列。

<a id="result-3"></a>

### 结果

梦境转换成为叙事体验的一部分，而不只是简单的视觉效果。

<a href="https://github.com/user-attachments/assets/137d6404-e614-49f6-8cdd-f0723ee383d9"><img width="960" alt="屏幕截图 2026-06-01 135516" src="assets/previews/site/72d5a9ca35635ab1.webp" /></a>


---

<a id="state-persistence"></a>

## 状态保留

<a id="challenge-2"></a>

### 挑战

序列结束后，已经转换的物体会恢复原始状态。

<a id="solution-3"></a>

### 解决方案

修改了 Sequencer 设置，使播放结束后保留转换后的状态。

由此可以让环境持续保持在梦境状态中。

<a id="result-4"></a>

### 结果

序列完成后，转换后的世界状态仍然保留。

<a href="https://github.com/user-attachments/assets/63df3911-a9c9-44fd-b3ba-f5b3eaa3365f"><img width="960" alt="屏幕截图 2026-06-01 135807" src="assets/previews/site/3afb2d38ecfdb7ad.webp" /></a>


---

<a id="technical-highlights"></a>

## 技术亮点

* 全局蓝图管理器
* 集中式转换控制
* 材质参数工作流
* Sequencer 集成
* 编辑器预览工具
* 镜子触发事件
* 状态保留系统

---

<a id="key-takeaway-1"></a>

## 核心经验

梦境转换系统的作用已超出简单的视觉效果。

它发展为一个集中式框架，通过单一且可扩展的系统控制环境转换、叙事推进、材质变化和电影化事件。


<a id="2026-12-12-中文补充scenecue-与现有梦境蓝图的区别"></a>

## 2026-12-12 中文补充：SceneCue 与现有梦境蓝图的区别

[查看完整制作与插件复盘](records/project/2026-12-12-classroom-dream-retrospective/README.md)。上文是仓库已有的 Blueprint Manager／材质／Sequencer 工作，不应直接当作 SceneCue C++ 插件实现或 BP_Lighting_Dream 父类的证据。新复盘分别记录 Cue 通道时序、受限 Preview／Restore、自带 SkyRig，以及 WorldLook 对照。两份上传插件包没有个人 uasset／umap，当前满意效果的具体蓝图、Cue 和绑定仍需单独归档。

<a id="2026-12-12-技术补记原蓝图scenecue-与凉亭-hda-分开"></a>

## 2026-12-12 技术补记：原蓝图、SceneCue 与凉亭 HDA 分开

同日完整复盘已记录 SceneCue／WorldLook 的实际上传包比较和分享准备，见[插件定位与来源说明](records/project/2026-12-12-classroom-dream-retrospective/05-sharing-and-attribution.md)。本会话早期口述“Dream 天气蓝图”不能替代这些具体资产身份，也不把它们与本页原 `BP_DreamTransformManager` 自动合并。

另有[凉亭 HDA 封装](records/houdini/2026-12-11-pavilion-hda/README.md)任务：仅源脚本与离线检查已准备，尚无真实 HDA 和 UE Bake 验收。SceneCue 的类加载、分享 ZIP 或社区展示不能作为该 HDA 的完成证据。


<a id="photoshop-to-dream-art"></a>

## 空间推敲与异变教室的精修起点

[Photoshop 拼贴、走廊复用、Blender 窗帘与明亮条件下的调光](records/environment/exterior-depth-and-detail/README.md#photoshop-reuse-and-lighting)。本人口述在这一阶段复用了此前 Dream System，并行推敲常态与异变画面，下一步转向精细痕迹和表面塑造。分卷现已补齐；211003 与 230903 分别记录 12 月 8 日的常态和异变视觉状态，不代表完整过渡动画、蓝图或插件运行验收。

[![PS10 | 常态教室的进一步光色整合](records/project/2026-12-14-photoshop-reuse-lighting/images/10-preview.webp)](records/project/2026-12-14-photoshop-reuse-lighting/images/10-original.png)

**2026-12-08 211003 — 常态教室的进一步光色整合**

[![PS11 | 异变教室的整体视觉阶段](records/project/2026-12-14-photoshop-reuse-lighting/images/11-preview.webp)](records/project/2026-12-14-photoshop-reuse-lighting/images/11-original.png)

**2026-12-08 230903 — 异变教室的整体视觉阶段**
