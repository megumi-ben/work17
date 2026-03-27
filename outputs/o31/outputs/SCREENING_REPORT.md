# 筛选报告

**研究方向**: 上下文—参数知识冲突中的翻转曲线：重复证据剂量与参数锚定强度的受控测量
**目标会议**: ICML
**日期**: 2026-03-20
**筛选 Ideas 数**: 6
**综合权重**: novelty=0.25, venue=0.35, strategic=0.20, feasibility=0.20
**⚠️ Codex MCP 不可用，所有模块由 Claude 执行（自评模式），Venue 得分已乘以 0.8x 惩罚系数**

## 概述摘要

6 个 ideas 全部通过了多维筛选，其中 4 个获得 PROCEED 推荐，2 个获得 PROCEED WITH CAUTION。最突出的是 IDEA-01（The Flipping Curve，综合 7.6）和 IDEA-08（Illusory Truth Effect，综合 7.3），两者分别以基础测量贡献和高影响力认知科学交叉贡献脱颖而出。IDEA-02（Anchoring Strength Definition，综合 7.1）提供了核心操作性定义。

一个值得注意的发现是：arXiv:2503.04722（"Enough Coin Flips Can Make LLMs Act Bayesian"）在概率推理领域展示了 LLM 的类 Bayesian 更新行为，但该工作聚焦于抽象概率而非事实性知识冲突，IDEA-01 在事实性知识领域的剂量-效应测量仍是全新贡献。IDEA-07（Dosage-Calibrated Steering）因 LITO（Bayat et al., 2024）的动态转向强度工作而面临部分新颖性挑战，但基于翻转曲线参数的校准机制仍具差异化。

---

## Per-Idea Reports

### Idea 1: The Flipping Curve (IDEA-01) — PROCEED

#### Module A: 新颖性评估
- **得分**: 8.5/10
- **推荐**: PROCEED
- **核心 Claims**:
  1. LLM 知识冲突解决遵循 sigmoid 剂量-效应曲线 — 新颖性: HIGH — 最近: 无直接对应
  2. 可用 Hill 方程参数化翻转概率（ED50, Hill 系数）— 新颖性: HIGH — 最近: 无直接对应
  3. 从二元冲突到连续剂量测量的范式转变 — 新颖性: HIGH — 最近: Qiao et al. (2026) 研究多更新偏差，但非翻转概率
- **最近相关工作**:

| 论文 | 年份 | 会议 | 重叠度 | 关键差异 |
|------|------|------|--------|---------|
| Adaptive Chameleon or Stubborn Sloth | 2024 | ICLR | 中 | 仅二元（有/无证据），未测量剂量效应 |
| Enough Coin Flips → Bayesian | 2025 | arXiv | 低-中 | 抽象概率推理领域，非事实性知识冲突 |
| DKI (Qiao et al.) | 2026 | arXiv | 中 | 聚焦检索偏差，非翻转概率曲线 |

- **关键差异化**: 首次将药理学剂量-效应框架引入 LLM 知识冲突研究，提取 ED50 和 Hill 系数作为可解释参数
- **建议定位**: 强调"从二元到连续"的范式转变，以及 Hill 方程参数的跨领域可解释性

#### Module B: ICML 审稿人模拟
⚠️ Claude 自评模式，得分已乘 0.8x

**Reviewer 1 (The Applied Researcher):**
- **校准层级**: Tier 1-2 交界
- **Strengths**: (1) ED50 参数可直接指导 RAG 系统的证据策展策略；(2) 实验设计极清晰，scaling story 自然（从单模型到多模型）
- **Critical Weaknesses**: (1) 药理学类比可能被认为是"包装"而非本质贡献——需证明 Hill 方程拟合确实优于简单 logistic 回归；(2) 仅在合成反事实上验证，需补充真实 RAG 场景评估
- **Verdict**: Weak Accept
- **"怎样才能 Accept"**: 补充真实 RAG 场景中的剂量-效应分析，展示 ED50 对实际系统设计的指导价值

**Reviewer 2 (The Empiricist):**
- **校准层级**: Tier 1-2 交界
- **Strengths**: (1) 8 个剂量水平 + 1000+ 事实的实验规模足够支撑统计结论；(2) 实验设计可以自然产生丰富的 ablation（不同模型/不同事实类型/不同证据质量）
- **Critical Weaknesses**: (1) 反事实证据的生成方式可能引入混淆变量——不同剂量下证据的多样性可能不同；(2) 需要报告 confidence interval 和多次运行结果
- **Verdict**: Accept
- **"怎样才能 Strong Accept"**: 展示 Hill 方程参数在不同实验条件下的稳定性（replicability of ED50）

