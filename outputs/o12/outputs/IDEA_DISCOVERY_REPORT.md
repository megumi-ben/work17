# Idea Discovery Report

**方向**: 偏好对齐中的奖励捷径特征消融（Shortcut Feature Erasure for Preference Alignment）
**日期**: 2026-03-18
**目标会议**: ICML
**Pipeline**: lit-survey → idea-gen → idea-screen → idea-refine

## Executive Summary

本次 pipeline 围绕"偏好对齐中的奖励捷径特征消融"方向，从 25 篇文献调研、10 个 idea 生成、多维筛选到深度精炼，最终推荐 **SO-DPO（Shortcut-Orthogonal DPO）** 作为首选研究方案。SO-DPO 在 DPO 训练内部通过 backward hook 将激活梯度投影到 order-randomized 捷径子空间的正交补，是第一个在无独立奖励模型的 DPO 中进行表示级捷径消融的方法。经过 3 轮精炼，综合评分 7.6/10（REVISE），主要剩余弱点是需要与已有 DPO 长度去偏方法（SamPO, LD-DPO）进行 head-to-head 比较。备选方案 NC-RM（Nullspace-Constrained RM Training）评分 6.8/10，将同一机制应用于独立奖励模型训练。

## 文献景观

分析了 25 篇论文，覆盖 5 大主题：
1. **奖励模型中的捷径行为与虚假特征** (7篇, active) — PRISM 首次统一框架化
2. **RM 可解释性与偏置检测** (5篇, active) — SAE 工具快速成熟（SteerRM, SARM）
3. **概念消融与表示工程** (5篇, active) — LEACE/PaCE/PISCES 在安全领域成熟
4. **过度优化与缓解** (6篇, mature) — 间接方法，不直接处理特征
5. **因果方法在奖励建模中的应用** (3篇, emerging) — 因果分解新方向

**核心空白**: 概念消融技术从未系统应用于 RM/DPO 的捷径特征消除（G1, HIGH confidence）

详见: `outputs/LANDSCAPE.md`

## Ideas 生成与筛选

| # | Title | He Score | 可行性 | 最终命运 |
|---|-------|----------|--------|---------|
| IDEA-05 | DPO Without Shortcut Gradients | 17/20 | FEASIBLE | ✅ PROCEED → 精炼 (7.6/10) |
| IDEA-01 | Nullspace Preference Learning | 14/20 | FEASIBLE | ✅ PROCEED → 精炼 (6.8/10) |
| IDEA-07 | The Erasure Frontier | 16/20 | FEASIBLE WITH CAVEATS | ⚠️ PROCEED WITH CAUTION (6.7) |
| IDEA-10 | Train vs Inference Erasure | 15/20 | FEASIBLE | ⚠️ PROCEED WITH CAUTION (6.7) |
| IDEA-03 | Cross-Bias Interaction | 16/20 | FEASIBLE | ⚠️ PROCEED WITH CAUTION (6.5) |
| IDEA-08 | Erase-Then-Attack | 14/20 | FEASIBLE | ⚠️ PROCEED WITH CAUTION (6.5) |
| IDEA-02 | SAE-to-Erasure Pipeline | 16/20 | FEASIBLE | ⚠️ PROCEED WITH CAUTION (5.5) |
| IDEA-04 | ShortcutBench-RM | 15/20 | FEASIBLE | ⚠️ PROCEED WITH CAUTION (5.1) |
| IDEA-09 | In-Parameter Surgery | 15/20 | FEASIBLE WITH CAVEATS | ❌ ABANDON (4.7) |
| IDEA-06 | Causal Residualization | 14/20 | FEASIBLE | ❌ ABANDON (4.1) |

## 筛选结果 (venue: ICML)

| 排名 | Idea | 新颖性 | 会议 | 战略 | 综合 | 建议 |
|------|------|--------|------|------|------|------|
| 1 | IDEA-05: SO-DPO | 8.0 | 6.7 | 7.6 | **7.3** | PROCEED |
| 2 | IDEA-01: NC-RM | 8.0 | 6.0 | 6.6 | **7.0** | PROCEED |
| 3 | IDEA-07: Erasure Frontier | 8.0 | 6.7 | 7.0 | **6.7** | CAUTION |
| 4 | IDEA-10: Train vs Inference | 6.0 | 6.0 | 6.6 | **6.7** | CAUTION |
| 5 | IDEA-03: Cross-Bias | 5.0 | 6.0 | 6.8 | **6.5** | CAUTION |
| 6 | IDEA-08: Erase-Then-Attack | 7.0 | 5.7 | 6.6 | **6.5** | CAUTION |

## 精炼方案

### Idea 1: SO-DPO (Shortcut-Orthogonal DPO) — 推荐

- **综合分**: 7.3 → 精炼后 7.6/10
- **精炼裁决**: REVISE (3 轮)
- **Method thesis**: 在 DPO 训练时，通过 backward hook 将第 L 层激活梯度投影到 order-randomized 偏好差异特征定义的捷径子空间正交补
- **关键优势**: 零额外参数、纯几何干预、第一个 DPO 内部表示级消融
- **关键风险**: 需与 SamPO/LD-DPO 对比证明表示级干预优于数据/损失级方法
- **Proposal**: `refine-logs/FINAL_PROPOSAL.md`

### Idea 2: NC-RM (Nullspace-Constrained RM Training) — 备选

- **综合分**: 7.0 → 精炼后 6.8/10
- **精炼裁决**: REVISE (1 轮, condensed)
- **Method thesis**: 在 RM 训练时将激活梯度投影到捷径零空间，测试捷径依赖是训练动态现象还是事后可修复
- **关键优势**: 对 RM 训练动态的科学洞察、与 LEACE 的直接可比性
- **关键风险**: 训练时 vs 事后优势可能不显著
- **Proposal**: `refine-logs/FINAL_PROPOSAL_IDEA01.md`

## 淘汰的 Ideas

| Idea | 淘汰阶段 | 原因 |
|------|---------|------|
| IDEA-06: Causal Residualization | Phase 3 (新颖性) | Factored Causal Representation (2601.21350) 已占据核心叙事，新颖性仅 3/10 |
| IDEA-09: In-Parameter Surgery | Phase 3 (可行性+新颖性) | 工程复杂度高，与 PISCES/model editing 文献重叠严重 |
| IDEA-04: ShortcutBench-RM | Phase 3 (新颖性) | 与 RM-Bench 相邻过近，新颖性仅 4/10，ICML R3 Strong Reject |

## 所有输出文件
- `outputs/LANDSCAPE.md` — 文献景观图
- `outputs/LANDSCAPE.json` — 结构化景观数据
- `outputs/IDEAS_RAW.md` — 全部生成 ideas
- `outputs/IDEAS_FILTERED.md` — 筛选后 ideas
- `outputs/SCREENING_REPORT.md` — 筛选报告
- `outputs/SCREENING_RANKED.md` — 排名结果
- `refine-logs/FINAL_PROPOSAL.md` — SO-DPO 精炼提案
- `refine-logs/FINAL_PROPOSAL_IDEA01.md` — NC-RM 精炼提案
- `refine-logs/REFINEMENT_REPORT.md` — 精炼过程记录
- `refine-logs/REVIEW_SUMMARY.md` — 评审总结
- `refine-logs/skeleton.md` — 逻辑骨架
- `refine-logs/score-history.md` — 评分演化
- `outputs/IDEA_DISCOVERY_REPORT.md` — 本报告
- `outputs/PIPELINE_LOG.md` — 自动决策日志
- `outputs/PIPELINE_STATE.json` — Pipeline 状态
