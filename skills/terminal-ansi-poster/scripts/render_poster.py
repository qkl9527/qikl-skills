#!/usr/bin/env python3
"""Render a spec JSON into a terminal-style poster: PNG + HTML + ANSI text.

Usage:
  python3 render_poster.py spec.json --out ./out
  python3 render_poster.py spec.json --out ./out --font-size 14 --theme dracula
  python3 render_poster.py spec.json --out ./out --html-only
"""

import argparse
import html as html_mod
import json
import re
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

HERE = Path(__file__).resolve().parent
TEMPLATE = HERE.parent / "assets" / "poster-template.html"

PRESETS = {
    "classic": {"bg": "#0A0A0A", "fg": "#EDEDED", "green": "#38F26B",
                "magenta": "#FF4FB8", "dim": "#6E6E6E", "chrome": "#F5F5F2",
                "chrome_text": "#1A1A1A"},
    "dracula": {"bg": "#282A36", "fg": "#F8F8F2", "green": "#50FA7B",
                "magenta": "#FF79C6", "dim": "#6272A4", "chrome": "#E9E9F0",
                "chrome_text": "#282A36"},
    "amber": {"bg": "#120E08", "fg": "#F5DCB3", "green": "#FFB000",
              "magenta": "#FF7B3D", "dim": "#7A6547", "chrome": "#F0E7D5",
              "chrome_text": "#2A2013"},
    "mono": {"bg": "#080808", "fg": "#E8E8E8", "green": "#B8FFB8",
             "magenta": "#FFFFFF", "dim": "#6A6A6A", "chrome": "#F2F2F2",
             "chrome_text": "#101010"},
}

FONT_CANDIDATES = [
    "/System/Library/Fonts/Menlo.ttc",
    "/System/Library/Fonts/SFNSMono.ttf",
    "/System/Library/Fonts/Supplemental/Courier New.ttf",
    "/Library/Fonts/JetBrainsMono-Regular.ttf",
    "/System/Library/Fonts/PingFang.ttc",
    "/System/Library/Fonts/Helvetica.ttc",
]

TOKEN_RE = re.compile(
    r"(/[A-Za-z0-9_-]+|\[[A-Z0-9_, |]+\]|::|→|=>|"
    r"\b(?:PASS|FAIL|BLOCKED|NOT_RUN|LAUNCH|DOCTOR|DRIVE|EVIDENCE|CLEANUP|"
    r"UI|CLI|SETUP|INDEPENDENT|OBSERVABLE_SUCCESS)\b)"
)
TREE_RE = re.compile(r"([│├└─╰╯]+)")
KEYWORDS = {"PASS", "FAIL", "BLOCKED", "NOT_RUN", "LAUNCH", "DOCTOR", "DRIVE",
           "EVIDENCE", "CLEANUP", "UI", "CLI", "SETUP", "INDEPENDENT",
           "OBSERVABLE_SUCCESS"}


def rgb(value):
    h = value.lstrip("#")
    return tuple(int(h[i:i + 2], 16) for i in (0, 2, 4))


def load_font(path, size):
    if path:
        return ImageFont.truetype(path, size)
    for candidate in FONT_CANDIDATES:
        if Path(candidate).exists():
            try:
                return ImageFont.truetype(candidate, size)
            except Exception:
                continue
    return ImageFont.load_default()


def colorize(line):
    """Split a plain text line into (text, role) spans."""
    spans = []
    pos = 0
    for m in TOKEN_RE.finditer(line):
        if m.start() > pos:
            spans.extend(_split_tree(line[pos:m.start()]))
        tok = m.group(0)
        if tok.startswith("/"):
            role = "cmd"
        elif tok in ("::",):
            role = "green"
        elif tok in ("→", "=>"):
            role = "magenta"
        elif tok.startswith("["):
            role = "magenta"
        elif tok in KEYWORDS:
            role = "magenta" if tok in {"PASS", "FAIL", "BLOCKED", "NOT_RUN"} else "green"
        else:
            role = "fg"
        spans.append((tok, role))
        pos = m.end()
    if pos < len(line):
        spans.extend(_split_tree(line[pos:]))
    return spans or [(line, "fg")]


def _split_tree(text):
    out = []
    pos = 0
    for m in TREE_RE.finditer(text):
        if m.start() > pos:
            out.append((text[pos:m.start()], "fg"))
        out.append((m.group(0), "dim"))
        pos = m.end()
    if pos < len(text):
        out.append((text[pos:], "fg"))
    return out


