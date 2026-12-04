# 四条实现路线与选型

## 路线 A：PIL 直绘 PNG（默认，零浏览器依赖）

`render_poster.py` 用 Pillow 直接画窗口栏、圆点、按钮、字符画、大字和逐 span 彩色文字，输出 `poster.png`。

- 优点：确定性最强，不依赖 Playwright / 字体服务 / 网络；尺寸精确；CI 可跑。
- 适用：批量生成、需要可复制文本、内容以英文为主。
- 依赖：`Pillow`（已验证 13.0.0 可用）。字体走系统自带 Menlo / SF Mono，缺失时降级到 PIL 默认字体。

## 路线 B：HTML + Playwright 截图（最灵活）

同一份 spec 会同时产出 `poster.html`（套用 `assets/poster-template.html`）。需要更精细排版（中文、自定义字体、hover 态、圆角）时改模板再截图：

```bash
npx playwright screenshot --viewport-size="853,1280" --full-page \
  "file:///abs/path/poster-out/poster.html" poster-html.png
```

或用 Python playwright（若环境已安装）：

```python
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    b = p.chromium.launch()
    pg = b.new_page(viewport={"width": 853, "height": 1280}, device_scale_factor=1)
    pg.goto("file:///abs/path/poster-out/poster.html")
    pg.locator(".window").screenshot(path="poster-html.png")
    b.close()
```

- 优点：CSS 能力全开，中文换行和字体回退更好。
- 缺点：需要浏览器；字体加载时序会导致首屏截图字形不一致，必要时 `pg.evaluate("document.fonts.ready")`。

## 路线 C：真 ANSI 文件

`render_poster.py` 同时产出 `poster.ansi`，内含 24-bit 颜色转义序列 `\033[38;2;R;G;Bm`。在 iTerm2 / kitty 里 `cat poster.ansi` 即可看到彩色终端输出，再截图。

- 优点：最「原教旨」，图中 `cat profile.ansi` 这类命令字面上成立。
- 缺点：终端字体、行距、窗口宽度不可控；不是所有终端都支持 24-bit 色。
- 可配合 `qikl-ansi-asset-forge` 的 `palette --format ansi` 取色值。

## 路线 D：AI 生图（仅作概念稿）

用图像模型直接生成时，采用下面的提示词骨架，并要求输出 853×1280：

> A vertical 853x1280 screenshot of a macOS terminal window, light grey title bar with red/yellow/green dots, title "xxx.prompt", a "Copy prompt" button at top right, pure black content area, monospaced green shell prompt, ASCII dot-matrix portrait on the left, large block-letter title on the right, seven numbered sections with Unicode tree lines, neon green section headings, magenta slash commands and arrows, white body text, no gradients, no shadows, crisp pixel-perfect text.

- 只在不需要逐字准确时使用：小字、树线、斜杠命令极易乱码。
- 需要真实可读文本时，改为「先生图做背景/头像，再用路线 A 把文字层叠上去」。

## 环境检测

```bash
python3 -c "import PIL; print(PIL.__version__)"     # 路线 A
node -v && npx playwright --version                 # 路线 B
python3 -c "import playwright"                     # 路线 B 的 Python 版
```

`npx playwright` 未安装时不要强行 `npm i -g`；优先用路线 A 出图，把 HTML 作为可编辑源一并交付。

## 故障排查

| 现象 | 处理 |
| --- | --- |
| 中文全是方块 | 用 `--font` 指向 CJK 等宽字体，或改走路线 B |
| 画布被自动增高 | 内容行数过多；精简 spec 或接受长图，不要硬压到 10px 以下 |
| 文字右侧被裁 | 看 `--check` 的 longest 输出，缩短该行或减小字号 |
| Braille 头像变豆腐块 | 换 `portrait --mode ascii`，或换支持 U+2800 的字体 |
| 大标题压到副标题 | 增大 spec 的 `font_size` 或减少 `big_title` 行数 |