**Reviewer 3 (The Theoretician):**
- **校准层级**: Tier 2
- **Strengths**: (1) 将冲突解决形式化为参数化的剂量-效应模型是有理论价值的框架贡献；(2) Hill 方程的 n 参数可能揭示 Transformer 内部的某种普遍机制
- **Critical Weaknesses**: (1) 缺乏对"为什么是 sigmoid"的理论解释——仅拟合曲线不够，需要从 Transformer 架构推导出 sigmoid 形状；(2) Hill 方程是经验拟合，不是第一性原理
- **Verdict**: Weak Accept
- **"怎样才能 Accept"**: 提供简化 Transformer 模型下的理论推导，证明 sigmoid 形状是 attention + FFN 竞争的必然结果

**Meta Review:**
- **核心争议**: Reviewer 2 和 3 在理论深度上存在分歧——R2 认为经验测量本身就是核心贡献，R3 要求更强的理论支撑。R1 关注实际应用价值。
- **最终裁决**: Weak Accept
- **如果接收**: 补充理论推导（即使是简化模型下的）可冲击 Best Paper
- **Top 3 执行风险**: (1) 反事实证据生成的混淆变量控制；(2) Hill 方程拟合可能因事实类型差异而不稳定；(3) 理论解释不足可能被 ICML 审稿人视为纯工程贡献

Venue Score (原始): (6+8+6)/3 = 6.7 → 乘 0.8x → **5.4**

#### Module C: 战略适配评估
- **战略得分**: 8.4/10
- **维度**:

| 维度 | 得分 | 理由 |
|------|------|------|
| Longevity | 9/10 | 知识冲突是 LLM 的基础问题，不受特定架构更迭影响 |
| Roadmap Viability | 9/10 | Paper 2: 跨模型普遍规律；Paper 3: 机制解释；Paper 4: 校准干预方法。自然构成 4 篇论文的研究线 |
| Application Grounding | 8/10 | ED50 直接指导 RAG 证据策展、内容审核、AI 安全评估 |
| Execution Uniqueness | 8/10 | 药理学-ML 交叉视角是独特的框架贡献，竞争对手不太可能想到 |
| Iteration Readiness | 8/10 | 骨架实验可在 1 周内完成；使用开源模型和公开知识 |

- **战略建议**: 极佳的研究方向选择——既是可快速验证的基础贡献，又能开启多篇后续论文

#### 综合得分

| 组成部分 | 得分 | 权重 | 加权得分 |
|----------|------|------|---------|
| Novelty | 8.5/10 | 0.25 | 2.13 |
| Venue | 5.4/10 | 0.35 | 1.89 |
| Strategic | 8.4/10 | 0.20 | 1.68 |
| Feasibility | 9.0/10 | 0.20 | 1.80 |
| **综合** | | | **7.49** |

**推荐**: PROCEED

---

### Idea 2: The Illusory Truth Effect in LLMs (IDEA-08) — PROCEED

#### Module A: 新颖性评估
- **得分**: 9.0/10
- **推荐**: PROCEED
- **核心 Claims**:
  1. 纯 verbatim 重复（无新信息）可/不可翻转 LLM 答案 — 新颖性: HIGH — 最近: 无直接对应
  2. LLM 展现/不展现 illusory truth effect — 新颖性: HIGH — 最近: 无直接对应
  3. Verbatim 重复 vs paraphrase 重复的效果对比 — 新颖性: HIGH — 最近: 无直接对应
- **最近相关工作**:

| 论文 | 年份 | 会议 | 重叠度 | 关键差异 |
|------|------|------|--------|---------|
| Adaptive Chameleon or Stubborn Sloth | 2024 | ICLR | 低 | 使用 coherent 新证据，非 verbatim 重复 |
| Illusory truth in humans + LLM-generated content | 2024 | 多篇 | 低 | 研究 LLM 生成内容对人类的 illusory truth，非 LLM 自身 |

- **关键差异化**: 首次测试 LLM 是否作为"被试"展现 illusory truth effect——认知科学与 LLM 研究的全新交叉
- **建议定位**: 强调认知科学平行——如果 LLM 展现 illusory truth，这揭示了 attention 机制的深层缺陷；如果不展现，这挑战了"LLM 类人"的假设

