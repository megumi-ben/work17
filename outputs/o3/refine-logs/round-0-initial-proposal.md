# Research Proposal: When Entropy Minimization Must Miscalibrate

## Problem Anchor
- **底层问题**: 熵最小化是 TTA 主流目标，但它鼓励过度自信，与校准目标根本矛盾。缺乏理论分析量化此矛盾。
- **必须解决的瓶颈**: 缺少 impossibility theorem 或 phase boundary 形式化结果。
- **非目标**: 不设计新 TTA loss；不做 benchmark 比较；不分析 accuracy 影响（Entropy Enigma 已做）。
- **约束**: 单 GPU 实验；目标 ICML；理论需合理假设。
- **成功条件**: 给出 theorem 量化阈值 τ，Bayes 分类器条件熵 > τ 时 entropy min TTA 必然恶化校准（proper scoring rule 衡量）。实验验证 phase boundary。

## Skeleton
- **State A**: 审稿人认为 entropy min + overconfidence 是工程问题（调参解决）。
- **State B**: 审稿人理解这是根本性理论限制——数据固有模糊区域，熵最小化与校准数学上不兼容。
- **Path**: 分解熵梯度 → 量化收缩项与校准关系 → 相变定理 → 实验验证 → 可操作推论

## Technical Gap

现有工作在两个层面修补而非理解根因：

1. **启发式损失修改** (CETA, KDD 2024): 考虑 top-2 logit 差距来平衡过度/欠自信，但没有理论说明为什么 vanilla entropy 不行，也不知道修改在什么条件下足够。
2. **不确定性解耦** (EATA-C, TPAMI 2025): 区分模型/数据不确定性来校准，但仍以熵为基础目标，未证明其根本限制。
3. **Entropy Enigma** (ICML 2024): 分析了 entropy min 何时失败，但从 embedding dynamics/accuracy 视角，完全未涉及 calibration。

**关键洞察**: 熵最小化对 logits 的梯度可以在 Fisher 信息矩阵的特征空间中分解——一部分推动决策边界优化（提升 accuracy），另一部分各向同性地收缩 softmax 分布（破坏 calibration）。后者在 Bayes 后验本身已 sharp 时是无害的（收缩已 sharp 的分布无影响），但在后验模糊时是有害的（强制收缩将 calibrated uncertainty 压成 overconfidence）。这构成一个相变。

## Method Thesis
- **一句话论点**: 我们证明存在一个可计算的数据固有模糊度阈值 τ*，当样本的 Bayes 条件熵超过 τ* 时，任何单调递减的熵目标在单步 TTA 更新中必然增加 Brier Score（proper scoring rule），与模型容量和优化器无关。
- **为何是最小充分干预**: 不设计新方法，只揭示根本限制 + 一个直接推论（safe-zone monitor）。
- **时代相关性**: TTA 正在被应用于越来越大的 foundation model，过度自信的风险被放大（更 sharp 的 pretrained logits）。

## Contribution Focus
- **主贡献**: Phase transition theorem for entropy-calibration incompatibility
- **辅贡献**: Label-free calibration safety monitor derived as corollary
- **明确非贡献**: 不提出新 TTA 方法；不做大规模 benchmark

## Proposed Method

### Complexity Budget
- **冻结/复用**: 任何 pretrained classifier（ResNet/ViT）+ 标准 TTA pipeline (TENT/EATA/SAR)
- **新可训练组件**: 无（纯理论 + 实验验证）
- **有意排除**: 不设计新 loss、新架构、新训练流程

### System Overview

```
理论分析路径:
  Softmax classifier → 熵损失梯度 → Fisher 分解
    → 分辨项 (accuracy-improving)
    → 收缩项 (confidence-inflating)
  → 在 Gaussian mixture model 下精确计算收缩项对 Brier Score 的影响
  → 推导 phase boundary τ* = f(class overlap, model capacity)

实验验证路径:
  Synthetic: K-class Gaussian mixture, overlap σ 可调
    → 扫描 σ, 记录单步 entropy min 后 Brier Score 变化
    → 标记经验 phase boundary, 与理论 τ* 对比
  Real: ImageNet-C (15 corruptions × 5 severities)
    → 预计算每个 corruption-severity 组合的"模糊度代理"
    → 验证: 高模糊度 → entropy min 恶化 Brier; 低模糊度 → 改善

实用推论:
  Calibration Safety Monitor:
    → 输入: 当前 batch 的 softmax 输出
    → 计算: 估计 batch 的模糊度指标 (KL(p, uniform) 的分位数)
    → 输出: {SAFE, CAUTION, STOP} 信号
    → 当 STOP 时冻结模型参数,跳过当前 batch 的适应
```

