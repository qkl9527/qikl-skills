🌐 [中文](README.md) · **English**

# qikl Skills Library

> *"Say one sentence. The agent picks the right Skill. You get something usable."*

<br>

**An Agent Skills collection for everyday workflows — covering visual prompts, terminal posters, dot-matrix assets, video generation, and image generation.**

<br>

Talk directly in Cursor or Claude Code and Skills activate automatically: write ultra-dense engraving prompts for Midjourney, render terminal-style posters, make character art, or generate videos and images through the Agnes API.

```
# Install individual Skills (recommended)
npx skills add qkl9527/qikl-skills --skill qikl-dankoe-illustration
npx skills add qkl9527/qikl-skills --skill terminal-ansi-poster
npx skills add qkl9527/qikl-skills --skill ansi-asset-forge
npx skills add qkl9527/qikl-skills --skill agnes-video
npx skills add qkl9527/qikl-skills --skill agnes-image

# Or clone the full repo
git clone git@github.com:qkl9527/qikl-skills.git
```

Works across agents — Cursor, Claude Code, Codex, and any runtime that supports Skills.

[Install](#ready-to-use) · [Capabilities](#capabilities) · [Skills Catalog](#skills-catalog) · [Repo Structure](#repo-structure) · [Development](#development)

<br>

---

## Ready to Use

```bash
# Install on demand (--skill selects a Skill under skills/)
npx skills add qkl9527/qikl-skills --skill qikl-dankoe-illustration
npx skills add qkl9527/qikl-skills --skill terminal-ansi-poster
npx skills add qkl9527/qikl-skills --skill ansi-asset-forge
npx skills add qkl9527/qikl-skills --skill agnes-video
npx skills add qkl9527/qikl-skills --skill agnes-image
```

**agnes-video / agnes-image** require Node.js 18+, `tsx`, and an API key.

```bash
export AGNES_API_KEY="sk-xxxxxxxxxxxxxxxxxxxxxxxx"
# Get a key: https://apihub.agnes-ai.com
npm install -g tsx   # Required to run bundled scripts
```

Then talk to your agent:

```
"Create an ultra-dense DanKoe-style engraving prompt about AI replacing human labor"
"Lay out this release checklist as a vertical terminal-style poster"
"Make a SIGNAL dot-matrix title in the amber color theme"
"Turn this product shot into a 5-second promo video at 720P and 16:9"
"Generate a cyberpunk cat illustration with Agnes and save it to cat.png"
```

No buttons, no panels — Skills start working as soon as they read your intent.

---

## Capabilities

| Skill | Deliverables | Typical Use Cases | Dependencies |
|-------|--------------|-------------------|--------------|
| **qikl-dankoe-illustration** | Bilingual Midjourney prompts · Step-by-step guided interaction | Linocut / woodcut / Gustave Doré / DanKoe illustrations | None |
| **terminal-ansi-poster** | PNG, HTML, ANSI text | Vertical posters for workflows and checklists | Python 3, Pillow |
| **ansi-asset-forge** | Dot-matrix lettering, Braille and ASCII art, palettes | Terminal title art and image-to-character conversion | Python 3, plus Pillow for image conversion |
| **agnes-video** | MP4 · Async task + polling | Text prompts, first and last frames, media references | `AGNES_API_KEY` · `tsx` |
| **agnes-image** | PNG / URL · Text-to-image · Image-to-image | Illustrations, concept art, social images, product mockups | `AGNES_API_KEY` · `tsx` |

---

## Skills Catalog

### qikl-dankoe-illustration · Ultra-Dense Linocut Prompt Generator

**Original Skill** · Generates Midjourney prompts in an extreme-density fine-line engraving style.

19th-century astronomical woodcut aesthetic — pure black ink on white, ultra-high contrast, dense parallel wavy lines and curved hatching, Gustave Doré meets outsider-art intensity.

**Core features:**
- Non-negotiable ultra-dense linocut aesthetic rules (100% enforced unless the user explicitly requests a different style)
- Active guided interaction: understand → suggest → confirm → next step
- Five-step workflow: theme / visual elements / mood / bottom text / technical parameters
- Bilingual prompt output (Chinese and English)

**Trigger keywords:** `ultra-dense linocut` · `Gustave Doré style` · `woodcut engraving` · `DanKoe illustration` · `illustration`

**Sample run · The lighthouse keeper before dawn**

The brief specified a lighthouse keeper, a curling wave, no lettering, and a 3:2 landscape composition. The Skill produced both English and Chinese Midjourney prompts. Agnes Image 2.5 Flash rendered the illustration below from the English prompt. [Read both versions of the prompt](skills/qikl-dankoe-illustration/README.md)

![A lighthouse keeper above a curling wave in fine black-and-white engraving lines](skills/qikl-dankoe-illustration/examples/lighthouse.webp)

<details>
<summary>Example prompts</summary>

```
"Create a DanKoe-style illustration about the lonely knowledge worker"
"Generate a Gustave Doré linocut prompt with a library and ancient books"
```

</details>

---

### terminal-ansi-poster · Terminal-Style Posters

Render a structured JSON file as a vertical poster in PNG, HTML, and true-color ANSI text. The bundled seven-step pstack example produced an 853 × 1280 poster. The layout check reported 71 rows and a longest line of 455 px within 805 px of available width.

<a href="skills/terminal-ansi-poster/examples/pstack.png"><img src="skills/terminal-ansi-poster/examples/pstack.png" alt="Seven-step pstack engineering workflow presented as a terminal poster" width="430"></a>

```bash
python3 skills/terminal-ansi-poster/scripts/render_poster.py \
  skills/terminal-ansi-poster/assets/example-spec.json --out ./poster-out --check
```

[Example JSON](skills/terminal-ansi-poster/assets/example-spec.json) · [Full walkthrough (中文)](skills/terminal-ansi-poster/README.md)

---

### ansi-asset-forge · Terminal Art Assets

Generate 5 × 7 dot-matrix lettering, turn images into Braille or ASCII art, and export terminal palettes as JSON, CSS variables, or ANSI color sequences.

The preview shows `SIGNAL` in four rows of half-block characters and seven rows of full-block characters, with swatches from the `amber` palette. The same run also converted the paper boat preview into a 56-column Braille drawing. [Copy the Braille drawing](skills/ansi-asset-forge/examples/paper-boat.braille.txt)

![SIGNAL in half-block and full-block styles above seven amber palette swatches](skills/ansi-asset-forge/examples/signal.png)

```bash
python3 skills/ansi-asset-forge/scripts/forge.py bigtext SIGNAL --style half
python3 skills/ansi-asset-forge/scripts/forge.py bigtext SIGNAL --style full
python3 skills/ansi-asset-forge/scripts/forge.py palette --preset amber --format css
```

[More examples and source assets (中文)](skills/ansi-asset-forge/README.md)

---

### agnes-video · Agnes Video 2.5 Flash

**Wrapper Skill** · Generates videos asynchronously via the Agnes Video API — task creation and polling are separate steps.

| Mode | Description |
|------|-------------|
| Text-to-video | Generate short clips from text prompts |
| Keyframes | Animate a still image or control the first and last frames |
| References | Guide generation with image or audio references |

```bash
# 1. Create task
tsx skills/agnes-video/scripts/generate_video.ts \
  "a cinematic shot of a cat walking in the rain"

# 2. Poll for result
tsx skills/agnes-video/scripts/poll_video.ts "<video_id>"
```

**Sample run · Drifting paper boat**

The 5-second, 16:9, 720P request repeatedly returned HTTP 503 (`video_queue_full`) before the service assigned a `video_id`. The image shows the CLI response. Once the queue has capacity, rerun the creation command and poll the returned ID.

![The video creation CLI reports HTTP 503 video_queue_full](skills/agnes-video/examples/queue-full.png)

[Full prompt and reproduction command](skills/agnes-video/README.md) · [中文](skills/agnes-video/README_CN.md)

---

### agnes-image · Agnes Image 2.5 Flash

**Wrapper Skill** · Generates images via the Agnes Image API, with bundled `scripts/image.tsx` for reliable execution.

- **Text-to-image**: Short prompts are auto-expanded before generation
- **Image-to-image**: Supports URLs, local files, and Data URI Base64
- **Flexible output**: Save with `--output`, or print URL / Base64 to stdout

```bash
tsx skills/agnes-image/scripts/image.tsx \
  --prompt "a cat sitting on a windowsill" \
  --output cat.png
```

**Sample output · Paper boat on a nautical chart**

The prompt called for an orange origami boat, a brass compass, and low morning light. The request used 1024 × 768, and the API returned a 1152 × 864 PNG. The WebP preview preserves the returned dimensions.

![An orange paper boat and brass compass on a nautical chart in morning light](skills/agnes-image/examples/paper-boat.webp)

[Full prompt and reproduction command](skills/agnes-image/README.md) · [中文](skills/agnes-image/README_CN.md)

---

## Project Philosophy

| Principle | Description |
|-----------|-------------|
| **Practical first** | Each Skill installs and runs out of the box — focused on triggers and agent interaction |
| **Scenario-driven** | Each Skill maps to a real use case, not a pile of demos |
| **Original + wrapped** | Original workflow Skills coexist with third-party API wrapper Skills |
| **Continuous iteration** | Improve SKILL.md and bundled scripts based on real usage feedback |

**Skill layers:**

- **Workflow Skills** (`qikl-dankoe-illustration`): Define aesthetic rules + multi-step interaction protocols — the agent acts as a "prompt director"
- **Local tools** (`terminal-ansi-poster` / `ansi-asset-forge`) render posters and produce character art locally.
- **API tools** (`agnes-video` / `agnes-image`) generate videos and images through the Agnes API.

---

## Repo Structure

```
qikl-skills/
├── README.md                              # Chinese (default)
├── README_EN.md                           # English
├── .gitignore
└── skills/
    ├── qikl-dankoe-illustration/
    │   ├── SKILL.md
    │   └── README.md                      # Bilingual prompts and rendered example
    ├── terminal-ansi-poster/
    │   ├── SKILL.md
    │   ├── README.md                      # Poster preview and rendering command
    │   ├── assets/
    │   │   └── example-spec.json
    │   └── scripts/
    │       └── render_poster.py
    ├── ansi-asset-forge/
    │   ├── SKILL.md
    │   ├── README.md                      # Dot-matrix lettering, character art, and palettes
    │   └── scripts/
    │       └── forge.py
    ├── agnes-video/
    │   ├── SKILL.md
    │   ├── README.md · README_CN.md
    │   └── scripts/
    │       ├── generate_video.ts          # Create video task
    │       ├── poll_video.ts              # Poll task status
    │       └── upload_image.ts            # Upload local images
    └── agnes-image/
        ├── SKILL.md
        ├── README.md · README_CN.md
        └── scripts/
            └── image.tsx                  # Text-to-image / image-to-image CLI
```

> Local directories such as `md/private/` and `output/` are listed in `.gitignore` and not tracked in the repo.

---

## Development

### Create a New Skill

1. Create a directory under `skills/` and write `SKILL.md` (with `name` + `description` frontmatter)
2. If CLI tools are needed, put them in `scripts/` and reference absolute paths in SKILL.md
3. Optionally add `README.md` for humans; `SKILL.md` is for agents
4. Update [Capabilities](#capabilities) and [Skills Catalog](#skills-catalog) in both README files

### Minimum SKILL.md Structure

```yaml
---
name: your-skill-name
description: One-line summary + trigger keywords (agents use this to decide activation)
---

# Title

## Core rules / workflow
## Examples
```

### Local Debugging

```bash
# Clone and reference paths directly
git clone git@github.com:qkl9527/qikl-skills.git
# Add skills/ subdirectories to your agent's Skill search path in settings
```

---

## Notes

- **API Key**: `agnes-*` Skills require a valid `AGNES_API_KEY` — never commit it to the repo
- **Private docs**: Local `md/private/` holds system prompts and other private content (gitignored)
- **Third-party Skills**: `agnes-image` / `agnes-video` are built on the [Agnes AI](https://apihub.agnes-ai.com) API; rights belong to the respective service provider

---

## Changelog

| Date | Change |
|------|--------|
| 2026-06-10 | README restructure · Added README_EN.md · Documented agnes-image / agnes-video |
| 2026-01-23 | Initial project · Added `qikl-dankoe-illustration` |
| — | Added `agnes-image` · `agnes-video` Skills |

---

## License

- **qikl-dankoe-illustration**: Original content — free to reference and use
- **agnes-image / agnes-video**: Subject to respective upstream and service terms

---

## Author · qikl

| | |
|---|---|
| GitHub | [qkl9527/qikl-skills](https://github.com/qkl9527/qikl-skills) |

---

> 💡 This is an actively maintained Skills collection. Have a new scenario or Skill idea? Issues and PRs welcome.
