<!-- language-switch:start -->
<p align="right">
  <a href="../../../i18n/en/records/houdini/code-assisted-prop-production/README.md"><kbd>English</kbd></a> ·
  <a href="../../../i18n/de/records/houdini/code-assisted-prop-production/README.md"><kbd>Deutsch</kbd></a> ·
  <a href="README.md"><kbd>中文 ✓</kbd></a>
</p>
<!-- language-switch:end -->

# 代码辅助资产制作：把一次结果变成可调整的工具

小道具越做越多之后，我需要更快的制作方式。我开始让 Codex 协助搭节点和写 Python，把书柜、书本、展示板与窗帘拆成可以反复调整的结构。

[← 个人作品集](../../../README.md) · [制作过程总览](../../project/classroom-process-guide/README.md)

[先描述结构，而不只描述外观](#read-1) · [不是每个生成结果都值得留下](#read-2) · [把控制留在熟悉的界面里](#read-3) · [我希望复用的是方法](#read-4)

<a id="read-1"></a>

## 先描述结构，而不只描述外观

书柜不只是“长得像一个书柜”：还需要层板、书本、材质和可调尺寸。书本运动也要按同一本书的身份一起移动。我负责拆解需求、决定参数和检查画面，Codex 协助把它们变成代码。这样生成的结果才有继续修改的入口。

[![先描述结构，而不只描述外观](../../../records/project/2026-12-14-art-and-code-props/images/07-preview.webp)](../../../records/project/2026-12-14-art-and-code-props/images/07-original.png)

<a id="read-2"></a>

## 不是每个生成结果都值得留下

我试过用代码生成树，但造型不符合场景需要，最后没有采用。生成出来只是第一步，还要看轮廓、细节、UV、材质、面数和修改成本。与其为了已经花掉的时间继续修，我更愿意及时换路线。

[![不是每个生成结果都值得留下](../../../records/project/2026-12-14-art-and-code-props/images/06-preview.webp)](../../../records/project/2026-12-14-art-and-code-props/images/06-original.png)

<a id="read-3"></a>

## 把控制留在熟悉的界面里

展示板、纸张和窗帘适合按尺寸、数量和间距组织。把常用设置做成参数，比每次重新解释整段代码方便。但代码也会带来新问题：面数膨胀、材质槽混乱、重叠共面以及 UV 不合用，都要在进入下一款软件前检查。

[![把控制留在熟悉的界面里](../../../records/project/2026-12-14-art-and-code-props/images/08-preview.webp)](../../../records/project/2026-12-14-art-and-code-props/images/08-original.png)

<a id="read-4"></a>

## 我希望复用的是方法

这套协作最有价值的部分，是把视觉目标逐步变成结构、参数和检查步骤。它并没有让我不用判断，反而要求我更清楚自己在做什么。之后的资产研发沿着这个方向继续：输入明确，结果可改，出错时找得到原因。



---

<a id="layout-section-1"></a>
<a id="layout-section-2"></a>
<a id="layout-section-3"></a>
<a id="layout-section-4"></a>
<a id="layout-section-5"></a>
<a id="layout-section-6"></a>

[完整过程图片与原始制作笔记](SOURCE_NOTES.md)
