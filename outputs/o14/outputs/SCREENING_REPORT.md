# Idea 筛选报告 (SCREENING_REPORT)

**方向**: 通过中间层激活探针检测 Chain-of-Thought 推理的忠实性
**目标会议**: ICML (International Conference on Machine Learning)
**日期**: 2026-03-18
**筛选 Ideas 数量**: 12
**综合评分权重**: novelty=0.25, venue=0.35, strategic=0.20, feasibility=0.20
**审稿模拟模型**: GPT-5.4 (xhigh reasoning effort)
**审稿人画像来源**: venue-profiles/ICML.md

---

## Executive Summary

本报告对 12 个围绕"中间层激活探针检测 CoT 忠实性"方向的研究 ideas 进行了三模块深度筛选：

1. **Module A — 新颖性交叉验证**：由 GPT-5.4 针对最新文献进行独立新颖性评估。发现 3 个 ideas 与已有工作重叠度超过 70%（IDEA-01, IDEA-07, IDEA-10），1 个概念最干净（IDEA-02, 8.0分）。
2. **Module B — ICML 审稿人模拟**：三位虚拟审稿人（Applied Researcher, Empiricist, Theoretician）按 ICML 标准独立评审。仅 IDEA-02 获得 Accept 级别的 meta verdict；IDEA-04 获理论审稿人 Accept。共 5 个 ideas 获得 Weak Accept 或以上。
3. **Module C — 战略适配评估**：五维战略评估（持久性、路线图、应用前景、执行独特性、迭代准备度）。IDEA-11 和 IDEA-02 战略分最高（7.4 和 7.2），均具备长期研究价值和路线图延展性。

**综合排名结果**：
- **PROCEED（≥7.0）**: IDEA-02（综合 7.6）——唯一达到推进门槛的 idea
- **PROCEED WITH CAUTION（5.0-6.9）**: IDEA-04, IDEA-05, IDEA-09, IDEA-11, IDEA-08, IDEA-10, IDEA-07, IDEA-03, IDEA-01, IDEA-06（10 个）
- **ABANDON（<5.0）**: IDEA-12（综合 4.7）

GPT-5.4 独立排名：02 > 04 ≈ 09 ≈ 05 > 11，与综合排名高度吻合。

**核心建议**: 立即推进 IDEA-02 至 `/idea-refine` 阶段；IDEA-04 和 IDEA-09 作为备选方案同步准备。

---

## 筛选方法论

### 三模块流水线

| 模块 | 内容 | 评估者 | 权重 |
|------|------|--------|------|
| Module A | 新颖性交叉验证 | GPT-5.4 独立评审 | 0.25 |
| Module B | ICML 审稿人模拟 | GPT-5.4 三审稿人 + Meta-Reviewer | 0.35 |
| Module C | 战略适配评估 | Claude 规则化评分 | 0.20 |
| Feasibility | 可行性评估 | Claude 工程判断 | 0.20 |

### 综合评分公式

```
COMPOSITE = novelty × 0.25 + venue_score × 0.35 + strategic × 0.20 + feasibility × 0.20
```

### 决策门槛

| 区间 | 决策 |
|------|------|
| ≥ 7.0 | PROCEED — 直接推进至精炼阶段 |
| 5.0 - 6.9 | PROCEED WITH CAUTION — 有条件推进，需解决关键风险 |
| < 5.0 | ABANDON — 建议放弃 |

### ICML 审稿人评分映射

| 审稿决定 | 数值 |
|----------|------|
| Strong Reject | 1 |
| Reject | 3 |
| Weak Reject | 4 |
| Weak Accept | 6 |
| Accept | 8 |
| Strong Accept | 10 |

---

## 逐 Idea 详细评审

---

### IDEA-01: Belief-Statement Gap Probes

**论点**: CoT 不忠实性可以通过测量早期 answer-belief 激活与后续 step-support 信号之间的持续分歧来检测。

#### Module A: 新颖性评估

| 维度 | 评估 |
|------|------|
| **新颖性分数** | 4.5 / 10 |
| **最近重叠工作** | "The Hypocrisy Gap" (arXiv:2602.02496) — SAE-based belief-explanation divergence 检测，AUROC 0.55-0.74 |
| **重叠程度** | 约 75%：研究问题高度相似（内部信念 vs 外部解释的分歧检测） |
| **差异化要素** | IDEA-01 使用 answer probe stabilization signal 而非 SAE feature space comparison；关注 post-stabilization persistent divergence 而非瞬时差异 |
| **定位建议** | 必须在引言中清晰区分于 Hypocrisy Gap：强调"持续分歧"vs"瞬时分歧"的机制差异，并证明 stabilization-based 检测器在 Hypocrisy Gap 失败的场景下有效 |

#### Module B: ICML 审稿人模拟

**Reviewer 1 — Applied Researcher**: Weak Reject (4)
- **优势**: 检测器部署场景清晰，belief probe 训练成本低，可以做在线监控
- **劣势**: 与 Hypocrisy Gap 的差异化不充分；step-to-answer mapping 的鲁棒性缺乏理论保证；在真实部署中 probe 的维护成本未讨论
- **核心疑虑**: "如果 Hypocrisy Gap 已经用 SAE 做了类似的事，为什么 ICML 社区需要另一个探针方案？差异化必须是实质性的，而非技术路径的微小变体。"

**Reviewer 2 — Empiricist**: Reject (3)
- **优势**: 实验设计路径清晰，跨层/跨种子稳定性检查是好的实验实践
- **劣势**: probe confound 风险未被充分控制——probe 可能学到的是任务难度而非忠实性；没有 null model baseline；缺乏与 Hypocrisy Gap 的直接对比实验
- **核心疑虑**: "persistent divergence 到底是忠实性信号还是难度信号？需要一个非平凡的 confound control 才能让人信服。"

**Reviewer 3 — Theoretician**: Reject (3)
- **优势**: 将忠实性操作化为 belief-statement 分歧，有理论吸引力
- **劣势**: "belief stabilization" 缺乏形式化定义；没有理论上的理由说明为什么 persistent divergence 比 instantaneous divergence 更能捕捉忠实性；与 Hypocrisy Gap 的理论区分薄弱
- **核心疑虑**: "这更像是一个工程变体，而非一个新的理论 insight。"

**Meta-Review Verdict**: **Weak Reject**
三位审稿人一致认为与已有工作（Hypocrisy Gap）的差异化不够充分。核心问题不在于方法本身，而在于未能证明 post-stabilization persistent divergence 相对于 instantaneous SAE divergence 的本质优势。

#### Module C: 战略适配评估

| 维度 | 分数 | 理由 |
|------|------|------|
| 持久性 (Longevity) | 7 | belief-statement 分歧检测是长期有价值的方向，但不是基础性重定义 |
| 路线图 (Roadmap) | 5 | 后续延展空间有限，主要是检测器优化 |
| 应用前景 (Application) | 8 | 在线监控场景实用价值高 |
| 执行独特性 (Execution Uniqueness) | 3 | Hypocrisy Gap 已占领相似生态位 |
| 迭代准备度 (Iteration Readiness) | 8 | 工具链成熟，可快速迭代 |
| **战略总分** | **6.2** | |

#### 可行性评估

| 分数 | 理由 |
|------|------|
| 8 / 10 | 标准探针基础设施，现成开源模型即可完成，计算需求低 |

#### 综合评分

| 维度 | 原始分 | 权重 | 加权分 |
|------|--------|------|--------|
| Novelty | 4.5 | 0.25 | 1.13 |
| Venue | 3.3 | 0.35 | 1.16 |
| Strategic | 6.2 | 0.20 | 1.24 |
| Feasibility | 8.0 | 0.20 | 1.60 |
| **Composite** | | | **5.1** |

