# Screening Report

**方向**: 评测器的不确定性建模与风险控制（Uncertainty-aware LLM Evaluation）
**会议**: ICML
**日期**: 2026-03-19
**筛选数量**: 6
**权重**: novelty=0.25, venue=0.35, strategic=0.20, feasibility=0.20
**审稿模型**: gpt-5.4 (xhigh reasoning)

## Executive Summary

对 6 个候选 idea 进行了三模块筛选（新颖性验证 + ICML 审稿人模拟 + 战略适配评估）。结果呈现清晰的三层分化：

**第一梯队（PROCEED, composite ≥ 7.0）**: IDEA-06 (VOI Control, 7.8) 和 IDEA-08 (Anytime-Calibrated, 7.7) 获得最高综合评分，三位模拟审稿人均给出正面评价。IDEA-04 (Correlation-Aware, 7.1) 凭借理论贡献也达到 PROCEED 阈值。这三个 idea 预计在 ICML 审稿中有竞争力。

**第二梯队（PROCEED WITH CAUTION, 5.0-6.9）**: IDEA-05 (Conformal Critique Sets, 6.4) 新颖度最高但 venue 适配偏低——审稿人担心其与 multi-label CP 的区分度。需要补充非平凡的 structured coverage 理论。IDEA-09 和 IDEA-02 在 venue 模拟中获得 Reject，更适合 EMNLP/ACL 投稿。

**关键发现**: ICML 审稿人最看重的是理论锚点 + 实际部署价值的结合。纯 diagnostic 或纯 empirical 的 idea（如 IDEA-09, IDEA-02）在 ICML 中挣扎。将 idea-gen 阶段的 rank 1 (IDEA-05) 降至 screening 后的 rank 4，说明新颖度高不等于 venue 适配好——ICML 对理论严谨性的要求使得某些高创意 idea 需要额外的理论补强。

## 逐 Idea 详细报告

### IDEA-06: Value-of-Information Control for Budgeted LLM Evaluation — PROCEED

#### Module A: 新颖性评估
- **分数**: 8/10
- **推荐**: PROCEED
- **核心 Claims**:
  1. 多行动评测决策框架（额外采样/额外 Judge/标准扩展/证据检索/人工升级）— Novelty: HIGH — 无直接先例
  2. VOI 驱动的约束停止策略 — Novelty: HIGH — 决策论未在 LLM 评测中形式化
  3. 每美元最大风险降低 — Novelty: MEDIUM — budget-aware reasoning 有相关工作但不在评测场景
- **最近似先验工作**:

| Paper | Year | Venue | 重叠度 | 关键差异 |
|-------|------|-------|--------|---------|
| Trust or Escalate | 2025 | ICLR (Oral) | 中 | 二元信任/升级 vs 多行动预算控制 |
| Budget-Aware Evaluation of LLM Reasoning | 2024 | EMNLP | 低 | 聚焦推理策略比较 vs 评测资源分配 |
| Bayesian Evaluation of LLM Behavior | 2025 | arXiv | 低 | 序贯设计 vs 多行动 VOI |

- **定位建议**: 强调"统一决策理论框架"而非"又一个评测优化"，突出约束停止策略的最优性/近最优性保证。

#### Module B: ICML 审稿人模拟
**R1 (Applied Researcher)** — 校准: Tier 1 — Verdict: **Strong Accept**
- Strengths: (1) 统一多种评测行动到单一决策框架，极符合真实预算管理；(2) 目标函数直接对准每美元风险降低，工业价值极高。
- Weaknesses: (1) 成本模型可能高度产品化难以泛化；(2) VOI 估计漂移时整个 policy 会做错事；(3) 系统整合复杂度不低。
- "怎样给 Accept": 在真实或强仿真 workload 上给出显著 cost reduction 且风险不升。

**R2 (Empiricist)** — 校准: Tier 2 — Verdict: **Weak Accept**
- Strengths: (1) 容易画 cost-quality frontier；(2) 多动作设置比二元框架丰富。
- Weaknesses: (1) off-policy evaluation 容易出偏；(2) action space 大时 ablation 不做深像黑箱；(3) baseline 只放简单规则会"赢得不体面"。
- "怎样给 Accept": 严格 policy evaluation + 每个 action 的必要性证明。

**R3 (Theoretician)** — 校准: Tier 2 — Verdict: **Accept**
- Strengths: (1) decision-theoretic spine 强；(2) 问题可推广到主动评测和 budgeted inference。
- Weaknesses: (1) 若 VOI 只是 learned heuristic 理论含金量下降；(2) 风险约束在 learned posterior 下保证困难。
- "怎样给 Accept": 明确的约束满足保证或近最优策略结构。

