# Research Proposal: Bias-Robust Leaderboards via Conformal Rank Intervals

## Problem Anchor
- **Bottom-line problem**: LLM leaderboard 的排名基于 judge 的点估计，忽略了 judge bias 导致的排名不确定性——许多看似有意义的排名差距可能只是 presentation bias 的 artifact
- **Must-solve bottleneck**: 缺少量化 judge bias 对排名影响的方法——现有 conformal prediction 量化 judge score 的不确定性，但未考虑 bias-induced rank instability
- **Non-goals**: 不去偏（只量化不确定性）；不取代人类评测；不训练新 judge
- **Constraints**: CPU/API only, 4-6 person-weeks, ~5000-10000 API calls
- **Success condition**: (1) 在 MT-Bench/Arena-Hard 上展示 ≥30% 的模型对排名区间重叠; (2) Coverage 保证在 90% 置信水平成立; (3) 区间不至于宽到无信息（median interval width < total rank range / 2）

## Method Thesis
通过在 judging 过程中随机化 presentation transformations，收集 transformation residuals 作为 conformal calibration distribution，构建 split-conformal rank intervals，量化 judge bias 对 leaderboard 排名的影响。

## Contribution Focus
- **Dominant**: Transformation-residual-calibrated conformal rank intervals for judge-based leaderboards
- **Supporting**: 实证发现——在主流 leaderboard 上量化 bias-induced rank instability 的程度
- **Non-contributions**: 不提出去偏方法; 不训练 judge; 不声称新 conformal theory

## Proposed Method

### System Overview
```
Input: M models, N benchmark items, Judge J, K transformations {g_1,...,g_K}
  ↓
Step 1 (Data Collection): 对每个 (model, item) pair, 评估 J 在 original 和 K 个 transformed versions 上的输出
  → 得到 score matrix S[model, item, transform]
  ↓
Step 2 (Residual Computation): 对每个 (model, item), 计算 transformation residuals
  r_{m,i} = max_k |S[m,i,k] - S[m,i,0]|  (original vs transformed 的最大偏差)
  ↓
Step 3 (Calibration Split): 将 items 随机分为 calibration set I_cal 和 test set I_test
  ↓
Step 4 (Score Interval): 对 test items, 用 calibration residuals 构建 conformal score interval
  每个 model m 的 score interval: [Ŝ_m - q_{1-α}(r_cal), Ŝ_m + q_{1-α}(r_cal)]
  其中 q_{1-α} 是 calibration residuals 的 (1-α) quantile
  ↓
Step 5 (Rank Interval): 从 score intervals 推导 rank intervals
  model m 的 rank upper bound = 1 + #{m': lower(m') > upper(m)}
  model m 的 rank lower bound = M - #{m': upper(m') > lower(m)} + 1 (或 min-max 方法)
  ↓
Output: 每个 model 的 [rank_lower, rank_upper] interval + confidence level
```

### Transformations (与 SymmetryAudit 对齐)
1. g_pos: 答案位置交换
2. g_anon: 模型名称匿名化
3. g_rubric: Rubric 顺序反转

### Conformal Validity
核心保证: 如果 calibration 和 test items 是可交换的（i.i.d. 或 exchangeable split），则 score interval 的 coverage ≥ 1-α 在有限样本下精确成立。

Transformation residuals 作为 nonconformity score 的合理性: residual r_{m,i} 度量了 judge 在 item i 上对 model m 评分的 bias-induced variability。大的 r 意味着 judge 在该点对 presentation 敏感——score 不可信。

### Rank Interval 构造
使用 Bates et al. (2023) 的 conformal rank sets 方法:
- 先为每个 model 构建 marginal score interval
- 通过 pairwise comparison of intervals 推导 rank set
- 每个 model 的 rank set 是满足: 在所有 score intervals 的实现中，该 model 可能达到的所有 rank 值

### 关键 Insight
与 Sheng et al. (EMNLP 2025) 的区别:
- Sheng 的 residuals 来自 judge 的 inherent stochasticity (重复调用的方差)
- SymmetryAudit 的 residuals 来自 presentation perturbations (systematic bias)
- 前者量化 "judge 不稳定性"，后者量化 "judge bias 对排名的影响"
- 两者互补: 可以构建同时覆盖 stochasticity + bias 的 union interval

### Failure Modes
1. **区间过宽**: 如果 judge bias 很大，区间会覆盖大部分 rank range → 报告但不隐藏
2. **Coverage 不足**: calibration/test split 不满足可交换性 → 使用 random split 保证
3. **Transformation 不 label-preserving**: 同 SymmetryAudit，仅用 3 个精确变换

## Evaluation Sketch
- **实验 1**: MT-Bench, 5 个 GPT/Claude/Llama 模型, GPT-4o 作为 judge, K=3 transformations → 展示 rank intervals
- **实验 2**: Arena-Hard-Auto, 10+ 模型 → 展示哪些 rank gaps 真实/哪些被 bias 解释
- **实验 3**: Coverage 验证 — ground truth 从 human evaluation 获取
- **Key metric**: Coverage@90%, median interval width, fraction of rank pairs with overlapping intervals
- **Success**: Coverage ≥ 90%; ≥30% model pairs 的 rank intervals 重叠; 发现至少一个"被 bias 翻转的排名"
- **Failure**: Coverage < 80% 或 intervals 过宽无信息

## Resource Estimate
- **Scale**: MEDIUM (4-6 person-weeks)
- **Compute**: LOW (CPU only; ~M×N×K×R API calls; M=10, N=80, K=4, R=3 = 9600 calls)
- **Data**: Available (MT-Bench, Arena-Hard-Auto, 部分 human evaluation 数据公开)
