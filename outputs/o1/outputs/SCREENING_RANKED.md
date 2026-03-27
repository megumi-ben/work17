# Screening Results: Ranked Ideas

**方向**: 评测器的不确定性建模与风险控制（Uncertainty-aware LLM Evaluation）
**会议**: ICML
**日期**: 2026-03-19
**筛选数量**: 6
**权重**: novelty=0.25, venue=0.35, strategic=0.20, feasibility=0.20

## 排名总表

| Rank | Idea | Novelty | Venue | Strategic | Feasibility | Composite | Recommendation |
|------|------|---------|-------|-----------|-------------|-----------|----------------|
| 1 | IDEA-06: VOI Control for Budgeted Evaluation | 8.0 | 8.0 | 7.8 | 7.0 | **7.8** | PROCEED |
| 2 | IDEA-08: Anytime-Calibrated Judges Under Drift | 8.0 | 7.3 | 7.6 | 8.0 | **7.7** | PROCEED |
| 3 | IDEA-04: When More Judges Hurt | 7.0 | 6.0 | 7.2 | 9.0 | **7.1** | PROCEED |
| 4 | IDEA-05: Conformal Critique Sets | 8.0 | 5.3 | 6.6 | 6.0 | **6.4** | PROCEED WITH CAUTION |
| 5 | IDEA-09: Counterfactual Decomposition | 7.0 | 3.3 | 6.4 | 7.0 | **5.6** | PROCEED WITH CAUTION |
| 6 | IDEA-02: Turnwise Risk Budgets | 7.0 | 3.7 | 6.0 | 5.0 | **5.2** | PROCEED WITH CAUTION |

## 逐 Idea 详细报告

### Rank 1: IDEA-06 — Value-of-Information Control for Budgeted LLM Evaluation — PROCEED

#### Module A: 新颖性
- **分数**: 8/10
- **关键差异化**: 将评测决策从二元（信任/升级）扩展到多行动（额外采样、额外 Judge、标准扩展、证据检索、人工升级），用 VOI 驱动约束停止策略。无直接先例。
- **最近似工作**: Trust or Escalate (ICLR 2025 Oral) — delta: 多行动预算控制 vs 二元弃权。
- **核心 claim 新颖性**:
  1. 多行动评测决策框架 — HIGH — 无直接先例
  2. VOI 驱动的约束停止策略 — HIGH — 决策论未在 LLM 评测中被形式化
  3. 每美元风险降低最大化 — MEDIUM — budget-aware reasoning 有相关工作但不在评测场景

#### Module B: ICML 审稿人模拟
- **R1 (Applied)**: Strong Accept — "最像能立刻改变评测基础设施的 idea，工业价值极高"
- **R2 (Empiricist)**: Weak Accept — "方向很对但 adaptive policy 评测比看起来难"
- **R3 (Theoretician)**: Accept — "做成 constrained optimal stopping / budgeted sequential decision 会非常 ICML"
- **Meta Review**: Accept — 三位 reviewer 都认可问题重要，分歧仅在 "深的决策理论 paper" vs "复杂但聪明的 controller"
- **Top 风险**: VOI 学习失真；adaptive policy 评测偏差；成本模型静态不现实

#### Module C: 战略适配
| 维度 | 分数 | 理由 |
|------|------|------|
| Longevity | 8/10 | 评测成本是持久问题，不随特定模型过时 |
| Roadmap | 9/10 | 自然扩展到 active evaluation、active testing、budgeted inference，3+ 篇论文路线清晰 |
| Application | 9/10 | 直接节省评测预算，工业界立即可用 |
| Execution Uniqueness | 6/10 | 需要决策理论 + 评测交叉背景 |
| Iteration | 7/10 | 模拟成本容易设计，快速迭代 |

---

### Rank 2: IDEA-08 — Anytime-Calibrated LLM Judges Under Prompt and Model Drift — PROCEED

#### Module A: 新颖性
- **分数**: 8/10
- **关键差异化**: 将 conformal martingale / e-process 引入 LLM Judge 校准的在线监控，检测非平稳性并自适应重校准。
- **最近似工作**: Meta FAIR (2025) 线性探针静态 UQ — delta: 在线随时有效性 vs 静态校准。Conformal martingale 用于概念漂移已有（ScienceDirect 2025），但不在 LLM Judge 场景。
- **核心 claim 新颖性**:
  1. LLM Judge 校准在模型/prompt 更新后断裂 — MEDIUM — 现象已被观察但未严格量化
  2. e-process 监控 Judge 校准残差 — HIGH — 首次应用于 Judge 场景
  3. 金丝雀标签驱动的自适应重校准 — HIGH — 无直接先例

