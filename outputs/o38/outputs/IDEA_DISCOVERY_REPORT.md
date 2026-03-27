# Idea Discovery Report

**方向**: Final-Layer-Only Test-Time Calibration（模型部署到新环境后，分布变了，但不重训整个模型，只动最后一层，让它的预测概率重新靠谱）
**日期**: 2026-03-20
**会议**: ICML
**Pipeline**: lit-survey → idea-gen → idea-screen → idea-refine

## Executive Summary

**推荐 Idea**: IDEA-02 "When Does Unlabeled Last-Layer Recalibration Help?" — 一个不可能性定理 + label shift 下的正结果，精炼后得分 7.5/10。这是一篇理论密集、公式丰富、极低资源的 ICML 理论论文，证明无结构假设下任何无标注 last-layer 校准算法都无法保证不退化，而 label shift 是恢复可识别性的最小经典假设。

**备选 Idea**: IDEA-08 "Distributionally Robust Bias Recalibration" — KL-DRO bias-only 校准 + 条件证书，精炼后得分 7.0/10。核心创新是证书-优化解耦（证书对任何可行解有效，不需全局最优）。

**关键发现**: 原始 top-1 idea (IDEA-04 Convex Prior Tracking) 在深度新颖性检查中发现与 online label shift 文献（Wu 2021, Bai 2022, Dai 2025 CVPR）严重重叠，被降级为 ABANDON。这验证了多阶段筛选的价值——Phase 2 的初筛不足以发现此类隐蔽重叠。

## Literature Landscape

分析 24 篇论文，覆盖 6 个主题：Temperature Scaling 方法族、域偏移下的 Post-hoc 校准、贝叶斯最后一层方法、测试时自适应、校准理论基础、LLM/大模型校准。识别 9 个研究空白，其中 4 个 HIGH 置信度。

**核心空白**: "只动最后层 + 无标注测试数据"的校准统一框架不存在（G1, HIGH）；校准从未被形式化为在线凸优化（G4, HIGH）；贝叶斯最后层方法从未连接到测试时校准（G3, HIGH）。

完整景观图: `outputs/LANDSCAPE.md`

## Ideas Generated and Filtered

| # | Title | He Score | Feasibility | Status |
|---|-------|----------|-------------|--------|
| IDEA-01 | Bias Is the Right Temperature | 13/20 | FEASIBLE | 淘汰 (Alexandari 2020 已覆盖核心机制) |
| IDEA-02 | Impossibility Theorem for Unlabeled Calibration | 18/20 | FEASIBLE | **PROCEED → 精炼 7.5/10** |
| IDEA-03 | Expressivity Hierarchy of Head Updates | 17/20 | FEASIBLE | PROCEED (未精炼) |
| IDEA-04 | Convex Prior Tracking for Streaming Calibration | 20/20 | FEASIBLE | **ABANDON (Novelty 2/10, 文献已覆盖)** |
| IDEA-05 | Posterior Precision = Instance-Adaptive Temperature | 18/20 | FEASIBLE | CAUTION (Novelty 5/10) |
| IDEA-06 | Conformal + Bias Calibration | 15/20 | FEASIBLE | 淘汰 (超出 top 6) |
| IDEA-07 | Reliability Transport from Margin Histograms | 15/20 | FEASIBLE | 淘汰 (假设脆弱) |
| IDEA-08 | DRO Final-Layer Calibration | 19/20 | FEASIBLE | **PROCEED → 精炼 7.0/10** |
| IDEA-09 | Spectral Fast Weights for Calibration | 16/20 | FEASIBLE | CAUTION (Novelty 6/10) |
| IDEA-10 | PAC-Bayes for Unlabeled Last-Layer Calibration | 16/20 | FEASIBLE | 淘汰 (已有近似工作) |
| IDEA-11 | ShiftBench-LLC | 13/20 | FEASIBLE | 淘汰 (理论密度不足) |

## Screening Results (venue: ICML)

| Rank | Idea | Novelty | Venue | Strategic | Composite | 建议 |
|------|------|---------|-------|-----------|-----------|------|
| 1 | IDEA-08 DRO Calibration | 7.0 | 7.3 | 8.0 | **7.5** | PROCEED |
| 2 | IDEA-02 Impossibility Theorem | 8.0 | 6.0 | 7.8 | **7.5** | PROCEED |
| 3 | IDEA-03 Expressivity Hierarchy | 8.0 | 6.0 | 7.4 | **7.4** | PROCEED |
| 4 | IDEA-09 Spectral Fast Weights | 6.0 | 5.7 | 7.0 | **6.7** | CAUTION |
| 5 | IDEA-05 Posterior Precision = T | 5.0 | 4.3 | 7.0 | **5.8** | CAUTION |
| 6 | IDEA-04 Convex Prior Tracking | 2.0 | 2.7 | 5.6 | **4.4** | ABANDON |

