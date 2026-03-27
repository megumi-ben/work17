# 生成的研究 Idea（原始）

**方向**: 模型知识编辑的涟漪效应：单点修改对关联知识的级联影响
**日期**: 2026-03-19
**模型**: gpt-5.4
**景观来源**: outputs/LANDSCAPE.md（完整文献调研）
**生成数量**: 10
**Codex Thread ID**: 019d01c2-9ca5-7213-a5cc-a122e138e200

---

## IDEA-01: EditShadow: Conformal Prediction of Ripple Cones Before Editing
- **论点**: We show that post-edit ripple sets can be predicted before editing by approximating an editor as a low-rank virtual update and calibrating spillover scores with conformal prediction.
- **解决的 Gap**: G1（缺乏涟漪效应的理论预测模型）
- **核心机制**: 对每个编辑请求，不真正修改模型，而是构造编辑器诱导的近似更新 Δθ̂；再用候选查询的梯度投影 g(q)^TΔθ̂ 估计哪些事实会被波及，并用 conformal calibration 给出高召回外包络。
- **非显然性**: 直觉反对是"LLM 太非线性，线性近似没用"；但多数编辑器本身就是局部、低秩、小步更新，排序稳定性足够，而 conformal 只要求校准后的覆盖性，不要求点估计精确。
- **贡献类型**: diagnostic + theoretical result
- **风险**: LOW — 即使预测不精确，只要能稳定筛出高风险 ripple，就已有实用价值
- **工作量**: 4-6 person-weeks
- **最相近工作**: GIE/SIR (2024) — delta: GIE/SIR 是事后量化，本方向是事前预测，且给出可校准的风险边界

---

## IDEA-02: Latent Ripple Graphs from Infinitesimal Counterfactual Steering
- **论点**: We show that implicit associated knowledge can be recovered without a KG by measuring which prompts change coherently under infinitesimal steering along an edited-fact direction.
- **解决的 Gap**: G2（隐式关联知识检测缺失）
- **核心机制**: 从待编辑事实的主体-关系表征中抽取"fact direction"，不真正编辑参数，做极小 activation steering；若某些看似无关的 prompt 在多种 paraphrase/alias 下都发生一致语义偏移，就将它们连成 latent association graph。
- **非显然性**: "这只会抓到词面相似"——但可以用 relation-swapped controls、别名一致性、反事实模板过滤表面相似，只保留稳定的语义耦合。
- **贡献类型**: diagnostic / new formulation
- **风险**: MEDIUM — 隐式关联挖掘容易有噪声，关键在过滤设计
- **工作量**: 5-7 person-weeks
- **最相近工作**: MAKE (TACL 2025) — delta: MAKE 在编辑时从模型"召回"间接知识，这里是在编辑前从内部敏感性中恢复隐式关联图

---

## IDEA-03: Deliberation Amplifies Edits: Phase Transitions of Ripple Effects in Reasoning Models
- **论点**: We show that ripple breadth grows superlinearly with reasoning depth because an edited premise is repeatedly reused across the scratchpad.
- **解决的 Gap**: G3（推理时代模型上的涟漪效应行为未知）
- **核心机制**: 在可见 CoT 的推理模型上，强制不同推理长度，并用 causal tracing 找到"首次取用事实前提"的状态；比较三种编辑位置：改底层参数、只改 premise-acquisition state、在 premise 选定后再改。
- **非显然性**: 很多人以为"推理能纠错，所以 ripple 会变小"；但如果错误前提在 scratchpad 里被反复复用，推理反而是放大器，不是缓冲器。
- **贡献类型**: empirical finding + diagnostic
- **风险**: HIGH — reasoning trace 的可解释性和不同模型家族的一致性都不保证
- **工作量**: 6-8 person-weeks
- **最相近工作**: RippleCOT (EMNLP 2024) — delta: RippleCOT 把 CoT 当传播增强手段，这里把内生推理轨迹本身当 ripple 放大机制研究

---

