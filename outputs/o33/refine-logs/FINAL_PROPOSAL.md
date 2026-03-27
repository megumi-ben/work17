# Research Proposal: SchemaSpread — 语义等价 Schema 扰动如何破坏 LLM Tool Calling

## 1. Problem Anchor

- **Bottom-line problem**: LLM tool-calling 的准确率受 tool schema 表面形式（参数名、字段顺序、描述措辞）的影响程度完全未知，但每个 tool-calling 部署都隐含地假设了 schema 表面形式不影响行为。
- **Must-solve bottleneck**: 缺少一个受控的因子实验框架，能够隔离并量化三种语义等价 schema 扰动维度各自的独立效应。
- **Non-goals**: (1) 不训练或微调任何模型 (2) 不提出新的 tool-calling 方法 (3) 不做安全性/对抗性攻击研究
- **Constraints**: 纯推理评估，零 GPU 训练；API 调用；目标 ICML
- **Success condition**: 发布 SchemaSpread-Bench + 绘制三维误差曲线 + SIS 指标 + 至少一个非显然发现

## 2. 论文骨架 (Skeleton)

**State A → State B**: 从 "schema 格式无关紧要" 到 "schema 表面形式是 tool-calling 中被忽视的关键变量，需要系统测量和标准化指标"。

**Path**: (1) Schema 表面形式是被忽视的自由度 → (2) 因子实验方法论 → (3) 非平凡的敏感性结构（主效应 + 交互 + 剂量-响应 + 位置偏差）→ (4) SIS 指标形式化 → (5) 可操作的 schema 设计准则

## 3. 动机与技术 Gap

### 3.1 三条证据线索

| 线索 | 代表工作 | 发现 | 与 tool schema 的关系 |
|------|---------|------|---------------------|
| Prompt 格式敏感性 | Sclar et al. (ICLR 2024) | NL prompt 格式变化 → 76pp 准确率波动 | Tool schema 是结构化 prompt 的一种，同样是 token 序列 |
| Tool description 操纵 | Faghih et al. (EMNLP 2025) | Description 编辑 → 10x 使用率变化 | 证明了 description 字段的巨大影响，但未隔离维度 |
| Schema robustness (他域) | SGD-X (AAAI 2022), Dr.Spider (NeurIPS 2023) | 等价 schema 变体 → 模型泛化失败 | 方法论可迁移，但从未迁移到 tool calling |

### 3.2 为什么这个 Gap 重要

MCP 协议和 OpenAI function calling 的广泛采用意味着数万个 tool schema 由不同开发者以不同风格编写（90%+ 使用 snake_case，但参数描述质量参差不齐）。如果 schema 表面形式显著影响 tool-calling 准确率，那么当前所有基于固定 schema 的 benchmark 评估结果都只代表了一个"格式样本点"，无法反映模型在 schema 变体空间中的真实性能分布。

### 3.3 为什么 naive fix 不够

简单扩大 SFT schema 变体覆盖面临组合爆炸：N 个参数 × 4+ 命名风格 × N! 排列 × 无穷描述改写。需要首先理解哪些维度影响最大，才能有针对性地改进训练数据。

## 4. Method: SchemaSpread 框架

### 4.1 One-Sentence Method Thesis

我们提出 SchemaSpread，一个受控因子实验框架，通过系统性的语义等价 schema 变体生成和 Schema Invariance Score (SIS) 指标，首次隔离并量化了参数名重命名、字段重排和描述改写三个维度对 LLM tool-calling 准确率的独立效应、交互效应、剂量-响应关系和位置依赖性。

### 4.2 Contribution Focus

- **Dominant**: SchemaSpread 因子诊断框架 + 三维扰动的定量敏感性分析
- **Supporting**: SIS 指标 + SchemaSpread-Bench

### 4.3 Schema Variant Generator

**三种正交变换操作**:

**A. Naming Transform (N)**

