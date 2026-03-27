# Research Proposal: BoundTTA — Boundary-Stable Test-Time Adaptation for Conformal Coverage

## Problem Anchor
- **Bottom-line problem**: Conformal prediction 在分布漂移下覆盖保证失效，现有 TTA 方法不提供任何覆盖保证。CP 与 TTA 两个领域几乎分离。
- **Must-solve bottleneck**: 无标签 TTA 下能否利用 CP 框架提供某种形式的覆盖控制？
- **Non-goals**: 不追求无条件覆盖保证（一般不可能）；不追求 SOTA 准确率
- **Constraints**: ICML 方法+理论；source-anchored setting（保留源域校准集）
- **Success condition**: (1) 理论覆盖界与 BSC 损失对齐；(2) 覆盖率-集合大小 Pareto 优于 CUI/EACP

## Method Thesis
通过最小化 conformal score boundary 附近的 augmentation 不稳定性来适配模型，使适配后的 conformal 预测集在漂移下恢复覆盖率同时保持效率。Source-anchored setting: 保留源域校准集以维持阈值有效性。

## Core Mechanism: BSC + Source Preservation

**Total loss**: L(θ) = L_ent(θ) + λ · L_BSC(θ) + μ · L_preserve(θ)

- **L_BSC (Boundary Score Consistency)**: 对 target 样本 x 和增强视图 T(x)，对每个 top-K 类 y：
  w_y(x) = exp(-|s_θ(x,y) - q̂_α|² / 2σ²) [boundary proximity weight]
  BSC(x) = Σ_{y∈top-K(x)} w_y(x) · (s_θ(x,y) - s_θ(T(x),y))²

- **L_preserve (Source Calibration Preservation)**: 在源域校准集上保持分数不变
  L_preserve(θ) = (1/|D_cal|) Σ_{(x,y)∈D_cal} (s_θ(x,y) - s_{θ_0}(x,y))²

- **L_ent**: 标准熵最小化（Tent 式）

**Adaptation**: BN/LN affine 参数。q̂_α 固定。Source-anchored: 需要访问 D_cal。

## Theorem Stack

### Lemma 1 (Coverage Decomposition)
|Coverage_t(θ) - (1-α)| ≤ Δ_source(θ) + Δ_shift(θ)
- Δ_source(θ) = |F_{s,θ}(q̂_α) - F_{s,θ_0}(q̂_α)| ← 由 L_preserve 控制
- Δ_shift(θ) = |F_{t,θ}(q̂_α) - F_{s,θ}(q̂_α)| ← 由 BSC 控制

### Lemma 2 (BSC → Crossing Rate)
设 bounded score density: M = sup p_{t,θ}(s | |s-q̂_α|<δ)。
使用 margin decomposition:
P(cross) ≤ P(|S-q̂_α|≤δ) + P(|S-S'|≥δ) ≤ Mδ + c_δ^{-1} E[BSC_true] / δ²
其中 c_δ = exp(-δ²/(2σ²)) 为 δ-tube 内的最小 boundary weight。
优化 δ 得到 clean rate: O((M² · E[BSC_true])^{1/3})
若使用 top-K 近似，加残差项 ρ_K = P(Y* ∉ top-K(X))。

### Main Theorem
在 (A1) T label-preserving, (A2) bounded density M, (A3) L_preserve(θ) ≤ ε_s 下：
|Coverage_t(θ) - (1-α)| ≤ O(ε_s^{1/2}) + Δ_shift^{inherent} + O((M² · BSC)^{1/3}) + ρ_K

每个损失项对应一个界项：L_preserve → 第一项，L_BSC → 第三项，Δ_shift^{inherent} 不可由 θ 适配消除。

## Novelty Argument
- vs CUI: CUI 用 CP 作 TTA 指标；BoundTTA 优化 conformal boundary stability
- vs EACP: EACP 修改 score function；BoundTTA 添加 boundary-specific stability loss
- vs ACI: ACI 用标签更新 α；BoundTTA 用 BSC 替代标签的角色（fixed α, adapt θ）
- vs generic consistency TTA: boundary proximity weight w_y(x) 使 BSC 成为 CP-native 损失
- 核心创新: 首个 CP-boundary-specific TTA 损失 + loss-theorem 对齐的覆盖界

## Evaluation
- **Primary**: CIFAR-10/100-C, ImageNet-C; 测量 coverage@1-α, avg set size, accuracy
- **Label shift**: controlled reweighting
- **Baselines**: source CP, Tent+CP, EATA+CP, DEC+CP, CUI, EACP
- **Key diagnostics**: matched-set-size coverage; matched-coverage set-size; matched-entropy
- **Ablation**: BSC vs logit/score consistency; σ, λ, μ; L_preserve ablation; top-K vs all classes
- **Synthetic**: controlled score-CDF shift 验证覆盖分解

## Resource: MEDIUM (5-7 weeks), LOW compute, Available data
