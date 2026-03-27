# Research Proposal: Debiased Swiss Tournaments for LLM Evaluation

## Problem Anchor
- **核心问题**: 在固定评测预算 B（LLM judge 调用次数）下，什么赛制和聚合器能最稳地从有偏、非传递的 LLM pairwise judge 中恢复 n 个模型的真实排序？
- **必须解决的瓶颈**: 位置交换去偏被广泛使用但缺乏极小极大最优性保障；赛制设计理论未引入 LLM 评测领域。
- **非目标**: 不研究 LLM judge 的训练/微调；不研究非 pairwise 评测方法；不追求完整的非传递性极小极大理论。
- **约束**: ICML 2026；理论+仿真+中等规模 LLM judge 实验；Chatbot Arena 和 AlpacaEval 数据公开可用。
- **成功条件**: (1) 证明 Debiased Copeland 极小极大最优性 + 2× 不可避免性；(2) 实验证明 Debiased-Swiss 比随机配对效率高 2×+。

## Skeleton
- **State A**: 审稿人知道 LLM judge 有偏且非传递，但不知道赛制设计、去偏方法和排序理论如何在理论上连接。
- **State B**: 审稿人相信 Swap-and-Agree 天然消除位置偏差（Lemma）、Debiased Copeland 达到无偏极小极大速率（Theorem 2）、2× 代价不可避免（Theorem 3）、Debiased-Swiss 是固定预算下的近最优实用赛制。
- **Skeleton Path**: 噪声模型 → Swap-and-Agree Lemma → 偏差退化定理 → Debiased Copeland 最优性 + 2× 下界 → 赛制效率分析 → Debiased-Swiss 方法+实验

## Technical Gap

当前方法的三层失败：

1. **聚合器层面**: BT/Elo 假设无循环（BTL 模型）。Copeland (P11) 不假设 BTL 且极小极大最优——但仅在无偏情形下。LLM judge 的位置偏差使 Copeland 计数被系统性污染。

2. **赛制层面**: Chatbot Arena 随机配对浪费大量预算在排序已确定的悬殊模型对上。Swiss 赛制自适应配对实力相近的模型（P16 证明其在体育赛制中最优），但尚未用于 LLM 评测，且有偏 judge 下的行为未被分析。

3. **去偏层面**: 位置交换被广泛使用（P01, P03），但其在极小极大意义下的最优性和 2× 预算代价的不可避免性未被证明。

## Method Thesis
- **One-sentence thesis**: 我们证明 Swap-and-Agree 判定（位置交换+一致性检查）利用 logistic 函数的充分统计量性质天然消除位置偏差（概率比值 e^{2(s_i-s_j)} 不依赖 δ），由此构造的 Debiased Copeland 达到无偏 Copeland 的极小极大速率仅损失 2× 常数，且 2× 不可避免；结合 Swiss 自适应配对得到固定预算下近最优的 LLM 评测赛制。
- **Why smallest adequate intervention**: 不发明新聚合器（复用 Copeland），不修改 LLM judge（黑盒），仅优化 "比较哪些对" 和 "如何去偏"。
- **Why timely**: P01 (ICML 2025 Spotlight) 确认了非传递性问题；LLM 评测成本增长使预算效率成为关键。

## Contribution Focus
- **Dominant contribution**: **Swap-and-Agree Lemma + Debiased Copeland 极小极大最优性定理** — 证明位置交换+一致性判定在有偏 BTL 模型下消除偏差，恢复无偏速率，2× 代价信息论不可避免。
- **Supporting contribution**: **Debiased-Swiss 方法** — Swiss 配对 + Swap-and-Agree + Copeland 聚合，在仿真和真实 LLM judge 实验中验证效率增益。
- **Explicit non-contributions**: 不研究非传递性极小极大理论；不训练 LLM judge。

## Proposed Method

### Complexity Budget
- **Frozen/reused**: Copeland counting (P11); Swiss 配对规则 (P16); LLM judge (黑盒)
- **New**: Swap-and-Agree 判定规则 + Debiased Copeland 理论分析
- **Intentionally excluded**: 显式偏差估计; BT/Elo 聚合; UCB 自适应配对

### System Overview
```
Input: n 个模型, 预算 B

Debiased-Swiss 算法:
  1. 初始排名 σ₀ = random permutation
  2. For round r = 1, ..., R = ⌈log₂ n⌉:
     a. Swiss 配对: 按当前 Copeland 排名配对相邻模型
        Pairs_r = {(σ[1],σ[2]), (σ[3],σ[4]), ..., (σ[n-1],σ[n])}
     b. 对每对 (i,j) ∈ Pairs_r:
        - 查询 J(i,j) → r₁   [i 在前]
        - 查询 J(j,i) → r₂   [j 在前]
        - Swap-and-Agree 判定:
          * r₁ = r₂ = "i wins" → C(i) += 1
          * r₁ = r₂ = "j wins" → C(j) += 1
          * r₁ ≠ r₂ → C(i) += 0.5, C(j) += 0.5  [tie]
     c. 更新排名: σ = argsort(C, descending)
  3. 总预算: B = 2n · R = O(n log n)

Output: 最终排名 σ* = argsort(C, descending)
```

### Core Mechanism: Swap-and-Agree Lemma

**Lemma (Swap-and-Agree)**: 设 P(i beats j | i first) = σ(s_i - s_j + δ) 其中 σ(z) = 1/(1+e^{-z})。双向比较后使用 Swap-and-Agree 判定（一致→按结果，不一致→tie），则：

P(agree on i wins) / P(agree on j wins) = e^{2(s_i - s_j)}

与偏差 δ 无关。

