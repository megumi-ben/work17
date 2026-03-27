# Idea Discovery Report

**Direction**: 面向 Judge Model 偏置的"可交换评测协议"设计(最好是cpu或者api能做，很少gpu资源)
**Date**: 2026-03-19
**Venue**: ICML
**Pipeline**: lit-survey → idea-gen → idea-screen → idea-refine

## Executive Summary

本次 idea discovery pipeline 围绕"如何用可交换性检验检测和量化 LLM Judge 偏置"展开，从 20 篇文献中识别了 8 个研究空白，通过 GPT-5.4 (xhigh reasoning) 生成 10 个 ideas，经四层过滤保留 6 个，ICML 三维度筛选后 3 个获得 PROCEED 推荐。最终对 top 2 idea 各进行 3 轮迭代精炼。

**最佳 idea**: **IDEA-01 SymmetryAudit** (Factorial Exchangeability Testing for LLM Judge Bias) — 通过 2^K factorial design + product-group randomization test 实现多种 presentation bias 的联合精确检验。精炼后评分 7.8/10。核心 insight：factorial structure 使 multi-factor joint testing 变得 exact，而 pairwise/orbit approaches 在 shared-baseline 下无法做到。3 person-weeks, ~2000 API calls, CPU only.

**备选 idea**: **IDEA-07 Rank Uncertainty** (How Fragile Are LLM Leaderboards?) — 通过 2×2 factorial perturbation study 量化 presentation-induced pairwise rank uncertainty。精炼后评分 7.9/10。核心 insight：许多 leaderboard rank gaps 在 presentation 变换下不可识别。4 person-weeks, ~10000 API calls, CPU only.

**推荐投稿策略**：IDEA-01 + IDEA-07 可组成一篇完整论文——前者回答"有没有偏置"，后者回答"偏置对排名影响多大"。

## Literature Landscape

调研了 20 篇论文（2023-2026），覆盖 5 个主题：偏置类型学（7 篇）、去偏方法（5 篇）、统计框架（3 篇）、评测协议（5 篇）、Judge 可靠性（5 篇）。识别出 8 个研究空白，其中 3 个 HIGH confidence：
- G1: 缺少基于可交换性检验的统一偏置检测框架
- G2: 低成本偏置检测协议缺失
- G3: 跨偏置类型统一检测的理论基础薄弱

核心竞品：CyclicJudge (round-robin 去偏), A-BB (噪声注入有界保证), CALM (12 种偏置分类), Conformal Prediction for Judge (EMNLP 2025).

详见 `outputs/LANDSCAPE.md`

## Ideas Generated and Filtered

| # | Title | He Score | Feasibility | Status |
|---|-------|----------|-------------|--------|
| IDEA-01 | SymmetryAudit: Omnibus Exchangeability Test | 17/20 | CPU/API | ✅ Screened → Refined |
| IDEA-02 | Half-Swap: Single-Judge Cost Leaderboard | 16/20 | CPU/API | ⚠️ CAUTION (venue score low) |
| IDEA-08 | Randomization Lower Bounds | 16/20 | CPU only | ✅ PROCEED (not refined) |
| IDEA-04 | Biases That Do Not Commute | 15/20 | CPU/API | ⚠️ CAUTION (ICML: Reject) |
| IDEA-06 | Conditional Self-Preference Test | 15/20 | CPU/API | ⚠️ CAUTION (vs Play Favorites) |
| IDEA-07 | Conformal Rank Intervals | 15/20 | CPU/API | ✅ Screened → Refined |
| IDEA-03 | Sequential Audits (e-values) | 14/20 | CPU/API | ❌ He filter (uniqueness low) |
| IDEA-05 | BiasScope + P-Values | 14/20 | CPU/API | ❌ He filter (A+B risk) |
| IDEA-09 | Small but Fair (7B-14B Judges) | 14/20 | CPU/API | ❌ He filter (longevity low) |
| IDEA-10 | Domain-Conditional Exchangeability | 14/20 | CPU/API | ❌ He filter (uniqueness low) |

## Screening Results (venue: ICML)

| Rank | Idea | Novelty | Venue Score | Strategic | Feasibility | Composite | Recommendation |
|------|------|---------|-------------|-----------|-------------|-----------|----------------|
| 1 | IDEA-01 SymmetryAudit | 7.5 | 6.0 | 7.6 | 9.0 | 7.3 | PROCEED |
| 2 | IDEA-07 Rank Uncertainty | 8.0 | 6.7 | 7.6 | 7.0 | 7.3 | PROCEED |
| 3 | IDEA-08 Lower Bounds | 8.5 | 6.0 | 6.8 | 7.0 | 7.0 | PROCEED |
| 4 | IDEA-02 Half-Swap | 6.5 | 4.7 | 7.2 | 9.0 | 6.5 | CAUTION |
| 5 | IDEA-06 Self-Preference | 6.0 | 4.7 | 6.6 | 8.0 | 6.1 | CAUTION |
| 6 | IDEA-04 Commutativity | 5.5 | 3.7 | 5.8 | 9.0 | 5.6 | CAUTION |

