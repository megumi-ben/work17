# Screening Results: Ranked Ideas

**Direction**: 推理深度与事实准确度的拮抗关系：多步推理中的幻觉级联放大效应
**Venue**: ICML
**Date**: 2026-03-19
**Ideas screened**: 6
**Composite weights**: novelty=0.25, venue=0.35, strategic=0.20, feasibility=0.20

## Rankings

| Rank | Idea | Novelty | Venue Score | Strategic | Feasibility | Composite | Recommendation |
|------|------|---------|-------------|-----------|-------------|-----------|----------------|
| 1 | IDEA-11: Reasoning Depth as Distribution Shift | 8.5 | 7.3 | 7.4 | 6.0 | **7.4** | PROCEED |
| 2 | IDEA-01: Hallucination Percolation in CoT Graphs | 7.0 | 6.0 | 7.4 | 7.0 | **6.7** | PROCEED WITH CAUTION |
| 3 | IDEA-06: Optimal Stopping for Reasoning under Factual Risk | 6.5 | 5.3 | 7.4 | 7.0 | **6.4** | PROCEED WITH CAUTION |
| 4 | IDEA-09: Sparse Verification Is Enough | 6.5 | 5.3 | 7.0 | 7.0 | **6.3** | PROCEED WITH CAUTION |
| 5 | IDEA-05: Counterfactual Step Editing | 5.5 | 3.3 | 6.6 | 9.0 | **5.7** | PROCEED WITH CAUTION |
| 6 | IDEA-02: Factuality Margin / Knowledge Boundary | 4.5 | 3.3 | 6.2 | 8.0 | **5.1** | PROCEED WITH CAUTION |

## Detailed Per-Idea Reports

### Rank 1: IDEA-11 — Reasoning Depth as Distribution Shift — **PROCEED**

#### Module A: Novelty (8.5/10)
- **关键差异化因素**: 提出"解释层"创新——推理增强的额外幻觉源于中间状态的分布偏移而非推理本身。若成立，可统一解释 reasoning RL、长 CoT、知识任务失败三类现象
- 核心声明:
  - "额外幻觉来自中间状态分布偏移": **HIGH** — 无匹配工作
  - "用 pretraining support / retrieval support 衡量是否出界": **HIGH** — 新代理变量
  - "分布偏移解释替代优化不稳定性解释": **HIGH** — 根本性范式转换
- 最近相关: P06/FSPO (NeurIPS 2025) 归因优化不稳定; delta: 完全不同的归因机制

#### Module B: Venue Simulation (ICML) — Score 7.3/10
- **R1 (Applied)**: Weak Accept — 一旦成立可指导 support-aware guardrail，但需增加 intervention 证明实际降幻觉
- **R2 (Empiricist)**: Accept — 假设高度可证伪，可跨 SFT/RL/base 做系统实验。需 support-matched 控制实验
- **R3 (Theoretician)**: Accept — 第一性原理味道强，理论潜力高于多数 hallucination paper。警惕 vacuous theorem
- **Meta-review**: Accept。核心争议不是新不新，而是"support proxy 是否可信"
- **Best Paper 路径**: 证明 support-aware intervention 能把轨迹拉回高支持区且跨模型复现
- **Top 3 风险**: proxy 无效; difficulty confound; 无法触及真实 pretraining distribution

#### Module C: Strategic Fit (7.4/10)
| Dimension | Score | Justification |
|-----------|-------|---------------|
| Longevity | 9/10 | 基础机制问题，与架构演进无关，5 年内持续相关 |
| Roadmap Viability | 9/10 | Paper 1: 诊断; Paper 2: support-aware 训练; Paper 3: 理论框架 |
| Application Grounding | 7/10 | 指导训练策略但非直接部署工具 |
| Execution Uniqueness | 7/10 | 需独特分析视角和 pretraining 分布知识 |
| Iteration Readiness | 5/10 | 估计 pretraining support 较慢，每轮迭代数天 |

