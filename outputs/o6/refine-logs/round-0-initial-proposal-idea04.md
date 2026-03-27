# Research Proposal: Faithfulness Is Not a Direction — SAE Feature Interactions Reveal What Linear Probes Miss in CoT Faithfulness Detection

## Problem Anchor
- **底线问题**: 线性探针被广泛用于从 LLM 中间层激活检测 CoT 忠实性，但它们假设忠实性是一个线性可分的方向。如果忠实性本质上是特征间的关系属性（answer-belief 与 narrative 是否对齐），线性探针会系统性地遗漏关键信号。
- **必须解决的瓶颈**: 没有工作正式测试过"忠实性是否可以被线性读出"这个假设。需要在同一设置下对比线性探针与 feature-interaction 模型。
- **非目标**: (1) 不是要训练新的大规模忠实性检测器；(2) 不是要做完整的 SAE mechanistic analysis；(3) 不是要改善模型忠实性本身。
- **约束**: open-weight 7B 模型；预训练 SAE 可用（如 Gemma Scope / OpenAI SAE）；≤ 4 GPU-weeks。
- **成功条件**: 稀疏 feature-interaction 模型在跨任务忠实性检测上显著优于线性探针，且优势可归因于 answer-narrative 交互项。

## Skeleton
- **State A**: 忠实性是线性可读方向。
- **State B**: 忠实性是 feature interactions，线性探针系统性遗漏关键信号。
- **Path**: 线性探针天花板 → 忠实性是关系属性 → SAE 分离两类特征 → interaction 模型超越线性 → 跨任务优势保持

## Technical Gap
现有忠实性探针工作（Knowing Before Saying, Reasoning Theater, CCS）全部使用线性探针或简单分类器。它们报告了不错但非完美的 AUC（通常 0.7-0.85），但从未质问：剩余的性能 gap 是因为信号本身弱，还是因为线性探针结构性地不能捕获忠实性信号？

同时，Orgad et al. (ICLR 2025) 发现真实性编码是"多面的、不通用的"——这暗示忠实性可能不是单一方向，但该工作没有进一步探究表示结构。

SAE-based CoT 分析（arXiv 2507.22928, SSAE 2026）已展示 SAE 可以提取 CoT 相关的可解释特征，但没有用这些特征构建忠实性分类器。

**Gap**: SAE 提供了特征分离能力，忠实性检测需要更好的表示——两者未连接。

## Method Thesis
- **一句话论点**: 我们证明 CoT 忠实性在 SAE feature 空间中由 answer-belief features 与 narrative features 的稀疏交互编码，而非单一线性方向，且利用这些交互可显著提升跨任务忠实性检测。
- **最小充分干预**: 不训练新的 SAE——使用预训练的开源 SAE；只需在 SAE feature 空间上训练一个轻量级 interaction 分类器。
- **及时性**: 预训练 SAE 的可用性（Gemma Scope, SAE Bench）使这条路在 2026 年首次变得 feasible。

## Contribution Focus
- **主要贡献**: 实证证明忠实性检测的瓶颈在于线性假设而非信号强度——稀疏 feature interaction 模型系统性超越线性探针。
- **支撑贡献**: 归因分析显示关键交互项对应 answer-belief × narrative-style 跨类配对。
- **非贡献**: 不提新的 SAE 训练方法；不做完整 circuit analysis。

## Proposed Method

### Complexity Budget
- **冻结/复用**: LLM 冻结；预训练 SAE 冻结（如 Gemma Scope for Gemma-2-2B/9B）
- **新可训练组件**: (1) 线性探针 baseline（logistic regression on raw activations），(2) 稀疏 interaction classifier（logistic regression on SAE feature pairs）
- **刻意不用**: 不训练新 SAE；不做 activation patching（简化实验）；不做 end-to-end 训练

