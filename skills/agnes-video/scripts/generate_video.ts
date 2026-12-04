#!/usr/bin/env tsx
import { readFileSync } from "node:fs";

const API_BASE = "https://apihub.agnes-ai.com/v1/videos";
const FLASH_MODEL = "agnes-video-2.5-flash";
const ASPECT_RATIOS = ["21:9", "16:9", "4:3", "1:1", "3:4", "9:16"];

type VideoMedia =
  | { mode: "text" }
  | { mode: "keyframe"; first_frame?: string; last_frame?: string }
  | { mode: "reference"; images?: string[]; audios?: string[] };

function mediaList(value: unknown, name: string): string[] {
  if (value === undefined) return [];
  const values = typeof value === "string" ? value.split(",") : value;
  if (!Array.isArray(values) || values.some((item) => typeof item !== "string" || !item.trim())) {
    throw new Error(`${name} must contain non-empty URL strings`);
  }
  return values.map((item) => item.trim());
}

function makeRequest(argv: string[]) {
  const args: Record<string, string> = {};
  const positional: string[] = [];

  for (let index = 0; index < argv.length; index++) {
    const arg = argv[index];
    if (!arg.startsWith("-")) {
      positional.push(arg);
      continue;
    }

    const [name, inlineValue] = arg.replace(/^--?/, "").split(/=(.*)/s, 2);
    const value = inlineValue ?? argv[index + 1];
    if (value === undefined || (inlineValue === undefined && /^--?[a-z]/i.test(value))) {
      throw new Error(`${arg} requires a value`);
    }
    args[name] = value;
    if (inlineValue === undefined) index++;
  }

  const configFile = args.config ?? args.c;
  const config: Record<string, unknown> = configFile
    ? JSON.parse(readFileSync(configFile, "utf8"))
    : {};

  // 分别检查 CLI 和配置，避免字段优先级掩盖付费模型或不支持的分辨率。
  for (const model of [args.model, config.model]) {
    if (model !== undefined && model !== FLASH_MODEL) {
      throw new Error(`Only ${FLASH_MODEL} is supported`);
    }
  }
  for (const size of [args.size, config.size]) {
    if (size !== undefined && size !== "720P") {
      throw new Error("Agnes Video 2.5 Flash supports only 720P");
    }
  }
  if (args.videos !== undefined || config.videos !== undefined) {
    throw new Error("Agnes Video 2.5 Flash does not support reference videos");
  }

  const prompt = config.prompt ?? positional[0] ?? args.prompt;
  if (typeof prompt !== "string" || !prompt.trim()) {
    throw new Error("Usage: generate_video.ts <prompt> [options] or generate_video.ts --config <file.json>");
  }

  // 旧帧数和帧率只用于折算整秒。新版 API 仅接受 4–12 秒，不接收帧率。
  const legacyFrames = config.num_frames ?? args["num-frames"] ?? args.frames ?? args.n;
  const legacyFrameRate = config.frame_rate ?? args["frame-rate"] ?? args.fps ?? args.r;
  let seconds = Number(config.seconds ?? args.seconds ?? 5);
  if (config.seconds === undefined && args.seconds === undefined &&
      (legacyFrames !== undefined || legacyFrameRate !== undefined)) {
    seconds = Math.round(Number(legacyFrames ?? 121) / Number(legacyFrameRate ?? 24));
  }
  if (!Number.isInteger(seconds) || seconds < 4 || seconds > 12) {
    throw new Error("seconds must be an integer from 4 to 12");
  }

  // 旧版像素尺寸只用于选取最接近的支持画幅，输出档位始终为 720P。
  const width = config.width ?? args.width ?? args.w;
  const height = config.height ?? args.height ?? args.h;
  let aspectRatio = config.aspect_ratio ?? args["aspect-ratio"] ?? "16:9";
  if (config.aspect_ratio === undefined && args["aspect-ratio"] === undefined &&
      (width !== undefined || height !== undefined)) {
    const pixelWidth = Number(width ?? 1152);
    const pixelHeight = Number(height ?? 768);
    if (!Number.isFinite(pixelWidth) || !Number.isFinite(pixelHeight) ||
        pixelWidth <= 0 || pixelHeight <= 0) {
      throw new Error("width and height must be positive numbers");
    }
    const ratio = pixelWidth / pixelHeight;
    let closestDistance = Infinity;
    for (const supported of ASPECT_RATIOS) {
      const [aspectWidth, aspectHeight] = supported.split(":").map(Number);
      const distance = Math.abs(Math.log(ratio / (aspectWidth / aspectHeight)));
      if (distance < closestDistance) {
        aspectRatio = supported;
        closestDistance = distance;
      }
    }
  }
  if (typeof aspectRatio !== "string" || !ASPECT_RATIOS.includes(aspectRatio)) {
    throw new Error(`aspect_ratio must be one of ${ASPECT_RATIOS.join(", ")}`);
  }

  const firstFrame = mediaList(config.first_frame ?? args["first-frame"], "first_frame");
  const lastFrame = mediaList(config.last_frame ?? args["last-frame"], "last_frame");
  if (firstFrame.length > 1 || lastFrame.length > 1) {
    throw new Error("Provide at most one URL for each of first_frame and last_frame");
  }

  const singleImage = mediaList(config.image ?? args.image ?? args.i ?? args["image-url"], "image");
  const images = mediaList(config.images ?? args.images ?? args["image-urls"], "images");
  // 旧 --local-images 接收 upload_image.ts 输出里的 URL，文件上传仍由原脚本负责。
  const localImages = mediaList(config.localImages ?? config.local_images ?? args["local-images"], "local_images");
  const audios = mediaList(config.audios ?? args.audios, "audios");
  const allImages = [...singleImage, ...images, ...localImages];
  let mode = config.mode ?? args.mode;
  if (mode === "keyframes") mode = "keyframe";
  if (mode === undefined) {
    const hasFrames = firstFrame.length || lastFrame.length;
    const usesLegacyFrames = (singleImage.length === 1 && allImages.length === 1) ||
      (localImages.length && allImages.length <= 2);
    if (hasFrames || (!audios.length && usesLegacyFrames)) {
      mode = "keyframe";
    } else {
      mode = allImages.length || audios.length ? "reference" : "text";
    }
  }

  let media: VideoMedia;
  switch (mode) {
    case "text":
      if (firstFrame.length || lastFrame.length || allImages.length || audios.length) {
        throw new Error("text mode accepts no reference media");
      }
      media = { mode };
      break;
    case "keyframe": {
      // 兼容旧的 keyframes URL 列表。Flash 只支持首尾帧，多图应走 reference。
      if (audios.length || allImages.length > 2 ||
          (allImages.length && (firstFrame.length || lastFrame.length))) {
        throw new Error("keyframe mode accepts one or two frame URLs. Use reference mode for multiple images.");
      }
      const first = firstFrame[0] ?? allImages[0];
      const last = lastFrame[0] ?? allImages[1];
      if (!first && !last) throw new Error("keyframe mode requires a first or last frame URL");
      media = { mode, first_frame: first, last_frame: last };
      break;
    }
    case "reference":
      if (firstFrame.length || lastFrame.length || (!allImages.length && !audios.length)) {
        throw new Error("reference mode requires image or audio URLs");
      }
      if (allImages.length > 5 || audios.length > 3) {
        throw new Error("reference mode supports up to 5 images and 3 audio clips");
      }
      media = {
        mode,
        images: allImages.length ? allImages : undefined,
        audios: audios.length ? audios : undefined,
      };
      break;
    default:
      throw new Error("mode must be text, keyframe, or reference");
  }

  const negativePrompt = config.negative_prompt ?? args["negative-prompt"] ?? args.np;
  const rawSeed = config.seed ?? args.seed;
  const seed = rawSeed === undefined ? undefined : Number(rawSeed);
  if (seed !== undefined && !Number.isInteger(seed)) throw new Error("seed must be an integer");

  return {
    model: FLASH_MODEL,
    prompt: negativePrompt ? `${prompt}\nAvoid: ${negativePrompt}` : prompt,
    size: "720P",
    seconds: String(seconds),
    aspect_ratio: aspectRatio,
    ...media,
    seed,
  };
}

async function main() {
  const apiKey = process.env.AGNES_API_KEY;
  if (!apiKey) throw new Error("AGNES_API_KEY environment variable is not set");

  const body = makeRequest(process.argv.slice(2));
  console.error("Creating video task...");
  const res = await fetch(API_BASE, {
    method: "POST",
    headers: { Authorization: `Bearer ${apiKey}`, "Content-Type": "application/json" },
    body: JSON.stringify(body),
  });

  const text = await res.text();
  if (!res.ok) {
    let message = text;
    try {
      const error = JSON.parse(text);
      message = error?.error?.message ?? error?.detail ?? text;
    } catch {
      // 网关也可能返回纯文本错误，保留 HTTP 状态和原始消息。
    }
    throw new Error(`API error ${res.status}: ${message}`);
  }

  // task_id 标识后台任务，Flash 的查询接口需要单独的 video_id。
  const data = JSON.parse(text);
  if (typeof data?.video_id !== "string" || !data.video_id) {
    throw new Error("No video_id in response: " + text);
  }
  console.log(JSON.stringify({ task_id: data.task_id ?? data.id, video_id: data.video_id }));
}

main().catch((err) => {
  console.error("Error:", err.message);
  process.exit(1);
});
