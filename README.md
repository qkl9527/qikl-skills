🌐 **中文** · [English](README_EN.md)

# qikl Skills Library

qikl 分享的 AI Agent 生产力 SKILLS，适用于 Claude Code、Codex、OpenCode、WorkBuddy 等 Agent。

![qikl Skills 仓库封面。灯塔线雕、终端海报、琥珀色点阵字和橙色纸船沿斜线拼合。](assets/readme-cover.webp)

## Skills 目录

| Skill                                                                         | 能做什么                                                      |
| ----------------------------------------------------------------------------- | ------------------------------------------------------------- |
| [`qikl-dankoe-illustration`](#qikl-dankoe-illustration--极密线雕提示词生成器) | 把主题和构图写成中英文 Midjourney 线雕提示词。                |
| [`qikl-terminal-ansi-poster`](#qikl-terminal-ansi-poster--终端风海报)         | 把流程、命令和清单排成竖版海报，导出 PNG、HTML 和 ANSI 文本。 |
| [`qikl-ansi-asset-forge`](#qikl-ansi-asset-forge--点阵素材)                   | 生成点阵大字、Braille / ASCII 字符画和终端配色。              |
| [`qikl-agnes-video`](#qikl-agnes-video--agnes-video-25-flash)                 | 用文字、首尾帧或参考素材生成短视频。本次实测遇到队列满。      |
| [`qikl-agnes-image`](#qikl-agnes-image--agnes-image-25-flash)                 | 用文字或参考图生成插画、概念图和产品图。                      |

[安装](#如何安装) · [查看效果](#实测效果)

## 如何安装

### 通过 Agent 安装

直接对 Agent 说。

```text
# 安装全部skills
请从 https://github.com/qkl9527/qikl-skills 安装所有Skill。

# 安装特定 skills
请从 https://github.com/qkl9527/qikl-skills 安装 qikl-dankoe-illustration Skill。
```

### 手动安装

按需选择一个 Skill，在终端执行对应命令。

```bash
npx skills add qkl9527/qikl-skills --skill qikl-dankoe-illustration
npx skills add qkl9527/qikl-skills --skill qikl-terminal-ansi-poster
npx skills add qkl9527/qikl-skills --skill qikl-ansi-asset-forge
npx skills add qkl9527/qikl-skills --skill qikl-agnes-video
npx skills add qkl9527/qikl-skills --skill qikl-agnes-image
```

也可以通过 HTTPS 克隆仓库，再将所需的 Skill 目录加入 Agent 的搜索路径。

```bash
git clone https://github.com/qkl9527/qikl-skills
```

渲染终端海报和把图片转成字符画需要 Python 3 与 Pillow。Agnes 图像和视频需要 Node.js 18+、`tsx` 和有效的 `AGNES_API_KEY`。[获取 Agnes API Key](https://apihub.agnes-ai.com) · [核对定价和账户资格](https://agnes-ai.com/zh-Hans/docs/pricing)

## 实测效果

### qikl-dankoe-illustration · 极密线雕提示词生成器

用双语提示词设计「黎明前的守塔人」。Agnes Image 2.5 Flash 根据英文提示词渲染了这张 3:2 参考图。[查看完整提示词](skills/qikl-dankoe-illustration/README.md)

![守塔人、灯塔与海浪的黑白排线](skills/qikl-dankoe-illustration/examples/lighthouse.webp)

### qikl-terminal-ansi-poster · 终端风海报

仓库自带的 pstack 七步流程被排成 853 × 1280 的海报，同时生成了 HTML 和 ANSI 文本。[示例 JSON](skills/qikl-terminal-ansi-poster/assets/example-spec.json) · [运行命令和布局检查](skills/qikl-terminal-ansi-poster/README.md)

![pstack 七步工程流程终端海报](skills/qikl-terminal-ansi-poster/examples/pstack.png)

### qikl-ansi-asset-forge · 点阵素材

`SIGNAL` 的半块字占 4 行，全块字占 7 行，配色取自 `amber` 主题。纸船图也转成了 56 列 Braille 字符画。[复现命令](skills/qikl-ansi-asset-forge/README.md) · [复制纸船字符画](skills/qikl-ansi-asset-forge/examples/paper-boat.braille.txt)

![琥珀色 SIGNAL 的两种点阵输出](skills/qikl-ansi-asset-forge/examples/signal.png)

### qikl-agnes-video · Agnes Video 2.5 Flash

示例请求一段 5 秒、16:9、720P 的纸船短片。创建接口多次返回 HTTP 503（`video_queue_full`），服务没有分配 `video_id`，因此没有成片。[示例提示词与创建、轮询命令](skills/qikl-agnes-video/README_CN.md) · [查看实际报错](skills/qikl-agnes-video/examples/queue-full.png)

### qikl-agnes-image · Agnes Image 2.5 Flash

以晨光、橙色折纸船和黄铜指南针为提示词。请求尺寸为 1024 × 768，实际返回 1152 × 864。[完整提示词与复现命令](skills/qikl-agnes-image/README_CN.md)

![晨光下的橙色纸船和指南针](skills/qikl-agnes-image/examples/paper-boat.webp)

## 仓库结构

```
qikl-skills/
├── README.md                              # 中文（默认）
├── README_EN.md                           # English
├── .gitignore
├── assets/
│   └── readme-cover.webp                  # 仓库宣传封面
└── skills/
    ├── qikl-dankoe-illustration/
    │   ├── SKILL.md
    │   └── README.md                      # 双语提示词与渲染示例
    ├── qikl-terminal-ansi-poster/
    │   ├── SKILL.md
    │   ├── README.md                      # 海报预览与渲染命令
    │   ├── assets/
    │   │   └── example-spec.json
    │   └── scripts/
    │       └── render_poster.py
    ├── qikl-ansi-asset-forge/
    │   ├── SKILL.md
    │   ├── README.md                      # 点阵标题、字符画与主题色
    │   └── scripts/
    │       └── forge.py
    ├── qikl-agnes-video/
    │   ├── SKILL.md
    │   ├── README.md · README_CN.md
    │   └── scripts/
    │       ├── generate_video.ts          # 创建视频任务
    │       ├── poll_video.ts              # 轮询任务状态
    │       └── upload_image.ts            # 上传本地图片
    └── qikl-agnes-image/
        ├── SKILL.md
        ├── README.md · README_CN.md
        └── scripts/
            └── image.tsx                  # 文生图 / 图生图 CLI
```

> `md/private/`、`output/` 等本地目录已在 `.gitignore` 中，不纳入版本库。

---

## 注意事项

- **API Key**：`qikl-agnes-`\* Skills 需要有效的 `AGNES_API_KEY`，请勿提交到仓库
- **私有文档**：本地 `md/private/` 存放系统提示词等私有内容，已 gitignore
- **第三方 Skill**：`qikl-agnes-image` / `qikl-agnes-video` 基于 [Agnes AI](https://apihub.agnes-ai.com) API，版权归原服务方

---

## 更新日志

| 日期       | 变更                                                                                 |
| ---------- | ------------------------------------------------------------------------------------ |
| 2026-06-10 | README 重构 版式 · 新增 README_EN.md · 补全 qikl-agnes-image / qikl-agnes-video 文档 |
| 2026-01-23 | 初始项目 · 添加 `qikl-dankoe-illustration`                                           |
| —          | 添加 `qikl-agnes-image` · `qikl-agnes-video` Skills                                  |

---

## 许可证

- **qikl-dankoe-illustration**：原创内容，可自由参考与使用
- **qikl-agnes-image / qikl-agnes-video**：遵循各自 upstream 与服务条款

---

## 作者 · qikl

|        |                                                               |
| ------ | ------------------------------------------------------------- |
| GitHub | [qkl9527/qikl-skills](https://github.com/qkl9527/qikl-skills) |

---

> 💡 这是一个持续更新的 Skills 集合。有新场景、新 Skill 想法？欢迎 Issue 或 PR。
