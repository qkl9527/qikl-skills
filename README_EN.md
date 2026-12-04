🌐 [中文](README.md) · **English**

# qikl Skills Library

AI agent skills for productivity, shared by qikl for Claude Code, Codex, OpenCode, WorkBuddy, and other agents.

![qikl Skills cover combining a lighthouse engraving, terminal poster, amber pixel lettering, and orange paper boat in a diagonal collage.](assets/readme-cover.webp)

## Skills Catalog

| Skill                                                                                         | What it does                                                                            |
| --------------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------- |
| [`qikl-dankoe-illustration`](#qikl-dankoe-illustration--ultra-dense-linocut-prompt-generator) | Write English and Chinese Midjourney prompts for fine-line engravings.                  |
| [`qikl-terminal-ansi-poster`](#qikl-terminal-ansi-poster--terminal-style-posters)                       | Lay out workflows, commands, and checklists as PNG, HTML, and ANSI posters.             |
| [`qikl-ansi-asset-forge`](#qikl-ansi-asset-forge--terminal-art-assets)                                  | Make dot-matrix titles, Braille or ASCII art, and terminal palettes.                    |
| [`qikl-agnes-video`](#qikl-agnes-video--agnes-video-25-flash)                                           | Generate short videos from text, keyframes, or references. The sample hit a full queue. |
| [`qikl-agnes-image`](#qikl-agnes-image--agnes-image-25-flash)                                           | Generate illustrations, concept art, and product imagery from text or image references. |

[Install](#how-to-install) · [See the samples](#sample-results)

## How to Install

### Install with an Agent

Send one of these prompts to your agent.

```text
# Install all skills
Install all skills from https://github.com/qkl9527/qikl-skills.

# Install a specific skill
Install the qikl-dankoe-illustration skill from https://github.com/qkl9527/qikl-skills.
```

### Manual Installation

Run the command for the skill you want in your terminal.

```bash
npx skills add qkl9527/qikl-skills --skill qikl-dankoe-illustration
npx skills add qkl9527/qikl-skills --skill qikl-terminal-ansi-poster
npx skills add qkl9527/qikl-skills --skill qikl-ansi-asset-forge
npx skills add qkl9527/qikl-skills --skill qikl-agnes-video
npx skills add qkl9527/qikl-skills --skill qikl-agnes-image
```

You can also clone the repository over HTTPS and add the skill directories you need to your agent’s search path.

```bash
git clone https://github.com/qkl9527/qikl-skills
```

Poster rendering and image-to-character conversion require Python 3 and Pillow. Agnes image and video generation require Node.js 18+, `tsx`, and a valid `AGNES_API_KEY`. [Get an Agnes API key](https://apihub.agnes-ai.com) · [Check pricing and eligibility](https://agnes-ai.com/zh-Hans/docs/pricing)

## Sample Results

### qikl-dankoe-illustration · Ultra-Dense Linocut Prompt Generator

The lighthouse keeper before dawn started as a bilingual prompt. Agnes Image 2.5 Flash rendered this 3:2 image from the English version. [Read both prompts](skills/qikl-dankoe-illustration/README.md)

![Lighthouse keeper and waves rendered in dense black-and-white engraving lines](skills/qikl-dankoe-illustration/examples/lighthouse.webp)

### qikl-terminal-ansi-poster · Terminal-Style Posters

The bundled seven-step pstack example produced an 853 × 1280 poster, plus HTML and ANSI text. [Example JSON](skills/qikl-terminal-ansi-poster/assets/example-spec.json) · [Rendering command and layout check (中文)](skills/qikl-terminal-ansi-poster/README.md)

![Seven-step pstack engineering workflow presented as a terminal poster](skills/qikl-terminal-ansi-poster/examples/pstack.png)

### qikl-ansi-asset-forge · Terminal Art Assets

The `SIGNAL` sample uses four rows of half-blocks or seven rows of full blocks, with colors from the `amber` palette. The paper boat was also converted into a 56-column Braille drawing. [Reproduction commands (中文)](skills/qikl-ansi-asset-forge/README.md) · [Copy the Braille drawing](skills/qikl-ansi-asset-forge/examples/paper-boat.braille.txt)

![Two versions of SIGNAL in amber dot-matrix lettering](skills/qikl-ansi-asset-forge/examples/signal.png)

### qikl-agnes-video · Agnes Video 2.5 Flash

The sample requested a 5-second, 16:9, 720P clip of a drifting paper boat. The API repeatedly returned HTTP 503 (`video_queue_full`) before assigning a `video_id`, so the run produced no clip. [Full prompt and commands](skills/qikl-agnes-video/README.md) · [See the CLI response](skills/qikl-agnes-video/examples/queue-full.png)

### qikl-agnes-image · Agnes Image 2.5 Flash

The prompt called for an orange origami boat and brass compass in morning light. The 1024 × 768 request returned a 1152 × 864 image. [Full prompt and reproduction command](skills/qikl-agnes-image/README.md)

![An orange paper boat and brass compass on a nautical chart in morning light](skills/qikl-agnes-image/examples/paper-boat.webp)

## Repo Structure

```
qikl-skills/
├── README.md                              # Chinese (default)
├── README_EN.md                           # English
├── .gitignore
├── assets/
│   └── readme-cover.webp                  # Repository cover
└── skills/
    ├── qikl-dankoe-illustration/
    │   ├── SKILL.md
    │   └── README.md                      # Bilingual prompts and rendered example
    ├── qikl-terminal-ansi-poster/
    │   ├── SKILL.md
    │   ├── README.md                      # Poster preview and rendering command
    │   ├── assets/
    │   │   └── example-spec.json
    │   └── scripts/
    │       └── render_poster.py
    ├── qikl-ansi-asset-forge/
    │   ├── SKILL.md
    │   ├── README.md                      # Dot-matrix lettering, character art, and palettes
    │   └── scripts/
    │       └── forge.py
    ├── qikl-agnes-video/
    │   ├── SKILL.md
    │   ├── README.md · README_CN.md
    │   └── scripts/
    │       ├── generate_video.ts          # Create video task
    │       ├── poll_video.ts              # Poll task status
    │       └── upload_image.ts            # Upload local images
    └── qikl-agnes-image/
        ├── SKILL.md
        ├── README.md · README_CN.md
        └── scripts/
            └── image.tsx                  # Text-to-image / image-to-image CLI
```

> Local directories such as `md/private/` and `output/` are listed in `.gitignore` and not tracked in the repo.

---

## Notes

- **API Key**: `qikl-agnes-*` Skills require a valid `AGNES_API_KEY` — never commit it to the repo
- **Private docs**: Local `md/private/` holds system prompts and other private content (gitignored)
- **Third-party Skills**: `qikl-agnes-image` / `qikl-agnes-video` are built on the [Agnes AI](https://apihub.agnes-ai.com) API; rights belong to the respective service provider

---

## Changelog

| Date       | Change                                                                         |
| ---------- | ------------------------------------------------------------------------------ |
| 2026-06-10 | README restructure · Added README_EN.md · Documented qikl-agnes-image / qikl-agnes-video |
| 2026-01-23 | Initial project · Added `qikl-dankoe-illustration`                             |
| —          | Added `qikl-agnes-image` · `qikl-agnes-video` Skills                                     |

---

## License

- **qikl-dankoe-illustration**: Original content — free to reference and use
- **qikl-agnes-image / qikl-agnes-video**: Subject to respective upstream and service terms

---

## Author · qikl

|        |                                                               |
| ------ | ------------------------------------------------------------- |
| GitHub | [qkl9527/qikl-skills](https://github.com/qkl9527/qikl-skills) |

---

> 💡 This is an actively maintained Skills collection. Have a new scenario or Skill idea? Issues and PRs welcome.
