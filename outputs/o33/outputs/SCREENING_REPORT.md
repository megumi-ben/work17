# Screening Report

**Direction**: 语义等价 schema 扰动下的 tool use 误差曲线：参数名重命名、字段重排与描述改写的受控测量
**Venue**: ICML
**Date**: 2026-03-20
**Ideas screened**: 6
**Composite weights**: novelty=0.25, venue=0.35, strategic=0.20, feasibility=0.20
**⚠️ Codex MCP 不可用，审稿人模拟由 Claude 执行（self-review mode），venue score 已施加 0.8× 惩罚**

## Executive Summary

6 个 ideas 均通过了新颖性评估（全部 LIKELY NOVEL），但在 ICML 审稿人模拟中表现出一个共同弱点：**纯测量/诊断论文在 ICML 面临 Theoretician 审稿人的阻力**。R3（理论审稿人）对缺乏理论框架的实验研究一致给出 Weak Reject 或 Reject。

**核心策略建议**：将 IDEA-01 (SchemaSpread) + IDEA-05 (SIS) + IDEA-04 (Dose-Response) + IDEA-02 (Positional Bias) 合并为一篇旗舰论文。合并后的论文提供：(1) 因子实验 + 标准化指标 + 连续曲线 + 位置效应 = 全面的诊断框架，(2) SIS 指标为理论贡献提供形式化基础，(3) 剂量-响应曲线与相变检测满足理论审稿人对"insight"的需求。这是将多个 PROCEED WITH CAUTION 的独立 idea 合成一个 strong PROCEED 的最佳路径。

IDEA-07（多步超线性脆弱性）适合作为独立 follow-up paper。IDEA-10（对抗搜索）风险较高，可作为旗舰论文的补充实验。

---

## Per-Idea Reports

### IDEA-01: SchemaSpread — Tool Schema 语义等价扰动的因子诊断 — PROCEED

#### Module A: Novelty Assessment
- **Score**: 8.0/10
- **Recommendation**: PROCEED
- **Core Claims**:
  1. LLM tool-calling 对三种语义等价 schema 扰动维度有差异化敏感性 — Novelty: **HIGH** — 无现有工作在 tool calling 领域做过因子隔离
  2. FormatSpread 方法论可迁移到结构化 tool schema — Novelty: **HIGH** — Sclar et al. 仅针对 NL prompt
  3. 不同模型对不同扰动维度的敏感性模式不同 — Novelty: **HIGH** — BFCL 观察到命名影响但未做受控研究
- **Closest Prior Work**:

| Paper | Year | Venue | Overlap | Key Difference |
|-------|------|-------|---------|----------------|
| SGD-X | 2022 | AAAI | Schema 等价变体 + 敏感性测量 | 对话系统，非 tool calling；不隔离扰动维度 |
| FormatSpread (Sclar) | 2024 | ICLR | 格式敏感性系统测量 | NL prompt，非结构化 schema |
| Faghih et al. | 2025 | EMNLP | Tool description 编辑影响使用率 | 仅关注选择偏好，不做因子实验 |
| EvoSchema | 2026 | Preprint | Schema 扰动 benchmark | NL2SQL 领域，非 tool calling |

- **Key differentiator**: 首个在 tool calling 领域将三种语义等价扰动维度隔离为正交因子的受控实验
- **Suggested positioning**: 定位为 "FormatSpread for Tool Schemas" — 将 Sclar et al. 的方法论从 NL prompt 迁移到结构化 schema，同时引入 SGD-X 的等价变体策略

#### Module B: Venue Reviewer Simulation (ICML)
**⚠️ Claude self-review mode, 0.8× penalty applied**

**Reviewer 1 (Applied Researcher)**: 
- 校准层级: **Tier 2** — Solid，有明确的部署价值
- Strengths: (1) 直接影响每一个 tool-calling 部署——如果 schema 格式影响 5pp+，所有 MCP/OpenAI tool 用户都需要知道。(2) 计算成本极低，纯推理评估，不需要 GPU 训练。
- Critical Weaknesses: (1) 纯测量论文——没有提出解决方案。测量出了问题然后呢？(2) 实验规模需要控制——200+ 函数 × 多维度 × 多模型 = API 成本可能超预期。
- Verdict: **Weak Accept** (6)
- "怎样才能让我给 Accept": 增加一个轻量级 canonicalization 方案，从"发现问题"升级为"发现问题 + 提出解法"。

