<!-- language-switch:start -->
<p align="right">
  <a href="README.md"><kbd>中文 ✓</kbd></a> ·
  <a href="../../../i18n/en/records/houdini/2026-12-11-pavilion-hda/README.md"><kbd>English</kbd></a> ·
  <a href="../../../i18n/de/records/houdini/2026-12-11-pavilion-hda/README.md"><kbd>Deutsch</kbd></a>
</p>
<!-- language-switch:end -->

<a id="参数化凉亭houdini-engine-hda-封装进展与状态更正"></a>

# 参数化凉亭：Houdini Engine HDA 封装进展与状态更正

整理日期：**2026-12-12**。本记录区分原生成器、离线验证、封装脚本的预定执行流程，以及尚未完成的 Houdini／UE 原生验收。整理日期不代表 HDA 已经导出或 UE 已经验收。

<a id="本次目标与目前结论"></a>

## 本次目标与目前结论

目标是把已经存在的参数化凉亭生成器 `PAVILION_GENERATOR` 封装为可分享的 Houdini Digital Asset。群友在 UE 编辑器安装匹配版本的 Houdini Engine 插件并具备适用许可后，可以导入资产，调节长、宽、高以及原有结构参数，等待 Cook，再通过 Houdini Engine 的 Bake 功能生成自己的静态网格。

**当前完成的是封装源脚本和可复制进 Houdini Python Shell 的版本，以及离线检查；没有可据此确认已经生成的 HDA 二进制，也没有 UE Cook／Bake 的实际验收结果。** 已交付的 `Pavilion_HDA_Packager_Source.zip` 是源代码包，不是群友可直接导入 UE 的 HDA 分享包。不能把它写成“插件已经制作完成并通过 UE 测试”。

本次针对的是凉亭生成器。它不是此前讨论的天气蓝图，也不是 UE Blueprint `.uasset`，不是无需 Houdini Engine 就能在 UE 中运行的独立插件。

<a id="已有生成器的真实结构"></a>

## 已有生成器的真实结构

从上传工程中读出的原始独立 SOP 子网包含 **6 个内部节点**，真实主链为：

```text
PAV_BUILD
  → UV_TYPE
  → PAV_BEND
  → PAV_PLACE
  → PAV_NORMAL
  → output0
```

各段职责如下：

| 节点 | 已从代码或节点参数确认的职责 |
| --- | --- |
| `PAV_BUILD` | 内嵌 Python 几何生成代码，读取父子网的 `pv_*` 参数，生成构件、面角 UV 与构件／材质身份属性。 |
| `UV_TYPE` | 将 vertex `uv` 与 `uv_rest` 标记为 `texturecoord`，使后续变形节点按贴图坐标处理它们。 |
| `PAV_BEND` | 原有弯曲环节。 |
| `PAV_PLACE` | 原有整体摆放环节；当前节点的变换属性范围为 `P N`。 |
| `PAV_NORMAL` | 输出 vertex 法线 `N`。 |
| `output0` | 子网的正式几何输出。 |

外部正式输出 `OUT_PAVILION` 直接接收 `PAVILION_GENERATOR`。截图中另外出现的 `PAVILION_UV_CHECKER` 是 UV 预览分支，`reverse2` 接在该预览分支之后；它们没有出现在上述正式输出主链中。本次封装设计依据正式主链，不自动把棋盘格预览或该 Reverse 节点加入交付资产。

`PAV_BUILD` 的几何代码保存在节点内部，读取本子网控制参数，不依赖另一份外部 Python 模块。代码同时写入 primitive `name`、`part`、`material_name`、`shop_materialpath`、`piece_id`、`uv_island` 等属性，并生成按部件命名的分组。三种材质身份为：

- `PAVILION_Wood`
- `PAVILION_Trim`
- `PAVILION_Base`

材质身份和分组成员可按名称核对。生成代码中部分分组来自 Python `set` 的遍历，因此不能把分组的枚举次序当成跨进程稳定的材质身份。

<a id="当前读取快照与历史默认状态必须分开"></a>

## 当前读取快照与历史默认状态必须分开

此前 2026-12-06 的凉亭工作记录保存过一组历史状态：默认 8 根柱、337 个构件、59,674 个四边面，并记录过原生截图和一次 12° 弯曲后的 UV 核对、随后恢复 0°。这些属于当时生成器的记录，不是本次 HDA 导出的测试证据。

这次从上传工程读到的是另外一组当前参数快照，主要值如下：

| 参数或结果 | 本次读取／离线重现的值 |
| --- | --- |
| `pv_length` | 7.33 |
| `pv_width` | 3.6 |
| `pv_height` | 2.8 |
| 柱网参数 | `posts_x = 5`，`posts_z = 3` |
| 平台 | 开启，底台高度 0.22 |
| 弯曲角度 | 0 |
| 整体摆放／朝向 | 当前快照为 0 |
| UV 模式 | `uv_mode = 0`，按尺寸平铺 |
| UV 平铺尺度／间距 | `tile_size = 0.38`，`uv_padding = 0.002` |
| 当前源算法离线几何 | 69,964 个点、69,190 个四边面、387 个构件 |