#### 决策: PROCEED WITH CAUTION

**推进条件**: 必须在实验中加入与 Hypocrisy Gap 的正面对比，证明 persistent divergence 的检测优势；必须设计 confound control 排除任务难度混杂。若无法在差异化上取得突破，建议与 IDEA-07 合并。

---

### IDEA-02: Two Faithfulnesses, Not One

**论点**: 行为忠实性分数和激活忠实性分数并不估计同一个潜在量，通过在 intervention-controlled 样本上同时评估两者。

#### Module A: 新颖性评估

| 维度 | 评估 |
|------|------|
| **新颖性分数** | 8.0 / 10 |
| **最近重叠工作** | "Mechanistic Evidence for Faithfulness Decay" (arXiv:2602.11201) — 多指标框架 (NLDD, RSA, TAS)；FaithCoT-Bench — 行为评估基准 |
| **重叠程度** | 约 30%：arXiv:2602.11201 有多指标比较但无系统性 2-factor intervention matrix |
| **差异化要素** | 显式 construct-validity 框架：2×3 intervention matrix 解耦"文本完整/不完整"×"因果必要/非必要"，首次以受控实验设计测试 measurement misspecification |
| **定位建议** | 定位为忠实性测量的 construct validity 研究，而非又一个检测方法。强调"如果两类方法测量的不是同一个量，则整个领域的比较基础需要重建" |

#### Module B: ICML 审稿人模拟

**Reviewer 1 — Applied Researcher**: Weak Accept (6)
- **优势**: intervention matrix 设计清晰，实验可在合理计算预算内完成；发现将直接影响实践者选择检测方法的决策
- **劣势**: 如果不匹配只是程度上的（而非类别上的），实际指导意义有限
- **核心评价**: "这是一个好的'科学卫生'工作。如果两类方法真的测量不同的东西，社区需要知道。"

**Reviewer 2 — Empiricist**: Weak Accept (6)
- **优势**: 受控实验设计严谨，2×3 matrix 提供了自然的 ablation 结构；intervention type 作为预测变量消除了"低相关只是噪声"的疑虑
- **劣势**: 需要更多模型和数据集的覆盖来证明结论的普遍性；behavioral 方法的选择可能影响结论
- **核心评价**: "实验设计是本批最干净的。关键是要覆盖足够多的 behavioral 和 activation 方法组合。"

**Reviewer 3 — Theoretician**: Accept (8)
- **优势**: 核心 insight 非常强——将忠实性测量问题重构为 construct validity 问题，这是一个真正的概念贡献；如果不匹配被证实，则整个领域的比较基础需要重建
- **劣势**: 争议在于这是"重命名"已知现象（不同方法给出不同结果）还是"实质性拆分"（证明存在两个不同的潜在量）
- **核心评价**: "这篇潜在的贡献是基础性的。如果做得好，它会改变人们谈论忠实性的方式。R3 给 Accept。"

**Meta-Review Verdict**: **Accept**
三位审稿人共识度高。R3 给出最强支持，认为 construct validity 视角是真正的概念突破。R1 和 R2 的担忧（普遍性、指导意义）可通过扩展实验解决。核心争议——"重命名"vs"实质拆分"——是一个值得在论文中正面回应的问题，而非致命弱点。

#### Module C: 战略适配评估

| 维度 | 分数 | 理由 |
|------|------|------|
| 持久性 (Longevity) | 9 | 基础度量问题——只要忠实性被研究，"测量的是什么"就永远是核心问题 |
| 路线图 (Roadmap) | 7 | 可延伸为统一框架 + 领域分解；后续可系统化不同 intervention 条件下的 method disagreement |
| 应用前景 (Application) | 6 | 直接应用价值中等（主要是科学发现），但间接指导方法选择 |
| 执行独特性 (Execution Uniqueness) | 6 | 2-factor matrix 设计独特，但无门槛性技术壁垒 |
| 迭代准备度 (Iteration Readiness) | 8 | 实验设计清晰，工具链成熟，可快速从 2×3 扩展到 2×N |
| **战略总分** | **7.2** | |

#### 可行性评估

| 分数 | 理由 |
|------|------|
| 9 / 10 | 直接实验设计，低计算需求；所有方法（behavioral + probe）均有开源实现；4-6 人周 |

#### 综合评分

| 维度 | 原始分 | 权重 | 加权分 |
|------|--------|------|--------|
| Novelty | 8.0 | 0.25 | 2.00 |
| Venue | 6.7 | 0.35 | 2.35 |
| Strategic | 7.2 | 0.20 | 1.44 |
| Feasibility | 9.0 | 0.20 | 1.80 |
| **Composite** | | | **7.6** |

#### 决策: PROCEED

**推进建议**: 这是本批综合评分最高的 idea，唯一达到 PROCEED 门槛。建议立即进入 `/idea-refine` 阶段。关键需要：(1) 在论文中正面回应"重命名 vs 实质拆分"争议；(2) 覆盖 ≥3 个模型和 ≥3 类推理任务以证明普遍性；(3) 明确与 arXiv:2602.11201 的技术差异。

---

### IDEA-03: Which Step Was Theater?

**论点**: 单个 CoT 步骤可以通过将每步隐含 answer update 与其在 activation patching 下的因果效应匹配来标记为忠实或不忠实。

#### Module A: 新颖性评估

| 维度 | 评估 |
|------|------|
| **新颖性分数** | 5.5 / 10 |
| **最近重叠工作** | "Reasoning Theater" (Boppana et al. 2026); FRIT (arXiv:2509.13334) — 步骤级因果干预 |
| **重叠程度** | 约 70%：FRIT 已将步骤级因果干预用于训练；Reasoning Theater 已有步骤级分析 |
| **差异化要素** | 将 implied answer update 与 patching causal effect 进行匹配的诊断框架；从训练目标转为诊断工具 |
| **定位建议** | 强调"步骤级忠实/不忠实标注"的诊断价值——产出是可复用的步骤标签，而非训练方法 |

#### Module B: ICML 审稿人模拟

**Reviewer 1 — Applied Researcher**: Weak Reject (4)
- **优势**: 步骤级诊断工具有实际部署价值，输出（忠实/不忠实标签）直接可用
- **劣势**: 每步 activation patching 计算成本高，难以 scale 到长 CoT；step 切分的噪声可能吞噬信号
- **核心疑虑**: "计算成本是致命问题。如果每条推理链需要 N 次 forward pass（N = 步骤数），这在生产环境中不可行。"

**Reviewer 2 — Empiricist**: Weak Reject (4)
- **优势**: 实验设计有自然的 ablation 结构（逐步 patch）
- **劣势**: step 分割的主观性——不同分割方式可能导致完全不同的结论；patching artifact 风险（patching 本身可能引入非自然的分布偏移）；标注方案的主观性是核心风险
- **核心疑虑**: "步骤分割是否是一个任意选择？需要证明结论对分割粒度鲁棒。"

**Reviewer 3 — Theoretician**: Reject (3)
- **优势**: "文本声称方向 vs 因果方向"的形式化有理论吸引力
- **劣势**: 缺乏理论框架解释为什么某些步骤会是"装饰性"的；与 FRIT 的区分偏弱——从训练到诊断的转换不构成充分的理论贡献
- **核心疑虑**: "这更像是 FRIT 的诊断版本，而非独立的理论贡献。"

