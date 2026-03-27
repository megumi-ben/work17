# Pipeline 自主决策日志

**研究方向**: 不确定性感知的 LLM-as-a-Judge / 自动评测：评测器的不确定性建模与风险控制（Uncertainty-aware LLM Evaluation）
**目标会议**: ICML
**启动时间**: 2026-03-18

---

## [2026-03-18] Phase 1 完成：文献调研
- 分析了 25 篇论文，识别了 10 个研究空白
- 数据来源：web (arXiv, Semantic Scholar, Google Scholar)；无本地论文/Zotero/Obsidian
- 主要主题：
  1. LLM-as-a-Judge 偏差与可靠性诊断（8 篇）
  2. 不确定性量化方法在 LLM 评测中的应用（8 篇）
  3. 选择性评测与人机协作升级（5 篇）
  4. 多 Judge 聚合与去偏（3 篇）
  5. Conformal Prediction 理论与 NLP 应用（3 篇）
- Gap matrix 已写入 outputs/LANDSCAPE.md
- 高置信度 gap：端到端不确定性传播(G1)、多维度联合UQ(G2)、Judge异质性+conformal(G3)、UQ根因归因(G5)、动态预算分配(G6)、UQ benchmark缺失(G10)
- **自主决策**: 继续进入 Phase 2（Idea 生成），携带所有已识别 gap

## [2026-03-18] Phase 2 完成：Idea 生成与筛选
- 通过 GPT-5.4 (xhigh reasoning) 生成了 10 个 ideas
- 经过可行性、新颖性、影响力、He 四维过滤后保留 6 个
- 排名结果：
  1. IDEA-01: Decision-Conformal Leaderboards (He 17/20, MEDIUM risk)
  2. IDEA-06: Regret-per-Dollar Evaluation (He 17/20, HIGH risk)
  3. IDEA-03: Hidden Heterogeneity + Conditional Coverage (He 16/20, HIGH risk)
  4. IDEA-05: Counterfactual Uncertainty Attribution (He 15/20, MEDIUM risk)
  5. IDEA-04: Decompose-or-Escalate (He 15/20, LOW risk)
  6. IDEA-10: JudgeUQ-Bench (He 15/20, LOW risk)
- 淘汰 4 个：IDEA-02 (copula A+B风险), IDEA-07 (持久性低), IDEA-08 (与Harness重叠), IDEA-09 (与SelectLLM重叠)
- **自主决策**: 对全部 6 个存活 ideas 进入 Phase 3 筛选

## [2026-03-18] Phase 3 完成：多维度筛选 (ICML)
- 三模块筛选：新颖性(GPT-5.4) + ICML审稿模拟(3审稿人+meta) + 战略匹配(5维度)
- 综合分排名 (novelty=0.25, venue=0.35, strategic=0.20, feasibility=0.20):
  1. IDEA-01: Decision-Conformal Leaderboards — 6.7 (PROCEED WITH CAUTION)
  2. IDEA-04: Decompose-or-Escalate — 6.7 (PROCEED WITH CAUTION)
  3. IDEA-05: Counterfactual Attribution — 6.5 (PROCEED WITH CAUTION)
  4. IDEA-03: Hidden Heterogeneity — 6.4 (PROCEED WITH CAUTION)
  5. IDEA-06: Regret-per-Dollar — 6.3 (PROCEED WITH CAUTION)
  6. IDEA-10: JudgeUQ-Bench — 6.3 (PROCEED WITH CAUTION)
- ICML 审稿模拟中 meta review 为 Weak Accept 的: IDEA-01, IDEA-03, IDEA-06
- 新颖性最高但会议分最低: IDEA-04, IDEA-05 (8/10新颖性但ICML理论要求下Weak Reject)
- **自主决策**: 选择 top 2 ideas 进入 Phase 4 精炼:
  - IDEA-01 (Decision-Conformal Leaderboards) — 综合最高 + 会议 meta Weak Accept
  - IDEA-03 (Hidden Heterogeneity) — 理论上限最高 + R3 给 Accept + 可与 IDEA-01 合并

## [2026-03-18] Phase 4 完成：Idea 精炼
- 精炼了 2 个 ideas (REFINE_TOP_N = 2)
- **IDEA-01: Decision-Conformal Leaderboards**
  - 轮数: 3/3 (MAX_ROUNDS)
  - 最终评分: 7.6/10，裁决: REVISE
  - 关键方法升级: (1) 三路分割解决 data-dependent B 问题 (2) Boundary margin nonconformity score (3) IRT 降为 ablation
  - 剩余弱点: certification predicate 需更精确对齐到 mean margin
  - 提案: refine-logs/FINAL_PROPOSAL.md
- **IDEA-03: Hidden Heterogeneity Breaks Conformal**
  - 轮数: 3/3 (MAX_ROUNDS)
  - 最终评分: 8.2/10，裁决: REVISE
  - 关键方法升级: (1) 具体化为 binary preference CP (2) 贡献收窄为 audit+repair (3) Within-judge test 避免 trivial 结论
  - 剩余弱点: within-judge effect 强度待验证
  - 提案: refine-logs/FINAL_PROPOSAL_IDEA03.md
- **自主决策**: 继续进入 Phase 5 生成最终报告

## [2026-03-18] Phase 5 完成：最终报告
- 最终报告已写入 outputs/IDEA_DISCOVERY_REPORT.md
- Pipeline 完成，全部 5 个 Phase 执行完毕
- 推荐 IDEA-03 (8.2/10) 为首选，IDEA-01 (7.6/10) 为备选

