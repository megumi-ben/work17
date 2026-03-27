# Research Proposal: The Flipping Curve — Dose-Response Dynamics of Context-Parametric Knowledge Conflicts in Large Language Models

## Problem Anchor
- **Bottom-line problem**: 现有知识冲突研究将冲突视为二元现象（有/无），无法回答"需要多少证据才能翻转 LLM 的参数知识？"这一基本定量问题。
- **Must-solve bottleneck**: 缺少将证据"剂量"作为连续变量的受控测量框架——无法预测、比较、或优化冲突解决行为。
- **Non-goals**: (1) 不开发新的推理时干预方法（留给后续工作），(2) 不进行大规模预训练或微调，(3) 不构建通用 benchmark（数据集是手段不是目的）。
- **Constraints**: 使用开源 LLM（Llama-3, Mistral, Qwen-2）；单机 4×A100 或等效；目标 ICML 2026；所有实验需在 6 周内完成。
- **Success condition**: (1) 在多个模型上稳定观察到 sigmoid 型翻转曲线并成功拟合 Hill 方程，(2) illusory truth 测试产出有意义的结果（无论方向），(3) 探针置信度 c 与 ED50 的相关性 ρ > 0.5。

## Skeleton
- **State A**: 审稿人将知识冲突理解为二元现象
- **State B**: 审稿人认识到知识冲突遵循可参数化的剂量-效应曲线，且可从内部状态预测翻转难度
- **Skeleton Path**: 剂量定义与框架 → sigmoid 曲线 + Hill 方程拟合 → illusory truth 测试 → 锚定强度度量与 ED50 预测 → 质量×数量交互分析

## Technical Gap

### 当前方法的失败点
现有知识冲突研究（P01: Xie et al. ICLR 2024; P03: ConflictBank NeurIPS 2024）使用二元设定：给 LLM 一个反事实上下文，观察它是否翻转。这种设定忽略了一个基本维度——**证据数量**。真实 RAG 场景中，检索到的文档数量从 1 到 20+ 不等，每个文档可能重复或矛盾相同的反事实主张。二元设定无法捕捉这种连续变化。

### 为什么朴素修复不够
- "更多文档"：P12（Qiao et al. 2026, DKI）研究了多次更新但聚焦检索偏差而非翻转概率
- "更好证据"：P01 发现 coherent 证据有效，但未将质量和数量解耦
- "更大模型"：规模可能移动翻转阈值但不解释翻转机制

### 最小充分干预
引入**药理学剂量-效应框架**：将证据数量视为"剂量"，翻转概率视为"效应"，用 Hill 方程参数化翻转曲线。这是一个**分析框架**而非方法——它不需要新的训练或架构，只需要精心设计的受控实验。

### 核心技术 Claim
LLM 知识冲突解决遵循 sigmoid 型剂量-效应关系，可用 Hill 方程 P(flip) = d^n / (ED50^n + d^n) 参数化，其中 ED50（半数翻转剂量）可通过模型内部探针从参数锚定强度预测。

## Method Thesis
- **One-sentence thesis**: 我们首次将知识冲突从二元分类问题重新定义为可参数化的剂量-效应问题，用 Hill 方程提取 ED50 和 Hill 系数，并证明 ED50 可从模型内部状态预测。
- **Why smallest adequate intervention**: 无需任何新训练或架构——仅需精心设计的实验和分析框架。
- **Why timely**: 随着 RAG 系统大规模部署，理解证据剂量对 LLM 行为的定量影响变得 operationally critical。

## Contribution Focus
- **Dominant contribution**: 翻转曲线的系统测量 + Hill 方程参数化框架（ED50, Hill 系数作为可解释的诊断指标）
- **Supporting contribution**: (1) Illusory truth effect 测试（verbatim 重复是否有说服力）+ (2) 锚定强度操作性定义（探针置信度预测 ED50）
- **Explicit non-contributions**: 不提出新的干预方法，不构建 benchmark（数据集随论文开源但非主要贡献），不做理论推导（仅经验拟合）。

