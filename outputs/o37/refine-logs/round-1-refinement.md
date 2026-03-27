# Round 1 Refinement

## Problem Anchor
[不变] LLM leaderboard 排名不稳定，缺乏定量框架区分投影误差与噪声。

## Anchor Check
- 原始瓶颈: 一维排名压缩多维能力导致的系统性排名翻转
- 修订后方法是否仍然解决它: 是——聚焦于 pairwise rank-flip probability 使问题更精确
- 被拒绝的审稿意见: 无——所有建议均强化了 anchor

## Simplicity Check
- 修订后主导贡献: 一个精确定义的估计量——Scalarization-Induced Rank Flip Rate (SIRFR)
- 移除/合并的组件: 三源方差分解被降级为 robustness analysis；局部依赖从贡献降为 sensitivity check
- 为什么仍是最小充分路径: 只需 MIRT 拟合 + 一个估计量 + 一个锚定实验

## Top-2 Issues Diagnosed

### Issue 1: 中心估计量未定义
- Reader experience: 读到 PED 分解时，不知道 r(w*) 是什么，uniform w 与实际 1D IRT 的关系不清，Var 分解没有统计基础
- Hostile reviewer critique: "Var_total ≈ Var_proj + Var_noise + Var_dep 不是一个可识别的统计分解——这三个来源不正交，也没有给出识别条件"
- Structural impact: Skeleton Step 2 和 Step 3 均无法成立

### Issue 2: 贡献散焦
- Reader experience: 论文像三篇独立工作的拼凑——MIRT 审计、分解框架、局部依赖研究
- Hostile reviewer critique: "这篇论文到底在说什么？是 MIRT 比 1D IRT 更好（trivial），还是有一个新的统计方法？"
- Structural impact: Skeleton Step 1-5 存在，但缺乏统一的叙事线

## Skeleton Gap Check
| Skeleton Step | 对应章节 | 评估 | 需要改进？ |
|---------------|----------|------|-----------|
| Step 1 (多维必要性) | MIRT 拟合 + BIC | 充分 | 否 |
| Step 2 (投影误差定义) | PED 定义 | 不足——估计量模糊 | 是：用 SIRFR 替代 |
| Step 3 (来源分解) | 三源分解 | 不足——不可识别 | 是：降级为 robustness |
| Step 4 (排除替代) | testlet 分析 | 过度——变成了独立贡献 | 是：收缩为 sensitivity |
| Step 5 (实际后果) | top-k Jaccard | 不足——未连接实际 leaderboard | 是：加 anchor experiment |

## Changes Made

