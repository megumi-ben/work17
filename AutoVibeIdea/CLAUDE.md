# AutoVibeIdea

自动化科研 Idea 发现与筛选工作流。基于 Claude Code Skills 构建。

## 项目概述

AutoVibeIdea 是一个 Agent 工作流，专注于两件事：**想点子**和**筛选点子**。

工作流：`/lit-survey` → `/idea-gen` → `/idea-screen` → `/idea-refine`
一键编排：`/idea-pipeline "你的研究方向"`

## 前置依赖

### 必须配置
- **Codex MCP Server**: 用于调用外部 LLM (GPT-5.4) 进行头脑风暴和交叉评审
  ```bash
  claude mcp add codex -s user -- codex mcp-server
  ```
  这会提供 `mcp__codex__codex` 和 `mcp__codex__codex-reply` 两个 tool。

### 可选配置
- **Zotero MCP**: 如果你使用 Zotero 管理论文库，配置后 `/lit-survey` 可以搜索你的 Zotero 收藏
- **Obsidian MCP**: 如果你使用 Obsidian 做笔记，配置后 `/lit-survey` 可以搜索你的 Vault

## Skills 列表

| Skill | 用途 | 调用方式 |
|-------|------|---------|
| `/lit-survey` | 文献调研，构建研究景观图 | `/lit-survey "research topic"` |
| `/idea-gen` | 生成 8-12 个 idea 并初筛到 4-6 个 | `/idea-gen "research direction"` |
| `/idea-screen` | 多维筛选：新颖性 + 审稿人模拟 + 战略评估 | `/idea-screen "idea description" -- venue: ICML` |
| `/idea-refine` | 迭代精炼 top idea 至 venue-ready | `/idea-refine "idea to refine"` |
| `/idea-pipeline` | 一键全流程 | `/idea-pipeline "research direction"` |

## 会议 Profile

`venue-profiles/` 目录包含会议审稿人画像数据文件：
- `ICML.md` — ML 理论与方法
- `VLDB.md` — 数据库与数据系统
- `NeurIPS.md` — 广泛 ML + 交叉学科

添加新会议：复制 `venue-profiles/_template.md`，填写审稿人画像即可。

## 输出目录

所有运行时产出存放在 `outputs/`：
- `LANDSCAPE.md` / `LANDSCAPE.json` — 文献调研结果
- `IDEAS_RAW.md` / `IDEAS_FILTERED.md` — 想点子结果
- `SCREENING_REPORT.md` / `SCREENING_RANKED.md` — 筛选结果
- `IDEA_DISCOVERY_REPORT.md` — 全流程汇总报告

精炼产出存放在 `refine-logs/`：
- `FINAL_PROPOSAL.md` — 最终提案
- `REFINEMENT_REPORT.md` — 精炼过程记录

## 多模型架构

- **Claude** (执行层): 文献搜索、文件管理、规则化筛选、骨架提取、修改提案
- **External LLM via Codex MCP** (评审层): 头脑风暴、新颖性交叉验证、审稿人模拟、迭代评审
- 所有 Codex 调用使用 `config: {"model_reasoning_effort": "xhigh"}`
- 默认 REVIEWER_MODEL = `gpt-5.4`