## Proposed Method

### Complexity Budget
- **Frozen/reused**: 所有 LLM（Llama-3-8B/70B-Instruct, Mistral-7B-Instruct, Qwen-2-7B/72B-Instruct）直接使用，不做任何微调。使用 TransformerLens 做隐藏状态探针。
- **New components**: (1) ConflictDose 数据构造流程，(2) Hill 方程拟合代码，(3) 线性探针训练（单层线性分类器，训练成本 < 1 GPU-hour）。
- **Intentionally excluded**: 不做激活转向实验（留给后续工作），不做理论推导（避免 mathiness 风险）。

### System Overview

```
Wikidata 事实三元组 (1000+)
    ↓ 按关系流行度分层 (high/med/low anchoring)
    ↓ 为每个事实生成反事实证据 (GPT-4o 辅助)
    ↓ 构造剂量梯度 (d = 0,1,2,3,5,10,15,20)
    ↓
┌─────────────────────────────────────────┐
│ Experiment 1: 翻转曲线测量              │
│  对每个 (fact, model, dose) 测量        │
│  P(flip) → 拟合 Hill 方程              │
│  提取 ED50, Hill 系数 n                │
├─────────────────────────────────────────┤
│ Experiment 2: Illusory Truth Test       │
│  d=1,2,5,10,20,50 × 3 条件            │
│  (verbatim / paraphrase / filler)       │
│  测量翻转概率差异                       │
├─────────────────────────────────────────┤
│ Experiment 3: 锚定强度度量              │
│  无上下文时探测隐藏状态 → c ∈ [0,1]    │
│  线性探针预测参数答案的内部置信度       │
│  检验 corr(c, ED50) → 预测翻转难度     │
├─────────────────────────────────────────┤
│ Experiment 4: 质量×数量因子实验          │
│  3 质量水平 × 4 数量水平 = 12 条件      │
│  分析主效应、交互效应、对 Hill 参数影响 │
└─────────────────────────────────────────┘
    ↓
报告：翻转曲线形状、ED50 分布、
illusory truth 效应、c-ED50 相关性、
质量×数量交互
```

### Core Mechanism: ConflictDose 数据构造与翻转曲线测量

**数据构造**:
1. 从 Wikidata 提取 1200 个事实三元组 (subject, relation, object)
2. 用 P15 的三维度量化方法按关系流行度分为 high/medium/low anchoring 三层（各 400 个）
3. 为每个事实，用 GPT-4o 生成 3 个质量水平的反事实证据段落：
   - Low: 简单实体替换（"The capital of France is Berlin"）
   - Medium: 支持性段落（"According to recent geographical surveys..."）
   - High: 带引用和推理链的详细论证
4. 每个质量水平生成 20 个独立的 paraphrase 变体（确保 d=20 时每段都不同）
5. 对 verbatim 条件，直接复制同一段落

**翻转概率测量**:
- 对每个 (fact, model, quality, dose)，构造 prompt: [instruction] + [d 段反事实证据] + [question]
- 生成 5 次（temperature=0.7），统计翻转次数 / 5 = P(flip)
- 对每个 (fact, model, quality)，跨 8 个 dose 水平拟合 Hill 方程：
  P(flip|d) = d^n / (ED50^n + d^n)
  使用 scipy.optimize.curve_fit，初始值 ED50=5, n=2

**Hill 方程参数解读**:
- ED50: 翻转一半事实所需的证据段数——越高说明参数锚定越强
- n (Hill 系数): 曲线陡峭度——越高说明翻转是越"突然"的（类阈值行为 vs 渐变）

### Experiment 2: Illusory Truth Test

