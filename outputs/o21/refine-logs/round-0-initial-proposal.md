# Research Proposal: Verifier Collapse Maps — When Process Verifiers Fail with Reasoners in High-Complexity Regimes

## Problem Anchor
- **Bottom-line problem**: 过程验证器（PRM）在高复杂度推理任务中是否与推理器一同退化？如果是，现有计算最优 TTC 策略的核心假设（verifier 质量恒定）是否存在系统性偏差？
- **Must-solve bottleneck**: Snell et al. (ICLR 2025 Oral) 等 verifier-based TTC 方法隐含假设验证器在所有复杂度区间都可靠。Apple "Illusion of Thinking" 已证明推理器在高复杂度区间完全崩溃，但验证器在同一区间的行为完全未被研究。
- **Non-goals**: 不是要设计新的验证器架构；不是要在简单任务上提升 TTC 效率；不是要全面替代 Snell et al. 的框架。
- **Constraints**: 无需大规模训练（使用现有开源 reasoner + PRM）；实验以 API 和单机多 GPU 可完成；目标 ICML。
- **Success condition**: (1) 证明 verifier 在至少 2 个复杂度因子上与 reasoner 共同退化；(2) 量化该退化导致的计算最优策略偏差（≥ 5% accuracy gap）；(3) 提出轻量 calibration 方法缓解偏差。

## Skeleton
- State A: 审稿人相信 verifier 比 generator 稳定，计算最优策略可安全假设 verifier 恒稳
- State B: 审稿人理解 verifier 与 reasoner 共同退化，该退化有可刻画结构，导致策略偏差，可通过 calibration 部分修正
- Skeleton Path: Step 1 (隐含假设) → Step 2 (可控任务族) → Step 3 (共退化证据) → Step 4 (策略偏差量化) → Step 5 (轻量缓解)

## Technical Gap

**现有方法为何失败**：Snell et al. 的计算最优策略将固定比例的 test-time budget 分配给 verifier-guided search。该策略隐含假设验证器的判断质量不随问题复杂度变化。但 Apple "Illusion of Thinking" 已证明推理器在高复杂度区间完全崩溃——验证器作为同一模型家族的产物，没有理由免于同样的退化。

**为何朴素修复不够**：简单地"用更大的 verifier"或"更多 verifier 投票"不解决根本问题——如果 verifier 在某些复杂度因子上系统性地给错误推理链高分，规模放大只会放大偏差。

**最小充分干预**：构造可控任务族，独立操纵导致退化的因子，绘制 verifier-reasoner 共退化的精确地图（collapse map），并用此地图校准计算最优策略。

## Method Thesis
- **One-sentence thesis**: 我们通过构造正交因子可控的推理任务族，证明过程验证器在高复杂度区间与推理器共同退化，并提出 complexity-aware verifier calibration 来修正 verifier-based TTC 策略的系统性偏差。
- **Why this is the smallest adequate intervention**: 不需要新模型、新训练——只需要精心设计的诊断实验和一个轻量后处理校准。
- **Why this route is timely**: PRM-guided search 正在成为推理模型的标配（DeepSeek-R1, Qwen-2.5 等均使用 PRM），但其在 failure regime 的可靠性从未被系统验证。

## Contribution Focus
- **Dominant contribution**: 首次系统证明过程验证器在高复杂度区间与推理器共同退化（verifier collapse map），并量化该退化对计算最优策略的影响。
- **Optional supporting contribution**: Complexity-aware verifier calibration 作为轻量缓解方法。
- **Explicit non-contributions**: 不设计新 verifier 架构；不改进 reasoner 本身；不追求 SOTA 准确率。

## Proposed Method

### Complexity Budget
- **Frozen / reused**: 现有开源 reasoner（DeepSeek-R1-Distill, Qwen3-32B）+ 现有 PRM（Math-Shepherd, Llemma-PRM, Skywork-PRM）
- **New trainable components**: 无（zero training）——complexity-aware calibration 是 post-hoc 的温度调节 + Platt scaling
- **Tempting additions intentionally not used**: 不训练 "更好的 verifier"；不做 ensemble verifier；不做 RL fine-tuning

### System Overview

```
输入: 推理问题 q, 复杂度向量 c = (proof_length, plausibility, answer_space)
  |
  v
[任务族构造器] → 生成受控复杂度的问题实例
  |
  v
[Reasoner] 生成 K 条推理链 → [PRM] 对每条链打分 → [Best-of-K 选择]
  |                              |
  v                              v
[Reasoner 准确率曲面]      [PRM 判别准确率曲面]
  |                              |
  v                              v
[Collapse Map] = 两曲面的联合分析
  |
  v
[策略偏差量化]: 重跑 Snell et al. 策略，对比 oracle vs verifier-guided
  |
  v
[Complexity-Aware Calibration]: 根据 collapse map 在高复杂度区间降低 verifier 权重
```

