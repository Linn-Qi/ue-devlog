<!-- language-switch:start -->
<p align="right">
  <a href="i18n/en/Environment.md"><kbd>English</kbd></a> ·
  <a href="i18n/de/Environment.md"><kbd>Deutsch</kbd></a> ·
  <a href="Environment.md"><kbd>中文 ✓</kbd></a>
</p>
<!-- language-switch:end -->

<a id="focal-detail-dec09-11"></a>

## 重点资产精修、冷暖组织与最终画面

[完整过程与 22 张截图](records/environment/focal-detail-and-color-finishing/README.md) — 按镜头与受光区域细化门椅、UE 混色、商业授权模型的来源说明、书本逻辑复用、失败 UV 修改、达芬奇笑脸、红书包冷暖调整及印象派贴图方向。定稿指本轮选定画面，未覆盖其他未解决技术问题。

[![FIN21 | 2026-12-11 214003 — 作者选定的常态教室定稿画面](records/project/2026-12-14-focal-detail-finishing/images/21-preview.webp)](records/project/2026-12-14-focal-detail-finishing/images/21-original.png)

**FIN21 | 2026-12-11 214003 — 作者选定的常态教室定稿画面**


<a id="exterior-depth-nov29-dec03"></a>

## 远景补全与细节深化

[远景补全与细节深化](records/environment/exterior-depth-and-detail/README.md) — 2026-11-29 至 12-03：楼群、树带、近景 SpeedTree、操场贴图、前景框景与墙报；14 张历史截图和 1 张新生成的橡皮泥方法示意。


<a id="lookdev-nov23-28"></a>

## 11 月环境美术：贴图与材质整合

[完整过程与 15 张历史截图](records/environment/texturing-and-look-development/README.md) — Painter 拼贴、UV／材质槽检查、Sampler 取舍与 UE 光照整合；地板闪烁仍未解决。本记录不覆盖后来限定范围的成功或停止决定。


<a id="environment-art-pipeline"></a>

# 环境美术制作流程

## 专题｜从动态到构图与视觉焦点

[手绘色稿、黑白对照与梦境教室的构图演变](records/environment/composition-and-value-development/README.md)：先确定画面的注意力落点，再深化灯光与材质。附本批 6 张画面记录，区分本人决策和读图分析。

<a id="overview"></a>

## 概览

这一环境通过迭代制作流程完成，将环境叙事、灯光设计、技术验证和实时优化结合起来。

目标不仅是建立有视觉吸引力的场景，也要支持叙事传达、玩家导航和未来的玩法交互。

<a href="https://github.com/user-attachments/assets/e979823a-bf38-489a-a8a3-2e777af62d99"><img width="960" alt="屏幕截图 2026-05-22 113804" src="assets/previews/site/936246e1018fcf35.webp" /></a>
<a href="https://github.com/user-attachments/assets/730fa32b-0bd0-4bd8-a630-4da66ad75dfa"><img width="960" alt="屏幕截图 2026-05-31 163056" src="assets/previews/site/4bf462eb49a6c469.webp" /></a>


---

<a id="phase-1--whiteboxing--spatial-exploration"></a>

## 阶段 1——空间草模与空间探索

<a id="goal"></a>

### 目标

在投入资产和材质制作前，先建立整体空间结构。

<a id="workflow"></a>

### 流程

最初使用简单的白盒几何搭建环境。

重点包括：

* 房间比例
* 导航动线
* 相机构图
* 交互位置
* 叙事布局

这一阶段有意暂不追求最终视觉品质。

目的是尽早验证空间与玩家移动。

<a id="result"></a>

### 结果

在资产制作开始前建立了可游玩的环境结构。

<a href="https://github.com/user-attachments/assets/b44578e5-13c7-4a50-b31e-eedab33f29d8"><img width="960" alt="屏幕截图 2026-06-01 132706" src="assets/previews/site/b8c4f74e7ea14e14.webp" /></a>


---

<a id="word-20261214-lighting"></a>

## Word 过程图：教室场景与灯光预览

本组图片于 2026-12-14 从本人上传的 Word 文档中直接提取，用于展示相关制作阶段。原文没有逐图说明，分组依据画面内容；具体制作日期与版本尚未确认，不将这些截图视为下文某个特定版本的验收。保留原始像素与文件字节；小字清晰度受 Word 内嵌原图限制。

[全部 29 张图片与来源索引](records/project/2026-12-14-word-process-images/README.md)

