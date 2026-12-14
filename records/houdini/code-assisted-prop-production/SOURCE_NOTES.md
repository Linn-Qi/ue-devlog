<!-- language-switch:start -->
<p align="right">
  <a href="../../../i18n/en/records/houdini/code-assisted-prop-production/README.md"><kbd>English</kbd></a> ·
  <a href="../../../i18n/de/records/houdini/code-assisted-prop-production/README.md"><kbd>Deutsch</kbd></a> ·
  <a href="README.md"><kbd>中文 ✓</kbd></a>
</p>
<!-- language-switch:end -->

# 代码辅助的小型资产制作：从一次性网格到可调整的制作方法

<!-- layout:v1:start -->
[过程总览](../../project/classroom-process-guide/README.md) · [← UV 与材质排错](../uv-and-material-workflow/README.md)
<!-- layout:v1:end -->



整理：2026-12-14；本批截图主要来自 11 月 21—22 日。本章记录当时的实验、反馈和工作方法，不把后来成熟版本的验证范围提前到早期原型。

[返回 Houdini](../../../Houdini.md) · [已有五层研发总结](../2026-12-06-ai-workflow/README.md) · [并行的美术与拼贴探索](../../environment/composition-and-value-development/README.md#collage-and-ai-direction)



<!-- layout:v1:start -->
**本页目录**

- [1. 为什么改用代码辅助](#layout-section-1)
- [2. 书柜和书本动画：可用实验，不等于无需维护](#layout-section-2)
- [3. 005733：树的生成结果被拒绝](#layout-section-3)
- [4. 展示板、黑板与小构件：把重复工作交给规则](#layout-section-4)
- [5. 两个仍然存在的坑](#layout-section-5)
- [6. 可复用的 Python Shell 协作顺序](#layout-section-6)
<!-- layout:v1:end -->



<!-- layout:v1:start -->
<a id="layout-section-1"></a>
<!-- layout:v1:end -->

## 1. 为什么改用代码辅助

直接生成的模型有时外形能出来，却难以按构件修改；几何改善后，UV、贴图和引擎使用又可能不成立。我逐渐把要求从“生成一个物体”提高为**结构可理解、参数可调整、UV 可检查、结果能复用**。

这与已有五层记录对应：直接生成 → 辅助修模 → 读取记录后生成 → 节点与参数控制 → 引擎场景验证。该层次描述项目中的研发演进，不是所有工具的通用等级，也不意味着本批每个资产都通过了全部环节。

我负责选择路线、设定目标、评价视觉与可用性；AI／Codex 协助写 Python 和组织生成操作。我仍需理解结构、检查结果并推动改进，不能把代码运行成功当成资产合格。



<!-- layout:v1:start -->
<a id="layout-section-2"></a>
<!-- layout:v1:end -->

## 2. 书柜和书本动画：可用实验，不等于无需维护

我尝试根据视觉参考生成书柜，并让代码驱动部分书本运动。按本人口述，动画实验可以接受，但修改代码、重新理解逻辑和反复要求 AI 调整仍有成本；不一定比人在清楚的节点参数中直接改动更方便。

[![ART4-07 | 165744：书柜原型与 Python 界面，不代表完整动画验收。](../../../records/project/2026-12-14-art-and-code-props/images/07-preview.webp)](../../../records/project/2026-12-14-art-and-code-props/images/07-original.png)

**ART4-07｜165744：书柜原型与 Python 界面，不代表完整动画验收。**

口述提到 003839 的 AI 书柜参考、004502 的动画尝试，本包未包含这两个对应时间名的单独文件。此处使用可核对的 165744 书柜与 Python 界面图；它能证明当时存在该制作实验，不能独立证明完整动画区间或全部代码正确。后来[书柜 UV／材质修订](../2026-12-05-paper-bookcase/README.md)是另一阶段的限定范围记录。



<!-- layout:v1:start -->
<a id="layout-section-3"></a>
<!-- layout:v1:end -->

## 3. 005733：树的生成结果被拒绝

[![ART4-06 | 005733：代码生成树的实验；本人未采用这一版本。](../../../records/project/2026-12-14-art-and-code-props/images/06-preview.webp)](../../../records/project/2026-12-14-art-and-code-props/images/06-original.png)

**ART4-06｜005733：代码生成树的实验；本人未采用这一版本。**

代码生成了树的分支与叶片，但我认为形态和观感不符合目标，决定不采用这个版本。失败点首先是艺术判断，不应因脚本能生成树就标作成功。它也不否定后来其他植被方法；[后续城市／树卡研究](../../../Houdini.md#city-forest-20261129)按自身记录使用。



<!-- layout:v1:start -->
<a id="layout-section-4"></a>
<!-- layout:v1:end -->

## 4. 展示板、黑板与小构件：把重复工作交给规则

我继续试验黑板／槽、墙面展示板、纸张和其他小构件。图中展示了 Python 分支、控制界面，以及纸张、胶带／固定件的组合。这些适合用生成规则减少重复制作，但仍需要我决定比例、疏密、颜色和最终是否采用。

[![ART4-08 | 173653：展示板、纸张与生成代码的实验。](../../../records/project/2026-12-14-art-and-code-props/images/08-preview.webp)](../../../records/project/2026-12-14-art-and-code-props/images/08-original.png)

**ART4-08｜173653：展示板、纸张与生成代码的实验。**


<!-- layout:v1:start -->
<details>
<summary>更多过程图 · 2 张 · 点击展开</summary>
<!-- layout:v1:end -->

[![ART4-09 | 174020：展示板构件、参数与节点组织。](../../../records/project/2026-12-14-art-and-code-props/images/09-preview.webp)](../../../records/project/2026-12-14-art-and-code-props/images/09-original.png)

**ART4-09｜174020：展示板构件、参数与节点组织。**
[![ART4-10 | 235647：黑板原型及几何信息界面。](../../../records/project/2026-12-14-art-and-code-props/images/10-preview.webp)](../../../records/project/2026-12-14-art-and-code-props/images/10-original.png)

**ART4-10｜235647：黑板原型及几何信息界面。**

<!-- layout:v1:start -->
</details>
<!-- layout:v1:end -->



本次口述也提到窗帘及其 Python Shell／参数化制作；聊天截图可见控制界面，但本压缩包没有窗帘原图。先保留这项探索，后续再补对应素材与测试范围，不借其他小件的成功替代窗帘验收。



<!-- layout:v1:start -->
<a id="layout-section-5"></a>
<!-- layout:v1:end -->

## 5. 两个仍然存在的坑

### 几何能用，不代表体量合适

我报告过某次凉亭输出达到几百 MB，压缩／优化后仍有一百多 MB。这是历史输出的回忆，本轮没有原文件测量，不能确定指 HIP、静态网格、缓存还是含其他数据的包，也不能与其他凉亭版本混为一谈。

文件体量、三角形数量、材质／纹理成本与实际运行性能需要分开测。游戏资产没有统一的“几百 KB 才合理”标准，但生成前必须按用途设预算；盲目加细分、重复构件或动画采样会提高成本。我的当前取舍是优先用这条路线做小件／有明确镜头需求的资产，不是认定程序化建模只能做小件。

[已有凉亭证据](../2026-12-06-ai-workflow/README.md)仅确认其具体原生运行和一次弯折检查；[后续 HDA 封装](../2026-12-11-pavilion-hda/README.md)仍按记录保留未完成的 UE／Bake 验收。

### 重叠表面与“破面”要具体诊断

我还报告墙贴／展示板等重叠构件在引擎里出现异常，并把它理解成生成过程把面贴到了一起。截图不能证明 AI 必然焊接了所有重叠面。共面深度冲突、重复面、错误 Fuse／焊接、Boolean、法线和实际裂缝是不同问题。

复查时应定位实际源节点、面间距离、重复拓扑与法线，并比较导出前后；不能一看到“破面”就全部 Merge／Fuse 或整体重建。本轮只是归档发现，没有在原工程复现和修复这一问题。



<!-- layout:v1:start -->
<a id="layout-section-6"></a>
<!-- layout:v1:end -->

## 6. 可复用的 Python Shell 协作顺序

1. 明确尺寸、用途、机位、近远景要求和预算，并提供视觉参考。
2. 先读取已有记录和受保护资产，限定新增或修改范围。
3. 把物件拆成有职责的构件，定义尺寸、名称、材质分类和稳定身份。
4. 生成时同时规划 UV、法线、重叠间距和可修改参数。
5. 先检查小样与代表参数，再扩大数量或复杂度。
6. 将高频修改从代码转成节点／参数界面，保存可复用版本。
7. 分别验证 Houdini、贴图工具、导出和 UE 使用；记录实际结果与失败。

这是一份工作方法总结，不是已覆盖所有资产的一键生成器。远景可用、近景可用和“顶级质感”都需要具体镜头、材质、拓扑和性能证据。现阶段保留探索与限制，后续逐资产补验收。
