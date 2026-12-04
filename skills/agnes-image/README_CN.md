# Agnes Image 2.5 Flash

通过 Agnes Image 2.5 Flash API 使用命令行脚本生成图像。

## 实测 · 海图上的纸船

![海图上的橙色折纸船与黄铜指南针，低角度晨光投下长影](examples/paper-boat.webp)

配置好环境后，在当前 skill 目录运行。本次请求 1024 × 768，服务返回的 PNG 为 1152 × 864。上图转存为同尺寸 WebP。

```bash
tsx scripts/image.tsx --size 1024x768 --output paper-boat.png \
  --prompt "An orange origami boat resting on a nautical chart beside a brass compass. Low angled morning light casts long paper shadows across the map, tactile editorial still life photographed from directly overhead, muted teal and ivory palette."
```

## 功能

- **文生图**: 根据文本提示词生成图像
- **图生图**: 使用 URL 或本地文件引用转换现有图像
- **自动提示词扩展**: 简短提示词会自动扩展为更详细的描述
- **本地图片上传**: 将本地文件上传至 API，支持 Data URI Base64 降级方案
- **灵活输出**: 直接保存至文件（`--output`）或输出 URL/Base64 到标准输出

## 环境配置

### 1. 获取 API Key

在 https://apihub.agnes-ai.com 注册并获取 API Key。

### 2. 安装依赖

```bash
# 运行脚本需要 tsx
npm install -g tsx
```

### 3. 设置 API Key

```bash
export AGNES_API_KEY="sk-xxxxxxxxxxxxxxxxxxxxxxxx"
```

## 使用方法

在当前 skill 目录运行以下命令。

### 基础用法（文生图）

```bash
tsx scripts/image.tsx --prompt "一只坐在窗台上的猫" --output cat.png
```

### 图生图（使用 URL）

```bash
tsx scripts/image.tsx --prompt "转换成赛博朋克风格" --image "https://example.com/photo.jpg" --output result.png
```

### 图生图（使用本地文件）

```bash
tsx scripts/image.tsx --prompt "重新设计" --local-image "/path/to/img.png" --output result.png
```

### 多张本地图片

```bash
tsx scripts/image.tsx --prompt "重新设计" --local-image "/path/img1.png" --local-image "/path/img2.png"
```

## CLI 参数

| 参数 | 必填 | 说明 |
|------|------|------|
| `--prompt` | 是 | 图像生成提示词 |
| `--model` | 否 | 默认 `agnes-image-2.5-flash`，也支持 `agnes-image-2.1-flash` 和 `agnes-image-2.0-flash` |
| `--size` | 否 | 分辨率，如 `1024x1024`。默认：`1024x1024` |
| `--output` | 否 | 将结果保存到文件路径 |
| `--image` | 否 | 图生图使用的图片 URL |
| `--local-image` | 否 | 图生图使用的本地文件路径（可重复指定） |
| `--timeout` | 否 | API 超时时间（秒）。默认：`120` |

## 输出

成功后，脚本会将图像 URL 或 Base64 数据输出到标准输出。如果提供了 `--output`，图像也会保存到指定文件路径。

## 价格

限免期间，`default` 账户调用上表三个 Flash 模型时，所有输出档位和输入参考图均为 $0。Agent Plan 按套餐规则扣除 Credits。运行脚本前请核对账户资格和[官方定价](https://agnes-ai.com/zh-Hans/docs/pricing)。
