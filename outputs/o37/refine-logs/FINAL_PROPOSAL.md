# Research Proposal: Scalarization-Induced Rank Flips — Quantifying How 1D Leaderboards Mis-Rank Multidimensional Foundation Models

## Problem Anchor
- **核心问题**: LLM leaderboard 排名不稳定——同一模型在不同 benchmark 加权下排名差异巨大——原因不明。
- **必须解决的瓶颈**: 缺乏定量框架区分排名不稳定的结构性来源（一维投影）与统计噪声。
- **非目标**: 不做新 benchmark / 不做新排名系统 / 不做 MIRT 算法创新。
- **约束**: 零计算成本（公开 response matrix），3-5 person-weeks，目标 ICML。
- **成功条件**: 在 ≥3 个公开 benchmark 上，SIRFR 显著超过噪声基线，且结论稳定。

## Skeleton
- **State A**: 审稿人接受一维排名，认为不稳定来自实现差异或统计噪声
- **State B**: 审稿人认识到一维标量化本身导致结构性排名翻转，且这种翻转远超噪声，可通过 SIRFR 量化和预测
- **Path**: Step 1 (MIRT 优于 1D: gating) → Step 2 (定义 SIRFR) → Step 3 (SIRFR >> 噪声基线) → Step 4 (anchor experiment) → Step 5 (sensitivity)

## Method Thesis
我们引入 Scalarization-Induced Rank Flip Rate (SIRFR)，在 benchmark 权重单纯形上定义，证明 LLM leaderboard 上 20-40% 的模型对排名翻转可由 benchmark 加权的微小合理变化引起，且该翻转率显著超过纯估计噪声基线。

## 唯一贡献: SIRFR 估计量 + "投影翻转远超噪声"的实证发现

## Core Estimand: SIRFR

### 设置
M 个模型在 K 个 benchmark 组上的表现。通过 MIRT (M2PL) 拟合得到 d*-维能力向量 {θ_m}，以及每个 benchmark 组 k 的平均区分度方向 ā_k ∈ R^{d*}。

### Benchmark-group score
s_m(α) = Σ_k α_k · (ā_k^T θ_m)，其中 α ∈ Δ^{K-1} 是 benchmark 权重向量。