**证明**:
设 x = s_i - s_j。
- P(agree on i) = σ(x+δ)·σ(x-δ)
- P(agree on j) = [1-σ(x+δ)]·[1-σ(x-δ)]
- 比值 = e^{(x+δ)} · e^{(x-δ)} = e^{2x}  ∎

**推论**: Swap-and-Agree 是 s_i - s_j 的充分统计量。去偏完全来自 logistic 函数的代数性质，不需要估计 δ。

**Remark**: 对任意模型对相关的偏差 δ(i,j)（非常数），Lemma 仍然成立——只要每对的两次查询使用相同的 δ(i,j)。

### 主要定理

**Theorem 1 (偏差退化)**:
在 BTL + 常数偏差 δ 模型下，n 个模型，B 次单向比较预算。标准 Copeland（不做位置交换）的 top-k 恢复极小极大误差下界包含附加项 Ω(δ² · n / B)。当 δ > Θ(√(B/n²)) 时，偏差项主导标准噪声项。

**Theorem 2 (Debiased Copeland 最优性)**:
Swap-and-Agree + Copeland 使用 B 次查询（B/2 对双向比较），其 top-k 恢复误差匹配无偏 Copeland (Shah & Wainwright 2018) 使用 B/2 次无偏比较的速率。即：去偏的 effective sample size = B/2。

**Theorem 3 (2× 不可避免性)**:
对任何不知道 δ 的算法 A，存在偏差值 δ 使得 A 需要至少 2× 于已知 δ 情形的样本量才能达到相同精度。即：Swap-and-Agree 的 2× 代价是极小极大最优的。

**证明策略**:
- Theorem 1: 构造两个实例 (s, +δ) 和 (s', -δ)，其中 s' 是 s 的局部排列交换。标准 Copeland 由于偏差无法区分两者。Le Cam 方法给出下界。
- Theorem 2: 由 Swap-and-Agree Lemma，去偏后的 agree 事件等价于从 BTL(2(s_i-s_j)) 中采样。每个 agree 事件消耗 2 次查询。套用 P11 的分析。
- Theorem 3: 构造 δ 的两个值 (+δ₀, -δ₀)。不做位置交换的算法在 KL 散度意义上无法区分两者（需要 2× 样本量来补偿信息损失）。Fano 不等式。

### Supporting Component: Swiss 配对效率

**命题**: 在 BTL 模型下，Swiss 赛制用 O(n log n) 次比较达到与 O(n²/log n) 次随机比较相同的 Kendall tau 精度。效率比 ≈ n/(log n)²。

**Debiased-Swiss 净效率**: 效率增益 / 去偏代价 = [n/(log n)²] / 2 ≈ n/(2(log n)²) > 1 当 n ≥ 8。

### Failure Modes and Diagnostics
1. **非 logistic 噪声**: Swap-and-Agree Lemma 对 logistic 函数成立。对一般链接函数 F，P(agree on i)/P(agree on j) 可能仍依赖 δ。实验验证鲁棒性。
2. **严重非传递**: Copeland 在 WST 下仍极小极大最优 (P11)。非传递性不破坏 Swap-and-Agree 的去偏性质（Lemma 不假设传递性），但破坏 Copeland 的排序保证。报告循环密度作为诊断。
3. **异质 tie rate**: 不同模型对的 disagreement 率可能差异很大。Copeland 计数中 0.5 分的 tie 不影响最终排序（因为 tie 对所有相关模型等价处理）。

### Novelty and Elegance Argument
本文的核心优雅性在于 **Swap-and-Agree Lemma**: logistic 函数的代数性质自然消除偏差，不需要显式估计偏差参数。这种 "简单观察→深刻后果" 的结构是数理统计论文的理想形式。

## Evaluation Sketch

### Experiment 1: 仿真 — 赛制对比
- n=20,50,100; BTL + δ∈{0, 0.1, 0.3, 0.5} + ε∈{0, 0.05, 0.1}
- 比较: Random / Round-Robin / Swiss / Debiased-Swiss
- 指标: Kendall tau vs 预算 B

### Experiment 2: 仿真 — 聚合器对比
- 固定 Swiss 赛制
- 比较: BT-MLE / Elo / Standard Copeland / Debiased Copeland
- 指标: Kendall tau vs δ

### Experiment 3: 真实 LLM judge
- GPT-4o 和 Claude-3.5 作为 judge
- 数据: MT-Bench + AlpacaEval, 20 个模型
- Ground truth: Chatbot Arena 排名
- 比较: Random+BT (Arena) vs Round-Robin+BT (P01) vs Debiased-Swiss
- 指标: Spearman 相关 vs judge 调用次数

### Ablation A: 去偏效果 (Standard vs Debiased Copeland, 固定 Swiss)
### Ablation B: 赛制效果 (Swiss vs Random vs RR, 固定 Debiased Copeland)
### Ablation C: 非传递性敏感性 (ε ∈ {0, 0.05, 0.1, 0.2})

### 成功标准
- Debiased-Swiss 在 δ>0 时比 Random+BT 节省 50%+ 预算
- 理论预测 Θ(δ²n) 退化与仿真吻合
- 真实 LLM judge 实验中 Spearman > 0.96

### 失败分析
- 如果 Swiss 增益被 2× 成本抵消 → negative finding: "Swiss 在有偏 judge 下不值得"
- 如果非 logistic 噪声严重 → 限制 Swap-and-Agree 的适用范围声明

## Resource Estimate
- **Scale**: MEDIUM (8-12 person-weeks: 4 周理论 + 4-8 周实验)
- **Compute**: LOW (仿真 CPU; LLM API ~$300-500)
- **Data**: Available (Chatbot Arena, MT-Bench, AlpacaEval)
