<!-- language-switch:start -->
<p align="right">
  <a href="04-worldlook-scenecue.md"><kbd>中文 ✓</kbd></a> ·
  <a href="../../../i18n/en/records/project/2026-12-12-classroom-dream-retrospective/04-worldlook-scenecue.md"><kbd>English</kbd></a> ·
  <a href="../../../i18n/de/records/project/2026-12-12-classroom-dream-retrospective/04-worldlook-scenecue.md"><kbd>Deutsch</kbd></a>
</p>
<!-- language-switch:end -->

<a id="04worldlook-与-scenecue两份上传包的实际差异"></a>

# 04｜WorldLook 与 SceneCue：两份上传包的实际差异

[返回总览](README.md)

<a id="1-这次到底比较了什么"></a>

## 1. 这次到底比较了什么

比较对象是作者上传的 `WorldLook.7z` 和 `SceneCue.7z`，通过解压、阅读 C++／Python／插件描述与说明、检查二进制文件和模块清单进行核对。没有在本次执行环境启动 UE，没有重新编译两插件，也没有获得全部最初聊天或原作者未经改动的发布包。

| 包 | 描述文件版本 | 实际内容 |
| --- | --- | --- |
| WorldLook | `0.3-standalone-source` | C++、Python 生成工具、说明、Win64 编辑器 DLL、构建缓存等 |
| SceneCue | `0.1-source` | C++、Python 生成工具、说明、Win64 编辑器 DLL、构建缓存等 |

WorldLook 的安装说明自称 standalone source preview，并写有 `No LightingManager installation required`。源码旁还有兼容修改的备份。因此，这个 WorldLook 包不能直接认定为对方最初未经修改的原版。下文“新增”均指**相对于这份上传的 WorldLook 0.3**，不是对所有历史版本或同类工具作比较。

两次收到的 SceneCue 归档字节相同。两包都没有 `.uasset` 或 `.umap`，Content 只有说明。因此不能由它们还原作者当前满意的整套灯光预设、Blueprint 继承关系或关卡绑定。

<a id="2-先用一句话说明侧重点"></a>

## 2. 先用一句话说明侧重点

**WorldLook 更偏向两套完整环境预设的混合，参数覆盖较广；SceneCue 更偏向按通道安排转场节奏，并提供有限范围的可恢复预览与可选灯光 Rig。**

两者都做灯光／后期与 Geometry Cache 的进度协调。SceneCue 有实质性结构调整，也有舍弃的功能，不能称为 WorldLook 的全面增强版或完整天气模拟系统。

<a id="3-三个-scenecue-类与资产的职责"></a>

## 3. 三个 SceneCue 类与资产的职责

| 项目 | 职责 | 在 UE 中实际看什么 |
| --- | --- | --- |
| `SceneCueDirector` | 播放、绑定、预览恢复、捕获端点、状态反馈 | 关卡 Director 的 Cue、Targets、Motion 和操作按钮 |
| `SceneCueSheet` | 保存通道数组、每条起止值、曲线和时长 | `DA_ClassroomCue` 或自己创建的 Cue 数据资产 |
| `SceneCueSkyRig` | 创建一组 UE 原生太阳、天光、大气、雾组件 | SkyRig 的组件与灯光设置 |

作者截图选择的是 SkyRig，所以主要看到灯色、强度、雾等组件参数，这与“感觉只在调颜色”一致。但该截图不能证明 Director 已正确绑定，也不能证明每通道时序已使用。要展示插件核心，需要另外展示 Director 与 Cue。

用户另一张截图显示三种 C++ 类和关卡中的 Director／SkyRig，说明在用户机器上插件已加载、类已注册并放入关卡。这个证据比说明文件中的旧状态更新，但不等于所有播放、恢复、PIE、MRQ 和打包功能通过。

<!-- 图 11：C++ 三类；图 12：Director；图 13：Cue；图 14：SkyRig -->
> 配图待补：分别拍清四项，避免只拍 SkyRig 后认为那就是全部功能。

<a id="4-完整功能对照表"></a>

## 4. 完整功能对照表