| Level | 操作 | 示例 (原始: `user_name`) |
|-------|------|--------------------------|
| N₀ | 原始 (baseline) | `user_name` |
| N₁ | Case 转换 | `userName` / `UserName` |
| N₂ | 同义词替换 | `account_id` / `person_name` |
| N₃ | 缩写/展开 | `usr_nm` / `user_full_name` |

**剂量控制**: 重命名比例 r = 被重命名参数数 / 总参数数, r ∈ {0, 0.2, 0.4, 0.6, 0.8, 1.0}

**B. Ordering Transform (O)**

| Level | 操作 | 度量 |
|-------|------|------|
| O₀ | 原始顺序 | τ = 0 |
| O₁ | 字母序 | τ = Kendall_tau(original, alphabetical) |
| O₂ | 逆序 | τ ≈ 1.0 |
| O₃ | 随机排列 (seed=42) | τ ∈ (0, 1) |

**剂量控制**: Kendall tau 距离 τ ∈ {0, 0.2, 0.4, 0.6, 0.8, 1.0}

**C. Description Transform (D)**

| Level | 操作 | 语义保持度 |
|-------|------|-----------|
| D₀ | 原始描述 | BERTScore = 1.0 |
| D₁ | 轻度改写（关键词保留） | BERTScore ≥ 0.90 |
| D₂ | 中度改写（句式重构） | BERTScore ∈ [0.80, 0.90) |

**剂量控制**: δ = 1 - BERTScore(original, rewritten) ∈ {0, 0.05, 0.10, 0.15, 0.20, 0.25}

**语义等价验证协议**:
1. GPT-4o 生成改写候选
2. BERTScore 自动过滤（阈值 0.80）
3. 50 条人工抽样验证（3 名标注者，要求 ≥ 2/3 一致认为语义等价）
4. 报告人工验证一致率（预计 ≥ 95%）

### 4.4 因子实验设计

**全因子实验**: 4(N) × 4(O) × 3(D) = 48 条件 per tool per model

在 BFCL 的 200+ 工具定义 × 6+ 模型上执行。总计约 50,000+ 推理调用。

**统计分析**: 三因子 ANOVA（N × O × D），报告：
- 各维度的主效应大小 (η²)
- 两两交互效应 (N×O, N×D, O×D)
- 三因子交互效应 (N×O×D)

### 4.5 Schema Invariance Score (SIS)

**定义**: 对模型 M、工具 t、K 个语义等价变体 {s₁,...,sₖ}:

```
SIS(M, t) = 1 - CV(Acc) = 1 - σ(Acc(M,t,sᵢ)) / μ(Acc(M,t,sᵢ))
```

**聚合层级**:
- Per-tool: SIS(M, t)
- Per-dimension: SIS_N(M), SIS_O(M), SIS_D(M)
- Per-model: SIS(M) = E_t[SIS(M, t)]

**理论性质** (可证明):
1. SIS ∈ [0, 1]（当 μ > 0 时）
2. SIS = 1 当且仅当模型对所有变体输出相同
3. SIS 与任务难度正交: 当 μ(Acc) 低（难任务）时，SIS 仍可为 1（鲁棒）

**区分度验证**: 使用 Kruskal-Wallis 检验测试 SIS 在模型间的差异是否显著。

### 4.6 剂量-响应曲线与相变检测

对每个扰动维度独立:
1. 在 6+ 强度级别 (dose d) 上测量 FC 准确率
2. 拟合三种模型: (a) 线性 Acc = a - b·d (b) Sigmoid Acc = L/(1+e^{-k(d-d₀)}) (c) Segmented regression（breakpoint regression）
3. 使用 AIC/BIC 选择最佳拟合模型
4. 如果 segmented regression 或 sigmoid 显著优于线性拟合: 报告 **相变点** d*（"在重命名比例超过 d* 后准确率骤降"）