## Refined Proposals

### IDEA-01: SymmetryAudit — RECOMMENDED

- **Composite score**: 7.3/10 (screening) → 7.8/10 (refinement, 3 rounds)
- **Refinement verdict**: REVISE (7.8/10, 3 rounds, best at MAX_ROUNDS)
- **Method thesis**: 通过 2^K factorial design (K=3 exact presentation symmetries) + product-group randomization test，联合检测多种 judge 偏置，FWER 精确可控
- **Key strength**: 统一检验框架填补 G1+G3 两个核心空白；factorial structure 使 exact validity 成立
- **Key risk**: K=3 时 2^K=8 cell/item 成本是 CALM 的 4×；power gain 需足够大以 justify
- **Method evolution**: orbit discrepancy (broken) → paired contrast (shared-baseline issue) → full factorial (exact)
- **Proposal**: `refine-logs/FINAL_PROPOSAL.md`

### IDEA-07: Rank Uncertainty — BACKUP

- **Composite score**: 7.3/10 (screening) → 7.9/10 (refinement, 3 rounds)
- **Refinement verdict**: REVISE (7.9/10, 3 rounds, best at MAX_ROUNDS)
- **Method thesis**: 2×2 factorial perturbation study (position × anonymization) + paired bootstrap CI + SCC dominance graph，量化 presentation-induced rank uncertainty
- **Key strength**: 直接回答"leaderboard 排名有多脆弱"，应用价值极高
- **Key risk**: 实证研究定位可能在 ICML 显得理论深度不足
- **Method evolution**: conformal (rejected) → pairwise RI (CI gap) → two-layer RI+bootstrap (final)
- **Proposal**: `refine-logs/FINAL_PROPOSAL_IDEA07.md`

## Eliminated Ideas

| Idea | Stage | Reason |
|------|-------|--------|
| IDEA-03 Sequential Audits | Phase 2 (He Filter) | Score 14/20 — Uniqueness 3，e-values 是成熟工具，建议作为 IDEA-01 扩展 |
| IDEA-05 BiasScope + P-Values | Phase 2 (He Filter) | Score 14/20 — A+B stitching 风险，selective inference power 损失 |
| IDEA-09 Small but Fair | Phase 2 (He Filter) | Score 14/20 — Longevity 3，依赖当前 model landscape |
| IDEA-10 Domain-Conditional | Phase 2 (He Filter) | Score 14/20 — Uniqueness 3，domain-specific 易被复制 |
| IDEA-04 Commutativity | Phase 3 (Screening) | Composite 5.6 — ICML Meta Review: Reject，"现象可能真实但论文新意太薄" |
| IDEA-06 Self-Preference | Phase 3 (Screening) | Composite 6.1 — 与 Play Favorites 区分度不足 |
| IDEA-02 Half-Swap | Phase 3 (Screening) | Composite 6.5 — 理论新意不够厚，建议与 IDEA-08 组合 |

## All Output Files

- `outputs/LANDSCAPE.md` — 文献 landscape（20 篇论文，5 主题，8 gaps）
- `outputs/LANDSCAPE.json` — 结构化 landscape 数据
- `outputs/IDEAS_RAW.md` — 全部 10 个生成 ideas
- `outputs/IDEAS_FILTERED.md` — 筛选后 6 个 ideas（含 He scores）
- `outputs/SCREENING_REPORT.md` — 完整筛选报告
- `outputs/SCREENING_RANKED.md` — 排名结果
- `refine-logs/FINAL_PROPOSAL.md` — IDEA-01 精炼提案
- `refine-logs/FINAL_PROPOSAL_IDEA07.md` — IDEA-07 精炼提案
- `refine-logs/REFINEMENT_REPORT.md` — IDEA-01 精炼过程
- `refine-logs/skeleton.md` — IDEA-01 骨架
- `refine-logs/score-history.md` — IDEA-01 评分演变
- `outputs/IDEA_DISCOVERY_REPORT.md` — 本报告
- `outputs/PIPELINE_LOG.md` — 自动决策日志
- `outputs/PIPELINE_STATE.json` — Pipeline 状态（可恢复）
