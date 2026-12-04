🌐 **中文** · [English](README_EN.md)

# qikl Skills Library

qikl 分享的 AI Agent 生产力 SKILLS，适用于 Claude Code、Codex、OpenCode、WorkBuddy 等 Agent。

![qikl Skills 仓库封面。灯塔线雕、终端海报、琥珀色点阵字和橙色纸船沿斜线拼合。](assets/readme-cover.webp)

## Skills 目录

[Skill 分组与归类规则](docs/skill-groups.md)

### Visual · 视觉设计与创意素材

| Skills | 介绍 / 能做什么 | 产物 / 适合场景 |
| --- | --- | --- |
| [`qikl-dankoe-illustration`](#qikl-dankoe-illustration--极密线雕提示词生成器) | 为文章设计 DanKoe 风格的黑白细线雕刻配图。 | 可粘贴到 Midjourney 的英文出图指令，附中文对照 · 文章插图、封面 |
| [`qikl-terminal-ansi-poster`](#qikl-terminal-ansi-poster--终端风海报) | 把流程、命令或清单排成带终端窗口和树状层级的竖版海报。 | PNG、HTML、ANSI 文本 · 操作指南、发布流程、技术分享 |
| [`qikl-ansi-asset-forge`](#qikl-ansi-asset-forge--点阵素材) | 制作点阵标题和终端配色，或把照片、图标转成字符画。 | 点阵字、Braille / ASCII 字符画、主题色 · 终端封面、海报素材 |
| [`qikl-agnes-video`](#qikl-agnes-video--agnes-video-25-flash) | 用文字生成短片，也可用首尾帧引导画面，或加入图片与音频参考。 | 720P MP4 · 产品图动效、短片分镜预演 |
| [`qikl-agnes-image`](#qikl-agnes-image--agnes-image-25-flash) | 根据文字出图，或用参考图改风格、换场景、生成变体。 | 图像文件或 URL · 概念图、社媒配图、产品图 |

[安装](#如何安装) · [用法与实测](#skill-和实测效果)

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

## SKILL 和实测效果

### qikl-dankoe-illustration · 极密线雕提示词生成器

**用法**

```text
用 qikl-dankoe-illustration 为我的文章设计一张 DanKoe 风格封面。

- 主题是「黎明前的守塔人」。
- 画面包含灯塔、守塔人和卷起的海浪，用密集的黑白线条表现。
- 横向 3:2，画面不加文字。
- 给我可粘贴到 Midjourney 的英文提示词，并附中文对照。
```

用双语提示词设计「黎明前的守塔人」。Agnes Image 2.5 Flash 根据英文提示词渲染了这张 3:2 参考图。[查看完整提示词](skills/visual/qikl-dankoe-illustration/README.md)

![守塔人、灯塔与海浪的黑白排线](skills/visual/qikl-dankoe-illustration/examples/lighthouse.webp)

### qikl-terminal-ansi-poster · 终端风海报

**用法**

```text
用 qikl-terminal-ansi-poster 把下面的发布清单排成终端风竖版海报。
标题用 RELEASE CHECKLIST，使用 classic 配色。

1. Build — 构建发布包
2. Test — 运行测试
3. Deploy — 执行发布
4. Verify — 核验上线结果

正文请使用支持中文的等宽字体。
输出 PNG、HTML 和 ANSI 文本，并检查正文是否被裁切。
```

仓库自带的 pstack 七步流程被排成 853 × 1280 的海报，同时生成了 HTML 和 ANSI 文本。[示例 JSON](skills/visual/qikl-terminal-ansi-poster/assets/example-spec.json) · [运行命令和布局检查](skills/visual/qikl-terminal-ansi-poster/README.md)

![pstack 七步工程流程终端海报](skills/visual/qikl-terminal-ansi-poster/examples/pstack.png)

### qikl-ansi-asset-forge · 点阵素材

**用法**

```text
用 qikl-ansi-asset-forge 制作终端风海报素材。

- 文字用 SIGNAL，分别生成半块和全块两种点阵标题。
- 配色用 amber，导出 CSS 变量。
- 把两个标题和主题色分别给我，方便复制。
```

`SIGNAL` 的半块字占 4 行，全块字占 7 行，配色取自 `amber` 主题。纸船图也转成了 56 列 Braille 字符画。[复现命令](skills/visual/qikl-ansi-asset-forge/README.md) · [复制纸船字符画](skills/visual/qikl-ansi-asset-forge/examples/paper-boat.braille.txt)

![琥珀色 SIGNAL 的两种点阵输出](skills/visual/qikl-ansi-asset-forge/examples/signal.png)

### qikl-agnes-video · Agnes Video 2.5 Flash

**用法**

```text
用 qikl-agnes-video 生成一段纸船漂流的短片。

- 场景是黎明时的潮池，橙色纸船从灯塔旁漂过。
- 镜头贴近水面跟拍，保持一个连续镜头。
- 时长 5 秒，画幅 16:9，分辨率 720P。
- 生成完成后给我 MP4 链接。
```

示例请求一段 5 秒、16:9、720P 的纸船短片。创建接口多次返回 HTTP 503（`video_queue_full`），服务没有分配 `video_id`，因此没有成片。[示例提示词与创建、轮询命令](skills/visual/qikl-agnes-video/README_CN.md) · [查看实际报错](skills/visual/qikl-agnes-video/examples/queue-full.png)

### qikl-agnes-image · Agnes Image 2.5 Flash

**用法**

```text
用 qikl-agnes-image 生成一张纸船静物图。

- 在海图上放一只橙色折纸船和一个黄铜指南针。
- 从正上方俯拍，用低角度晨光拉出长影。
- 请求尺寸 1024 × 768。
- 保存为 paper-boat.png。
```

以晨光、橙色折纸船和黄铜指南针为提示词。请求尺寸为 1024 × 768，实际返回 1152 × 864。[完整提示词与复现命令](skills/visual/qikl-agnes-image/README_CN.md)

![晨光下的橙色纸船和指南针](skills/visual/qikl-agnes-image/examples/paper-boat.webp)

## 仓库结构

```
qikl-skills/
├── README.md                              # 中文（默认）
├── README_EN.md                           # English
├── .gitignore
├── assets/
│   └── readme-cover.webp                  # 仓库宣传封面
├── docs/
│   └── skill-groups.md                    # Skill 分组与归类规则
└── skills/
    └── visual/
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