#### Composite Score
| Component | Score | Weight | Weighted |
|-----------|-------|--------|----------|
| Novelty | 8.5 | 0.25 | 2.13 |
| Venue | 7.3 | 0.35 | 2.56 |
| Strategic | 7.4 | 0.20 | 1.48 |
| Feasibility | 6.0 | 0.20 | 1.20 |
| **Composite** | | | **7.4** |

---

### Rank 2: IDEA-01 — Hallucination Percolation in CoT Graphs — **PROCEED WITH CAUTION**

#### Module A: Novelty (7.0/10)
- **关键差异化因素**: Percolation/phase transition 框架尚未应用于 CoT 幻觉。若能测到跨模型稳定的临界增益 g*，将比一般"error propagation"更像 ICML 理论 paper
- 核心声明:
  - "幻觉级联存在可测相变": **HIGH**
  - "branching/percolation 是合适抽象": **MEDIUM** — 风险: 可能只是漂亮类比
  - "g* 可作统一诊断量": **MEDIUM**
- 最近相关: P02 (ICML 2025) 超线性衰减; delta: 从"衰减律"到"可辨识阈值"

#### Module B: Venue Simulation (ICML) — Score 6.0/10
- **R1 (Applied)**: Weak Reject — 离实际控制太远
- **R2 (Empiricist)**: Weak Accept — 可做跨模型普适性检验，但需 falsification
- **R3 (Theoretician)**: Accept — 理论野心亮眼
- **Meta-review**: Weak Accept。核心争议: "机制发现还是漂亮拟合？"
- **Top 3 风险**: phase transition artifact; graph 抽象不自然; g* 不稳定

#### Module C: Strategic Fit (7.4/10)
| Dimension | Score | Justification |
|-----------|-------|---------------|
| Longevity | 9/10 | 基础理论框架，长期有效 |
| Roadmap Viability | 8/10 | Paper 1: 相变; Paper 2: 跨模型 universality; Paper 3: 控制应用 |
| Application Grounding | 6/10 | 主要是理论诊断工具 |
| Execution Uniqueness | 7/10 | 需统计物理/渗流理论跨学科背景 |
| Iteration Readiness | 7/10 | 1k 轨迹标注 1 周可完成 |

#### Composite Score
| Component | Score | Weight | Weighted |
|-----------|-------|--------|----------|
| Novelty | 7.0 | 0.25 | 1.75 |
| Venue | 6.0 | 0.35 | 2.10 |
| Strategic | 7.4 | 0.20 | 1.48 |
| Feasibility | 7.0 | 0.20 | 1.40 |
| **Composite** | | | **6.7** |

---

### Rank 3: IDEA-06 — Optimal Stopping for Reasoning under Factual Risk — **PROCEED WITH CAUTION**

#### Module A: Novelty (6.5/10)
- **关键差异化因素**: 显式把"多一步推理"视为有机会成本和事实风险的 action；差异在于规范性控制器 vs 描述性现象
- 核心声明:
  - "推理深度作为最优停止问题": **MEDIUM** — 有 early-exit/Overclocking 近邻
  - "contextual bandit / offline RL 学停止": **LOW** — 标准框架
  - "知识密集任务上优于固定深度": **MEDIUM**
- 最近相关: Overclocking (2506.07240), RCPD (2508.17627) 已做动态推理长度; delta: 显式 factual risk

#### Module B: Venue Simulation (ICML) — Score 5.3/10
- **R1 (Applied)**: Weak Accept — 部署价值明确
- **R2 (Empiricist)**: Weak Accept — baseline 清晰，需等算力严格对照
- **R3 (Theoretician)**: Weak Reject — 若只是 bandit 套壳深度不够
- **Meta-review**: Weak Accept。需 non-trivial stopping optimality/regret 结果
- **Top 3 风险**: reward misspecification; abstention confound; 对 benchmark 过拟合

#### Module C: Strategic Fit (7.4/10)
| Dimension | Score | Justification |
|-----------|-------|---------------|
| Longevity | 8/10 | 最优停止是普遍问题 |
| Roadmap Viability | 8/10 | Paper 1: 策略; Paper 2: 理论; Paper 3: 多智能体 |
| Application Grounding | 9/10 | 直接部署为推理控制器 |
| Execution Uniqueness | 5/10 | 标准 RL 框架，无独特优势 |
| Iteration Readiness | 7/10 | 开源模型可快速验证 |