def build_lines(spec):
    """Return a list of render rows: (kind, payload)."""
    rows = []
    shell = spec.get("shell", "user@host:~$")
    header = spec.get("header", {})
    rows.append(("shell", shell, spec.get("first_command", "cat profile.ansi")))
    rows.append(("header", header))
    rows.append(("shell", shell, header.get("command", "cat poster.prompt")))
    for section in spec.get("sections", []):
        rows.append(("section", section.get("no", "--"), section.get("title", "")))
        section_lines = section.get("lines", [])
        for i, line in enumerate(section_lines):
            if line and line[0] not in "│├└╰╯─":
                marker = "├─ " if i == 0 else ("└─ " if i == len(section_lines) - 1 else "│  ")
                line = marker + line
            rows.append(("text", colorize(line)))
        rows.append(("gap",))
    rows.append(("footer", spec.get("footer", {}).get("label", "SETUP"),
                 spec.get("footer", {}).get("command", "")))
    rows.append(("shell", shell, ""))
    return rows


def unit_height(row, line_h, header_h):
    if row[0] == "header":
        return header_h
    if row[0] == "gap":
        return line_h * 0.18
    return line_h


def choose_layout(rows, spec, font_path):
    width = int(spec.get("width", 853))
    height = int(spec.get("height", 1280))
    requested = int(spec.get("font_size", 14))
    chrome_h = 44
    pad_top, pad_bottom = 14, 16
    footer_reserve = 0
    best = None
    for fs in range(requested, 9, -1):
        font = load_font(font_path, fs)
        line_h = max(12, round(fs * 1.28))
        header = spec.get("header", {})
        art_lines = len(header.get("art", "").splitlines())
        art_h = art_lines * round(fs * 0.92) + 8
        text_h = (6 + len(header.get("big_title", [])) * round(fs * 3.35)
                  + 6 + len(header.get("subtitle", [])) * round(fs * 1.55))
        header_h = max(150, round(fs * 13), art_h + 10, text_h + 10)
        avail = height - chrome_h - pad_top - pad_bottom - footer_reserve
        need = sum(unit_height(r, line_h, header_h) for r in rows)
        best = (fs, font, line_h, header_h, need)
        if need <= avail:
            return width, height, *best, avail
    fs, font, line_h, header_h, need = best
    extra = int(need - (height - chrome_h - pad_top - pad_bottom))
    return width, height + extra + 24, fs, font, line_h, header_h, need, height - chrome_h - pad_top - pad_bottom


def draw_spans(draw, x, y, spans, font, colors, char_w):
    cursor = x
    for text, role in spans:
        if not text:
            continue
        color = colors.get(role, colors["fg"])
        draw.text((cursor, y), text, font=font, fill=color)
        cursor += font.getlength(text)
    return cursor


