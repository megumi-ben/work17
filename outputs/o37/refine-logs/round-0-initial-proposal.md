# Research Proposal: Leaderboard Projection Error — Why 1D IRT Mis-Ranks Spiky Foundation Models

## Problem Anchor
- **核心问题**: LLM leaderboard 排名不稳定——同一模型在不同 benchmark 或不同 benchmark 加权下排名差异巨大——但原因不明。现有一维 IRT 将所有能力压缩为单一标量，可能丢失关键的多维结构信息。
- **必须解决的瓶颈**: 缺乏一个定量框架来区分排名不稳定性的不同来源（维度投影 vs 估计噪声 vs 局部依赖），以及量化一维投影造成的信息损失。
- **非目标**: (1) 不是要"做一个新 benchmark"；(2) 不是要建立最佳排名系统；(3) 不是要在 MIRT 拟合技术上创新。
- **约束**: 零计算成本（使用公开 response matrix），3-5 person-weeks，目标 ICML。
- **成功条件**: 在至少 3 个公开 benchmark 的 response matrix 上，定量证明投影误差解释了 ≥30% 的排名不稳定性，且该结论在不同维度数选择和 bootstrap 重采样下稳定。

## Skeleton
- State A: 审稿人接受一维评分/排名，认为不稳定来自实现差异或噪声
- State B: 审稿人认识到不稳定的主要来源是多维→一维投影的结构性信息损失
- Skeleton Path: Step 1 (多维必要性) → Step 2 (投影误差定义与量化) → Step 3 (来源分解) → Step 4 (排除替代解释) → Step 5 (实际后果)

## Technical Gap
当前方法的断裂点：所有 IRT-based LLM 评测工作（PSN-IRT、ATLAS、REEval、tinyBenchmarks）都使用一维 IRT。MedIRT 虽然发现"尖刺型"能力画像（总排名 #23 的模型在某领域排名 #1），但用逐主题独立 IRT 分析，未做联合多维建模。这意味着：
1. 跨域能力之间的相关结构被忽略
2. 排名不稳定性的不同来源无法区分
3. "平均分排名"造成的系统性误差无法量化

朴素修复不够：简单地在每个 domain 上独立报告分数（如 MedIRT）仍然忽略跨域协方差，且无法回答"这个排名翻转是统计噪声还是结构性的"。

## Method Thesis
- **一句话论文主旨**: 我们证明 LLM leaderboard 排名不稳定性的相当部分不是噪声而是信息损失——来自将多维能力向量投影到一维标量——并通过联合 MIRT 提供了一个可量化的分解框架。
- **为什么这是最小充分干预**: 不需要新模型、新算法、新训练方法——只需要在已有数据上用已有工具（MIRT）做一个之前没人做过的分析。
- **为什么时机恰当**: 公开 response matrix 数据量在 2024-2026 激增（Open LLM Leaderboard, HELM, lm-evaluation-harness 都提供逐题结果），MIRT 工具成熟（R `mirt` 包），但无人将两者连接。

## Contribution Focus
- **主导贡献**: 投影误差分解框架（Projection Error Decomposition, PED）——一个将排名不稳定性定量分解为投影误差、估计噪声和局部依赖三个来源的统计方法。
- **支撑贡献**: 在公开 LLM response matrix 上的首个大规模 MIRT 实证分析。
- **显式非贡献**: 不提出新排名系统；不改进 MIRT 拟合算法；不做 benchmark 设计建议。

## Proposed Method

### Complexity Budget
- **冻结/复用**: MIRT 拟合使用 R `mirt` 包或 Python `py-irt`；response matrix 使用公开 leaderboard 数据
- **新的**: PED 分解框架（统计方法，非可训练组件）
- **有意排除的**: 不做自适应测试（那是 IDEA-01 的工作）；不做 benchmark 设计建议

### System Overview
```
公开 response matrix (model × item, 二值)
  → Step 1: 拟合一维 2PL-IRT 和多维 MIRT (d=2,3,4,5)
  → Step 2: 模型选择确定最优维度数 d*
  → Step 3: 提取 d*-维能力向量 θ_m ∈ R^{d*}
  → Step 4: 定义投影操作 r(w) = rank(w^T θ_m) for m=1..M
  → Step 5: PED 分解：Var(rank) = Var_projection + Var_noise + Var_dependency
  → Step 6: 量化 top-k 集合在不同投影下的 Jaccard 距离
```

