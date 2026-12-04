---
name: qikl-ansi-asset-forge
description: 生成终端风海报所需的 ANSI 点阵素材，包括 5x7 点阵大标题、图片转 Braille 或 ASCII 字符画人像、四套 ANSI 主题色（JSON、CSS 变量、24 位转义序列）。适用于制作终端风信息图、ASCII 封面、代码块长图或任何需要等宽点阵字的配图。触发词包括点阵大字、字符画、ASCII art、ANSI 主题、figlet、终端海报素材。
agent_created: true
---

# ANSI 素材工厂

## Overview

为终端风海报提供三类可复用素材：点阵大字（5x7 字库，支持半块字符压缩）、图片转 Braille/ASCII 字符画、成套主题色。所有输出都是纯文本，可直接重定向到文件或粘贴进 `qikl-terminal-ansi-poster` 的 spec。

## 何时使用

- 需要一张 ASCII 人像、Logo 或图标放进黑底终端海报。
- 需要 figlet 风格的大标题，但环境里没有 figlet/toilet。
- 需要统一一套 ANSI 配色给 HTML、PNG 渲染器和终端转义序列复用。
- 与 `qikl-terminal-ansi-poster` 配合：先用本 skill 生成 `header.art` 和主题，再交给海报渲染器排版。

## 命令

Claude Code、Codex 等 Agent 可从用户或项目的 Skills 目录加载。运行时，将 `{SKILLS}` 替换为目标 `SKILL.md` 所在目录的上一级。

点阵大字（默认 half 模式用半块字符把 7 行像素压成 4 行文本）：

```bash
python3 "{SKILLS}/qikl-ansi-asset-forge/scripts/forge.py" bigtext "LAUREN TAN PSTACK" --style half
python3 "{SKILLS}/qikl-ansi-asset-forge/scripts/forge.py" bigtext "PROTOCOL" --style full --out title.txt
```

图片转字符画（braille 密度高，ascii 兼容性强）：

```bash
python3 "{SKILLS}/qikl-ansi-asset-forge/scripts/forge.py" portrait photo.png --cols 34 --mode braille --out art.txt
python3 "{SKILLS}/qikl-ansi-asset-forge/scripts/forge.py" portrait logo.png --cols 48 --mode ascii --invert
```

主题色（classic / dracula / amber / mono）：

```bash
python3 "{SKILLS}/qikl-ansi-asset-forge/scripts/forge.py" palette --preset classic
python3 "{SKILLS}/qikl-ansi-asset-forge/scripts/forge.py" palette --preset amber --format css
python3 "{SKILLS}/qikl-ansi-asset-forge/scripts/forge.py" palette --format ansi
```

三个子命令都支持 `--out FILE`；不传时输出到 stdout，便于管道拼接。

## 选型要点

- 点阵字库只含 A–Z、0–9 与 `.` `-` `/` `:` 和空格；中文标题不要用 `bigtext`，改用海报渲染器的系统字体大标题。
- `portrait` 的 `--cols` 是字符列数，不是像素；人像建议 30–40 列，超过 50 列在 853 宽画布里会挤掉右侧大标题。
- 字符单元宽高比约 1:2，脚本已按 `rows ≈ cols × (h/w) / 2` 补偿；结果仍显瘦长时调 `--cols` 或改用 `--mode ascii`。
- 深色背景配浅色人像时加 `--invert`；线稿图加 `--no-dither` 可避免噪点。
- Braille 需要字体支持 U+2800–U+28FF（macOS Menlo 支持）；出现豆腐块就换 ascii 模式。

## 资源

- `scripts/forge.py`：三个子命令的实现，仅依赖 Pillow。
- `references/glyphs.md`：5x7 字库覆盖范围、半块字符编码、Braille 点位映射、主题色表与调参建议。

## 关键约束

- 输出为纯文本，不生成图片；字符画是内容素材而非最终成品。
- 保持素材可复制、可 diff，不把结果硬编码进渲染脚本。
