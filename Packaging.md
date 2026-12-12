<!-- language-switch:start -->
<p align="right">
  <a href="Packaging.md"><kbd>中文 ✓</kbd></a> ·
  <a href="i18n/en/Packaging.md"><kbd>English</kbd></a> ·
  <a href="i18n/de/Packaging.md"><kbd>Deutsch</kbd></a>
</p>
<!-- language-switch:end -->

<a id="packaging--delivery-pipeline"></a>

# 打包与交付流程

<a id="goal"></a>

## 目标

为公开发布准备项目，确保外部用户可以顺利下载、解压、启动并完成体验。

<img width="2558" height="1595" alt="image" src="https://github.com/user-attachments/assets/2089cb77-5cbf-4c9e-bb65-1ea8bf2151f5" />


---

<a id="asset-cleanup"></a>

## 资产清理

<a id="challenge"></a>

### 挑战

部分下载资产造成打包不稳定：

* 失效引用
* 材质缺失
* 未使用的依赖
* 无效网格设置

<a id="solution"></a>

### 解决方案

为提高项目稳定性：

* 删除未使用资产
* 替换有问题的下载内容
* 重建关键场景资产
* 降低依赖复杂度

<a id="result"></a>

### 结果

* 项目结构更清晰
* 打包警告减少
* 项目稳定性提高

<img width="3766" height="1297" alt="屏幕截图 2026-06-01 130634" src="https://github.com/user-attachments/assets/f4732c2a-cc58-4e9f-a400-b12ee22a1264" />


---

<a id="collision--environment-validation"></a>

## 碰撞与环境检查

<a id="challenge-1"></a>

### 挑战

部分导入物体带有意料之外的碰撞设置。

玩家可能被原本不应影响玩法的装饰物阻挡。

<a id="solution-1"></a>

### 解决方案

* 检查导入资产
* 关闭不需要的碰撞
* 验证场景通行
* 使用 Collision View 调试

<a id="result-1"></a>

### 结果

* 通行路线稳定
* 消除意外阻挡
* 环境设置更清晰

<img width="3046" height="2005" alt="屏幕截图 2026-05-03 203755" src="https://github.com/user-attachments/assets/3a3f706d-665a-4fe3-ad83-a94f46744b90" />
<img width="2998" height="1765" alt="屏幕截图 2026-05-03 204146" src="https://github.com/user-attachments/assets/0eaaa092-7eb1-455c-a51b-0d24f555692a" />

---

<a id="naming-convention-standardization"></a>

## 统一命名规范

<a id="challenge-2"></a>

### 挑战

部分资产和文件夹的命名不一致。

非英文名称与不清晰的文件夹结构增加了打包风险。

<a id="solution-2"></a>

### 解决方案

* 统一资产名称
* 重新组织文件夹结构
* 改用英文命名规范

<a id="result-2"></a>

### 结果

* 项目组织更清晰
* 更便于调试
* 减少打包问题

---

<a id="map-packaging-configuration"></a>

## 地图打包配置

<a id="project-structure"></a>

### 项目结构

* 主菜单关卡
* 游戏关卡

菜单关卡作为项目入口。

玩家交互后单独加载游戏内容。

<a id="configuration"></a>

### 配置

* 配置启动地图
* 将必要地图加入打包设置
* 验证关卡切换

<a id="result-3"></a>

### 结果

最终构建从菜单启动，并能正确进入游戏。

<img width="1356" height="283" alt="屏幕截图 2026-05-23 152107" src="https://github.com/user-attachments/assets/fe0c23ce-4759-480f-8d1c-f678be49b9e6" />
<img width="1525" height="774" alt="屏幕截图 2026-05-23 153230" src="https://github.com/user-attachments/assets/705d7655-9c52-41a2-a125-1c434549ab20" />


---

<a id="visual-studio-toolchain-debugging"></a>

## Visual Studio 工具链排错

<a id="challenge-3"></a>

### 挑战

虽然项目基于蓝图，打包仍反复失败。

构建日志报告 Visual Studio 编译器兼容性警告。

起初看起来与 Unreal Engine 服务或编辑器配置有关。

<a id="investigation"></a>

### 排查

多次排查包括：

