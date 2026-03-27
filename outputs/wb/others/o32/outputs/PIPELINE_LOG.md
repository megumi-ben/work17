# Pipeline Log

**方向**: 把 LLM judge 看成"带系统偏差、且可能非传递"的 pairwise comparator，研究在固定评测预算下，什么赛制和聚合器能最稳地恢复模型真实排序。
**会议**: ICML
**启动时间**: 2026-03-20

---

## [2026-03-20] Phase 1 完成: 文献调研
- 检索到 25 篇论文，识别出 10 个研究空白
- 核心主题：(1) LLM-as-Judge 偏差与不一致性 (2) 噪声成对比较的极小极大排序理论 (3) 赛制设计与效率
- Gap 矩阵已写入 outputs/LANDSCAPE.md
- **自动决策**: 进入 Phase 2（Idea 生成），将利用所有已识别的研究空白

## [2026-03-20] Phase 2 完成: Idea 生成
- ⚠️ Codex MCP 不可用 (gpt-5.4 用量耗尽)，使用 Claude 单模型模式
- 生成 10 个 ideas，经 He filter (threshold 12/20) 筛选后保留 6 个
- Top ideas (He scores):
  1. IDEA-01: Minimax Tournament Design for Biased Non-Transitive LLM Judges — 17/20
  2. IDEA-04: The Price of Intransitivity — 16/20
  3. IDEA-05: Debiased Copeland — 16/20
  4. IDEA-06: Swiss-vs-Arena Tournament Design — 16/20
  5. IDEA-02: Adaptive Pair Selection — 15/20
  6. IDEA-08: Topology-Aware Tournament Design — 14/20
- **自动决策**: 对所有 6 个 filtered ideas 进入 Phase 3 进行多维筛选

## [2026-03-20] Phase 3 完成: 多维筛选
- ⚠️ Codex MCP 不可用，venue simulation 由 Claude 自审完成（0.8× 惩罚）
- 筛选 6 个 ideas，venue=ICML
- Ranking (composite scores):
  1. IDEA-06: Swiss-vs-Arena — **7.2** — PROCEED
  2. IDEA-05: Debiased Copeland — **6.8** — PROCEED WITH CAUTION
  3. IDEA-01: Minimax Tournament Design — **6.5** — PROCEED WITH CAUTION
  4. IDEA-04: Price of Intransitivity — **6.1** — PROCEED WITH CAUTION
  5. IDEA-02: Adaptive Pair Selection — **5.9** — PROCEED WITH CAUTION
  6. IDEA-08: Topology Matters — **5.5** — PROCEED WITH CAUTION
- Recommendations: 1 PROCEED, 5 PROCEED WITH CAUTION, 0 ABANDON
- **自动决策**: 精炼 top 2 ideas (IDEA-06 和 IDEA-05) in Phase 4

## [2026-03-20] Phase 4 完成: Idea 精炼
- ⚠️ Codex MCP 不可用，review 由 Claude 自审（阈值降至 8）
- 将 IDEA-06 + IDEA-05 合并为一篇论文: "Debiased Swiss Tournaments for LLM Evaluation"
- 精炼 2 轮 / 3 轮上限
- **核心理论突破**: 发现 Swap-and-Agree Lemma — 位置交换+一致性判定利用 logistic 充分统计量性质天然消除偏差 (P(agree i)/P(agree j) = e^{2(s_i-s_j)})
- Idea 1 (推荐): Debiased Swiss — Score 8.65/10, Verdict: READY, Rounds: 2/3
- Idea 2 (备选): Minimax Tournament Design — 未经完整精炼，建议后续单独精炼
- **自动决策**: 生成最终报告 (Phase 5)

## [2026-03-20] idea-refine completed
- **Rounds**: 2 / 3
- **Final score**: 8.65 / 10
- **Final verdict**: READY
- **Anchor status**: preserved
- **Focus status**: tight — 一个 dominant contribution (Swap-and-Agree Lemma + Debiased Copeland)
- **Modernity status**: intentionally conservative — 黑盒使用 LLM judge
- **Skeleton status**: all steps covered
- **Key method upgrades**: Swap-and-Agree Lemma (e^{2x} 比值性质), 2× 不可避免下界
- **Remaining concerns**: logistic 假设推广; Swiss 效率命题缺理论证明
- **Output files**:
  - Review summary: refine-logs/REVIEW_SUMMARY.md
  - Full report: refine-logs/REFINEMENT_REPORT.md
  - Final proposal: refine-logs/FINAL_PROPOSAL.md