## IDEA-04: When Edits Do Not Commute: A Commutator Theory of Ripple Superposition
- **论点**: We show that amplification, cancellation, and novel-ripple creation under sequential edits are predicted by the commutator of their low-rank update subspaces.
- **解决的 Gap**: G4（序列编辑场景下涟漪效应的叠加规律未明）
- **核心机制**: 将每次编辑写成低秩更新 Δ_i = U_iV_i^T，用 ||Δ_iΔ_j - Δ_jΔ_i|| 及其 Hessian 加权版本预测 edit order sensitivity，并将 pairwise interaction 分成 amplify / cancel / novel 三种 regime。
- **非显然性**: "LLM 太复杂，不会有干净代数规律"——但主流编辑器的更新本来就低秩局部，二阶交互正是最该看的对象。
- **贡献类型**: theoretical result + empirical finding
- **风险**: LOW — pairwise order experiment 很便宜，哪怕只发现"强非交换性"本身也够成文
- **工作量**: 4-6 person-weeks
- **最相近工作**: WISE (NeurIPS 2024) — delta: WISE 解决持续编辑存储问题，但不预测两个编辑何时会增强、抵消或制造新 ripple

---

## IDEA-05: Knowledge Does Not Translate Symmetrically: Bridge-Token Mediation of Cross-Lingual Ripple Effects
- **论点**: We show that cross-lingual ripple is asymmetric and governed by a small set of bridge tokens and heads rather than by shared parameters alone.
- **解决的 Gap**: G5（缺乏跨语言知识编辑的涟漪效应评估）
- **核心机制**: 构造 EN-ZH / EN-ES 对齐事实，利用 activation patching 度量 shared entity subwords、English gloss prompts、translation heads 的中介作用；编辑时显式加入 bridge prompts 触发这些 mediator。
- **非显然性**: 直觉认为"多语模型参数共享，英文改了其他语言自然跟着变"；但事实记忆可能共享，访问路径却是语言特异的。
- **贡献类型**: empirical finding + new method
- **风险**: LOW — 只要证明传播显著不对称就已是 solid contribution
- **工作量**: 4-5 person-weeks
- **最相近工作**: RippleEdits (TACL 2024) + Cross-lingual Editing Survey (2025) — delta: 现有跨语工作关注编辑成功率，这里关注"桥接中介"机制和不对称传播路径

---

## IDEA-06: Beyond Parameter Count: Representation Anisotropy Governs the Scaling Law of Ripple Effects
- **论点**: We show that apparent scaling laws of ripple effects collapse onto a single curve once conditioned on subject-state anisotropy, implying size is a proxy rather than a cause.
- **解决的 Gap**: G6（涟漪效应与模型规模的 scaling law 未知）
- **核心机制**: 跨模型尺寸和家族测量 subject token 表征的 anisotropy / effective rank / edit Jacobian concentration，再用这些几何量而非参数量去拟合 ripple breadth/depth。
- **非显然性**: 领域默认把"模型越大，表现越如何"当主变量；但如果相近尺寸模型的 ripple 差异远大于跨尺寸差异，真正的自变量不是 size。
- **贡献类型**: empirical finding + new formulation
- **风险**: MEDIUM — 模型家族差异和算力预算引入混杂
- **工作量**: 6-8 person-weeks
- **最相近工作**: LAND (CCL 2025) — delta: LAND 看不同表达的知识神经元重叠，这里给出跨尺度的几何预测律

---

## IDEA-07: Budgeted Ripple Editing: Constrained Diffusion on Latent Association Graphs
- **论点**: We show that propagation boundaries can be explicitly controlled by optimizing edits as constrained diffusion over a latent association graph with separate budgets for missed and spurious propagation.
- **解决的 Gap**: G7（编辑传播的可控性缺失）
- **核心机制**: 将编辑目标写成带双重预算的拉格朗日优化：锚点事实必须更新、保留事实必须不变、传播质量沿关联图扩散，under-propagation 和 over-propagation 分别受预算约束；实现上可落在 side memory 或低秩 adapter。
- **非显然性**: "关联图本来就有噪声，边界不可控"——但 benchmark 评测的就是传播范围是否校准，哪怕图有噪声，显式区分漏传和误传就比无约束编辑更优。
- **贡献类型**: new method
- **风险**: MEDIUM — 成败取决于关联图质量和优化稳定性
- **工作量**: 7-9 person-weeks
- **最相近工作**: AlphaEdit (ICLR 2025) — delta: AlphaEdit 通过 null-space 保护总体知识，这里直接把"传播半径/范围"做成一等优化对象

