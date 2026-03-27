# Research Proposal: EditShadow — Conformal Prediction of Ripple Cones Before Editing

## Problem Anchor
- **底线问题**: 当前知识编辑无法在编辑前预测涟漪效应影响范围
- **必须解决的瓶颈**: 无"编辑前安全检查"——GIE/SIR 只能事后量化
- **非目标**: 不设计新编辑方法，不提出新基准，不改善编辑准确性
- **约束**: 单 GPU 可运行；不修改编辑器；兼容 ROME/MEMIT/AlphaEdit；4-6 周
- **成功条件**: 编辑前以可校准置信度预测波及事实（高召回），成本远低于实际编辑

## Skeleton
- **State A**: 涟漪效应只能事后评估，编辑是"盲飞"
- **State B**: 涟漪可以事前预测，将"编辑-检查"转变为"预测-决策-编辑"
- **Path**: (1) 编辑器更新低秩可近似 → (2) 梯度投影量化 spillover → (3) conformal calibration 提供统计保证 → (4) 多编辑器多规模实验验证

## Technical Gap

**当前方法失败点**: 所有现有涟漪效应研究（RippleEdits, MQuAKE, RippleBench）都是事后评估范式——先编辑模型，再测试关联知识是否被破坏。GIE/SIR (2024) 虽量化了隐藏空间的涟漪，但仍然需要真正执行编辑后才能评估。

**朴素修复为何不足**:
- "编辑后逐一测试所有候选查询"——成本与编辑次数线性增长，不可扩展
- "建立关联知识图谱预筛"——依赖外部 KG 覆盖度，无法捕获隐式关联
- "限制编辑幅度"——过于保守，牺牲编辑效果

**最小充分干预**: 利用编辑器本身的低秩结构，在不执行编辑的前提下估计更新方向对候选查询的影响，并用 conformal prediction 将影响分数校准为有统计保证的预测集。

**核心技术 claim**: 主流 locate-and-edit 编辑器（ROME/MEMIT）产生的参数更新是低秩的（rank-1 或 rank-k），因此可以高效构造虚拟更新并通过一阶近似估计其对任意查询的影响——而 conformal prediction 可以在不做分布假设的情况下校准这些影响估计。

## Method Thesis
- **一句话论点**: 通过将编辑器近似为低秩虚拟更新并用 conformal prediction 校准 spillover score，可以在编辑前以高召回率预测涟漪影响集合。
- **为何是最小充分干预**: 不修改编辑器、不引入外部知识图谱、不训练新模型——只利用编辑器本身的数学结构 + 无分布假设的统计校准。
- **为何在基础模型时代具有时效性**: 随着 LLM 部署规模扩大，知识编辑的安全性要求急剧上升，"编辑前预检"是部署的刚需。

## Contribution Focus
- **主要贡献**: EditShadow 预测框架——编辑前涟漪锥预测方法，包含 spillover score 计算和 conformal calibration 两个步骤
- **辅助贡献**: 涟漪效应可预测性的实证分析——何种编辑更容易产生不可预测的涟漪（与 rank/curvature 的关系）
- **显式非贡献**: 不提出新的编辑方法、不提出新的评估基准

## Proposed Method

### Complexity Budget
- **冻结/复用**: LLM 本身（不修改）、编辑器（ROME/MEMIT/AlphaEdit 原封不动使用）、RippleEdits 基准数据
- **新组件**: (1) Virtual Update Constructor (无训练，纯计算) (2) Conformal Calibrator (无训练，统计过程)
- **刻意排除的诱人补充**: 不训练"涟漪预测网络"、不建立知识图谱、不做编辑器改进

### System Overview