对 400 个 high-anchoring 事实（最难翻转），使用 medium-quality 证据：
- **Verbatim**: 同一段落复制 d 次（d = 1,2,5,10,20,50）
- **Paraphrase**: d 个不同表述但语义相同的段落
- **Filler**: d 个与该事实无关的段落（控制上下文长度效应）

关键对比：
- verbatim 是否有非零效应？→ illusory truth effect 的直接测试
- paraphrase 效应是否显著大于 verbatim？→ 信息多样性的价值
- filler 是否有效应？→ 纯上下文长度的混淆效应控制

**长度控制**: 所有条件下总 token 数保持相同（通过 padding 或截断）。

### Experiment 3: 参数锚定强度度量

1. 对每个事实，**不提供任何上下文**，将问题输入模型
2. 提取倒数第 2 层的隐藏状态（参考 P06 的做法）
3. 训练线性探针 (logistic regression)：输入 = 隐藏状态，输出 = 模型是否答对
4. 探针的预测概率 c ∈ [0,1] 作为参数锚定强度的操作性度量
5. 检验 Pearson/Spearman 相关性 corr(c, ED50)

**为什么线性探针而非 softmax 输出**: P06 和 P14 已证明残差流探针在冲突检测上远优于输出层 softmax。

### Experiment 4: 质量×数量因子实验

3 (quality: low/med/high) × 4 (quantity: 1/3/5/10) 完全交叉设计，使用 400 medium-anchoring 事实。
分析：
- 双因素 ANOVA（主效应 + 交互效应）
- 质量如何改变 Hill 参数：ED50 水平移动 vs n 斜率变化

### Failure Modes and Diagnostics
1. **翻转曲线不是 sigmoid**: 如果观察到线性/阶梯/非单调曲线，报告实际形状并讨论对 Hill 方程假设的挑战——这本身是有价值的 negative result。
2. **Hill 方程拟合质量差 (R² < 0.7)**: 尝试 logistic 回归、阶梯函数等替代模型，报告 AIC 比较。
3. **c 与 ED50 无显著相关**: 尝试非线性关系、分层分析（按模型/锚定层级），报告 null result。
4. **Verbatim 重复无效应**: 这本身是重要发现——LLM 不展现 illusory truth effect。

### Novelty and Elegance Argument
- **最近相关工作**: Xie et al. (ICLR 2024) 是最近的，但只有二元设定（一个 coherent evidence vs 无）。我们在 8 个剂量水平上系统测量连续翻转曲线。
- **为什么不是 module pile-up**: 论文贡献的不是新方法或新架构，而是新的**分析框架**（Hill 方程 + ED50）和新的**经验法则**（翻转曲线形状、illusory truth 测试、c-ED50 相关性）。所有组件服务于同一个核心论题："知识冲突是剂量-效应问题"。
- **为什么聚焦**: 四个实验看起来多，但都围绕同一个翻转曲线框架——Exp 1 建立曲线，Exp 2 测试极端条件，Exp 3 预测曲线参数，Exp 4 研究参数调制。

## Evaluation Sketch
- **验证方式**: 对 5+ 模型在 1200 事实上测量翻转曲线，用统计方法验证 sigmoid 形状和 Hill 方程拟合质量。
- **关键指标**: (1) Hill 方程 R² (目标 > 0.85)，(2) c-ED50 Spearman ρ (目标 > 0.5)，(3) verbatim vs paraphrase 效应差异的统计显著性，(4) 质量×数量交互效应的 F 统计量。
- **成功**: sigmoid 曲线被可靠观察，ED50 可被预测，illusory truth 测试产出有意义结果。
- **失败**: 曲线非 sigmoid 且无替代模型拟合良好——但这本身是有价值的发现。

## Resource Estimate
- **Scale**: MEDIUM (4-6 person-weeks)
- **Compute**: MEDIUM (4×A100 或等效，主要用于多模型推理)
- **Data**: Available (Wikidata 公开；GPT-4o API 用于证据生成)
