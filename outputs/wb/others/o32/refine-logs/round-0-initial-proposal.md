# Research Proposal: Debiased Swiss Tournaments for LLM Evaluation

## Problem Anchor
- **Bottom-line problem**: 在固定评测预算（即固定的 LLM judge 调用次数 B）下，什么赛制和聚合器能最稳地从有偏、非传递的 LLM pairwise judge 中恢复 n 个模型的真实排序？
- **Must-solve bottleneck**: 当前 LLM 评测系统（Chatbot Arena 用随机配对，AlpacaEval 用 baseline 比较）没有利用赛制设计理论来优化预算效率，且忽视了位置偏差对排序恢复的理论影响。位置交换去偏被广泛使用但缺乏极小极大最优性保障。
- **Non-goals**: 不研究 LLM judge 的训练/微调；不研究非 pairwise 的评测方法（如 pointwise scoring）；不追求完整的极小极大下界（留给 IDEA-01/04）。
- **Constraints**: ICML 2026 投稿；无需大规模计算（理论+仿真+中等规模 LLM judge 实验）；Chatbot Arena 和 AlpacaEval 数据公开可用。
- **Success condition**: (1) 理论证明 Debiased Copeland 在有偏模型下的极小极大最优性 + 2× 不可避免性；(2) 实验证明 Debiased-Swiss 比随机配对和 round-robin 效率高 2× 以上。

## Skeleton
- **State A**: 审稿人知道 LLM judge 有偏且非传递，知道 BT/Elo 是主流聚合器，知道 Swiss 在体育中最优，但不知道三者如何在理论上连接。
- **State B**: 审稿人相信 (1) 偏差使 Copeland 退化 Θ(δ²n)；(2) 位置交换恢复无偏速率（2× 不可避免）；(3) Debiased-Swiss 是固定预算下的近最优实用赛制。
- **Skeleton Path**: 噪声模型形式化 → 偏差退化定理 → Debiased Copeland 最优性 → 赛制效率分析 → Debiased-Swiss 方法+实验

## Technical Gap
当前方法在三个层面失败：

1. **聚合器层面**：BT/Elo 是主流但假设无循环（BTL 模型）。P01 证明 round-robin+BT 改善了排序，但 BT 本身在非传递数据上有 model misspecification。Copeland（P11）不假设 BTL 且极小极大最优——但仅在无偏情形下。当 LLM judge 有位置偏差 δ 时，Copeland 的每次比较 win/loss 判定都被偏差污染，极小极大速率退化。

2. **赛制层面**：Chatbot Arena 用随机配对（= 随机比较图），浪费大量预算在排序已确定的悬殊模型对上。Swiss 赛制自适应配对实力相近的模型，信息效率更高（P16）。但 Swiss 的 "强强配对" 规则在 LLM judge 有位置偏差时会放大偏差——因为实力相近的模型对更容易被偏差翻转结果。

3. **去偏层面**：位置交换（每对比较两次，交换位置）被广泛使用（P01, P03），但没人证明它在极小极大意义下最优。它的 2× 预算代价是否可避免？

## Method Thesis
- **One-sentence thesis**: Debiased-Swiss 赛制（Swiss 自适应配对 + 选择性位置交换 + Copeland 聚合）在固定预算下实现近极小极大最优的排序恢复，其理论保障来自 Debiased Copeland 的极小极大最优性证明和 Swiss 赛制的信息集中效应。
- **Why smallest adequate intervention**: 不发明新聚合器（复用 Copeland），不修改 LLM judge（黑盒使用），仅优化 "比较哪些对" 和 "如何去偏" 两个维度。
- **Why timely**: LLM 评测成本快速增长（GPT-5 级别 judge 一次调用成本显著），预算效率变得关键。P01 (ICML 2025 Spotlight) 刚刚确认非传递性是真实问题，为本工作提供了直接的实证基础。

## Contribution Focus
- **Dominant contribution**: Debiased Copeland 的极小极大最优性理论——证明位置交换在有偏情形下恢复无偏 Copeland 速率，且 2× 预算代价是信息论不可避免的。
- **Supporting contribution**: Debiased-Swiss 方法——将理论保障的去偏 Copeland 与信息高效的 Swiss 赛制结合，并通过实验验证其相比现有方法的效率增益。
- **Explicit non-contributions**: 不研究非传递性的极小极大理论（留给 IDEA-04）；不研究最优赛制的完整理论（留给 IDEA-01）；不训练/微调 LLM judge。

## Proposed Method

### Complexity Budget
- **Frozen/reused**: Copeland counting 算法（P11）; Swiss 配对规则（标准实现）; LLM judge（黑盒调用）
- **New**: (1) Debiased Copeland 算法（位置交换估计 δ + 去偏后的 win/loss 判定）; (2) Debiased-Swiss 配对策略（Swiss 配对 + 选择性去偏）
- **Intentionally excluded**: BT/Elo 聚合器（非理论焦点）; 自适应 UCB 配对（过于复杂）; 多 judge 聚合（范围外）

### System Overview
```
Input: n 个待评测模型, 总预算 B（LLM judge 调用次数）

Phase 1: Pilot Round (预算 B₁ = O(n log n))
  → 随机选择 O(n log n) 个模型对
  → 每对进行双向比较（位置交换），估计全局偏差 δ̂
  → 用 Copeland 计数得到粗略排序 σ₀

Phase 2: Swiss Rounds (预算 B₂ = B - B₁)
  → 共 R = O(log n) 轮 Swiss 配对
  → 每轮: 基于当前 Copeland 排名配对相邻模型
  → 每个配对: 双向比较（位置交换去偏）
  → 更新 Copeland 计数和排名

Output: 最终 Copeland 排名 σ*
```