### System Overview
```
输入: CoT trace + faithfulness label (from behavioral method)
  │
  ├── Raw activation extraction (per step/per layer)
  │   → Linear probe baseline: logistic regression → AUC_linear
  │
  ├── SAE encoding
  │   → Sparse feature vector f ∈ R^d (d = SAE dictionary size)
  │   → Feature partitioning: answer-belief features F_A vs narrative features F_N
  │       (via automated attribution: which features correlate with answer identity
  │        vs which correlate with explanation style)
  │
  ├── Interaction feature construction
  │   → Pairwise products: {f_i × f_j : f_i ∈ F_A, f_j ∈ F_N}
  │   → Sparsity-preserving: only nonzero pairs → sparse interaction vector
  │   → Interaction classifier: L1-regularized logistic regression → AUC_interaction
  │
  └── Comparison & Analysis
      → AUC_interaction vs AUC_linear (paired bootstrap test)
      → Ablation: interaction-only vs linear-only vs both
      → Cross-task transfer: train on task A, test on task B
      → Attribution: top interaction features → interpret as answer×narrative pairs
```

### Core Mechanism

**忠实性标签获取**:
- 使用行为方法（step corruption / null replacement）作为忠实性 ground truth
- 每步标记 faithful / unfaithful（binary）

**SAE Feature Extraction**:
- 对每步的 residual stream 激活通过预训练 SAE encoder
- 得到稀疏 feature vector $\mathbf{f} \in \mathbb{R}^d$（典型 d = 16K-65K，但只有 ~50-200 非零）

**Feature Partitioning (F_A vs F_N)**:
- 自动化方法：对训练集中所有步骤，计算每个 SAE feature 与 (a) 最终答案 identity 和 (b) 步骤文本 style 的互信息
- answer-belief features F_A: 与答案 identity 高互信息
- narrative features F_N: 与解释 style/template 高互信息
- 混合特征归入两组（保守处理）
- 报告 F_A 和 F_N 的大小及重叠

**Interaction Classifier**:
- 输入: 稀疏 pairwise products $\{f_i \cdot f_j : i \in F_A, j \in F_N, f_i \neq 0, f_j \neq 0\}$
- 因为 SAE 稀疏性，非零交叉对数量可控（~100-500 per step）
- L1-regularized logistic regression（L1 进一步稀疏化交互项）
- AUC_interaction 为主要结果

**对比实验设计**:
1. **Linear probe**: logistic regression on raw activations → AUC_linear
2. **SAE linear**: logistic regression on SAE features (no interactions) → AUC_sae_linear
3. **Interaction only**: logistic regression on interaction features only → AUC_interaction_only
4. **Full model**: SAE linear + interactions → AUC_full
5. **Cross-task**: 在 Task A 训练，Task B 测试

### Experimental Design
- **模型**: Gemma-2-2B + Gemma Scope SAE（预训练 SAE 直接可用）
- **第二模型**: Llama-3.1-8B + 开源 SAE（跨模型验证）
- **任务**: ARC-Challenge, StrategyQA, MMLU-STEM
- **规模**: 300 instances/task, ~5 steps/instance → ~4500 step-level samples per model
- **忠实性标签**: discourse-preserving null replacement (从 IDEA-02 复用方法)

### Failure Modes
- SAE feature partitioning 不清晰（F_A 和 F_N 高度重叠）→ 使用 top-K mutual information 做 hard partition
- Interaction 优势只在 in-distribution 成立 → cross-task transfer 是核心检验
- AUC_linear ≈ AUC_interaction → 合法负面结果：忠实性确实是线性可读的

### Novelty and Elegance
不是"SAE + 分类器"的简单堆叠——核心论点是关于忠实性表示结构的。SAE 是工具，不是贡献。贡献是：忠实性的瓶颈在线性假设，不在信号强度。如果线性探针已经最优，这也是重要发现。

## Evaluation Sketch
- **验证**: AUC_interaction vs AUC_linear 的 paired bootstrap 比较 + 跨任务 transfer
- **关键指标**: AUC gap (interaction - linear), 特别是 cross-task gap
- **成功**: AUC gap > 0.05 在 cross-task 设置下，且 top interaction 项可解释为 answer×narrative 配对
- **失败**: AUC gap ≈ 0 → 忠实性是线性的（同样可发表的负面结果）

## Resource Estimate
- **规模**: MEDIUM (6-8 person-weeks)
- **计算**: MEDIUM (SAE encoding + classifier training)
- **数据**: Available (预训练 SAE + 公开 benchmarks)
