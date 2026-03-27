# Screening Report

**Direction**: 固定评测预算下非传递大语言模型评测器的极小极大赛制设计
**Venue**: ICML
**Date**: 2026-03-20
**Ideas screened**: 6
**Composite weights**: novelty=0.25, venue=0.35, strategic=0.20, feasibility=0.20
**⚠️ Codex MCP 不可用。Venue simulation 由 Claude 执行（self-review 模式），venue score 已乘 0.8× 惩罚系数。**

## Executive Summary

6 个 ideas 经过三模块多维筛选（新颖性评估、ICML 审稿人模拟、战略匹配评估），1 个获得 PROCEED 推荐，5 个获得 PROCEED WITH CAUTION。

**最高排名**: IDEA-06 (Swiss-vs-Arena, composite 7.2) — 兼具极高的实用价值和可行性，是本方向最佳入手点。**理论最强**: IDEA-01 (Minimax Tournament Design, composite 6.5) 和 IDEA-05 (Debiased Copeland, composite 6.8) — 二者理论深度最高，ICML 审稿人理论组高度认可。

**关键发现**: 理论型 ideas（IDEA-01, IDEA-04）在 ICML 审稿人理论组获得 Accept 评分，但应用组和实证组要求更多实验支撑。**最优策略**: 将 IDEA-06 (实证) + IDEA-05 (理论) 合并为一篇完整论文，或将 IDEA-01 (理论) + IDEA-06 (实证) 配对。

---

## Per-Idea Reports

### IDEA-06: Swiss-vs-Arena: Budget-Efficient Tournament Design for Pairwise LLM Evaluation — PROCEED

#### Module A: Novelty Assessment
- **Score**: 8.0/10
- **Recommendation**: PROCEED
- **Core Claims**:
  1. Swiss 赛制在 LLM pairwise judge 评测中比随机配对效率高 2-3 倍 — Novelty: HIGH — "LLM Swiss Round" (arXiv:2512.21010) 仅做多 benchmark 聚合，不涉及 pairwise judge 赛制
  2. Swiss 的配对规则在有位置偏差的 LLM judge 下会放大偏差 — Novelty: HIGH — 无人研究过赛制与 LLM judge 偏差的交互
  3. Debiased-Swiss 变体可同时保持效率并消除偏差 — Novelty: HIGH — 全新方法
- **Closest Prior Work**:

| Paper | Year | Venue | Overlap | Key Difference |
|-------|------|-------|---------|----------------|
| Sziklai et al. "Efficacy of Tournament Designs" | 2022 | C&OR | Swiss 赛制效率比较 | 他们假设无偏比较器；我们考虑有偏 LLM judge |
| "LLM Swiss Round" | 2025 | arXiv | Swiss+LLM 组合 | 他们做 benchmark 聚合（分数聚合）；我们做 pairwise judge 赛制 |
| P01 "Non-Transitivity in LLM Judge" | 2025 | ICML | 赛制改进 | 他们提出 round-robin+BT；我们研究 Swiss 并分析偏差放大效应 |

- **Key differentiator**: 首次将赛制设计理论系统引入 LLM pairwise evaluation 场景，并发现 Swiss 的偏差放大效应
- **Suggested positioning**: 不要定位为 "Swiss 用于 LLM 评测"（太 incremental），而是 "赛制-偏差交互效应：当比较器有偏时最优赛制会改变"

#### Module B: Venue Reviewer Simulation (ICML)
**⚠️ Claude self-review，0.8× 惩罚已应用**

**Reviewer 1 — The Applied Researcher:**
- **校准层级**: Tier 2 (Solid) — 实用价值极高但缺乏理论深度
- **Strengths**: (1) 直接可部署到 Chatbot Arena/AlpacaEval，潜在节省 50%+ 评测预算；(2) Debiased-Swiss 是一个新颖且实用的方法，位置交换策略有清晰的工程实现路径
- **Critical Weaknesses**: (1) 需要证明 Debiased-Swiss 的偏差消除在统计上是严格的，而非仅仅是启发式；(2) 仿真实验能否代表真实场景？LLM judge 的偏差结构可能比仿真模型更复杂
- **Verdict**: Accept (8)
- **"怎样给 Accept"**: 在真实 LLM judge 上做端到端实验（不仅仅是仿真），证明 Debiased-Swiss 在 3-4 个不同 LLM judge 上都有效