```
输入: 编辑请求 (s, r, o*) + 候选查询池 Q

Step 1: Virtual Update Construction
  - 运行编辑器的前向计算直到产生更新 Δθ̂ = u·v^T（ROME）或 Δθ̂ = Σ u_i·v_i^T（MEMIT）
  - 关键：不将 Δθ̂ 写入模型参数

Step 2: Spillover Score Computation
  - 对每个候选查询 q_j ∈ Q：
    s_j = |g(q_j)^T · vec(Δθ̂)|
  - 其中 g(q_j) 是 q_j 对编辑层参数的梯度
  - 优化: 利用 Δθ̂ 的低秩结构，s_j = |g(q_j)^T · (v ⊗ u)| = |(g_reshaped · u) · v|
    → O(d_model) 而非 O(d_model²)

Step 3: Conformal Calibration
  - 校准集: 从历史编辑中收集 (编辑, 查询, 实际受影响与否) 的三元组
  - 非一致性分数: R_j = 1 - s_j（未受影响的查询应有高 R）
  - 给定目标覆盖率 1-α（如 95%），计算 conformal quantile q̂_α
  - 预测集: Ĉ(编辑) = {q_j : s_j ≥ 1 - q̂_α}

Step 4: Output
  - 涟漪锥 Ĉ(编辑): 高置信度被波及的查询集合
  - 可选：按 s_j 排序，提供风险排名
```

### Core Mechanism
- **输入**: 编辑请求 (subject, relation, new_object) + 候选查询池
- **输出**: 涟漪锥（带统计覆盖保证的被波及查询集合）
- **架构**: 无神经网络——纯线性代数 + 统计校准
- **关键新颖性**: 将编辑器的低秩更新结构重新解释为影响函数的基础，再用 conformal prediction 提供 distribution-free 的覆盖保证。两者的结合不是简单拼接——低秩结构使影响估计高效（O(d_model) vs O(d_model²)），conformal calibration 使估计可信赖（无需假设分布形态）。

### Modern Primitive Usage
- **不使用 LLM/VLM 作为组件**: 方法本身不依赖任何生成模型
- **与 LLM 的关系**: 方法是 LLM 编辑流程的"安全层"，在编辑器和 LLM 之间插入
- **为何不用学习方法**: 统计校准比学习方法更可靠（无过拟合风险）、更通用（不依赖训练数据分布）、更轻量

### Failure Modes and Diagnostics
- **失败模式 1**: 低秩近似不准——编辑器的实际影响超出一阶近似
  - 检测: 比较 s_j 与实际编辑后的影响，计算 rank correlation
  - 缓解: 对 top-k 高分查询执行真实编辑验证（混合策略）
- **失败模式 2**: 分布偏移——校准集的编辑类型与新编辑不同
  - 检测: 监控 conformal 预测集大小——若异常大/小则信号偏移
  - 缓解: 使用 adaptive conformal prediction（在线更新 quantile）
- **失败模式 3**: 候选查询池覆盖不足——真正被波及的查询不在池中
  - 检测: 随机扩展查询池，观察预测集变化
  - 缓解: 结合 IDEA-02 的 latent ripple graph 方法扩展查询池（未来工作）

### Novelty and Elegance Argument
- **最近工作**: GIE/SIR (2024) 提出图形影响评估，但需要真正执行编辑后才能量化；PRUNE (ICLR 2025) 分析编辑矩阵的 conditioning，但不做预测。
- **精确差异**: EditShadow 的核心创新在于"虚拟编辑 + 统计校准"的组合：(1) 利用编辑器的低秩数学结构实现零成本虚拟更新，(2) 利用 conformal prediction 的 distribution-free 特性提供无分布假设的覆盖保证。
- **为何不是 A+B 拼接**: 低秩结构不仅使计算可行，还定义了 spillover score 的几何含义——它度量的是查询梯度在编辑更新方向上的投影。Conformal calibration 不是包装——它解决了"点估计 spillover score 不可靠"的根本问题。

## Evaluation Sketch
- **验证方式**: 在 RippleEdits 基准上，对每个编辑请求构造涟漪锥，与实际编辑结果比较。主要测量覆盖率（recall）和预测集大小（precision）。跨 ROME/MEMIT/AlphaEdit 三种编辑器和 LLaMA-3/GPT-J 两种模型验证。
- **核心指标**: 目标覆盖率下的实际覆盖率（如 95% 目标下实际多少）和平均预测集大小
- **成功样子**: 实际覆盖率 ≥ 目标覆盖率（如 95% 目标达到 95%+），且预测集大小远小于候选查询池（如 < 10%）
- **失败样子**: 覆盖率显著低于目标（校准失败），或预测集过大（> 50%，无实用价值）

## Resource Estimate
- **规模**: MEDIUM（2-4 person-weeks 核心实验）
- **算力**: LOW-MEDIUM（单 GPU，主要成本是梯度计算）
- **数据**: Available（RippleEdits 5K edits, CounterFact, MQuAKE）
