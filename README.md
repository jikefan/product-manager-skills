# Product Manager Skills

[![Validate plugin package](https://github.com/jikefan/product-manager-skills/actions/workflows/validate.yml/badge.svg)](https://github.com/jikefan/product-manager-skills/actions/workflows/validate.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)

从想要的效果，到规则清楚、可供技术设计的 PRD，再到提交 PR 前的高门槛门禁与视觉端到端验收。

Three portable agent skills for product discovery, PRD review, and pre-PR review with real-browser visual E2E gating, grounded in available project context.

[English](README.en.md)

## 三个 skill，分工清楚

| Skill | 什么时候用 | 交付什么 |
| --- | --- | --- |
| [prd-discovery](skills/prd-discovery/SKILL.md) | 有想法、口述或粗稿，需要和 AI 讨论真正要的效果 | 相关现有规则、可选产品方案、规则变化、对象和操作路径，最终形成 PRD |
| [prd-review](skills/prd-review/SKILL.md) | 已有 PRD 或原型，需要开发前检查 | 产品能读懂的问题、原因、具体反例、建议补写和确认清单；实现证据单列 |
| [pr-review](skills/pr-review/SKILL.md) | 实现完成准备 `push` / 提 PR 前，快速拦住合入风险 | 基线校验、受影响门禁定向检查、本地素材上云（COS/OSS/S3+CDN）核查、双视口真实浏览器实测、架构完整性独立审查（支持保留产品优化点按技术标准重写 `NEEDS_REBUILD`）与四档定级条件式 PR 回执 |

推荐流程：**需求澄清与共创 → 独立 PRD review → 技术设计方案与实现 → pr-review 门禁与视觉验收 → 提交 PR。**

产品负责目标、优先级和业务取舍；AI 帮助查清现状、比较方案并记录决定。表、接口、框架等工程选择留给技术团队。评审通过表示需求可以进入技术设计，不表示已经完成开发或上线验证。

## 安装

这是可以通过 GitHub marketplace 安装的 skills 插件，不代表已上架任何官方公共目录。无需 API key、MCP 服务或额外运行进程；运行效果取决于你的 AI 工具及能提供的项目资料。

### Codex

不熟悉终端时，可以把下面这段发给 Codex：

> 请将 GitHub 仓库 https://github.com/jikefan/product-manager-skills 添加为插件来源，安装其中的 product-manager 插件；若当前版本没有插件命令，请将 skills/prd-discovery、skills/prd-review 和 skills/pr-review 安装到我的个人 skills 目录。安装完成后告诉我识别到的 skill。

支持插件命令的 Codex CLI：

```bash
codex plugin marketplace add jikefan/product-manager-skills
codex plugin add product-manager@jikefan-pm-skills
```

安装后新建对话，直接说：

```text
使用 prd-discovery 帮我澄清这个需求，先核实相关业务规则，再比较产品方案。
```

或：

```text
使用 prd-review 审查这份 PRD，用产品能懂的话说明问题、原因和需要补全的决定。
```

或：

```text
使用 pr-review 审查当前分支改动，只跑相关高门槛检查与素材上云核查，完成真实浏览器双视口视觉端到端验收与隔离架构审查，必要时提取产品优化点并按技术标准重写，输出 PR 回执单。
```

### Antigravity

将仓库中的 `skills/prd-discovery/`、`skills/prd-review/` 和 `skills/pr-review/` 复制到你的项目或个人 Antigravity skills 目录（如项目内的 `.agents/skills/`），保留各自目录内的所有文件即可。

`pr-review` 原生支持 Antigravity 的只读隔离 subagent 与浏览器工具；如果本地还安装了 `pstack` / `agystack`（按实际可用的 `interrogate`、`blast-radius`、`deslop` 单项联动）或 `pixel-ui-qa`（以及仓库自带的 `*-pixel-ui-qa`），会在审查时自动调用，没有安装时也完全可独立运行。

### Claude Code

在 Claude Code 对话中运行：

```text
/plugin marketplace add jikefan/product-manager-skills
/plugin install product-manager@jikefan-pm-skills
```

安装后可使用 `/product-manager:prd-discovery`、`/product-manager:prd-review` 和 `/product-manager:pr-review`，也可直接用自然语言点名对应 skill。

### 其他支持 SKILL.md 的工具

仓库中的 `skills/prd-discovery/`、`skills/prd-review/` 和 `skills/pr-review/` 均为自包含目录。按你的工具约定复制所需目录即可，保留各自目录内的配套文件。不要求安装整个插件，也不要求三个 skill 一起使用。

## 开始方式

### 只有一个想法

```text
使用 prd-discovery。
我想让参加过某次活动的人更容易找到后续活动。
请先和我讨论目标效果，结合能读取的现有业务规则给出产品做法，
不要先替我决定“参加过”到底是什么，也不要直接写一份定稿 PRD。
```

AI 应先复述理解、核实相关背景，在有实际取舍时比较两三个方案。每轮只问少量关键问题；你已决定的内容不会反复让你重选。

### 已有 PRD

```text
使用 prd-review。
这是 PRD 和原型，另有项目资料可以读取。
请检查表达是否清楚、隐含假设是否成立、与现有规则和实现是否冲突。
先用产品能懂的话解释，代码依据放到后面，不要直接改原稿或写业务代码。
```

### 准备提交 PR

```text
使用 pr-review。
当前分支准备合入目标分支，请先核对基线与影响范围，只跑直接相关的静态、定向测试、素材上云（COS/CDN）与构建预算检查。
若涉及 UI 改动，请用真实无头浏览器按目标端型在适配双视口实测视觉、遮挡和点击命中，
再通过隔离上下文独立审查架构与 diff；若发现实现走歪，请提取产品优化点并给出或执行按技术标准重写，最后按四档定级输出精简条件式 PR 回执。
```

若环境里按需安装了 `pstack` / `agystack`（可按需在独立审查前跑 `deslop` 清理废代码并在改后重测受影响门禁，`blast-radius` 与 `interrogate` 分别负责波及面与对抗审查）或 `pixel-ui-qa`，`pr-review` 会自动联动对应工具；未安装对应工具时则自动回退到原生隔离 subagent、调用方检索与浏览器实测流程。

## 项目背景从哪里来

这套 skill 不自带你公司的业务规则。请在已打开的项目中使用，或提供有权使用的产品文档、Wiki、PRD、现有规则及实现资料。

Skill 遵守当前项目适用约定，按需发现资料；没有固定的说明文件名、目录结构或业务分类要求。没有代码访问权也能讨论和起草，涉及实现的现状应标为待核实。

公司私有路径、客户信息、真实账号、内部需求和凭据不应写进公开 skill，也不要提交到公开 issue。仓库没有 hooks、遥测、MCP 连接、自动部署或自动发送消息逻辑。项目资料的处理方式仍取决于你使用的 AI 服务。

## 我们关心的质量

- 用用户效果解释方案，不拿几个技术实现让产品投票。
- 区分名称、分类、页面层级和真正的业务能力。
- 说清现有规则、保留或新增或改变的规则，以及已有对象如何处理。
- 区分已确认、建议、待产品决定、待工程核实。
- 不把“当前代码不支持”直接当成需求错误，也不猜未表达的真实意图。
- 不用文档页数或问题数量衡量评审质量。
- 提交 PR 前只跑高门槛定向检查与真实浏览器双视口验收，不拿 JSDOM 单测冒充 UI 实测，不把无关全量测试当作安全感。
- 定级统一使用 `READY` / `UNVERIFIED` / `BLOCKED` / `NEEDS_REBUILD`：缺少本地浏览器、离线基线、隔离审查或跨仓核验条件时标为 `UNVERIFIED`（不放行 `READY`）；存在未上云本地素材、基线/冲突问题、测试篡改或实测失败时标为 `BLOCKED` 并列出待处理清单；发现架构走歪时标为 `NEEDS_REBUILD`，完整提取产品优化点并按技术标准重写。

[人工回归场景](evals/scenarios.md)可用于检查输出行为。包校验与 CI 检查文件、清单和引用，不证明所有 AI 输出、业务流程或兼容性都已验证。

## 维护与贡献

```bash
python -m pip install -r requirements-dev.txt
python scripts/sync_manifests.py --check
python scripts/validate.py
python -m unittest discover -s tests -v
```

`plugin.json` 是版本及公共元数据的唯一来源。修改后运行 `python scripts/sync_manifests.py`，同步 Codex/Claude 的兼容清单与目录。不要直接改生成文件。

参见 [贡献指南](CONTRIBUTING.md)。

## 设计背景

这些 skill 从实际需求沟通与代码对照中独立整理。工作方法参考了 [Superpowers](https://github.com/obra/superpowers)、[PM Skills](https://github.com/phuryn/pm-skills) 等公开生态，不包含其安装器、hooks 或第三方 skill 原文，也不依赖它们运行。

## License

[MIT](LICENSE) · Copyright 2026 jikefan.