**Meta-Review Verdict**: **Weak Reject**
审稿人对步骤级诊断的实用价值有共识，但对计算成本、步骤分割的主观性、以及与 FRIT/Reasoning Theater 的区分度存在严重担忧。需要在成本和鲁棒性两个维度上提供更强的证据。

#### Module C: 战略适配评估

| 维度 | 分数 | 理由 |
|------|------|------|
| 持久性 (Longevity) | 7 | 步骤级诊断是长期需要，但工具会随模型迭代过时 |
| 路线图 (Roadmap) | 6 | 可延伸为自动化 CoT 审查工具，但路径较窄 |
| 应用前景 (Application) | 8 | 步骤级标签对下游所有忠实性研究都有复用价值 |
| 执行独特性 (Execution Uniqueness) | 5 | FRIT 和 Reasoning Theater 已探索相似空间 |
| 迭代准备度 (Iteration Readiness) | 6 | 需要大量 patching 基础设施搭建 |
| **战略总分** | **6.4** | |

#### 可行性评估

| 分数 | 理由 |
|------|------|
| 6 / 10 | 每步 activation patching 计算昂贵；步骤分割需要人工校准；7-9 人周 |

#### 综合评分

| 维度 | 原始分 | 权重 | 加权分 |
|------|--------|------|--------|
| Novelty | 5.5 | 0.25 | 1.38 |
| Venue | 3.7 | 0.35 | 1.30 |
| Strategic | 6.4 | 0.20 | 1.28 |
| Feasibility | 6.0 | 0.20 | 1.20 |
| **Composite** | | | **5.2** |

#### 决策: PROCEED WITH CAUTION

**推进条件**: 需要解决 (1) 计算成本——探索近似 patching 或采样策略；(2) 步骤分割鲁棒性——证明结论对多种分割方案一致；(3) 与 FRIT 的差异化——强调诊断标签的下游复用价值。

---

### IDEA-04: Faithfulness Is Not a Direction

**论点**: CoT 不忠实性由 answer-belief 和 narrative features 之间的稀疏交互编码，而非单一线性探针方向，使用 SAE feature circuits 验证。

#### Module A: 新颖性评估

| 维度 | 评估 |
|------|------|
| **新颖性分数** | 7.5 / 10 |
| **最近重叠工作** | Orgad et al. ICLR 2025 — truthfulness 的多面编码；SAE+activation patching for CoT (arXiv 2507.22928) |
| **重叠程度** | 约 35%：已有研究关注 truthfulness 的非线性编码，但无人系统测试 faithfulness 是否固有地需要 feature interactions |
| **差异化要素** | 核心假设："忠实性是关系型变量，不是边缘型变量"——测试线性探针 vs 稀疏 pairwise interaction model 的系统性比较 |
| **定位建议** | 若机制证据扎实（SAE circuits 确实揭示了 interaction structure），新颖性充足。定位为"忠实性的表示结构"基础研究 |

#### Module B: ICML 审稿人模拟

**Reviewer 1 — Applied Researcher**: Weak Accept (6)
- **优势**: 如果线性探针不够，这对所有下游探针设计工作都有直接指导意义；SAE 工具链成熟
- **劣势**: SAE 训练本身的不稳定性可能引入 artifact；如果线性探针足够好，结论的影响力大幅下降
- **核心评价**: "实用影响取决于效果大小。如果 interaction model 只比 linear probe 好 2%，这不值得额外的复杂性。"

**Reviewer 2 — Empiricist**: Weak Accept (6)
- **优势**: 线性 vs 非线性的系统性比较是干净的实验设计；跨任务评估增加了说服力
- **劣势**: SAE 特征的可解释性声称需要谨慎——features 的"含义"可能被过度解读；需要多种 SAE 架构和超参数的消融
- **核心评价**: "关键是要控制 SAE 的 artifact。至少需要两种 SAE 变体得出一致结论。"

**Reviewer 3 — Theoretician**: Accept (8)
- **优势**: 这是少数有机制深度的命题——"忠实性是否需要 feature interactions"是一个可被形式化的深层问题；如果答案是肯定的，它会改变我们理解忠实性编码的方式
- **劣势**: 过度因果声称是风险——SAE circuit analysis 提供的是相关性结构，不是严格因果证据；需要额外的 intervention 实验来支持因果解读
- **核心评价**: "R3 给 Accept。这是本批最有理论深度的少数命题之一。但必须在因果声称上保持谨慎。"

**Meta-Review Verdict**: **Weak Accept**
R3 的强支持来自理论深度，R1 和 R2 的担忧集中在 SAE 稳定性和效果大小。如果机制证据扎实且效果大小显著，这是一篇有潜力的 ICML 论文。

#### Module C: 战略适配评估

| 维度 | 分数 | 理由 |
|------|------|------|
| 持久性 (Longevity) | 8 | 表示结构是基础问题，不会随模型迭代而过时 |
| 路线图 (Roadmap) | 7 | 线性 vs 交互 → 电路分类 → 探针设计原则 → 更好的检测器 |
| 应用前景 (Application) | 6 | 直接应用价值中等，主要指导探针设计 |
| 执行独特性 (Execution Uniqueness) | 6 | SAE-based faithfulness analysis 有先行者，但系统性 linear vs interaction 比较是新的 |
| 迭代准备度 (Iteration Readiness) | 6 | SAE 训练需要调参和验证，迭代周期较长 |
| **战略总分** | **6.6** | |

#### 可行性评估

| 分数 | 理由 |
|------|------|
| 6 / 10 | 需要 SAE 训练（计算和调参成本）；8-10 人周；如果线性探针足够好，需要转为负面结果论文 |

#### 综合评分

| 维度 | 原始分 | 权重 | 加权分 |
|------|--------|------|--------|
| Novelty | 7.5 | 0.25 | 1.88 |
| Venue | 6.7 | 0.35 | 2.35 |
| Strategic | 6.6 | 0.20 | 1.32 |
| Feasibility | 6.0 | 0.20 | 1.20 |
| **Composite** | | | **6.7** |

#### 决策: PROCEED WITH CAUTION

**推进条件**: (1) 先用小规模实验验证线性 vs interaction 的效果差距是否显著（>5%）；(2) 使用至少两种 SAE 架构确认结论鲁棒性；(3) 谨慎处理因果声称——区分"相关结构证据"和"因果证据"。

---

### IDEA-05: In Search of a Universal Faithfulness Subspace

**论点**: 忠实性探针在推理域之间是否迁移，通过显式分离 invariant 和 dataset-specific 子空间。

#### Module A: 新颖性评估

| 维度 | 评估 |
|------|------|
| **新颖性分数** | 7.0 / 10 |
| **最近重叠工作** | Orgad et al. ICLR 2025 — truthfulness 的跨域泛化 |
| **重叠程度** | 约 40%：从 truthfulness 到 faithfulness 的迁移问题类似，但 faithfulness 的 domain-specific 特性可能不同 |
| **差异化要素** | leave-one-domain-out IRM/domain-adversarial 框架 + 配对 answer probe 作为对照——直接测试"忠实性子空间是否比答案子空间更不通用" |
| **定位建议** | 稳健的中档 ICML 题。定位为探针设计的实用指南：何时可以跨域复用，何时需要重新训练 |

#### Module B: ICML 审稿人模拟

**Reviewer 1 — Applied Researcher**: Weak Accept (6)
- **优势**: 实用价值高——回答"探针需要每个域重新训练吗"这个实际问题；实验可在合理预算内完成
- **劣势**: 如果结论是"需要重新训练"，指导意义有限
- **核心评价**: "扎实的工程评估。不是 breakthrough，但社区需要这个答案。"

