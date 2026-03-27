# Pipeline Log

**方向**: 机器遗忘中的"低成本遗忘质量评估"：机器遗忘的代理评测与快速诊断（Cheap Diagnostics for Machine Unlearning）
**目标会议**: ICML
**启动时间**: 2026-03-19T15:00:00Z

---

## [2026-03-19T15:15:00Z] Phase 1 Complete: Literature Survey
- 分析了 25 篇论文，识别了 11 个研究空白
- 主要主题：
  1. 评测基准与统一框架（MUSE, OpenUnlearning, KLoM）
  2. 评估指标设计与可靠性分析（conformal prediction, CUD, G-effect）
  3. 遗忘验证与审计（backdoor验证, IAM, 对抗脆弱性）
- Gap矩阵已写入 outputs/LANDSCAPE.md
- **自动决策**: 进入 Phase 2（Idea Generation），携带全部 11 个已识别空白

## [2026-03-19T15:35:00Z] Phase 2 Complete: Idea Generation
- 通过 gpt-5.4 (xhigh reasoning) 生成了 10 个 ideas
- He filter (threshold 12/20) 后保留 10/10（全部通过）
- Top ideas（按 He composite score 排序）:
  1. IDEA-04: Counterfactual Basin Stability (17/20) — HIGH risk
  2. IDEA-06: The Metric Jury (17/20) — LOW risk
  3. IDEA-08: Fisher Residuals as Leak Detectors (16/20) — LOW risk
  4. IDEA-07: Stage-Resolved Diagnostics (16/20) — HIGH risk
  5. IDEA-09: Minimax Proxy Certificates (16/20) — HIGH risk
  6. IDEA-01: Residual Dependency Graphs (15/20) — LOW risk
- **自动决策**: Phase 3 筛选全部 6 个 surviving ideas（venue: ICML）

## [2026-03-19T16:00:00Z] Phase 3 Complete: Idea Screening
- 筛选了 6 个 ideas（venue: ICML）
- 三模块评估：Novelty (gpt-5.4 交叉验证) + Venue Simulation (3 审稿人 + meta review) + Strategic Fit
- **关键发现**: IDEA-04 (Counterfactual Basin Stability) 与 benign relearning attack 文献重叠 80-90%，从 #1 跌至 ABANDON
- Ranking:
  1. IDEA-09: Minimax Proxy Certificates — Composite 7.2 — **PROCEED**
  2. IDEA-06: The Metric Jury — Composite 7.2 — **PROCEED**
  3. IDEA-01: Residual Dependency Graphs — Composite 5.7 — PROCEED WITH CAUTION
  4. IDEA-07: Stage-Resolved Diagnostics — Composite 5.2 — PROCEED WITH CAUTION
  5. IDEA-08: Fisher Residuals — Composite 5.0 — PROCEED WITH CAUTION
  6. IDEA-04: Counterfactual Basin Stability — Composite 4.2 — ABANDON
- Recommendations: PROCEED 2个, CAUTION 3个, ABANDON 1个
- **自动决策**: 精炼 top 2 ideas (IDEA-09, IDEA-06) in Phase 4

## [2026-03-19T16:45:00Z] Phase 4 Complete: Idea Refinement
- 精炼了 2 个 ideas
- IDEA-09 (Minimax Proxy Certificates): Score 5.5→7.4→7.9/10, Verdict: REVISE (near READY), Rounds: 3/3
  - 关键升级: 理论缩窄到 LoRA 模型；证书降级为 restricted witness；引入 adapter-space Fisher subspace discrepancy
  - 剩余问题: 定理维度 bookkeeping 最后一步
- IDEA-06 (The Metric Jury): Score 6.5→7.9/10, Verdict: REVISE (borderline accept), Rounds: 2/3
  - 关键升级: 偏序替代全序；指标族内排名；负控制验证；预测迁移作为核心验证
  - 剩余问题: 重训练 anchor 的 oracle-free 声称需谨慎表述
- **自动决策**: 进入 Phase 5 生成最终报告

## [2026-03-19T17:00:00Z] Phase 5 Complete: Final Report
- 最终报告已写入 outputs/IDEA_DISCOVERY_REPORT.md
- Pipeline 全部完成
- **最终推荐**:
  1. IDEA-09 Minimax Proxy Certificates (7.9/10) — 理论突破路线
  2. IDEA-06 The Metric Jury (7.9/10) — 稳健实证路线
- **建议策略**: 两个 idea 可并行推进，IDEA-06 先出结果（6-8周），IDEA-09 理论打磨后出结果（8-10周）

