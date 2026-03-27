# Idea Evaluation

## 1. Idea Snapshot
- Title: SchemaSpread: 语义等价 Schema 扰动如何破坏 LLM Tool Calling
- Core claim: 即使 tool schema 在语义上等价，仅仅改变参数名、字段顺序和描述措辞，也会系统性改变 LLM 的 tool-calling 准确率；这种敏感性可以被受控因子实验稳定测量。
- Intended contribution: 提出一个面向 tool-calling 的受控 measurement 框架，外加一个 schema 鲁棒性指标 `SIS`，并给出若干可操作的 schema 设计建议。
- Target hard problem: 当前 tool-calling 评测默认把 schema 当作“无关紧要的接口写法”，但这一假设是否成立并未被系统检验；如果不成立，现有 benchmark 的结论会有外部效度问题。
- Required evidence: 在多个模型、多个工具定义、多个语义等价 schema 变体上，稳定观察到显著且可复现的性能变化；并证明这种变化不是由语义漂移、评测噪声或个别模型特性造成的。

## 2. Preliminary Verdict
- Feasibility Score: 61/100
- Verdict: Cheap MVP First
- Confidence: Medium

## 3. Critical Risk Screen
| Check | Result | Notes |
|-------|--------|-------|
| novelty 主要来自小改 prompt / pipeline / baseline | Borderline | 不是简单小修，但核心 novelty 仍有较强“把格式敏感性问题迁移到 tool-calling”成分。 |
| 贡献本质是把已知方法搬到另一任务 | Borderline | 因子设计和 benchmark 化有增量，但若没有足够强效应，容易被审稿人视为 task transfer。 |
| 理论无法与核心实证主张发生实质联系 | Fail | 当前 proposal 里的 `SIS` 性质、phase-transition 叙事、attention 解释，并不真正支撑“schema 敏感性存在且重要”这个主张。 |
| 没有明确 hard problem，只是局部技巧 | Pass | 问题本身是真问题，涉及 tool-calling 评测外部效度和部署可靠性。 |
| 主实验在用户资源约束下明显不可行 | Borderline | 完整版本偏大，尤其是多模型、全因子、人工验证和多套分析全部做齐时，不符合“1-3 天主闭环”的要求。 |
| 需要大量 baseline / ablation / 复杂工程才能站住 | Borderline | 不需要训练大模型，但需要大量条件组合、语义等价验证和跨模型复现，工程与评测负担不低。 |
| 一个关键实验失败会导致论文整体坍塌 | Borderline | 如果强模型在严格语义控制下对 schema 扰动几乎不敏感，论文会从“重要发现”退化成“有限负结果”。 |

## 4. Five-Dimension Review
| Dimension | Score | Weight | Weighted | Key reason |
|-----------|-------|--------|----------|------------|
| Novelty / Community Value | 7.5 | 0.30 | 2.25 | tool-calling 社区会在意这个问题，但 novelty 更像“新测量对象 + 新组合”，不是强方法突破。 |
| Theory Depth / Theory-Practice Link | 4.5 | 0.20 | 0.90 | 真正必要的是 measurement design，不是当前堆叠的理论层；理论与主张连接偏弱。 |
| Implementation Cost / Feasibility | 6.0 | 0.20 | 1.20 | MVP 可做，但完整论文版明显偏宽；成本主要在条件爆炸和语义等价控制。 |
| Story / Paper Shape | 8.0 | 0.15 | 1.20 | 问题-盲点-测量-发现-建议 的叙事很顺，具备一篇 measurement paper 的外形。 |
| Hard Problem Fit | 6.5 | 0.15 | 0.98 | 解决的是重要盲点，但更像“可靠性诊断问题”，不是特别硬的核心算法问题。 |

## 5. Penalties
| Penalty | Severity | Notes |
|---------|----------|-------|
| Sensitivity penalty | Medium | 结论会对“语义等价”的定义、改写生成器、BERTScore 阈值和人工验证协议敏感。 |
| Ablation burden penalty | Mild | 为了让结论站稳，必须做足跨模型、跨工具、跨扰动强度的分析。 |
| Decorative-theory penalty | Medium | 当前理论层里有明显装饰性成分，尤其是 phase transition 和 attention 归因。 |

## 6. Score Summary
- Main weighted score: 65.3
- Penalty deduction: -9
- Critical risk adjustment: +4.7
- Final Feasibility Score: 61

## 7. Core Strengths
- 问题定义清楚，而且社区确实在意。tool-calling 正在成为 agent 基础能力，schema 是否构成隐含脆弱性不是小问题。
- 论文故事天然闭环。`固定 schema benchmark 可能高估模型能力 -> 设计受控 schema 扰动 -> 测到稳定退化 -> 给出诊断与设计建议`，这条线是成立的。
- 负结果也不是完全没价值。如果你严谨证明“现代 function-calling 模型对这类扰动已经相当鲁棒”，这依然是信息量较高的结论。
- 资源侧比训练型论文友好，不依赖 continued pretraining、RL 或大规模标注。