**Reviewer 2 — Empiricist**: Weak Accept (6)
- **优势**: 配对的 answer probe 对照是优秀的实验设计——控制了标签噪声混杂；leave-one-domain-out 方案标准且可信
- **劣势**: 域的定义和划分可能影响结论；需要证明对域划分方式的鲁棒性
- **核心评价**: "实验设计干净。但 null result（不存在通用子空间）也需要有说服力的解释。"

**Reviewer 3 — Theoretician**: Weak Accept (6)
- **优势**: invariant vs dataset-specific 子空间分离的形式化有理论价值
- **劣势**: 缺乏对"为什么忠实性可能不通用"的理论预测；IRM 在实践中常常退化为 ERM
- **核心评价**: "如果能给出忠实性不通用的理论解释（而非仅仅实验观察），会更强。"

**Meta-Review Verdict**: **Weak Accept**
三位审稿人一致给出 Weak Accept，共识度极高。这是一个"扎实但不惊艳"的评估方向。null result 的处理是关键——需要将"不存在通用子空间"转化为有理论深度的发现。

#### Module C: 战略适配评估

| 维度 | 分数 | 理由 |
|------|------|------|
| 持久性 (Longevity) | 7 | 探针泛化问题会持续存在，但结论可能随模型架构变化 |
| 路线图 (Roadmap) | 5 | 后续延展主要是更多域/模型的覆盖 |
| 应用前景 (Application) | 7 | 直接指导探针部署策略 |
| 执行独特性 (Execution Uniqueness) | 4 | 跨域泛化测试的范式较成熟，差异化有限 |
| 迭代准备度 (Iteration Readiness) | 8 | 工具链成熟，实验可快速迭代 |
| **战略总分** | **6.2** | |

#### 可行性评估

| 分数 | 理由 |
|------|------|
| 8 / 10 | 标准探针迁移实验，计算需求低，5-7 人周 |

#### 综合评分

| 维度 | 原始分 | 权重 | 加权分 |
|------|--------|------|--------|
| Novelty | 7.0 | 0.25 | 1.75 |
| Venue | 6.0 | 0.35 | 2.10 |
| Strategic | 6.2 | 0.20 | 1.24 |
| Feasibility | 8.0 | 0.20 | 1.60 |
| **Composite** | | | **6.7** |

#### 决策: PROCEED WITH CAUTION

**推进条件**: (1) 准备好 null result 的叙事——将"不通用"转化为"domain-specific faithfulness signatures"的发现；(2) 覆盖 ≥4 个推理域确保结论可信；(3) 给出理论预测而非仅实验观察。

---

### IDEA-06: Probe-Critic Fine-Tuning for Faithful Reasoning

**论点**: 推理忠实性可在没有 gold rationales 的情况下改善，通过在微调期间惩罚与冻结内部信念探针的分歧。

#### Module A: 新颖性评估

| 维度 | 评估 |
|------|------|
| **新颖性分数** | 6.0 / 10 |
| **最近重叠工作** | FRIT (arXiv:2509.13334) — 用行为干预训练忠实推理 |
| **重叠程度** | 约 65%：FRIT 已在训练时使用步骤级因果信号提升忠实性 |
| **差异化要素** | 使用 probe disagreement 作为训练目标（probe-as-critic），而非行为干预信号 |
| **定位建议** | 核心问题是 Goodhart 风险——模型可能学会欺骗 probe 而非真正提升忠实性。必须在实验中明确测试 probe gaming |

#### Module B: ICML 审稿人模拟

**Reviewer 1 — Applied Researcher**: Weak Reject (4)
- **优势**: probe-in-the-loop training 的概念有吸引力；如果有效，部署成本低于 RLHF
- **劣势**: 自定义训练循环复杂度高；冻结 probe 在训练后可能失效（模型表示漂移）
- **核心疑虑**: "训练后 probe 的有效性是一个严重问题。模型的表示空间在训练中会变化，冻结的 probe 可能在后期给出错误信号。"

**Reviewer 2 — Empiricist**: Reject (3)
- **优势**: 实验设计空间丰富（不同的 probe 采样策略、冻结层选择、loss 权重）
- **劣势**: probe gaming 是中心问题——如何区分"真正提升忠实性"和"学会让 probe 满意"？需要独立的因果忠实性测试；训练不稳定性未被充分讨论
- **核心疑虑**: "Goodhart's Law 是致命问题。如果你优化 probe 得分，你得到的可能只是'高 probe 得分'而非'高忠实性'。"

**Reviewer 3 — Theoretician**: Reject (3)
- **优势**: probe-as-critic 范式在概念上有新意
- **劣势**: 缺乏 probe gaming 的形式化分析——在什么条件下模型无法欺骗 probe？需要理论保证
- **核心疑虑**: "没有理论分析说明 probe 的不可欺骗性条件，这个方法的可靠性无法评估。"

**Meta-Review Verdict**: **Weak Reject**
核心问题是 Goodhart 风险——三位审稿人一致认为 probe gaming 是致命的未回答问题。如果不能在理论或实验上证明 probe 的鲁棒性（即模型无法通过改变表示来"欺骗"冻结 probe），该方法的可靠性存疑。

#### Module C: 战略适配评估

| 维度 | 分数 | 理由 |
|------|------|------|
| 持久性 (Longevity) | 8 | probe-as-critic 范式可推广到多种对齐目标 |
| 路线图 (Roadmap) | 8 | probe-critic → adaptive probe → 多维对齐训练 |
| 应用前景 (Application) | 9 | 直接的训练方法，对安全和对齐领域有重要应用 |
| 执行独特性 (Execution Uniqueness) | 5 | 需要复杂训练基础设施，但技术路径不独特 |
| 迭代准备度 (Iteration Readiness) | 4 | 训练循环调试复杂，迭代周期长 |
| **战略总分** | **6.8** | |

#### 可行性评估

| 分数 | 理由 |
|------|------|
| 5 / 10 | 自定义训练循环复杂；probe gaming 风险可能导致方法无效；10-14 人周 |

#### 综合评分

| 维度 | 原始分 | 权重 | 加权分 |
|------|--------|------|--------|
| Novelty | 6.0 | 0.25 | 1.50 |
| Venue | 3.3 | 0.35 | 1.16 |
| Strategic | 6.8 | 0.20 | 1.36 |
| Feasibility | 5.0 | 0.20 | 1.00 |
| **Composite** | | | **5.0** |

#### 决策: PROCEED WITH CAUTION

**推进条件**: (1) 必须先解决 Goodhart 问题——设计 probe-independent 的忠实性验证；(2) 考虑 adaptive probe（非完全冻结）以应对表示漂移；(3) 高风险高回报——正负结果都有信息量，但执行难度大。

---

### IDEA-07: Premature Commitment Predicts Reasoning Theater

**论点**: 隐藏状态中异常早期的 answer stabilization 预测后续 CoT 不忠实性，控制准确率和题目难度。

#### Module A: 新颖性评估

| 维度 | 评估 |
|------|------|
| **新颖性分数** | 4.0 / 10 |
| **最近重叠工作** | Boppana et al. 2026 "Reasoning Theater" — early answer decoding 研究 |
| **重叠程度** | 约 80%：Reasoning Theater 已研究 early answer stabilization 现象 |
| **差异化要素** | 将 early commitment 从"效率信号"重新定位为"忠实性 biomarker"，加入难度条件控制 |
| **定位建议** | 偏现象学——观察到现象但缺乏机制解释。需要加入机制层面的新贡献才能区分于 Reasoning Theater |

#### Module B: ICML 审稿人模拟

