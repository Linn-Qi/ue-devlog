<!-- language-switch:start -->
<p align="right">
  <a href="UI_System.md"><kbd>中文 ✓</kbd></a> ·
  <a href="i18n/en/UI_System.md"><kbd>English</kbd></a> ·
  <a href="i18n/de/UI_System.md"><kbd>Deutsch</kbd></a>
</p>
<!-- language-switch:end -->

<a id="gameplay-interaction-framework"></a>

# 游戏交互框架

<a id="overview"></a>

## 概述

本系统旨在 Unreal Engine 5 中建立一个**可扩展的游戏交互框架**。

目标不是创建彼此孤立的交互事件，而是建立可复用的架构，支持 UI 交互、物体交互、进度系统、视频播放以及未来的玩法扩展。

该框架将：

* **输入管理**
* **状态控制**
* **蓝图通信**
* **UI 生命周期管理**
* **交互进度验证**

整合为统一的游戏交互架构。

---

<a id="system-architecture"></a>

## 系统架构

<a id="core-design"></a>

### 核心设计

**PlayerController** 负责：

* 输入处理
* 交互状态管理
* UI 状态管理
* 活动物体跟踪

**InteractObject** 负责：

* 创建 UI
* 触发动画
* 物体特有逻辑
* 故事事件

这种职责划分使交互逻辑易于扩展和维护。

---

<a id="architecture-diagram"></a>

### 架构图

<img width="2405" height="1352" alt="屏幕截图 2026-06-01 124543" src="https://github.com/user-attachments/assets/796a0005-78a8-4d1e-882f-e0d43a3ba403" />


---

<a id="input-system"></a>

## 输入系统

<a id="challenge"></a>

### 挑战

Unreal Engine 的默认输入行为与自定义交互工作流发生冲突。

所需控制：

* **E = 交互**
* **ESC = 关闭 UI**

<a id="solution"></a>

### 解决方案

使用 Enhanced Input 实现了集中的 **PlayerController 输入工作流**。

所有交互请求都先经过同一控制层，再执行玩法逻辑。

<a id="result"></a>

### 结果

* 稳定的交互处理
* 可预测的输入行为
* 更易调试

<img width="2301" height="1442" alt="屏幕截图 2026-05-01 163952" src="https://github.com/user-attachments/assets/ff6e620a-b867-48e7-b7e0-8bf8543409d3" />

---

<a id="ui-lifecycle-management"></a>

## UI 生命周期管理

<a id="problem"></a>

### 问题

每次按下交互键都会创建新的控件实例。

由此导致：

* 重复创建 UI
* 输入冲突
* 行为不稳定

<a id="solution-1"></a>

### 解决方案

引入了**由状态驱动的 UI 管理系统**。

核心变量：

* **IsUIOpen**
* **CurrentUI**

创建控件前，系统先验证当前 UI 状态。

<a id="result-1"></a>

### 结果

* 不再重复创建控件
* 稳定的 UI 生命周期
* 一致的用户体验

<img width="2866" height="1646" alt="屏幕截图 2026-06-01 102423" src="https://github.com/user-attachments/assets/1fb272b9-39a1-42b0-b2d4-70a81d75b82f" />


---

<a id="interaction-state-management"></a>

## 交互状态管理

<a id="core-variables"></a>

### 核心变量

* **CurrentInteractObject**
* **CurrentUI**
* **IsUIOpen**

每个变量承担独立职责。

<a id="key-design-decision"></a>

### 关键设计决策

**交互状态和 UI 状态必须保持独立。**

将这些职责分离，消除了开发过程中的多项交互错误。

<a id="result-2"></a>

### 结果

* 更清晰的架构
* 更易调试
* 更好的扩展性

<img width="2734" height="1825" alt="image" src="https://github.com/user-attachments/assets/973033d4-dce7-4f0a-9063-050bc3209f25" />


---

<a id="blueprint-interface-communication"></a>

## 蓝图接口通信

<a id="goal"></a>

### 目标

降低系统之间的耦合。

<a id="solution-2"></a>

### 解决方案

实现了**蓝图接口通信**。

PlayerController 无需了解各个物体的实现细节，即可触发交互。

所有可交互物体遵循同一通信约定，同时保留各自的行为。

<a id="benefits"></a>

### 优势

* 可扩展的架构
* 更易维护
* 更快扩展功能

<img width="2686" height="1630" alt="屏幕截图 2026-05-22 222645" src="https://github.com/user-attachments/assets/f16d5b3a-66ab-4e50-87b1-f5fdf6584fa4" />


---

<a id="stage-based-progression-system"></a>

## 基于阶段的推进系统

<a id="goal-1"></a>

### 目标

控制整个游戏过程中的交互顺序。

<a id="implementation"></a>

### 实现

每个可交互物体都包含：

* **RequiredStage**

PlayerController 维护：

* **CurrentStoryStage**

只有满足以下条件时才允许交互：

**RequiredStage == CurrentStoryStage**

<a id="result-3"></a>

### 结果

* 可控的推进过程
* 有序的叙事流程
* 防止过早访问

<img width="762" height="892" alt="屏幕截图 2026-05-01 162441" src="https://github.com/user-attachments/assets/82251822-6642-4cb9-b8e9-53e90b160804" />
<img width="742" height="370" alt="屏幕截图 2026-05-01 162701" src="https://github.com/user-attachments/assets/5759caee-a882-48fb-8839-b3530a0fef39" />


---

<a id="video-ui-integration"></a>

## 视频 UI 集成

<a id="problem-1"></a>

### 问题

视频最初无法播放。

媒体资产看起来配置正确，却在 UI 控件中显示为黑屏。

<a id="investigation"></a>

### 调查

测试了：

* 媒体播放器
* 媒体纹理
* UI 材质
* 媒体播放列表

媒体播放列表在播放工作流中引入了冲突。

<a id="final-pipeline"></a>

### 最终管线

**文件媒体源**

↓

**媒体播放器**

↓

**媒体纹理**

↓

**UI 材质**

↓

**控件**

<a id="result-4"></a>

### 结果

在叙事 UI 序列中实现了稳定的视频播放。

<img width="3756" height="1629" alt="屏幕截图 2026-06-01 102658" src="https://github.com/user-attachments/assets/8f50d325-370a-4ab8-b3b1-feb346a1c1f3" />


<img width="3810" height="1810" alt="屏幕截图 2026-05-23 134524" src="https://github.com/user-attachments/assets/5abbb09e-404e-4717-8140-3402719a9c97" />


---

<a id="technical-highlights"></a>

## 技术亮点

* **Enhanced Input 工作流**
* **由状态驱动的 UI 生命周期管理**
* **以 PlayerController 为中心的交互框架**
* **蓝图接口通信**
* **视频播放集成**
* **基于阶段的推进控制**
* **可复用的玩法架构**
* **结构化调试工作流**

---

<a id="key-takeaway"></a>

## 核心经验

这个项目最大的收获，是学会将孤立的玩法功能整合成结构清晰的系统。

关注点逐渐从逐个修复错误转向：

* **架构设计**
* **状态管理**
* **系统通信**
* **扩展性**

最终形成了可复用的游戏交互框架，能够支持未来的 UI 系统、叙事系统、动画系统以及其他玩法机制。

<img width="1621" height="1006" alt="屏幕截图 2026-06-01 092031" src="https://github.com/user-attachments/assets/db7b6ab3-ecd4-4b43-a42b-f787caad939e" />