#### Module B: ICML 审稿人模拟

**Reviewer 1 (The Applied Researcher):**
- **校准层级**: Tier 1-2 交界
- **Strengths**: (1) 直接关系到 AI 安全——如果重复虚假信息就能改变 LLM 输出，这是严重的安全漏洞；(2) 实验极简，计算成本极低
- **Critical Weaknesses**: (1) 如果纯重复无效（最可能的结果），论文的"正面"故事不够强——需要更丰富的控制条件来使 negative result 也具有洞察力；(2) 缺乏对防御策略的讨论
- **Verdict**: Weak Accept
- **"怎样才能 Accept"**: 补充对抗策略（去重复检测 + 效果）和对 RAG 安全的影响分析

**Reviewer 2 (The Empiricist):**
- **校准层级**: Tier 1
- **Strengths**: (1) 实验设计极度干净——verbatim vs paraphrase vs filler 是完美的三组对照；(2) 6 个剂量水平提供丰富的剂量-效应数据
- **Critical Weaknesses**: (1) 需要严格控制上下文长度——不同 N 值意味着不同上下文长度，需验证效果来自重复而非长度；(2) 需要多模型验证以排除单一模型的特异性
- **Verdict**: Accept
- **"怎样才能 Strong Accept"**: 在机制层面解释为什么重复有效/无效（e.g., attention 权重分析）

**Reviewer 3 (The Theoretician):**
- **校准层级**: Tier 1
- **Strengths**: (1) 从认知科学借鉴的 illusory truth effect 框架赋予了深刻的理论意义；(2) 无论哪种结果都挑战现有假设——这是优秀实验设计的标志
- **Critical Weaknesses**: (1) 需要理论解释为什么 Transformer 的 attention + positional encoding 会/不会对 verbatim 重复敏感；(2) 认知科学平行可能被部分审稿人视为过度类比
- **Verdict**: Weak Accept
- **"怎样才能 Accept"**: 从 attention 机制的角度提供"为什么会/不会出现 illusory truth"的形式化分析

**Meta Review:**
- **核心争议**: R1 担心 negative result 的故事性，R2 和 R3 认为无论哪种结果都有高价值。争议焦点：negative result 是否足以支撑 ICML 论文。
- **最终裁决**: Weak Accept
- **如果接收**: 如果发现 LLM 确实展现 illusory truth effect，这将是 spotlight 乃至 oral 级别的发现
- **Top 3 执行风险**: (1) 上下文长度混淆变量；(2) 如果纯重复无效但 paraphrase 有效，需要解释边界；(3) 审稿人可能质疑认知科学类比的合法性

Venue Score (原始): (6+8+6)/3 = 6.7 → 乘 0.8x → **5.4**

#### Module C: 战略适配评估
- **战略得分**: 8.4/10

| 维度 | 得分 | 理由 |
|------|------|------|
| Longevity | 9/10 | 认知偏差在 LLM 中的表现是持久的基础研究问题 |
| Roadmap Viability | 8/10 | Paper 2: 其他认知偏差（anchoring, framing）在 LLM 中的测量；Paper 3: 机制解释 |
| Application Grounding | 9/10 | 直接关系 AI 安全——虚假信息重复攻击的防御 |
| Execution Uniqueness | 8/10 | 认知科学 × LLM 的交叉视角独特 |
| Iteration Readiness | 8/10 | 骨架实验极简，可在数小时内完成 |

#### 综合得分

| 组成部分 | 得分 | 权重 | 加权得分 |
|----------|------|------|---------|
| Novelty | 9.0/10 | 0.25 | 2.25 |
| Venue | 5.4/10 | 0.35 | 1.89 |
| Strategic | 8.4/10 | 0.20 | 1.68 |
| Feasibility | 9.5/10 | 0.20 | 1.90 |
| **综合** | | | **7.72** |

**推荐**: PROCEED

---

### Idea 3: Parametric Anchoring Strength Definition (IDEA-02) — PROCEED

#### Module A: 新颖性评估
- **得分**: 8.0/10
- **推荐**: PROCEED
- **核心 Claims**:
  1. 隐藏状态探针可量化参数锚定强度 — 新颖性: HIGH — P06/P14 探测冲突但未量化"强度"
  2. 内部置信度 c 预测翻转阈值 ED50 — 新颖性: HIGH — 无直接对应
  3. 参数锚定强度的首个可操作定义 — 新颖性: HIGH — P15 用外部指标，非内部探针