| 项目 | WorldLook 0.3 上传版 | SceneCue 0.1 上传版 | 差异判断 |
| --- | --- | --- | --- |
| 参数组织 | `DayPreset` 与 `DreamPreset` 两个完整状态资产 | 一个 Cue，内部按通道设置 Enabled、Start、Finish | 数据模型重组 |
| 环境变化曲线 | 灯光与后期共享 `LookCurve` | 每条 Lane 可选自己的 `Timing` | 每通道时序为明确差异 |
| 全局进度 | 0–1 进度、时长、播放和反播 | 同样是 0–1 `Playhead` 和时长 | 共同基础能力 |
| 动画曲线 | 独立 `CacheCurve` | 独立 `MotionTiming` | 两者都具备，不能算全部新增 |
| 预览与恢复 | `ResetToNormal` 应用 DayPreset | Preview 记录支持属性，Restore 返回预览前值 | 新增受限恢复流程 |
| 会话数据 | 读取当前绑定与预设 | 复制本轮 Targets、Lanes、时长，预览中阻止捕获端点 | 会话控制调整；曲线仍为引用 |
| 场景绑定 | 太阳、天光、大气、雾等强类型 Actor 引用 | 通用 Actor 绑定／Override，并按组件查找 | 绑定实现改变 |
| 自带环境组件 | 主要绑定关卡已有环境 Actor | 可选 SkyRig 创建四类原生组件 | 新增 Rig 实现 |
| 保存当前参数 | 已有 SaveSceneToDayPreset／DreamPreset | CaptureStart／Finish 写 Cue 的端点 | 捕获能力已有，组织方式不同 |
| 播放控制 | 播放、反播、暂停、可插值进度 | 同样提供 | 共同能力 |
| 缓存裁切 | CacheStartSeconds／EndSeconds | 未实现同样的区间裁切 | SceneCue 没有保留此项 |
| 端点替换 | 可用静态 Actor 替换缓存起／终状态 | 未实现该静态端点替换 | 功能缩减 |
| 预览缓存保护 | 原方案直接协调缓存 | 检查缓存缺资产／正在自行播放；记录时间与 Tick，恢复时还原 | 新增保护逻辑 |
| 后期覆盖 | 曝光、RGBA 饱和度、对比、增益、泛光、暗角 | 曝光、泛光、饱和度 W 主控值 | SceneCue 范围更窄 |
| 雾与大气 | 更多体积雾、Rayleigh／Mie、各向异性等参数 | 雾量、雾色、大气 Mie 浓度 | SceneCue 范围更窄 |
| 阳光 | 强度、方向、色温及额外散射／光源角参数 | 强度、方向、色温 | 仅通道支持的子集 |
| 天光捕获 | 开始／结束，可选运行时间隔捕获 | RefreshSky／Restore 捕获；自带 Rig 实时捕获 | 流程不同，并非全面增加 |
| 操作反馈 | 主要 UE 日志 | Status、重复通道与缓存状态校验 | 明确新增可见反馈 |
| Python 资产生成 | 创建两预设与 BP_WorldLookDirector | 创建 Cue、BP_SceneCueDirector、BP_SceneCueSkyRig | 两者都有工厂脚本 |
| 模块依赖 | Core、CoreUObject、Engine、GeometryCache | 同一基础模块组合 | 未发现互相运行依赖 |

<a id="5-每通道曲线实际意味着什么"></a>

## 5. 每通道曲线实际意味着什么

SceneCue 不是每条通道有一条互不相关的独立时钟。所有通道读取同一个 Playhead；每条用自己的曲线把全局进度重新映射到 0–1，再在 Start 和 Finish 之间插值。

例如可以把太阳变化放在前半段、让雾晚一点出现、让曝光随后跟上，缓存另有运动曲线。这只是功能可支持的示例，尚无证据证明作者当前 Cue 就用了这套具体时序。

方向通道使用旋转四元数插值。曲线结果被限制在 0–1，不能把该实现描述成任意超调或无限时序编辑器。

<a id="6-11-个通道具体控制什么"></a>

## 6. 11 个通道具体控制什么

| 通道 | 实际属性 |
| --- | --- |
| SunEnergy | Directional Light 强度 |
| SunAim | 太阳方向 Pitch／Yaw／Roll |
| SunWarmth | 太阳色温，并启用 UseTemperature；不是任意 RGB Light Color |
| AmbientEnergy | Sky Light 强度 |
| AmbientTint | Sky Light 颜色 |
| MistAmount | Exponential Height Fog 的 FogDensity |
| MistTint | 雾散射颜色 |
| AirHaze | SkyAtmosphere 的 MieScatteringScale |
| Exposure | Director 自带 CameraLook 的 AutoExposureBias |
| Bloom | CameraLook 的 BloomIntensity |
| Saturation | CameraLook 的 ColorSaturation.W 主控值 |

这份包不包含雨雪、云资产、HDRI 库、完整昼夜天文、室外演示场景或多人天气同步。给插件起“天气系统”的口头名称，不会使这些功能自动存在。

<a id="7-previewrestore-的准确范围"></a>

## 7. Preview／Restore 的准确范围

Preview 会检查重复启用通道、缓存是否有资产、是否正在自行播放；没有可用通道与缓存时给出状态。成功进入后保存可读的通道原值、本轮绑定与时长、自带后期设置和启用状态、太阳是否使用色温、缓存时间与组件 Tick 状态。

