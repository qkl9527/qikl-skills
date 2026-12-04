# qikl-terminal-ansi-poster · 终端风海报

把包含标题、章节和命令的 JSON 排成一张竖版信息图。一次渲染会生成 PNG、可在浏览器打开的 HTML，以及支持真彩色终端的 ANSI 文本。

## 实测 · pstack 七步流程

用自带的 [example-spec.json](assets/example-spec.json) 渲染了下面这张海报。布局检查得到 71 行，最长一行 455 px，可用宽度 805 px，画布保持 853 × 1280。点击图片可查看原图。

[![pstack 七步工程流程，黑底终端中以绿色章节名和树线排版](examples/pstack.png)](examples/pstack.png)

在当前 Skill 目录运行，需安装 Python 3 和 Pillow。

```bash
python3 scripts/render_poster.py assets/example-spec.json --out ./poster-out --check
```

打开 `poster-out/poster.png` 看发布效果，打开 `poster-out/poster.html` 检查浏览器排版，或运行 `cat poster-out/poster.ansi` 看终端版本。要换成自己的流程，复制 JSON 后修改 `header`、`sections` 和 `footer`。[完整用法](SKILL.md)