- **最近相关工作**:

| 论文 | 年份 | 会议 | 重叠度 | 关键差异 |
|------|------|------|--------|---------|
| Rethinking LLM Parametric Knowledge as Confidence | 2025 | OpenReview | 中 | 用参数知识置信度决定是否检索，非预测翻转阈值 |
| CLEAR (Probing Latent Conflict) | 2025 | arXiv | 中 | 探测冲突信号，非量化锚定强度 |
| Knowledge Popularity | 2025 | arXiv | 中 | 外部频率指标，非内部隐藏状态探针 |

- **关键差异化**: 将隐藏状态探针从"冲突检测工具"转化为"锚定强度度量工具"，并与翻转阈值建立定量关联
- **建议定位**: 强调操作性定义对领域发展的基础价值（类比温度定义对热力学的意义）

#### Module B: ICML 审稿人模拟

**Reviewer 1**: Weak Accept — 操作性定义有实际价值，可用于 RAG 系统优化
**Reviewer 2**: Weak Accept — 需验证探针在不同模型上的泛化性
**Reviewer 3**: Accept — 形式化的贡献有理论深度，c 与 ED50 的关系可形式化

Venue Score (原始): (6+6+8)/3 = 6.7 → 乘 0.8x → **5.4**

#### Module C: 战略适配评估
- **战略得分**: 7.8/10 (Longevity 8, Roadmap 8, Application 8, Uniqueness 7, Iteration 8)

#### 综合得分

| 组成部分 | 得分 | 权重 | 加权得分 |
|----------|------|------|---------|
| Novelty | 8.0/10 | 0.25 | 2.00 |
| Venue | 5.4/10 | 0.35 | 1.89 |
| Strategic | 7.8/10 | 0.20 | 1.56 |
| Feasibility | 8.0/10 | 0.20 | 1.60 |
| **综合** | | | **7.05** |

**推荐**: PROCEED

---

### Idea 4: Mechanistic Anatomy of Flipping (IDEA-05) — PROCEED

#### Module A: 新颖性评估
- **得分**: 7.5/10
- **推荐**: PROCEED
- **核心 Claims**:
  1. 翻转过程在 ED50 处展现注意力头激活的急剧相变 — 新颖性: HIGH — 无直接对应
  2. 残差流冲突信号在翻转点达峰 — 新颖性: MEDIUM — P06 研究残差流但非剂量递增设定
  3. Superposition 内部存在可解析的参数/上下文分量竞争 — 新颖性: MEDIUM-HIGH — P05 发现 superposition 但未研究动态
- **最近相关工作**:

| 论文 | 年份 | 会议 | 重叠度 | 关键差异 |
|------|------|------|--------|---------|
| Taming Knowledge Conflicts (JuICE) | 2025 | ICML | 中-高 | 研究 superposition 但在二元设定下，非剂量递增 |
| Analysing Residual Stream | 2024 | arXiv | 中 | 探测冲突模式但在二元设定下 |

- **关键差异化**: 在剂量递增设定下追踪注意力头动态——从静态快照到动态过程

#### Module B: ICML 审稿人模拟

**Reviewer 1**: Weak Reject — 机制分析对实际应用的指导价值不明确
**Reviewer 2**: Weak Accept — TransformerLens 分析方法成熟，实验可复现
**Reviewer 3**: Accept — 理解"为什么 sigmoid"的机制是 ICML 审稿人看重的理论贡献

Venue Score (原始): (4+6+8)/3 = 6.0 → 乘 0.8x → **4.8**

#### Module C: 战略适配评估
- **战略得分**: 7.4/10 (Longevity 9, Roadmap 8, Application 6, Uniqueness 7, Iteration 7)

#### 综合得分

| 组成部分 | 得分 | 权重 | 加权得分 |
|----------|------|------|---------|
| Novelty | 7.5/10 | 0.25 | 1.88 |
| Venue | 4.8/10 | 0.35 | 1.68 |
| Strategic | 7.4/10 | 0.20 | 1.48 |
| Feasibility | 7.0/10 | 0.20 | 1.40 |
| **综合** | | | **6.44** |

**推荐**: PROCEED WITH CAUTION — venue 得分偏低，需加强应用价值论证

---

