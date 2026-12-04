# Skill 分组与归类规则

仓库按用户使用 Skill 时要完成的任务分组。每个 Skill 选一个主分组，仓库目录采用 `skills/<group>/<skill-name>/`。跨场景用途可以在目录或介绍中补充标签，例如「文章配图」「终端海报」「短视频」。

## 一级分组

| 分组 | 定位 | 典型任务 |
| --- | --- | --- |
| `dev` | 编程与软件工程 | 功能开发、调试、代码审查、测试、代码库导览 |
| `creation` | 内容创作与新媒体 | 选题、文章写作、短视频脚本、社媒文案、内容改编 |
| `visual` | 视觉设计与创意素材 | 插画、海报、图像生成、视频生成、视觉设计提示词 |
| `data` | 数据查询与分析 | 指标取数、趋势分析、异常诊断、分析报告 |
| `research` | 信息检索与研究 | 资料查证、竞品调研、论文梳理、带来源的综述 |
| `growth` | 产品运营与增长 | ASO、投放分析、转化优化、用户反馈归纳 |
| `productivity` | 办公与工作流 | 会议纪要、任务整理、文档转换、跨工具自动化 |
| `other` | 通用工具和暂未归类的任务 | 格式转换、文件批处理、独立小工具 |

README 的 Skills 目录按已收录的分组展示。首次添加某类 Skill 时，再创建对应目录。

## 如何判断主分组

- 写文章正文、视频脚本或社媒文案归 `creation`。设计文章封面、制作海报或生成视频素材归 `visual`。
- 分析收入变化和定位数据异常归 `data`。围绕数据制定转化优化、投放或商店增长方案归 `growth`。
- 整理外部资料和研究结论归 `research`。整理团队内部会议、任务和工作流归 `productivity`。
- 通用工具暂时找不到合适的主分组时，放入 `other`。

## 当前 Skill

| Skill | 分组依据 |
| --- | --- |
| [`qikl-dankoe-illustration`](../skills/visual/qikl-dankoe-illustration/SKILL.md) | `visual` · 用提示词设计 DanKoe 风格文章配图。 |
| [`qikl-terminal-ansi-poster`](../skills/visual/qikl-terminal-ansi-poster/SKILL.md) | `visual` · 把流程与清单渲染成终端海报。 |
| [`qikl-ansi-asset-forge`](../skills/visual/qikl-ansi-asset-forge/SKILL.md) | `visual` · 生成点阵文字、字符画和终端主题色。 |
| [`qikl-agnes-video`](../skills/visual/qikl-agnes-video/SKILL.md) | `visual` · 根据文字、关键帧或参考素材生成短片。 |
| [`qikl-agnes-image`](../skills/visual/qikl-agnes-image/SKILL.md) | `visual` · 根据文字或参考图生成插画与产品图。 |

## 目录与安装

仓库级的规划、分组和维护文档放在 `docs/`。单个 Skill 的 `SKILL.md`、脚本、用法及实测素材放在该 Skill 目录内，方便一起安装。

分组目录用于存放仓库源码。安装时用 `SKILL.md` 中的名称选择 Skill，例如 `--skill qikl-terminal-ansi-poster`。执行脚本时使用 Agent 实际安装的 Skill 目录。