**Reviewer 2 — The Empiricist:**
- **校准层级**: Tier 2 (Solid) — 实验设计空间丰富
- **Strengths**: (1) 比较 5 种赛制 × 多种偏差注入水平 × 多种聚合器 → 实验矩阵丰富；(2) 使用 Chatbot Arena 公开数据作为 ground truth 排序，baseline 强
- **Critical Weaknesses**: (1) 偏差注入的校准至关重要——如果注入的偏差与真实 LLM judge 偏差结构不匹配，结论不可推广；(2) 需要多次 random seed 运行 + 置信区间
- **Verdict**: Accept (8)
- **"怎样给 Accept"**: 从真实 LLM judge (GPT-4, Claude) 的实验数据中估计偏差参数，而非人工设定

**Reviewer 3 — The Theoretician:**
- **校准层级**: Tier 2/3 边界 — 缺乏理论深度
- **Strengths**: (1) 偏差放大效应是一个有趣的观察，如果能理论分析为什么 Swiss 放大偏差（与赛制的信息集中度有关），会大幅提升论文质量
- **Critical Weaknesses**: (1) 纯实证比较赛制对 ICML 来说理论含量不足；(2) 缺乏对 Debiased-Swiss 效率损失的理论分析——去偏的代价是什么？(3) 为什么不直接分析 Swiss 比较图的谱间隙（连接 P24 的理论框架）？
- **Verdict**: Weak Reject (4)
- **"怎样给 Accept"**: 加入至少一个非显然的理论结果——例如证明 Debiased-Swiss 在某种噪声模型下是 asymptotically optimal

**Meta Review:**
- **核心争议**: R1/R2 vs R3。R1/R2 看重实用价值和实验设计，R3 要求更多理论深度。ICML 确实接受强实证工作，但加入理论分析会大幅提升竞争力。
- **最终裁决**: Weak Accept
- **建议**: 加入理论分析部分（例如 IDEA-08 的图拓扑分析作为子节），可冲击正式接收
- **Raw venue score**: (8+8+4)/3 = 6.67
- **Penalized venue score**: 6.67 × 0.8 = **5.3**

#### Module C: Strategic Fit Assessment
- **Strategic Score**: 7.6/10
- **Dimensions**:

| Dimension | Score | Justification |
|-----------|-------|---------------|
| Longevity | 7/10 | LLM 评测方法论将持续演化，赛制设计是其中持久的问题 |
| Roadmap Viability | 7/10 | Paper 1: 赛制比较。Paper 2: Debiased-Swiss 理论分析。Paper 3: 实际部署研究 |
| Application Grounding | 10/10 | 直接可部署到 Chatbot Arena / AlpacaEval，立即节省评测成本 |
| Execution Uniqueness | 5/10 | 仿真研究门槛不高，任何有数据访问权的团队可复制 |
| Iteration Readiness | 9/10 | 纯仿真实验，反馈循环以小时计 |

#### Composite Score
| Component | Score | Weight | Weighted |
|-----------|-------|--------|----------|
| Novelty | 8.0/10 | 0.25 | 2.00 |
| Venue | 5.3/10 | 0.35 | 1.86 |
| Strategic | 7.6/10 | 0.20 | 1.52 |
| Feasibility | 9.0/10 | 0.20 | 1.80 |
| **Composite** | | | **7.2** |

**Recommendation**: **PROCEED** — 最优的风险回报比；建议加入理论分析以提升 ICML 竞争力

---

### IDEA-05: Debiased Copeland: Minimax Ranking Under Systematically Biased LLM Comparisons — PROCEED WITH CAUTION

#### Module A: Novelty Assessment
- **Score**: 7.5/10
- **Recommendation**: PROCEED
- **Core Claims**:
  1. 位置偏差 δ 使 Copeland 极小极大误差退化 Θ(δ²·n) — Novelty: HIGH — 无人量化偏差对 Copeland 的理论影响
  2. 位置交换去偏恢复无偏速率，仅 2× 常数代价 — Novelty: MEDIUM — 位置交换技巧已知(P01, P03)，但极小极大最优性未证
  3. 2× 成本信息论不可避免 — Novelty: HIGH — 下界证明是全新的
- **Closest Prior Work**:

| Paper | Year | Venue | Overlap | Key Difference |
|-------|------|-------|---------|----------------|
| Shah & Wainwright | 2018 | JMLR | Copeland 极小极大分析 | 假设无系统偏差 |
| "Bias-aware ranking" | 2024 | DMKD | 偏差感知排名 | 关注群体公平偏差，非位置偏差；非极小极大框架 |
| P01 Non-Transitivity | 2025 | ICML | 使用位置交换 | 启发式使用，无理论最优性证明 |

