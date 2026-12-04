---
name: qikl-agnes-video
description: Use when the user asks to generate a video, animate still images, control first or last frames, or create a video from image references with Agnes AI.
metadata:
  author: sapiens-ai
  version: "2.0.0"
---

# Agnes Video 2.5 Flash

Use the bundled scripts with Node.js 18+, `tsx` (or `npx tsx`), and an API key in `AGNES_API_KEY` from [Agnes API Hub](https://apihub.agnes-ai.com).

## Verify free access

Create tasks only with `agnes-video-2.5-flash` at `720P`. The $0 rate applies to eligible `default` accounts during the promotion. Agent Plan calls consume Credits. Check the [official pricing](https://agnes-ai.com/zh-Hans/docs/pricing) and account eligibility before submitting a generation task. If either check fails, stop and report the reason. When the API rejects a request, report the error or correct the parameters within Flash limits.

## Generate and poll

Agents such as Claude Code and Codex can load skills from user or project directories. Replace `{SKILLS}` with the parent of the directory that contains the target `SKILL.md`.

```bash
tsx "{SKILLS}/qikl-agnes-video/scripts/generate_video.ts" "A cat walks through a rainy alley, slow tracking shot" --seconds 5
tsx "{SKILLS}/qikl-agnes-video/scripts/poll_video.ts" "<video_id>"
```

The creation script prints JSON with `video_id` and `task_id`. Use `video_id` to poll. Return the completed `video_url` to the user. For an existing in-progress task with only a legacy task ID, the polling script accepts `--task-id`.

## Choose the generation mode

| Mode | When to use | Input |
|---|---|---|
| `text` | Generate from a prompt alone | Prompt |
| `keyframe` | Animate an image or control the first and last frames | `--first-frame`, `--last-frame`, or both |
| `reference` | Use visual or audio material as inspiration | `--images` and/or `--audios` as comma-separated URLs |

```bash
tsx "{SKILLS}/qikl-agnes-video/scripts/generate_video.ts" "Slowly pull back while the cat looks up" \
  --first-frame "https://example.com/cat.png"
tsx "{SKILLS}/qikl-agnes-video/scripts/generate_video.ts" "Follow the character in <Picture 1> as it enters the scene" \
  --mode reference --images "https://example.com/cat.png,https://example.com/alley.png"
```

For local files, upload them with `tsx "{SKILLS}/qikl-agnes-video/scripts/upload_image.ts" "<file1>" ["<file2>"]`. Use the returned URLs in the generation script. Keep media URLs publicly accessible until the task completes.

Choose `--seconds` from 4 to 12 and `--aspect-ratio` from `21:9`, `16:9`, `4:3`, `1:1`, `3:4`, `9:16`. Defaults are 5 seconds and `16:9`. Reference mode accepts up to five images and three audio clips. For requests with larger sets or video references, explain the Flash limits and use only a supported input the user has authorized.

Describe the subject, action, scene, and camera motion. In reference mode, identify the purpose of each input with `<Picture N>` or `<Audio N>` in the prompt.

See the [CLI reference](README.md) for JSON config and legacy flags, and the [Flash API documentation](https://agnes-ai.com/zh-Hans/docs/agnes-video-25-flash) for the request and response schema.