**69,964／69,190／387 是当前源算法的离线结果，不是已经在 Houdini 中导出的 HDA 新实例统计。** 不能用它覆盖历史默认状态的 337／59,674，也不能把两组数字同时称为同一默认配置。

封装脚本选择保存运行时“当前参数值”，使用户在自己的 Houdini 工程里执行时，把当时确认好的形态作为新资产的初始状态，而不是强制回到另一份历史默认值。记录参数时排除 GUI 的 Folder、Button、Label、Separator 等界面状态。

<a id="封装脚本已经实现的流程"></a>

## 封装脚本已经实现的流程

以下是 封装脚本（`build_share_hda.py`，会话交付文件） 中已经写出的逻辑，**不是已在原生 Houdini 成功执行的流水记录**。

<a id="1-在独立副本上准备资产"></a>

### 1. 在独立副本上准备资产

脚本查找现有 `PAVILION_GENERATOR`，核对它是独立 SOP 子网、没有外部几何输入，并检查 `PAV_BUILD`、`output0`、长宽高和三种材质参数是否存在。随后记录当前参数和原始几何，在一个隐藏的临时 Geometry 容器中复制生成器；封装、材质替换和新实例测试均针对副本进行。

脚本不保存原 HIP。异常分支设计为清理本次创建的临时副本和未完成的导出文件，并恢复执行前的更新模式／帧位置。成功前还会核对原生成器的参数值是否保持一致。这里的“原工程保持不动”指脚本设计和检查范围；仍须以实际运行结果确认。

<a id="2-保留生成器参数面板并增加-ue-输出控制"></a>

### 2. 保留生成器参数面板，并增加 UE 输出控制

保留原有 `pv_*` 面板及几何生成代码，包括长宽高、柱网、梁、装饰、栏杆、入口、UV、弯曲和摆放等现有控制。新加一个“UE 输出与材质”面板，提供：

- Bake 模型名称，默认 `Pavilion`。
- UE Bake 内容目录，默认 `/Game/PavilionGenerated`。
- 木构、装饰、底台三种可选 UE 材质引用。

三种 UE 材质字符串使用 `unreal_ref`／`unreal_ref_class = MaterialInterface` 标签，供 Houdini Engine 将其显示为对应的引用控件；引用可留空。

输出端追加 primitive 属性 `unreal_output_name`、`unreal_bake_folder`。用户提供 UE 材质时，脚本按 `material_name` 写入 `unreal_material`。这些是传给 Houdini Engine 的输出属性，仍需 UE 实测其最终输出名称、材质槽和 Bake 位置。

<a id="3-将三种简单材质放进发布副本"></a>

### 3. 将三种简单材质放进发布副本

原生成器使用三条工程级材质路径。为避免群友拿到资产后缺少原工程的材质网络，脚本在**发布副本**内部创建一个材质网络和三种 Principled Shader 2.0 简单材质，并按 `material_name` 分配给木构、装饰和底台。

发布副本中的旧三条材质路径被清空、隐藏，模板默认值也被清空，避免新实例重新带回工程级依赖。这是有意替换交付副本的材质引用，不能描述为“所有材质值原样保留”。原工程原有的材质参数不在本次修改范围内。

内嵌的三种材质是便于预览和区分部件的纯色占位材质，不是原工程完整的写实贴图包。UE 用户可以通过新增的三种引用选用自己的材质或材质实例。Houdini Engine 能否按预期翻译／替换这些材质，仍列入 UE 验收。

<a id="4-在导出前后核对造型与-uv"></a>

### 4. 在导出前后核对造型与 UV

脚本为原始生成器、准备好的副本和重新加载后的新实例构造几何指纹，核对：

- 点位置 `P`。
- 面及面角对应的点号顺序。
- vertex `uv`、`uv_rest`、`N` 的现有值。
- `name`、`part`、`material_name` 等语义属性。
- `piece_id`、`uv_island`。
- 按分组名称排序后的 primitive 分组及成员。

另外检查输出非空、vertex UV／法线存在且为有限数值，以及材质路径确实指向资产内部。由于材质路径本来就要在发布副本中替换，`shop_materialpath` 的原始字符串不作为“造型／UV 必须相同”的指纹项。

这套核对意图证明“封装过程没有改变已有几何与 UV”；它不等于证明所有参数组合都能维持相同图集布局。

<a id="5-显式审计外部依赖"></a>

### 5. 显式审计外部依赖

