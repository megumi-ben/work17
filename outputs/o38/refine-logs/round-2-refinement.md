# Round 2 Refinement

## Problem Anchor
[不变]

## Anchor Check
- 原始瓶颈: 域偏移下无标注校准+理论保证
- 修订后仍然解决: 是——证书不依赖凸性，只依赖 duality
- 拒绝的建议: 无

## Simplicity Check
- 核心贡献: DRO 形式化 + strong duality + 条件校准证书（不再声称凸性）
- 移除: Theorem 2 (凸性/全局最优声称)
- 为何仍最小充分: 证书本身不需要全局最优。任何可行 (b, λ) 都给出上界。

## Top-2 Issues

### Issue 1: 凸性定理是错的
- 读者体验: Brier score 通过 softmax 对 bias 不是全局凸的（reviewer 给出 binary 反例）
- 敌意审稿人: "Theorem 2 is false. The Hessian of BS(σ(t)) changes sign."
- 结构影响: 必须删除 Theorem 2，改为诚实地描述优化景观

### Issue 2: 证书声称过强
- 读者体验: "Provable certificates" 听起来像无条件保证，但实际是 KL-ball 条件下的
- 敌意审稿人: "How do you know the true target joint is in the KL ball?"
- 结构影响: 需精确定界 claim scope

## Changes Made

### 1. 删除 Theorem 2，替换为诚实的优化分析
- 动作: 不再声称凸性和全局最优。替换为:
  - **Proposition (Low-dimensional smoothness)**: D(b, λ) 关于 b ∈ R^K 是光滑的（Lipschitz 连续梯度），且 K 通常很小（10-1000），因此多起点梯度下降可高效找到近似解
  - **Proposition (Certificate validity at any feasible point)**: 对任何 (b, λ>0)（不一定是最优解），D(b, λ) 都是 worst-case Brier risk 的有效上界。因此算法不需要找到全局最优也能提供有效证书——只是证书可能不是最紧的。
- 影响: 论文变得诚实。证书的核心价值不变（任何可行解都给上界），但不再声称最优。

### 2. 精确定界证书 scope
- 动作: 明确标题和定理措辞:
  - 标题改为 "Distributionally Robust Bias Recalibration Under KL-Bounded Shift"
  - Theorem 3 改为: "给定 KL shift model P: KL(P||P_s) ≤ ρ，证书 C(ρ) = D(b, λ) 控制 worst-case Brier risk"
  - 添加讨论: ρ 的解释——它不声称覆盖所有偏移，而是量化"在多大偏移范围内校准仍有保证"
  - Corollary (Brier → calibration): REL ≤ BS ≤ C(ρ)，给出 reliability 上界

## Revised Proposal

# Research Proposal: Distributionally Robust Bias Recalibration Under KL-Bounded Shift

## Problem Anchor
- 根本问题: 模型部署到新环境后分布变了，只动最后一层 bias 让预测概率重新靠谱
- 必须解决的瓶颈: 现有无监督校准方法无理论保证
- 非目标: 不提升准确率；不修改 backbone/W；不需目标域标注
- 约束: CPU/单卡、几小时、理论密集 ICML
- 成功条件: ECE/Brier 优于 UTS/TS，附带有意义的条件校准证书

## Skeleton
- State A: 域偏移下无标注校准无理论保证
- State B: KL-DRO bias recalibration 给出条件校准证书，证书对任何可行解有效（不需要全局最优）
- Path: 问题 → KL-DRO 形式化 → Strong duality (Theorem 1) → 条件校准证书 (Theorem 2) → Brier→reliability 推论 (Theorem 3) → 优化实践 (Proposition: 低维光滑，多起点 GD)

## Technical Gap
现有方法在域偏移下校准退化（TS/UTS/多域 TS），且无法量化"偏移多严重时校准仍可靠"。
缺失: 有理论保证、保守程度可控的无标注最后层校准目标。

## Method Thesis
冻结 backbone 和 W，围绕源域 bias b_s 构建 KL-ball ambiguity set，最小化最坏情形 Brier score。Strong dual 给出无标注可计算目标。对任何可行解 (b, λ)，dual 值 D(b, λ) 自动成为条件校准证书——证书不依赖全局最优性。通过 Brier 分解，证书直接控制校准误差 (reliability)。