- **Key differentiator**: 首次证明位置交换的极小极大最优性 + 2× 不可避免下界
- **Suggested positioning**: 定位为 "为 LLM 评测中广泛使用但未被理论验证的去偏实践提供信息论保障"

#### Module B: Venue Reviewer Simulation (ICML)

**Reviewer 1 — The Applied Researcher:**
- **校准层级**: Tier 1/2 — 理论有直接实践价值
- **Strengths**: (1) 2× 成本结论直接告诉工程师去偏的精确代价；(2) 可推广到长度偏差等其他可估计偏差
- **Critical Weaknesses**: (1) 需要验证理论预测（Θ(δ²·n) 退化）在真实 LLM judge 偏差幅度下的实际影响
- **Verdict**: Accept (8)
- **"怎样给 Accept"**: 在 Chatbot Arena 数据上实证验证理论预测

**Reviewer 2 — The Empiricist:**
- **校准层级**: Tier 2 — 需要实验验证
- **Strengths**: (1) 理论预测可直接通过仿真验证；(2) AlpacaEval 和 MT-Bench 提供了现成的实验平台
- **Critical Weaknesses**: (1) 位置偏差 δ 在实际中可能不是常数——它可能依赖于模型对的质量差距；(2) 需要验证 "先估偏差再去偏" 在有限样本下的表现
- **Verdict**: Weak Accept (6)

**Reviewer 3 — The Theoretician:**
- **校准层级**: Tier 2 — 干净的理论扩展，但可能被视为 incremental
- **Strengths**: (1) 极小极大最优性证明的技术路径清晰（扩展 Shah & Wainwright）；(2) 2× 不可避免性下界增加了理论深度
- **Critical Weaknesses**: (1) 从无偏到有偏 Copeland 的扩展，技术上可能是 "straightforward extension"；(2) 如果偏差不是常数而是依赖于比较对，理论框架需要大幅修改
- **Verdict**: Weak Accept (6)

**Meta Review:**
- **核心争议**: R1 看重实用价值给高分；R3 担心 incrementality。关键：如果 2× 下界的证明需要新的技术工具（而非简单套用 Fano 不等式），则 R3 会满意。
- **最终裁决**: Weak Accept
- **Raw venue score**: (8+6+6)/3 = 6.67
- **Penalized venue score**: 6.67 × 0.8 = **5.3**

#### Module C: Strategic Fit Assessment
- **Strategic Score**: 7.4/10

| Dimension | Score | Justification |
|-----------|-------|---------------|
| Longevity | 8/10 | 评测偏差是持久问题；去偏理论有长期价值 |
| Roadmap Viability | 8/10 | Paper 1: 位置偏差。Paper 2: 长度偏差。Paper 3: 多偏差联合去偏 |
| Application Grounding | 9/10 | 直接可部署到任何 LLM 评测管道 |
| Execution Uniqueness | 5/10 | 理论工具（Shah & Wainwright 框架）是标准的 |
| Iteration Readiness | 7/10 | 理论+快速仿真验证 |

#### Composite Score
| Component | Score | Weight | Weighted |
|-----------|-------|--------|----------|
| Novelty | 7.5/10 | 0.25 | 1.88 |
| Venue | 5.3/10 | 0.35 | 1.86 |
| Strategic | 7.4/10 | 0.20 | 1.48 |
| Feasibility | 8.0/10 | 0.20 | 1.60 |
| **Composite** | | | **6.8** |

**Recommendation**: **PROCEED WITH CAUTION** — 需确保 2× 下界证明使用非显然技术

---

### IDEA-01: Minimax Tournament Design for Biased Non-Transitive LLM Judges — PROCEED WITH CAUTION

#### Module A: Novelty Assessment
- **Score**: 8.0/10
- **Recommendation**: PROCEED
- **Core Claims**:
  1. 在非传递+有偏模型下推导赛制设计的极小极大下界 — Novelty: HIGH — 完全空白领域
  2. 非传递扰动使某些比较对的 Fisher 信息为负 — Novelty: HIGH — 全新理论发现
  3. 位置偏差与非传递性的交互效应不可分别处理 — Novelty: HIGH — 无先前工作

- **Key differentiator**: 唯一将极小极大排序理论、赛制设计和 LLM judge 偏差三个领域交叉的工作
- **Suggested positioning**: "将 LLM 评测问题形式化为一个新的统计决策理论问题，而非工程优化"

#### Module B: Venue Reviewer Simulation (ICML)