Restore 会写回这些支持的值并清理本轮状态；EndPlay 也调用恢复。它**不是整个关卡的撤销系统**，不覆盖任意外部 Actor 属性、全部后期体积或最终相机叠加结果。会话保存的 Timing 是曲线资产引用，不是对整份曲线深拷贝。

CaptureStart／Finish 对实际绑定组件读取支持属性，后期读取的是 Director 自带 CameraLook；WorldLook 保存后期时同样读取自身后期组件。这两种捕获都不能笼统说成“一键复制最终屏幕观感”。

<a id="8-自带-rig-与已有天空系统的关系"></a>

## 8. 自带 Rig 与已有天空系统的关系

SkyRig 创建 Movable 的 DirectionalLight、SkyLight、SkyAtmosphere 和 ExponentialHeightFog，便于没有环境组件的测试关卡。也可以只用 Director 绑定已有 Actor。

用户截图有多个 Directional Light 竞争的警告，同时画面较亮。加入自带太阳后若旧太阳也还在，可能出现多套控制／照明冲突；单张截图不足以确定过曝全部来自这一个因素，还需检查曝光、雾和绑定。安装插件不应直接删除旧系统；应先在项目副本中确定谁控制哪些对象。

<a id="9-相似部分与来源边界"></a>

## 9. 相似部分与来源边界

两者都使用 Actor、Tick、可由 Sequencer 插值的进度、UE 曲线与 Geometry Cache；都创建无界后期组件。Build.cs 除模块／类名外一致，是同类 UE 模块常见的配置，单独不能鉴定来源。

部分默认数值相同：阳光起点 15000、曝光 -10、天光 1→0.45、雾密度 0.0008→0.0015、泛光 0.25→0.4。角度、色温、梦境太阳终值等也存在差异。这支持“场景目标与参数选择有延续”，不支持“完全没有关系”。

SceneCue 的 INSTALL 自述是 newly authored channel/director model，同时明确 AI 曾看过第三方代码，不作 clean-room 或法律原创性保证。该文本是包内自述，不能代替独立来源核查。

WorldLook 源码旁两份备份的差异包括移除 `Engine/SkyAtmosphere.h`，及将 `FogInscatteringColor` 读取改为 `FogInscatteringLuminance`。它们是兼容修补痕迹，不是完整作者或版本演变凭证。

因此适合公开说：**学习／参考过既有方案，再围绕自己的教室与梦境转场需求，用 Codex 辅助开发与调整工具，并具体列出相对上传版本的变化。** 不能由本次比较承诺“从未复用任何代码”“所有功能首创”或“全面超过对方”。

<a id="10-编译产物与时间线"></a>

## 10. 编译产物与时间线

两包都包含有效 Windows x64 编辑器 DLL，模块清单 BuildId 均为 `43139311`。导入项包含 UE 的 Core、CoreUObject、Engine、GeometryCache 等；未发现 SceneCue 导入 WorldLook DLL，也未发现反向依赖。

| DLL | COFF 头 UTC 时间 | 若原电脑使用 UTC+8 |
| --- | --- | --- |
| WorldLook | 2026-11-18 10:38:40 | 18:38:40 |
| SceneCue | 2026-11-18 11:24:01 | 19:24:01 |

用户回忆 11 月 18 日先下载／研究原方案，之后约 19 点完成 SceneCue。构建记录与这种先后大致相符，但时间戳不是下载时间或完整创作证据。原安装说明中的“尚未编译”已落后于包内现有 DLL；本次保留原文件并在分享说明解释，没有偷偷改写源码或 DLL。

<a id="11-可回到上传包核对的位置"></a>

## 11. 可回到上传包核对的位置

以下为包内相对路径，本次日志没有重新发布两份源码：

- `WorldLook/Source/WorldLook/Public/WorldLookController.h`：两预设、共享曲线、缓存范围、端点静态 Actor。
- `WorldLook/Source/WorldLook/Public/WorldLookPreset.h`：环境与后期参数结构。
- `WorldLook/Source/WorldLook/Private/WorldLookController.cpp`：ApplyState、UpdateCache、CaptureScene。
- `SceneCue/Source/SceneCue/Public/SceneCueSheet.h`：11 通道、Lane、Timing、MotionTiming。
- `SceneCue/Source/SceneCue/Private/SceneCueDirector.cpp`：Preview、Restore、Capture、ApplyPosition、Read／Write。
- `SceneCue/Source/SceneCue/Private/SceneCueSkyRig.cpp`：Rig 组件创建。
- 两包 `Tools/` 的 Python：生成编辑器资产，保留已有同名资产，不直接布置关卡 Actor。

本次静态比较已完成。跨电脑安装、PIE、MRQ、完整恢复演示与游戏打包仍属于另外的验证工作。