def render_png(spec, rows, out_path, font_path, layout):
    width, height, fs, font, line_h, header_h, need, avail = layout
    colors = {k: rgb(v) for k, v in PRESETS[spec.get("theme", "classic")].items()}
    chrome_h = 44
    pad_left, pad_top, pad_bottom = 24, 14, 16
    image = Image.new("RGB", (width, height), colors["bg"])
    draw = ImageDraw.Draw(image)

    # macOS-style title bar
    draw.rectangle([0, 0, width, chrome_h], fill=colors["chrome"])
    for i, c in enumerate(("#FF5F57", "#FEBC2E", "#28C840")):
        cx, cy = 22 + i * 22, 22
        draw.ellipse([cx - 6, cy - 6, cx + 6, cy + 6], fill=rgb(c))
    chrome_font = load_font(font_path, max(11, round(fs * 1.02)))
    title = spec.get("window_title", "poster.prompt")
    tw = chrome_font.getlength(title)
    draw.text(((width - tw) / 2, chrome_h / 2 - fs * 0.55), title,
              font=chrome_font, fill=colors["chrome_text"])
    label = spec.get("copy_label", "Copy prompt")
    btn_w = chrome_font.getlength(label) + 46
    btn_x = width - pad_left - btn_w
    draw.rounded_rectangle([btn_x, 8, width - pad_left, chrome_h - 8],
                           radius=6, fill="#FFFFFF", outline="#C9C9C9", width=1)
    draw.rectangle([btn_x + 12, 17, btn_x + 20, 27], outline="#333333", width=1)
    draw.rectangle([btn_x + 15, 14, btn_x + 23, 24], fill="#FFFFFF",
                   outline="#333333", width=1)
    draw.text((btn_x + 30, chrome_h / 2 - fs * 0.55), label,
              font=chrome_font, fill="#222222")

    y = chrome_h + pad_top
    char_w = font.getlength("M")
    art_font = load_font(font_path, max(9, round(fs * 0.78)))
    big_font = load_font(font_path, round(fs * 3.0))
    sub_font = load_font(font_path, round(fs * 1.12))

    for row in rows:
        kind = row[0]
        if kind == "shell":
            _, shell, command = row
            draw_spans(draw, pad_left, y, [(shell + " ", "green"), (command, "fg")],
                       font, colors, char_w)
            if not command:
                draw.rectangle([pad_left + font.getlength(shell + " "), y + 2,
                                pad_left + font.getlength(shell + " ") + char_w * 0.7,
                                y + line_h - 3], fill=colors["fg"])
            y += line_h
        elif kind == "header":
            header = row[1]
            art = header.get("art", "")
            art_x = pad_left + 6
            art_y = y + 8
            art_w = 0
            if art:
                art_line_h = round(fs * 0.92)
                for i, ln in enumerate(art.splitlines()):
                    draw.text((art_x, art_y + i * art_line_h), ln,
                              font=art_font, fill=colors["fg"])
                    art_w = max(art_w, art_font.getlength(ln))
            tx = art_x + art_w + (28 if art else 0)
            ty = y + 6
            for line in header.get("big_title", []):
                draw.text((tx, ty), line, font=big_font, fill=colors["fg"],
                          stroke_width=1, stroke_fill=colors["fg"])
                ty += round(fs * 3.35)
            ty += 6
            for line in header.get("subtitle", []):
                draw.text((tx, ty), line, font=sub_font, fill=colors["fg"])
                ty += round(fs * 1.55)
            y += header_h
        elif kind == "section":
            _, no, title = row
            draw.text((pad_left, y), no, font=font, fill=colors["fg"])
            draw.text((pad_left + char_w * 3.2, y), "|", font=font, fill=colors["dim"])
            draw_spans(draw, pad_left + char_w * 5.2, y,
                       [(":: " + title, "green")], font, colors, char_w)
            y += line_h
        elif kind == "text":
            spans = row[1]
            leading = len(spans[0][0]) - len(spans[0][0].lstrip(" ")) if spans else 0
            base_x = pad_left + char_w * 6.0 + leading * char_w
            draw_spans(draw, base_x, y, spans, font, colors, char_w)
            y += line_h
        elif kind == "gap":
            y += line_h * 0.18
        elif kind == "footer":
            _, label, command = row
            draw.line([pad_left, y + 4, width - pad_left, y + 4],
                      fill=colors["dim"], width=1)
            y += 12
            draw_spans(draw, pad_left, y,
                       [(label + "   ", "fg"), (command, "green")], font, colors, char_w)
            y += line_h * 1.2
    image.save(out_path, "PNG")
    return image


def render_html(spec, rows, out_path, layout):
    width, height, fs, _font, line_h, _header_h, _need, _avail = layout
    colors = PRESETS[spec.get("theme", "classic")]
    css_vars = "\n".join(f"    --term-{k}: {v};" for k, v in colors.items())
    body = []
    for row in rows:
        kind = row[0]
        if kind == "shell":
            body.append(f'<div class="line"><span class="green">{html_mod.escape(row[1])} </span>'
                        f'<span>{html_mod.escape(row[2])}</span></div>')
        elif kind == "header":
            h = row[1]
            art = html_mod.escape(h.get("art", ""))
            body.append('<div class="header">'
                        f'<pre class="art">{art}</pre>'
                        '<div class="headtext">'
                        + "".join(f'<div class="big">{html_mod.escape(t)}</div>'
                                  for t in h.get("big_title", []))
                        + "".join(f'<div class="sub">{html_mod.escape(t)}</div>'
                                  for t in h.get("subtitle", []))
                        + "</div></div>")
        elif kind == "section":
            body.append(f'<div class="line section"><span class="num">{html_mod.escape(row[1])}</span>'
                        f'<span class="dim"> | </span><span class="green">:: {html_mod.escape(row[2])}</span></div>')
        elif kind == "text":
            parts = "".join(f'<span class="{role}">{html_mod.escape(text)}</span>'
                            for text, role in row[1])
            body.append(f'<div class="line indent">{parts}</div>')
        elif kind == "gap":
            body.append('<div class="gap"></div>')
        elif kind == "footer":
            body.append('<div class="footer"><hr>'
                        f'<div class="line"><span>{html_mod.escape(row[1])}&nbsp;&nbsp;&nbsp;</span>'
                        f'<span class="green">{html_mod.escape(row[2])}</span></div></div>')
    template = TEMPLATE.read_text(encoding="utf-8")
    result = (template
              .replace("{{CSS_VARS}}", css_vars)
              .replace("{{FONT_SIZE}}", str(fs))
              .replace("{{LINE_HEIGHT}}", str(line_h))
              .replace("{{WIDTH}}", str(width))
              .replace("{{TITLE}}", html_mod.escape(spec.get("window_title", "poster.prompt")))
              .replace("{{COPY_LABEL}}", html_mod.escape(spec.get("copy_label", "Copy prompt")))
              .replace("{{CONTENT}}", "\n".join(body)))
    out_path.write_text(result, encoding="utf-8")


