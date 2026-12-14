<!-- language-switch:start -->
<p align="right">
  <a href="../../i18n/en/projects/ein-leben-mehr/README.md"><kbd>English</kbd></a> ·
  <a href="../../i18n/de/projects/ein-leben-mehr/README.md"><kbd>Deutsch</kbd></a> ·
  <a href="README.md"><kbd>中文 ✓</kbd></a>
</p>
<!-- language-switch:end -->

# Ein Leben Mehr

**叙事环境、交互与技术美术 · 主项目**

[← 返回个人作品集](../../README.md) · [能力总览](../../CAPABILITIES.md)

[![Ein Leben Mehr — Demo](../../records/project/2026-12-14-selected-covers/images/01-preview.webp)](../../records/project/2026-12-14-selected-covers/images/01-original.png)

我在 UE5 中制作常态教室与异变空间，贯通环境美术、灯光、材质、Houdini 程序化资产和蓝图交互。下面先看两种空间状态，再按兴趣进入制作与技术记录。

| 常态教室 | 异变空间 |
| --- | --- |
| [![常态教室](../../records/project/2026-12-14-selected-covers/images/03-preview.webp)](../../records/project/2026-12-14-selected-covers/images/03-original.png) | [![异变教室](../../records/project/2026-12-14-selected-covers/images/02-preview.webp)](../../records/project/2026-12-14-selected-covers/images/02-original.png) |

### 环境美术展示

[![废墟空间](../../records/project/2026-12-14-selected-covers/images/05-preview.webp)](../../Environment.md)

[查看环境制作记录 →](../../Environment.md)

## 我的工作

空间与构图、灯光和表面色彩；资产制作与跨软件整合；程序化生成、UV 排错和蓝图系统研发。后期由 AI／Codex 辅助部分代码与节点操作，我负责目标、审美判断、检查与流程取舍。

## 代表性技术成果

### 1. 参数化教室资产系统

**目标** — 让桌椅与教室壳体适应尺寸、数量和空间布局变化。

**方法** — 拆分桌面、支撑和壳体部件，以控制点组织位置与高度，将尺寸和开口参数暴露到 HDA 接口；复用壳体规则生成走廊。

**结果与验证** — 已制作可调桌椅与房间壳体，并记录 Houdini Engine 参数操作。下面展示 UE 中的房间参数面板。

[![参数化教室资产系统](../../records/project/2026-12-14-word-process-images/images/img017-a851ea47f401.png)](../../records/project/2026-12-14-word-process-images/images/img017-a851ea47f401.png)

[技术方法与过程](../../records/houdini/modeling-and-initial-motion/README.md)

### 2. 动画 UV：静止参考与动态几何分离

**目标** — 在变形动画中保留贴图对应，并控制拓扑修改对已有材质的影响。

**方法** — 在静止参考分支展开 UV，动态分支保留当前几何位置；按面和局部面角检查对应，再复制 UV。用棋盘格检查朝向、密度和拉伸。

**结果与验证** — 历史教室版本完成了正确 UV 接回动画与 40 帧导出。后续灯位修复在本机第 1 帧求值通过，最终 UV 越界角点为 0；再次修改上游灯位后仍出现回归，不能视为任意拓扑均已兼容。

[![动画 UV：静止参考与动态几何分离](../../records/project/2026-12-14-word-process-images/images/img025-e470871bcb81.png)](../../records/project/2026-12-14-word-process-images/images/img025-e470871bcb81.png)

[技术方法与过程](../../records/houdini/uv-and-material-workflow/README.md) · [参考更新实测与后续回归](../../records/houdini/2026-12-06-classroom-lights-uv/README.md)

### 3. Geometry Cache 与 UE 场景整合

**目标** — 把 Houdini 运动结果带入 UE，纳入镜头编排与常态／异变空间制作。

**方法** — 导出 Alembic，作为 Geometry Cache 导入 UE，通过 Sequencer 播放；对齐帧率和采样范围，再与灯光、材质及 Dream System 共同组织场景。

**结果与验证** — 已有引擎导入和 Sequencer 播放记录，并用于教室制作。历史椅子与房间缓存约为 2 GB、4 GB，暴露了整体细分与缓存体积的生产成本；缓存动画的 Gameplay 碰撞需另行处理。

[![Geometry Cache 与 UE 场景整合](../../records/project/2026-12-14-word-process-images/images/img024-daf247766cf7.png)](../../records/project/2026-12-14-word-process-images/images/img024-daf247766cf7.png)

[技术方法与过程](../../Houdini_SOURCE_NOTES.md#word-20261214-engine)

## 制作方法与技术拆解

| 方向 | 详细记录 |
| --- | --- |
| 环境美术全过程 | [图文过程总览](../../records/project/classroom-process-guide/README.md) |
| 程序化资产与 UV | [Houdini](../../Houdini.md) |
| 蓝图交互与 UI | [原有完整开发记录](../../UI_System.md) |
| 梦境转换 | [Dream System](../../Dream_System.md) |
| 贴图与材质 | [材质记录](../../Material.md) · [Painter Python](../../Substance_Painter_AI_Codec.md) |
| 打包与部署 | [完整记录](../../Packaging.md) |
| 当前技术状态 | [结果、失败与待验证项](../../RECENT_WORK.md) |

从感兴趣的方向开始阅读，案例中包含过程图、制作方法与遇到的问题。

[← 返回个人作品集](../../README.md)
