<!-- language-switch:start -->
<p align="right">
  <a href="i18n/en/CAPABILITIES.md"><kbd>English</kbd></a> ·
  <a href="i18n/de/CAPABILITIES.md"><kbd>Deutsch</kbd></a> ·
  <a href="CAPABILITIES.md"><kbd>中文 ✓</kbd></a>
</p>
<!-- language-switch:end -->

# 能力与制作职责

**Technical Environment Artist | Environment · Lighting · Procedural Systems**

我专注于 UE5 环境美术、灯光与 Houdini 程序化环境，将建筑空间与绘画训练用于构图、材质和实时场景制作。

[← 返回作品集](README.md) · [Ein Leben Mehr](projects/ein-leben-mehr/README.md)

## 环境美术与视觉开发

**生产问题：** 在有限制作时间内，把空间、光色和重点资产组织成可读的画面。

通过手绘色稿、灰度检查与建筑图板式拼贴确定观看顺序；在 Painter 处理表面纹理，再在 UE 调整灯光与冷暖。精修集中在前景和主亮区，远景使用与镜头需求匹配的资产和假景。

[色稿、UE 迭代与最终画面对照](records/environment/composition-and-value-development/README.md) · [环境制作](Environment.md)

## 手绘与数字板绘

通过人物全身造型、头像上色与正侧面结构练习，表达对轮廓、比例、体积、明暗和配色的观察。这些绘画训练也用于环境构图、材质区分与灯光判断。

[查看独立美术作品章节](ARTWORK.md)

## 灯光与材质开发

**制作重点：** 用窗光、明暗层次和冷暖关系建立空间氛围，并让重点资产在画面中清晰可读。

在 UE 中协调光照与材质颜色，以 Painter 制作木材、墙面和前景资产的表面细节。通过受光区域与镜头距离分配精修工作量，使纹理和反射服务于整体构图。

[重点资产与冷暖精修](records/environment/focal-detail-and-color-finishing/README.md) · [贴图与场景整合](records/environment/texturing-and-look-development/README.md)

## 程序化环境与资产管线

**生产问题：** 资产参数变化后，如何维持对象组织、动画、UV 和输出之间的对应。

以 Houdini 部件结构、控制点、HDA 参数和 Python／节点规则制作桌椅、教室壳体与小型道具；研究参考 UV 与动态几何的面角对应，并将动画通过 Geometry Cache 接入 UE。记录中同时保留缓存体积、拓扑改动和材质槽回归的实际代价。

[参数化资产与动画输出](records/houdini/modeling-and-initial-motion/README.md) · [动画 UV 管线](records/houdini/uv-and-material-workflow/README.md) · [代码辅助道具](records/houdini/code-assisted-prop-production/README.md)

## UE 蓝图与实时场景系统

**生产问题：** 将场景状态、交互 UI、材质转换与镜头播放组织为可复用系统。

项目包含 PlayerController 交互架构、Blueprint Interface 通信、UI 状态管理和 Dream System 环境转换；Geometry Cache 负责缓存动画播放。各系统的实现与当前状态分别进入对应技术记录。

[手写 UI 与交互记录](UI_System.md) · [Dream System](Dream_System.md) · [打包与部署](Packaging.md) · [近期验证结果](RECENT_WORK.md)

## 跨软件视觉与灯光｜2024 毕业作品

**生产问题：** 将参数化空间、生成视觉与灯光组织到同一实时展演环境。

使用 Rhino／Grasshopper 构建空间形体，TouchDesigner 制作粒子视觉，UE 承接模型、媒体投影与 DMX Fixture Patch，并尝试 MagicQ 灯光控制。案例保留 **27 张原始过程图**。原工程已遗失，现有录屏与截图展示历史成果；具体控制协议和实时同步没有可重跑的工程验证。

[查看毕业作品与实现过程](records/virtual-production/2024-realtime-audiovisual-dmx/README.md)

## 制作职责与协作方式

视觉方向、构图、灯光、资产选择、结果检查与工作流取舍由我负责。早期跨软件和数字人实验为独立学习；后期部分代码和节点研发使用 AI／Codex 辅助。具体完成范围以各案例的结果为准。


[研究与制作档案](RESEARCH_ARCHIVE.md)