## Refined Proposals

### IDEA-02: When Does Unlabeled Last-Layer Recalibration Help? — RECOMMENDED

- **Composite score**: 7.5/10 (screening) → 7.5/10 (refinement)
- **Refinement verdict**: REVISE (7.5/10, 2 rounds)
- **Method thesis**: 无结构假设下，任何无标注 last-layer 校准算法都无法保证不退化（Theorem 1, Le Cam）；label shift 是恢复可识别性的最小经典假设（Theorem 2）
- **Key strength**: 纯理论论文，2 个定理极致 focused，公式密集，极低资源
- **Key risk**: Theorem 1 需足够锋利避免成为 no-free-lunch 套话；正结果需与 Alexandari 2020 明确区分
- **Proposal**: `refine-logs/FINAL_PROPOSAL_IDEA02.md`

### IDEA-08: Distributionally Robust Bias Recalibration — BACKUP

- **Composite score**: 7.5/10 (screening) → 7.0/10 (refinement)
- **Refinement verdict**: REVISE (7.0/10, 3 rounds)
- **Method thesis**: KL-DRO bias-only recalibration + 条件校准证书；证书对任何可行解有效（证书-优化解耦）
- **Key strength**: DRO + 校准的首次结合，完整理论-方法包
- **Key risk**: Ambiguity set 形式化需精确；DRO 中 strong duality 可能被视为 routine
- **Proposal**: `refine-logs/FINAL_PROPOSAL.md`

## Eliminated Ideas

| Idea | 阶段 | 原因 |
|------|------|------|
| IDEA-01 Bias Is the Right Temperature | Phase 2 (Novelty) | Alexandari et al. ICML 2020 已覆盖核心机制 (bias correction under label shift) |
| IDEA-04 Convex Prior Tracking | Phase 3 (Novelty 2/10) | Wu 2021, Bai 2022, Baby 2023, Dai et al. CVPR 2025 已覆盖 OCO reduction for online label shift |
| IDEA-05 Posterior Precision = Adaptive T | Phase 3 (Composite 5.8) | Novelty 5/10, 可能被视为 "formalizing Bayesian folklore"；ICML Meta Review: Weak Reject |
| IDEA-06 Conformal + Bias | Phase 2 (超出 top 6) | PAC prediction sets under label shift (ICLR 2024) 有近似工作 |
| IDEA-07 Reliability Transport | Phase 2 (超出 top 6) | 源域 reliability curve 不变假设较脆弱 |
| IDEA-09 Spectral Fast Weights | Phase 3 (Composite 6.7) | CAUTION; 谱分析太泛，需解释"为什么校准偏移低秩"的机制 |
| IDEA-10 PAC-Bayes Calibration | Phase 2 (近似工作) | PAC-Bayes for Recalibration (2025) 已存在 |
| IDEA-11 ShiftBench-LLC | Phase 2 (He Filter) | 理论密度不足，不符合用户"理论密集"需求 |

## All Output Files

- `outputs/LANDSCAPE.md` — 文献景观图
- `outputs/LANDSCAPE.json` — 结构化景观数据
- `outputs/IDEAS_RAW.md` — 全部生成的 11 个 idea
- `outputs/IDEAS_FILTERED.md` — 筛选后的 6 个 idea
- `outputs/SCREENING_REPORT.md` — 完整筛选报告
- `outputs/SCREENING_RANKED.md` — 排名结果
- `refine-logs/FINAL_PROPOSAL.md` — IDEA-08 精炼提案
- `refine-logs/FINAL_PROPOSAL_IDEA02.md` — IDEA-02 精炼提案
- `refine-logs/REFINEMENT_REPORT.md` — IDEA-08 精炼过程
- `refine-logs/skeleton.md` — IDEA-08 骨架
- `refine-logs/score-history.md` — 分数演化
- `outputs/IDEA_DISCOVERY_REPORT.md` — 本报告
- `outputs/PIPELINE_LOG.md` — 自动决策日志
- `outputs/PIPELINE_STATE.json` — Pipeline 状态