---

## IDEA-08: Text Facts, Visual Concepts: Asymmetric Ripple Paths in Multimodal Knowledge Editing
- **论点**: We show that factual edits in vision-language models propagate through separate name-based and attribute-based concept slots, yielding sharply different behavior in text QA, captioning, and image-grounded reasoning.
- **解决的 Gap**: G8（涟漪效应在多模态模型中完全未探索）
- **核心机制**: 对 VLM 做文本事实编辑后，同时测 text-only QA、image-grounded QA、attribute-only counterfactual image 三条路径，并用 causal patching 区分信号经由 textual entity tokens 还是 VL cross-attention heads 传播。
- **非显然性**: 大多数人假设"LLM backbone 改了，VLM 就跟着改"；但视觉 grounding 可能绕开文本实体记忆，走另一套概念槽位。
- **贡献类型**: empirical finding + diagnostic
- **风险**: HIGH — 多模态编辑工具链和干净 benchmark 都不成熟
- **工作量**: 8-10 person-weeks
- **最相近工作**: RippleBench (NeurIPS 2025 Workshop) — delta: RippleBench 只看文本语义距离，这里研究跨模态非对称传播路径

---

## IDEA-09: From Ripple to Drift: Causal Mediation Analysis of Post-Edit Behavioral Changes
- **论点**: We show that a substantial share of measured ripple effects are heuristic answer drift rather than genuine knowledge propagation by decomposing total post-edit change into mediated and direct effects.
- **解决的 Gap**: G9（缺乏基于因果推断的涟漪效应分析框架）
- **核心机制**: 把 retrieved premises、reasoning tokens、特定 heads 设为 mediator，用 activation intervention 估计 natural indirect effect，把"通过有效知识链传播导致的变化"和"直接输出偏移"拆开。
- **非显然性**: 社区默认"改后下游答案变了就是 ripple"；但同样的答案变化也可能只是模板偏置或置信度漂移，并不表示模型世界知识更新了。
- **贡献类型**: new formulation + diagnostic
- **风险**: MEDIUM — transformer 上的因果识别不完美，但下界估计足以挑战现有评测解释
- **工作量**: 6-8 person-weeks
- **最相近工作**: Pitfalls (ICLR 2024) — delta: Pitfalls 定性说有 conflict/distortion，这里给出可量化的因果分解

---

## IDEA-10: Tracing the Edit Signal: Layerwise Transport Paths of Ripple Effects in Transformers
- **论点**: We show that ripple effects travel through a sparse set of bottleneck heads and MLP channels that can be recovered by path-integrated activation patching between pre- and post-edit runs.
- **解决的 Gap**: G10（神经元级涟漪传播路径追踪方法缺失）
- **核心机制**: 对编辑前后同一 query 的 forward pass 做 path-integrated patching，给 residual-stream edge、attention head、MLP channel 分配 transport score；再通过定点 ablation 验证 top paths 是否真是 ripple bottleneck。
- **非显然性**: "知识太分布式，路径级追踪不可信"——但存储可能分布式，某个具体 edit-query 对的运输路径却可能很稀疏。
- **贡献类型**: diagnostic
- **风险**: MEDIUM — attribution 容易噪声大，但有可证伪的 bottleneck ablation 验证
- **工作量**: 5-7 person-weeks
- **最相近工作**: LAND (CCL 2025) — delta: LAND 看静态 neuron overlap，这里追踪的是编辑条件下的动态传播路径
