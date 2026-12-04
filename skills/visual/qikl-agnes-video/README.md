# qikl-agnes-video · Agnes Video 2.5 Flash

Generate 720P clips with the asynchronous Agnes AI API. Use a text prompt, control first or last frames, or provide visual references.

## Sample run · Drifting paper boat

Run the commands in this README from the skill directory.

The 5-second, 16:9, 720P request repeatedly returned HTTP 503 (`video_queue_full`) before a video ID was assigned. The image shows the CLI response. When capacity returns, run the command below, then poll the returned ID.

![CLI response reporting HTTP 503 video_queue_full](examples/queue-full.png)

```bash
tsx scripts/generate_video.ts \
  "At dawn a single orange paper boat drifts across a still blue tidal pool near a lighthouse. A gentle ripple rocks the boat as the camera follows at water level, one continuous shot, no lettering." \
  --seconds 5 --aspect-ratio 16:9
tsx scripts/poll_video.ts "<video_id>"
```

## Setup

Use Node.js 18+ and `tsx` (or `npx tsx`). Get a key from the [Agnes API Hub](https://apihub.agnes-ai.com) and set it in the environment.

```bash
export AGNES_API_KEY="sk-xxxxxxxxxxxxxxxxxxxxxxxx"
```

The script uses `agnes-video-2.5-flash` at `720P`. Eligible `default` accounts get the $0 rate during the promotion. Agent Plan calls consume Credits. Check account eligibility and [official pricing](https://agnes-ai.com/zh-Hans/docs/pricing) before generating.

## Create and poll

```bash
tsx scripts/generate_video.ts "A cat walks through a rainy alley, slow tracking shot" --seconds 5
tsx scripts/poll_video.ts "<video_id>"
```

Creation prints JSON with `video_id` and `task_id`. Poll with `video_id` to get the completed `video_url`. Polling defaults to a 3-second interval and 600 attempts. Use `--interval` and `--max-retries` to adjust. Query an existing legacy task with `--task-id`.

## Image input

Provide either frame or both frames.

```bash
tsx scripts/generate_video.ts "Gradually transition from a close-up to a wide street shot" \
  --first-frame "https://example.com/first.png" --last-frame "https://example.com/last.png"
```

For reference generation, pass comma-separated URLs through `--images` or `--audios`. Refer to each asset in the prompt with `<Picture 1>`, `<Audio 1>`, and so on.

```bash
tsx scripts/generate_video.ts "Animate <Picture 1> as the character enters the scene in <Picture 2>" \
  --mode reference --images "https://example.com/a.png,https://example.com/b.png"
```

Upload local images with `tsx scripts/upload_image.ts "/path/to/first.png" "/path/to/last.png"`. Pass the resulting URLs to the generation script. Keep them publicly accessible until the task completes.

## CLI and JSON config

| CLI | JSON field | Supported values |
|---|---|---|
| `--mode` | `mode` | `text`, `keyframe`, or `reference`. Can be inferred from inputs. |
| `--seconds` | `seconds` | Integer from 4 to 12. Default 5. |
| `--aspect-ratio` | `aspect_ratio` | `21:9`, `16:9`, `4:3`, `1:1`, `3:4`, `9:16`. Default `16:9`. |
| `--first-frame`, `--last-frame` | `first_frame`, `last_frame` | First or last frame URL. |
| `--images`, `--audios` | `images`, `audios` | Up to five images and three audio clips in reference mode. JSON also accepts arrays. |
| `--seed` | `seed` | Optional integer. |

```json
{
  "prompt": "The camera pulls back as the cat looks up",
  "first_frame": "https://example.com/first.png",
  "seconds": 5,
  "aspect_ratio": "16:9"
}
```

Run with `tsx scripts/generate_video.ts --config config.json`. The legacy `--image` flag can supply the first frame, and legacy `--mode keyframes` accepts up to two images. Legacy `--width` and `--height` map to the closest supported aspect ratio. Legacy `--num-frames` and `--frame-rate` convert to whole seconds within the 4–12 second range. Use `reference` for more than two images. Flash supports image and audio references.

[Flash API request and response schema](https://agnes-ai.com/zh-Hans/docs/agnes-video-25-flash)
