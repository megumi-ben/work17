# Idea Discovery Report

**方向**: 多维 IRT 驱动的基础模型自适应评测与排序恢复
**日期**: 2026-03-20
**目标会议**: ICML
**Pipeline**: lit-survey → idea-gen → idea-screen → idea-refine

## Executive Summary

本 pipeline 从"多维 IRT + CAT 用于基础模型评测"方向出发，经过系统文献调研（25 篇论文）、头脑风暴（10 个 ideas via GPT-5.4）、ICML 多维筛选（新颖性 + 审稿模拟 + 战略评估）、和迭代精炼，最终推荐两个互补的研究提案：

1. **IDEA-03: Scalarization-Induced Rank Flips (SIRFR)** — 推荐为第一篇论文（低风险、3-5 周、经验诊断）。引入 SIRFR 估计量量化 benchmark 加权变化引起的模型排名翻转率，证明翻转远超统计噪声。精炼得分 7.8/10，ICML 审稿模拟判 Accept。

2. **IDEA-02: Sequential Top-k Identification Theory** — 推荐为理论旗舰论文（高风险、8-12 周）。证明 M2PL 下自适应 top-k 识别的 instance-dependent 样本复杂度，以及自适应 vs 最佳静态设计的严格分离。精炼得分 7.3/10，R3 (Theoretician) 判 Strong Accept。

**推荐执行顺序**: 先做 IDEA-03 快速产出，同时启动 IDEA-02 的理论推导。两者共享同一套公开 response matrix 数据和 MIRT 拟合管线。

## Literature Landscape

调研了 25 篇论文，覆盖 6 个主题：IRT 驱动评测（8 篇）、自适应测试/CAT（6 篇）、非自适应子集选择（5 篇）、元评估（4 篇）、排序理论（2 篇）、MIRT 基础（3 篇）。

**核心发现**: 所有现有工作均使用一维 IRT。MIRT 在 LLM 评测中几乎空白。自适应 vs 非自适应未做系统对比。top-k 识别效率未被研究。

详见: `outputs/LANDSCAPE.md`

## Ideas Generated and Filtered

| # | 标题 | He Score | 可行性 | 状态 |
|---|------|----------|--------|------|
| IDEA-01 | Margin-Aware MIRT-CAT for Top-k | 17/20 | FEASIBLE | 筛选通过 (综合 6.5) |
| IDEA-02 | Sample Complexity Theory | 16/20 | FEASIBLE WITH CAVEATS | **精炼完成** (7.3/10) |
| IDEA-03 | Leaderboard Projection Error / SIRFR | 17/20 | FEASIBLE | **精炼完成** (7.8/10) |
| IDEA-04 | Residual Dependency Graphs | 15/20 | FEASIBLE | 筛选通过 (综合 5.8) |
| IDEA-05 | Graded-Response MIRT-CAT | 14/20 | FEASIBLE WITH CAVEATS | 未进入筛选 Top 6 |
| IDEA-06 | Meta-MIRT Cold Start | 14/20 | FEASIBLE WITH CAVEATS | 未进入筛选 Top 6 |
| IDEA-07 | Controlled Replay Benchmark | 16/20 | FEASIBLE | 筛选通过 (综合 5.7) |
| IDEA-08 | Anchor-Driven MIRT | 14/20 | FEASIBLE | 未进入筛选 Top 6 |
| IDEA-09 | A-Optimal Benchmark Expansion | 16/20 | FEASIBLE WITH CAVEATS | 筛选通过 (综合 6.2) |
| IDEA-10 | Cross-Benchmark MIRT Equating | 15/20 | FEASIBLE | 未进入筛选 Top 6 |

## Screening Results (venue: ICML)

