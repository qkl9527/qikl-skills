#!/usr/bin/env python3
"""Generate dot-matrix titles, ASCII/Braille portraits and ANSI palettes.

Usage:
  python3 forge.py bigtext "LAUREN TAN PSTACK" --style half
  python3 forge.py portrait photo.png --cols 40 --mode braille
  python3 forge.py palette --preset classic --format css
"""

import argparse
import json
import sys
from pathlib import Path

GLYPHS = {
    "A": ["01110", "10001", "10001", "11111", "10001", "10001", "10001"],
    "B": ["11110", "10001", "10001", "11110", "10001", "10001", "11110"],
    "C": ["01111", "10000", "10000", "10000", "10000", "10000", "01111"],
    "D": ["11110", "10001", "10001", "10001", "10001", "10001", "11110"],
    "E": ["11111", "10000", "10000", "11110", "10000", "10000", "11111"],
    "F": ["11111", "10000", "10000", "11110", "10000", "10000", "10000"],
    "G": ["01111", "10000", "10000", "10111", "10001", "10001", "01111"],
    "H": ["10001", "10001", "10001", "11111", "10001", "10001", "10001"],
    "I": ["11111", "00100", "00100", "00100", "00100", "00100", "11111"],
    "J": ["00111", "00010", "00010", "00010", "10010", "10010", "01100"],
    "K": ["10001", "10010", "10100", "11000", "10100", "10010", "10001"],
    "L": ["10000", "10000", "10000", "10000", "10000", "10000", "11111"],
    "M": ["10001", "11011", "10101", "10101", "10001", "10001", "10001"],
    "N": ["10001", "11001", "10101", "10011", "10001", "10001", "10001"],
    "O": ["01110", "10001", "10001", "10001", "10001", "10001", "01110"],
    "P": ["11110", "10001", "10001", "11110", "10000", "10000", "10000"],
    "Q": ["01110", "10001", "10001", "10001", "10101", "10010", "01101"],
    "R": ["11110", "10001", "10001", "11110", "10100", "10010", "10001"],
    "S": ["01111", "10000", "10000", "01110", "00001", "00001", "11110"],
    "T": ["11111", "00100", "00100", "00100", "00100", "00100", "00100"],
    "U": ["10001", "10001", "10001", "10001", "10001", "10001", "01110"],
    "V": ["10001", "10001", "10001", "10001", "10001", "01010", "00100"],
    "W": ["10001", "10001", "10001", "10101", "10101", "11011", "10001"],
    "X": ["10001", "10001", "01010", "00100", "01010", "10001", "10001"],
    "Y": ["10001", "10001", "01010", "00100", "00100", "00100", "00100"],
    "Z": ["11111", "00001", "00010", "00100", "01000", "10000", "11111"],
    "0": ["01110", "10001", "10011", "10101", "11001", "10001", "01110"],
    "1": ["00100", "01100", "00100", "00100", "00100", "00100", "01110"],
    "2": ["01110", "10001", "00001", "00010", "00100", "01000", "11111"],
    "3": ["11111", "00010", "00100", "00010", "00001", "10001", "01110"],
    "4": ["00010", "00110", "01010", "10010", "11111", "00010", "00010"],
    "5": ["11111", "10000", "11110", "00001", "00001", "10001", "01110"],
    "6": ["00110", "01000", "10000", "11110", "10001", "10001", "01110"],
    "7": ["11111", "00001", "00010", "00100", "01000", "01000", "01000"],
    "8": ["01110", "10001", "10001", "01110", "10001", "10001", "01110"],
    "9": ["01110", "10001", "10001", "01111", "00001", "00010", "01100"],
    " ": ["00000"] * 7,
    ".": ["00000", "00000", "00000", "00000", "00000", "01100", "01100"],
    "-": ["00000", "00000", "00000", "11111", "00000", "00000", "00000"],
    "/": ["00001", "00001", "00010", "00100", "01000", "10000", "10000"],
    ":": ["00000", "01100", "01100", "00000", "01100", "01100", "00000"],
}

PRESETS = {
    "classic": {
        "bg": "#0A0A0A", "fg": "#EDEDED", "green": "#38F26B",
        "magenta": "#FF4FB8", "dim": "#6E6E6E", "chrome": "#F5F5F2",
        "chrome_text": "#1A1A1A",
    },
    "dracula": {
        "bg": "#282A36", "fg": "#F8F8F2", "green": "#50FA7B",
        "magenta": "#FF79C6", "dim": "#6272A4", "chrome": "#E9E9F0",
        "chrome_text": "#282A36",
    },
    "amber": {
        "bg": "#120E08", "fg": "#F5DCB3", "green": "#FFB000",
        "magenta": "#FF7B3D", "dim": "#7A6547", "chrome": "#F0E7D5",
        "chrome_text": "#2A2013",
    },
    "mono": {
        "bg": "#080808", "fg": "#E8E8E8", "green": "#B8FFB8",
        "magenta": "#FFFFFF", "dim": "#6A6A6A", "chrome": "#F2F2F2",
        "chrome_text": "#101010",
    },
}


def glyph_rows(char):
    return GLYPHS.get(char.upper(), ["00000"] * 7)