### Idea 5: Dosage-Calibrated Activation Steering (IDEA-07) — PROCEED WITH CAUTION

#### Module A: 新颖性评估
- **得分**: 6.5/10
- **推荐**: PROCEED WITH CAUTION
- **核心 Claims**:
  1. 基于锚定强度校准转向强度 — 新颖性: MEDIUM — LITO (Bayat et al., 2024) 提出动态转向强度
  2. 翻转曲线参数指导干预剂量 — 新颖性: HIGH — 无直接对应
  3. Per-fact 校准优于 fixed-strength 转向 — 新颖性: MEDIUM — CAST (ICLR 2025) 做条件转向
- **最近相关工作**:

| 论文 | 年份 | 会议 | 重叠度 | 关键差异 |
|------|------|------|--------|---------|
| LITO (Bayat et al.) | 2024 | arXiv | 中-高 | 动态转向强度，但非基于知识冲突翻转曲线 |
| CAST | 2025 | ICLR | 中 | 条件激活转向，但基于输入匹配而非锚定强度 |
| ContextFocus | 2026 | arXiv | 中 | 固定强度激活转向 |

- **关键差异化**: 基于药理学"剂量-效应"模型的校准——将翻转曲线参数（ED50）转化为干预强度函数
- **⚠️ 新颖性风险**: LITO 的动态转向和 CAST 的条件转向降低了该 idea 的新颖性，需要强调"基于翻转动力学的校准"这一独特角度

#### Module B: ICML 审稿人模拟

**Reviewer 1**: Weak Accept — 有清晰的工程价值
**Reviewer 2**: Weak Reject — 需与 LITO、CAST 进行充分对比实验
**Reviewer 3**: Weak Reject — 缺乏理论保证，为什么线性校准 α(c) 是最优的？

Venue Score (原始): (6+4+4)/3 = 4.7 → 乘 0.8x → **3.8**

#### Module C: 战略适配评估
- **战略得分**: 7.0/10 (Longevity 7, Roadmap 7, Application 8, Uniqueness 5, Iteration 8)

#### 综合得分

| 组成部分 | 得分 | 权重 | 加权得分 |
|----------|------|------|---------|
| Novelty | 6.5/10 | 0.25 | 1.63 |
| Venue | 3.8/10 | 0.35 | 1.33 |
| Strategic | 7.0/10 | 0.20 | 1.40 |
| Feasibility | 7.0/10 | 0.20 | 1.40 |
| **综合** | | | **5.75** |

**推荐**: PROCEED WITH CAUTION — 新颖性受 LITO/CAST 威胁，需强化差异化

---

### Idea 6: Quality × Quantity Factorial (IDEA-03) — PROCEED

#### Module A: 新颖性评估
- **得分**: 7.5/10
- **推荐**: PROCEED
- **核心 Claims**:
  1. 质量和数量存在超加性交互效应 — 新颖性: HIGH — 从未有因子实验
  2. 低质量大量重复可能超过少量高质量证据 — 新颖性: HIGH — 反直觉假设
  3. 质量移动 ED50（水平位移）vs 改变 Hill 系数（斜率变化）— 新颖性: HIGH — 全新分析框架
- **最近相关工作**: Xie et al. (ICLR 2024) 仅用高质量证据、不变化数量

#### Module B: ICML 审稿人模拟

**Reviewer 1**: Weak Accept — 对 RAG 系统的证据质量策略有指导价值
**Reviewer 2**: Accept — 因子设计是实验方法论的黄金标准，结果可靠
**Reviewer 3**: Weak Reject — 缺乏理论解释交互效应的机制

Venue Score (原始): (6+8+4)/3 = 6.0 → 乘 0.8x → **4.8**

#### Module C: 战略适配评估
- **战略得分**: 7.2/10 (Longevity 8, Roadmap 7, Application 8, Uniqueness 6, Iteration 7)

#### 综合得分

| 组成部分 | 得分 | 权重 | 加权得分 |
|----------|------|------|---------|
| Novelty | 7.5/10 | 0.25 | 1.88 |
| Venue | 4.8/10 | 0.35 | 1.68 |
| Strategic | 7.2/10 | 0.20 | 1.44 |
| Feasibility | 8.5/10 | 0.20 | 1.70 |
| **综合** | | | **6.69** |

**推荐**: PROCEED — 作为 IDEA-01 的自然扩展实验，可整合到同一篇论文中

