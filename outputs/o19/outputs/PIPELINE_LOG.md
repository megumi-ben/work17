# Pipeline Log

**方向**: 面向 Judge Model 偏置的"可交换评测协议"设计(最好是cpu或者api能做，很少gpu资源)
**会议**: ICML
**启动时间**: 2026-03-19T18:00:00Z

---

## [2026-03-19T18:15:00Z] Phase 1 Complete: Literature Survey
- 分析了 20 篇论文，识别出 8 个研究空白
- 主要主题：(1) 偏置类型学与量化 (2) 去偏方法 (3) 统计框架与不确定性量化
- Gap matrix 已写入 outputs/LANDSCAPE.md
- **自动决策**：进入 Phase 2（Idea Generation），携带所有已识别的研究空白

## [2026-03-19T18:35:00Z] Phase 2 Complete: Idea Generation
- 通过 GPT-5.4 (xhigh reasoning) 生成 10 个 ideas，经过 He filter (threshold 12/20) 筛选到 6 个
- Top ideas:
  1. IDEA-01: SymmetryAudit (He: 17/20) — omnibus exchangeability test
  2. IDEA-02: Half-Swap (He: 16/20) — single-judge cost leaderboard
  3. IDEA-08: Randomization Lower Bounds (He: 16/20) — theoretical foundation
  4. IDEA-04: Bias Commutativity (He: 15/20) — interaction testing
  5. IDEA-06: Conditional Self-Preference (He: 15/20) — style vs identity
  6. IDEA-07: Conformal Rank Intervals (He: 15/20) — bias-robust ranking
- **自动决策**：Phase 3 对全部 6 个 filtered ideas 进行 ICML 多维筛选

## [2026-03-19T19:00:00Z] Phase 3 Complete: Idea Screening
- 对 6 个 ideas 进行 ICML 多维筛选（Novelty + Venue Simulation + Strategic Fit）
- Ranking:
  1. IDEA-01 SymmetryAudit — Composite 7.3 — PROCEED
  2. IDEA-07 Conformal Rank Intervals — Composite 7.3 — PROCEED
  3. IDEA-08 Randomization Lower Bounds — Composite 7.0 — PROCEED
  4. IDEA-02 Half-Swap — Composite 6.5 — CAUTION
  5. IDEA-06 Conditional Self-Preference — Composite 6.1 — CAUTION
  6. IDEA-04 Bias Commutativity — Composite 5.6 — CAUTION
- Recommendations: 3 PROCEED / 3 CAUTION / 0 ABANDON
- **自动决策**：Phase 4 精炼 top 2 ideas（IDEA-01 和 IDEA-07）

## [2026-03-19T19:45:00Z] Phase 4 Complete: Idea Refinement
- 精炼了 2 个 ideas，各 3 轮迭代（MAX_ROUNDS=3）
- IDEA-01 SymmetryAudit — Score 7.8/10, Verdict: REVISE, Rounds: 3/3
  - 关键升级: orbit discrepancy → factorwise paired contrast → full 2^K factorial + product-group randomization
  - 最终形态: "Factorial Exchangeability Testing for LLM Judge Bias"
- IDEA-07 Rank Uncertainty — Score 7.9/10, Verdict: REVISE, Rounds: 3/3
  - 关键升级: conformal → pairwise randomization inference → 2×2 factorial perturbation study + SCC rank sets
  - 最终形态: "How Fragile Are LLM Leaderboards?"
- ⚠️ 两个 idea 均未达到 9/10 threshold，使用 MAX_ROUNDS 最佳版本作为 final proposal
- **自动决策**：Phase 5 生成最终报告

## [2026-03-19T20:00:00Z] Phase 5 Complete: Final Report
- 最终报告已写入 outputs/IDEA_DISCOVERY_REPORT.md
- Pipeline 完成，共 5 个 phase
- 最佳 idea: IDEA-01 SymmetryAudit (7.8/10) — 推荐
- 备选 idea: IDEA-07 Rank Uncertainty (7.9/10) — 备选
- 推荐策略: IDEA-01 + IDEA-07 组合成一篇论文