#### Module B: ICML 审稿人模拟
- **R1 (Applied)**: Accept — "最像真实生产问题的一篇"
- **R2 (Empiricist)**: Weak Accept — "在线 setting 好但担心伪 drift benchmark"
- **R3 (Theoretician)**: Accept — "e-process / conformal martingale 理论锚点最自然"
- **Meta Review**: Accept — R1/R3 认为"真问题 + 真理论工具"；R2 要求真实 drift 序列
- **Top 风险**: drift benchmark 过假；canary selection bias；自适应重校准后 validity 证明断裂

#### Module C: 战略适配
| 维度 | 分数 | 理由 |
|------|------|------|
| Longevity | 9/10 | 模型会一直更新，此问题永不消失 |
| Roadmap | 7/10 | 可扩展到多种 drift 类型和重校准策略 |
| Application | 9/10 | 生产系统直接需要在线校准监控 |
| Execution Uniqueness | 6/10 | 需要 e-process 理论和真实 drift 数据 |
| Iteration | 7/10 | 可用历史版本日志快速实验 |

---

### Rank 3: IDEA-04 — When More Judges Hurt: Correlation-Aware Aggregation — PROCEED

#### Module A: 新颖性
- **分数**: 7/10
- **关键差异化**: 从经验观察（"相关误差让集成变差"）提升为形式化理论（相变边界 + 逆残差协方差加权）。
- **最近似工作**: "Correlated Errors in LLMs" (2025) 和 "Consensus is Not Verification" (2026) 提供经验观察但无理论分析。LLM-as-a-Fuser (2025) 做融合架构但无负迁移理论。
- **核心 claim 新颖性**:
  1. Judge 集成的负迁移相变边界 — HIGH — 理论首次形式化
  2. 逆残差协方差加权 — MEDIUM — 统计学中已有但未用于 Judge 聚合
  3. 共享预训练导致系统性盲点 — MEDIUM — 经验已知但缺理论支撑

#### Module B: ICML 审稿人模拟
- **R1 (Applied)**: Weak Accept — "直接挑战错误但常见的实践"
- **R2 (Empiricist)**: Weak Reject — "容易挑 judge 组合讲故事"
- **R3 (Theoretician)**: Accept — "六个里最像 ICML 理论 paper 的候选"
- **Meta Review**: Weak Accept — R3 认为理论上限高；R2 担心挑案例
- **Top 风险**: theorem 过于 toy；协方差估计不稳；实际 gains 只比强 baseline 高一点

#### Module C: 战略适配
| 维度 | 分数 | 理由 |
|------|------|------|
| Longevity | 8/10 | 集成是基本问题，不限于 LLM Judge |
| Roadmap | 7/10 | 理论可推广到 correlated experts 更广领域 |
| Application | 8/10 | 直接改进现有集成实践 |
| Execution Uniqueness | 5/10 | 标准统计理论工作，大实验室可做 |
| Iteration | 8/10 | 实验快，主要是矩阵计算 |

---

### Rank 4: IDEA-05 — Conformal Critique Sets for Open-Ended Generation Evaluation — PROCEED WITH CAUTION

#### Module A: 新颖性
- **分数**: 8/10
- **关键差异化**: 将 CP 目标从标量分数扩展到结构化缺陷集合，在 multi-label 空间上构造 conformal 预测集。
- **最近似工作**: Sheng et al. (EMNLP 2025) CP 做评分区间 — delta: 缺陷集 vs 分数区间。Conformal Language Modeling (ICLR 2024) 做 token 级 CP — delta: 评测缺陷 vs 生成 token。
- **核心 claim 新颖性**:
  1. 缺陷分类法上的 conformal 预测集 — HIGH — 首次提出
  2. 最小 critique 集的 coverage 保证 — HIGH — 新统计对象
  3. 评测从标量到结构化的范式转移 — MEDIUM — 概念层面新但技术可能归结为 multi-label CP

#### Module B: ICML 审稿人模拟
- **R1 (Applied)**: Weak Accept — "输出可操作，有产品价值"
- **R2 (Empiricist)**: Weak Reject — "不相信真实缺陷集有足够稳定的 ground truth"
- **R3 (Theoretician)**: Weak Accept — "formulation 新，统计对象更贴近决策"
- **Meta Review**: Weak Accept — 分歧在于"新统计对象"还是"multi-label CP 换壳"
- **Top 风险**: taxonomy 主观不可迁移；set 太大失去实用性；被归类为 "multi-label CP + LLM wrapper"

#### Module C: 战略适配
| 维度 | 分数 | 理由 |
|------|------|------|
| Longevity | 8/10 | 生成评测是基本问题 |
| Roadmap | 8/10 | 扩展到不同 taxonomy、不同任务、downstream remediation |
| Application | 7/10 | audit、triage、model debugging |
| Execution Uniqueness | 5/10 | 需要 CP + 评测两方面专长 |
| Iteration | 5/10 | 需要 human defect annotations，迭代较慢 |

