---
name: qikl-terminal-ansi-poster
description: 把结构化内容渲染成 853x1280 的复古终端风竖版信息图，含 macOS 窗口栏、ANSI 配色、等宽字体与 Unicode 树状层级，同时输出 PNG、HTML 和 ANSI 文本。适用于制作终端海报、把技术流程或长 prompt 做成代码块风格长图、生成终端风配图。触发词包括终端风海报、终端风信息图、ANSI 海报、代码块长图、terminal poster。
agent_created: true
---

# 终端风海报生成

## Overview

把一段结构化内容（章节、命令行、验证步骤、流程闭环）排成一张「假装是终端截图」的竖版长图：浅色 macOS 标题栏 + 黑色内容区 + 绿色 shell 提示符 + 洋红斜杠命令 + Unicode 树线 + 点阵头像和大字标题。同一份 spec 同时产出 `poster.png`（Pillow 直绘，零浏览器依赖）、`poster.html`（可继续用 CSS/Playwright 精修）和 `poster.ansi`（可在 iTerm2 里 cat 的真彩色文本）。

## 何时使用

- 用户给出一段技术流程、prompt、SOP、checklist，要求做成「终端风 / 代码风 / ANSI 风」的配图或长图。
- 用户需要一份既可读又适合社交平台单图发布的技术信息图。

不用于：需要真实 UI 截图、真实照片、自由版式插画或含大量中文段落的场景（中文可走 HTML 路线，但树线对齐会变差）。

## 工作流

Claude Code、Codex 等 Agent 可从用户或项目的 Skills 目录加载。运行时，将 `{SKILLS}` 替换为目标 `SKILL.md` 所在目录的上一级。

### 1. 整理内容并写 spec

复制 `assets/example-spec.json` 作为起点，改写这些字段：

| 字段                                        | 含义                                                       |
| ------------------------------------------- | ---------------------------------------------------------- |
| `window_title` / `copy_label`               | 标题栏文字与右上按钮文字                                   |
| `shell` / `first_command`                   | 首行绿色提示符与命令                                       |
| `header.art`                                | 多行字符画（可留空），由 qikl-ansi-asset-forge 生成             |
| `header.big_title` / `subtitle` / `command` | 大字标题数组、副标题数组、头图下方的第二段命令             |
| `sections[]`                                | `{no, title, lines[]}`，`lines[]` 为纯文本，渲染时自动着色 |
| `footer`                                    | 底部 SETUP 一行命令                                        |
| `theme` / `width` / `height` / `font_size`  | classic / dracula / amber / mono，默认 853x1280、14px      |

保持每行短于约 90 个等宽字符；用前导空格表达层级，用 `→` 和 `/command` 触发自动着色，规则见 `references/visual-spec.md`。

### 2. 准备点阵素材（可选）

需要头像或点阵大标题时，调用配套 skill `qikl-ansi-asset-forge`：

```bash
python3 "{SKILLS}/qikl-ansi-asset-forge/scripts/forge.py" portrait photo.png --cols 34 --mode braille
python3 "{SKILLS}/qikl-ansi-asset-forge/scripts/forge.py" bigtext "LAUREN TAN" --style half
```

把输出粘贴进 spec 的 `header.art`（或替换 `big_title`）。不需要字符画时留空即可，头图会自动只渲染大字标题。

### 3. 渲染

```bash
python3 "{SKILLS}/qikl-terminal-ansi-poster/scripts/render_poster.py" \
  spec.json --out ./poster-out --check
```

常用参数：`--font`（指定等宽字体，中文必备）、`--theme dracula`、`--font-size 13`、`--width/--height`、`--html-only`。脚本会把字号从 `font_size` 逐档下调到 11px 以塞进 1280 高度；仍放不下时自动增高画布并打印警告。

### 4. 目视校验

打开 `poster.png` 检查：文字是否被裁、树线是否对齐、大标题是否压到副标题、字符画有没有豆腐块。同时读 `--check` 输出的 `longest` 与 `rows`；出现 `overflow` 或 `canvas was extended` 警告时先精简内容，而不是继续缩字号。

### 5. 交付与迭代

默认交付 PNG + HTML + ANSI 三份。需要更精细的排版时改 `assets/poster-template.html`，用 Playwright 截图；四条路线的取舍、环境检测与故障排查见 `references/routes.md`。用户要求配色/字重/密度调整时只改 spec 或主题，不重写脚本。

## 资源

- `scripts/render_poster.py`：spec 到三种产物的渲染器，含自动着色、自动 fit 与布局检查。
- `assets/example-spec.json`：pstack 七步协议的完整示例，可直接跑出复刻图。
- `assets/poster-template.html`：HTML/CSS 路线模板，占位符由渲染器填充。
- `references/visual-spec.md`：尺寸、配色、字体、树线、自动着色规则与常见坑。
- `references/routes.md`：PIL / HTML+Playwright / 真 ANSI / AI 生图四条路线与环境检测。
- 配套 `qikl-ansi-asset-forge`：点阵大字、图片转字符画、ANSI 主题色。

## 关键约束

- 禁止渐变、阴影、发光、装饰性卡片；这张图的说服力来自「它看起来就是终端输出」。
- 保持文字真实可读，不为了风格牺牲内容；不要用生图模型直接画密集小字。
- 输出文件写入用户指定的目录，不覆盖用户原有文件。