## 8. Fatal Weaknesses
- 当前 proposal 把太多子主张绑在一篇文章里了：因子实验、SIS、新 benchmark、dose-response、phase transition、位置偏置、attention 归因。它们不是同等必要，放在一起会让主线发散。
- 真正的核心贡献是“受控诊断工具 + 重要实证发现”；但 proposal 试图用一层较弱的理论包装把 paper 抬高，这很容易被 reviewer 判为 ornament。
- novelty 的最脆弱点在于：如果效应不够大，审稿人会说这只是“把 prompt format sensitivity 的直觉搬到了 function schema”。
- 结果高度依赖“语义等价”是否真的被控制住。一旦人工抽检显示改写带入了语义或信息密度差异，整个主张会被怀疑。

## 9. Reviewer Simulation
- Strongest accept case: 这是 tool-calling 评测中的真实盲点。作者没有再造一个复杂 agent，而是把一个默认被忽略的变量显式化、因子化、可测量化，并给出跨模型稳定证据和实用设计准则，因此是一个有价值的 measurement/benchmark paper。
- Strongest reject case: 核心贡献仍然偏增量，本质上是把已知的格式敏感性问题迁移到 tool-calling；理论层不够硬，若效应量不大，整篇文章就像一个包装很完整但结论有限的 benchmark note。
- Top 3 objections: `1)` 语义等价控制不够严格，改写引入了额外信息差异。 `2)` SIS 和 phase-transition 叙事都不够必要，核心 paper 靠实验本身也能成立。 `3)` 结果依赖少数 benchmark 和模型，外部效度仍不足。
- One-line reject reason: 这是一篇设计较好的 schema 鲁棒性观察论文，但核心 novelty 仍偏任务迁移，理论包装未显著加强主张。
- Most dangerous failed experiment: 在强 function-calling 模型上，经过严格语义控制后，参数名/顺序/描述扰动带来的下降始终很小且不稳定，无法形成“重要 blind spot”这一中心结论。

## 10. Theory Assessment
- Core theory pillar: 最多只能算“形式化 measurement object + 因子分解 + 鲁棒性指标定义”。也就是说，理论核心是帮助你把实验对象定义清楚，而不是证明一个深机制。
- Decorative theory layer: `SIS` 的若干基本性质、phase-transition/percolation 类比、attention 归因、以及与 `Lost in the Middle` 的类比，目前都更像包装层，不是论文成败所依赖的硬支柱。
- Theory-practice linkage judgment: 当前理论与实践连接偏弱。真正支持论文主张的是高质量受控实验，而不是这些公式本身。

## 11. Feasibility Assessment
- Cheapest decisive MVP: 选 `2` 个强模型 + `1` 个中等模型，取 `30-50` 个代表性工具，只做 `参数名重命名` 与 `字段顺序重排` 两个维度，每个维度 `3` 个强度级别，先看是否能稳定得到 `>= 8-10pp` 的下降或清晰的模型间差异。
- Main experiment cost: 中等。真正贵的不是训练，而是大规模推理调用、条件组合、语义等价抽检与误差归因。
- Major engineering burden: schema 变体生成协议、执行验证、自动评测脚本、人工抽检流程、以及跨模型复现实验。
- Failure cost: 中等偏低。即使主张不够强，也仍可能沉淀成一篇 diagnosis/evaluation-correction 方向的 work；但想冲主会，需要尽早知道效应是否足够大。

## 12. Story Assessment
- Problem -> gap -> insight -> validation loop: `tool-calling 评测默认 schema 无关 -> 这个假设未被验证 -> 用受控 schema 扰动与因子设计直接测它 -> 若存在稳定退化，则说明现有评测有外部效度盲点 -> 进一步给出设计建议`。这条线是成立的。
- Is this a real paper story or a technique-looking-for-a-task?: 更像真实 paper story，不是“先有方法再找任务”。但目前 story 过宽，需要收束为一个主发现，而不是多个次发现并列。

## 13. Minimal Salvage Plan
- Best reframe: 不要先写成“一个包含 benchmark、指标、相变、attention 机制的新大框架”，先写成“tool-calling 对语义等价 schema 扰动是否稳健”的单一诊断论文。其余内容只保留能直接增强主结论的部分。
- Minimal theory anchor: 保留最小形式化定义：什么是语义等价 schema 扰动、什么是 per-tool sensitivity、什么是一个简单可解释的 invariance metric。不要强推 phase transition 和 attention 机制。
- Minimal MVP: 先回答两个问题。`1)` 在严格控制语义后，schema 表面形式会不会稳定影响 tool-calling 准确率？`2)` 这种影响在模型之间是否有清晰差异？这两个问题一旦证实，论文就有骨架。
- Alternate paper form: 如果完整故事不够强，最自然的退路是 diagnosis paper 或 evaluation-correction paper，而不是硬做成方法论文。

## 14. Final Recommendation
- Decision: Cheap MVP First
- Why: 这个 idea 有真实问题、真实社区价值和不错的论文外形，但当前版本同时追求太多次级贡献，且理论层明显强于它实际能支撑的程度。最合理路径不是直接重投完整 paper，而是先用一个便宜但 decisive 的 MVP 验证核心效应量。
- Whether to pass into check-idea: 现在不建议直接进入 `check-idea`。先做 MVP；只有当你拿到清晰且稳定的主效应后，再进入下一阶段才划算。