**Reviewer 2 (Empiricist)**:
- 校准层级: **Tier 2 (潜在 Tier 1)** — 如果结果足够 dramatic，这是一个开创性的诊断
- Strengths: (1) 因子实验设计天然提供了 ablation 维度——每个扰动维度的独立效应和交互效应都是自然的 ablation。(2) BFCL 提供了已被验证的评估基础设施，reproducibility 有保障。
- Critical Weaknesses: (1) "Baseline schema" 的定义需要极其严谨——什么算"原始 schema"？BFCL 默认 schema 是否有自己的偏差？(2) BERTScore 控制语义等价性是否足够？需要证明改写后的描述确实语义等价。
- Verdict: **Accept** (8)
- "怎样才能让我给 Strong Accept": 增加人工验证 50+ 条改写的语义等价性；提供 3+ 随机种子和置信区间。

**Reviewer 3 (Theoretician)**:
- 校准层级: **Tier 2** — 实验驱动但缺乏理论锚点
- Strengths: (1) 填补了一个清晰的空白——"为什么这个测量从没人做过？"是一个好问题。(2) 结果无论正负都有价值——如果 LLM 对 schema 已经鲁棒，这本身就是关于 SFT 泛化的重要发现。
- Critical Weaknesses: (1) 纯实验论文在 ICML 面临更高门槛——需要至少一个 insight 级别的发现（如"description 的影响是 naming 的 3 倍"这样的规律）。(2) 缺少理论框架解释 WHY 不同维度有不同敏感性。如果能用互信息或 attention 分析提供解释，论文会显著加强。
- Verdict: **Weak Reject** (4)
- "怎样才能让我给 Accept": 增加一个理论分析章节——即使是简单的 attention weight 分析（哪些 schema 部分的 attention 更高？）或 information-theoretic bound 也行。

**Meta Review**:
- 核心争议: R2 看重实验设计的系统性，给出 Accept；R3 认为缺乏理论贡献，给出 Weak Reject。R1 在中间。
- 最终裁决: **Weak Accept** — 作为首个受控测量，novelty 足够支撑 Tier 2；但需要在理论方向上有所加强。
- 如果拒稿: 适合 NeurIPS (更接受实验发现) 或 EMNLP (NLP 社区对 tool use 有直接兴趣)。
- 如果接收: 增加 attention/probing 分析 + SIS 指标 + 开源 benchmark 可冲击 spotlight。
- Top 3 执行风险: (1) BERTScore 控制的语义等价性不够严格 (2) 结果可能不够 dramatic——如果模型对 schema 已经鲁棒，故事会变弱 (3) BFCL schema 可能已被模型在训练中见过，需要使用 novel schemas

- **Venue Score (raw)**: (6+8+4)/3 = 6.0
- **Venue Score (penalized ×0.8)**: 4.8

#### Module C: Strategic Fit Assessment
- **Strategic Score**: 7.8/10
- **Dimensions**:

| Dimension | Score | Justification |
|-----------|-------|---------------|
| Longevity | 8/10 | Tool calling 是 LLM agent 的基础能力，schema 敏感性是持久性问题 |
| Roadmap Viability | 8/10 | Paper 1=因子诊断, Paper 2=剂量响应, Paper 3=多步放大, Paper 4=防御方案 |
| Application Grounding | 9/10 | 每个 MCP/OpenAI/Anthropic tool 用户都直接受影响 |
| Execution Uniqueness | 5/10 | 任何有 API access 的团队都能做；但 first-mover advantage 很重要 |
| Iteration Readiness | 9/10 | 纯 API 调用，结果在小时级别返回 |

- **Strategic recommendation**: 强烈推荐——开创性诊断工作，研究路线图丰富。建议尽快执行以抢占 first-mover 优势。

#### Composite Score

