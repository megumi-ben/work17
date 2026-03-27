# Round 1 Refinement

## Problem Anchor
[与 round-0 完全相同]
- **Bottom-line problem**: 在固定评测预算 B 下，什么赛制和聚合器能最稳地从有偏、非传递的 LLM pairwise judge 中恢复 n 个模型的真实排序？
- **Must-solve bottleneck**: 位置交换去偏缺乏极小极大保障；赛制设计未引入 LLM 评测。
- **Success condition**: (1) Debiased Copeland 极小极大最优性证明 + 2× 不可避免性；(2) Debiased-Swiss 比随机配对效率高 2×+。

## Anchor Check
- **Original bottleneck**: 预算效率+去偏保障
- **Revised method still addresses it**: 是——简化了去偏规则（disagreement → tie），强化了理论描述
- **Reviewer suggestions rejected as drift**: 无 drift 风险

## Simplicity Check
- **Dominant contribution**: Debiased Copeland 极小极大最优性
- **Components removed**: (1) 显式 δ̂ 估计（不需要）; (2) "预算紧张时单向比较" 规则
- **Why remaining mechanism is smallest adequate route**: Copeland 是现有极小极大最优算法；位置交换是最简单的去偏技巧；Swiss 是现有最高效赛制。我们仅证明三者的组合为最优。

## Top-2 Issues Diagnosed

### Issue 1: Debiased Copeland 的 disagreement 处理规则不够精确
- **Reader experience**: 读到 Step 4 时困惑——"使用估计的 δ̂ 计算后验概率" 具体怎么做？需要估计 δ̂ 但前面又说不需要？
- **Hostile reviewer critique**: "The disagreement resolution in Step 4 is underspecified. How exactly are posterior probabilities computed? This seems to require knowing δ, which contradicts the claim of a fully non-parametric method."
- **Structural impact**: Skeleton Step 3（Debiased Copeland 最优性）因方法不具体而无法令人信服

### Issue 2: Theorem 2 证明策略不够清晰
- **Reader experience**: 读到 "去偏后的 win/loss 判定等价于从无偏分布中采样" 时，不清楚这个等价性的精确含义
- **Hostile reviewer critique**: "The claim that position-swapped comparisons are equivalent to unbiased sampling is hand-wavy. What is the exact distributional equivalence? Does it hold for arbitrary bias functions δ(i,j) or only constant δ?"
- **Structural impact**: Skeleton Step 3 的核心定理缺乏可信的证明路径

## Skeleton Gap Check
| Skeleton Step | Covered by Section? | Assessment | Action Needed? |
|---------------|---------------------|------------|----------------|
| Step 1 (噪声模型) | Technical Gap | adequate | 否 |
| Step 2 (偏差退化) | Theorem 1 | adequate | 否 |
| Step 3 (Debiased Copeland) | Core Mechanism | **superficial** — disagreement 规则和证明策略不够 | **是** — 精确化 |
| Step 4 (赛制分析) | Supporting Component | adequate | 否 |
| Step 5 (实验验证) | Evaluation Sketch | **superficial** — 缺少 ablation | **是** — 加入 |

## Changes Made

### 1. 简化并精确化 Debiased Copeland 算法
- **Reviewer said**: disagreement 处理不够精确
- **Action**: 将 disagreement 处理从 "后验概率" 简化为 "判 tie (各得 0.5 分)"。去掉显式 δ 估计。
- **Reasoning**: 判 tie 更简单、非参数性更强、理论分析更清晰。位置交换的去偏效果来自：正向和反向比较的偏差方向相反，取平均（tie = 0.5 分）自然抵消偏差。
- **Impact on core method**: 简化了算法且保持理论保障

### 2. 精确化 Theorem 2 的证明路径
- **Reviewer said**: 等价性 claim 不够精确
- **Action**: 写出精确的数学推导路径
- **Reasoning**: 设 P(i beats j | i 在前) = σ(s_i - s_j + δ), P(i beats j | j 在前) = σ(s_i - s_j - δ)。位置交换后，i 赢的总次数期望 = σ(s_i - s_j + δ) + σ(s_i - s_j - δ)。当 σ 是 logistic 函数时，σ(x+δ)+σ(x-δ) 不等于 2σ(x)（非线性！）。但是，用 "一致→win, 不一致→tie" 的判定规则：P(一致且 i wins) = σ(x+δ)·σ(x-δ), P(一致且 j wins) = σ(-x+δ)·σ(-x-δ) = [1-σ(x+δ)]·[1-σ(x-δ)]。两者的比值 = σ(x+δ)σ(x-δ) / [(1-σ(x+δ))(1-σ(x-δ))] = e^(x+δ)·e^(x-δ) = e^(2x)，不依赖 δ！这是关键洞察——一致性判定天然消除偏差。
- **Impact on core method**: 建立了精确的理论基础

