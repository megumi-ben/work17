# Screening Report

**方向**: Agent/Tool-Use：通过 LLM 内部隐状态进行零样本反思
**会议**: ICML
**日期**: 2026-03-18
**筛选数量**: 6 个 ideas
**Composite weights**: novelty=0.25, venue=0.35, strategic=0.20, feasibility=0.20

## Executive Summary

经过三模块深度筛选（新颖性验证 × ICML 审稿人模拟 × 战略评估），6 个候选 idea 呈现出清晰的分层：

**最强：两个诊断性工作获得最高综合分。** IDEA-06（因果 Benchmark）和 IDEA-01（工具必要性探测）以 8.1 和 8.0 的综合分领跑。两者新颖性高（8.5 和 8.0），ICML 审稿人模拟均给出 Accept 裁决，且风险低、迭代快。外部 LLM 评审一致认为这两个 idea 的科学问题最尖锐、实验设计最可控。

**中间：两个经验/方法工作需要加强。** IDEA-07（Readout Gap）和 IDEA-02（潜在反思）综合分 6.8 和 6.0，均为 PROCEED WITH CAUTION。IDEA-07 的核心发现有价值但需要更强的 self-report baseline 和形式化论证；IDEA-02 的上限最高但等计算控制是关键风险。

**淘汰：IDEA-04 新颖性不足。** 外部 LLM 明确指出与 ThoughtProbe / Self-Verification 重叠过高，审稿人模拟给出 Weak Reject。IDEA-08 同样因 stable-wrong-belief failure mode 和与 uncertainty gating 的差异化不足而获得 Weak Reject。

**推荐策略**: 先投 IDEA-06 + IDEA-01 作为双诊断论文（或合并为一篇），再以此为基础推进 IDEA-02 的方法工作。

---

## Per-Idea Reports

### IDEA-06: Does the Model Know the Tool Is Wrong? — **PROCEED**

#### Module A: Novelty Assessment
- **Score**: 8.5/10
- **Recommendation**: PROCEED
- **Core Claims**:
  1. 隐状态在批评文本生成前编码工具输出损坏 — Novelty: **HIGH** — Closest: ToolScan（只看输出文本错误模式，不看隐状态）
  2. 匹配流畅损坏排除格式伪影快捷方式 — Novelty: **HIGH** — 无已有工作使用此方法论
  3. 因果消融证明信号非虚假相关 — Novelty: **MEDIUM** — Anthropic introspection 有类似因果方法但任务不同

| Paper | Year | Venue | Overlap | Key Difference |
|-------|------|-------|---------|----------------|
| ToolScan/SpecTool | 2025 | arXiv | 中 | 诊断输出文本错误模式，不看隐状态 |
| CRITIC | 2024 | ICLR | 中 | 工具交互式纠正，不问"之前是否已知" |
| Self-Verification | 2025 | arXiv | 低-中 | 验证推理正确性，非工具输出正确性 |

- **Key differentiator**: 问题更尖锐——不是"能否自纠正"而是"说出批评前是否已经知道工具错了"
- **Suggested positioning**: mechanistic benchmark paper，主卖点是 pre-verbal latent signal + matched corruption controls + causal proof

#### Module B: Venue Reviewer Simulation (ICML)
- **R1 Applied Researcher**: Tier 2 → **Accept** — 非常实用的 reliability 问题，可设计更便宜的 safeguard
- **R2 The Empiricist**: Tier 2 (有 Tier 1 ceiling) → **Accept** — matched corruptions + layerwise probing + causal ablation 是很强的实验链条
- **R3 The Theoretician**: Tier 2 (有 Tier 1 ceiling) → **Accept** — 真正的 first-principles 问题：内部错误意识何时出现
- **Meta Review**: 三位审稿人基本一致，这是 6 个里最稳的。**最终裁决: Accept**
- **Top 3 执行风险**: (1) artifact-free benchmark 构建难度被低估 (2) 因果证据不足会掉回普通 probing paper (3) 不连接 downstream correction 影响力减半
- **Venue Score**: 8.0/10

#### Module C: Strategic Fit Assessment
| Dimension | Score | Justification |
|-----------|-------|---------------|
| Longevity | 8/10 | Benchmark 持久有价值；"工具可信度"问题只会随 agent 部署增长而更重要 |
| Roadmap Viability | 8/10 | Paper 1: benchmark + probing; Paper 2: 从诊断到主动纠正; Paper 3: 跨工具/跨模型分析 |
| Application Grounding | 8/10 | 直接用于 agent reliability 和 trust policy |
| Execution Uniqueness | 7/10 | 匹配流畅损坏的 benchmark 设计有独特性 |
| Iteration Readiness | 8/10 | Benchmark 构建和探针训练都较快，几天可出初步结果 |
- **Strategic Score**: 7.8/10

