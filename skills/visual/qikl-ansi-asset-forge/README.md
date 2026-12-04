# qikl-ansi-asset-forge · ANSI 点阵素材

生成可复制的点阵标题、Braille 或 ASCII 字符画，以及终端主题配色。标题可直接粘贴到终端，配色可导出成 CSS 变量。

## 实测 · 同一个标题的两种字形

给 `bigtext` 输入 `SIGNAL`。下图按字符单元呈现实际输出，第一段用上下半块把 7 行像素压到 4 行，第二段用完整方块输出 7 行。底部色样来自同次试用的 `amber` 主题。

![SIGNAL 半块和全块标题，以及 amber 主题的七个色样](examples/signal.png)

在当前 Skill 目录运行，可对照[半块标题原文](examples/signal.txt)和 [CSS 色值](examples/amber.css)。

```bash
python3 scripts/forge.py bigtext SIGNAL --style half
python3 scripts/forge.py bigtext SIGNAL --style full
python3 scripts/forge.py palette --preset amber --format css
```

`bigtext` 使用内置的拉丁字母、数字和少量标点字库。本次也用 `portrait` 将 Agnes 生成的纸船图转成了 56 列、21 行的 [Braille 字符画](examples/paper-boat.braille.txt)。在本仓库的当前 Skill 目录运行此例需要 Pillow。

```bash
python3 scripts/forge.py portrait ../qikl-agnes-image/examples/paper-boat.webp --mode braille --cols 56
```

[完整用法](SKILL.md)