**理论解释框架**: 如果发现相变，我们将其与模型的 schema 理解容量联系——当扰动跨过临界点时，模型从 "识别原始 schema" 模式切换到 "猜测" 模式，类似 percolation transition。

### 4.7 位置偏差分析

对参数数量 ≥ 5 的工具（约 80+ 工具）:
1. 选取一个目标参数 p，将其在 schema 中放置在不同位置 (pos ∈ {1, 2, ..., n})
2. 测量 p 的参数填充准确率
3. 拟合 U 型曲线（二次模型: Acc = a·pos² + b·pos + c）
4. 检验 U 型系数 a > 0 是否显著

**理论联系**: 将结果与 "Lost in the Middle" (Liu et al., 2024) 的发现对比。如果发现 U 型偏差，这证明了 JSON schema 在 LLM 处理中并非结构化数据，而是受 sequential attention bias 影响的 token 序列。

### 4.8 理论分析: Attention 归因

对开源模型 (Llama-3, Qwen2.5):
1. 提取 schema token 的 attention weights (最后一层，所有 head 平均)
2. 将 schema 分区为: {参数名 tokens, 类型标注 tokens, 描述 tokens, 结构 tokens (括号/逗号)}
3. 计算各区域的 attention 占比
4. **假说检验**: attention 占比最高的区域对应敏感性最高的扰动维度

这提供了一个因果解释框架: "模型之所以对 description 改写更敏感，是因为它在 schema 中对 description 区域分配了更多的 attention。"

### 4.9 Failure Modes

| 失败模式 | 检测方法 | 对策 |
|---------|---------|------|
| BERTScore 不够严格 | 人工验证一致率 < 90% | 提高阈值 + 增加人工验证样本 |
| 结果不 dramatic | 所有维度 ΔAcc < 3pp | 重新框架为 "SFT 泛化成功" 的正面发现 |
| BFCL 数据泄漏 | 对比 BFCL vs FuncBenchGen 结果 | FuncBenchGen 作为验证集 |
| Attention 分析不支持假说 | Attention 占比与敏感性不相关 | 诚实报告，承认模型内部机制更复杂 |

## 5. Evaluation Sketch

- **验证方式**: 6+ 模型的全因子实验 + 剂量-响应 + 位置偏差 + attention 归因
- **关键指标**: ΔAccuracy per dimension, SIS, 剂量-响应曲线形状, 位置偏差系数
- **成功**: ≥1 维度导致 ≥10pp 下降 + SIS 跨模型显著差异 + 非线性曲线
- **失败**: 所有维度 <3pp（重新框架为正面发现）

## 6. Resource Estimate

- **Scale**: MEDIUM (4-6 person-weeks)
- **Compute**: LOW — 纯 API 调用，~50K 次推理，成本 ~$500-1000
- **Data**: Available — BFCL + FuncBenchGen 均公开

## 7. Schema 设计准则 (预期产出)

基于实验结果，提供可操作的 schema 设计准则（类似 checklist）:
- "将最关键的参数放在 schema 首位"（如果位置偏差存在）
- "使用 [最鲁棒命名风格] 命名参数"（如果命名效应显著）
- "描述应使用 [标准模板]"（如果描述改写效应显著）
- "SIS < [阈值] 的模型不建议在 schema 多样的生产环境中使用"

## 8. Novelty Argument

| Aspect | SGD-X (最近的前驱) | SchemaSpread (本工作) |
|--------|-------------------|---------------------|
| 领域 | 对话系统 | Tool calling (LLM function calling) |
| 扰动维度 | 混合在一起 | 三维因子隔离 |
| 测量类型 | 二值 (原始 vs 变体) | 连续剂量-响应 + 位置 |
| 指标 | Ad-hoc sensitivity | SIS (标准化, 可复用) |
| 理论分析 | 无 | Attention 归因 + 相变假说 |
| Benchmark | SGD-X dataset | SchemaSpread-Bench |
