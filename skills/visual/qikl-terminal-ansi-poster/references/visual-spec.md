# 终端风海报视觉规范

## 画布与窗口

- 标准竖版 853 × 1280（X 单图最佳比例约 1:1.5）。内容更多时允许增高，但宽度固定 853。
- 标题栏高 44px，浅灰白底 `#F5F5F2`，左上三个 12px 圆点（`#FF5F57` / `#FEBC2E` / `#28C840`，间距 8px），标题居中，右上角白底圆角按钮 `Copy prompt`（PNG 中不可点击，纯装饰）。
- 内容区纯黑 `#0A0A0A`，左右内边距 24px，顶部 14px，底部 16px。
- 禁止渐变、阴影、发光、圆角卡片、插画背景。这是「终端输出」，不是 UI 设计稿。

## 字体与排版

- 只用等宽字体：SF Mono / Menlo / JetBrains Mono / Consolas。中文必须用 CJK 等宽字体，否则树线和缩进会错位；可用 `--font` 指定（macOS 上 `/System/Library/Fonts/PingFang.ttc` 可作回退，但非严格等宽）。
- 正文默认 14px，行高约 1.34 倍；内容多时渲染器自动降到 11px 以塞进 1280 高度。低于 11px 不要继续缩，改为增高画布。
- 大标题字号约正文 3 倍，副标题约 1.1 倍。
- 所有层级靠**空格缩进 + Unicode 制表符**表达：`│` `├─` `└─` `╰` `╯`。不要用图片画连线。
- 章节格式固定：`NN | :: TITLE`，编号白色、`|` 灰色、标题绿色。

## 配色（classic 主题）

| 角色 | 色值 | 用法 |
| --- | --- | --- |
| bg | `#0A0A0A` | 内容区背景 |
| fg | `#EDEDED` | 正文 |
| green | `#38F26B` | shell 提示符、`::` 章节标题、命令关键字、底部 SETUP 命令 |
| magenta | `#FF4FB8` | `/slash-command`、`[PLACEHOLDER]`、箭头 `→`、PASS/FAIL/BLOCKED |
| dim | `#6E6E6E` | 树线、竖线、分隔线 |
| chrome | `#F5F5F2` | 标题栏 |

另有 `dracula` / `amber` / `mono` 三套预设，通过 spec 的 `theme` 或 `--theme` 切换。

## 自动着色规则

`render_poster.py` 对 `sections[].lines[]` 里的纯文本自动上色，无需手工标 span：

- `/word` → 洋红
- `[UPPER_CASE]` → 洋红
- `→` `=>` → 洋红
- `PASS` `FAIL` `BLOCKED` `NOT_RUN` → 洋红
- `LAUNCH` `DOCTOR` `DRIVE` `EVIDENCE` `CLEANUP` `UI` `CLI` `SETUP` `INDEPENDENT` → 绿色
- 制表符 → 灰色
- 其余 → 白色

需要精确控制时，改脚本里的 `TOKEN_RE` / `KEYWORDS`，或扩展 spec 支持显式 spans。

## 常见坑

- **中文字符宽度**：一个 CJK 字符约等于两个等宽字符宽，`font.getlength()` 逐段累加能处理，但树线对齐仍可能偏移；中文海报建议树线只用 ASCII `|` `+-`。
- **Braille 字符**：部分字体缺字形会显示豆腐块；macOS Menlo 支持 U+2800–U+28FF，Linux 需装 `fonts-symbola` 之类。
- **ASCII 头像宽高比**：字符单元大约 1:2，图片转字符画时高度要按 `rows ≈ cols × (h/w) / 2` 补偿，否则人像被拉长。
- **抗锯齿**：截图导出用 1× deviceScaleFactor 即可，2× 会让小字发虚；PNG 直绘模式没有这个问题。
- **文字截断**：渲染结束会打印 `longest` 与内容宽度对比，出现 `overflow` 警告时缩短该行或减小字号，不要让文字被裁掉。