| Component | Score | Weight | Weighted |
|-----------|-------|--------|----------|
| Novelty | 8.0/10 | 0.25 | 2.00 |
| Venue | 4.8/10 | 0.35 | 1.68 |
| Strategic | 7.8/10 | 0.20 | 1.56 |
| Feasibility | 9.0/10 | 0.20 | 1.80 |
| **Composite** | | | **7.04** |

**Recommendation**: **PROCEED** ✓

---

### IDEA-05: Schema Invariance Score (SIS) — PROCEED WITH CAUTION

#### Module A: Novelty Assessment
- **Score**: 7.5/10
- **Recommendation**: PROCEED
- **Core Claims**:
  1. SIS 指标能隔离 schema 敏感性与任务难度 — Novelty: **HIGH** — 无类似指标存在
  2. SIS 能捕捉模型间的有意义差异 — Novelty: **MEDIUM** — 需要实验验证
  3. SchemaSpread-Bench 提供标准评估基础设施 — Novelty: **HIGH** — 无类似 benchmark
- **Key differentiator**: 首个专门量化 tool schema 不变性的标准化指标和 benchmark
- **Suggested positioning**: 定位为 tool-use evaluation 的新维度——与 BFCL 的准确率互补

#### Module B: Venue Reviewer Simulation (ICML)
- R1 (Applied): **Weak Accept** (6) — benchmark 有长期价值
- R2 (Empiricist): **Weak Accept** (6) — 指标设计合理但需要证明统计性质
- R3 (Theoretician): **Weak Reject** (4) — SIS 公式过于简单，缺少理论证明其优于替代方案
- Meta: **Weak Accept** — 与 IDEA-01 合并会显著加强
- **Venue Score (raw)**: 5.3, **penalized**: 4.3

#### Module C: Strategic Fit Assessment
- **Strategic Score**: 7.2/10

| Dimension | Score | Justification |
|-----------|-------|---------------|
| Longevity | 8/10 | 标准化指标有长尾影响力 |
| Roadmap Viability | 7/10 | 指标 → benchmark → 年度排行 → 改进方法 |
| Application Grounding | 8/10 | 模型选型决策直接参考 |
| Execution Uniqueness | 5/10 | 指标设计无技术壁垒 |
| Iteration Readiness | 8/10 | 基于 IDEA-01 的实验数据 |

#### Composite Score

| Component | Score | Weight | Weighted |
|-----------|-------|--------|----------|
| Novelty | 7.5/10 | 0.25 | 1.88 |
| Venue | 4.3/10 | 0.35 | 1.51 |
| Strategic | 7.2/10 | 0.20 | 1.44 |
| Feasibility | 8.0/10 | 0.20 | 1.60 |
| **Composite** | | | **6.42** |

**Recommendation**: **PROCEED WITH CAUTION** — 单独投稿偏薄，强烈建议与 IDEA-01 合并

---

### IDEA-04: Schema 扰动的剂量-响应曲线与相变检测 — PROCEED WITH CAUTION

#### Module A: Novelty Assessment
- **Score**: 7.5/10
- **Recommendation**: PROCEED
- **Core Claims**:
  1. Tool-calling error 在 schema 扰动强度增加时可能表现出相变行为 — Novelty: **HIGH** — 无任何连续测量存在
  2. Breakpoint regression 可检测 schema 理解的容量上限 — Novelty: **MEDIUM** — 方法本身不新，应用场景新
- **Key differentiator**: 首次在 schema 扰动强度上建立连续误差曲线，超越二值比较
- **Suggested positioning**: 类比物理学的 phase transition 分析——寻找 schema 理解的 "临界点"

#### Module B: Venue Reviewer Simulation (ICML)
- R1 (Applied): **Weak Accept** (6) — "安全扰动范围" 是有价值的实用指南
- R2 (Empiricist): **Accept** (8) — 连续测量 + breakpoint detection 是强方法论
- R3 (Theoretician): **Weak Accept** (6) — 相变假说有理论趣味，连接到模型容量理论
- Meta: **Weak Accept** — R3 对相变假说有兴趣是关键加分
- **Venue Score (raw)**: 6.7, **penalized**: 5.3