**Reviewer 1 — Applied Researcher**: Weak Reject (4)
- **优势**: 廉价的在线红旗信号，部署成本极低
- **劣势**: 概念上与 Reasoning Theater 区分不清；难度条件控制虽然必要，但不构成充分的新贡献
- **核心疑虑**: "加一个条件变量不是 ICML 级别的贡献。"

**Reviewer 2 — Empiricist**: Reject (3)
- **优势**: 实验简单清晰，容易复现
- **劣势**: 效应大小可能很小——在控制难度后，early stabilization 与忠实性的相关性可能不显著；缺乏与 Reasoning Theater 的直接消融对比
- **核心疑虑**: "控制难度后还剩多少信号？需要 power analysis。"

**Reviewer 3 — Theoretician**: Reject (3)
- **优势**: 直觉上有吸引力——"过早承诺 → 后续推理是表演"
- **劣势**: 缺乏机制解释——为什么 premature commitment 会导致不忠实？没有理论预测效应大小或边界条件
- **核心疑虑**: "这可能只是 epiphenomenon。需要机制证据证明 early commitment 是不忠实的原因而非结果。"

**Meta-Review Verdict**: **Weak Reject**
三位审稿人一致认为概念深度不够。与 Reasoning Theater 的重叠过大，仅添加条件分析不构成 ICML 级贡献。需要机制层面的新发现来提升论文质量。

#### Module C: 战略适配评估

| 维度 | 分数 | 理由 |
|------|------|------|
| 持久性 (Longevity) | 6 | 现象层观察，持久性有限 |
| 路线图 (Roadmap) | 4 | 后续延展空间窄——主要是更多模型/任务的验证 |
| 应用前景 (Application) | 7 | 低成本在线监控有实用价值 |
| 执行独特性 (Execution Uniqueness) | 4 | Reasoning Theater 已占领该生态位 |
| 迭代准备度 (Iteration Readiness) | 9 | 工作量最小（3-5 人周），可快速完成 |
| **战略总分** | **6.0** | |

#### 可行性评估

| 分数 | 理由 |
|------|------|
| 9 / 10 | 最低计算需求，快速分析，3-5 人周 |

#### 综合评分

| 维度 | 原始分 | 权重 | 加权分 |
|------|--------|------|--------|
| Novelty | 4.0 | 0.25 | 1.00 |
| Venue | 3.3 | 0.35 | 1.16 |
| Strategic | 6.0 | 0.20 | 1.20 |
| Feasibility | 9.0 | 0.20 | 1.80 |
| **Composite** | | | **5.2** |

#### 决策: PROCEED WITH CAUTION

**推进条件**: (1) 必须与 IDEA-08 合并或选其一——两者概念重叠度高；(2) 需要加入机制分析（如 early commitment 与特定层/注意力头的因果关系）；(3) 更适合作为快速启动项目，而非独立投稿。

---

### IDEA-08: Uncertainty Collapse Before Verbal Search

**论点**: 不忠实 CoT 常常表现为早期内部不确定性坍塌，而文本仍在模拟对替代方案的显式搜索。

#### Module A: 新颖性评估

| 维度 | 评估 |
|------|------|
| **新颖性分数** | 5.5 / 10 |
| **最近重叠工作** | Early-commitment literature; Reasoning Theater (Boppana et al. 2026) |
| **重叠程度** | 约 70%：与 early-commitment 文献重叠，从"答案已知"扩展到"不确定性轨迹" |
| **差异化要素** | 从 top-1 answer stabilization 扩展到 full entropy trajectory；通过因果 patching 验证"被考虑的分支"是否有因果效应 |
| **定位建议** | 指标换壳（从 top-1 到 entropy）还是新 insight 存争议。需要证明 entropy trajectory 比 top-1 stabilization 提供了本质性的新信息 |

#### Module B: ICML 审稿人模拟

**Reviewer 1 — Applied Researcher**: Weak Reject (4)
- **优势**: entropy 轨迹是比 top-1 更丰富的信号；因果 patching 验证增加了说服力
- **劣势**: 多候选 probe 校准困难；entropy 计算在大型模型上成本高
- **核心疑虑**: "entropy trajectory 比 simple confidence check 好多少？需要定量对比。"

**Reviewer 2 — Empiricist**: Weak Reject (4)
- **优势**: 因果 patching 验证是好的实验设计——不仅观察 mismatch，还验证 causal inertness
- **劣势**: 多候选 entropy probe 的校准是核心挑战——miscalibrated entropy 可能给出伪阳性
- **核心疑虑**: "probe calibration 是否可靠？需要与 ground truth entropy（如通过采样估计的）进行对比。"

**Reviewer 3 — Theoretician**: Weak Reject (4)
- **优势**: "内部不确定性轨迹 vs 外部搜索叙事"的框架有直觉美感
- **劣势**: 这与 IDEA-07 本质上是同一个直觉的不同操作化——都在说"内部已经确定但外部在表演"
- **核心疑虑**: "这是一个新 insight 还是 IDEA-07 的变体？需要证明 entropy trajectory 提供了 stabilization time 无法提供的信息。"

**Meta-Review Verdict**: **Weak Reject**
审稿人认为这与 IDEA-07 概念重叠度高，entropy trajectory 相比 top-1 stabilization 的增量贡献需要更强的证据。建议与 IDEA-07 合并。

#### Module C: 战略适配评估

| 维度 | 分数 | 理由 |
|------|------|------|
| 持久性 (Longevity) | 7 | 不确定性轨迹分析有长期价值 |
| 路线图 (Roadmap) | 5 | 后续主要是更多场景的验证 |
| 应用前景 (Application) | 7 | 在线不确定性监控有实用价值 |
| 执行独特性 (Execution Uniqueness) | 5 | 与 IDEA-07 概念重叠 |
| 迭代准备度 (Iteration Readiness) | 7 | 工具链基本就绪，但多候选 probe 需要校准 |
| **战略总分** | **6.2** | |

#### 可行性评估

| 分数 | 理由 |
|------|------|
| 7 / 10 | 多候选探针需要校准；6-8 人周 |

#### 综合评分

| 维度 | 原始分 | 权重 | 加权分 |
|------|--------|------|--------|
| Novelty | 5.5 | 0.25 | 1.38 |
| Venue | 4.0 | 0.35 | 1.40 |
| Strategic | 6.2 | 0.20 | 1.24 |
| Feasibility | 7.0 | 0.20 | 1.40 |
| **Composite** | | | **5.4** |

#### 决策: PROCEED WITH CAUTION

**推进条件**: (1) 与 IDEA-07 合并——以 stabilization time 为简单信号，entropy trajectory 为丰富分析；(2) 证明 entropy trajectory 提供了 top-1 stabilization 无法捕捉的独特信息；(3) 解决 probe calibration 问题。

---

### IDEA-09: Where Does Unfaithfulness Enter?

**论点**: 不忠实 CoT 至少有两种不同的起源——预规划分歧（preplanned divergence）和解码阶段虚构（decoder-stage confabulation）——通过定位 belief 和 rationale 语义分裂的首个层和时间点。

#### Module A: 新颖性评估

| 维度 | 评估 |
|------|------|
| **新颖性分数** | 6.8 / 10 |
| **最近重叠工作** | Afzal et al. 2025 "Knowing Before Saying" — 预测"答案是否已知" |
| **重叠程度** | 约 40%：已有工作定位"何时知道答案"，但无人定位"忠实性何时开始失败" |
| **差异化要素** | 区分两种起源（preplanned vs decoder-stage）；layer-by-token divergence map 的精细仪器化 |
| **定位建议** | 若能预测干预位置（即 onset pattern 可以指导干预策略）则新颖性够。需要从"图像学"（观察现象）升级为"机制诊断"（解释原因） |