脚本检查节点引用、文件引用和字符串参数中的工程路径，拒绝残留的原生成器路径、工程目录引用或用户磁盘路径，并允许 Houdini 自带资源和资产内部定义引用。

这里有一个实现上的边界：`createDigitalAsset(ignore_external_references=False)` 本身不能代替完整的依赖检查。脚本因此另写了显式检查；是否覆盖原生执行中的全部依赖情况，还须实际运行验收。不能仅凭复制了子网就断言资产完全可移植。

<a id="6-保存定义并计划用重新加载的新实例验收"></a>

### 6. 保存定义，并计划用重新加载的新实例验收

脚本调用 Houdini 原生 `createDigitalAsset`，保存参数模板及资产内容。保存选项包括保留参数／初始内容、以当前值作为初始值，并锁定定义内容供新实例使用。脚本已针对保存定义时的锁定状态、恢复当前参数值和 GUI 参数过滤做过代码审查。

预定验收不是只查看临时副本，而是销毁临时资产实例，卸载并重新安装刚写出的资产文件，再创建一个 `TEST_INSTANCE`，核对：

1. 当前参数是否成为新实例的初始值。
2. 新实例默认几何／UV 是否与原生成器一致。
3. 长、宽、高分别改变后，几何是否发生变化且 UV／法线／内部材质仍有效。
4. 参数复原后，几何指纹是否回到原值。
5. 新实例是否仍然没有发现外部依赖。

当前代码的三项尺寸扰动分别为长 ×1.12、宽 ×1.10、高 ×1.08。它们属于待运行的原生测试代码，不能在看到源文件后就登记为测试通过，也不能扩展为“所有结构参数和极值范围已经测完”。

成功分支会把实际 Houdini 版本、许可类别、源代码摘要、保存参数与验证状态写入资产内的 `PackageManifest.json`，再生成含 HDA、README 和 manifest 的分享 ZIP。只有运行成功并取得这些实际产物后，才能把此步骤改记为完成。

<a id="已经完成的离线检查"></a>

## 已经完成的离线检查

离线验证记录（`offline_validation.json`，会话交付文件） 明确区分了以下状态：

| 检查项 | 当前证据支持的结论 |
| --- | --- |
| Python 语法 | 通过。 |
| 单行 Python Shell 文本还原 | 通过；还原后的代码与交付 `.py` 相同。 |
| 当前源算法的长、宽、高离线驱动检查 | 通过；这是离线／HOM 模拟条件下的源算法检查，不是 HDA 原生 Cook。 |
| 当前源算法几何统计 | 69,964 点、69,190 四边面、387 构件。 |
| 原生 Houdini HDA 导出 | `pending user execution`。 |
| UE Cook／Bake | `not tested`。 |

源代码 ZIP 已检查成员及 ZIP CRC，内含封装 `.py`、可粘贴的 Python Shell 文本（`PASTE_HDA_PACKAGER.txt`，会话交付文件） 和 `offline_validation.json`。ZIP 完整性只证明源包可读，不能证明 HDA 功能已经通过验收。

截至本次整理，可见交付物中没有 `.hda`、`.hdalc` 或 `.hdanc` 二进制，也没有本次原生新实例测试成功日志或 UE Bake 结果。脚本内的 `SUCCESS` 输出文字和“已做新实例测试”的 README 模板属于成功分支的预设文本，不能当成实际执行证据。

<a id="许可与-ue-使用边界"></a>

## 许可与 UE 使用边界

HDA 文件扩展名受制作时的 Houdini 许可类别约束：

| 制作许可 | 本脚本选择的输出 | 记录边界 |
| --- | --- | --- |
| Commercial | `.hda` | 需结合接收者的 Houdini Engine 插件、运行环境及适用许可使用。 |
| Indie | `.hdalc` | Limited Commercial 资产；不能把它描述为与 Commercial 资产在所有管线中无条件互换。 |
| Apprentice／非商业／教育类别 | 本次普通 UE 群分享脚本停止打包 | 这是本脚本针对普通分享目标的限制；不代表所有教育环境都没有专门的 Engine 使用路径。 |

不能通过改扩展名把 `.hdalc`／`.hdanc` 转成商业 `.hda`。Houdini 软件许可也不等于作者代码／资产的再分发许可；对外分享的复用、修改和再分发条款仍由发布者明确，不能在没有授权依据时写成“已采用 MIT”或“无限制商用”。

UE 使用流程是编辑器中的 Houdini Engine 资产 Cook，再通过组件提供的 Bake 功能生成静态网格。Bake 入口来自 Houdini Engine，不是这次另外实现了一套 Bake 插件。未 Bake 的程序化资产和 Bake 后的静态网格，需要分开说明依赖与用途。

<a id="目前未完成不能外推的内容"></a>

## 目前未完成、不能外推的内容

