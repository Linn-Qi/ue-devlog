<!-- language-switch:start -->
<p align="right">
  <a href="../../../i18n/en/records/houdini/code-assisted-prop-production/README.md"><kbd>English</kbd></a> ·
  <a href="../../../i18n/de/records/houdini/code-assisted-prop-production/README.md"><kbd>Deutsch</kbd></a> ·
  <a href="README.md"><kbd>中文 ✓</kbd></a>
</p>
<!-- language-switch:end -->

# 代码辅助程序化资产：生成规则、控制接口与质量检查

为提高环境道具的迭代效率，我将书柜、书本、展示板和窗帘的制作需求转化为 Houdini 节点与 Python 生成规则。目标是让资产在外形生成之后，仍能按尺寸、数量、材质和运动要求继续修改。

[← 项目介绍](../../../projects/ein-leben-mehr/README.md) · [Houdini](../../../Houdini.md)

[资产规则与模块划分](#pro-1) · [书柜与书本：按对象身份组织运动](#pro-2) · [展示板与窗帘：参数替代重复修改](#pro-3) · [质量与性能问题](#pro-4) · [可复用的工作方法](#pro-5)

<a id="pro-1"></a>

## 资产规则与模块划分

| 模块 | 主要内容 |
| --- | --- |
| 几何结构 | 构件尺寸、层级关系、重复与排列 |
| 语义分类 | 书柜主体、书封／书页、纸张和附属件 |
| 表面准备 | UV、材质集与纹理尺度 |
| 动画控制 | 对象身份、启动时间、位移和局部变化 |
| 输出 | 当前场景预览、导出及 UE 整合 |

我负责需求拆解、结构与参数选择、视觉评价和修改验收；Codex 协助编写 Python、连接节点并处理重复操作。

<a id="pro-2"></a>

## 书柜与书本：按对象身份组织运动

书柜由主体、层板和书本组成。书本动画需要让同一本书的全部构件保持一致运动，因此控制逻辑围绕书本身份组织，而不是逐点独立随机。

原型代码使用对象 ID 派生随机种子，决定参与对象、启动延迟和移动距离；通过 `hou.frame()` 读取时间，再计算当前帧的位置。这样可在统一规则下形成差异，并保留调整运动节奏的入口。

这里生成的是可控的程序化运动。将物体附着到已有动画父级时，还需要使用实际父变换；后续项目另行采用双 Stash／静止姿态方法处理刚体跟随。

[![书柜与书本：按对象身份组织运动](../../project/2026-12-14-art-and-code-props/images/07-preview.webp)](../../project/2026-12-14-art-and-code-props/images/07-original.png)

<a id="pro-3"></a>

## 展示板与窗帘：参数替代重复修改

展示板按框体、纸张和附属件组织，常用控制包括尺寸、数量、间距与随机分布。窗帘则围绕整体尺寸、绑带与褶皱形态展开。

把常用操作暴露为参数，能减少反复解释和修改整段代码的成本。复杂规则仍需要明确职责，避免把不相关控制集中到一个难以维护的节点里。

[![展示板与窗帘：参数替代重复修改](../../project/2026-12-14-art-and-code-props/images/08-preview.webp)](../../project/2026-12-14-art-and-code-props/images/08-original.png)

<a id="pro-4"></a>

## 质量与性能问题

这轮研发暴露了几类生产问题：

- **几何规模：**细分和重复构件容易使资产体量失控。
- **表面重叠：**共面或重叠部件进入 UE 后可能产生闪烁。
- **材质组织：**几何可见不代表材质槽、Texture Set 和 UV 已经可用。
- **修改成本：**缺少清楚参数的长代码，仍需要重新理解和排查。

我也测试过代码生成树，但轮廓与场景要求不匹配，最终未采用。这使我的评判标准从“是否生成成功”转向“能否修改、贴图、输出并持续使用”。

[![质量与性能问题](../../project/2026-12-14-art-and-code-props/images/06-preview.webp)](../../project/2026-12-14-art-and-code-props/images/06-original.png)

<a id="pro-5"></a>

## 可复用的工作方法

建立几何规则 → 明确对象与材质分类 → 准备 UV → 添加控制 → 跨软件检查。书柜、书本和展示板等实验成为后续资产研发的基础；具体版本、参数和过程图保留在制作笔记中。

---

<a id="read-1"></a>
<a id="read-2"></a>
<a id="read-3"></a>
<a id="read-4"></a>
<a id="layout-section-1"></a>
<a id="layout-section-2"></a>
<a id="layout-section-3"></a>
<a id="layout-section-4"></a>
<a id="layout-section-5"></a>
<a id="layout-section-6"></a>

[完整节点记录与过程图片](SOURCE_NOTES.md)