### 1. 用 SIRFR 替代模糊的 PED 分解
- Reviewer said: 中心估计量不可实现，uniform w ≠ 实际 1D IRT
- Action: 定义 Scalarization-Induced Rank Flip Rate (SIRFR) = 对所有模型对 (m,m')，在真实 benchmark 加权扰动下排名翻转的概率。用实际 benchmark 权重 + 扰动替代 uniform w。
- Impact: 估计量现在直接连接实际 leaderboard 行为

### 2. 聚焦单一贡献
- Reviewer said: 三个平行贡献让论文散焦
- Action: 主贡献仅为"一维标量化本身导致系统性排名翻转"。MIRT 拟合是手段不是贡献。局部依赖降为 Section 5.3 robustness check。
- Impact: 论文叙事线统一

## Revised Proposal

# Research Proposal: Scalarization-Induced Rank Flips — Quantifying How 1D Leaderboards Mis-Rank Multidimensional Foundation Models

## Problem Anchor
[同前，不变]

## Skeleton (修订)
- State A: 审稿人认为 leaderboard 排名不稳定来自噪声或实现差异
- State B: 审稿人认识到一个被忽视的结构性原因——一维标量化将多维能力投影到一个方向，不同加权方案导致系统性排名翻转，且这是可量化和可预测的
- Path: Step 1 (多维模型拟合优于一维) → Step 2 (定义 SIRFR) → Step 3 (在真实数据上量化 SIRFR) → Step 4 (anchor experiment: 预测 vs 观测的排名变化) → Step 5 (sensitivity: 排除局部依赖等替代解释)

## Method Thesis
一句话: 我们引入 Scalarization-Induced Rank Flip Rate (SIRFR)，证明在公开 LLM leaderboard 上，20-40% 的模型对排名翻转可仅由 benchmark 加权方向的微小变化引起——这不是噪声而是一维投影的结构性后果。

## Contribution Focus
- **唯一主导贡献**: SIRFR 估计量及其在 LLM leaderboard 上的实证发现
- **支撑**: MIRT 拟合是工具，不是贡献
- **非贡献**: 不做新排名系统；不做 MIRT 方法创新；不做 benchmark 设计

## Proposed Method

### Core Estimand: SIRFR

**定义**: 给定 M 个模型的 d*-维能力估计 {θ_m}，定义模型对 (m, m') 的 Scalarization-Induced Rank Flip Rate:

SIRFR(m, m') = P_w[w^T θ_m > w^T θ_{m'} | w^T_{ref} θ_m < w^T_{ref} θ_{m'}]

其中 w 从以实际 benchmark 权重 w_ref 为中心、标准差 σ 的 von Mises-Fisher 分布上采样。σ 对应于 benchmark 加权方案的合理扰动范围。

**全局 SIRFR**: SIRFR_global = (2/M(M-1)) Σ_{m<m'} SIRFR(m, m')

**Top-k SIRFR**: SIRFR_k = E_w[|Top-k(w) △ Top-k(w_ref)|] / k

### Pipeline

1. **数据准备**: 收集 ≥3 个公开 response matrix (Open LLM Leaderboard 6 benchmarks; HELM; lm-eval-harness)
2. **MIRT 拟合**: 对每个 dataset，拟合 M2PL for d ∈ {1,2,3}，BIC + parallel analysis 选 d*。限 d ≤ 3 保证可行性。
3. **参考权重**: w_ref = 各 benchmark 在 leaderboard 上的实际加权（通常为均等加权）
4. **SIRFR 计算**: Monte Carlo 采样 w ~ vMF(w_ref, κ)，κ 对应 ±10% 权重扰动，计算每对模型的翻转概率
5. **Anchor Experiment**: 在每个 dataset 上，取实际的 benchmark 子集重加权（如去掉某 benchmark 或双倍某 benchmark 的权重），对比 SIRFR 预测的翻转率与实际观测翻转率
6. **Sensitivity**: (a) Bootstrap 95% CI; (b) d* ± 1 维度下重复; (c) 一个 dataset 上做 testlet 检查排除局部依赖

### Formal Statement

**Proposition (Informal)**: 设模型能力向量 {θ_m} 跨越 R^d 中至少 2 个方向，则存在非零测度的加权方向集合使得排名翻转。特别地，当能力向量在潜在空间中的夹角接近 90° 时（即"尖刺型"模型），SIRFR 接近 0.5。

这不是深度定理，但提供了一个清晰的可证伪预测。

### Headline Figure
一张图：X 轴为模型对在潜在空间中的夹角（alignment），Y 轴为 SIRFR。预测：低 alignment（尖刺型）的模型对有高 SIRFR。

### Failure Modes
- SIRFR < 5% across all datasets → 负面结果："一维排名在当前模型多样性下足够稳定"
- d* = 1 everywhere → 强负面结果："LLM 能力实质上是一维的"
- Bootstrap CI 过宽 → 样本量不足，需更多模型
- Anchor experiment 预测与观测不符 → MIRT 拟合或 SIRFR 定义有问题

### Novelty Argument
- vs MedIRT: 我们给出可量化的翻转率而非描述性画像；联合 MIRT 而非独立 1D
- vs Benchmark Iceberg: 我们证明即使固定实现，纯加权变化也导致翻转
- vs tinyBenchmarks/metabench: 他们问"少量题够不够"，我们问"一维够不够"

## Evaluation Sketch
- 核心指标: SIRFR_global, SIRFR_k, anchor experiment 预测-观测相关性
- 成功: SIRFR_global ≥ 0.2 (即 ≥20% 模型对在合理加权扰动下翻转)，anchor experiment 相关 r ≥ 0.7
- 失败: SIRFR_global < 0.05 (可发表负面结果)

## Resource Estimate
- Scale: SMALL (3-5 person-weeks)
- Compute: LOW (单 CPU)
- Data: Available
