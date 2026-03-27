# Research Proposal: Sentinel Subspaces — Clean Gradient Principal Subspace Tracking for Online Harmful Sample Suppression

## Problem Anchor
- **Bottom-line problem**: 在线有害样本检测需兼顾精度和效率
- **Must-solve bottleneck**: 高精度方法（OGA, influence function）离线；在线方法（loss-based）精度不足
- **Non-goals**: 不做离线修剪；不做投毒检测
- **Constraints**: overhead < 10%；需小型 trusted reference buffer (500 clean samples)
- **Success condition**: 混合 harm 下 AUROC > 0.85; overhead < 5%; CTA 优于 loss-based reweighting

## Headline Claim
Head-gradient 在 clean gradient principal subspace 上的残差是比 loss 更强的在线有害样本代理信号，计算开销 < 5%。

## Core Method

### 1. Clean Gradient Principal Subspace Tracking
- Trusted buffer B: 500 clean samples (固定)
- Per-sample head gradient: g_i = (softmax(W^T z_i + b) - y_i) ⊗ z_i ∈ R^d (analytical, 无额外反向传播)
- 每 T_update=100 步: 从 B 采样 64 samples 计算 head gradients
- 增量 rank-k SVD 更新 V ∈ R^{d × k}, k=16
- V 为 clean gradient cloud 的 top-k 主方向（非全局平均梯度的时序轨迹）
- 滑动窗口: 仅使用最近 W=500 次更新的数据构建 V，避免锁定早期几何

### 2. Class-Conditional Anti-Alignment
- 维护 g_ref^c = class-c clean samples' head gradients 的 EMA
- 对样本 i (predicted class c): anti_align_i = max(0, -cos(g_i, g_ref^c))
- 防止少数类有益样本被误抑制

### 3. Per-Sample Harm Score
- residual_i = ||(I - V V^T) g_i||^2 (subspace 外能量)
- harm_score_i = residual_i × anti_align_i
- EMA persistence: s_i ← 0.9 · s_i + 0.1 · harm_score_i

### 4. Soft Downweight
- w_i = sigmoid(-10 · (s_i - τ)), τ = running 90th percentile
- Normalized weighted loss: L = Σ w_i · loss_i / Σ w_i

## Complexity
- Head gradient: O(Cd) analytical → zero extra backward
- Subspace update: O(dk + 64d) per 100 steps → negligible
- Per-sample scoring: O(kd) → ~1-2% overhead
- **Total: < 5% overhead**

## Evaluation
- **Main setting**: CIFAR-10 + 20% label noise + 10% SVHN contamination
- **Hard setting**: CIFAR-10 + 10% near-OOD (CIFAR-100 animal superclass)
- **Baselines**: No suppression, Loss-reweight, L2R (same buffer), Co-teaching, OGA (periodic)
- **Component baselines**: Loss-only, anti-align-only, residual-only
- **Ablations**: k, T_update, buffer size, buffer contamination
- **Key figure**: Pareto plot (AUROC-H vs overhead)
- **Metrics**: CTA, AUROC-H, wall-clock overhead ratio

## Resource: MEDIUM (4-5 weeks), LOW compute