### Core Mechanism: Debiased Copeland

**Input**: 模型对 (i,j), LLM judge J, 位置偏差估计 δ̂
**Output**: 去偏后的 win/loss 判定

**算法**:
1. 查询 J(i,j)（i 在前）→ 得到结果 r₁ ∈ {i wins, j wins}
2. 查询 J(j,i)（j 在前）→ 得到结果 r₂ ∈ {i wins, j wins}
3. 如果 r₁ 和 r₂ 一致 → 判定与结果一致
4. 如果 r₁ 和 r₂ 不一致（disagreement）→ 使用估计的 δ̂ 计算后验概率，偏向 "第二位置的结果"（因为第二位置受偏差影响更小时）
5. 更新 Copeland 计数: C(i) += I[i wins], C(j) += I[j wins]

**理论保障**（核心定理，待证明）:
- **Theorem 1** (偏差退化): 在 BTL + 位置偏差 δ 模型下，标准 Copeland 的 top-k 恢复极小极大误差为 Ω(max{标准速率, δ²·n/B})。当 δ² > B/n² 时，偏差项主导，标准 Copeland 不再最优。
- **Theorem 2** (Debiased Copeland 最优性): Debiased Copeland（位置交换 + 去偏判定）的极小极大误差匹配无偏情形的速率（P11 的速率），使用的有效样本数为 B/2。
- **Theorem 3** (2× 不可避免性): 任何不知道 δ 的算法，在最坏情况偏差下，至少需要 2× 于已知偏差情形的样本量。即：位置交换的 2× 代价是信息论不可避免的。

**证明策略**:
- Theorem 1: 构造偏差使得 Copeland 计数系统性高估/低估特定模型。使用 Le Cam 方法构造两个难以区分的偏差实例。
- Theorem 2: 位置交换将偏差 δ 转化为对称噪声，然后套用 P11 的无偏 Copeland 分析。关键：证明去偏后的 win/loss 判定等价于从无偏分布中采样。
- Theorem 3: 使用 Fano 不等式。构造 δ 的两个取值（+δ, -δ），证明不交换位置的算法无法区分两者。

**Training signal/loss**: 无（非学习方法）。

### Supporting Component: Debiased-Swiss 配对策略

**Input**: 当前 Copeland 排名 σ_current, 剩余预算
**Output**: 下一轮的模型配对集合

**规则**:
1. 按当前 Copeland 排名排序
2. 相邻排名的模型配对（rank 1 vs rank 2, rank 3 vs rank 4, ...）
3. 每个配对执行 Debiased Copeland（双向比较）
4. 如果预算紧张，对排名差距大的对可只做单向比较（信息量低，不值得 2× 成本）

**Why not contribution sprawl**: Debiased-Swiss 是 Debiased Copeland 的直接应用场景，不引入新的理论机制。Swiss 配对规则是现成的（P16, P17），我们只是将其与 Debiased Copeland 组合。

### Failure Modes and Diagnostics
1. **偏差非常数**: 如果 δ 依赖于模型对，位置交换只消除平均偏差。诊断：检查去偏后的 disagreement 率是否与模型对相关。缓解：分层估计 δ（按模型实力分组）。
2. **严重非传递**: 如果非传递循环密度很高，Copeland 排名本身不稳定。诊断：Phase 1 pilot 中计算三元组循环密度。缓解：报告循环密度并标注排名置信度。
3. **Swiss 配对错误放大**: 如果 pilot round 的粗略排名误差大，Swiss 配对的前几轮可能配错。缓解：Swiss 的自纠错特性（后续轮会根据更新的排名重新配对）。

### Novelty and Elegance Argument
- **vs P11 (Shah & Wainwright)**: P11 分析无偏 Copeland。我们扩展到有偏情形，证明偏差的退化速率和去偏的最优性。这不是 trivial extension——偏差项与 Copeland 计数的交互需要新的分析。
- **vs P01 (Non-Transitivity)**: P01 提出 round-robin+BT 但未分析 Swiss，也未证明任何极小极大最优性。我们提供理论保障。
- **vs P16 (Sziklai et al.)**: P16 通过仿真发现 Swiss 最优但假设无偏比较器。我们分析有偏比较器下 Swiss 的行为，发现偏差放大效应并提出解决方案。
- **整体**: 一个理论贡献（Debiased Copeland 最优性）+ 一个方法论贡献（Debiased-Swiss），理论驱动方法、方法验证理论，形成紧密的论文结构。

## Evaluation Sketch
- **验证方式**: (1) 仿真实验：在 BTL+偏差+非传递模型下模拟不同赛制的排序恢复质量 vs 预算曲线；(2) 真实 LLM judge 实验：使用 GPT-4o / Claude 作为 judge，在 MT-Bench / AlpacaEval 上比较赛制效率
- **核心指标**: Kendall tau 距离（排序恢复误差）vs 预算使用量
- **成功样例**: Debiased-Swiss 在相同 Kendall tau 精度下，比随机配对节省 50%+ 预算；理论预测的退化速率 Θ(δ²n) 与实验吻合
- **失败样例**: Swiss 的效率增益被去偏的 2× 成本完全抵消（此时结论变为 "Swiss 在有偏 judge 下不值得"，这也是有价值的 negative finding）

## Resource Estimate
- **Scale**: MEDIUM (6-10 person-weeks)
- **Compute**: LOW-MEDIUM (LLM judge API 调用费用 ~$200-500；仿真在单 CPU 上运行)
- **Data**: Available (Chatbot Arena 公开数据 + MT-Bench + AlpacaEval)