### SIRFR 定义
SIRFR(m, m') = P_{α ~ Dir(κ · α_ref)} [sign(s_m(α) - s_{m'}(α)) ≠ sign(s_m(α_ref) - s_{m'}(α_ref))]

- α_ref: 实际 leaderboard 权重（通常均等）
- κ: 控制扰动幅度（κ=100 对应 ~±10%）
- 预注册 κ ∈ {50, 100, 200} 对应 ~±15%, ±10%, ±5% 扰动

### 全局与 Top-k
- SIRFR_global = (2/M(M-1)) Σ_{m<m'} SIRFR(m, m')
- SIRFR_k = E_α[|Top-k(α) △ Top-k(α_ref)|] / k

### 噪声基线
SIRFR_noise(m, m') = P_{bootstrap}[sign(ŝ_m - ŝ_{m'}) ≠ sign(s_m - s_{m'})]
固定权重 α_ref，bootstrap 重采样 response matrix 100 次。

### 核心声明
SIRFR_global >> SIRFR_noise_global，附 bootstrap 95% CI on the gap。

## 2D Lemma

**Lemma**: 设两模型能力差异 Δθ = θ_1 - θ_2 ∈ R^2，记 δ = ||Δθ||（margin），φ = ∠(Δθ, 参考加权方向)。在 Dirichlet 扰动下：

SIRFR(1,2) ≈ Φ(-δ cos φ / (δ sin φ · σ_α))

**含义**: (1) margin δ 越小翻转越多；(2) 夹角 φ 越大翻转越多（"尖刺型"）；(3) φ ≈ π/2 时 SIRFR → 0.5。

## Pipeline
1. **数据**: 收集 ≥3 公开 response matrix（Open LLM Leaderboard 6 benchmarks, HELM, lm-eval-harness），预注册纳入标准（≥30 模型，≥500 items，benchmark 组 ≥3）
2. **Gating**: 拟合 M2PL for d ∈ {1,2}，BIC 确认 d=2 优于 d=1。若不优于，报告负面结果。
3. **SIRFR 计算**: Monte Carlo 采样 α ~ Dir(κ · α_ref)，10,000 次，计算所有模型对翻转率
4. **噪声基线**: bootstrap response matrix 100 次，固定 α_ref，计算翻转率
5. **比较**: SIRFR vs noise baseline 的差异及 bootstrap 95% CI
6. **Anchor experiment**: leave-one-benchmark-out 和 benchmark-doubling（非用于设定 κ 的扰动模式），预测 vs 观测翻转率
7. **Sensitivity**: d=3, testlet check (单 dataset)

## Headline Figure
散点图: X = pairwise φ (能力差异与加权方向夹角), Y = SIRFR。叠加 2D Lemma 理论预测曲线。灰色带 = noise baseline。

## Failure Modes
- SIRFR ≈ SIRFR_noise → "投影效应不显著于噪声"（可发表负面结果）
- d*=1 everywhere → "LLM 能力实质一维"（强负面结果）
- Anchor experiment 预测-观测相关低 → MIRT 拟合或 score 定义问题
- 数据重叠不足 → 使用 fallback 数据集

## Novelty Argument
- vs MedIRT: 我们给出可量化翻转率+噪声对比而非描述性画像；联合 MIRT 而非独立 1D
- vs Benchmark Iceberg: 我们证明即使固定实现，纯加权变化也导致翻转
- vs tinyBenchmarks/metabench: 他们问"少量题够不够"，我们问"一维够不够"

## Resource Estimate
- Scale: SMALL (3-5 person-weeks)
- Compute: LOW (单 CPU，MIRT 拟合+Monte Carlo 几小时)
- Data: Available (公开 response matrix)

---

# Research Proposal 2: Sequential Top-k Identification under Logistic Item Responses — When Does Adaptive Evaluation Beat Static Design?

## Problem Anchor
- **核心问题**: 在多维 IRT 模型下，自适应选择测试 items 以识别 top-k 模型所需的样本复杂度没有理论保证。
- **瓶颈**: 现有 top-k 排名理论（BTL 配对比较）不适用于 IRT item response；现有 CAT 理论关注能力估计而非排名恢复。
- **非目标**: 不构建实用 CAT 系统；不做大规模实证评估。
- **约束**: 理论+模拟论文，8-12 person-weeks，目标 ICML。
- **成功条件**: 给出清晰的 instance-dependent 上界 + 自适应 vs 最佳静态设计的严格分离实例。

## 唯一贡献
M2PL 下自适应 top-k 识别的 instance-dependent 上界，加上一个严格分离定理证明自适应何时优于最佳静态设计。

## 技术设置
- M 个模型，未知 θ_m ∈ R^d
- Item bank: N 个 items，已知参数 (a_j, b_j)
- 响应模型: Y ~ Bernoulli(σ(a_j^T θ_m - b_j))
- 排名函数: r(θ) = E_{j~ν}[σ(a_j^T θ - b_j)]，ν 为参考 item 分布
- 目标: 以 P(error) ≤ δ 识别 S* = argmax_k r(θ_m)，最小化总查询次数 T
- 每次查询: 选择 (model m_t, item j_t)，观测 Y_t

## 主要结果 (非正式)

**定理 (上界)**: 存在自适应策略 π 使得
T(π) ≤ C · Σ_{(m,m')∈B} H(m,m') · log(M/δ)
其中 B = 临界模型对集合，H(m,m') 是基于排名相关方向上 Fisher 信息的 pairwise 复杂度。

**定理 (分离)**: 存在 M2PL 实例，其中最佳静态设计需要 Ω(d · T(π)) 次查询达到相同保证。关键: item bank 有 d 个正交区分方向但排名 margin 仅在 1 维子空间中——静态设计必须在所有 d 个方向均匀分配，自适应策略可集中于 1 个相关方向。

## 证明思路
- **上界**: 置信集消除。维护每个 θ_m 的置信区域，选择最大化排名相关方向上置信宽度缩减的 (model, item) 对。
- **分离**: 构造实例使相关方向的身份是 instance-dependent 的，仅通过观测揭示——静态必须对冲，自适应可先定位后集中。

## 评估 (合成)
1. Phase diagrams: M=20, d ∈ {2,4,8}, 变化 bank 各向异性和 margin gaps
2. 对比: 自适应 vs 最佳静态设计 vs 随机分配
3. 验证: 经验 T 匹配理论 H(m,m') scaling

## Resource Estimate
- Scale: MEDIUM (8-12 person-weeks)
- Compute: LOW (模拟)
- Data: 合成 + 一个 semi-synthetic (附录)