#### Module B: ICML 审稿人模拟

**Reviewer 1 — Applied Researcher**: Weak Accept (6)
- **优势**: 如果不忠实性确实有两种起源，这对干预策略有直接指导意义（不同起源需要不同的修复方法）
- **劣势**: 精细仪器化成本高；结论可能因模型而异，难以推广
- **核心评价**: "如果 preplanned vs decoder-stage 的区分能指导不同的干预策略，这很有价值。"

**Reviewer 2 — Empiricist**: Weak Accept (6)
- **优势**: layer-by-token divergence map 是精细的分析方法；onset pattern 聚类提供了结构化发现
- **劣势**: 跨种子和相邻层的稳定性声称需要严格验证；onset 的定义（divergence threshold）可能影响结论
- **核心评价**: "核心是 onset 定义的鲁棒性。需要对 threshold 做 sensitivity analysis。"

**Reviewer 3 — Theoretician**: Weak Accept (6)
- **优势**: "不忠实性有两种起源"是一个可被形式化的假设；如果被验证，对理解推理机制有深层意义
- **劣势**: onset 定位目前更像"图像学"（描述现象）而非"机制学"（解释原因）；需要因果跟进（如干预 first-fork 点是否可以恢复忠实性）
- **核心评价**: "需要从描述走向因果。first-fork 定位是好的第一步，但干预实验是必要的后续。"

**Meta-Review Verdict**: **Weak Accept**
三位审稿人一致给出 Weak Accept。preplanned vs decoder-stage 的区分有实际和理论价值，但从描述到因果的跨越是关键。建议在论文中包含至少初步的干预实验。

#### Module C: 战略适配评估

| 维度 | 分数 | 理由 |
|------|------|------|
| 持久性 (Longevity) | 8 | 不忠实性起源是机制性基础问题 |
| 路线图 (Roadmap) | 7 | 定位 → 干预 → 跨模型比较 → 起源分类学 |
| 应用前景 (Application) | 7 | 指导差异化干预策略 |
| 执行独特性 (Execution Uniqueness) | 5 | 精细仪器化但使用标准工具 |
| 迭代准备度 (Iteration Readiness) | 7 | 工具链基本就绪 |
| **战略总分** | **6.8** | |

#### 可行性评估

| 分数 | 理由 |
|------|------|
| 7 / 10 | 精细仪器化但标准工具可用；6-8 人周 |

#### 综合评分

| 维度 | 原始分 | 权重 | 加权分 |
|------|--------|------|--------|
| Novelty | 6.8 | 0.25 | 1.70 |
| Venue | 6.0 | 0.35 | 2.10 |
| Strategic | 6.8 | 0.20 | 1.36 |
| Feasibility | 7.0 | 0.20 | 1.40 |
| **Composite** | | | **6.6** |

#### 决策: PROCEED WITH CAUTION

**推进条件**: (1) 必须包含初步干预实验——证明 first-fork 干预可以恢复忠实性；(2) 覆盖 ≥2 个模型以证明 onset pattern 的跨模型一致性；(3) 对 onset threshold 做 sensitivity analysis。

---

### IDEA-10: FaithCoT-Probe: Activation-Level Benchmarking

**论点**: 基于激活的忠实性检测器需要一个以 intervention sensitivity 为核心的基准，而非仅仅二元实例标签。

#### Module A: 新颖性评估

| 维度 | 评估 |
|------|------|
| **新颖性分数** | 3.5 / 10 |
| **最近重叠工作** | FaithCoT-Bench; REVEAL; C2-Faith |
| **重叠程度** | 约 85%：已有多个忠实性基准，核心差异化仅在于加入 hidden-state dumps 和 intervention sensitivity 评估 |
| **差异化要素** | 从表面标签转为 intervention sensitivity 排序评估；包含步骤级因果 ground truth |
| **定位建议** | 社区价值强但新颖性偏弱。除非基准本身揭示出意外发现（如现有方法在 intervention sensitivity 上的排名完全颠倒），否则 ICML 投稿困难 |

#### Module B: ICML 审稿人模拟

**Reviewer 1 — Applied Researcher**: Weak Accept (6)
- **优势**: 社区确实需要 activation-aware 基准；如果方法排名被颠倒，这是重要发现
- **劣势**: benchmark 论文在 ICML 的接收率低；hidden-state dump 的工程工作量大但不构成研究贡献
- **核心评价**: "有用，但'有用'不等于'适合 ICML'。"

**Reviewer 2 — Empiricist**: Weak Accept (6)
- **优势**: intervention sensitivity 评估指标比二元标签更合理
- **劣势**: 基准构建的设计选择需要充分论证——哪些任务、哪些 intervention、多少样本
- **核心评价**: "如果基准揭示了现有方法的系统性盲区，这就值得发表。"

**Reviewer 3 — Theoretician**: Weak Reject (4)
- **优势**: 评估指标从分类到排序的转变有理论意义
- **劣势**: 缺乏理论框架解释为什么 intervention sensitivity 是更好的评估准则
- **核心疑虑**: "benchmark 论文如果没有理论贡献，在 ICML 很难出头。"

**Meta-Review Verdict**: **Weak Accept**
社区价值被认可，但 ICML 级别的贡献需要更强的理论支撑或意外发现。如果排名颠倒效应显著，论文质量会大幅提升。

#### Module C: 战略适配评估

| 维度 | 分数 | 理由 |
|------|------|------|
| 持久性 (Longevity) | 5 | benchmark 容易被后续工作超越 |
| 路线图 (Roadmap) | 4 | 后续主要是基准维护和扩展 |
| 应用前景 (Application) | 7 | 社区评估工具，有实用价值 |
| 执行独特性 (Execution Uniqueness) | 4 | 基准构建方法论成熟 |
| 迭代准备度 (Iteration Readiness) | 7 | 构建工作量中等，但标准流程 |
| **战略总分** | **5.4** | |

#### 可行性评估

| 分数 | 理由 |
|------|------|
| 7 / 10 | benchmark 构建工作量中等；5-7 人周 |

#### 综合评分

| 维度 | 原始分 | 权重 | 加权分 |
|------|--------|------|--------|
| Novelty | 3.5 | 0.25 | 0.88 |
| Venue | 5.3 | 0.35 | 1.86 |
| Strategic | 5.4 | 0.20 | 1.08 |
| Feasibility | 7.0 | 0.20 | 1.40 |
| **Composite** | | | **5.2** |

#### 决策: PROCEED WITH CAUTION

**推进条件**: (1) 必须在基准发布时包含"方法排名颠倒"等意外发现；(2) 考虑作为 IDEA-02 的配套贡献（2-factor intervention matrix 自然产出配对数据）；(3) 若无法独立投稿，可作为 IDEA-02 的补充材料。

---

### IDEA-11: Can Faithfulness Be Edited?

**论点**: belief-explanation divergence 是可控内部变量，通过 steering hidden activations 改变 CoT 忠实性同时保持最终答案不变。

#### Module A: 新颖性评估

| 维度 | 评估 |
|------|------|
| **新颖性分数** | 6.8 / 10 |
| **最近重叠工作** | SAE+activation patching for CoT (arXiv 2507.22928); Controllable reasoning via SAE steering (2026) |
| **重叠程度** | 约 40%：activation steering 已有先例，但以 answer invariance constraint 为条件的 belief-explanation alignment 操控是新颖的 |
| **差异化要素** | answer-preserving editing——改变忠实性而不改变答案，提供忠实性是可控内部变量的强因果证据 |
| **定位建议** | 若 answer-preserving editing 成立则非常新。最像"可控潜变量"检验。定位为因果检验而非方法论文 |

