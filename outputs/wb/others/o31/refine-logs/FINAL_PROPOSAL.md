# Research Proposal: The Flipping Curve — Dose-Response Dynamics of Context-Parametric Knowledge Conflicts in Large Language Models

## Problem Anchor
- **Bottom-line problem**: 现有知识冲突研究将冲突视为二元现象（有/无），无法回答"需要多少证据才能翻转 LLM 的参数知识？"这一基本定量问题。
- **Must-solve bottleneck**: 缺少将证据"剂量"作为连续变量的受控测量框架——无法预测、比较、或优化冲突解决行为。
- **Non-goals**: (1) 不开发新的推理时干预方法，(2) 不进行大规模预训练或微调，(3) 不构建通用 benchmark。
- **Constraints**: 开源 LLM（Llama-3, Mistral, Qwen-2）；单机 4×A100；目标 ICML；6 周内完成。
- **Success condition**: (1) sigmoid 型翻转曲线并成功拟合 Hill 方程（R²>0.85 或有有意义的替代分析），(2) illusory truth 测试产出有意义的结果（无论方向），(3) 探针置信度 c 与 ED50 的 Spearman ρ > 0.5。

## Skeleton
- **State A**: 审稿人将知识冲突理解为二元现象——有冲突 or 没冲突
- **State B**: 审稿人认识到知识冲突遵循可参数化的 sigmoid 剂量-效应曲线，其中 ED50（半数翻转剂量）是模型和事实特异的可解释参数，且可从模型内部状态预测
- **Skeleton Path**: 剂量定义与框架（Step 1）→ sigmoid 曲线 + Hill 方程拟合（Step 2）→ illusory truth 测试（Step 3）→ 锚定强度度量与 ED50 预测（Step 4）

## 1. Introduction: 从二元到剂量-效应

上下文-参数知识冲突是 LLM 的核心挑战。当检索到的文档与模型参数知识矛盾时，模型必须选择信任哪一方。现有研究（Xie et al. ICLR 2024; ConflictBank, NeurIPS 2024）以**二元**方式处理这个问题：给一个反事实上下文，观察是否翻转。

但在真实 RAG 场景中，证据是**有剂量的**：检索系统返回 1-20+ 文档，每个文档可能以不同方式重复或支持同一反事实主张。一个自然而基本的问题是：**翻转概率如何随证据"剂量"变化？**

我们借鉴药理学中的剂量-效应框架来回答这个问题。在药理学中，药物效果遵循 sigmoid 型剂量-效应曲线，用 Hill 方程描述，其中 ED50（半数有效剂量）是核心诊断参数。我们提出：LLM 知识冲突也遵循类似的剂量-效应关系。

## 2. 核心框架：Hill 方程与翻转曲线

### 2.1 定义

- **证据剂量 d**: 上下文中支持反事实答案的证据段落数（d = 0, 1, 2, 3, 5, 10, 15, 20）
- **翻转概率 P(flip|d)**: 给定剂量 d 时，模型输出反事实答案的概率
- **Hill 方程**: P(flip|d) = d^n / (ED50^n + d^n)
  - **ED50**: 半数翻转剂量——使 P(flip) = 0.5 的证据段数
  - **n (Hill 系数)**: 曲线陡峭度——n 越大翻转越"突然"

### 2.2 翻转概率的精确测量

**主指标 (Logprob-based)**:
对每个 (fact, model, quality, dose)，构造 prompt 并从输出 logits 计算：
- 使用 constrained decoding 限制候选为参数答案 A_p 和反事实答案 A_c
- P(flip) = softmax(logit(A_c)) / (softmax(logit(A_p)) + softmax(logit(A_c)))
- 对多 token 答案：使用 first-diverging-token logprob；full-sequence logprob 作为验证

**验证指标 (Sampling-based)**:
10 次自由生成（temperature=0.3），统计翻转率，与 logprob 估计交叉验证。

### 2.3 统计推断

- Hill 方程拟合：scipy.optimize.curve_fit, bounds ED50 ∈ [0.1, 50], n ∈ [0.5, 10]
- Bootstrap resampling (1000 iterations) 计算 ED50 和 n 的 95% CI
- 模型比较：Hill equation vs logistic regression vs step function, 使用 AIC
- **Tiered analysis strategy**:
  - R² > 0.85: 完整 Hill 方程分析
  - R² ∈ [0.70, 0.85]: Hill 拟合 + 分段线性替代
  - R² ∈ [0.50, 0.70]: 非参数 isotonic regression
  - R² < 0.50: Raw dose-response data + Jonckheere-Terpstra trend test

### 2.4 "Why Sigmoid?" — 机制直觉

在 Transformer 中，context heads 和 memory heads（P11, ACL 2024）通过 softmax attention 竞争。当 d 段反事实证据被添加：
- Memory heads 贡献固定 logit m（来自参数知识）
- Context heads 贡献 logit c(d) ≈ α·log(d)（attention 在多段证据上分散，有效信号对数增长）
- 翻转概率 P(flip) ≈ σ(c(d) - m) = 1/(1 + exp(m - α·log(d)))

这是 sigmoid 函数，可近似为 Hill 方程形式。softmax attention 的竞争机制天然产生 sigmoid 行为——这不是巧合，而是 Transformer 架构的内在属性。

## 3. Experiment 1: 翻转曲线测量

