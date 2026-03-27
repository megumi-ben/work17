# 筛选后的研究 Ideas

**研究方向**: 上下文—参数知识冲突中的翻转曲线：重复证据剂量与参数锚定强度的受控测量
**日期**: 2026-03-20
**流程**: 生成 10 个 ideas → 可行性过滤(10→10) → 新颖性快速检查(10→10) → 影响力过滤(10→10) → Prof. He 四维过滤(10→6) → 反模式检查 → 6 个存活
**景观来源**: outputs/LANDSCAPE.md (完整文献调研)
**Codex thread ID**: N/A (⚠️ Codex MCP 不可用，使用 Claude 单模型模式)

---

## 存活 Ideas（按 Prof. He 综合得分降序排列）

### Rank 1: The Flipping Curve — Mapping Dose-Response Functions of Contextual Evidence in LLM Knowledge Conflicts (IDEA-01)
- **Thesis**: We show that LLM 知识冲突解决遵循 sigmoid 剂量-效应曲线，通过系统变化反事实证据段落数量并拟合 Hill 方程提取可解释的药理学参数（ED50, Hill 系数）。
- **Gap addressed**: G1 (缺少剂量-效应曲线的系统测量) + G3 (重复证据的边际效果未知)
- **Core mechanism**: 借鉴药理学剂量-效应框架。对 1000+ 事实在 8 个剂量水平（0,1,2,3,5,10,15,20 段证据）下测量翻转概率，拟合四参数 Hill 方程 P(flip) = E_max · d^n / (ED50^n + d^n)。
- **Non-obvious because**: 曲线形状可能不是 sigmoid（线性/阶梯/非单调都是可能的），但 softmax 天然产生类 sigmoid 行为且药理学/心理学普遍遵循 sigmoid，需要首次实证验证。
- **Contribution type**: empirical finding + new diagnostic
- **Risk**: LOW — 任何曲线形状都可发表
- **Effort**: 4-6 person-weeks
- **Closest work**: Xie et al. (ICLR 2024, "Stubborn Sloth") — delta: 他们仅测二元（单一证据 vs 无证据），我们测 8 个剂量水平的连续曲线
- **He Score**: Longevity 5 + Passion 3 + Application 4 + Uniqueness 5 = **17/20**
- **Anti-pattern flags**: 无
- **Quick novelty**: LIKELY NOVEL（搜索未发现任何剂量-效应曲线研究）
- **Why this ranks #1**: 该 idea 直接填补了领域中最核心的空白（G1），实验设计极其清晰（可在 1 周内完成骨架实验），风险极低（任何曲线形状都是新发现），且引入的药理学框架（ED50, Hill 系数）为该领域提供了全新的分析语言。

---

### Rank 2: The Illusory Truth Effect in LLMs — Does Verbatim Repetition Without New Information Shift Parametric Beliefs? (IDEA-08)
- **Thesis**: We show that 纯粹的逐字重复（无新信息）能/不能翻转 LLM 答案，揭示 LLM 是否展现类似人类的"虚假真实效应"（illusory truth effect）。
- **Gap addressed**: G3 (重复证据的边际效果未知) — 以极端方式
- **Core mechanism**: 将同一反事实句子复制 N 次（N=1,2,5,10,20,50），无任何变化。对照条件：(a) N 次 paraphrase，(b) N 次不相关填充。核心：纯重复是否有说服力？
- **Non-obvious because**: 认知心理学中人类确因重复而更相信信息。如果 LLM 也如此→揭示注意力机制缺陷；如果 LLM 免疫→挑战"LLM 像人类"的假设。
- **Contribution type**: empirical finding（任一结果都是高影响力发现）
- **Risk**: HIGH — 结果完全不可预测，但两种结果同等可发表
- **Effort**: 3-4 person-weeks
- **Closest work**: Xie et al. (ICLR 2024) — delta: 他们构造 coherent 新证据，我们测试纯 verbatim repetition
- **He Score**: Longevity 5 + Passion 3 + Application 4 + Uniqueness 5 = **17/20**
- **Anti-pattern flags**: 无
- **Quick novelty**: LIKELY NOVEL
- **Why this ranks #2**: 实验极其简单（3-4 周），但科学洞见极深——无论哪种结果都挑战现有假设。这是典型的"negative result equally publishable"设计。如果 LLM 确实展现 illusory truth effect，这将引发关于 LLM 安全性（重复虚假信息的危害）的广泛讨论。