#### Module B: ICML 审稿人模拟

**Reviewer 1 — Applied Researcher**: Weak Accept (6)
- **优势**: 如果成功，这是忠实性领域最强的因果证据之一；answer-preserving constraint 使结论更可信
- **劣势**: 配对轨迹（相同问题、相同答案、一忠实一不忠实）难以获取；steering 可能同时改变答案和忠实性
- **核心疑虑**: "配对轨迹的获取是瓶颈。需要证明采样效率或设计合成配对策略。"

**Reviewer 2 — Empiricist**: Weak Reject (4)
- **优势**: 实验设计有清晰的成功/失败标准——答案不变 + 忠实性改变
- **劣势**: faithfulness 与 style 的 disentanglement 是核心风险——改变的可能是写作风格而非真正的忠实性；需要独立的忠实性验证（非仅探针分数）
- **核心疑虑**: "如何确认改变的是忠实性而非 superficial reasoning style？需要 behavioral faithfulness test 作为独立验证。"

**Reviewer 3 — Theoretician**: Accept (8)
- **优势**: 这是最像"可控潜变量"检验的 idea——如果忠实性可以被独立操控，它就是一个独立的内部变量，这是强因果声称
- **劣势**: 低维可控方向可能不存在——负面结果同样有价值（证明忠实性不可简单分离）
- **核心评价**: "R3 给 Accept。无论正负，这个实验的结论都对领域有深远影响。正面结果证明忠实性是可控变量；负面结果证明忠实性不可简单分离——两者都是重要发现。"

**Meta-Review Verdict**: **Weak Accept**
R3 给出强支持（Accept），R1 给出 Weak Accept，R2 给出 Weak Reject。核心分歧在于 faithfulness vs style disentanglement。如果实验能通过独立的行为忠实性测试验证，论文质量会大幅提升。

#### Module C: 战略适配评估

| 维度 | 分数 | 理由 |
|------|------|------|
| 持久性 (Longevity) | 9 | 因果理解是长期基础问题，不会过时 |
| 路线图 (Roadmap) | 8 | 编辑 → 训练（probe-critic） → 安全应用（可控忠实性） |
| 应用前景 (Application) | 8 | 若忠实性可控，直接应用于安全对齐 |
| 执行独特性 (Execution Uniqueness) | 7 | answer-preserving constraint 是独特的实验设计 |
| 迭代准备度 (Iteration Readiness) | 5 | 配对轨迹难找，steering 精细调参 |
| **战略总分** | **7.4** | |

#### 可行性评估

| 分数 | 理由 |
|------|------|
| 5 / 10 | 配对轨迹难找；steering 需要精细调参；10-12 人周；低维可控方向可能不存在 |

#### 综合评分

| 维度 | 原始分 | 权重 | 加权分 |
|------|--------|------|--------|
| Novelty | 6.8 | 0.25 | 1.70 |
| Venue | 6.0 | 0.35 | 2.10 |
| Strategic | 7.4 | 0.20 | 1.48 |
| Feasibility | 5.0 | 0.20 | 1.00 |
| **Composite** | | | **6.3** |

#### 决策: PROCEED WITH CAUTION

**推进条件**: (1) 先解决配对轨迹获取问题——设计合成配对策略或高效采样方法；(2) 加入行为忠实性测试作为 steering 效果的独立验证；(3) 高风险高回报——正负结果都有极高信息量，适合资源充裕时的主力攻坚方向。

---

### IDEA-12: Distilling Activation Faithfulness Monitors to Closed Models

**论点**: 部分 activation-level 忠实性信号可以导出到闭源模型，通过将开源模型 probe 分数蒸馏为黑盒 sequence-level monitors。

#### Module A: 新颖性评估

| 维度 | 评估 |
|------|------|
| **新颖性分数** | 6.0 / 10 |
| **最近重叠工作** | Afzal et al. 2025 "Knowing Before Saying" — 从内部表示到外部行为的信号迁移 |
| **重叠程度** | 约 45%：跨模型蒸馏概念已有，但从 activation faithfulness 到 behavioral proxy 的特定应用是新的 |
| **差异化要素** | 唯一针对闭源模型的 idea——open-weight teacher + black-box student 范式 |
| **定位建议** | 新颖性够但科学说服力偏难——surface-cue distillation 风险（student 可能学到浅层 shortcuts 而非忠实性信号）；科学识别性（scientific identifiability）太弱——难以区分"成功蒸馏"和"碰巧有效" |

#### Module B: ICML 审稿人模拟

**Reviewer 1 — Applied Researcher**: Weak Reject (4)
- **优势**: 闭源模型忠实性检测是重要的实际问题；部署场景清晰
- **劣势**: 依赖闭源模型 API 的 logprobs 可用性——API 变化可能使方法失效；跨模型蒸馏的理论基础薄弱
- **核心疑虑**: "平台政策变化是不可控风险。如果 OpenAI 明天取消 logprobs，这个方法就无法工作。"

**Reviewer 2 — Empiricist**: Reject (3)
- **优势**: 实验设计可以覆盖多种闭源模型
- **劣势**: surface-cue distillation 风险——student 可能只学到了写作风格特征而非忠实性信号；缺乏控制实验证明蒸馏信号确实来自忠实性
- **核心疑虑**: "如何排除 student 学到的是 superficial cues？需要 ablation 证明信号来源。"

**Reviewer 3 — Theoretician**: Reject (3)
- **优势**: 跨模型蒸馏在概念上有吸引力
- **劣势**: 科学识别性太弱——即使 student 在测试集上表现好，也无法区分"成功蒸馏了忠实性信号"和"碰巧学到了与忠实性相关的表面特征"
- **核心疑虑**: "这个方法在认识论上有根本问题。无法证明迁移的是'忠实性信号'而非'相关表面特征'。"

**Meta-Review Verdict**: **Weak Reject**
核心问题是科学识别性不足和平台风险。即使实验成功，也难以科学地证明蒸馏的是忠实性信号。ICML 审稿人对这类"black-box proxy"工作持怀疑态度。

#### Module C: 战略适配评估

| 维度 | 分数 | 理由 |
|------|------|------|
| 持久性 (Longevity) | 5 | 依赖闭源 API，平台变化风险高 |
| 路线图 (Roadmap) | 5 | 后续主要是更多模型/API 的覆盖 |
| 应用前景 (Application) | 8 | 闭源模型检测是实际刚需 |
| 执行独特性 (Execution Uniqueness) | 4 | 蒸馏方法论成熟 |
| 迭代准备度 (Iteration Readiness) | 5 | API 访问限制，跨模型调试复杂 |
| **战略总分** | **5.4** | |

#### 可行性评估

| 分数 | 理由 |
|------|------|
| 5 / 10 | API 访问受限；跨模型蒸馏可能失败；平台政策风险不可控；8-10 人周 |

#### 综合评分

| 维度 | 原始分 | 权重 | 加权分 |
|------|--------|------|--------|
| Novelty | 6.0 | 0.25 | 1.50 |
| Venue | 3.3 | 0.35 | 1.16 |
| Strategic | 5.4 | 0.20 | 1.08 |
| Feasibility | 5.0 | 0.20 | 1.00 |
| **Composite** | | | **4.7** |

#### 决策: ABANDON

