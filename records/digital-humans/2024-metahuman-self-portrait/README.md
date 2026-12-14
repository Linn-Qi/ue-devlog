<!-- language-switch:start -->
<p align="right">
  <a href="../../../i18n/en/records/digital-humans/2024-metahuman-self-portrait/README.md"><kbd>English</kbd></a> ·
  <a href="../../../i18n/de/records/digital-humans/2024-metahuman-self-portrait/README.md"><kbd>Deutsch</kbd></a> ·
  <a href="README.md"><kbd>中文 ✓</kbd></a>
</p>
<!-- language-switch:end -->

# 2024｜MetaHuman 肖像角色与面部控制尝试

> 早期独立研究 · 可选补充案例 · 2024-05-21 至 05-22

这次研究的目标是制作一个以我本人为参照的数字角色。我先在 Blender 中获取／准备脸部模型，再把模型带入 MetaHuman 的脸部形状流程，继续调整五官和角色外观，并尝试用 Live Link Face 控制面部。这里的 Blender 获取步骤来自本人口述，具体采集设备和重建算法未记录。

[能力总览](../../../CAPABILITIES.md) · [另一项早期研究：视听与灯光](../../virtual-production/2024-realtime-audiovisual-dmx/README.md)

**本页目录**

- [1. 从脸部模型到 MetaHuman](#mh-section-1)
- [2. 面部控制与角色呈现](#mh-section-2)
- [3. 为什么没有继续采用](#mh-section-3)
- [4. 与后来 AI 协作研究的关系](#mh-section-4)
- [5. 四张原始过程图](#mh-section-5)

<a id="mh-section-1"></a>

## 1. 从脸部模型到 MetaHuman

201759 展示 UE 中的脸部网格与材质／显示状态。093646 则同时保留脸部模型和 MetaHuman 角色界面。两张图记录了网格与角色制作阶段，不把可见的斑驳外观直接判定为已确认的拓扑错误，也不从截图补出完整 Mesh to MetaHuman 参数。

<a id="mh-section-2"></a>

## 2. 面部控制与角色呈现

我尝试用 Live Link Face 控制 MetaHuman，希望得到接近自己的“一比一”肖像角色。132447 显示摄像画面与数字脸部对照，213053 展示全身角色。不同截图中的测试形象不必然是同一个最终角色；“一比一”表示我的目标与当时的主观成果评价，不是脸部尺寸或动画精度测量。

截图与口述支持“尝试过面部控制”的记录，但没有完整连接日志、录制视频或曲线数据，不能据此确认全部表情、端到端延迟或任何特定标定流程。

<a id="mh-section-3"></a>

## 3. 为什么没有继续采用

当时我认为角色资源负担过重，面部／五官控制效果也未达到自己的预期，因此停止继续尝试，没有把 MetaHuman 作为后续采用的角色生产流程。没有记录确切文件大小、显存或帧率，所以不将“模型太大”误写成某个数值，也不等同于人物身高或空间比例错误。

这是针对我当时条件和测试结果的取舍，不是 MetaHuman 普遍不可用的结论。该实验保留为研究经验，不作为当前完整角色管线已经投入使用的证明。

<a id="mh-section-4"></a>

## 4. 与后来 AI 协作研究的关系

按我本次回顾，这项人物研究与早期视听／灯光作品都发生在没有 AI 辅助的独立学习阶段：一点点理解软件、节点和视觉结果。后来我借助 AI／Codex 扩大了代码、节点和流程实验的范围，也加快了迭代；制作目标、审美判断、验收与是否继续采用某条路线，仍由我负责。

这两项历史案例补充了当前作品集的来源背景，不与后来的游戏环境项目混为同一条生产线。

<a id="mh-section-5"></a>

## 5. 四张原始过程图

[![MH01 | 2024-05-21 201759 — 脸部网格与 UE 显示状态](../../project/2026-12-14-metahuman-study/images/01-preview.webp)](../../project/2026-12-14-metahuman-study/images/01-original.png)

**MH01 | 2024-05-21 201759 — 脸部网格与 UE 显示状态**

[![MH02 | 2024-05-22 093646 — 脸部模型与 MetaHuman 角色制作](../../project/2026-12-14-metahuman-study/images/02-preview.webp)](../../project/2026-12-14-metahuman-study/images/02-original.png)

**MH02 | 2024-05-22 093646 — 脸部模型与 MetaHuman 角色制作**

[![MH03 | 2024-05-22 132447 — 摄像画面与数字脸部控制对照](../../project/2026-12-14-metahuman-study/images/03-preview.webp)](../../project/2026-12-14-metahuman-study/images/03-original.png)

**MH03 | 2024-05-22 132447 — 摄像画面与数字脸部控制对照**

[![MH04 | 2024-05-22 213053 — 全身角色呈现](../../project/2026-12-14-metahuman-study/images/04-preview.webp)](../../project/2026-12-14-metahuman-study/images/04-original.png)

**MH04 | 2024-05-22 213053 — 全身角色呈现**

[原图与来源校验](../../project/2026-12-14-metahuman-study/manifest.json)