| 排名 | Idea | 新颖性 | 会议 | 战略 | 可行性 | 综合 | 建议 |
|------|------|--------|------|------|--------|------|------|
| 1 | IDEA-02: Theory | 9.0 | 7.3 | 7.6 | 6.0 | 7.5 | PROCEED |
| 2 | IDEA-03: SIRFR | 8.0 | 6.0 | 7.8 | 9.0 | 7.5 | PROCEED |
| 3 | IDEA-01: MIRT-CAT | 7.0 | 4.7 | 7.6 | 8.0 | 6.5 | CAUTION |
| 4 | IDEA-09: Expansion | 6.0 | 6.0 | 7.0 | 6.0 | 6.2 | CAUTION |
| 5 | IDEA-04: Dependencies | 5.0 | 4.3 | 6.4 | 9.0 | 5.8 | CAUTION |
| 6 | IDEA-07: Replay | 4.0 | 4.3 | 6.2 | 10.0 | 5.7 | CAUTION |

## Refined Proposals

### Idea 1: SIRFR (Scalarization-Induced Rank Flips) — RECOMMENDED (第一篇论文)
- **综合筛选分**: 7.5/10
- **精炼判定**: REVISE (7.8/10, 3 轮)
- **Method thesis**: 引入 SIRFR 估计量——在 benchmark 权重单纯形上的 Dirichlet 扰动下，模型对排名翻转的概率——证明 20-40% 的模型对翻转率远超纯统计噪声基线
- **关键优势**: 低风险（正负结果均可发表）、快速执行（3-5 周）、零计算成本、为后续所有工作提供经验基础
- **关键风险**: 投影误差可能不显著（可发表负面结果）；score 对象的语义映射需实现中验证
- **Proposal**: `refine-logs/FINAL_PROPOSAL.md` (第一部分)

### Idea 2: Sequential Top-k Theory — BACKUP (理论旗舰)
- **综合筛选分**: 7.5/10
- **精炼判定**: REVISE (7.3/10, 2 轮)
- **Method thesis**: 证明 M2PL 下自适应 top-k 识别的 instance-dependent 上界，以及自适应 vs 最佳静态设计的 Ω(d) 分离——关键在于 item bank 几何使静态设计浪费查询在与排名 margin 正交的方向上
- **关键优势**: 新颖性最高 (9/10)；Theoretician 审稿人 Strong Accept；为整个方向提供理论基础
- **关键风险**: 定理证明技术难度高；8-12 周时间线紧张；需要精确的复杂度定义
- **Proposal**: `refine-logs/FINAL_PROPOSAL.md` (第二部分)

## Eliminated Ideas

| Idea | 阶段 | 原因 |
|------|------|------|
| IDEA-07 (Controlled Replay) | Phase 3 (venue) | ICML 审稿模拟判 Reject: "有用不等于有新意"；建议作为其他论文的实验框架 |
| IDEA-04 (Residual Dependencies) | Phase 3 (venue) | 审稿人认为新意不足 (Novelty 5/10)；建议合并入 IDEA-03 作为 sensitivity analysis |
| IDEA-05 (Graded-Response) | Phase 2 (He filter) | 通过过滤但未进入 Top 6 推荐；A+B stitching 风险 |
| IDEA-06 (Cold Start) | Phase 2 (He filter) | 通过过滤但高风险 + 较低 He 分 (14/20) |
| IDEA-08 (Anchor MIRT) | Phase 2 (He filter) | 通过过滤但较低 He 分 (14/20) |
| IDEA-10 (Cross-Benchmark) | Phase 2 (He filter) | 通过过滤但 A+B stitching 风险 |

## All Output Files
- `outputs/LANDSCAPE.md` — 文献景观图
- `outputs/LANDSCAPE.json` — 结构化景观数据
- `outputs/IDEAS_RAW.md` — 所有生成 ideas
- `outputs/IDEAS_FILTERED.md` — 筛选后 ideas
- `outputs/SCREENING_REPORT.md` — 完整筛选报告
- `outputs/SCREENING_RANKED.md` — 排名结果
- `refine-logs/FINAL_PROPOSAL.md` — 精炼后提案
- `refine-logs/REFINEMENT_REPORT.md` — 精炼过程记录
- `refine-logs/skeleton.md` — 逻辑骨架
- `refine-logs/score-history.md` — 分数演化
- `outputs/IDEA_DISCOVERY_REPORT.md` — 本报告
- `outputs/PIPELINE_LOG.md` — 自主决策日志
- `outputs/PIPELINE_STATE.json` — Pipeline 状态
