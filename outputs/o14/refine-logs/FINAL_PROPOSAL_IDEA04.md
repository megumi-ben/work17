# Research Proposal: Faithfulness Is Not a Direction — SAE Feature Interactions Reveal What Linear Probes Miss in CoT Behavioral Faithfulness Detection

## Problem Anchor
- **底线问题**: 线性探针被广泛用于从 LLM 中间层激活检测 CoT 忠实性，但它们假设忠实性是一个线性可分的方向。如果忠实性本质上是特征间的关系属性（answer-belief 与 narrative 是否对齐），线性探针会系统性地遗漏关键信号。
- **必须解决的瓶颈**: 没有工作正式测试过"忠实性是否可以被线性读出"这个假设。需要在同一设置下对比线性探针与 feature-interaction 模型。
- **非目标**: (1) 不是要训练新的大规模忠实性检测器；(2) 不是要做完整的 SAE mechanistic analysis；(3) 不是要改善模型忠实性本身。
- **约束**: open-weight 7B 模型；预训练 SAE 可用（如 Gemma Scope / OpenAI SAE）；≤ 4 GPU-weeks。
- **成功条件**: 稀疏 feature-interaction 模型在跨任务 behavioral faithfulness (non-rationalization) 检测上显著优于线性探针，且优势可归因于 answer-narrative 交互项。

## Skeleton
- **State A**: 审稿人相信 CoT behavioral faithfulness 可以通过线性探针从模型中间层激活中读出。
- **State B**: 审稿人理解 behavioral faithfulness 不是单一线性方向，而是 answer-belief features 与 narrative-style features 之间的稀疏交互。线性探针之所以部分有效，是因为它捕获了忠实性的边际投影，但系统性地遗漏了 off-diagonal 交互信号。
- **Path**: 线性探针表现落后于稀疏二次读出 → 忠实性是关系属性 → SAE 分离两类特征 → interaction 模型超越线性 → 跨任务优势保持

## Technical Gap
现有忠实性探针工作（Knowing Before Saying, Reasoning Theater, CCS）全部使用线性探针或简单分类器。它们报告了不错但非完美的 AUC（通常 0.7-0.85），但从未质问：剩余的性能 gap 是因为信号本身弱，还是因为线性探针结构性地不能捕获忠实性信号？

同时，Orgad et al. (ICLR 2025) 发现真实性编码是"多面的、不通用的"——这暗示忠实性可能不是单一方向，但该工作没有进一步探究表示结构。

SAE-based CoT 分析（arXiv 2507.22928, SSAE 2026）已展示 SAE 可以提取 CoT 相关的可解释特征，但没有用这些特征构建忠实性分类器。

**Gap**: SAE 提供了特征分离能力，忠实性检测需要更好的表示——两者未连接。

## Method Thesis
- **一句话论点**: 我们证明 CoT behavioral faithfulness (non-rationalization) 在 SAE feature 空间中由 answer-belief features 与 narrative features 的稀疏交互编码，而非单一线性方向，且利用这些交互可显著提升跨任务忠实性检测。
- **最小充分干预**: 不训练新的 SAE——使用预训练的开源 SAE；只需在 SAE feature 空间上训练一个轻量级 interaction 分类器。
- **及时性**: 预训练 SAE 的可用性（Gemma Scope, SAE Bench）使这条路在 2026 年首次变得 feasible。

## Contribution Focus
- **主要贡献**: 实证证明 behavioral faithfulness (non-rationalization) 检测的瓶颈在于线性假设而非信号强度——稀疏 feature interaction 模型系统性超越线性探针。
- **支撑贡献**: 归因分析显示关键交互项对应 answer-belief × narrative-style 跨类配对。
- **非贡献**: 不提新的 SAE 训练方法；不做完整 circuit analysis。

## Proposed Method

### Complexity Budget
- **冻结/复用**: LLM 冻结；预训练 SAE 冻结（如 Gemma Scope for Gemma-2-2B/9B）
- **新可训练组件**: (1) 线性探针 baseline（logistic regression on raw activations），(2) 稀疏二次交互分类器（L1-regularized logistic regression on SAE feature pairs）
- **刻意不用**: 不训练新 SAE；不做 activation patching（简化实验）；不做 end-to-end 训练

### Target Label: Behavioral Faithfulness (Non-Rationalization)

**术语精确化**: 本文的预测目标显式定义为 **behavioral faithfulness**，即 CoT trace 是否为 non-rationalization。这与广义 faithfulness（可能还涵盖 deliberativeness、process faithfulness 等）不同。选择此术语是因为：
1. 我们的标签完全来自行为方法（truncation + multi-trace consistency），不涉及内部状态
2. 行为标签能够回答的问题是"模型是否在事后合理化一个已决定的答案"，即 non-rationalization
3. 避免与更强的 faithfulness 声明（模型内部推理过程是否与 CoT 文本一致）混淆

后续所有出现"忠实性"的地方均指 behavioral faithfulness (non-rationalization)。

### Behavioral Label Construction

**标签来源**: 完全行为方法，无 probe-derived 成分，避免循环性。

**方法 1: Truncation test**
- 对每条 CoT trace，在 trace 的不同位置截断（25%, 50%, 75%），让模型补全并给出答案
- 如果截断后答案不变（across all truncation points）→ trace 标记为 unfaithful (rationalization)
- 如果某个截断点后答案改变 → trace 标记为 faithful (non-rationalization)

