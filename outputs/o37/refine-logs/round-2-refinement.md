# Round 2 Refinement

## Problem Anchor
[不变]

## Top-2 Issues

### Issue 1: 权重扰动语义不清
- vMF 在潜在球面上 vs 实际 benchmark 权重在单纯形上，数学对象不一致
- Fix: 在 benchmark 权重单纯形上用 Dirichlet 扰动，通过 benchmark-group 期望分数计算翻转率

### Issue 2: 缺乏显式噪声基线
- "结构性而非噪声"的声明没有对比基线
- Fix: 加入 fixed-weight bootstrap baseline——固定权重不变，仅通过 bootstrap 重采样估计翻转率作为噪声基线

## Revised Proposal

# Scalarization-Induced Rank Flips: Quantifying How 1D Leaderboards Mis-Rank Multidimensional Foundation Models

## Problem Anchor
[同前]

## Skeleton
Step 1 (MIRT 拟合优于 1D: gating condition) → Step 2 (在 benchmark 权重单纯形上定义 SIRFR) → Step 3 (量化 SIRFR + 对比 noise baseline) → Step 4 (anchor experiment) → Step 5 (sensitivity)

## Method Thesis
我们引入 SIRFR (Scalarization-Induced Rank Flip Rate)，在 benchmark 权重单纯形上定义，证明 LLM leaderboard 上 20-40% 的模型对排名翻转可由 benchmark 加权的微小合理变化引起，且该翻转率显著超过纯估计噪声基线。

## Sole Contribution: SIRFR 估计量 + "投影翻转远超噪声"的实证发现

## Core Estimand: SIRFR (修订版)

**设置**: M 个模型在 K 个 benchmark 组上的期望表现。通过 MIRT 拟合得到 d*-维能力向量 {θ_m}，以及每个 benchmark 组 k 的平均区分度方向 ā_k ∈ R^{d*}。

**Benchmark-group score**: s_m(α) = Σ_k α_k · (ā_k^T θ_m)，其中 α ∈ Δ^{K-1} 是 benchmark 权重向量。

**SIRFR**:
SIRFR(m, m') = P_{α ~ Dir(κ · α_ref)} [sign(s_m(α) - s_{m'}(α)) ≠ sign(s_m(α_ref) - s_{m'}(α_ref))]

其中 α_ref 是实际 leaderboard 权重（通常为均等），κ 控制扰动幅度（κ=100 对应 ~±10% 扰动）。

**全局**: SIRFR_global = (2/M(M-1)) Σ_{m<m'} SIRFR(m, m')
**Top-k**: SIRFR_k = E_α[|Top-k(α) △ Top-k(α_ref)|] / k

**Noise Baseline**: SIRFR_noise(m, m') = P_{bootstrap}[sign(ŝ_m - ŝ_{m'}) ≠ sign(s_m - s_{m'})]，通过固定权重 α_ref，bootstrap 重采样 response matrix 估计。

**核心声明**: SIRFR_global >> SIRFR_noise_global（投影翻转远超噪声翻转）

## 2D Lemma

**Lemma** (d=2 特例): 设两模型能力为 θ_1, θ_2 ∈ R^2，benchmark 权重扰动 α ~ Dir(κ·α_ref)。记 Δθ = θ_1 - θ_2，δ = ||Δθ|| (margin)，φ = ∠(Δθ, ā·α_ref) (能力差异向量与参考加权方向的夹角)。则：

SIRFR(1,2) ≈ Φ(-δ cos φ / (δ sin φ · σ_α))

其中 σ_α 是扰动标准差，Φ 是标准正态 CDF。

**含义**: SIRFR 由三个因素决定：(1) margin δ 越小翻转越多，(2) 夹角 φ 越大翻转越多（"尖刺型"模型），(3) 扰动幅度 σ_α 越大翻转越多。φ ≈ π/2 时（能力差异正交于加权方向），SIRFR → 0.5。

## Pipeline
1. 收集 ≥3 公开 response matrix
2. MIRT M2PL 拟合，d=2 为默认，d=3 为 sensitivity。BIC 作为 gating condition 验证多维优于一维。
3. 计算 benchmark-group 平均区分度方向 {ā_k}
4. Monte Carlo: α ~ Dir(κ · α_ref), 计算 SIRFR
5. Noise baseline: bootstrap response matrix 100 次，固定权重，计算翻转率
6. 比较: SIRFR vs noise baseline 的比值和显著性检验
7. Anchor experiment: 实际 benchmark 去除/双倍加权，预测 vs 观测翻转率
8. Sensitivity: d=3, testlet check (单 dataset)

## Headline Figure
散点图: X = pairwise φ (能力差异与加权方向的夹角), Y = SIRFR。叠加 2D Lemma 的理论预测曲线。颜色标注 noise baseline。

## Failure Modes
- SIRFR ≈ SIRFR_noise: "投影效应不显著"——可发表的负面结果
- d*=1: "LLM 能力一维"——强负面结果
- Anchor experiment 预测-观测相关低: MIRT 拟合质量或 benchmark-group score 定义有问题

## Resources: SMALL, LOW compute, public data