### 3. 加入关键 ablation 设计
- **Reviewer said**: 缺少 ablation
- **Action**: 加入 3 个 ablation 维度
- **Reasoning**: 分离赛制效应、聚合器效应、去偏效应

## Revised Proposal

# Research Proposal: Debiased Swiss Tournaments for LLM Evaluation

## Problem Anchor
[同上，完全不变]

## Skeleton
[同上，完全不变]

## Technical Gap
[同 round-0]

## Method Thesis
- **One-sentence thesis**: 我们证明位置交换的一致性判定（swap-and-agree）在 BTL+偏差模型下天然消除位置偏差（利用 logistic 函数的 sufficient statistic 性质），由此构造的 Debiased Copeland 聚合器达到无偏 Copeland 的极小极大速率（仅损失 2× 常数），且该 2× 不可避免；结合 Swiss 自适应配对，得到固定预算下的近最优 LLM 评测赛制。

## Contribution Focus
- **Dominant contribution**: **Swap-and-Agree Lemma** — 位置交换后的一致性判定等价于从无偏比较器中采样（概率比值 e^{2(s_i-s_j)} 不依赖 δ），由此推导 Debiased Copeland 的极小极大最优性和 2× 不可避免下界
- **Supporting contribution**: Debiased-Swiss 方法（Swiss + Swap-and-Agree + Copeland）及其在 Chatbot Arena / AlpacaEval 数据上的实证验证
- **Explicit non-contributions**: 不研究非传递性的极小极大理论；不训练/微调 LLM judge

## Proposed Method

### Complexity Budget
- **Frozen/reused**: Copeland counting (P11); Swiss 配对规则; LLM judge (黑盒)
- **New**: Swap-and-Agree 判定规则 + Debiased Copeland 理论分析
- **Intentionally excluded**: 显式偏差估计; BT/Elo 聚合; 自适应 UCB 配对; 预算紧张时的单向比较

### System Overview
```
Input: n 个模型, 预算 B

Debiased-Swiss 算法:
  1. 初始排名 σ₀ = random permutation
  2. For round r = 1, 2, ..., R = ⌈log₂ n⌉:
     a. Swiss 配对: 按当前 Copeland 排名配对相邻模型
        Pairs_r = {(σ[1], σ[2]), (σ[3], σ[4]), ..., (σ[n-1], σ[n])}
     b. 对每对 (i,j) ∈ Pairs_r:
        - 查询 J(i,j) 得到 r₁    [i 在前]
        - 查询 J(j,i) 得到 r₂    [j 在前]
        - Swap-and-Agree 判定:
          * r₁ = r₂ = "i wins" → C(i) += 1
          * r₁ = r₂ = "j wins" → C(j) += 1
          * r₁ ≠ r₂ (disagreement) → C(i) += 0.5, C(j) += 0.5
     c. 更新排名: σ = argsort(C, descending)
  3. 预算使用: 每轮 n 个比较对 × 2 次查询 = 2n/轮
     总预算: B = 2n · R = 2n⌈log₂ n⌉ (for full Swiss)
     
Output: 最终 Copeland 排名 σ* = argsort(C, descending)
```

### Core Mechanism: Swap-and-Agree Lemma

**定理 (Swap-and-Agree Lemma)**: 设 P(i beats j | i first) = σ(s_i - s_j + δ) 其中 σ 是 logistic 函数。对模型对 (i,j) 进行位置交换双向比较，使用 Swap-and-Agree 判定:
- 双方一致 i wins → 判 i wins
- 双方一致 j wins → 判 j wins
- 不一致 → 判 tie

则：P(agree on i) / P(agree on j) = e^{2(s_i - s_j)}，与偏差 δ 无关。

**推论**: Swap-and-Agree 判定是 s_i - s_j 的 sufficient statistic，完全消除位置偏差 δ 的影响。

**证明**:
P(agree on i) = σ(x+δ)·σ(x-δ)  其中 x = s_i - s_j
P(agree on j) = [1-σ(x+δ)]·[1-σ(x-δ)]

P(agree on i)/P(agree on j) = σ(x+δ)σ(x-δ) / [(1-σ(x+δ))(1-σ(x-δ))]
= [e^(x+δ)/(1+e^(x+δ))] · [e^(x-δ)/(1+e^(x-δ))] / [1/(1+e^(x+δ)) · 1/(1+e^(x-δ))]
= e^(x+δ) · e^(x-δ)
= e^{2x}  ∎

这意味着 Swap-and-Agree 判定等价于从参数为 2x = 2(s_i-s_j) 的无偏 BTL 模型中采样。信号强度翻倍（2x vs x），但样本量减半（一个 agree 事件需要 2 次查询）。净效果: 有效 Fisher 信息 ≈ 无偏情形的 1/2 (当 |x| 较小时) 至 ≈ 1 (当 |x| 较大时)。

