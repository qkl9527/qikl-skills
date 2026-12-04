# qikl-agnes-video · Agnes Video 2.5 Flash

通过 Agnes AI 的异步 API 生成 720P 视频，支持文生视频、首尾帧和多图参考。

## 实测 · 水面上的纸船

在当前 Skill 目录运行本页命令。

请求为 720P、16:9、5 秒。创建接口多次返回 HTTP 503（`video_queue_full`），未分配 `video_id`。下图记录 CLI 返回的信息。队列恢复后可用同一命令重试，拿到 ID 后再轮询。

![视频创建接口返回 503 video_queue_full 的 CLI 输出](examples/queue-full.png)

```bash
tsx scripts/generate_video.ts \
  "At dawn a single orange paper boat drifts across a still blue tidal pool near a lighthouse. A gentle ripple rocks the boat as the camera follows at water level, one continuous shot, no lettering." \
  --seconds 5 --aspect-ratio 16:9
tsx scripts/poll_video.ts "<video_id>"
```

## 配置

安装 Node.js 18+ 和 `tsx`（也可用 `npx tsx`）。从 [Agnes API Hub](https://apihub.agnes-ai.com) 获取 API Key，并设置环境变量。

```bash
export AGNES_API_KEY="sk-xxxxxxxxxxxxxxxxxxxxxxxx"
```

脚本固定使用 `agnes-video-2.5-flash` 和 `720P`。默认用户（`default`）在限免期间享受 $0 体验价。Agent Plan 按套餐规则扣除 Credits。调用前请核对账户资格和[官方定价](https://agnes-ai.com/zh-Hans/docs/pricing)。

## 创建和轮询

```bash
tsx scripts/generate_video.ts "一只猫走过雨后的街道，镜头缓慢跟拍" --seconds 5
tsx scripts/poll_video.ts "<video_id>"
```

创建脚本输出包含 `video_id` 和 `task_id` 的 JSON。轮询使用 `video_id`，完成后输出包含 `video_url` 的 JSON。默认每 3 秒轮询一次，最多尝试 600 次，可通过 `--interval` 和 `--max-retries` 调整。旧任务可通过 `--task-id` 查询。

## 图片输入

首帧或尾帧可以单独使用，也可以一起指定。

```bash
tsx scripts/generate_video.ts "从人物特写平滑过渡到街景" \
  --first-frame "https://example.com/first.png" --last-frame "https://example.com/last.png"
```

多图参考和音频参考分别使用逗号分隔的 `--images` 和 `--audios`。在提示词中通过 `<Picture 1>`、`<Audio 1>` 等标出素材的作用。

```bash
tsx scripts/generate_video.ts "让 <Picture 1> 的人物走进 <Picture 2> 的场景" \
  --mode reference --images "https://example.com/a.png,https://example.com/b.png"
```

上传本地图片时，可用 `tsx scripts/upload_image.ts "/path/to/first.png" "/path/to/last.png"`。将返回的 URL 传给生成脚本，并保持 URL 在任务完成前可公开访问。

## CLI 与 JSON 配置

| CLI | JSON 字段 | 规则 |
|---|---|---|
| `--mode` | `mode` | `text`、`keyframe` 或 `reference`，可根据输入推断 |
| `--seconds` | `seconds` | 4 到 12 的整数，默认 5 |
| `--aspect-ratio` | `aspect_ratio` | `21:9`、`16:9`、`4:3`、`1:1`、`3:4`、`9:16`，默认 `16:9` |
| `--first-frame`、`--last-frame` | `first_frame`、`last_frame` | 首帧、尾帧 URL |
| `--images`、`--audios` | `images`、`audios` | 参考模式最多 5 张图片、3 段音频。JSON 也可用数组。 |
| `--seed` | `seed` | 可选整数 |

```json
{
  "prompt": "镜头慢慢拉远，猫抬头看向镜头",
  "first_frame": "https://example.com/first.png",
  "seconds": 5,
  "aspect_ratio": "16:9"
}
```

用 `tsx scripts/generate_video.ts --config config.json` 运行。旧 `--image` 可用作首帧，旧 `--mode keyframes` 接受最多两张图。旧 `--width` 和 `--height` 映射到最接近的受支持画幅。旧 `--num-frames` 与 `--frame-rate` 折算为整秒，仍须在 4 至 12 秒内。超过两张图请使用 `reference` 模式。Flash 支持图像和音频作为参考素材。

[Flash API 参数和响应结构](https://agnes-ai.com/zh-Hans/docs/agnes-video-25-flash)
