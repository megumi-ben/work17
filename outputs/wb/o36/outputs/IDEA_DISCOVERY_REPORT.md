# Idea Discovery Report

**Direction**: Shift-Aware Selective Conformal Prediction
**Date**: 2026-03-20
**Venue**: ICML
**Pipeline**: lit-survey → idea-gen → idea-screen → idea-refine

## Executive Summary

经过完整的 5 阶段流水线（文献调研 25 篇 → 生成 10 个 ideas → 筛选至 6 个 → 深度筛选排名 → 精炼 top 2），最终产出一个成熟的 ICML theory track 论文提案：

**"Selective Validity via Accepted-Target Reweighting: When Clipping Is Optimal Conformal Abstention"**

核心洞察：偏移下的权重裁剪不是有偏启发式——它定义了一个**精确有效的选择性 conformal 规则**，且在 bounded density ratio 约束下是**最优的**（最大 retention）。论文包含三个定理：精确选择性有效性 (Theorem 1)、阈值集最优性的 rearrangement 证明 (Theorem 2)、estimator-agnostic plug-in 保证 (Theorem 3)。

精炼评分 7.8/10 (REVISE)，需要 Theorem 3 的最终 measure-theoretic 精确化即可达到投稿标准。预计 2-3 person-weeks 理论 + 2 天实验。

## Literature Landscape

分析了 25 篇论文，涵盖 5 个主题。详见 `outputs/LANDSCAPE.md`。

**核心发现**:
- 偏移 CP（Theme 1, 9 篇）和选择性 CP（Theme 2, 9 篇）各自成熟
- 两者交叉（Theme 5）仅有 2 篇应用驱动的工作，理论框架空白
- 识别出 8 个研究空白，其中 3 个 HIGH confidence

**关键 gaps**: G1 (逐实例最优拒判策略缺失), G2 (覆盖缺口→拒判率理论缺失), G3 (conformal 得分作偏移检测器)

## Ideas Generated and Filtered

| # | Title | He Score | Feasibility | Status |
|---|-------|----------|-------------|--------|
| IDEA-09 | Exchangeability by Trimming | 19/20 | MEDIUM | → 合并入最终论文 (distribution repair → Discussion) |
| IDEA-03 | Phase Transition / Necessary Rejection | 18/20 | HIGH risk | → CAUTION (ICML venue score 低) |
| IDEA-04 | Score Sufficiency Characterization | 18/20 | HIGH risk | → CAUTION (需完美 iff 定理) |
| IDEA-01 | N_eff Gating | 17/20 | LOW risk | → CAUTION ⚠️ (RLCP 新颖性重叠) |
| IDEA-02 | Clipping = Abstention | 17/20 | LOW risk | → 合并入最终论文 (dominant contribution) |
| IDEA-08 | RC Curve Transport | 16/20 | MEDIUM | → CAUTION (诊断工具，非独立论文) |
| IDEA-05 | Localized Exchangeability Testing | 15/20 | MEDIUM | 淘汰 (He filter) |
| IDEA-06 | Orthogonal Selective CP | 15/20 | MEDIUM | 淘汰 (增量) |
| IDEA-07 | E-Process Gating | 15/20 | MEDIUM | 淘汰 (在线设置小众) |
| IDEA-10 | 2D Abstention Frontier | 12/20 | MEDIUM | 淘汰 (LTT 直接扩展) |

## Screening Results (venue: ICML)

| Rank | Idea | Novelty | Venue Score | Strategic | Feasibility | Composite | Recommendation |
|------|------|---------|-------------|-----------|-------------|-----------|----------------|
| 1 | IDEA-02: Clipping = Abstention | 8.0 | 6.0 | 7.6 | 10.0 | **7.6** | PROCEED |
| 2 | IDEA-09: Trimming Repair | 7.5 | 6.0 | 8.0 | 7.0 | **7.0** | PROCEED |
| 3 | IDEA-04: Score Sufficiency | 7.5 | 4.7 | 7.4 | 5.0 | **6.0** | CAUTION |
| 4 | IDEA-03: Phase Transition | 8.0 | 4.3 | 7.4 | 5.0 | **6.0** | CAUTION |
| 5 | IDEA-08: RC Curve Transport | 6.5 | 4.0 | 7.0 | 8.0 | **6.0** | CAUTION |
| 6 | IDEA-01: N_eff Gating | 5.0 | 3.7 | 6.6 | 9.0 | **5.7** | CAUTION |

## Refined Proposals

### Idea 1: Selective Validity via Accepted-Target Reweighting — RECOMMENDED
- **Composite score**: 7.6/10 (screening), 7.8/10 (refinement)
- **Refinement verdict**: REVISE (score: 7.8/10, 3 rounds)
- **Method thesis**: 偏移下的权重裁剪定义了精确有效的选择性 conformal 规则，在 bounded density ratio 约束下最优。
- **Key strength**: 一个 insight ("clipping = optimal selective validity") + 三个互相构建的定理，无需新模型/训练
- **Key risk**: Theorem 3 (plug-in guarantee) 需要最终的 measure-theoretic 精确化
- **Proposal**: `refine-logs/FINAL_PROPOSAL.md`

### Backup Ideas (未精炼)
- **IDEA-03 (Phase Transition)**: 理论潜力最高 (novelty 8.0)，但 ICML venue score 仅 4.3。适合作为 follow-up paper，配合 tight upper bound。
- **IDEA-04 (Score Sufficiency)**: 若 iff 定理完成，可独立投 AoS 或 JRSSB。
- **IDEA-09 (Distribution Repair) 完整版**: 当前降级为 Discussion，未来可发展为独立论文 if score-regularity theory 完成。

## Eliminated Ideas
| Idea | Stage | Reason |
|------|-------|--------|
| IDEA-05: Localized Testing | Phase 2 (He filter 15/20) | Uniqueness 低，易被复制 |
| IDEA-06: Orthogonal Selective CP | Phase 2 (He filter 15/20) | Yang et al. DR calibration 的增量扩展 |
| IDEA-07: E-Process Gating | Phase 2 (He filter 15/20) | 在线设置对 ICML 略小众 |
| IDEA-10: 2D Frontier | Phase 2 (He filter 12/20) | LTT 的直接扩展，新颖度不够 |
| IDEA-01: N_eff Gating | Phase 3 (Novelty 5.0) | ⚠️ RLCP (2025) + Localized CP (2023) 新颖性重叠 |

## All Output Files
- `outputs/LANDSCAPE.md` — 文献景观
- `outputs/LANDSCAPE.json` — 结构化景观数据
- `outputs/IDEAS_RAW.md` — 全部生成的 ideas
- `outputs/IDEAS_FILTERED.md` — 筛选后的 ideas
- `outputs/SCREENING_REPORT.md` — 完整筛选报告
- `outputs/SCREENING_RANKED.md` — 排名结果
- `refine-logs/FINAL_PROPOSAL.md` — 精炼后的提案
- `refine-logs/REFINEMENT_REPORT.md` — 精炼过程记录
- `refine-logs/REVIEW_SUMMARY.md` — 评审摘要
- `refine-logs/skeleton.md` — 逻辑骨架
- `refine-logs/score-history.md` — 分数演化
- `outputs/IDEA_DISCOVERY_REPORT.md` — 本报告
- `outputs/PIPELINE_LOG.md` — 自主决策日志
- `outputs/PIPELINE_STATE.json` — Pipeline 状态
