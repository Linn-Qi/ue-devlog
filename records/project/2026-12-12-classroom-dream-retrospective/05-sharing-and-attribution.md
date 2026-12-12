<!-- language-switch:start -->
<p align="right">
  <a href="05-sharing-and-attribution.md"><kbd>中文 ✓</kbd></a> ·
  <a href="../../../i18n/en/records/project/2026-12-12-classroom-dream-retrospective/05-sharing-and-attribution.md"><kbd>English</kbd></a> ·
  <a href="../../../i18n/de/records/project/2026-12-12-classroom-dream-retrospective/05-sharing-and-attribution.md"><kbd>Deutsch</kbd></a>
</p>
<!-- language-switch:end -->

<a id="05找回插件打包与分享到底分享哪一部分"></a>

# 05｜找回插件、打包与分享：到底分享哪一部分

[返回总览](README.md)

<a id="1-最初的混淆"></a>

## 1. 最初的混淆

作者记得以前通过 PowerShell 下载／安装并反复调试，最终得到满意效果，想找回那一版分享给群友。磁盘截图中既有多个 `BP_Lighting_Dream*.uasset`，又有 `SceneCue`、`WorldLook` 插件目录。它们不是同一种文件，不能只选中一个 Blueprint 就认定找到了完整可安装插件。

| 名称／文件 | 是什么 | 能否单独代表最终效果 |
| --- | --- | --- |
| `.uplugin` | 插件描述文件 | 不能，还需要模块与相应资源 |
| `Source/` | C++ 实现与构建描述 | 说明实现；目标电脑可能要重新编译 |
| `Binaries/Win64` | 针对某个引擎构建的编辑器模块 | 不能代替源码、配置和内容 |
| `Tools/create_scene_cue.py` | 在 UE 编辑器中创建 Cue 与 Blueprint 的工具 | 不是渲染本身，不是全工程安装包 |
| `SceneCueSheet`／Cue 资产 | 通道端点、曲线、时长等数据 | 还需要对应 Director、绑定与资源 |
| `BP_Lighting_Dream` 及编号版本 | 用户工程里的 Blueprint 资产 | 父类／依赖未由两插件包确认，不能按名字断定来源 |
| 关卡 Actor 与修改后的参数 | 实际使用状态 | 常保存在关卡或资产里，不会自动写回 C++ 源码 |

Python、C++、Blueprint 和参数调整可以同时存在：C++ 定义功能，Python 建资产，Blueprint 暴露或扩展类，作者在实例／资产里调最终效果。使用 Python 工具并不意味着没有 C++ 插件；调蓝图也不意味着调整已自动回写到分享归档。

<a id="2-查找历史记录的过程"></a>

## 2. 查找历史记录的过程

先提供 PowerShell 历史关键词搜索，检索 SceneCue、WorldLook、create_scene_cue、BuildPlugin。用户截图确实找到安装／构建片段，包括 SceneCue source installed、插件目标目录、备份目录和 BuildPlugin。

但完整发布包输出位置没有可靠恢复。连续搜索历史让用户多次操作，却没有解决“现在要分享哪份”的问题，因此改为检查当前上传的插件目录和压缩包。

截图中的旧目录属于 11 月 18 日工程，当前截图中的插件目录属于后来的 11.30 工程。不能把历史安装目录当作今天唯一使用位置；也不能声称能直接搜索用户所有 ChatGPT 历史。本次可使用的是当前可见对话、上传文件、截图和已连接仓库。

<a id="3-当前实际找到了什么"></a>

## 3. 当前实际找到了什么

- SceneCue 的描述文件、INSTALL、README，随后是完整归档。
- WorldLook 的完整归档。
- 用户 UE 中已出现 SceneCue 三类 C++ Class，以及 Director／SkyRig 关卡对象。
- 源码比较显示两包互不作为运行模块依赖。因此不能说“必须同时安装 WorldLook，SceneCue 才能加载”。
- 当前关卡是否仍使用另一套灯、旧控制器或个人 Blueprint，需要实际关卡绑定才能判断；模块独立不等于场景视觉完全独立。

不能为了证明独立而直接删除旧插件。若关卡、Blueprint 或其他资产仍引用它，会出现缺类／丢失引用。当前已做的是读取比较，没有删除用户任何插件。

<a id="4-已准备的分享整理包"></a>

## 4. 已准备的分享整理包

从用户 SceneCue 归档整理了一份候选 ZIP，保留插件源码、Python、描述、说明、DLL 和模块清单的原字节，去掉 Intermediate 构建缓存和 PDB 调试符号；在插件文件夹外加入中文安装／范围说明和校验清单。

| 项目 | 结果 |
| --- | --- |
| 归档名 | `SceneCue_UE5.6.1_Win64_review.zip` |
| 大小 | 88,293 字节 |
| 保留插件文件 | 15 个，逐文件校验未改内容 |
| 排除生成／调试文件 | 41 个；不影响保留源码的身份 |
| ZIP CRC | 检查通过 |
| 是否重新编译 | 否 |
| 是否带最终个人 Cue／蓝图／关卡 | 否，原归档没有这些 uasset／umap |
| 是否在他人电脑安装验证 | 否 |

整理包的 SHA-256：

```text
9da03cd2cb2d8f3c6ff42bd87c61fec772fb66ac64ddef59db2a390ea33884da
```

这是文件完整性标识，不是运行质量认证。整理包在本次工作区准备过，本次 GitHub 记录只发布文档，没有把它附成 Release，也没有上传插件源码或二进制。

