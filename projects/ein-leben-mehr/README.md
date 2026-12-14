<!-- language-switch:start -->
<p align="right">
  <a href="../../i18n/en/projects/ein-leben-mehr/README.md"><kbd>English</kbd></a> ·
  <a href="../../i18n/de/projects/ein-leben-mehr/README.md"><kbd>Deutsch</kbd></a> ·
  <a href="README.md"><kbd>中文 ✓</kbd></a>
</p>
<!-- language-switch:end -->

# Ein Leben Mehr

**环境美术、灯光与程序化制作**

[← 返回作品集](../../README.md)

一个以教室为核心的叙事环境项目。我把日常空间与异变空间作为两种视觉状态，通过构图、灯光、表面材质及程序化运动建立联系。

[![常态教室](../../records/project/2026-12-14-selected-covers/images/03-preview.webp)](../../records/project/2026-12-14-selected-covers/images/03-original.png)

[![异变教室](../../records/project/2026-12-14-selected-covers/images/02-preview.webp)](../../records/project/2026-12-14-selected-covers/images/02-original.png)

## 我的职责

负责场景构图、灯光与色彩、资产制作和整合、Painter 表面处理，以及 Houdini 程序化系统与 UE 蓝图接入。后期部分代码与节点操作由 AI／Codex 辅助；制作目标、视觉判断和结果检查由我负责。

<a id="environment-lighting"></a>

## 环境与灯光制作

### 构图与空间层次

先用手绘色稿和灰度对照确定明度结构，再用前景遮挡、中景桌椅和窗外远景组织观看顺序。异变动画的家具方向和空间曲线围绕主亮区展开。

[查看色稿、场景迭代与最终画面](../../records/environment/composition-and-value-development/README.md)

### 灯光、色彩与重点细节

以窗光建立教室的明暗层次，用木材暖色与阴影冷色分区。精修集中于前景门、受光椅子及视觉焦点附近的资产；通过 Painter 纹理和 UE 材质混色统一表面表现。

[查看重点资产与表面精修](../../records/environment/focal-detail-and-color-finishing/README.md)

## 程序化系统如何支持画面

桌椅与教室壳体拆分为可调部件，通过控制点和 HDA 参数控制尺寸与布局；已有壳体规则也复用于走廊。小型资产由 Python／节点规则辅助生成，再按镜头需要筛选和调整。

[![HDA](../../records/project/2026-12-14-word-process-images/images/img017-a851ea47f401.png)](../../records/houdini/modeling-and-initial-motion/README.md)

### 动画与引擎整合

变形流程分离静止 UV 参考与动态几何，并按面角关系检查贴图对应。已记录的教室版本完成 40 帧导出；Alembic Geometry Cache 在 UE 中通过 Sequencer 播放，Dream System 组织环境状态转换。

## 技术拆解

| 制作环节 | 对应记录 |
| --- | --- |
| 参数化建模与 HDA | [参数化建模与 HDA](../../records/houdini/modeling-and-initial-motion/README.md) |
| 动画 UV 与纹理连续性 | [动画 UV 与纹理连续性](../../records/houdini/uv-and-material-workflow/README.md) |
| 代码辅助资产 | [代码辅助资产](../../records/houdini/code-assisted-prop-production/README.md) |
| 蓝图交互与 UI | [蓝图交互与 UI](../../UI_System.md) |
| 环境状态转换 | [环境状态转换](../../Dream_System.md) |

[完整制作过程](../../records/project/classroom-process-guide/README.md)

<details>
<summary>制作记录与验证范围</summary>

各版本的缓存成本、拓扑修改影响和未完成尝试保留在制作档案中，可按具体问题查阅。

[研究与制作档案](../../RESEARCH_ARCHIVE.md) · [当前技术状态、排错与停止决策](../../RECENT_WORK.md)

</details>

[← 返回作品集](../../README.md)