**⚠️ 关键弱点需解决**: 必须证明非 "multi-label CP 的简单变体"，需要非平凡的 structured coverage/minimality 理论结果。

---

### Rank 5: IDEA-09 — Counterfactual Decomposition of Judge Uncertainty — PROCEED WITH CAUTION

#### Module A: 新颖性
- **分数**: 7/10
- **关键差异化**: 通过定向干预（而非统计相关）归因不确定性来源。
- **最近似工作**: "Uncertainty Profiles for LLMs" (2025) 做 4 类来源统计分解 — delta: 干预式 vs 统计式。"Decomposing Uncertainty through Input Clarification Ensembling" (2023) 用澄清问题 — delta: 评测特定的三类干预。
- **核心 claim 新颖性**:
  1. 评测不确定性的干预式归因 — MEDIUM — 类似思路在一般 UQ 中存在
  2. 三类干预设计（释义/标准/证据）— HIGH — 评测特定设计
  3. 操作性分解指导改进 — MEDIUM — 与诊断文献有重叠

#### Module B: ICML 审稿人模拟
- **R1 (Applied)**: Weak Reject — "有用但不确定跨过 ICML 方法论门槛"
- **R2 (Empiricist)**: Reject — "intervention artifacts 会反噬，方差分解对噪声敏感"
- **R3 (Theoretician)**: Reject — "最大问题是 identification，没有 SCM 分解非唯一"
- **Meta Review**: Reject — R1 认可操作价值但 R2/R3 认为缺可识别性
- **适合级别**: EMNLP Findings / TMLR / evaluation workshop

#### Module C: 战略适配
| 维度 | 分数 | 理由 |
|------|------|------|
| Longevity | 7/10 | 可解释性是持久需求 |
| Roadmap | 5/10 | 后续扩展路线不太清晰 |
| Application | 7/10 | 指导评测系统改进 |
| Execution Uniqueness | 6/10 | 干预设计有一定独特性 |
| Iteration | 7/10 | 小规模实验快速 |

**⚠️ ICML 投稿前必须补充**: formal causal model + partial identification 结果。否则建议投 EMNLP。

---

### Rank 6: IDEA-02 — Turnwise Risk Budgets for Multi-Turn LLM Evaluation — PROCEED WITH CAUTION

#### Module A: 新颖性
- **分数**: 7/10
- **关键差异化**: 首次将粒子滤波 + DP 的序贯决策框架引入多轮对话评测的轮次级风险分配。
- **最近似工作**: Trust or Escalate (ICLR 2025) 单次弃权 — delta: 序贯传播。"Uncertainty Propagation on LLM Agent" (ACL 2025) 做 agent 不确定性传播但非评测视角。
- **核心 claim 新颖性**:
  1. 对话质量的潜在状态序列建模 — MEDIUM — 建模选择多但验证难
  2. 粒子滤波传播评测不确定性 — HIGH — 首次在评测场景中
  3. DP 最优抽检分配 — MEDIUM — 控制论成熟工具的应用

#### Module B: ICML 审稿人模拟
- **R1 (Applied)**: Weak Reject — "直觉对但 PF+DP 方案偏重"
- **R2 (Empiricist)**: Reject — "latent state 不可验证"
- **R3 (Theoretician)**: Weak Reject — "state-space model 不等于理论"
- **Meta Review**: Reject — 建模假设增长快于洞见
- **适合级别**: ACL/EMNLP main 边缘，Findings 更稳；如果 sequential theory 做硬可投 AISTATS

#### Module C: 战略适配
| 维度 | 分数 | 理由 |
|------|------|------|
| Longevity | 8/10 | 多轮 Agent 评测是增长领域 |
| Roadmap | 6/10 | 可扩展但方向窄 |
| Application | 7/10 | Agent 评测系统 |
| Execution Uniqueness | 5/10 | 需要 turn-level 标注 |
| Iteration | 4/10 | 需要大量标注和复杂建模，迭代慢 |

**⚠️ 建议路径调整**: 简化建模（去掉粒子滤波，用更轻量的序贯方法），聚焦"简单 heuristic 为什么不够"的实证证明。

---

## 后续步骤

### PROCEED ideas (前 3 名):
1. **IDEA-06 (VOI Control)** 和 **IDEA-08 (Anytime-Calibrated)** → 运行 `/idea-refine` 进行详细精炼
2. **IDEA-04 (Correlation-Aware)** → 优先确保理论质量（非 toy theorem），然后精炼

### PROCEED WITH CAUTION ideas:
- **IDEA-05**: 补充 structured coverage 理论以区分于 multi-label CP 后可重新评估
- **IDEA-09**: 补充 formal causal model 后考虑投 EMNLP
- **IDEA-02**: 简化建模后考虑投 ACL/EMNLP 或 AISTATS
