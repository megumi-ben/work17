# Pipeline Log: Shift-Aware Selective Conformal Prediction

**启动时间**: 2026-03-20
**目标会议**: ICML
**研究方向**: Shift-Aware Selective Conformal Prediction — 测试分布变了以后，模型什么时候应该正常预测，什么时候应该拒判，同时尽量保留统计上的置信保证。
**约束条件**: 几个小时出结果，一天半就能跑完，极低资源利用，没有大规模api调用，极小的gpu显存开销，理论密集容易堆公式

---

## [2026-03-20] Phase 1 Complete: Literature Survey
- 分析了 25 篇论文，识别出 8 个研究空白
- 顶部主题：(1) 分布偏移下的 Conformal Prediction (2) 选择性预测与 Conformal 拒判 (3) 偏移 × 选择性 CP（核心交叉，极少工作）
- Gap matrix 已写入 outputs/LANDSCAPE.md
- **Auto-decision**: 进入 Phase 2（Idea Generation），携带所有识别出的 gaps

## [2026-03-20] Phase 2 Complete: Idea Generation
- 通过 gpt-5.4 (xhigh reasoning) 生成 10 个 ideas，经 feasibility/novelty/impact/He filter 后保留 6 个
- Top ideas (by He score):
  1. IDEA-09: Exchangeability by Trimming (19/20) — 范式级创新
  2. IDEA-03: Phase Transition / Necessary Rejection (18/20) — 不可能性定理
  3. IDEA-04: Score Sufficiency Characterization (18/20) — 充分性/不可能性
  4. IDEA-01: N_eff Gating (17/20) — constructive 方法
  5. IDEA-02: Clipping = Abstention (17/20) — 简洁重新解释
  6. IDEA-08: RC Curve Transport (16/20) — 诊断工具
- 淘汰 4 个 ideas (IDEA-05/06/07: 15/20 未进 Top 6; IDEA-10: 12/20 临界)
- **Auto-decision**: 对全部 6 个 filtered ideas 在 Phase 3 进行筛选

## [2026-03-20] Phase 3 Complete: Idea Screening
- 对 6 个 ideas 进行了三模块深度筛选 (Novelty + ICML Venue Simulation + Strategic Fit)
- 排名:
  1. IDEA-02: Clipping = Abstention — Composite **7.6** — PROCEED
  2. IDEA-09: Exchangeability by Trimming — Composite **7.0** — PROCEED
  3. IDEA-04: Score Sufficiency — Composite **6.0** — CAUTION
  4. IDEA-03: Phase Transition — Composite **6.0** — CAUTION
  5. IDEA-08: RC Curve Transport — Composite **6.0** — CAUTION
  6. IDEA-01: N_eff Gating — Composite **5.7** — CAUTION ⚠️ 新颖性风险 (RLCP/Localized CP 重叠)
- PROCEED: 2 | CAUTION: 4 | ABANDON: 0
- ⚠️ 关键发现：IDEA-01 新颖性从 Phase 2 的 LIKELY NOVEL 下降到 5.0/10，因 RLCP (2025) 重叠
- **Auto-decision**: 对 top 2 ideas (IDEA-02, IDEA-09) 在 Phase 4 进行精炼

## [2026-03-20] Phase 4 Complete: Idea Refinement
- 将 IDEA-02 (Clipping=Abstention) 和 IDEA-09 (Distribution Repair) 合并为一篇论文
- 经过 3 轮外部 LLM 评审迭代精炼
- Idea 1: "Selective Validity via Accepted-Target Reweighting" — Score 7.8/10, Verdict: REVISE, Rounds: 3/3
- ⚠️ 达到 MAX_ROUNDS (3) 未达 threshold (9/10)。使用 best-scoring 版本。
- 关键演化:
  - Round 1 (5.0→RETHINK): 识别到 IPM-on-X ≠ coverage 的致命问题，collapse to Part A dominant
  - Round 2 (7.4→REVISE): 加入 rearrangement proof for optimality，estimator-agnostic plug-in
  - Round 3 (7.8→REVISE): Measure-level TV reformulation，论文结构基本成熟
- 最终论文结构: Thm 1 (exact selective validity) + Thm 2 (optimality of threshold sets) + Thm 3 (plug-in guarantee)
- **Auto-decision**: 进入 Phase 5 生成最终报告