### Core Mechanism: 熵梯度分解定理

**设定**: 设 f_θ 为 K 类 softmax 分类器，p = softmax(f_θ(x))，H(p) = -Σ p_k log p_k。

**命题 1 (梯度分解)**: 对 BN 仿射参数 θ 的熵梯度可分解为:
∇_θ H(p) = G_disc(θ, x) + G_shrink(θ, x)
其中 G_disc 是沿 Fisher 信息矩阵"判别方向"的分量（推动概率向某类集中），G_shrink 是"各向同性收缩"分量（均匀压缩 softmax 温度）。

**命题 2 (收缩项的校准效应)**: 设 p* 为 Bayes 最优后验。定义 Brier Score BS(p) = Σ(p_k - y_k)². 则单步 gradient descent ∂BS/∂η|_{η→0} 中由 G_shrink 贡献的部分:
- 当 H(p*) < τ* 时 ≤ 0（收缩改善校准，因为 p* 已 sharp，收缩使 p 更接近 p*）
- 当 H(p*) > τ* 时 > 0（收缩恶化校准，因为 p* 本身模糊，收缩使 p 偏离 p*）

**定理 (Phase Boundary)**:
τ* = log K - D_KL(p* || u) + Φ(capacity, overlap)
其中 u 是均匀分布，Φ 是依赖于模型容量和类间重叠的修正项。在 K-class equal-prior Gaussian mixture model 下:
τ* = log K - Σ_{j≠k} exp(-d²_{jk}/4σ²) · C(dim)
其中 d_{jk} 是类中心距离，σ² 是类内方差。

**推论 (Safety Monitor)**: 给定一个 batch B，定义经验模糊度 μ̂(B) = median{H(p_θ(x)) : x ∈ B}。若 μ̂(B) > τ̂*（τ̂* 从源域验证集估计），则对该 batch 跳过 entropy minimization 更新。

### Failure Modes and Diagnostics
- **理论假设过强**: 若 Gaussian mixture 结论不推广到 deep feature space → 实验验证是否线性化近似在中间层成立
- **Phase boundary 不 tight**: 给出上界和下界，展示 gap 大小
- **Safety monitor 过于保守**: 报告 false positive rate（不该停但停了）和 false negative rate

### Novelty and Elegance Argument
- **最近邻**: Entropy Enigma (ICML 2024) — 分析 embedding dynamics 和 accuracy，完全不涉及 calibration 理论
- **精确差异**: 本工作从 proper scoring rule 角度给出不可能性结果；Entropy Enigma 是"when does EM fail for accuracy"，本工作是"when must EM hurt calibration"
- **为何优雅**: 一个定理 + 一个直接推论，不引入任何新模块或训练流程

## Evaluation Sketch
- **验证方式**: (1) Synthetic Gaussian mixture 扫描 overlap，验证 phase boundary 精确性；(2) ImageNet-C 15×5 组合上验证 Brier Score 变化趋势与模糊度代理的单调关系；(3) Safety monitor 作为即插即用模块加入 TENT/EATA/SAR，报告 Brier Score 改善
- **关键指标**: Brier Score change after 1-step entropy min; ECE before/after; theoretical τ* vs empirical boundary correlation
- **成功标志**: 理论边界与实验边界的 Spearman 相关 > 0.8；Safety monitor 在 high-ambiguity slices 上降低 Brier Score
- **失败标志**: 理论边界与实验无相关；或 phase boundary 过于 architecture-dependent

## Resource Estimate
- **规模**: MEDIUM (4-6 人周: 2 周理论推导 + 2 周 synthetic 实验 + 1-2 周 real data 验证)
- **计算**: LOW (单 GPU，ImageNet-C 推理 + 单步 TTA 更新)
- **数据**: Available (ImageNet-C, CIFAR-10-C, Gaussian mixture synthetic)