## Contribution Focus
- **核心贡献**: KL-DRO bias recalibration 形式化 + strong duality + 条件校准证书 + Brier→reliability 推论
- **明确非贡献**: 不声称凸性/全局最优；不做 ρ 自动选择；不改架构

## Proposed Method

### Complexity Budget
- 冻结: Backbone f + 权重 W_s
- 新参数: 仅 bias 偏移 Δb ∈ R^K
- 不使用: LoRA, ensemble, BN, T(x) 网络

### 设定
源域模型 logits: l_s(z) = W_s·z + b_s
目标域: 无标注 features {z_i}_{i=1}^n (cached)
参数: b ∈ R^K, p_b(z) = softmax(W_s·z + b)
参考分布: P_s(Z,Y) = P_t(Z) · q_s(Y|Z)

### Theorem 1 (Strong Duality)
Primal: min_b sup_{P: KL(P||P_s)≤ρ} E_P[L_BS(p_b(Z), Y)]

由 Donsker-Varadhan 变分表示，等价于:
Dual: min_b min_{λ>0} D(b, λ) := λρ + (1/n)Σ_i λ·log(Σ_y q_s(y|z_i)·exp(L_BS(p_b(z_i), y)/λ))

条件: L_BS ∈ [0, 2] 有界，KL-ball 非空。

### Theorem 2 (条件校准证书)
对任何 (b, λ>0)（不必是最优解），若真实目标分布 P_true 满足 KL(P_true || P_s) ≤ ρ，则:
  E_{P_true}[L_BS(p_b(Z), Y)] ≤ D(b, λ)

右边 D(b, λ) 完全可从无标注目标数据计算——不需要目标标注。

**解读**: 证书是条件性的（假设 KL ≤ ρ），但对任何可行 (b, λ) 都有效。优化只是让证书更紧——不影响有效性。

### Theorem 3 (Brier → Calibration Error)
由 Murphy 分解 BS = REL + (UNC - RES):
  REL(p_b) ≤ E[L_BS(p_b, Y)] ≤ D(b, λ)

因此 DRO 证书直接控制 reliability（L2 校准误差）。

### Proposition (优化实践)
D(b, λ) 关于 (b, λ) 是光滑的（Lipschitz 连续梯度），在 R^K × R_+ 上定义。

K 通常很小（10-1000），因此:
1. 多起点梯度下降（M=10 随机初始点）可高效探索
2. 每个起点的收敛快速（~100-1000 iterations, O(nK) per iteration）
3. 选择 D(b, λ) 最小的解作为最终输出

无需全局最优保证——证书对每个候选解独立有效。

### 算法
```
输入: b_s, {z_i}, ρ
For m = 1, ..., M:  # M=10 random restarts
    b^(m) ~ N(b_s, 0.1·I), λ^(m) = 1.0
    For t = 1, ..., T:
        b^(m) ← b^(m) - η_b · ∇_b D(b^(m), λ^(m))
        λ^(m) ← max(ε, λ^(m) - η_λ · ∂D/∂λ)
选择 (b*, λ*) = argmin_m D(b^(m), λ^(m))
返回 b*, C(ρ) = D(b*, λ*)
```

### ρ 的角色
ρ 是鲁棒性旋钮:
- ρ → 0: 退化为源域 TS
- ρ → ∞: 退化为 minimax（过保守）
- 实践: 画 ρ vs C(ρ) 曲线，选 elbow point

### Failure Modes
- ρ 过大 → 过保守 → 监控 C(ρ) 饱和
- source classifier 差 → 无法修复 → 前置 accuracy > random
- KL 假设不成立 → 证书无意义 → 讨论何时 KL 合理

### Novelty Argument
- 第一个将 DRO 应用于 post-hoc bias-only 校准并提供条件证书的框架
- 证书对任何可行解有效（不需凸性/全局最优——关键创新是将证书与优化解耦）
- 与 UTS (ad-hoc, 无证书)、Yu 2022 (需多域数据)、Zhang 2021 (训练时 DRO) 有明确差异

## Evaluation Sketch
- CIFAR-10/100-C (corruption) + OfficeHome (real shift)
- 指标: Brier, REL, ECE, NLL, C(ρ), tightness ratio
- 核心图: (1) ρ vs Brier/REL (2) 证书 tightness (3) 对比 TS/UTS/bias-correction
- Scale: SMALL, LOW compute
