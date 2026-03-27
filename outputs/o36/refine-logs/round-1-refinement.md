# Round 1 Refinement

## Problem Anchor
[Verbatim from round 0]
- Bottom-line problem: 偏移下 conformal 覆盖失效，需要逐实例"预测 vs 拒判"决策 + 有限样本保证。
- Must-solve bottleneck: 偏移 CP 与选择性 CP 的理论断裂。
- Non-goals: 在线设置、概念偏移、模型训练、大规模计算。
- Constraints: ICML theory track；极低计算；1.5天实验。
- Success condition: 精确的选择性覆盖定理 + 最优拒判集刻画 + 实验验证。

## Anchor Check
- 原始瓶颈: 偏移下逐实例"预测 vs 拒判" + 有限样本覆盖保证
- 修订方法是否仍解决它: 是——聚焦于 accepted conditional target law Q_A 上的精确有效性
- 被拒绝的审稿人建议: 无——审稿人建议与 anchor 一致（collapse to smaller paper）

## Simplicity Check
- 修订后的 dominant contribution: 基于 accepted target law Q_A 的选择性 conformal 有效性 + 最优拒判集
- 移除/合并的组件: 将 Part B (IPM distribution repair) 从主定理降级为 Extension
- 被拒绝的复杂化建议: 无
- 为什么剩余机制仍是最小充分路线: 只改变"哪些测试点被接受"的决策 + 如何在接受子集上校准

## Top-2 Issues Diagnosed

### Issue 1: 协变量 IPM ≠ Conformal 覆盖
- Reader experience: 读到 Theorem 2 时会质疑"为什么 P_X 和 Q_{X|A} 在 IPM 意义下接近就意味着覆盖好？"
- Hostile reviewer critique: "d_F(P_X, Q_{X|A}) ≤ ε 是关于协变量分布的，不是关于 nonconformity score 分布的。你没有证明这个 surrogate 与实际覆盖有关。"
- Structural impact: Skeleton Step 3 (分布修复公式化) 的逻辑链断裂

### Issue 2: Theorem 1 的条件覆盖不够严谨
- Reader experience: 读到 P(Y ∈ Ĉ | X ∈ A_τ) ≥ 1-α 时会问"这个条件概率具体怎么计算？加权分位数在 accepted 子集上的有限样本保证是什么？"
- Hostile reviewer critique: "你声称 bounded weights 给出 validity，但标准 weighted CP 的 validity 是 marginal 的。条件在 acceptance 事件上后，需要新的证明。"
- Structural impact: Skeleton Step 2 (裁剪=选择性有效性) 不够严格

## Skeleton Gap Check
| Skeleton Step | Covered? | Assessment | Action |
|---------------|----------|------------|--------|
| Step 1 (覆盖退化) | 隐含 | superficial | 加一个 Proposition 0 量化 ESS→覆盖退化 |
| Step 2 (裁剪=有效性) | Part A | 需重写 | 用 Q_A + truncated ratio 重写 |
| Step 3 (分布修复) | Part B | 断裂 | 降级为 Extension，加 score-regularity 假设 |
| Step 4 (对偶→算法) | Part C | 依赖 Step 3 | 分离：clipping 算法独立，repair 作为 extension |
| Step 5 (实验) | Eval Sketch | adequate | 保持 |

## Changes Made

### 1. 重写 Theorem 1：基于 Q_A 的精确选择性有效性
- Reviewer said: "用 conditional target law Q_A 和 normalized truncated ratio 重写"
- Action: 全面重写 Part A，定义 Q_A = Q(·|X ∈ A_τ)，truncated ratio w_A(x) = w(x)1{x ∈ A_τ}/Q(A_τ)，在 Q_A 下的 weighted exchangeability 给出精确覆盖
- Reasoning: 这是标准 weighted CP 在受限子集上的正确推广
- Impact: Theorem 1 变为严格的有限样本结果

### 2. 新增 Theorem 2：最优拒判集的刻画
- Reviewer said: "prove one clean optimality result for clipping"
- Action: 证明在 sup_x dQ_{X|A}/dP_X ≤ B 约束下，最大 retention 的集合是 w(x) 的阈值集
- Reasoning: 给出"为什么 clipping 不只是启发式而是最优的"
- Impact: 从 diagnostic 升级为 optimality result

### 3. 降级 Part B 为 Extension
- Reviewer said: "demote distribution repair to optional extension under score-regularity"
- Action: Part B 变为 Section 5 Extension，加 Lipschitz score + 分位数正则性假设
- Reasoning: 避免 IPM-on-X ≠ coverage-on-scores 的致命攻击
- Impact: 论文从"两个半成品"变为"一个完整定理 + 一个有前景的扩展"

## Revised Proposal

# Research Proposal: Selective Validity via Accepted-Target Reweighting: When Clipping Is Optimal Conformal Abstention

## Problem Anchor
[Same as above]

## Skeleton (Updated)
- State A: 偏移下加权 CP 用 clipping 减小方差是启发式的，引入偏差需要额外 correction。选择性 CP 假设可交换性。
- State B: Clipping 不是启发式——它定义了一个精确有效的选择性 conformal 规则，而且在 bounded density ratio 约束下是最优的（最大 retention）。Score-regularity 条件下可推广到 IPM repair。
- Path: 
  1. 加权 CP 覆盖退化的定量刻画（Proposition）
  2. Accepted target law Q_A + truncated ratio → 精确选择性有效性（Theorem 1）
  3. Bounded ratio 约束下阈值集的最优性（Theorem 2）
  4. 估计权重的有限样本保证（Theorem 3）
  5. Extension: score-regularity 下的 IPM repair（Proposition）
  6. 实验验证