**Reviewer 1 — The Applied Researcher:**
- **Strengths**: (1) 解决真实问题（LLM 评测效率），动机清晰；(2) 自适应赛制算法有部署潜力
- **Critical Weaknesses**: (1) 16-20 周的理论工作量意味着可能无法在 deadline 前完成；(2) 算法是否可以高效实现？
- **Verdict**: Weak Accept (6)

**Reviewer 2 — The Empiricist:**
- **Strengths**: (1) 可通过仿真验证理论预测
- **Critical Weaknesses**: (1) 纯理论论文在 ICML 需要极高的技术水平来弥补缺乏实验；(2) 需要至少一组仿真实验展示理论预测的准确性
- **Verdict**: Weak Accept (6)

**Reviewer 3 — The Theoretician:**
- **Strengths**: (1) 第一性原理方法，从信息论基础建立理论；(2) "负信息" 比较对的发现是深刻的理论洞察；(3) 如果上下界匹配（tight bounds），这是 Tier 1 工作
- **Critical Weaknesses**: (1) 上下界是否能匹配？如果差距大于 polylog，贡献打折；(2) 低秩反对称扰动假设可能过于特殊——真实非传递性可能不满足低秩
- **Verdict**: Accept (8)

**Meta Review:**
- **核心争议**: R3 高度认可理论深度，R1/R2 要求实验。建议加入仿真验证部分。
- **最终裁决**: Weak Accept
- **Raw venue score**: (6+6+8)/3 = 6.67
- **Penalized venue score**: 6.67 × 0.8 = **5.3**
- **Top 3 execution risks**: (1) 技术风险：tight bounds 可能无法达到；(2) 时间风险：16-20 周可能超过 deadline；(3) 模型风险：低秩反对称假设的合理性

#### Module C: Strategic Fit Assessment
- **Strategic Score**: 7.2/10

| Dimension | Score | Justification |
|-----------|-------|---------------|
| Longevity | 9/10 | LLM 评测 + 极小极大理论 = 持久的基础问题 |
| Roadmap Viability | 9/10 | Paper 1: 理论框架。Paper 2: 算法+实证。Paper 3: 多 judge/异质场景扩展 |
| Application Grounding | 7/10 | 理论指导实践，但不直接可部署 |
| Execution Uniqueness | 6/10 | 需要同时精通排名理论和 LLM 评测，较少团队具备 |
| Iteration Readiness | 5/10 | 理论证明反馈慢；仿真可提供较快信号 |

#### Composite Score
| Component | Score | Weight | Weighted |
|-----------|-------|--------|----------|
| Novelty | 8.0/10 | 0.25 | 2.00 |
| Venue | 5.3/10 | 0.35 | 1.86 |
| Strategic | 7.2/10 | 0.20 | 1.44 |
| Feasibility | 6.0/10 | 0.20 | 1.20 |
| **Composite** | | | **6.5** |

**Recommendation**: **PROCEED WITH CAUTION** — 高风险高回报；建议先做 IDEA-06 实证，积累数据后再做理论

---

### IDEA-04: The Price of Intransitivity — PROCEED WITH CAUTION

#### Module A: Novelty Assessment
- **Score**: 8.0/10
- **Core Claims**:
  1. 循环密度 ε 使极小极大速率增加 Θ(ε·n) — Novelty: HIGH — 无先前量化结果
  2. 存在相变阈值 ε* — Novelty: HIGH — 全新理论预测
  3. Copeland 在 ε < ε* 下仍近最优 — Novelty: MEDIUM — 扩展 P11 结果
- **Closest Prior Work**: Lee & Chen (arXiv:2501.07437) — 他们建模非传递数据，我们量化排序恢复代价

#### Module B: Venue Reviewer Simulation (ICML)

**Reviewer 1**: Weak Accept (6) — 实践指导价值（告诉用户何时需要超越 Copeland）
**Reviewer 2**: Weak Accept (6) — 相变可通过仿真验证
**Reviewer 3**: Accept (8) — 基础性理论贡献

- **Raw venue score**: (6+6+8)/3 = 6.67
- **Penalized venue score**: 6.67 × 0.8 = **5.3**

#### Module C: Strategic Fit Assessment
- **Strategic Score**: 6.4/10

| Dimension | Score | Justification |
|-----------|-------|---------------|
| Longevity | 9/10 | 基础理论问题 |
| Roadmap Viability | 7/10 | Paper 2: 匹配上界算法。Paper 3: 应用到具体系统 |
| Application Grounding | 5/10 | 间接指导实践 |
| Execution Uniqueness | 7/10 | 需要深度信息论+排名理论专长 |
| Iteration Readiness | 4/10 | 纯理论，反馈慢 |

