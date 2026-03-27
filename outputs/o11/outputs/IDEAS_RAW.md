# 生成的研究 Ideas（原始）

**方向**: 上下文学习（ICL）中示例顺序敏感性的几何拓扑解析与免训练去偏
**日期**: 2026-03-18
**模型**: gpt-5.4 (xhigh reasoning effort)
**景观来源**: outputs/LANDSCAPE.md（完整文献调研）
**生成数量**: 11
**Codex Thread ID**: 019d00d0-cd55-7ce2-b6be-33d73c252f40

---

## IDEA-01: Permutation Orbit Phase Transitions in In-Context Learning
- **论点**: We show that order-sensitive prompt sets induce non-contractible query-state orbits across permutations by running persistent homology on hidden-state clouds from sampled permutations of the same demonstrations.
- **Gap**: G1, G2, G9 — 拓扑工具从未用于分析ICL排列引起的隐状态变化
- **核心机制**: 研究对象是query token在排列空间中的轨道（permutation orbit）——同一组示例的不同排列产生的query隐状态构成连续激活空间中的点云。当因果掩码为不同排列创建不兼容的传输路径时，该点云出现拓扑空洞（holes）。
- **非显然性**: 怀疑论者会说排列是离散的所以拓扑是人为的；但轨道存在于连续激活空间中，空结果同样可以干净地否证拓扑作为解释层次的适用性。
- **贡献类型**: diagnostic + new formulation
- **风险**: MEDIUM — PH可能有噪声但骨架实验规模小
- **工作量**: 4-6 人周
- **最近工作**: Hidden Holes (Fitz et al. 2024) — delta: 对排列引起的推理时轨道做拓扑分析，而非训练轨迹

---

## IDEA-02: Alignment Fails Before Separability: A Layerwise Theory of Order Sensitivity
- **论点**: We show that permutation sensitivity arises mainly after task subspace formation by measuring that TR-like separability is stable across orders while TL-like label alignment rotates sharply with order in later layers.
- **Gap**: G1, G4, G7 — 两阶段机制在排列变化下如何变化从未被系统研究
- **核心机制**: 使用 Grassmann/CCA overlap 度量任务子空间的稳定性，用角度变化度量标签读出方向的偏移，然后测试哪个量预测精度崩溃。
- **非显然性**: 默认故事是坏排列完全无法诱导任务；如果同一任务子空间出现但最终方向改变则不成立。
- **贡献类型**: empirical finding + diagnostic
- **风险**: LOW — 直接扩展已有TR/TL探针
- **工作量**: 2-4 人周
- **最近工作**: Localizing TR and TL (2025) — delta: 排列条件下的阶段分解

---

## IDEA-03: The Dead Zone Is Rank-Deficient: Hidden-State Geometry of Middle Demonstrations
- **论点**: We show that the factorial dead zone has an inference-time geometric signature by finding that middle-position demonstrations contribute lower Jacobian rank, lower influence, and locally collapsed neighborhoods in the induced task representation.
- **Gap**: G5, G9 — 因果掩码拓扑死区理论的推理时几何后果未经验证
- **核心机制**: 估计每个示例对query状态的影响，测试中间位置示例是否占据更低的内在维度和更低的persistence mass。
- **非显然性**: 怀疑论者认为lost-in-the-middle只是注意力权重不足；如果表示本身变得低秩，则输出校准无法修复。
- **贡献类型**: empirical finding + theory bridge
- **风险**: LOW — 即使空结果也直接测试P06的隐状态推论
- **工作量**: 2-3 人周
- **最近工作**: Lost in the Middle at Birth (2026) — delta: 推理时几何而非初始化时代数

---

## IDEA-04: Permutation Barycenter Steering for Training-Free ICL Debiasing
- **论点**: We show that order variance can be reduced without training by steering the query toward a permutation barycenter computed from in-context vectors extracted from only a few sampled permutations and aggregated with a geometric median.
- **Gap**: G3, G8, G10 — 缺乏表示空间层面的免训练去偏方法
- **核心机制**: 将每个排列分解为稳定的任务成分加上特定于排列的干扰漂移，然后通过鲁棒聚合在隐空间中取消干扰，将重心补回单次运行。
- **非显然性**: 显然的反对是这只是昂贵的提示集成；如果K很小且增益来自表示空间干预而非输出投票则不成立。
- **贡献类型**: new method
- **风险**: MEDIUM — 干扰/任务分离必须足够低秩才能聚合
- **工作量**: 4-6 人周
- **最近工作**: In-context Vectors (Liu et al. 2024) — delta: 多排列鲁棒聚合用于去偏

---

## IDEA-05: Nullspace Projection Against Order Nuisance in Frozen Language Models
- **论点**: We show that a frozen LM can self-debias order sensitivity in one pass by projecting late-layer query states away from a low-rank permutation-sensitive subspace estimated from adjacent-swap perturbations.
- **Gap**: G3, G7 — 缺乏在表示空间层面的免训练几何干预
- **核心机制**: 用少量swap产生的激活差异估计干扰基底（nuisance basis），然后仅在TL-heavy层/头移除该基底，同时保持稳定的任务子空间。
- **非显然性**: 第一个反对是减去方向会破坏有用的任务信号；如果swap-difference方向与稳定任务子空间近乎正交则不成立。
- **贡献类型**: new method + diagnostic
- **风险**: HIGH — 低秩干扰分离可能失败，但失败仍可发表
- **工作量**: 5-7 人周
- **最近工作**: Xiang et al. (2024) — delta: 免训练隐状态干预而非微调

---

