# Idea Discovery Report

**Direction**: 把 LLM judge 看成"带系统偏差、且可能非传递"的 pairwise comparator，研究在固定评测预算下，什么赛制和聚合器能最稳地恢复模型真实排序。
**Date**: 2026-03-20
**Venue**: ICML
**Pipeline**: lit-survey → idea-gen → idea-screen → idea-refine

## Executive Summary

本 pipeline 从 25 篇文献、10 个研究空白出发，生成并筛选了 10 个研究 idea，最终精炼出一篇 venue-ready 的论文提案：**"Debiased Swiss Tournaments for LLM Evaluation"**。该提案的核心发现是 **Swap-and-Agree Lemma**——位置交换后的一致性判定利用 logistic 函数的充分统计量性质天然消除位置偏差（概率比值 e^{2(s_i-s_j)} 不依赖偏差 δ），由此证明 Debiased Copeland 聚合器达到无偏情形的极小极大速率（仅 2× 常数代价，且该代价不可避免）。结合 Swiss 自适应配对的信息集中效应，Debiased-Swiss 赛制在固定预算下预计比 Chatbot Arena 的随机配对节省 50%+ 评测预算。精炼后评分 8.65/10 (Verdict: READY)。

## Literature Landscape

从 6 个主题分析了 25 篇论文，识别出 10 个研究空白（5 个 HIGH 置信度、5 个 MEDIUM 置信度）。

**核心主题**:
1. **LLM-as-Judge 偏差与不一致性** (7 papers, active) — P01 (ICML 2025 Spotlight) 发现非传递性，P03 量化位置偏差，P08 去偏长度偏差
2. **LLM 评测排名系统** (5 papers, active) — Chatbot Arena (P04), BT 扩展 (P05), 排名算法比较 (P07)
3. **极小极大排序理论** (5 papers, mature) — Copeland 最优性 (P11), 主动排名 (P12)
4. **赛制设计与效率** (4 papers, active) — Swiss 最优 (P16), Swiss 不公平性 (P19)

**最关键空白**: G2 (赛制设计×LLM 评测的交叉空白), G3 (带偏差的非参数排名理论), G5 (非传递下的极小极大聚合器)

完整景观见 `outputs/LANDSCAPE.md`

## Ideas Generated and Filtered

| # | Title | He Score | Feasibility | Status |
|---|-------|----------|-------------|--------|
| IDEA-01 | Minimax Tournament Design for Biased Non-Transitive LLM Judges | 17/20 | HIGH risk | ✅ Survived → Screened (Rank 3, composite 6.5) → Backup proposal |
| IDEA-04 | The Price of Intransitivity | 16/20 | HIGH risk | ✅ Survived → Screened (Rank 4, composite 6.1) → Reserved for future |
| IDEA-05 | Debiased Copeland | 16/20 | MEDIUM risk | ✅ Survived → Screened (Rank 2, composite 6.8) → **Merged into final proposal** |
| IDEA-06 | Swiss-vs-Arena Tournament Design | 16/20 | LOW risk | ✅ Survived → Screened (Rank 1, composite 7.2) → **Merged into final proposal** |
| IDEA-02 | Adaptive Pair Selection | 15/20 | MEDIUM risk | ✅ Survived → Screened (Rank 5, composite 5.9) → Not refined |
| IDEA-08 | Topology-Aware Tournament Design | 14/20 | MEDIUM risk | ✅ Survived → Screened (Rank 6, composite 5.5) → Not refined |
| IDEA-09 | Chatbot Arena 信息论效率审计 | 14/20 | LOW risk | ❌ He Filter (14/20, rank 7) |
| IDEA-10 | BT vs Condorcet 相变分析 | 14/20 | MEDIUM risk | ❌ He Filter (14/20, rank 8) |
| IDEA-03 | 非传递性诊断探针 | 13/20 | LOW risk | ❌ He Filter (13/20, rank 9) |
| IDEA-07 | 统一噪声模型 | 13/20 | MEDIUM risk | ❌ He Filter (13/20, rank 10) |

## Screening Results (venue: ICML)

| Rank | Idea | Novelty | Venue Score | Strategic | Feasibility | Composite | Recommendation |
|------|------|---------|-------------|-----------|-------------|-----------|----------------|
| 1 | IDEA-06: Swiss-vs-Arena | 8.0 | 5.3* | 7.6 | 9.0 | **7.2** | PROCEED |
| 2 | IDEA-05: Debiased Copeland | 7.5 | 5.3* | 7.4 | 8.0 | **6.8** | CAUTION |
| 3 | IDEA-01: Minimax Tournament | 8.0 | 5.3* | 7.2 | 6.0 | **6.5** | CAUTION |
| 4 | IDEA-04: Price of Intransitivity | 8.0 | 5.3* | 6.4 | 5.0 | **6.1** | CAUTION |
| 5 | IDEA-02: Adaptive Pair Selection | 6.5 | 4.3* | 6.6 | 7.0 | **5.9** | CAUTION |
| 6 | IDEA-08: Topology Matters | 7.5 | 3.7* | 5.6 | 6.0 | **5.5** | CAUTION |