* 调整 UE 编辑器配置
* 重新安装 Visual Studio
* 测试编译器版本
* 分析构建日志

检查打包日志后，确认实际问题是 MSVC 工具链兼容性。

<a id="solution-3"></a>

### 解决方案

安装：

**MSVC v143 - VS2022 C++ x64/x86 Build Tools (v14.38)**

通过 Visual Studio Installer 完成安装。

<a id="result-4"></a>

### 结果

打包成功完成。

---

<a id="technical-highlight"></a>

## 技术要点

**即使是基于蓝图的 UE 项目，打包时也可能需要 C++ 工具链。**

理解构建环境是顺利交付 Unreal Engine 项目的必要条件。

<img width="3753" height="876" alt="屏幕截图 2026-05-22 235754" src="https://github.com/user-attachments/assets/a50f7716-e452-42c7-869b-03995991748c" />
<img width="3794" height="885" alt="屏幕截图 2026-05-22 235807" src="https://github.com/user-attachments/assets/558b97c5-97c7-41d7-bd54-fa7014253099" />


---

<a id="package-size-optimization"></a>

## 安装包体积优化

<a id="challenge-4"></a>

### 挑战

初始构建体积超过上传限制。

<a id="optimization-steps"></a>

### 优化步骤

* 删除未使用资产
* 删除不需要的贴图
* 将贴图分辨率降至 1024
* 清理项目目录
* 使用 7-Zip 压缩

<a id="result-5"></a>

### 结果

**最终压缩包：约 845 MB**

已成功上传。

<img width="845" height="997" alt="屏幕截图 2026-06-01 131051" src="https://github.com/user-attachments/assets/ff827f99-e5d6-4dab-a3a4-be46b2a146ca" />
<img width="822" height="1083" alt="屏幕截图 2026-06-01 131017" src="https://github.com/user-attachments/assets/2e144db4-35c8-4100-88b5-2c4b8f778344" />


---

<a id="external-validation-test"></a>

## 外部验证测试

<a id="test-procedure"></a>

### 测试步骤

* 下载包
* 解压归档
* 启动游戏
* 测试菜单
* 测试视频播放
* 测试音频
* 测试游戏流程
* 测试结尾序列

<a id="result-6"></a>

### 结果

从玩家视角检查，各系统都能正常工作。

未出现：

* 视频缺失
* 音频缺失
* 启动失败
* 打包错误

<img width="528" height="332" alt="屏幕截图 2026-06-01 131428" src="https://github.com/user-attachments/assets/dcc05f15-fcc0-4493-9702-f64a3b3f58c9" />




---

<a id="key-takeaway"></a>

## 主要认识

打包不只是点击一次导出按钮。

成功交付需要：

* 资产管理
* 碰撞验证
* 命名规范
* 关卡配置
* 工具链兼容性
* 体积优化
* 外部测试

这个过程积累了从项目开发到公开发布的完整 Unreal Engine 交付实践经验。




<a id="2026-12-12-中文补充scenecue-插件分享包"></a>

## 2026-12-12 补充：SceneCue 插件分享包

[查看插件定位、候选包和分享说明](records/project/2026-12-12-classroom-dream-retrospective/05-sharing-and-attribution.md)。此次插件分享与上文的游戏 Windows 打包不是同一项验收：候选包保留源码与已有编辑器 DLL，去除构建缓存／调试符号，做归档与文件完整性检查，未重新编译或跨机安装；作者选择自行上传 Google Drive，当前没有已确认公开下载链接。

<a id="2026-12-12-技术补记凉亭-hda-是另一种交付"></a>

## 2026-12-12 技术补记：凉亭 HDA 是另一种交付

[凉亭 HDA 封装](records/houdini/2026-12-11-pavilion-hda/README.md)目前完成源脚本和离线检查，尚未取得原生资产导出、新实例或 UE Cook/Bake 的成功记录。Bake 使用 Houdini Engine 自带功能，不能把打包源码 ZIP 当作已生成的 HDA。

上文历史 Windows 游戏发布、同日 SceneCue 候选分享包及其社区展示，都与此 HDA 分开验收。当前 GitHub 补记只发布文字，不上传脚本源码、插件二进制或模型文件。