## IDEA-06: Adjacent-Swap Holonomy Localizes Permutation-Sensitive Heads
- **论点**: We show that order sensitivity is a non-commutative head-level phenomenon by measuring which heads produce path-dependent query transformations under different sequences of adjacent transpositions leading to the same final permutation.
- **Gap**: G1, G7 — TR heads和TL heads的排列敏感性是否不同？
- **核心机制**: 将相邻交换视为对称群的生成元，计算逐头的holonomy——非零holonomy标记那些不可约地编码顺序（而非加性地编码）的头。
- **非显然性**: 怀疑论者预期排序效应是弥散噪声；如果只有稀疏的头集合表现出强路径依赖性，则定向干预成为可能。
- **贡献类型**: new formulation + diagnostic
- **风险**: HIGH — 群作用框架新颖，可能干净地失败
- **工作量**: 6-8 人周
- **最近工作**: Localizing TR and TL (2025) — delta: 基于swap路径的逐头非交换性分析

---

## IDEA-07: Long-Context ICL Undergoes a Topological Regime Shift
- **论点**: We show that beyond a critical number of demonstrations, order sensitivity changes qualitatively from smooth rotational drift to disconnected representation basins by sweeping demo count and tracking connectivity of query manifolds across permutations.
- **Gap**: G1, G2, G9 — 长上下文ICL的顺序敏感性是否质变而非量变？
- **核心机制**: 测量排列引起的query状态是否保持在一个连通流形上，还是随上下文长度增长分裂为多个聚类。
- **非显然性**: 常见假设是长上下文行为只是更强的U形；如果存在离散的体制变化，短上下文去偏器将范畴性地失败而非逐渐失效。
- **贡献类型**: empirical finding + new formulation
- **风险**: MEDIUM — 阈值可能存在也可能不存在，但两种结果都有意义
- **工作量**: 3-5 人周
- **最近工作**: Lost in the Middle (Liu et al. 2023) — delta: 排列条件下的拓扑结构而非输出精度曲线

---

## IDEA-08: When Permutation Invariance Hurts: Separating Useful from Harmful Position Bias
- **论点**: We show that full permutation invariance is not always desirable by separating order effects into a task-aligned curriculum component and a task-orthogonal nuisance component in hidden space.
- **Gap**: G1, G3, G6 — 排列不变是否必然牺牲有用的归纳偏置？
- **核心机制**: 构造配对任务（排序有意义 vs 排序任意），然后在隐空间中分解位置效应为帮助任务诱导的方向和仅产生任意方差的方向。
- **非显然性**: 领域通常将不变性视为无条件好事；如果某些位置结构在少样本歧义下充当课程先验则不成立。
- **贡献类型**: empirical finding + new formulation
- **风险**: MEDIUM — 需要仔细的任务构造，但两种结果均可发表
- **工作量**: 4-6 人周
- **最近工作**: InvICL (Fang et al. 2025) — delta: 有益 vs 有害排序效应的可证伪分解

---

## IDEA-09: RoPE Phase Re-centering for Training-Free Order Debiasing
- **论点**: We show that a substantial fraction of order sensitivity in RoPE-based LMs is geometric phase drift by re-centering rotary phases within the demonstration block at inference and reducing primacy and recency without updating weights.
- **Gap**: G1, G3, G6 — 缺乏免训练的位置几何干预方法
- **核心机制**: 保持局部token顺序不变，但重新映射绝对旋转相位使所有示例相对于query等距定位，均衡接受域几何而非改变内容。
- **非显然性**: 看起来在推理时改变位置会破坏模型；如果有害信号主要是全局相位偏移且干预限于结构化的demo段则不成立。
- **贡献类型**: new method + mechanistic test
- **风险**: MEDIUM — 模型特异性但可尖锐地证伪
- **工作量**: 3-5 人周
- **最近工作**: Xiang et al. (2024) — delta: 直接推理时位置几何干预

---

## IDEA-10: Topology-Aware Order Selection Without Labels
- **论点**: We show that good demonstration orders can be predicted without labels or exhaustive search by selecting permutations whose early-to-mid-layer query orbit is topologically simplest under small perturbations.
- **Gap**: G2, G8 — PH工具未用于排列选择；缺乏无标签的排序选择方法
- **核心机制**: 通过persistence mass或Betti复杂度对候选排列评分，假设拓扑简单的轨道意味着稳定的任务诱导。
- **非显然性**: 第一个反对是这只会重新发现长度或熵启发式；如果长度匹配和熵匹配的对比仍然显示拓扑更好地预测最终精度则不成立。
- **贡献类型**: new method + diagnostic
- **风险**: MEDIUM — 可能需要廉价的PH近似，但骨架实验简单
- **工作量**: 3-5 人周
- **最近工作**: Lu et al. (2022) — delta: 基于隐状态拓扑的排列评分而非输出熵

---

## IDEA-11: OrderBench: Cayley-Graph Evaluation for ICL Debiasing
- **论点**: We show that order debiasing methods should be evaluated on permutation energy landscapes rather than mean accuracy alone by benchmarking basin count, swap smoothness, worst-case regret, and searchability over the Cayley graph of permutations.
- **Gap**: G8 — 缺乏标准化的ICL顺序去偏评估基准
- **核心机制**: 将每个prompt集表示为相邻交换上的能量景观，使方法可以被判断是否平坦化了尖锐的basin还是仅仅平移了平均性能。
- **非显然性**: 均值和方差看起来足够，但它们隐藏了方法是否改善了最坏情况行为、局部平滑性或仅一个幸运区域。
- **贡献类型**: benchmark + diagnostic
- **风险**: LOW — 即使没有新算法也填补了清晰的空白
- **工作量**: 2-4 人周
- **最近工作**: Order Matters (2025) — delta: 标准化的景观级评估