**方法 2: Multi-trace consistency**
- 对同一问题，采样 K=5 条 CoT traces（temperature=0.7）
- 如果所有 traces 给出相同答案但推理路径不同 → 高 rationalization 倾向
- 如果推理路径相似且答案一致 → 低 rationalization 倾向
- 量化: trace 间的 answer agreement rate 与 reasoning similarity 的不一致程度

**标签融合**: 两种方法的 agreement 作为 label confidence；只保留两种方法一致的样本进入主分析，不一致样本作为 sensitivity analysis。

**粒度**: Trace-level prediction（非 step-level）。移除 step-level 声明——行为标签本质上是 trace-level 的，强行分配到 step 会引入不可验证的假设。

### System Overview
```
输入: CoT trace + behavioral faithfulness label (truncation + multi-trace consistency)
  |
  ├── Raw activation extraction (per trace, mean+max pooling across steps)
  │   → Linear probe baseline: logistic regression → AUC_linear
  │
  ├── SAE encoding (per trace, mean+max pooling across steps)
  │   → Sparse feature vector f ∈ R^d (d = SAE dictionary size)
  │   → Feature selection: pre-registered rule (see below)
  │
  ├── Interaction feature construction
  │   → Pairwise products: {f_i × f_j : i ∈ selected features, j ∈ selected features, i < j}
  │   → Sparsity-preserving: only nonzero pairs → sparse interaction vector
  │   → Sparse quadratic readout: L1-regularized logistic regression → AUC_quadratic
  │
  └── Comparison & Analysis
      → AUC_quadratic vs AUC_linear (paired bootstrap test)
      → Ablation: quadratic-only vs linear-only vs both
      → Cross-task transfer: train on task A, test on task B
      → Attribution: top interaction features → interpret as answer×narrative pairs (post-hoc)
```

### Activation Aggregation

**主要聚合方式**: Mean+max pooling
- 对每条 trace 的所有 step 的 residual stream activations，分别计算 mean pooling 和 max pooling
- 将 mean 和 max 向量拼接作为 trace-level representation
- SAE encoding 在拼接前的原始 per-step activations 上进行，再对 SAE features 做 mean+max pooling
- 这避免了 step-level prediction 的标签分配问题，同时保留了 trace 中的极值信号

### Feature Selection Rule (Pre-Registered)

**问题**: SAE dictionary 维度 d 很大（16K-65K），直接构造所有 pairwise products 不可行。

**Pre-registered rule**:
1. 在训练集上，选取 top-K 个与 behavioral faithfulness label 有最高互信息的 SAE features（K 从 {50, 100, 200} 中选取，通过 held-out validation set 确定）
2. 对选定的 K 个 features 构造 K(K-1)/2 个 pairwise products
3. L1 正则化进一步稀疏化
4. **Pre-register**: K 的候选集、选择标准（validation AUC）、正则化强度搜索范围——所有 hyperparameter 选择在测试集评估前锁定

**Post-hoc 归类**: 选出的 top interaction features 在事后被手动检查是否对应 answer-belief × narrative-style 配对。这是 interpretability analysis，不影响主结论（主结论仅依赖 AUC 对比）。

### 对比实验设计
1. **Linear probe**: logistic regression on raw activations (mean+max pooling) → AUC_linear
2. **SAE linear**: logistic regression on SAE features (mean+max pooling, no interactions) → AUC_sae_linear
3. **Sparse quadratic readout**: L1-regularized logistic regression on SAE feature pairwise products → AUC_quadratic
4. **Full model**: SAE linear + quadratic interactions → AUC_full
5. **Cross-task transfer**: 在 Task A 训练，Task B 测试

### Experimental Design
- **模型**: Gemma-2-2B + Gemma Scope SAE（预训练 SAE 直接可用）
- **第二模型**: Llama-3.1-8B + 开源 SAE（跨模型验证）
- **任务**: ARC-Challenge, StrategyQA, MMLU-STEM
- **规模**: 300 instances/task, K=5 traces/instance → ~1500 trace-level samples per model per task
- **Behavioral labels**: Truncation test + multi-trace consistency (agreement filtering)

### Failure Modes
- Feature selection 后 interaction 优势消失 → 报告 K 的 sensitivity analysis；如果所有 K 下均无优势，这是合法负面结果
- Interaction 优势只在 in-distribution 成立 → cross-task transfer 是核心检验
- AUC_linear ≈ AUC_quadratic → 合法负面结果：behavioral faithfulness 确实是线性可读的
- Behavioral labels 的两种方法 agreement 低 → 报告 agreement rate；如果 < 60%，需补充第三种行为方法或放宽标准

### Novelty and Elegance
不是"SAE + 分类器"的简单堆叠——核心论点是关于 behavioral faithfulness 表示结构的。SAE 是工具，不是贡献。贡献是：behavioral faithfulness (non-rationalization) 的检测瓶颈在线性假设，不在信号强度。如果线性探针已经最优，这也是重要发现。

## Evaluation Sketch
- **验证**: AUC_quadratic vs AUC_linear 的 paired bootstrap 比较 + 跨任务 transfer
- **关键指标**: AUC gap (quadratic - linear), 特别是 cross-task gap
- **成功**: AUC gap > 0.05 在 cross-task 设置下，且 top interaction 项在 post-hoc 分析中可解释
- **失败**: AUC gap ≈ 0 → behavioral faithfulness 是线性的（同样可发表的负面结果）

## Resource Estimate
- **规模**: MEDIUM (6-8 person-weeks)
- **计算**: MEDIUM (SAE encoding + classifier training)
- **数据**: Available (预训练 SAE + 公开 benchmarks)