#### Module C: Strategic Fit Assessment
- **Strategic Score**: 6.8/10

| Dimension | Score | Justification |
|-----------|-------|---------------|
| Longevity | 7/10 | 连续测量方法有持久价值 |
| Roadmap Viability | 6/10 | 扰动强度 → 理论模型 → 防御策略 |
| Application Grounding | 8/10 | 直接产出 "safe range" 实用指南 |
| Execution Uniqueness | 5/10 | 无特殊壁垒 |
| Iteration Readiness | 8/10 | API 调用，多强度级别 |

#### Composite Score

| Component | Score | Weight | Weighted |
|-----------|-------|--------|----------|
| Novelty | 7.5/10 | 0.25 | 1.88 |
| Venue | 5.3/10 | 0.35 | 1.86 |
| Strategic | 6.8/10 | 0.20 | 1.36 |
| Feasibility | 8.0/10 | 0.20 | 1.60 |
| **Composite** | | | **6.69** |

**Recommendation**: **PROCEED WITH CAUTION** — 建议作为旗舰论文的核心章节或独立 short paper

---

### IDEA-07: Schema 扰动 × 任务复杂度：多步超线性脆弱性 — PROCEED WITH CAUTION

#### Module A: Novelty Assessment
- **Score**: 7.0/10
- **Recommendation**: PROCEED
- **Core Claims**:
  1. Schema 扰动效应在多步 tool calling 中超线性放大 — Novelty: **HIGH** — 特定于 schema 扰动的复杂度交互未被研究
  2. 误差放大机制是参数传递错误（非工具选择错误）— Novelty: **MEDIUM** — FuncBenchGen 已观察到参数传播问题
- **Key differentiator**: 首次将 schema 扰动与任务复杂度的交互效应量化
- **Suggested positioning**: 发现 "multi-step agent 的隐藏脆弱性"——一个 single-step 评估无法发现的问题

#### Module B: Venue Reviewer Simulation (ICML)
- R1 (Applied): **Accept** (8) — 多步 agent 是部署重点，这个发现直接影响可靠性设计
- R2 (Empiricist): **Weak Accept** (6) — FuncBenchGen 提供基础设施但实验 confound 较多
- R3 (Theoretician): **Weak Reject** (4) — 误差乘法放大是 expected behavior，where's the surprise?
- Meta: **Weak Accept** — R1 的强支持弥补了 R3 的质疑
- **Venue Score (raw)**: 6.0, **penalized**: 4.8

#### Module C: Strategic Fit Assessment
- **Strategic Score**: 7.2/10

| Dimension | Score | Justification |
|-----------|-------|---------------|
| Longevity | 8/10 | Multi-step agent 是未来趋势 |
| Roadmap Viability | 7/10 | 扩展到不同 agent 架构和框架 |
| Application Grounding | 9/10 | 直接关系到 production agent 可靠性 |
| Execution Uniqueness | 5/10 | FuncBenchGen 公开可用 |
| Iteration Readiness | 7/10 | 多步评估较慢 |

#### Composite Score

| Component | Score | Weight | Weighted |
|-----------|-------|--------|----------|
| Novelty | 7.0/10 | 0.25 | 1.75 |
| Venue | 4.8/10 | 0.35 | 1.68 |
| Strategic | 7.2/10 | 0.20 | 1.44 |
| Feasibility | 7.0/10 | 0.20 | 1.40 |
| **Composite** | | | **6.27** |

**Recommendation**: **PROCEED WITH CAUTION** — 最适合作为独立 follow-up paper (投 NeurIPS 或 EMNLP)

---

### IDEA-02: JSON Schema 字段排序的位置偏差 — PROCEED WITH CAUTION

#### Module A: Novelty Assessment
- **Score**: 7.5/10
- **Recommendation**: PROCEED
- **Core Claims**:
  1. LLM tool-calling 对 JSON schema 字段位置有 U 型偏差 — Novelty: **HIGH** — 在 tool calling 中完全未被测量
  2. 效应类似于 "Lost in the Middle" — Novelty: **MEDIUM** — 概念不新，但应用域新