### Core Mechanism: 可控任务族与 Collapse Map

**三个正交复杂度因子**:

1. **Proof Length (L)**: 最短正确解的步骤数。控制方法：使用可精确指定步数的数学/逻辑推理问题（如 N 步算术推导、K 步逻辑推理链）。5 个级别：L ∈ {2, 4, 8, 16, 32} 步。

2. **Plausibility (P)**: 似是而非的错误解路径数量。控制方法：在正确推理链的关键步骤插入可信但错误的分支（如替换运算符、使用近似值、改变推理方向）。5 个级别：P ∈ {0, 2, 5, 10, 20} 个 plausible distractors。

3. **Answer Space (A)**: 可能答案的基数。控制方法：使用答案空间可控的问题格式（选择题到开放题）。5 个级别：A ∈ {2, 5, 10, 50, open-ended}。

**实验矩阵**: 3因子 × 5级别 = 完全或部分正交设计。每个单元格生成 50 个问题实例，总计约 6250 个实例。

**度量**:
- Reasoner accuracy: Best-of-K 在该单元格的准确率（K=1,4,16,64）
- Verifier discrimination: PRM 正确区分 correct vs incorrect 推理链的 AUC
- Joint collapse: Reasoner accuracy × Verifier AUC 的等高线图
- Strategy bias: Oracle-guided allocation vs Verifier-guided allocation 的准确率差距

**理论模型（回应 Theoretician 审稿人）**: 

将 PRM 建模为噪声二元分类器，其错误率 ε(c) 是复杂度向量 c 的函数。当 plausible distractors 增加时，verifier 面临的"难阴性"增多，ε(c) 上升。关键定理：

> **Claim**: 在 Best-of-K + PRM 设定下，当 verifier 错误率 ε 超过 1 - 1/K 时，verifier-guided selection 的期望准确率**低于**随机选择。这意味着在高复杂度区间，使用 verifier 不仅无益，反而有害。

这给出了 collapse 的理论边界：ε* = 1 - 1/K。对于 K=16，ε* = 0.9375——即 verifier 只需 >6.25% 的错误率就开始有害。

### Supporting Component: Complexity-Aware Verifier Calibration

**输入**: Collapse map（ε(c) 的估计），原始 PRM 分数
**方法**: 
1. 使用 Platt scaling 学习 complexity-conditioned 的温度参数 T(c)
2. 在高 ε(c) 区间，提高温度（减弱 verifier 的判别力→退化为均匀采样或切换到 self-consistency）
3. 在低 ε(c) 区间，保持或降低温度（保留 verifier 信号）

**训练**: 仅需少量标注数据（从实验矩阵中随机选取 20% 做 calibration set，80% 做 test set）
**实际效果**: 在高复杂度区间避免 "garbage-in verification"，在低复杂度区间保持 verifier 的效率提升

### Failure Modes and Diagnostics
- **Failure mode 1**: Verifier 在所有复杂度区间都很稳定（无 collapse）→ 也是有价值的正向结论，证明 verifier 恒稳假设成立
- **Failure mode 2**: 三个因子之间有强交互，无法独立分析 → 报告交互项，转向联合分析
- **Failure mode 3**: Collapse map 高度依赖特定 verifier → 跨 3 个 PRM 做重复实验

### Novelty and Elegance Argument
- **最接近工作**: Snell et al. (ICLR 2025 Oral) 假设 verifier 恒稳并用其做计算最优分配；ProcessBench 测试了 verifier 在标准 benchmark 上的错误率但未在受控失效区间测试
- **精确差异**: 我们不是改进 verifier，而是**检验 verifier 的可靠性边界**——这是一个元层面的贡献
- **为何聚焦**: 只有一个核心机制（可控任务族 + collapse map），calibration 是自然推论而非独立贡献

## Evaluation Sketch
- **验证方式**: 在 3+ 个 reasoner × 3+ 个 PRM 上绘制 collapse map；在 MATH-500, GSM8K, AIME 等真实 benchmark 上验证 collapse 趋势一致性；对比 Snell et al. 策略在有/无 calibration 时的准确率
- **关键指标**: Verifier AUC 随复杂度的下降率；Oracle vs Verifier-guided 策略的准确率差距；Calibration 后的差距缩减
- **成功标志**: (1) 至少 2 个 PRM 在高复杂度区间 AUC < 0.7；(2) 策略偏差 ≥ 5%；(3) Calibration 缩减偏差 ≥ 50%
- **失败标志**: 所有 PRM 在所有复杂度区间 AUC > 0.9（说明 verifier 确实稳定——也是有价值的正向结论）

## Resource Estimate
- **Scale**: SMALL-MEDIUM (3-4 person-weeks)
- **Compute**: MEDIUM (多 GPU 用于批量推理，但无需训练)
- **Data**: Available (构造 synthetic 任务 + 使用现有 MATH/GSM benchmark)
