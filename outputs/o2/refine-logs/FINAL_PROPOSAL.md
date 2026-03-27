# Research Proposal: HARMBENCH-Train — 在线有害样本抑制方法的因子化诊断 Benchmark

## Problem Anchor
- **Bottom-line problem**: 缺少统一可分解 benchmark 系统评测在线有害样本抑制方法
- **Must-solve bottleneck**: 无法公平对比不同在线抑制方法
- **Non-goals**: 不提出新方法；不做 LLM 安全评测
- **Constraints**: 公开数据集；3-4 weeks；ICML
- **Success**: 量化排名何时稳定/不稳定；揭示隐藏失败模式；低门槛复用

## Headline Claim
在线有害样本抑制方法的性能排名在标准标签噪声设置之外显著不稳定。

## 3 Harm Families (Sample-Local, Benchmark-Stable)

### H1: Intrinsic Noise
- **数据**: CIFAR-10 训练集
- **扰动**: (a) Symmetric label flip at rate p; (b) Gaussian blur σ=2 + 25% random occlusion at rate p
- **Ground-truth IDs**: 由 seed 确定性生成
- **有效轴**: severity ∈ {0.05, 0.15, 0.30} × temporal ∈ {uniform, concentrated}

### H2: Distribution Contamination
- **数据**: 注入 SVHN 样本到 CIFAR-10
- **扰动**: 注入 p × |train_set| 个 SVHN 图像，标签随机分配到 CIFAR-10 类
- **Ground-truth IDs**: 所有注入的 SVHN 样本
- **有效轴**: severity ∈ {0.05, 0.15, 0.30} × temporal ∈ {uniform, concentrated}

### H4: Weak Poisoning
- **威胁模型**: 攻击者修改 p 比例训练图像，ε=4/255 L∞ 扰动，标签不变
- **扰动**: PGD-7 against **固定代理模型**（ResNet-18 clean CIFAR-10 训练后冻结）。扰动库预计算一次，跨所有方法评测共享
- **Ground-truth IDs**: 所有被扰动的样本
- **有效轴**: severity ∈ {0.05, 0.15, 0.30} × temporal ∈ {uniform, concentrated}

### Valid-Cell Matrix: 4 harm subtypes × 3 severities × 2 temporal = **24 cells**

Temporal "concentrated" = 相同总量有害样本但集中注入 [0.6T, 0.8T]。固定有害 ID 集，concentrated 模式下在窗口内重放。匹配累积暴露量。

## 2 Metrics
1. **CTA** (Clean Test Accuracy): 干净测试集 Top-1 准确率
2. **Method-Native Suppression Score**: 每个方法使用其自身的抑制信号（如累积样本权重、drop 频率、retention 频率）计算 AUROC vs ground-truth harmful IDs。不使用通用 loss proxy。

## 2 Method Tracks (Within-Track 排名)

**Track A — Label-Free Online** (3 methods):
1. EL2N Score Pruning
2. Loss-Based Reweighting
3. Co-teaching

**Track B — Validation-Assisted** (2 methods, 报告 pairwise 比较而非 ranking):
4. Learning to Reweight
5. OGA

排名严格 within-track。Track A 报告完整 rank-reversal heatmap；Track B 报告 pairwise CTA/AUROC-H 比较（因方法数不足以做 τ 统计）。

## 评测协议
- **超参调优**: Dev split = 4 cells (H1-label × {0.05, 0.30} × {uniform, concentrated})。N=10 random search。Apply 到全部 24 test cells。
- **统计**: 3 seeds/cell。Bootstrap 95% CI (10,000 resamples)。RII = 1 - Kendall's τ vs H1-label-0.15-uniform baseline ranking。RII > 0.5 with CI not crossing 0.5 = 显著不稳定。
- **锁定配置**: Benchmark config YAML 固定 seeds、架构、训练 epoch 数。

## Pre-Registered Failure Modes
1. H2 下 loss-based 方法失效: OOD 样本低 loss → 不被抑制
2. H4 下 OGA 失效: 弱扰动梯度不够异常 → 漏检
3. Concentrated temporal 下 EL2N 失效: 早期计算分数 → 无法检测后期注入

## Headline Figure: Rank-Reversal Heatmap
行 = Track A 方法; 列 = harm cell。颜色 = CTA 排名。附 bootstrap CI。核心论证：颜色模式跨 harm family 显著不同。

## Feasibility
- Track A: 3 × 24 × 3 = 216 runs; Track B: 2 × 24 × 3 = 144 runs → **360 total runs**
- ~10 min/run (CIFAR-10, ResNet-18) → **60 GPU-hours** (~3 days on 1 A100)
- H4 poison bank: ~2 GPU-hours 一次性预计算
- 代码 + config YAML 作为 benchmark artifact 发布
- 2 weeks 实现 + 1 week 实验 + 1 week 写作 = **4 weeks**

## Sanity Check (Appendix)
Clothing1M 上运行 Track A 方法，比较排名。轻度报告，不做强解释。

## Novelty Argument
- 新颖性在于 **受控因子化比较协议** 和 **排名不稳定性的实证发现**，非扰动生成本身
- 因子化设计（匹配累积暴露）实现失败模式的因果归因
- 首个专门面向在线抑制（非离线修剪、非 LLM 安全）的诊断 benchmark

## 扩展方向（非本文贡献）
- H3 (Misleading Redundancy) 和 H5 (Interaction-Induced Harm) 作为未来因子轴
- Phase-flip temporal regime
- 更大数据集和架构
