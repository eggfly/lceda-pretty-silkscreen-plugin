# Pretty Silkscreen / 精美丝印标签

[English](#english) | [中文](#中文)

---

<a id="中文"></a>

## 简介

**Pretty Silkscreen** 是一款 [嘉立创 EDA (LCEDA / EasyEDA Pro)](https://lceda.cn/) 扩展插件，用于在 PCB 丝印层生成**高精度圆角矩形反相文字标签**。

与传统的文本丝印不同，本插件通过 OffscreenCanvas 高分辨率渲染图片再转为矢量多边形的方式，生成**轮廓光滑、字体美观**的丝印标签，特别适合制作电源标注 (3V3, 5V, GND)、接口标签 (USB, HDMI)、版本号等标识。

![preview](images/preview.png)

## 功能特性

- **反相文字标签** — 圆角矩形填充背景 + 镂空文字，对比度高，专业美观
- **多行文本支持** — 直接输入换行文本，自动计算排版
- **多字体选择** — 支持 Ubuntu Mono、Menlo、Courier New 等等宽字体，自动检测可用性并 fallback
- **粗体/常规切换** — 灵活控制文字粗细
- **独立内边距** — 上下左右内边距可联动或独立调整
- **实时预览** — 参数修改后即时预览效果和预估尺寸
- **高精度渲染** — 像素密度可达 300+ px/mm，生成光滑无锯齿的丝印轮廓
- **高级参数可调** — 容差、简化、平滑、去斑等矢量转换参数暴露给用户
- **顶层/底层丝印** — 支持放置到任意丝印层
- **自定义坐标** — 精确控制放置位置 (mm)

## 安装方法

### 方法 1：从扩展商店安装（推荐）

1. 打开嘉立创 EDA 专业版
2. 进入 **扩展** → **扩展商店**
3. 搜索 "Pretty Silkscreen" 或 "精美丝印"
4. 点击安装

### 方法 2：手动安装 .eext 文件

1. 从 [Releases](https://github.com/eggfly/lceda-pretty-silkscreen-plugin/releases) 下载最新的 `.eext` 文件
2. 打开嘉立创 EDA 专业版
3. 进入 **扩展** → **扩展管理** → **从文件安装**
4. 选择下载的 `.eext` 文件

## 使用方法

1. 在 PCB 编辑器中，点击顶部菜单 **精美丝印标签** → **生成丝印标签...**
2. 在弹出的界面中设置参数：
   - **标签文字**：输入需要显示的文字（支持换行）
   - **字体/粗体**：选择字体和粗细
   - **字高**：设置文字高度 (mm)
   - **圆角**：设置圆角半径 (mm)，0 为直角
   - **内边距**：设置上下左右内边距，可联动或独立调整
   - **丝印层**：选择顶层或底层丝印
   - **X / Y**：设置放置坐标 (mm)
3. 实时预览确认效果后，点击 **放置标签**

![usage](images/usage.gif)

## 效果展示

| 示例 | 说明 |
|------|------|
| ![3v3](images/example_3v3.png) | 电源标注 `3V3` |
| ![gnd](images/example_gnd.png) | 接地标注 `GND` |
| ![multi](images/example_multi.png) | 多行文本标签 |

> 上述截图为示意，实际效果请在 EDA 中预览

## 高级参数说明

| 参数 | 说明 | 建议值 |
|------|------|--------|
| 像素密度 (px/mm) | 渲染分辨率，越高越精细 | 200-400 |
| 容差 | 矢量转换容差，越小越贴合原始轮廓 | 0.01 |
| 简化 | 多边形简化程度 | 0.01 |
| 平滑 | 曲线平滑度 | 0.3-0.5 |
| 去斑 | 去除小斑点噪声 | 0 |

## 技术原理

```
用户输入文字/参数
       ↓
OffscreenCanvas 高分辨率渲染
(圆角矩形背景 + destination-out 扣除文字)
       ↓
合成白底 PNG Blob
       ↓
eda.pcb_MathPolygon.convertImageToComplexPolygon()
(图片 → 高精度矢量多边形)
       ↓
eda.pcb_PrimitiveImage.create()
(放置到 PCB 丝印层)
```

## 开发

项目结构：

```
lceda-pretty-silkscreen-plugin/
├── extension.json          # 插件配置文件
├── dist/
│   └── index.js            # 插件入口（编译后）
├── src/
│   └── index.js            # 插件入口源码
├── iframe/
│   └── index.html          # UI 界面 + 核心逻辑
├── images/
│   └── logo.png            # 插件图标
├── README.md
├── CHANGELOG.md
└── LICENSE
```

构建 .eext 包：

```bash
cd lceda-pretty-silkscreen-plugin
zip -r pretty-silkscreen_v1.0.0.eext \
    extension.json dist/ iframe/ images/logo.png \
    README.md CHANGELOG.md LICENSE \
    -x "*.DS_Store" "generate_logo.py"
```

## 兼容性

- 嘉立创 EDA 专业版 v2.3.0+
- EasyEDA Pro v2.3.0+

## 许可证

[MIT License](LICENSE)

---

<a id="english"></a>

## English

### Introduction

**Pretty Silkscreen** is an extension for [LCEDA / EasyEDA Pro](https://easyeda.com/) that generates **high-quality rounded-corner inverse text badges** on PCB silkscreen layers.

Unlike plain text silkscreen, this plugin renders text at high resolution using OffscreenCanvas and converts the result to smooth vector polygons, producing **crisp, professional-looking** silkscreen labels perfect for power annotations (3V3, 5V, GND), connector labels (USB, HDMI), version numbers, and more.

### Features

- **Inverse text badges** — filled rounded rectangle with hollow text, high contrast
- **Multi-line text** — enter text with line breaks, auto layout
- **Multiple fonts** — supports monospace fonts with auto-detection and fallback
- **Bold / Regular** — flexible font weight control
- **Independent padding** — top/bottom/left/right padding, linked or independent
- **Live preview** — instant preview with estimated dimensions
- **High-precision rendering** — up to 300+ px/mm pixel density for smooth contours
- **Advanced parameters** — tolerance, simplification, smoothing, despeckling exposed to user
- **Top / Bottom silkscreen** — place on either layer
- **Custom coordinates** — precise placement control in mm

### Installation

1. Download the latest `.eext` from [Releases](https://github.com/eggfly/lceda-pretty-silkscreen-plugin/releases)
2. Open LCEDA / EasyEDA Pro
3. Go to **Extensions** → **Extension Manager** → **Install from file**
4. Select the `.eext` file

### Usage

1. In PCB Editor, click **精美丝印标签** → **生成丝印标签...**
2. Configure text, font, size, padding, corner radius, layer, and position
3. Preview in real-time, then click **放置标签** to place

### License

[MIT License](LICENSE)