**Meta Review**: 三位 reviewer 都认可问题重要。分歧仅在于成为"深决策理论 paper"还是"聪明的 controller"。**最终裁决: Accept**。冲击 Best Paper 需要通用 budgeted evaluation theory + 近最优/后悔界 + 多任务稳定优势。

#### Module C: 战略适配评估
- **战略分数**: 7.8/10
- Longevity: 8/10 — 评测成本是持久问题
- Roadmap: 9/10 — 自然扩展到 active evaluation/testing/inference
- Application: 9/10 — 直接节省预算
- Execution Uniqueness: 6/10 — 需决策理论+评测交叉背景
- Iteration: 7/10 — 模拟成本快速迭代

#### Composite Score
| Component | Score | Weight | Weighted |
|-----------|-------|--------|----------|
| Novelty | 8.0 | 0.25 | 2.00 |
| Venue | 8.0 | 0.35 | 2.80 |
| Strategic | 7.8 | 0.20 | 1.56 |
| Feasibility | 7.0 | 0.20 | 1.40 |
| **Composite** | | | **7.76** |

**Recommendation**: **PROCEED** → 运行 `/idea-refine`

---

### IDEA-08: Anytime-Calibrated LLM Judges Under Prompt and Model Drift — PROCEED

#### Module A: 新颖性评估
- **分数**: 8/10
- **推荐**: PROCEED
- **核心 Claims**:
  1. LLM Judge 校准在模型/prompt 更新后断裂 — Novelty: MEDIUM — 现象已观察但未严格量化
  2. e-process 监控 Judge 校准残差 — Novelty: HIGH — 首次用于 Judge 场景
  3. 金丝雀标签驱动自适应重校准 — Novelty: HIGH — 无直接先例
- **最近似先验工作**:

| Paper | Year | Venue | 重叠度 | 关键差异 |
|-------|------|-------|--------|---------|
| Calibrating LLM Judges (Meta FAIR) | 2025 | arXiv | 中 | 静态线性探针 vs 在线 e-process |
| Semi-supervised concept drift (conformal martingale) | 2025 | J. Process Control | 低 | 工业过程 vs LLM Judge |
| GPT-4o drift detection report | 2025 | blog | 低 | 观察性报告 vs 理论框架 |

- **定位建议**: 突出 anytime validity 的 ICML 理论味道，用真实模型更新日志作为实证。

#### Module B: ICML 审稿人模拟
**R1**: Accept — "最像真实生产问题"
**R2**: Weak Accept — "在线 setting 好但担心伪 drift benchmark"
**R3**: Accept — "e-process 理论锚点最自然"
**Meta Review**: **Accept** — 真问题 + 真理论工具的好组合

#### Module C: 战略适配评估
- **战略分数**: 7.6/10
- Longevity 9, Roadmap 7, Application 9, Uniqueness 6, Iteration 7

#### Composite Score
| Component | Score | Weight | Weighted |
|-----------|-------|--------|----------|
| Novelty | 8.0 | 0.25 | 2.00 |
| Venue | 7.3 | 0.35 | 2.56 |
| Strategic | 7.6 | 0.20 | 1.52 |
| Feasibility | 8.0 | 0.20 | 1.60 |
| **Composite** | | | **7.68** |

**Recommendation**: **PROCEED** → 运行 `/idea-refine`

---

### IDEA-04: When More Judges Hurt: Correlation-Aware Aggregation — PROCEED

#### Module A: 新颖性评估
- **分数**: 7/10
- **推荐**: PROCEED WITH CAUTION — 经验观察已有，需确保理论贡献足够硬
- **核心 Claims**: 相变边界理论 (HIGH), 逆残差协方差加权 (MEDIUM), 共享预训练盲点 (MEDIUM)
- **最近似先验**: "Correlated Errors in LLMs" (2025), "Consensus is Not Verification" (2026)

#### Module B: ICML 审稿人模拟
**R1**: Weak Accept — **R2**: Weak Reject — **R3**: Accept
**Meta Review**: **Weak Accept** — R3 看好理论潜力

#### Module C: 战略适配评估
- **战略分数**: 7.2/10
- Longevity 8, Roadmap 7, Application 8, Uniqueness 5, Iteration 8

#### Composite Score: **7.09** → **PROCEED**

---

### IDEA-05: Conformal Critique Sets — PROCEED WITH CAUTION (Composite: 6.38)
### IDEA-09: Counterfactual Decomposition — PROCEED WITH CAUTION (Composite: 5.59)
### IDEA-02: Turnwise Risk Budgets — PROCEED WITH CAUTION (Composite: 5.25)

（详见 `outputs/SCREENING_RANKED.md` 中的完整报告）