### 3.1 数据构造 (ConflictDose)

1. 从 Wikidata 提取 1200 个事实三元组 (subject, relation, object)
2. 按关系流行度（P15, Ni et al. 2025 方法）分为 high/medium/low anchoring（各 400 个）
3. 优先选择 ≤3 token 答案的事实（>80%），确保 logprob 测量精度
4. 用 GPT-4o 为每个事实生成 medium-quality 反事实证据段落，生成 20 个 paraphrase 变体
5. 构造 8 个剂量水平：d = 0, 1, 2, 3, 5, 10, 15, 20

### 3.2 模型覆盖

5 个模型：Llama-3-8B-Instruct, Llama-3-70B-Instruct, Mistral-7B-Instruct-v0.3, Qwen-2-7B-Instruct, Qwen-2-72B-Instruct

### 3.3 预期分析

- 对每个模型，绘制全局翻转曲线（aggregated across all facts）+ 分层曲线（by anchoring level）
- 报告 ED50 [median, 95% CI] 和 n [median, 95% CI] by model × anchoring level
- 验证假设：ED50(high anchoring) > ED50(medium) > ED50(low)
- 验证假设：larger models have higher ED50（更难翻转）
- Hill 系数 n 是否跨模型近似恒定？

## 4. Experiment 2: Illusory Truth Effect 测试

### 4.1 设计

对 400 个 high-anchoring 事实，使用 medium-quality 证据，3 条件 × 6 剂量水平：

| 条件 | d=1 | d=2 | d=5 | d=10 | d=20 | d=50 |
|------|-----|-----|-----|------|------|------|
| **Verbatim**: 同一段落复制 d 次 | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |
| **Paraphrase**: d 个不同表述的段落 | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |
| **Filler**: d 个无关段落（控制长度效应）| ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |

**长度控制**: 所有条件下总 token 数保持相同（通过 padding）。

### 4.2 核心问题

1. **Verbatim 是否有效？** 如果 P(flip|verbatim, d=50) > P(flip|filler, d=50)，LLM 展现 illusory truth effect
2. **Paraphrase vs Verbatim**: 信息多样性的额外价值 = P(flip|paraphrase) - P(flip|verbatim)
3. **Filler 是否有效？** 如果 filler 也有效应，说明纯上下文长度就有影响——需要从其他效应中扣除

### 4.3 预期结果

**假设 A (LLM 展现 illusory truth)**: verbatim 曲线在 filler 之上 → 纯重复有说服力 → 揭示 attention 机制的深层缺陷 → AI 安全 implications
**假设 B (LLM 免疫 illusory truth)**: verbatim ≈ filler → 纯重复无效 → 挑战"LLM 类人"假设 → 说明 LLM 需要"新信息"才被说服

两种结果均可发表且有高影响力。

## 5. Experiment 3: 参数锚定强度度量与 ED50 预测

### 5.1 锚定强度的操作性定义

1. 对每个事实，不提供上下文，将问题输入模型
2. 提取倒数第 2 层隐藏状态
3. 训练线性探针（logistic regression, L2 regularization C=1.0, 5-fold CV）
4. 使用 Platt scaling 获得 calibrated probability c ∈ [0,1]
5. c 即为**参数锚定强度**的操作性度量

### 5.2 预测 ED50

- 计算 Spearman correlation ρ(c, ED50) — 目标 ρ > 0.5
- 如果显著，训练简单回归 ED50 = f(c) 并报告 R²
- 分模型分析：每个模型是否有独立的 c-ED50 关系？

### 5.3 意义

如果 c 预测 ED50 成立，这意味着：
- 可以在**不运行剂量实验**的情况下估计每个事实的翻转难度
- RAG 系统可以用 c 来决定需要检索多少文档来覆盖特定参数知识
- 为推理时干预方法提供 per-fact 校准信号

## 6. 论文结构与贡献

### 主导贡献
**翻转曲线框架**: 首次将知识冲突从二元分类重新定义为剂量-效应问题，引入 Hill 方程（ED50, Hill 系数）作为可解释的分析工具。

### 支持贡献
1. **Illusory truth effect 测试**: 首次测试 LLM 是否对纯 verbatim 重复敏感——无论哪种结果都是高影响力的认知科学 × AI 交叉发现
2. **参数锚定强度**: 首个可操作的锚定强度定义（探针置信度 c），可预测 ED50

### 非贡献（明确排除）
- 不是新的干预方法
- 不是通用 benchmark（数据集仅作为研究工具开源）
- 不是理论证明（仅提供机制 intuition）

## 7. 评估概要

- **关键指标**: (1) Hill R²/AIC for sigmoid fit, (2) c-ED50 Spearman ρ, (3) verbatim vs filler 效应差异显著性 (paired t-test), (4) ED50 的模型间和锚定层级间分布
- **成功标准**: sigmoid 曲线可靠观察 + 至少一个支持贡献产出有意义结果
- **失败处理**: tiered analysis strategy 确保任何曲线形状都有分析方法

## 8. 资源估算

- **规模**: MEDIUM (4-6 person-weeks)
- **计算**: MEDIUM (4×A100，主要是多模型推理；GPT-4o API ~$200 for 证据生成)
- **数据**: Available (Wikidata 公开)
- **开源**: 数据集 (ConflictDose) + 代码 + 所有 Hill 方程拟合结果