#### Composite Score
| Component | Score | Weight | Weighted |
|-----------|-------|--------|----------|
| Novelty | 8.5 | 0.25 | 2.13 |
| Venue | 8.0 | 0.35 | 2.80 |
| Strategic | 7.8 | 0.20 | 1.56 |
| Feasibility | 8.0 | 0.20 | 1.60 |
| **Composite** | | | **8.1** |

**Recommendation**: **PROCEED** — 新颖性最高、审稿最稳、风险最低

---

### IDEA-01: Knowing You Need Search Before You Search — **PROCEED**

#### Module A: Novelty Assessment
- **Score**: 8.0/10
- **Recommendation**: PROCEED
- **Core Claims**:
  1. Frozen 隐状态编码"工具是否会改变答案" — Novelty: **HIGH** — 无已有工作预测 tool counterfactual utility
  2. 该信号可与泛化不确定性分离 — Novelty: **HIGH** — 置信度匹配反事实对是新方法
  3. 这是 value-of-information 的隐状态编码 — Novelty: **HIGH** — 将信息论概念映射到探测

| Paper | Year | Venue | Overlap | Key Difference |
|-------|------|-------|---------|----------------|
| The LLM Already Knows | 2025 | arXiv | 中 | 预测问题难度，不预测工具必要性 |
| Self-Verification | 2025 | arXiv | 低 | 预测答案正确性，不预测外部信息需求 |
| SEPs | 2024 | arXiv | 低 | 预测语义熵，不区分内部 vs 外部信息 |

- **Key differentiator**: 标签是"工具的反事实效用"——不是 correctness/uncertainty/difficulty
- **Suggested positioning**: 向 value-of-information / expected answer change under tool access 靠拢

#### Module B: Venue Reviewer Simulation (ICML)
- **R1 Applied Researcher**: Tier 2 → **Weak Accept** — 部署价值大，但需要落到 gating policy
- **R2 The Empiricist**: Tier 2 → **Accept** — counterfactual matching 设计对路，低风险高信息量
- **R3 The Theoretician**: Tier 2 (有 Tier 1 ceiling) → **Accept** — 实际在问 value-of-information 的隐状态编码
- **Meta Review**: 争议仅在于"纯诊断"vs"可转化为策略"。**最终裁决: Accept**
- **Top 3 执行风险**: (1) 反事实配对不干净 (2) 被 generic uncertainty/difficulty 混淆 (3) 没有 downstream policy 结果贡献显窄
- **Venue Score**: 7.3/10

#### Module C: Strategic Fit Assessment
| Dimension | Score | Justification |
|-----------|-------|---------------|
| Longevity | 9/10 | Value-of-information 是信息论基础问题，不依赖特定架构 |
| Roadmap Viability | 8/10 | Paper 1: 诊断; Paper 2: gating policy; Paper 3: 多模态工具决策理论 |
| Application Grounding | 8/10 | 节省 API 调用成本，生产环境直接可用 |
| Execution Uniqueness | 6/10 | 反事实配对设计有独特性但方法本身可复现 |
| Iteration Readiness | 9/10 | 探针训练快，小实验几小时出结果 |
- **Strategic Score**: 8.0/10

#### Composite Score
| Component | Score | Weight | Weighted |
|-----------|-------|--------|----------|
| Novelty | 8.0 | 0.25 | 2.00 |
| Venue | 7.3 | 0.35 | 2.56 |
| Strategic | 8.0 | 0.20 | 1.60 |
| Feasibility | 9.0 | 0.20 | 1.80 |
| **Composite** | | | **8.0** |

**Recommendation**: **PROCEED** — 科学问题尖锐、风险最低、迭代最快

---

### IDEA-07: Introspection Is Not Reflection — **PROCEED WITH CAUTION**

#### Module A: Novelty Assessment
- **Score**: 7.0/10
- **Recommendation**: PROCEED
- **Core Claims**:
  1. 隐状态 readout 在 agent 工具决策上优于文本自报告 — Novelty: **MEDIUM-HIGH** — 在 agent 工具决策上未测试过
  2. 自然语言是隐状态信号的有损接口 — Novelty: **MEDIUM** — 概念层面已有暗示但未直接测量
  3. Gap 在决策压力下更显著 — Novelty: **HIGH** — 未测试过

