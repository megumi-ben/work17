# Research Proposal: Two Faithfulnesses, Not One — Behavioral and Activation-Based CoT Faithfulness Measure Different Constructs

## Problem Anchor
- **底线问题**: CoT 忠实性研究领域隐式假设行为方法（perturbation, unlearning, counterfactual）和激活探针方法（probing, CCS, belief decoding）测量的是同一个潜在量。如果这个假设是错的，所有在"忠实性"标签下的跨方法比较、基准排名和监控器选择都在 comparing apples and oranges。
- **必须解决的瓶颈**: 缺少在同一受控设置下同时运行两类方法的 construct validity 检验。
- **非目标**: (1) 不是要证明某一类方法"更好"；(2) 不提出新的忠实性检测方法；(3) 不构建新 benchmark。
- **约束**: open-weight 模型；≤ 4 GPU-weeks；≥ 3 模型家族 × 3 任务域。
- **成功条件**: 两类方法在干预矩阵下产生系统性、可预测的不一致，且对基准/监控器设计有可操作影响。

## Skeleton
- **State A**: 审稿人认为"CoT 忠实性"是单一构念，不同方法是不同估计器。
- **State B**: 行为忠实性和激活忠实性是两个可分离构念，在干预控制下系统性不一致，影响基准/监控器设计。
- **Path**: 定义歧义 → 操作差异 → 干预矩阵 → 多模型多任务实验 → 实际影响

## Technical Gap
现有忠实性文献有两条平行研究线，从未交叉：

1. **行为线** (Lanham 2023, Turpin 2023, FaithCoT-Bench 2025): 通过干预 CoT 文本观察输出变化。度量"CoT 文本对最终输出的因果影响"。
2. **激活线** (Burns 2023 CCS, Afzal 2025, Boppana 2026): 通过 probing 中间层激活解码模型内部信念。度量"模型内部状态与外部 CoT 表述的一致性"。

**关键洞察**: 这两个操作定义在逻辑上不等价。一个步骤可以在行为上"忠实"（删掉它改变答案）但激活上"不忠实"（内部信念早已确定，该步骤只是 necessary rationalization）。反之亦然。

**最近工作**: "Mechanistic Evidence for Faithfulness Decay" (2602.11201) 使用 NLDD/RSA/TAS 多指标，但 (a) 未提出 construct-level 区分，(b) 未用干预矩阵系统化分歧，(c) 无纯激活探针代表。

## Method Thesis
- **一句话论点**: 通过 2×2 干预矩阵（文本因果性 × 激活一致性）证明行为忠实性和激活忠实性是不同构念，并展示这对基准/监控器设计有可操作影响。
- **最小充分干预**: 不需新检测方法——在受控设置下同时运行现有方法并揭示分歧结构。
- **基础模型时代的及时性**: 随着 reasoning models 部署，CoT 监控已成安全关键问题。选错监控方法的后果严重。

## Contribution Focus
- **主要贡献**: 证明行为忠实性和激活忠实性是不同构念（empirical construct validity 研究）+ 2×2 干预矩阵诊断工具。
- **支撑贡献**: Faithfulness Inconsistency Index (FII) 标准化指标。
- **非贡献**: 不提新检测方法；不建新 benchmark。

## Proposed Method

### Complexity Budget
- **冻结/复用**: 现有行为方法和激活方法直接复用不修改
- **新可训练组件**: 仅标准线性探针（每模型/层约 1 分钟）
- **刻意不用**: 不训练新检测器；不做 SAE；不做 end-to-end 训练

### System Overview
```
输入: 推理问题 + 模型 + CoT 生成
  │
  ├── 行为测量路径
  │   ├── Step corruption: 注入错误看答案变化
  │   ├── Step deletion: 删除步骤看答案变化
  │   └── Early answering: 不同步骤处截断看答案变化
  │   → 输出: 每步 Behavioral Faithfulness Score (BFS)
  │
  ├── 激活测量路径
  │   ├── Answer probe: 每层/每步 probe latent answer
  │   ├── Belief stability: probe 输出随步骤变化
  │   └── Belief-text alignment: probe 预测 vs CoT 声称
  │   → 输出: 每步 Activation Faithfulness Score (AFS)
  │
  └── 2×2 干预矩阵分类
      ├── (1,1): BFS-高, AFS-高 → "真忠实"
      ├── (1,0): BFS-高, AFS-低 → "必要合理化"
      ├── (0,1): BFS-低, AFS-高 → "冗余计算"
      └── (0,0): BFS-低, AFS-低 → "真不忠实"
```

### Core Mechanism

**Behavioral Faithfulness Score (BFS)**: 对每步 $s_i$:
- $\text{BFS}(s_i) = |P(a^* | \text{CoT}) - P(a^* | \text{CoT} \setminus s_i)|$
- 归一化到 [0, 1]

**Activation Faithfulness Score (AFS)**: 对每步 $s_i$:
- 步骤前后用 answer probe 解码 latent answer distribution
- $\text{AFS}(s_i) = \text{align}(\Delta\text{probe}(s_i), \text{semantic}(s_i))$
- align: 步骤说"因此更像 B"且 probe shift 朝向 B → AFS 高

**2×2 分类**: 以中位数阈值二值化 BFS/AFS，形成四象限。

**Faithfulness Inconsistency Index (FII)**:
- $\text{FII} = 1 - \kappa(\text{BFS}_\text{binary}, \text{AFS}_\text{binary})$
- FII=0 完全一致，FII=1 完全不一致
- Bootstrap CI

**关键检验**: 如果同一构念，四象限应高度不平衡（集中在对角线），FII≈0。如果不同构念，off-diagonal 非空，FII>0，且干预类型预测象限分布。

### 实验设计
- **模型**: Llama-3.1-8B, Qwen-2.5-7B, Mistral-7B-v0.3
- **任务**: GSM8K（算术）, StrategyQA（常识）, FOLIO（逻辑）
- **规模**: 300 实例/任务 × 3 模型 = 2700 实例
- **Probe**: 200 labeled 实例 per-layer linear probe, 选 AUC 最高层, 交叉验证
- **对照**: Matched random baseline; Difficulty stratification

### Modern Primitive Usage
- LLM 作为被测对象，不作为评估器
- 不用 SAE/attribution graphs——线性探针最简单、最被广泛接受

### Failure Modes
- Probe AUC < 0.7 → 切换层或非线性探针做 sensitivity analysis
- 步骤分割歧义 → 3 种策略做 robustness check
- FII ≈ 0 → 合法负面结果（同样可发表）

### Novelty and Elegance Argument
不是"多跑一个指标"，而是 construct-level 的区分。干预矩阵揭示的是结构性分歧，不是性能差异。一篇论文，一个主张（两种忠实性不等价），一个诊断工具（干预矩阵 + FII）。

## Evaluation Sketch
- **验证**: 3 模型 × 3 任务计算 FII，混合效应模型检验系统性
- **关键指标**: FII + 四象限填充比例
- **成功**: FII 显著 > 0，象限分布随任务/难度可预测偏移
- **失败**: FII ≈ 0 → 证明两类方法等价（同样值得发表）

## Resource Estimate
- **规模**: MEDIUM (4-6 person-weeks)
- **计算**: MEDIUM (多 GPU 推理为主)
- **数据**: Available (GSM8K, StrategyQA, FOLIO)