def render_ansi(spec, rows, out_path):
    colors = PRESETS[spec.get("theme", "classic")]

    def esc(role):
        h = colors.get(role, colors["fg"]).lstrip("#")
        r, g, b = (int(h[i:i + 2], 16) for i in (0, 2, 4))
        return f"\033[38;2;{r};{g};{b}m"

    out = []
    for row in rows:
        kind = row[0]
        if kind == "shell":
            out.append(f"{esc('green')}{row[1]} {esc('fg')}{row[2]}\033[0m")
        elif kind == "header":
            h = row[1]
            out.extend(h.get("art", "").splitlines())
            out.append("")
            out.extend(f"{esc('fg')}{t}\033[0m" for t in h.get("big_title", []))
            out.extend(h.get("subtitle", []))
        elif kind == "section":
            out.append(f"{esc('fg')}{row[1]} | {esc('green')}:: {row[2]}\033[0m")
        elif kind == "text":
            out.append("   " + "".join(f"{esc(role)}{text}" for text, role in row[1]) + "\033[0m")
        elif kind == "gap":
            out.append("")
        elif kind == "footer":
            out.append("-" * 72)
            out.append(f"{esc('fg')}{row[1]}   {esc('green')}{row[2]}\033[0m")
    out_path.write_text("\n".join(out) + "\n", encoding="utf-8")


def main():
    ap = argparse.ArgumentParser(description="Render a terminal-style poster")
    ap.add_argument("spec", help="path to spec JSON")
    ap.add_argument("--out", default="./poster-out", help="output directory")
    ap.add_argument("--font", help="path to a monospace TTF/TTC font")
    ap.add_argument("--font-size", type=int, help="override spec font_size")
    ap.add_argument("--theme", choices=sorted(PRESETS), help="override spec theme")
    ap.add_argument("--width", type=int, help="override spec width")
    ap.add_argument("--height", type=int, help="override spec height")
    ap.add_argument("--html-only", action="store_true", help="skip PNG rendering")
    ap.add_argument("--check", action="store_true", help="print layout metrics")
    a = ap.parse_args()

    spec = json.loads(Path(a.spec).read_text(encoding="utf-8"))
    if a.font_size:
        spec["font_size"] = a.font_size
    if a.theme:
        spec["theme"] = a.theme
    if a.width:
        spec["width"] = a.width
    if a.height:
        spec["height"] = a.height

    out_dir = Path(a.out)
    out_dir.mkdir(parents=True, exist_ok=True)
    rows = build_lines(spec)
    layout = choose_layout(rows, spec, a.font)
    width, height, fs, font, line_h, header_h, need, avail = layout

    if not a.html_only:
        render_png(spec, rows, out_dir / "poster.png", a.font, layout)
    render_html(spec, rows, out_dir / "poster.html", layout)
    render_ansi(spec, rows, out_dir / "poster.ansi")

    longest = 0
    for r in rows:
        if r[0] == "text":
            longest = max(longest, sum(font.getlength(t) for t, _ in r[1]))
    print(f"output   : {out_dir.resolve()}")
    print(f"canvas   : {width}x{height} (requested {spec.get('width', 853)}x{spec.get('height', 1280)})")
    print(f"font     : {fs}px, line height {line_h}px, header {header_h}px")
    print(f"rows     : {len(rows)}, needed {round(need)}px / available {avail}px")
    print(f"longest  : {round(longest)}px vs content width {width - 48}px")
    if need > avail:
        print("WARNING  : content exceeded the requested height; canvas was extended", file=sys.stderr)
    if longest > width - 48:
        print("WARNING  : at least one line overflows the horizontal padding", file=sys.stderr)
    if a.check:
        names = ["poster.html", "poster.ansi"]
        if not a.html_only:
            names.insert(0, "poster.png")
        print("files    : " + ", ".join(names))


if __name__ == "__main__":
    main()