- **Key differentiator**: 直接比较 latent vs textual access 用于 agent 工具决策
- **Suggested positioning**: "language is a lossy interface for agent control"，不碰意识/哲学

#### Module B: Venue Reviewer Simulation (ICML)
- **R1**: Weak Accept — **R2**: Weak Accept — **R3**: Weak Reject
- **Meta Review**: **Weak Accept** — 有力经验结论，但需更强 baseline
- **Venue Score**: 5.3/10

#### Module C: Strategic Fit Assessment
- Longevity 8 + Roadmap 7 + Application 6 + Uniqueness 5 + Iteration 9 = **7.0/10**

#### Composite Score
| Component | Score | Weight | Weighted |
|-----------|-------|--------|----------|
| Novelty | 7.0 | 0.25 | 1.75 |
| Venue | 5.3 | 0.35 | 1.86 |
| Strategic | 7.0 | 0.20 | 1.40 |
| Feasibility | 9.0 | 0.20 | 1.80 |
| **Composite** | | | **6.8** |

**Recommendation**: **PROCEED WITH CAUTION** — 需要信息论形式化 + 更强 self-report baseline

---

### IDEA-02: Reflect Before You Speak — **PROCEED WITH CAUTION**

#### Module A: Novelty Assessment
- **Score**: 6.5/10
- **Recommendation**: PROCEED WITH CAUTION
- **Core Claims**:
  1. Agent 中的 latent-only 循环可恢复工具错误 — Novelty: **MEDIUM-HIGH** — COCONUT 在纯推理
  2. 恢复特异于不一致观测而非额外计算 — Novelty: **HIGH** — 需要实验证明
  3. 潜在推理可扩展到 agent 场景 — Novelty: **MEDIUM** — 场景新但机制类似

- **Key differentiator**: zero-shot、hidden-state-only、插在 observation→action 之间
- **Suggested positioning**: 不写"COCONUT for agents"，写"frozen agent 的 latent reflection 修复观测不一致"

#### Module B: Venue Reviewer Simulation (ICML)
- **R1**: Weak Accept — **R2**: Weak Reject — **R3**: Weak Accept
- **Meta Review**: **Weak Accept** — 核心争议在于是否仅是多给计算
- **Venue Score**: 5.3/10

#### Module C: Strategic Fit Assessment
- Longevity 8 + Roadmap 8 + Application 7 + Uniqueness 5 + Iteration 5 = **6.6/10**

#### Composite Score
| Component | Score | Weight | Weighted |
|-----------|-------|--------|----------|
| Novelty | 6.5 | 0.25 | 1.63 |
| Venue | 5.3 | 0.35 | 1.86 |
| Strategic | 6.6 | 0.20 | 1.32 |
| Feasibility | 6.0 | 0.20 | 1.20 |
| **Composite** | | | **6.0** |

**Recommendation**: **PROCEED WITH CAUTION** — 上限最高但等计算控制是关键挑战

---

### IDEA-08: Call the Tool Only if Latent Futures Disagree — **PROCEED WITH CAUTION**

#### Module A: Novelty Assessment
- **Score**: 6.0/10
- **Key differentiator**: 分歧发生在 latent future space 且用于 selective tool use
- **Risk**: disagreement 可能只是 entropy 的换皮

#### Module B: Venue Reviewer Simulation (ICML)
- **R1**: Weak Reject — **R2**: Weak Reject — **R3**: Reject
- **Meta Review**: **Weak Reject** — elegance 高但 identification 弱
- **Venue Score**: 3.7/10

#### Module C: Strategic Fit Assessment
- Longevity 7 + Roadmap 6 + Application 7 + Uniqueness 5 + Iteration 4 = **5.8/10**

#### Composite Score: **5.0** → **PROCEED WITH CAUTION** (borderline)

---

### IDEA-04: Probe-Guided Agent Search — **ABANDON**

#### Module A: Novelty Assessment
- **Score**: 3.5/10 — 与 ThoughtProbe / Self-Verification / LiLaVe 重叠过高
- **Recommendation**: ABANDON

#### Module B: Venue Reviewer Simulation (ICML)
- **Meta Review**: **Weak Reject** — 核心争议不在"能不能 work"而在"是否值得 ICML 版面"
- **Venue Score**: 3.3/10

#### Module C: Strategic Fit Assessment
- **Strategic Score**: 6.0/10

#### Composite Score: **4.6** → **ABANDON**