#### Composite Score
| Component | Score | Weight | Weighted |
|-----------|-------|--------|----------|
| Novelty | 8.0/10 | 0.25 | 2.00 |
| Venue | 5.3/10 | 0.35 | 1.86 |
| Strategic | 6.4/10 | 0.20 | 1.28 |
| Feasibility | 5.0/10 | 0.20 | 1.00 |
| **Composite** | | | **6.1** |

**Recommendation**: **PROCEED WITH CAUTION** — 建议作为 IDEA-01 的前置理论子问题来做

---

### IDEA-02: Adaptive Pair Selection for LLM Evaluation — PROCEED WITH CAUTION

#### Module A: Novelty Assessment
- **Score**: 6.5/10
- **Core Claims**:
  1. Pair selection 比 query repetition 带来更大预算效率增益 — Novelty: MEDIUM — arXiv:2602.15481 已研究预算优化
  2. UCB 自适应配对算法 — Novelty: MEDIUM — 主动排名算法已有成熟理论(P12)
- **Closest Prior Work**: "LLM-as-Judge on a Budget" (Saha et al., arXiv:2602.15481, Feb 2026) — 极近

#### Module B: Venue Reviewer Simulation (ICML)

**Reviewer 1**: Weak Accept (6) — 实用
**Reviewer 2**: Weak Accept (6) — 需要 head-to-head 与 arXiv:2602.15481 比较
**Reviewer 3**: Weak Reject (4) — 理论创新有限

- **Raw venue score**: (6+6+4)/3 = 5.33
- **Penalized venue score**: 5.33 × 0.8 = **4.3**

#### Module C: Strategic Fit Assessment
- **Strategic Score**: 6.6/10

| Dimension | Score | Justification |
|-----------|-------|---------------|
| Longevity | 7/10 | 预算效率持久重要 |
| Roadmap Viability | 6/10 | 延展空间有限 |
| Application Grounding | 8/10 | 直接实用 |
| Execution Uniqueness | 4/10 | arXiv:2602.15481 团队更有优势 |
| Iteration Readiness | 8/10 | 快速仿真 |

#### Composite Score
| Component | Score | Weight | Weighted |
|-----------|-------|--------|----------|
| Novelty | 6.5/10 | 0.25 | 1.63 |
| Venue | 4.3/10 | 0.35 | 1.51 |
| Strategic | 6.6/10 | 0.20 | 1.32 |
| Feasibility | 7.0/10 | 0.20 | 1.40 |
| **Composite** | | | **5.9** |

**Recommendation**: **PROCEED WITH CAUTION** — 必须明确区分于 arXiv:2602.15481；建议吸收为 IDEA-06 的一个子实验

---

### IDEA-08: Topology Matters — PROCEED WITH CAUTION

#### Module A: Novelty Assessment
- **Score**: 7.5/10
- **Core Claims**:
  1. 动态图序列的时间平均谱间隙分析 — Novelty: HIGH — 新概念
  2. 稀疏图在固定预算下可超越完全图 — Novelty: MEDIUM — 直觉上合理但未被形式证明
- **Closest Prior Work**: Gao et al. (JMLR 2017, P24) — 固定图 → 我们分析动态图

#### Module B: Venue Reviewer Simulation (ICML)

**Reviewer 1**: Weak Reject (4) — 太理论化，受众窄
**Reviewer 2**: Weak Reject (4) — 需要仿真验证
**Reviewer 3**: Weak Accept (6) — 有趣的理论桥梁

- **Raw venue score**: (4+4+6)/3 = 4.67
- **Penalized venue score**: 4.67 × 0.8 = **3.7**

#### Module C: Strategic Fit Assessment
- **Strategic Score**: 5.6/10

| Dimension | Score | Justification |
|-----------|-------|---------------|
| Longevity | 7/10 | 图论连接持久 |
| Roadmap Viability | 6/10 | 受众偏窄 |
| Application Grounding | 4/10 | 间接 |
| Execution Uniqueness | 6/10 | 需要谱图论专长 |
| Iteration Readiness | 5/10 | 理论为主 |

#### Composite Score
| Component | Score | Weight | Weighted |
|-----------|-------|--------|----------|
| Novelty | 7.5/10 | 0.25 | 1.88 |
| Venue | 3.7/10 | 0.35 | 1.30 |
| Strategic | 5.6/10 | 0.20 | 1.12 |
| Feasibility | 6.0/10 | 0.20 | 1.20 |
| **Composite** | | | **5.5** |

**Recommendation**: **PROCEED WITH CAUTION** — 建议合并入 IDEA-01 或 IDEA-06 作为理论子节，而非独立发表