[![IMG014 | UE 中的墙体与桌椅场景预览](assets/previews/site/ed650c6d19abb12e.webp)](https://github.com/Linn-Qi/ue-devlog/blob/main/records/project/2026-12-14-word-process-images/images/img014-acc6c828b42b.png?raw=true)

**IMG014｜UE 中的墙体与桌椅场景预览** · 534 × 351 px

[![IMG003 | UE 中的日光教室与桌椅材质预览](assets/previews/site/af668f923387a46e.webp)](https://github.com/Linn-Qi/ue-devlog/blob/main/records/project/2026-12-14-word-process-images/images/img003-a917a2521207.png?raw=true)

**IMG003｜UE 中的日光教室与桌椅材质预览** · 620 × 306 px

---

<a id="phase-2--lighting-exploration"></a>

## 阶段 2——灯光探索

<a id="challenge"></a>

### 挑战

场景很大程度依赖氛围与环境叙事。

灯光需要引导玩家注意，同时支撑叙事的情绪基调。

<a id="workflow-1"></a>

### 流程

灯光开发在白盒阶段后立即开始，没有等到制作末期。

主要目标：

* 建立视觉焦点
* 明确玩家导航路径
* 建立情绪对比
* 测试环境情绪

<a id="result-1"></a>

### 结果

在整合资产前建立了明确的视觉语言。

灯光因此成为设计过程的一部分，而不只是最后的润色。

<a href="https://github.com/user-attachments/assets/29368e38-3562-46a7-b587-290bf0bfa5da"><img width="960" alt="屏幕截图 2026-05-01 164334" src="assets/previews/site/ac4a2c5fcf94b56e.webp" /></a>
<a href="https://github.com/user-attachments/assets/614b42e9-7305-428f-adec-4198f6796cec"><img width="960" alt="屏幕截图 2026-05-01 164218" src="assets/previews/site/76104c8b1028f61a.webp" /></a>
<a href="https://github.com/user-attachments/assets/67b92759-9b4a-4111-a507-597f8eb0b8bf"><img width="960" alt="屏幕截图 2026-05-01 164425" src="assets/previews/site/a31400b60a8e1342.webp" /></a>

---

<a id="phase-3--large-scale-asset-integration"></a>

## 阶段 3——大规模资产整合

<a id="workflow-2"></a>

### 流程

环境布局与灯光方向确定后：

* 批量导入下载的资产
* 优先处理场景构图，再细化资产质量
* 初期组装暂不细化材质

目标是先评估：

* 场景密度
* 构图
* 视觉平衡
* 叙事潜力

之后再进入细化阶段。

<a id="result-2"></a>

### 结果

快速建立完整环境原型，以便更快地迭代和评估。

<a href="https://github.com/user-attachments/assets/e27de46d-4e73-4065-bbae-b1370aa3ec19"><img width="960" alt="屏幕截图 2026-05-03 211844" src="assets/previews/site/625ec835059de7b1.webp" /></a>


---

<a id="lighting-investigation"></a>

## 灯光方案调查

<a id="challenge-1"></a>

### 挑战

制作中测试了多种 Unreal Engine 灯光流程。

探索过的方案：

* 烘焙灯光
* 动态灯光
* Lumen

<a id="observation"></a>

### 观察

烘焙灯光在本项目中结果不够稳定，也降低了迭代速度。

<a id="final-decision"></a>

### 最终选择

项目采用了完全动态的灯光流程。

<a id="reasons"></a>

### 原因

* 迭代更快
* 更便于美术控制
* 更容易调试
* 兼容实时环境转换
* 支持梦境转换系统

<a id="result-3"></a>

### 结果

提高了流程灵活性，加快了场景开发。

<a href="https://github.com/user-attachments/assets/d97ec700-2a55-4bfa-bcbb-fda60f4300af"><img width="960" alt="屏幕截图 2026-05-06 135431" src="assets/previews/site/4c19812df6ec37e5.webp" /></a>
<a href="https://github.com/user-attachments/assets/71ce9f90-7d4a-451e-ac1d-474d37ec771e"><img width="960" alt="屏幕截图 2026-05-05 152921" src="assets/previews/site/c8b0be58744831a2.webp" /></a>
<a href="https://github.com/user-attachments/assets/21eb32e5-92a5-4bdd-bc7e-aa516ebb9e10"><img width="960" alt="屏幕截图 2026-05-05 115030" src="assets/previews/site/368560998f4a5390.webp" /></a>


---

<a id="environmental-animation"></a>

## 环境动画

<a id="challenge-2"></a>

### 挑战

静态环境在视觉上缺少生命感。

<a id="solution-a--alembic-animation"></a>

### 方案 A——Alembic 动画

环境中的布料运动在 Blender 中模拟，并通过 Alembic Cache 导出。

流程：

Blender 布料模拟

↓

Alembic 导出（.abc）

↓

Unreal Engine

<a id="advantages"></a>

### 优点

* 自然运动
* 真实的布料表现
* 搭建较快

<a id="limitations"></a>

### 限制

* 运行时控制有限
* 导出后难以修改

<a href="https://github.com/user-attachments/assets/da156dbf-6073-4b45-812a-9286c81d659a"><img width="960" alt="屏幕截图 2026-06-01 133533" src="assets/previews/site/be220f3d122d95df.webp" /></a>

---

<a id="solution-b--world-position-offset"></a>

### 方案 B——World Position Offset

另外使用 World Position Offset，直接在 Unreal Engine 中增加运动。

用途：

* 次级运动
* 轻微的环境运动
* 实时参数控制

<a id="final-workflow"></a>

### 最终流程

大幅运动：

* Alembic 动画

小幅运动：

* World Position Offset

这种混合流程兼顾真实感与运行时灵活性。

<a href="https://github.com/user-attachments/assets/80e0bad9-cc66-4ee0-88ff-26ca76cbb5cc"><img width="960" alt="屏幕截图 2026-06-01 103205" src="assets/previews/site/74ff5f3a8f97b84e.webp" /></a>


---

<a id="environment-validation"></a>

## 环境验证

<a id="challenge-3"></a>

### 挑战

随着场景复杂度增加，资产质量问题更加明显。

常见问题包括：

* 枢轴错误
* 碰撞错误
* 尺度不一致
* 导入资产损坏

<a id="solution"></a>

### 解决方案

制作过程中持续进行专项检查。

检查范围：

* 尺度
* 枢轴位置
* 碰撞设置
* 资产组织

<a id="result-4"></a>

### 结果

提高场景稳定性，减少了制作后期的调试时间。

<a href="https://github.com/user-attachments/assets/e70f7420-5355-42a8-8550-79a4976df625"><img width="698" alt="屏幕截图 2026-05-26 093216" src="assets/previews/site/d197f120b9f60430.webp" /></a>


---

<a id="visual-storytelling"></a>

## 视觉叙事

整个环境中，灯光和构图都被用作叙事工具。

设计考虑包括：

* 冷暖对比
* 玩家引导
* 视觉焦点
* 情绪氛围
* 叙事取景

目标是用环境设计支撑叙事，而不只是依靠对话或 UI。


<a href="https://github.com/user-attachments/assets/bd195f75-588b-4cf9-823c-a008d400a971"><img width="960" alt="屏幕截图 2026-06-01 091652" src="assets/previews/site/497fdc225253dd45.webp" /></a>
<a href="https://github.com/user-attachments/assets/582da198-44b1-48f6-a5ef-805daf117821"><img width="960" alt="屏幕截图 2026-05-12 212707" src="assets/previews/site/a50416076612ae50.webp" /></a>


---

<a id="key-takeaway"></a>

## 主要认识

环境制作从简单的场景组装发展为结构化流程，包括：

* 空间设计
* 灯光开发
* 资产整合
* 环境动画
* 技术验证
* 实时优化

最终结果结合美术方向与技术实现，形成交互式叙事环境。


<a id="2026-12-12-中文补充正常教室与梦境空间"></a>

## 2026-12-12 补充：正常教室与梦境空间

[查看场景制作、技术排错和分享完整复盘](records/project/2026-12-12-classroom-dream-retrospective/README.md)。新增中文稿记录正常／梦境完成画面的设计关系、作者与 Codex 的实际分工、Houdini 后续试错、灯光工具比较及社区展示，并预留逐张配图位置。旧日志保留，新问题按独立版本和证据记录。

---

<a id="2026-12-12近期教室镜头视觉评审"></a>

## 2026-12-12：近期教室镜头视觉评审

对常态教室与梦境解构／悬浮教室视频进行了帧图评审，讨论主视觉、轮廓分离、窗口亮度、次要亮点和镜头节奏，并按请求制作了图片方向参考。用户反馈改图差别不明显；之后目标细化为天花板彩云的强光混色。

本轮没有修改 UE 关卡、灯光、曝光、材质、UV 或动画。所谓“类 3A”是对所见画面的目标和评价，不认证整款游戏的制作规格或性能，详见[视频评审与参考图反馈](records/unreal/2026-12-11-classroom-visual/README.md)。