<a id="5-群友安装说明应包含的内容"></a>

## 5. 群友安装说明应包含的内容

1. 目标为 Windows、UE 5.6.1 的源码／编辑器模块预览包。已有 DLL 仍受引擎 BuildId 与构建环境影响，同版本号也不保证直接兼容。
2. 关闭编辑器，在测试项目副本中放入完整 `Plugins/SceneCue/`，让 `SceneCue.uplugin` 直接位于这个目录；不要只复制描述文件或 DLL。
3. 启用 SceneCue 与官方 Geometry Cache。若报告模块缺失／不匹配，应针对目标引擎重新编译，不能改 BuildId 冒充兼容。
4. 使用 Python 生成资产时，需要 Python Editor Script Plugin 和 Editor Scripting Utilities；按编辑器要求重启，再执行 `Tools/create_scene_cue.py`。
5. 生成工具会创建缺失的 `BP_SceneCueDirector`、`BP_SceneCueSkyRig`、`DA_ClassroomCue`，保留已有同名资产，不会自动布置完整教室关卡。
6. 在关卡放置 Director，指定 Cue，绑定已有环境对象或使用可选 SkyRig；指定 Motion 前先停止缓存自身播放，避免两个系统写同一对象。
7. Capture 后要保存 Cue 才能持久化；结束测试按原说明 Restore。默认参数需要校准，不能承诺安装后就得到作者展示画面。

以上是依据包内文档和源码整理的安装路线，没有以另一台机器验证完成。是否增加最终预设／演示资产，需要另行检查资源依赖并确认可分享范围。

<a id="6-google-drive-与-github-的分工"></a>

## 6. Google Drive 与 GitHub 的分工

讨论过 GitHub Release，但作者最终选择 Google Drive，并明确由自己把压缩包上传。

手动分享路线：上传准备好的完整归档 → 右键“共享” → 常规访问设为“知道链接的任何人” → 权限选查看者 → 复制链接 → 用未登录窗口核对能否访问预期文件。

当前没有由 AI 代上传、没有修改 Drive 权限，也没有确认一个有效公开下载链接。因此下方只留位置，不写“已经上线”。GitHub 本次保存研发文档；Drive 拟用于插件下载，两者分开。

> 插件下载链接：待作者补充。
>
> YouTube 作品视频：待作者补充。
>
> 原镜头／其他演示视频：待作者补充。
>
> 参考方案原帖／作者链接：待作者按真实来源补充。

<a id="7-如何说明借鉴与自己的工作"></a>

## 7. 如何说明借鉴与自己的工作

可用的中文初稿：

> 这是围绕我自己的教室／梦境场景制作的 SceneCue 工具。我学习并参考过社区分享的 C++ 灯光／动画控制方案，感谢其提供的启发。在此基础上，我借助 Codex 围绕实际制作需求开发和调整了按通道配置起止值与曲线、可恢复预览、可选天空 Rig 以及状态反馈等部分。我负责场景设计、需求和效果判断、整合与灯光材质调试，代码实现中使用了 AI 辅助。这是一个项目驱动的预览工具包，仍有兼容性与功能边界。

表述中的参考作者应填写真实昵称与原帖，不能由 AI 猜测。上传 WorldLook 是否为最初原版未能确证；不能用两个包之间的差异替代完整创作来源证明。实际对外分享时仍需核对包内来源说明及所含内容的授权。

<a id="8-德语说明与社区帖子"></a>

## 8. 德语说明与社区帖子

用户要求过德语功能表，内容对应 [源码差异文档](04-worldlook-scenecue.md)。措辞后来作了澄清：共同功能应写 `Beide Plugins bieten diese Funktionen.`；SceneCue 没实现的功能可写 `Diese Funktionen sind in SceneCue nicht implementiert.`。避免用“保留下来”等表述暗示未经确认的逐行代码继承。

适合工具简介的一段德语：

> SceneCue ist ein mit Codex entwickeltes Werkzeug für meinen Classroom- und Traumübergang. Es entstand nach der Beschäftigung mit einem bereits vorhandenen C++-Ansatz. Der Schwerpunkt liegt auf kanalbezogenen Zeitkurven, einer Vorschau mit Wiederherstellung der unterstützten Eigenschaften und einem optionalen SkyRig. Szenengestaltung, Integration sowie Licht- und Materialabstimmung habe ich im eigenen Projekt vorgenommen. Der Download ist als Vorschau gedacht; die Kompatibilität mit anderen Engine-Builds muss geprüft werden.

用户提供的已发布 Discord 截图中，帖子展示教室、提及他人建议／模型与 C++ 灵感，并明确写使用 Codex 开发适合自身 Environment Art 工作流的工具。这里记录的是帖子内容与公开说明方式，不根据少量表情反应推断社区整体评价。

<!-- 图 15：已发布社区帖；图 16：未来下载页面 -->
> 待补：社区发布截图；若后续完成下载分享，再补下载权限和实际文件版本。

<a id="9-仍缺少的发布内容"></a>

## 9. 仍缺少的发布内容

- 原始参考包／原帖，及明确的来源信息。
- 当前真正使用的 `BP_Lighting_Dream*` 父类、Cue、曲线与关卡绑定。
- 一个简短的插件操作演示，而不是只用完成画面证明工具功能。
- 另一台目标机器上的安装和恢复测试记录。
- 已确认的下载与作品视频链接。

这些是发布成熟度待补项，不是已经完成的工作；本次不继续安装、上传或改变任何插件。