*Venue scores 含 0.8× 自审惩罚

## Refined Proposals

### Idea 1: Debiased Swiss Tournaments for LLM Evaluation — RECOMMENDED
- **Composite score (screening)**: 7.2/10 (IDEA-06) + 6.8/10 (IDEA-05) merged
- **Refinement verdict**: READY (score: 8.65/10, 2 rounds)
- **Method thesis**: Swap-and-Agree Lemma 利用 logistic 充分统计量性质天然消除位置偏差 (e^{2x})；Debiased Copeland 达到无偏极小极大速率（2× 代价不可避免）；Debiased-Swiss 是固定预算下近最优的实用赛制。
- **Key strength**: Swap-and-Agree Lemma 的优雅性 — "简单观察→深刻定理" 的理想论文结构
- **Key risk**: logistic 函数假设的适用范围；Swiss 效率命题缺理论证明
- **Proposal**: `refine-logs/FINAL_PROPOSAL.md`

### Idea 2: Minimax Tournament Design for Biased Non-Transitive LLM Judges — BACKUP
- **Composite score**: 6.5/10
- **Refinement verdict**: 未完整精炼（仅写概要提案）
- **Method thesis**: 在 BTL+偏差+非传递模型下推导极小极大下界，设计最大化去偏后 Fisher 信息的自适应赛制
- **Key strength**: 理论深度最高的 idea；"负信息" 比较对是深刻洞察
- **Key risk**: 16-20 周工作量；tight bounds 可能无法达到
- **Proposal**: `refine-logs/FINAL_PROPOSAL_BACKUP.md`

## Eliminated Ideas

| Idea | Stage | Reason |
|------|-------|--------|
| IDEA-09: Chatbot Arena 信息论审计 | Phase 2 (He Filter) | 14/20 — Longevity 3 (特定于当前系统), Uniqueness 3 |
| IDEA-10: BT vs Condorcet 相变 | Phase 2 (He Filter) | 14/20 — "Soft Condorcet Optimization" (AAMAS 2025) 已探索 Condorcet 排名 |
| IDEA-03: 非传递性诊断探针 | Phase 2 (He Filter) | 13/20 — Uniqueness 3, 统计量构造相对直接 |
| IDEA-07: 统一噪声模型 | Phase 2 (He Filter) | 13/20 — 建模贡献可能被超越 |
| IDEA-02: Adaptive Pair Selection | Phase 3 (未进入精炼) | Composite 5.9 — arXiv:2602.15481 "LLM-as-Judge on a Budget" 太近 |
| IDEA-08: Topology Matters | Phase 3 (未进入精炼) | Composite 5.5 — 受众过窄，建议合并入其他论文 |
| IDEA-04: Price of Intransitivity | Phase 3 (未进入精炼) | Composite 6.1 — 纯理论，建议作为 IDEA-01 的子问题 |
| IDEA-01: Minimax Tournament | Phase 4 (备选) | Composite 6.5 — 高风险高回报，建议在 IDEA-06+05 完成后单独精炼 |

## All Output Files
- `outputs/LANDSCAPE.md` — 文献景观 (25 篇论文, 6 主题, 10 空白)
- `outputs/LANDSCAPE.json` — 结构化景观数据
- `outputs/IDEAS_RAW.md` — 全部 10 个生成的 ideas
- `outputs/IDEAS_FILTERED.md` — 筛选后的 6 个 ideas
- `outputs/SCREENING_REPORT.md` — 完整筛选报告 (3 模块 × 6 ideas)
- `outputs/SCREENING_RANKED.md` — 排名结果
- `refine-logs/skeleton.md` — 论文逻辑骨架
- `refine-logs/FINAL_PROPOSAL.md` — 精炼后的最终提案 (READY)
- `refine-logs/FINAL_PROPOSAL_BACKUP.md` — 备选提案 (IDEA-01)
- `refine-logs/REFINEMENT_REPORT.md` — 精炼过程报告
- `refine-logs/REVIEW_SUMMARY.md` — 审阅总结
- `refine-logs/score-history.md` — 分数演化
- `outputs/IDEA_DISCOVERY_REPORT.md` — 本报告
- `outputs/PIPELINE_LOG.md` — 自动决策日志
- `outputs/PIPELINE_STATE.json` — Pipeline 状态（可恢复）
