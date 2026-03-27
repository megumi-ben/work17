---
name: drafting-research-plan-from-idea-folder
description: Use when given a specific Claude Code paper-idea folder containing `outputs/IDEA_DISCOVERY_REPORT.md`, `outputs/IDEAS_RAW.md`, `outputs/IDEAS_FILTERED.md`, and `refine-logs/FINAL_PROPOSAL.md`, and asked to produce a publication-grade `work.md` for the strongest idea, with idea audit, rigorous theory development, and resource-bounded experiment planning for a future ML paper.
---

# 从 Idea 文件夹生成研究方案

## 概述

将用户指定的单个 idea-discovery 文件夹转化为一份可发表导向的 `work.md`。这个 skill 仍然是单入口、一次执行完整链路，但内部改为“总控 + 分阶段 references”的结构。

全文统一使用 `<target-folder>` 表示输入文件夹变量。

## 文件与优先级

1. `<target-folder>/outputs/IDEA_DISCOVERY_REPORT.md`
2. `<target-folder>/refine-logs/FINAL_PROPOSAL.md`
3. `<target-folder>/outputs/IDEAS_FILTERED.md`
4. `<target-folder>/outputs/IDEAS_RAW.md`
5. 如果存在，与最佳 idea 对应的 `<target-folder>/refine-logs/FINAL_PROPOSAL_IDEAxx.md`

以 `IDEA_DISCOVERY_REPORT.md` 负责选题与最终推荐，以 `FINAL_PROPOSAL.md` 和匹配的 `FINAL_PROPOSAL_IDEAxx.md` 负责技术细节；`IDEAS_FILTERED.md` 和 `IDEAS_RAW.md` 只作补充。如果表述冲突，优先相信前两者。

## 执行方式

主 `SKILL.md` 只负责总控，不在一个文件里塞满所有细节。实际执行时按顺序读取：

1. `references/stage-1-idea-audit.md`
2. `references/stage-2-theory-construction.md`
3. `references/stage-3-experiment-program.md`
4. `references/output-contract.md`

不要跳阶段，也不要把这三阶段拆成三个独立 user-facing skill。

## 这一版的重点改进

- 第一阶段从普通“信息提取”升级为更严格的 idea audit
- 第二阶段新增 proof obligation 思路，避免把 proof sketch 写成 theorem
- 第三阶段吸收 claim-driven 实验规划，并显式加入资源硬约束
- 理论部分默认采用单行公式表达，避免 Markdown 多行公式渲染不稳定
- 最终输出仍然只有一个文件：`<target-folder>/work.md`