**放弃理由**: 综合评分低于 5.0 门槛。核心问题是科学识别性不足——即使实验成功也无法证明蒸馏的是忠实性信号而非表面特征。叠加平台风险（API 政策变化），投入产出比过低。建议将闭源模型检测的需求转为 IDEA-05 或 IDEA-02 的应用延伸。

---

## 综合排名总表

| 排名 | Idea | Novelty (0.25) | Venue (0.35) | Strategic (0.20) | Feasibility (0.20) | **Composite** | 决策 |
|------|------|---------------|-------------|-----------------|-------------------|--------------|------|
| 1 | IDEA-02: Two Faithfulnesses, Not One | 8.0 → 2.00 | 6.7 → 2.35 | 7.2 → 1.44 | 9.0 → 1.80 | **7.6** | PROCEED |
| 2 | IDEA-04: Faithfulness Is Not a Direction | 7.5 → 1.88 | 6.7 → 2.35 | 6.6 → 1.32 | 6.0 → 1.20 | **6.7** | CAUTION |
| 3 | IDEA-05: Universal Faithfulness Subspace | 7.0 → 1.75 | 6.0 → 2.10 | 6.2 → 1.24 | 8.0 → 1.60 | **6.7** | CAUTION |
| 4 | IDEA-09: Where Does Unfaithfulness Enter? | 6.8 → 1.70 | 6.0 → 2.10 | 6.8 → 1.36 | 7.0 → 1.40 | **6.6** | CAUTION |
| 5 | IDEA-11: Can Faithfulness Be Edited? | 6.8 → 1.70 | 6.0 → 2.10 | 7.4 → 1.48 | 5.0 → 1.00 | **6.3** | CAUTION |
| 6 | IDEA-08: Uncertainty Collapse | 5.5 → 1.38 | 4.0 → 1.40 | 6.2 → 1.24 | 7.0 → 1.40 | **5.4** | CAUTION |
| 7 | IDEA-10: FaithCoT-Probe Benchmark | 3.5 → 0.88 | 5.3 → 1.86 | 5.4 → 1.08 | 7.0 → 1.40 | **5.2** | CAUTION |
| 8 | IDEA-07: Premature Commitment | 4.0 → 1.00 | 3.3 → 1.16 | 6.0 → 1.20 | 9.0 → 1.80 | **5.2** | CAUTION |
| 9 | IDEA-03: Which Step Was Theater? | 5.5 → 1.38 | 3.7 → 1.30 | 6.4 → 1.28 | 6.0 → 1.20 | **5.2** | CAUTION |
| 10 | IDEA-01: Belief-Statement Gap Probes | 4.5 → 1.13 | 3.3 → 1.16 | 6.2 → 1.24 | 8.0 → 1.60 | **5.1** | CAUTION |
| 11 | IDEA-06: Probe-Critic Fine-Tuning | 6.0 → 1.50 | 3.3 → 1.16 | 6.8 → 1.36 | 5.0 → 1.00 | **5.0** | CAUTION |
| 12 | IDEA-12: Distilling to Closed Models | 6.0 → 1.50 | 3.3 → 1.16 | 5.4 → 1.08 | 5.0 → 1.00 | **4.7** | ABANDON |

---

## 交叉验证：GPT-5.4 独立排名

GPT-5.4 在完成审稿人模拟后给出的独立排名为：

> **02 > 04 ≈ 09 ≈ 05 > 11**

与综合加权排名（02 > 04 = 05 > 09 > 11）高度一致。两者的唯一差异在于 IDEA-09 和 IDEA-05 的相对顺序——GPT-5.4 略偏好 IDEA-09 的机制深度，而综合排名因 IDEA-05 的可行性优势而略偏好 IDEA-05。该差异不影响实质决策。

---

## 关键发现与洞察

### 1. 新颖性-可行性权衡

本批 ideas 呈现清晰的新颖性-可行性负相关：

- **高新颖性 + 低可行性**: IDEA-11 (6.8/5.0), IDEA-06 (6.0/5.0), IDEA-12 (6.0/5.0)
- **低新颖性 + 高可行性**: IDEA-07 (4.0/9.0), IDEA-01 (4.5/8.0)
- **平衡**: IDEA-02 (8.0/9.0) 是唯一的"高新颖性 + 高可行性"outlier

IDEA-02 的独特之处在于它的新颖性不来自技术复杂度，而来自概念框架（construct validity），因此不需要复杂的实验基础设施。

### 2. 审稿人共识模式

- **R3 (Theoretician) 是最大的区分因素**：给出 Accept 的三个 ideas (IDEA-02, IDEA-04, IDEA-11) 都有深层理论 insight
- **R2 (Empiricist) 最严格**：对实验设计中的 confound 和 artifact 最敏感
- **R1 (Applied) 最温和**：只要有清晰的部署场景就给 Weak Accept

### 3. 已有工作的覆盖威胁

以下文献对本批 ideas 构成最大的新颖性威胁：

| 文献 | 受影响 Ideas | 威胁程度 |
|------|-------------|----------|
| "The Hypocrisy Gap" (arXiv:2602.02496) | IDEA-01, IDEA-07 | 高 |
| FRIT (arXiv:2509.13334) | IDEA-03, IDEA-06 | 中 |
| "Reasoning Theater" (Boppana et al. 2026) | IDEA-07, IDEA-08 | 高 |
| FaithCoT-Bench / REVEAL / C2-Faith | IDEA-10 | 高 |
| "Mechanistic Evidence for Faithfulness Decay" (arXiv:2602.11201) | IDEA-02 | 低（IDEA-02 有充分差异化） |

### 4. 合并建议

| 合并组 | Ideas | 理由 |
|--------|-------|------|
| A | IDEA-07 + IDEA-08 | "内部-外部不匹配"主题重叠，stabilization time + entropy trajectory 可互补 |
| B | IDEA-02 + IDEA-10 | 2-factor intervention matrix 自然产出 activation-aware benchmark 数据 |

---

## 后续行动建议

1. **立即推进 IDEA-02** 至 `/idea-refine` 阶段——唯一达到 PROCEED 门槛，综合排名和 GPT-5.4 独立排名均为第一
2. **备选准备 IDEA-04 和 IDEA-09**——综合排名第 2 和第 4，具备足够的新颖性和审稿人支持
3. **高回报赌注 IDEA-11**——战略分最高（7.4），R3 给 Accept，但可行性是瓶颈。适合资源充裕时的主力攻坚
4. **合并 IDEA-07 + IDEA-08**——独立投稿均有困难，合并后有望达到 ICML 门槛
5. **放弃 IDEA-12**——科学识别性不足 + 平台风险，投入产出比过低
6. **IDEA-10 作为 IDEA-02 的配套**——不建议独立投稿，但作为 IDEA-02 的补充材料或附录有价值

---

## 方法说明

- **新颖性交叉验证**: GPT-5.4 (xhigh reasoning effort) 独立对 12 个 ideas 进行文献检索和新颖性评分
- **审稿人模拟**: GPT-5.4 按 ICML 审稿人画像（Applied Researcher, Empiricist, Theoretician）进行三审 + meta-review
- **战略评估**: Claude 按五维框架（持久性、路线图、应用前景、执行独特性、迭代准备度）评分
- **可行性评估**: Claude 基于工程判断评估计算需求、工作量、技术风险
- **综合排名**: 加权公式 novelty×0.25 + venue×0.35 + strategic×0.20 + feasibility×0.20
- **审稿人评分映射**: Strong Reject=1, Reject=3, Weak Reject=4, Weak Accept=6, Accept=8, Strong Accept=10
- **Venue Score**: 三位审稿人数值评分的算术平均