def bigtext(text, style="half", spacing=1):
    words = text.upper().split("\n")
    out = []
    for word in words:
        rows = ["" for _ in range(8)]
        for ch in word:
            g = glyph_rows(ch) + ["00000"]
            for r in range(8):
                rows[r] += g[r] + "0" * spacing
        if style == "half":
            # Pack two pixel rows into one text row using upper/lower half blocks.
            packed = []
            for r in range(0, 8, 2):
                line = ""
                for c in range(len(rows[r])):
                    top = rows[r][c] == "1"
                    bottom = rows[r + 1][c] == "1"
                    line += "█" if top and bottom else "▀" if top else "▄" if bottom else " "
                packed.append(line.rstrip())
            out.extend(packed)
        else:
            out.extend([r.replace("1", "█").replace("0", " ").rstrip() for r in rows[:7]])
        out.append("")
    return "\n".join(out).rstrip() + "\n"


def portrait(path, cols=40, mode="braille", invert=False, dither=True, threshold=128):
    from PIL import Image, ImageOps

    im = Image.open(path).convert("L")
    if invert:
        im = ImageOps.invert(im)
    ratio = im.height / im.width
    if mode == "braille":
        rows = max(1, round(cols * ratio / 2))
        target = (cols * 2, rows * 4)
        small = im.resize(target, Image.LANCZOS)
        bw = small.convert("1", dither=Image.Dither.FLOYDSTEINBERG if dither else Image.Dither.NONE)
        px = bw.load()
        bits = ((0, 0, 0x01), (1, 0, 0x08), (0, 1, 0x02), (1, 1, 0x10),
                (0, 2, 0x04), (1, 2, 0x20), (0, 3, 0x40), (1, 3, 0x80))
        lines = []
        for cy in range(rows):
            line = ""
            for cx in range(cols):
                code = 0
                for dx, dy, bit in bits:
                    if px[cx * 2 + dx, cy * 4 + dy] > threshold:
                        code |= bit
                line += chr(0x2800 + code)
            lines.append(line.rstrip())
        return "\n".join(lines).rstrip() + "\n"

    rows = max(1, round(cols * ratio / 2))
    gray = ImageOps.autocontrast(im.resize((cols * 2, rows * 2), Image.LANCZOS), cutoff=1)
    bw = gray.convert("1", dither=Image.Dither.FLOYDSTEINBERG if dither else Image.Dither.NONE)
    px = bw.load()
    ramp = " .:-=+*#%@"
    lines = []
    for y in range(rows):
        line = ""
        for x in range(cols):
            hits = sum(1 for dy in (0, 1) for dx in (0, 1)
                       if px[x * 2 + dx, y * 2 + dy] > threshold)
            line += ramp[hits * (len(ramp) - 1) // 4]
        lines.append(line.rstrip())
    return "\n".join(lines).rstrip() + "\n"


def palette(preset="classic", fmt="json"):
    c = PRESETS[preset]
    if fmt == "css":
        return ":root {\n" + "\n".join(
            f"  --term-{k}: {v};" for k, v in c.items()
        ) + "\n}\n"
    if fmt == "ansi":
        def rgb(hexstr):
            h = hexstr.lstrip("#")
            return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))
        keys = ("fg", "green", "magenta", "dim")
        return "\n".join(
            f"{k:9s} \\033[38;2;{rgb(c[k])[0]};{rgb(c[k])[1]};{rgb(c[k])[2]}m" for k in keys
        ) + "\n"
    return json.dumps({"preset": preset, **c}, ensure_ascii=False, indent=2) + "\n"


def main():
    ap = argparse.ArgumentParser(description="ANSI poster asset generator")
    sub = ap.add_subparsers(dest="cmd", required=True)

    p = sub.add_parser("bigtext", help="render text as a 5x7 dot-matrix title")
    p.add_argument("text")
    p.add_argument("--style", choices=["half", "full"], default="half")
    p.add_argument("--spacing", type=int, default=1)
    p.add_argument("--out")

    p = sub.add_parser("portrait", help="convert an image to Braille/ASCII character art")
    p.add_argument("image")
    p.add_argument("--cols", type=int, default=40)
    p.add_argument("--mode", choices=["braille", "ascii"], default="braille")
    p.add_argument("--invert", action="store_true")
    p.add_argument("--no-dither", action="store_true")
    p.add_argument("--threshold", type=int, default=128)
    p.add_argument("--out")

    p = sub.add_parser("palette", help="emit a colour theme")
    p.add_argument("--preset", choices=sorted(PRESETS), default="classic")
    p.add_argument("--format", choices=["json", "css", "ansi"], default="json")
    p.add_argument("--out")

    a = ap.parse_args()
    if a.cmd == "bigtext":
        result = bigtext(a.text, a.style, a.spacing)
    elif a.cmd == "portrait":
        result = portrait(a.image, a.cols, a.mode, a.invert, not a.no_dither, a.threshold)
    else:
        result = palette(a.preset, a.format)

    if a.out:
        Path(a.out).write_text(result, encoding="utf-8")
        print(f"wrote {a.out}", file=sys.stderr)
    else:
        sys.stdout.write(result)


if __name__ == "__main__":
    main()
