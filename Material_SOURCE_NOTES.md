<!-- language-switch:start -->
<p align="right">
  <a href="i18n/en/Material.md"><kbd>English</kbd></a> ·
  <a href="i18n/de/Material.md"><kbd>Deutsch</kbd></a> ·
  <a href="Material.md"><kbd>中文 ✓</kbd></a>
</p>
<!-- language-switch:end -->

<a id="focal-detail-dec09-11"></a>

## 重点资产精修、冷暖组织与最终画面

[完整过程与 22 张截图](records/environment/focal-detail-and-color-finishing/README.md) — 按镜头与受光区域细化门椅、UE 混色、商业授权模型的来源说明、书本逻辑复用、失败 UV 修改、达芬奇笑脸、红书包冷暖调整及印象派贴图方向。定稿指本轮选定画面，未覆盖其他未解决技术问题。


<a id="lookdev-nov23-28"></a>

## 11 月环境美术：贴图与材质整合

[完整过程与 15 张历史截图](records/environment/texturing-and-look-development/README.md) — Painter 拼贴、UV／材质槽检查、Sampler 取舍与 UE 光照整合；地板闪烁仍未解决。本记录不覆盖后来限定范围的成功或停止决定。


<a id="overview"></a>

## **概述**

本节介绍项目采用的完整资产制作工作流，涵盖建模、UV 准备、贴图绘制、材质开发、优化和资产集成。

该工作流遵循一条简单原则：

**用合适的软件完成合适的任务。**

* **Blender** → 建模、UV、资产清理
* **Substance Painter** → 贴图绘制与材质制作
* **Unreal Engine 5** → 材质集成、灯光与最终场景组装

---

<a id="asset-validation--reconstruction"></a>

## **资产检查与重建**

<a id="challenge"></a>

### **挑战**

许多下载的资产看起来可以使用，却存在明显的制作问题。

常见问题包括：

* 几何损坏
* 纹理缺失
* 枢轴无效
* UV 布局不佳
* 面数过高
* 导入材质不稳定

<a id="solution"></a>

### **解决方案**

没有完全依赖下载内容，而是在 Blender 中手动重建或修复关键资产。

这一过程包括：

* 资产清理
* 几何修正
* UV 重建
* 重新分配材质
* 优化

<a id="result"></a>

### **结果**

项目资产变得更容易维护、修改和优化。


<a href="https://github.com/user-attachments/assets/faba5acc-3b49-4279-bf26-27cb3c909ffc"><img width="960" alt="屏幕截图 2026-05-22 172227" src="assets/previews/site/7a3e684af6eec152.webp" /></a>

---

<a id="blender-modeling-workflow"></a>

## **Blender 建模工作流**

<a id="challenge-1"></a>

### **挑战**

若干关键环境资产无法直接使用，需要重建。

例如：

* 窗户
* 洗衣机
* 小型道具
* 室内装饰

<a id="workflow"></a>

### **工作流**

Blender 主要用于：

* 建模
* 拓扑清理
* UV 准备
* 减面
* 基础动画设置

<a id="key-lesson"></a>

### **重要经验**

**妥善准备几何至关重要。**

即使是很小的建模错误，也可能在后续贴图绘制和材质开发时造成严重问题。

<a id="result-1"></a>

### **结果**

干净的几何显著改善了下游工作流。

<a href="https://github.com/user-attachments/assets/ad647c60-a1e9-44b1-9e9b-876c126f617b"><img width="960" alt="屏幕截图 2026-06-01 142555" src="assets/previews/site/5d6c84cf7ef5c693.webp" /></a>

---

<a id="uv-preparation"></a>

## **UV 准备**

<a id="challenge-2"></a>

### **挑战**

许多贴图问题最终都源于不良的 UV 布局。

常见问题包括：

* 纹理拉伸
* 纹素密度不一致
* UV 岛过大
* 投射错位

<a id="solution-1"></a>

### **解决方案**

在进入 Substance Painter 之前手动调整 UV。

重要考量：

* 比例一致
* 合理放置 UV 岛
* 高效利用纹理空间
* 避免不必要的拉伸

<a id="result-2"></a>

### **结果**

材质变得更容易控制，投射工作流也明显更加可靠。

<a id="key-takeaway"></a>

### **核心经验**

**好的贴图始于好的 UV 布局。**

<a href="https://github.com/user-attachments/assets/bc03238a-6f92-4205-91d9-b25b34d8adb8"><img width="925" alt="屏幕截图 2026-05-15 165902" src="assets/previews/site/765979d1301f4c53.webp" /></a>


---

<a id="rapid-asset-production-workflow"></a>

## **快速资产制作工作流**

<a id="goal"></a>

### **目标**

在不牺牲视觉质量的前提下，快速制作小型环境资产。

<a id="workflow-1"></a>

### **工作流**

1. 使用 AI 工具生成参考纹理。
2. 在 Blender 中重建简化几何。
3. 准备 UV。
4. 导入 Substance Painter。
5. 使用投射工作流转移细节。
6. 导出并集成到 Unreal Engine。

<a id="advantages"></a>

### **优势**

