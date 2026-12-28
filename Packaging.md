<!-- language-switch:start -->
<p align="right">
  <a href="i18n/en/Packaging.md"><kbd>English</kbd></a> ·
  <a href="i18n/de/Packaging.md"><kbd>Deutsch</kbd></a> ·
  <a href="Packaging.md"><kbd>中文 ✓</kbd></a>
</p>
<!-- language-switch:end -->

# 打包与交付｜Windows 构建记录

[← 作品集](README.md) · [主项目](projects/ein-leben-mehr/README.md)

这次交付覆盖资产清理、工具链排错、构建体积控制，以及下载后的流程测试。历史版本最终压缩包约 **845 MB**，已记录上传与启动检查。

## 交付流程

| 环节 | 处理 |
| --- | --- |
| 资产与依赖 | 清理未使用内容、失效引用和问题资产；必要时替换或重建 |
| 场景通行 | 用 Collision View 检查导入物体，关闭不需要的装饰物碰撞 |
| 命名与目录 | 统一命名和目录，减少路径与依赖排查成本 |
| 地图配置 | 设置主菜单启动地图、加入必要关卡并检查切换 |
| 构建工具链 | 根据日志安装兼容的 MSVC v143（14.38）工具集 |
| 体积控制 | 删除冗余资源，对选定贴图降至 1024，并用 7-Zip 压缩 |

[![构建与发布记录](assets/previews/site/b0496f76205c4ae0.webp)](https://github.com/user-attachments/assets/2089cb77-5cbf-4c9e-bb65-1ea8bf2151f5)

## 验证结果与适用范围

历史测试从下载、解压和启动开始，检查菜单、视频、音频、游戏流程与结尾。该次检查未记录启动失败或媒体缺失。结果对应当时的构建和测试环境，不代表后续所有版本或所有电脑的兼容性。

蓝图项目也可能因插件和构建配置需要 C++ 工具链；14.38 是本次排错使用的版本，不是所有 UE 版本的通用安装要求。

## 不同交付物分别验收

- **Windows 游戏构建**：本页所述历史发布与流程检查。
- **SceneCue 候选分享包**：保留源码及已有编辑器 DLL，做过归档完整性检查；未重新编译或完成跨机安装。见[分享范围](records/project/2026-12-12-classroom-dream-retrospective/05-sharing-and-attribution.md)。
- **凉亭 HDA**：已准备源脚本和离线检查，尚无原生 HDA 导出、新实例或 UE Cook/Bake 成功记录。见[HDA 状态](records/houdini/2026-12-11-pavilion-hda/README.md)。

---

<a id="packaging--delivery-pipeline"></a>
<a id="goal"></a>
<a id="asset-cleanup"></a>
<a id="challenge"></a>
<a id="solution"></a>
<a id="result"></a>
<a id="collision--environment-validation"></a>
<a id="challenge-1"></a>
<a id="solution-1"></a>
<a id="result-1"></a>
<a id="naming-convention-standardization"></a>
<a id="challenge-2"></a>
<a id="solution-2"></a>
<a id="result-2"></a>
<a id="map-packaging-configuration"></a>
<a id="project-structure"></a>
<a id="configuration"></a>
<a id="result-3"></a>
<a id="visual-studio-toolchain-debugging"></a>
<a id="challenge-3"></a>
<a id="investigation"></a>
<a id="solution-3"></a>
<a id="result-4"></a>
<a id="technical-highlight"></a>
<a id="package-size-optimization"></a>
<a id="challenge-4"></a>
<a id="optimization-steps"></a>
<a id="result-5"></a>
<a id="external-validation-test"></a>
<a id="test-procedure"></a>
<a id="result-6"></a>
<a id="key-takeaway"></a>
<a id="2026-12-12-中文补充scenecue-插件分享包"></a>
<a id="2026-12-12-技术补记凉亭-hda-是另一种交付"></a>

[完整制作笔记与历史截图](https://github.com/Linn-Qi/ue-devlog/blob/15c03396245ffd1eebace86025a138dc3fa625df/Packaging.md)