---

### Rank 3: Parametric Anchoring Strength as a Predictive Variable — An Operational Definition via Probing Confidence (IDEA-02)
- **Thesis**: We show that 模型对参数答案的内部置信度（通过隐藏状态探针测量）可预测翻转曲线的 ED50，提供了"参数锚定强度"的首个可操作定义。
- **Gap addressed**: G2 (参数锚定强度缺乏可操作定义和测量)
- **Core mechanism**: 提供上下文前探测隐藏状态置信度 c ∈ [0,1]。对每个事实测翻转曲线提取 ED50。检验 c 与 ED50 的相关性。若成立，c 即为参数锚定强度的可操作度量。
- **Non-obvious because**: softmax 置信度校准很差，但残差流探针（P06, P14）已证明在冲突检测上远优于输出层。
- **Contribution type**: new formulation + empirical finding
- **Risk**: MEDIUM — 相关性可能不强，但弱相关也有价值
- **Effort**: 5-7 person-weeks
- **Closest work**: Ni et al. (2025, "Knowledge Popularity") — delta: 他们用外部频率指标预测 QA 性能，我们用内部探针预测翻转阈值
- **He Score**: Longevity 4 + Passion 3 + Application 4 + Uniqueness 4 = **15/20**
- **Anti-pattern flags**: 无
- **Quick novelty**: LIKELY NOVEL
- **Why this ranks #3**: 为整个领域提供了一个急需的操作性定义。类比物理学——在有了温度的精确定义之前，热力学无法发展。参数锚定强度同理。

---

### Rank 4: Phase Transition or Gradual Shift? Mechanistic Anatomy of the Flipping Process Under Graded Evidence Dosage (IDEA-05)
- **Thesis**: We show that 翻转过程在 ED50 点展现注意力头激活的急剧相变（而非渐变线性交叉），揭示了翻转曲线 sigmoid 形状的机制基础。
- **Gap addressed**: G1 (机制层面) + 机制可解释性主题
- **Core mechanism**: 使用 TransformerLens 逐层追踪 memory heads 和 context heads 的激活，观察其随剂量的连续变化。分析"交叉点"是否对应行为 ED50，以及残差流冲突信号（P06）是否在交叉点达峰。
- **Non-obvious because**: P05 发现 superposition，可能不存在简单交叉——但在叠加头内部可能仍存在可解析的参数/上下文分量竞争。
- **Contribution type**: empirical finding + mechanistic insight
- **Risk**: MEDIUM-HIGH — 机制分析可能不够清晰
- **Effort**: 8-12 person-weeks
- **Closest work**: Li et al. (ICML 2025, "JuICE") — delta: 他们研究二元冲突下的 superposition，我们追踪剂量递增过程中的连续动态
- **He Score**: Longevity 5 + Passion 3 + Application 3 + Uniqueness 4 = **15/20**
- **Anti-pattern flags**: 无
- **Quick novelty**: NEEDS DEEPER CHECK（P05 和 P11 研究相关机制，但非剂量递增设定）
- **Why this ranks #4**: 如果成功，将翻转曲线从纯行为观察提升到机制理解。ICML 审稿人特别看重机制可解释性贡献。

---

### Rank 5: Dosage-Calibrated Activation Steering — From Flipping Curves to Precision Context-Faithfulness Interventions (IDEA-07)
- **Thesis**: We show that 基于每个事实的参数锚定强度校准激活转向强度，比固定强度转向在 context-faithfulness 基准上提升 15-25%。
- **Gap addressed**: G7 (从翻转曲线到校准干预的桥梁)
- **Core mechanism**: 为每个事实估计锚定强度 c（探针），将转向强度设为 α(c) = α_base + β · c。高锚定→强干预，低锚定→轻干预。在 ConFiQA 和 ConflictBank 上评估。
- **Non-obvious because**: 过度干预低锚定事实可能导致过度依赖上下文（包括错误上下文），即"药物过量"。
- **Contribution type**: new method
- **Risk**: MEDIUM-HIGH — 需要 IDEA-01 和 IDEA-02 的结果作为前提
- **Effort**: 8-10 person-weeks
- **Closest work**: Anand et al. (2026, ContextFocus) — delta: 他们使用固定强度，我们动态校准
- **He Score**: Longevity 4 + Passion 3 + Application 5 + Uniqueness 3 = **15/20**
- **Anti-pattern flags**: ⚠️ 轻度 "A+B stitching" 风险（翻转曲线 + 激活转向），但校准机制本身是非平凡的新贡献
- **Quick novelty**: LIKELY NOVEL
- **Why this ranks #5**: 将翻转曲线的科学理解转化为工程价值——对 RAG 系统有直接的实际应用。

