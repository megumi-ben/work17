# Pipeline Log: 评测器的不确定性建模与风险控制（Uncertainty-aware LLM Evaluation）

**方向**: 评测器的不确定性建模与风险控制（Uncertainty-aware LLM Evaluation）
**目标会议**: ICML
**启动时间**: 2026-03-19T16:00:00Z

---

## [2026-03-19T16:12:00Z] Phase 1 Complete: Literature Survey
- 检索到 28 篇论文，识别出 10 个研究缺口
- 主要主题：
  1. Conformal Prediction 在 LLM 评测中的应用（6 篇）
  2. LLM Judge 的不确定性量化方法（6 篇）
  3. 统计纠偏与带噪评测的推断框架（4 篇）
  4. 选择性评测与弃权机制（3 篇）
  5. Judge 可靠性诊断与度量（8 篇）
  6. LLM 不确定性估计基础理论（3 篇）
- Gap matrix 已写入 outputs/LANDSCAPE.md
- HIGH 置信度缺口：条件覆盖保证缺失 (G1)、多轮评测不确定性传播 (G2)、异质性偏差纠偏 (G3)
- **自动决策**: 进入 Phase 2（Idea Generation），使用全部已识别缺口

## [2026-03-19T16:28:00Z] Phase 2 Complete: Idea Generation
- 通过 GPT-5.4 (xhigh reasoning) 生成 10 个 ideas
- 经 He 四维打分 (阈值 12/20) 过滤至 6 个存活
- 存活 ideas（按 He 综合分排序）:
  1. IDEA-05: Conformal Critique Sets for Open-Ended Generation Evaluation (17/20, HIGH risk)
  2. IDEA-08: Anytime-Calibrated LLM Judges Under Prompt and Model Drift (17/20, MEDIUM risk)
  3. IDEA-02: Turnwise Risk Budgets for Multi-Turn LLM Evaluation (16/20, HIGH risk)
  4. IDEA-04: When More Judges Hurt: Correlation-Aware Aggregation (15/20, LOW risk)
  5. IDEA-06: Value-of-Information Control for Budgeted LLM Evaluation (15/20, MEDIUM risk)
  6. IDEA-09: Counterfactual Decomposition of Judge Uncertainty (15/20, MEDIUM risk)
- 淘汰: IDEA-01 (14/20), IDEA-07 (14/20, A+B stitching), IDEA-03 (13/20, overly trendy), IDEA-10 (12/20, A+B stitching)
- **自动决策**: Phase 3 筛选全部 6 个存活 ideas，目标会议 ICML

## [2026-03-19T16:45:00Z] Phase 3 Complete: Idea Screening
- 对 6 个 ideas 进行 ICML 三模块筛选（新颖性 + 审稿人模拟 + 战略适配）
- 排名（按 composite score）:
  1. IDEA-06: VOI Control for Budgeted Evaluation — **7.8** — PROCEED
  2. IDEA-08: Anytime-Calibrated Judges Under Drift — **7.7** — PROCEED
  3. IDEA-04: When More Judges Hurt — **7.1** — PROCEED
  4. IDEA-05: Conformal Critique Sets — **6.4** — PROCEED WITH CAUTION
  5. IDEA-09: Counterfactual Decomposition — **5.6** — PROCEED WITH CAUTION
  6. IDEA-02: Turnwise Risk Budgets — **5.2** — PROCEED WITH CAUTION
- PROCEED: 3 个, PROCEED WITH CAUTION: 3 个, ABANDON: 0 个
- 关键发现: idea-gen 阶段 rank 1 (IDEA-05) 降至 screening 后 rank 4——新颖度高不等于 venue 适配好
- **自动决策**: Phase 4 精炼 top 2 ideas (IDEA-06, IDEA-08)

## [2026-03-19T17:15:00Z] Phase 4 Complete: Idea Refinement
- 精炼 2 个 ideas，各 3 轮迭代
- **IDEA-06 (VOI Control)** — Score 7.4/10, Verdict: REVISE, Rounds: 3/3
  - 关键升级: 5 行动→3 行动; 错误凸性论证→adaptive submodularity; Platt β_0 + conformal stop
  - 剩余弱点: Bayes error 的 adaptive submodularity 需更严格证明
- **IDEA-08 (CalibWatch)** — Score 8.0/10, Verdict: REVISE, Rounds: 3/3
  - 关键升级: mean residual→witness-based partition-calibration e-process; 加 minimax delay lower bound; 聚焦贡献去掉 disagreement 选择性标注
  - 剩余弱点: minimax lower bound 证明细节; feasibility (7B/8B 作主实验)
- ⚠️ 两个 idea 均未达到 READY (9/10) 门槛，但均有清晰的 venue-ready 路径
- **自动决策**: 进入 Phase 5 生成最终报告