#### Composite Score
| Component | Score | Weight | Weighted |
|-----------|-------|--------|----------|
| Novelty | 6.5 | 0.25 | 1.63 |
| Venue | 5.3 | 0.35 | 1.86 |
| Strategic | 7.4 | 0.20 | 1.48 |
| Feasibility | 7.0 | 0.20 | 1.40 |
| **Composite** | | | **6.4** |

---

### Rank 4: IDEA-09 — Sparse Verification Is Enough — **PROCEED WITH CAUTION**

#### Module A: Novelty (6.5/10)
- **关键差异化因素**: 从全步骤验证到 budgeted test-time selection；核心卖点是实用 Pareto
- 核心声明均为 **MEDIUM** — 选择性验证是 active verification 的自然延伸，但 hazard-based 选择是新的
- 最近相关: P08/FaithRL (2026) 做全量 step supervision; delta: budgeted inference-time

#### Module B: Venue Simulation (ICML) — Score 5.3/10
- **R1**: Weak Accept — compute 节省明确
- **R2**: Weak Accept — 需预算扫描曲线
- **R3**: Weak Reject — 缺理论保证
- **Meta-review**: Weak Accept。"工程价值强，理论够不够 ICML？"
- **Top 3 风险**: hazard label 噪声; 10-20% 不稳; 验证动作改变后续轨迹

#### Module C: Strategic Fit (7.0/10)
| Dimension | Score | Justification |
|-----------|-------|---------------|
| Longevity | 7/10 | 验证效率持久问题 |
| Roadmap Viability | 7/10 | hazard model → 理论保证 → online adaptation |
| Application Grounding | 9/10 | 直接降低推理成本 |
| Execution Uniqueness | 5/10 | 标准 active learning 框架 |
| Iteration Readiness | 7/10 | 可快速在已有数据上验证 |

#### Composite Score: **6.3**

---

### Rank 5: IDEA-05 — Counterfactual Step Editing — **PROCEED WITH CAUTION**

#### Module A: Novelty (5.5/10)
- 从 observational snowball 到 interventional diagnosis 是自然 follow-up，不像新范式
- **R1/R3**: Reject, **R2**: Weak Reject
- **Meta-review**: Reject for ICML。更适合 ACL/EMNLP Findings 或 TMLR
- **Venue Score**: 3.3/10
- **Strategic Score**: 6.6/10 (Iteration Readiness 9/10 是最大优势)
- **Composite**: **5.7**

---

### Rank 6: IDEA-02 — Factuality Margin / Knowledge Boundary — **PROCEED WITH CAUTION**

#### Module A: Novelty (4.5/10)
- EKBM, RACE, HARP 等已有大量重叠工作，被视为 A+B+C detector 组合
- **Meta-review**: Reject for ICML。更适合 ACL/EMNLP Findings 或 safety workshop
- **Venue Score**: 3.3/10
- **Strategic Score**: 6.2/10
- **Composite**: **5.1**

---

## GPT-5.4 独立推荐序

GPT-5.4 的 ICML 天花板排序: IDEA-11 > IDEA-01 > IDEA-06 ≈ IDEA-09 > IDEA-05 > IDEA-02
与综合排名高度一致。

## Next Steps

### For PROCEED ideas (IDEA-11):
- 立即运行 `/idea-refine` 进行深度精炼
- 核心需解决: pretraining support proxy 的可信度和 difficulty confound

### For PROCEED WITH CAUTION ideas (IDEA-01, 06, 09):
- IDEA-01: 需证明 percolation 不只是漂亮拟合——做 model comparison (percolation vs exponential vs logistic)
- IDEA-06: 需 non-trivial stopping theory，不能只是 bandit 套壳
- IDEA-09: 需理论保证或跨 verification backend 稳定性

### For lower-ranked ideas (IDEA-05, 02):
- IDEA-05 适合作为 ACL/EMNLP Findings 快速出版物（2-3 周）
- IDEA-02 需根本性重构才能达到 ICML 水平