### Core Mechanism: Projection Error Decomposition (PED)

**输入**: M 个模型在 N 道题目上的二值响应矩阵 X ∈ {0,1}^{M×N}

**Step 1 — MIRT 拟合**:
- 拟合补偿性 MIRT M2PL: P(X_{mi}=1) = σ(a_i^T θ_m - d_i)
  - θ_m ∈ R^d: 模型 m 的 d 维能力向量
  - a_i ∈ R^d: 题目 i 的 d 维区分度向量
  - d_i ∈ R: 题目 i 的难度
- 使用 EM/MHRM 算法拟合，标准旋转（varimax 或 oblimin）

**Step 2 — 维度选择**:
- 对 d ∈ {1,2,3,4,5} 拟合模型
- 使用 BIC/AIC + 平行分析 (parallel analysis) 确定 d*
- 报告各维度解释的方差比例

**Step 3 — 投影误差定义**:
- 一维排名: r_1D = rank(θ_m^{1D})，其中 θ_m^{1D} 是一维 IRT 的能力估计
- 多维投影排名: r(w) = rank(w^T θ_m)，其中 w ∈ S^{d-1} 是单位投影方向
- **投影误差 (PE)**: 在投影方向 w 的均匀分布上，r(w) 与"真实多维排名"（如 Pareto 排名或某参考方向）之间的平均 Kendall τ 距离
- **关键量**: PE(k) = E_w[|Top-k(w) △ Top-k(w*)|]，即不同投影方向下 top-k 集合的平均对称差

**Step 4 — 三源分解**:
- **投影方差 Var_proj**: 在不同投影方向 w 下排名的方差（反映多维结构被投影丢失的信息）
- **估计噪声 Var_noise**: 通过 bootstrap 重采样 response matrix 的行/列估计的排名方差
- **局部依赖 Var_dep**: 拟合 testlet MIRT 后，原始 MIRT 与 testlet MIRT 之间排名差异的方差

分解: Var_total ≈ Var_proj + Var_noise + Var_dep

**Step 5 — 稳定性验证**:
- 在 d* ± 1 维度下重复分解
- Bootstrap 95% CI for 各分量
- 跨多个 response matrix 数据集复现

**输出**: 投影误差占总不稳定性的百分比；top-k 集合的投影敏感度；各能力维度的可解释性分析

### Failure Modes and Diagnostics
- **维度不稳定**: 如果 BIC 对 d 不敏感 → 报告所有候选 d 的结果作为 sensitivity analysis
- **投影误差很小**: 如果 Var_proj < 10% → 这是"一维 IRT 足够"的负面结果，同样可发表
- **局部依赖主导**: 如果 Var_dep >> Var_proj → 说明维度结构主要是 artifact，与 IDEA-04 的发现一致
- **样本量不足**: 如果 M < 30 个模型 → 能力估计不稳定，需要寻找更大的 response matrix

### Novelty and Elegance Argument
与 MedIRT (P18) 的精确区别:
1. MedIRT 做逐主题独立 1D IRT，发现"尖刺画像"但无法量化跨域协方差 → 我们做联合 MIRT
2. MedIRT 只描述现象 → 我们给出投影误差的形式化定义和定量分解
3. MedIRT 在单一医学 benchmark → 我们跨多个公开 benchmark 复现

与 Benchmark Iceberg (P03) 的区别:
- P03 发现排名不稳定来自"隐藏实现选择" → 我们证明即使控制实现选择，纯多维→一维投影也会造成系统性排名变化

## Evaluation Sketch
- **验证方式**: 在 Open LLM Leaderboard、HELM 和 lm-evaluation-harness 的公开 response matrix 上拟合 MIRT，计算 PED 分解，跨数据集和维度数做稳定性分析
- **核心指标**: Var_proj / Var_total（投影误差占比）；top-k Jaccard 距离；跨维度数的稳定性
- **成功**: 投影误差解释 ≥30% 的不稳定性，且结论跨数据集稳定
- **失败**: 投影误差 < 10%，一维 IRT 足够（可发表的负面结果）

## Resource Estimate
- Scale: SMALL (3-5 person-weeks)
- Compute: LOW (单 CPU，MIRT 拟合几小时内完成)
- Data: Available (公开 response matrix from Open LLM Leaderboard, HELM, lm-evaluation-harness)