* 制作速度快
* 视觉质量良好
* 资产复杂度低
* 适合高效制作小型道具

<a id="example-assets"></a>

### **示例资产**

* 洗衣机
* 线缆
* 小型环境道具

<a id="result-3"></a>

### **结果**

形成了可复用的工作流，用于快速制作辅助环境资产。


<a href="https://github.com/user-attachments/assets/b92a87f9-fd31-42ed-9615-59e18103ce39"><img width="960" alt="屏幕截图 2026-05-21 105336" src="assets/previews/site/e2fbc9b3812c959f.webp" /></a>

---

<a id="substance-painter-workflow"></a>

## **Substance Painter 工作流**

<a id="challenge-3"></a>

### **挑战**

直接在 Blender 中制作的材质，导入 Unreal Engine 后经常出现不一致的结果。

<a id="solution-2"></a>

### **解决方案**

将 Substance Painter 作为主要贴图绘制工具。

职责包括：

* 纹理制作
* 材质细化
* 投射工作流
* 表面变化
* 导出准备

<a id="benefits"></a>

### **优势**

与 Blender 材质相比：

* 更好的纹理控制
* 更可预测的 UE 集成结果
* 更清晰的导出工作流
* 更一致的视觉表现

<a id="result-4"></a>

### **结果**

Substance Painter 成为管线中的核心材质制作工具。

<a href="https://github.com/user-attachments/assets/71eee27f-323f-44ca-b782-924f0103c3e4"><img width="960" alt="屏幕截图 2026-05-21 140327" src="assets/previews/site/28d0df3ec1a3f549.webp" /></a>
---

<a id="glass-material-development"></a>

## **玻璃材质开发**

<a id="challenge-4"></a>

### **挑战**

玻璃是项目中最难处理的材质之一。

问题包括：

* 反射偏弱
* 缺少雨水细节
* 室内可见性不佳
* Unreal Engine 的玻璃渲染限制

<a id="solution-3"></a>

### **解决方案**

利用以下内容重建并调整自定义玻璃材质：

* 粗糙度变化
* 法线混合
* 雨水遮罩
* 污垢遮罩

还增加了室内灯光，以改善画面的可读性。

<a id="result-5"></a>

### **结果**

最终材质兼顾了真实感与视觉清晰度。

<a id="technical-highlights"></a>

### **技术亮点**

* 雨痕着色器
* 由粗糙度驱动的细节
* 反射调整
* 室内可读性优化

<a href="https://github.com/user-attachments/assets/f21df2e0-ae03-4afa-ad63-f6642ff3a20c"><img width="960" alt="屏幕截图 2026-05-18 132950" src="assets/previews/site/07ea1929885f4a74.webp" /></a>
<a href="https://github.com/user-attachments/assets/d30734fe-99f8-4023-8671-79073e462ff6"><img width="960" alt="屏幕截图 2026-05-17 153348" src="assets/previews/site/58dd4b0d70336029.webp" /></a>

---

<a id="software-responsibility-separation"></a>

## **软件职责划分**

<a id="blender"></a>

### **Blender**

用于：

* 建模
* UV
* 拓扑清理
* 基础动画

<a id="substance-painter"></a>

### **Substance Painter**

用于：

* 贴图绘制
* 材质制作
* 投射工作流

<a id="unreal-engine-5"></a>

### **Unreal Engine 5**

用于：

* 材质集成
* 灯光
* 蓝图系统
* Sequencer
* 最终环境组装

<a id="key-takeaway-1"></a>

### **核心经验**

**试图在同一款软件中完成所有任务，往往会带来不必要的复杂性。**

职责明确的管线能带来更好的结果和更快的迭代。


---

<a id="technical-takeaways"></a>

## **技术经验总结**

制作过程中逐渐形成了几条重要经验：

* 下载的资产很少能直接投入正式制作。
* UV 质量直接影响材质质量。
* 对 UE 项目而言，Substance Painter 的材质工作流比 Blender 更可靠。
* 结构清晰的工作流对小型资产制作帮助很大。
* 玻璃材质需要额外的美术调整，才能保持可读性。
* 清晰的软件管线可以大幅提高效率和稳定性。

---

<a id="2026-12-12新增道具-uv-与天花板强光混色补记"></a>

## 2026-12-12：新增道具 UV 与天花板强光混色补记

近期有两类不同目标：保留既有 SP 贴图所需的旧 UV，以及为三个新增道具建立独立可绘制 UV／Texture Set。桌椅 Boolean 旧 UV 恢复未通过本轮原生安装并已暂停；新增道具方案允许补展，但最新版本仍待本机和 SP 复验，详见[新增道具 UV 记录](records/houdini/2026-12-10-new-props-uv/README.md)。不能将旧材质集重排当作已经完成的修复。

天花板彩云目标是接近 PS 的 Hard Light 效果，已讨论 `Blend_HardLight → Lerp → Base Color`、遮罩、强度、稳定 UV 及色彩处理差异。**这只是方案说明，没有本轮实际 UE／Painter 材质实施或渲染验收**，见[强光混色完整记录](records/unreal/2026-12-11-ceiling-hardlight/README.md)。