## Technical Gap
加权 CP (Tibshirani et al., 2019) 全局加权但权重方差大时覆盖退化。CLISF (2025) 裁剪 + inflation 修正恢复近似全局覆盖但不是精确的。选择性 CP (SCRC/SCOP) 在可交换下精确但偏移下失效。

**Missing piece**: 在偏移下，将裁剪/拒判理解为选择性 CP 的一种，给出精确有效性定理和最优性。

## Method

### Proposition 0: 加权 CP 覆盖退化
对加权 CP，覆盖退化与 effective sample size N_eff = (Σw_i)²/Σw_i² 相关。具体地，coverage gap ≤ C·√(1/N_eff)·log(1/δ)。当 density ratio 有重尾时，N_eff 可以远小于 n。

### Theorem 1 (精确选择性有效性):
设 {(X_i, Y_i)}_{i=1}^n iid ~ P，(X_{n+1}, Y_{n+1}) ~ Q。设 w(x) = dQ_X/dP_X 已知。
对任意可测集 A ⊆ X，定义 accepted target law Q_A(·) = Q(·|X ∈ A)。
定义 truncated ratio:

  w_A(x) = w(x)·1{x ∈ A} / ∫ w(x')1{x' ∈ A} dP_X(x')

则 (X_1,Y_1),...,(X_n,Y_n),(X_{n+1},Y_{n+1}) 在 Q_A 下满足 weighted exchangeability（权重为 w_A），因此以 w_A 为权重的 split conformal 预测集满足：

  P_{Q_A}(Y_{n+1} ∈ Ĉ(X_{n+1})) ≥ 1 - α

这等价于：P_Q(Y_{n+1} ∈ Ĉ(X_{n+1}) | X_{n+1} ∈ A) ≥ 1 - α。

**关键**: 对 A = A_τ = {x: w(x) ≤ τ}，truncated ratio w_{A_τ} 有界（≤ τ/Q(A_τ)），因此加权分位数估计稳定，实现精确有限样本选择性覆盖。

### Theorem 2 (阈值集最优性):
在约束集 {A measurable: ess sup_{Q_A} w_A ≤ B} 中（即 accepted 子集上 truncated ratio 有界于 B），使 Q(A) 最大化的集合必为 w(x) 的 sub-level set A* = {x: w(x) ≤ τ*}，其中 τ* 由 B 和 Q 唯一确定。

**证明思路**: Neyman-Pearson 引理的变体——在密度比有界约束下最大化 retention 等价于一个假设检验问题。

**Corollary**: 这给出了精确的 Pareto 前沿 (retention, max ratio) → (Q(w ≤ τ), τ/Q(w ≤ τ))，实践者可根据需求选择 τ。

### Theorem 3 (估计权重的有限样本保证):
当 w 未知但由独立的无标签样本 {X'_j} ~ Q 通过 logistic regression 估计为 ŵ 时，以 ŵ 构造的 clipping gate A_τ̂ 满足：

  P(Y_{n+1} ∈ Ĉ(X_{n+1}) | X_{n+1} ∈ A_τ̂) ≥ 1 - α - O(‖ŵ - w‖_{∞,A_τ̂} / Q(A_τ̂))

即覆盖松弛与 accepted 区域上的权重估计误差成正比。

### Extension (Section 5): Score-Space Repair
在额外假设下（nonconformity score s(x,y) 关于 x 是 L-Lipschitz 的），可将 Theorem 1 从 clipping gate 推广到 IPM repair gate：

若 d_F(P_X, Q_{X|A}) ≤ ε 且 score 是 L-Lipschitz，则选择性覆盖松弛为 O(Lε)。

这将分布修复思想与 conformal 覆盖正式联系起来，但需要额外的正则性假设。

### Algorithm
```
Input: calibration {(X_i,Y_i)}, unlabeled target {X'_j}, confidence 1-α, threshold τ
1. Estimate ŵ via logistic regression on {X_i} (label 0) ∪ {X'_j} (label 1)
2. Define gate: A_τ(x) = 1{ŵ(x) ≤ τ}
3. For accepted calibration points {i: X_i ∈ A_τ}:
   Compute truncated weights w̃_i = ŵ(X_i) / Σ_{j∈A_τ} ŵ(X_j)
4. Compute nonconformity scores s_i = s(X_i, Y_i) for accepted points
5. Compute weighted quantile: q̂ = inf{q: Σ_{i∈A_τ} w̃_i · 1{s_i ≤ q} ≥ 1-α}
6. For new test point x: if ŵ(x) ≤ τ, output Ĉ(x) = {y: s(x,y) ≤ q̂}; else ABSTAIN
```

### Novelty and Elegance
- **vs CLISF**: CLISF clips weights for variance reduction then inflates for global coverage. We clip to define the rejection set, achieving EXACT selective coverage without inflation.
- **vs WR-CP**: WR-CP globally optimizes representations; we locally select subsets.  
- **vs SCRC**: SCRC assumes exchangeability; we handle shift natively via truncated ratios.
- **Elegance**: One insight ("clipping = optimal selective validity"), three theorems building on it, no new models or training.

## Evaluation Sketch
1. **Synthetic**: 2D Gaussians with exact w(x), verify Theorems 1-2 coverage
2. **Estimated weights**: Same with logistic ŵ, verify Theorem 3 slack
3. **CIFAR-10→10.1**: Frozen ResNet18 features, compare selective coverage vs retention
4. **Baselines**: Global WCP, CLISF+inflation, entropy rejection, SCRC (under exchangeability)
5. **Metrics**: Selective coverage, retention rate, prediction set size

## Resource Estimate
- Scale: SMALL (2-3 person-weeks theory + 2 days experiments)
- Compute: LOW (CPU only)
- Data: Available