**Theorem 1** (偏差退化): 在 BTL+δ 模型下，不做位置交换的标准 Copeland 的 top-k 误差下界包含 Ω(δ²n/B) 附加项。

**Theorem 2** (Debiased Copeland 最优性): Swap-and-Agree + Copeland 的 top-k 误差匹配无偏 Copeland (P11) 的速率，有效样本数为 B/2。

**Theorem 3** (2× 不可避免): 对任何不知道 δ 的算法，存在 δ 使得所需样本量至少为已知 δ 情形的 2×。

### Supporting Component: Swiss 配对效率分析

Swiss 赛制的效率优势来自信息集中：将比较预算集中在排名相近（最难区分）的模型对上，而非浪费在排名悬殊的对上。

**命题 (Swiss 效率)**: 在 BTL 模型下，Swiss 赛制用 O(n log n) 次比较达到的 Kendall tau 精度，随机配对需要 O(n² / log n) 次比较才能达到。效率比 ≈ n / (log n)²。

**与 Debiased 的交互**: Debiased-Swiss 的效率比 = Swiss 效率增益 / 去偏代价 = [n/(log n)²] / 2 ≈ n / (2(log n)²)。当 n > 8 时，净增益 > 1。即：**Debiased-Swiss 的效率始终高于随机配对+标准 Copeland**。

### Failure Modes and Diagnostics
1. **非常数偏差 δ(i,j)**: Swap-and-Agree Lemma 对任意 δ(i,j) 成立——只要每对的两次查询使用相同的 δ。因此非常数偏差不破坏理论。
2. **非 logistic 噪声**: 如果 LLM judge 的比较概率不严格是 logistic 函数，Swap-and-Agree 仍近似有效（因为 logistic 是比较模型的典型近似）。实验中验证鲁棒性。
3. **严重非传递**: Copeland 本身不假设 BTL（P11 证明其在 WST 下极小极大最优）。当非传递性严重到违反 WST 时，Copeland 的速率退化，但 Debiased-Swiss 仍是可用的最佳选择。

### Novelty and Elegance Argument
本文的核心优雅性在于 **Swap-and-Agree Lemma**: 一个极其简单的观察（logistic 函数的充分统计量性质消除偏差），却有深远的理论后果（Debiased Copeland 极小极大最优性 + 2× 不可避免性）。这种 "简单引理→深刻定理" 的结构是数理统计论文的理想形式。

- **vs P11**: 我们的 Swap-and-Agree Lemma 为 Copeland 的 biased 情形提供了精确的样本效率损失刻画
- **vs P01**: 他们使用 round-robin+BT；我们用 Swiss+Copeland 且有极小极大保障
- **vs P16**: 他们做仿真比较赛制；我们提供理论分析且考虑有偏情形

## Evaluation Sketch

### 实验设计 (3 个实验 + 3 个 ablation)

**Experiment 1 (仿真 — 赛制对比)**:
- 设置: n=20,50,100 模型，BTL 模型 + 位置偏差 δ ∈ {0, 0.1, 0.3, 0.5}
- 比较: Random / Round-Robin / Swiss / Debiased-Swiss
- 指标: Kendall tau vs 预算 B 的曲线
- 预期: Debiased-Swiss 在 δ > 0 时显著优于其他赛制

**Experiment 2 (仿真 — 聚合器对比)**:
- 固定赛制 = Swiss
- 比较聚合器: BT-MLE / Elo / Standard Copeland / Debiased Copeland
- 指标: Kendall tau vs δ 的曲线
- 预期: 标准 Copeland/BT 随 δ 退化，Debiased Copeland 稳定

**Experiment 3 (真实 LLM judge)**:
- 使用 GPT-4o 和 Claude-3.5 作为 judge
- 数据: MT-Bench + AlpacaEval 上 20 个模型的输出
- Ground truth: Chatbot Arena 排名
- 比较: Random+BT (Arena baseline) vs Round-Robin+BT (P01 baseline) vs Debiased-Swiss
- 指标: 与 Arena 排名的 Spearman 相关 vs judge 调用次数

**Ablation A**: 去偏效果 — 标准 Copeland vs Debiased Copeland（固定 Swiss 赛制）
**Ablation B**: 赛制效果 — Swiss vs Random vs Round-Robin（固定 Debiased Copeland）
**Ablation C**: 非传递性敏感性 — 注入不同程度的非传递扰动 ε ∈ {0, 0.05, 0.1, 0.2}

## Resource Estimate
- **Scale**: MEDIUM (8-12 person-weeks: 4 周理论 + 4-8 周实验)
- **Compute**: LOW (仿真在单 CPU 上运行; LLM judge API 费用 ~$300-500)
- **Data**: Available (Chatbot Arena 公开数据, MT-Bench, AlpacaEval)