- 尚未取得本脚本实际运行生成的 HDA 二进制和成功 manifest。
- 尚未完成 Houdini 中重载定义、全新实例、三项尺寸扰动及复原的实际验收。
- 尚未完成 UE 导入、Cook、尺寸调节、材质引用、材质槽、输出名称、Bake 目录及 Bake 后静态网格的实际验收。
- 尚未做群友异机安装测试，不能声称“下载后在任意 UE 环境直接使用”。
- 资产当前是不含顶棚的凉亭骨架；不包含写实贴图、自动碰撞或 LOD。没有对应的 Nanite、碰撞、LOD 或性能测试结果。
- UV 提供按尺寸平铺与独立图集两种思路。结构尺寸或构件数量改变后，图集模式可能重新排布；不能承诺任意修改后已绘制图集的像素位置保持不变。独立手绘贴图应在结构确认后制作。
- 未做所有结构参数、极端尺寸和全部组合的原生测试。尺寸框架可能带有挑檐或装饰，参数响应检查也不能简化为“最终包围盒必须恰好等于某个滑块值”。
- 没有把整体模型强制 Pack，也没有因历史 337 个构件就额外创建 337 个 UE 输出；实际最终拆分与材质行为仍以 UE 测试为准。
- 本次没有成功发布可直接使用的 HDA Release 的证据。源脚本上传、源包下载和 HDA 资产发布应分别登记。

<a id="需要纠正的表述"></a>

## 需要纠正的表述

| 容易误记的说法 | 应采用的准确表述 |
| --- | --- |
| “凉亭 HDA 已经做好，可以直接发群友。” | “凉亭 HDA 封装源脚本已交付，原生导出和 UE 验收仍待完成。” |
| “已经发了 HDA 下载包。” | “目前发的是源脚本包；真正的 HDA 分享 ZIP 需要脚本在 Houdini 中运行成功后生成。” |
| “原子网 7 个内部节点。” | “原子网有 6 个内部节点，主链从 `PAV_BUILD` 到 `output0`。” |
| “Reverse 是正式输出必需步骤。” | “当前工程的 `reverse2` 在 UV 棋盘预览分支之后，未包含于 `OUT_PAVILION` 正式主链。” |
| “337 个构件、69,190 面是同一个默认配置。” | “337／59,674 是历史默认记录；387／69,190 是本次不同参数快照的离线结果。” |
| “新实例和长宽高测试已经通过。” | “对应验收逻辑已写入脚本；本次原生成功日志尚未取得。离线源算法尺寸检查已通过。” |
| “所有材质和路径原样打包。” | “原工程保持原样；发布副本改为三种内部占位材质，另提供可选 UE 材质引用。” |
| “HDA 就是 UE 蓝图／独立运行插件。” | “它是供 Houdini Engine 在 UE 编辑器中 Cook 的 Houdini Digital Asset，可再 Bake 为静态网格。” |
| “改后缀就能让 Indie／非商业资产通用。” | “扩展名反映许可类别，不能通过重命名转换许可。” |
| “UV 在所有参数变化后都不动。” | “封装默认形态计划逐值核对原 UV；图集在结构修改时仍可能重排。” |

<a id="下一次更新应补入的实际证据"></a>

## 下一次更新应补入的实际证据

在 Houdini 中运行本脚本后，记录原生版本／许可、真实生成的 HDA 文件名、成功 manifest、新实例与长宽高测试日志；若失败，则记录具体阶段和错误，保留未完成状态。之后再记录 UE 与 Houdini Engine 插件版本、导入 Cook 截图、参数响应、材质结果以及 Bake 后静态网格的检查。取得这些结果前，维持“源脚本已完成、原生和 UE 待验收”的结论。

<a id="参考"></a>

## 参考

本次 GitHub 补记仅发布文字记录；以下会话交付文件名用于索引，不在本次提交中上传脚本源码、模型或资产二进制。

- 封装源脚本（`build_share_hda.py`，会话交付文件）
- Python Shell 可粘贴文本（`PASTE_HDA_PACKAGER.txt`，会话交付文件）
- 离线验证状态（`offline_validation.json`，会话交付文件）
- [SideFX：SopNode / createDigitalAsset](https://www.sidefx.com/docs/houdini/hom/hou/SopNode.html)
- [SideFX：HDADefinition](https://www.sidefx.com/docs/houdini/hom/hou/HDADefinition.html)
- [SideFX：HDAOptions](https://www.sidefx.com/docs/houdini/hom/hou/HDAOptions.html)
- [SideFX：Houdini Engine for Unreal 材质](https://www.sidefx.com/docs/houdini/unreal/materials.html)
- [SideFX：Houdini Engine for Unreal 参数](https://www.sidefx.com/docs/houdini/unreal/parameters.html)
- [SideFX：Houdini Engine 常见问题与许可](https://www.sidefx.com/faq/houdini-engine-faq/)