---

### Rank 6: Quality × Quantity — A Factorial Design Disentangling Evidence Coherence from Evidence Repetition (IDEA-03)
- **Thesis**: We show that 证据质量和数量存在超加性交互效应，质量作为数量边际效果的乘数。
- **Gap addressed**: G4 (证据质量 vs 数量的解耦)
- **Core mechanism**: 3×4 因子设计（3 质量水平 × 4 数量水平），500+ 事实完全交叉实验。分析主效应、交互效应、质量对 sigmoid 曲线参数的影响。
- **Non-obvious because**: 可能的惊人发现——低质量证据大量重复可能超过少量高质量证据（类似广告 mere exposure effect）。
- **Contribution type**: empirical finding
- **Risk**: LOW — 因子设计几乎必然发现显著效应
- **Effort**: 5-7 person-weeks
- **Closest work**: Xie et al. (ICLR 2024) — delta: 他们只用高质量且不变化数量
- **He Score**: Longevity 4 + Passion 3 + Application 4 + Uniqueness 3 = **14/20**
- **Anti-pattern flags**: 无
- **Quick novelty**: LIKELY NOVEL
- **Why this ranks #6**: 实验设计扎实，结果可靠，但独立新颖性略低于前几名——可作为 IDEA-01 的自然扩展。

---

## 淘汰 Ideas

| # | Idea | 淘汰阶段 | 原因 |
|---|------|----------|------|
| IDEA-04 | Universal Flipping Laws (跨模型 Hill 方程) | He Filter | 得分 14/20，但 ⚠️ scale-dependent 风险——需要大量计算资源测试 8+ 模型；作为 IDEA-01 的扩展更合适 |
| IDEA-06 | Position-Weighted Dosage (位置×剂量交互) | He Filter | 得分 12/20 (临界)——Longevity 3（较增量）, Uniqueness 3（任何团队可做）。可作为 IDEA-01 的一个消融实验 |
| IDEA-09 | Anchoring Decay (记忆干扰模型) | He Filter | 得分 13/20——Application 2（理论框架在 ICML 的实际应用价值不确定）。⚠️ "Overly niche" 风险 |
| IDEA-10 | ConflictDose Benchmark | He Filter | 得分 13/20——Longevity 3（benchmark 很快过时）, Uniqueness 3（构造方法不独特）。更适合作为 IDEA-01 的附带产出 |

---

## 存活 Ideas 风险分布

| 风险级别 | 数量 | Ideas |
|----------|------|-------|
| HIGH | 1 | IDEA-08 (Illusory Truth Effect) |
| MEDIUM-HIGH | 2 | IDEA-05 (Mechanistic Anatomy), IDEA-07 (Dosage-Calibrated Steering) |
| MEDIUM | 1 | IDEA-02 (Anchoring Strength Definition) |
| LOW | 2 | IDEA-01 (Flipping Curve), IDEA-03 (Quality × Quantity Factorial) |

---

## 建议的下一步

1. 运行 `/idea-screen` 对 top 6 ideas 进行深度多维筛选（新颖性验证 + 审稿人模拟 + 战略评估）
2. 运行 `/idea-refine` 对 Rank 1-2 ideas 进行迭代精炼至 venue-ready
3. **核心推荐**: IDEA-01 (Flipping Curve) 应作为论文的核心贡献，IDEA-08 (Illusory Truth) 和 IDEA-02 (Anchoring Strength) 可作为同一论文的关键扩展实验，构成一篇完整的 ICML 论文

---

## 方法论说明
- 头脑风暴模型：Claude (单模型模式 — Codex MCP 不可用，多样性可能降低)
- 过滤流程：可行性 → 新颖性快速检查 → 影响力 → Prof. He 四维 (阈值: 12/20) → 反模式检查
- 新颖性检查为快速检查（每个 idea 2-3 次搜索）；运行 `/idea-screen` 可获得深度新颖性验证
- Prof. He 得分为研究者无关评估（用户未提供偏好信息，Passion 维度默认 3 分）