- **Key differentiator**: 首次在 JSON schema field ordering 上量化位置效应
- **Suggested positioning**: "Lost in the Middle" 的 tool schema 版本——已知效应在新领域的验证

#### Module B: Venue Reviewer Simulation (ICML)
- R1 (Applied): **Weak Accept** (6) — 可操作的发现
- R2 (Empiricist): **Weak Accept** (6) — 实验设计清晰但可能太薄
- R3 (Theoretician): **Reject** (3) — 将 "Lost in the Middle" 应用到 JSON 字段不是新 insight
- Meta: **Weak Reject** — R3 的 novelty 质疑使这个 idea 对 ICML 来说偏薄。适合作为更大论文的一个章节。
- **Venue Score (raw)**: 5.0, **penalized**: 4.0

#### Module C: Strategic Fit Assessment
- **Strategic Score**: 6.0/10

| Dimension | Score | Justification |
|-----------|-------|---------------|
| Longevity | 6/10 | 可能被未来模型改进消除 |
| Roadmap Viability | 4/10 | One-off finding，有限后续 |
| Application Grounding | 8/10 | 立即可操作的设计指南 |
| Execution Uniqueness | 3/10 | 最简单的实验，任何人都能做 |
| Iteration Readiness | 9/10 | 2-3 周完成 |

#### Composite Score

| Component | Score | Weight | Weighted |
|-----------|-------|--------|----------|
| Novelty | 7.5/10 | 0.25 | 1.88 |
| Venue | 4.0/10 | 0.35 | 1.40 |
| Strategic | 6.0/10 | 0.20 | 1.20 |
| Feasibility | 10.0/10 | 0.20 | 2.00 |
| **Composite** | | | **6.48** |

**Recommendation**: **PROCEED WITH CAUTION** — 建议纳入旗舰论文作为 "字段重排" 维度的细化分析

---

### IDEA-10: Adversarial Schema Search — PROCEED WITH CAUTION

#### Module A: Novelty Assessment
- **Score**: 7.0/10
- **Recommendation**: PROCEED
- **Core Claims**:
  1. 语义等价 schema 空间中的最优/最差 gap > 30pp — Novelty: **HIGH** — 无定向搜索
  2. Beam search 能有效探索 schema 变换空间 — Novelty: **MEDIUM** — search 方法本身不新
- **Key differentiator**: 从随机扰动升级为定向搜索，量化最坏情况脆弱性
- **Suggested positioning**: tool calling 的对抗性鲁棒性评估

#### Module B: Venue Reviewer Simulation (ICML)
- R1 (Applied): **Weak Accept** (6) — worst-case analysis 对部署有价值
- R2 (Empiricist): **Weak Reject** (4) — beam search 是暴力方法，不够 principled
- R3 (Theoretician): **Weak Reject** (4) — 搜索无最优性保证，缺少理论界
- Meta: **Weak Reject** — 方法论偏弱。如果增加理论分析（搜索空间结构、近似比）可升级。
- **Venue Score (raw)**: 4.7, **penalized**: 3.7

#### Module C: Strategic Fit Assessment
- **Strategic Score**: 6.0/10

| Dimension | Score | Justification |
|-----------|-------|---------------|
| Longevity | 7/10 | Worst-case analysis 总是有价值的 |
| Roadmap Viability | 5/10 | 搜索算法改进空间有限 |
| Application Grounding | 7/10 | 安全性/可靠性评估 |
| Execution Uniqueness | 6/10 | 搜索算法设计提供一定壁垒 |
| Iteration Readiness | 5/10 | 大量 API 调用 |

#### Composite Score

| Component | Score | Weight | Weighted |
|-----------|-------|--------|----------|
| Novelty | 7.0/10 | 0.25 | 1.75 |
| Venue | 3.7/10 | 0.35 | 1.30 |
| Strategic | 6.0/10 | 0.20 | 1.20 |
| Feasibility | 6.0/10 | 0.20 | 1.20 |
| **Composite** | | | **5.45** |

**Recommendation**: **PROCEED WITH CAUTION** — 建议作为旗舰论文的补充实验或转投安全性 workshop
