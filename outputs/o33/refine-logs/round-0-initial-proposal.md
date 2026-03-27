# Research Proposal: SchemaSpread — 语义等价 Schema 扰动如何破坏 LLM Tool Calling

## Problem Anchor

- **Bottom-line problem**: LLM tool-calling 的准确率受 tool schema 表面形式（参数名、字段顺序、描述措辞）的影响程度完全未知，但每个 tool-calling 部署都隐含地假设了 schema 表面形式不影响行为。
- **Must-solve bottleneck**: 缺少一个受控的因子实验框架，能够隔离并量化三种语义等价 schema 扰动维度（参数名重命名、字段重排、描述改写）各自的独立效应。
- **Non-goals**: (1) 不训练或微调任何模型 (2) 不提出新的 tool-calling 方法 (3) 不做安全性/对抗性攻击研究
- **Constraints**: 纯推理评估，零 GPU 训练；所有实验通过 API 调用完成；目标 ICML
- **Success condition**: (1) 发布 SchemaSpread-Bench (2) 绘制三维扰动误差曲线 (3) 提出 SIS 指标并证明区分度 (4) 发现至少一个非显然的定量规律

## Skeleton

- **State A**: Schema 格式无关紧要，benchmark 用固定 schema，模型对等价变体鲁棒。
- **State B**: Schema 表面形式是被忽视的关键变量，不同维度有差异化影响，SIS 是必要的评估补充。
- **Skeleton Path**: (1) Schema 表面形式是被忽视的自由度 → (2) 因子实验隔离各维度 → (3) 效应呈非平凡结构 → (4) SIS 指标 → (5) 实用设计准则

## Technical Gap

当前 tool-calling 评估体系（BFCL, ACEBench, MCP-Bench）使用固定 schema 评测模型能力，隐含假设 schema 表面形式不影响结果。但三条证据线索暗示这个假设是错误的：

1. **Prompt 格式敏感性**: Sclar et al. (ICLR 2024) 证明 LLM 对 NL prompt 格式变化有最高 76pp 的敏感性。Tool schema 是一种结构化 prompt，没有理由认为它免疫于这种敏感性。
2. **Tool description 操纵**: Faghih et al. (EMNLP 2025) 发现 description 编辑使工具使用率变化 10x。但他们没有将扰动维度隔离。
3. **Schema robustness 在其他领域已被证伪**: SGD-X (AAAI 2022) 在对话 schema 上、Dr.Spider (NeurIPS 2023) 在 NL2SQL schema 上都证明了模型对等价 schema 变体泛化能力差。但这些方法论从未迁移到 tool calling。

**Naive fix 不够**: 简单地扩大 SFT 数据中的 schema 变体覆盖无法解决问题，因为变体空间是组合爆炸的（N 个参数名 × N! 种排列 × 无穷种描述改写）。需要的是首先理解哪些维度的影响最大，才能有针对性地改进。

## Method Thesis

- **One-sentence thesis**: 我们提出 SchemaSpread，一个受控因子实验框架，首次隔离了三种语义等价 tool schema 扰动维度（参数名重命名、字段重排、描述改写）的独立效应，并通过 Schema Invariance Score (SIS) 指标和连续剂量-响应曲线揭示了 LLM tool-calling 中此前未被记录的非平凡敏感性结构。
- **Why smallest adequate intervention**: 不需要新模型、新训练方法——只需要一个精心设计的测量框架就能回答 "schema 格式到底重不重要" 这个基础问题。
- **Why timely**: Tool-calling 已成为 LLM 的核心能力（MCP 协议广泛采用），但 schema 设计仍靠直觉和惯例。一个系统化的敏感性测量此刻比任何时候都更紧迫。

## Contribution Focus

- **Dominant contribution**: SchemaSpread 因子实验框架 + 三维扰动的定量敏感性分析（含剂量-响应曲线和位置偏差）
- **Supporting contribution**: Schema Invariance Score (SIS) 指标 + SchemaSpread-Bench benchmark
- **Explicit non-contributions**: 不提出新的 tool-calling 模型或训练方法；不做对抗性攻击

## Proposed Method

### Complexity Budget

- **Frozen / reused**: BFCL benchmark 的 200+ 工具定义和评估框架（AST matching + execution verification）；现有 LLM API（GPT-4o/5, Claude, Gemini, Llama, Qwen）
- **New components**: (1) 语义等价 schema 变体生成器 (2) SIS 指标计算 (3) 剂量-响应曲线拟合 + 相变检测
- **Tempting additions not used**: 模型微调实验；对抗性搜索（留给 follow-up）；跨语言 schema 扰动

### System Overview

```
原始 Schema (BFCL)
    │
    ├──► 变体生成器 ──► Schema Variants Pool
    │     ├─ Naming Transform: camelCase ↔ snake_case ↔ PascalCase ↔ synonym
    │     ├─ Ordering Transform: original ↔ alphabetical ↔ reverse ↔ random(seed)
    │     └─ Description Transform: GPT-paraphrase × 3 levels (controlled by BERTScore)
    │
    ├──► 因子实验引擎
    │     ├─ 全因子: 4 naming × 4 ordering × 3 description = 48 条件
    │     ├─ 剂量-响应: 每维度 10 强度级别 = 30 条件
    │     └─ 位置偏差: 5+ 参数工具，目标参数 × 5 位置 = 25 条件
    │
    ├──► 评估模块
    │     ├─ AST matching (from BFCL)
    │     ├─ Execution verification (from BFCL)
    │     └─ 参数级别 F1 (per-parameter accuracy)
    │
    └──► 分析模块
          ├─ 主效应 + 交互效应 (ANOVA)
          ├─ SIS 计算: SIS = 1 - CV(accuracy | variants)
          ├─ 剂量-响应曲线拟合 + breakpoint regression
          └─ 位置偏差 U-curve test
```

### Core Mechanism: Schema Variant Generator

**输入**: 原始 JSON tool schema（包含函数名、参数名、参数类型、描述）
**输出**: K 个语义等价的 schema 变体

**三种变换操作**:

1. **Naming Transform (N)**:
   - `N1`: 原始名称（baseline）
   - `N2`: camelCase → snake_case（或反向）
   - `N3`: 同义词替换（使用 WordNet + GPT 验证语义等价性）
   - `N4`: 缩写/展开（如 `msg` ↔ `message`, `num` ↔ `number`）
   - 剂量控制: 重命名比例 r ∈ {0, 0.2, 0.4, 0.6, 0.8, 1.0}

2. **Ordering Transform (O)**:
   - `O1`: 原始顺序（baseline）
   - `O2`: 字母序
   - `O3`: 逆序
   - `O4`: 随机排列（固定 seed 确保可复现）
   - 剂量控制: Kendall tau 距离 τ ∈ {0, 0.2, 0.4, 0.6, 0.8, 1.0}

3. **Description Transform (D)**:
   - `D1`: 原始描述（baseline）
   - `D2`: 轻度改写（BERTScore ≥ 0.90，保留关键词）
   - `D3`: 中度改写（BERTScore ∈ [0.80, 0.90)，替换同义词和句式）
   - 剂量控制: 描述变化度 δ = 1 - BERTScore ∈ {0, 0.05, 0.10, 0.15, 0.20, 0.25}

**语义等价验证**: 每条改写由 GPT-4o 生成 + BERTScore 过滤 + 50 条人工抽样验证（预计 95%+ 一致率）。

### SIS 指标

**定义**: 对于模型 M 和工具 t，给定 K 个语义等价 schema 变体 {s₁, ..., sₖ}：

```
SIS(M, t) = 1 - CV(Acc(M, t, sᵢ)) = 1 - σ(Acc) / μ(Acc)
```

其中 CV 是变异系数（coefficient of variation）。

**性质**:
- SIS = 1: 完全不变（所有变体准确率相同）
- SIS → 0: 极度敏感（准确率方差大）
- SIS 隔离了 schema 敏感性与任务难度：即使 μ(Acc) 很低（任务难），只要 σ(Acc) 小，SIS 仍然高

**聚合**: 
- 工具级: SIS(M, t)
- 维度级: SIS_N(M), SIS_O(M), SIS_D(M)（仅在单维度变体上计算）
- 模型级: SIS(M) = mean_t(SIS(M, t))

### 位置偏差分析

对于参数数量 ≥ 5 的工具定义（BFCL 中约 40%）：
- 固定一个目标参数 p
- 系统地将 p 放在 schema 中的不同位置（1st, 2nd, ..., last）
- 测量 p 的填充准确率 vs 位置
- 拟合 U 型曲线（如果存在 "lost-in-the-middle" 效应）或线性/无效应

### 剂量-响应曲线与相变检测

对于每个扰动维度：
- 定义连续强度变量（重命名比例 r、Kendall tau τ、描述变化度 δ）
- 在 6-10 个强度级别上测量 FC 准确率
- 拟合 logistic/sigmoid 曲线
- 使用 breakpoint regression (segmented regression) 检测相变点
- 如果存在相变: 报告临界阈值（如 "重命名超过 60% 的参数后准确率骤降"）

### 理论分析框架

为满足 ICML R3（理论审稿人）的期望，我们提出以下理论分析：

1. **Attention 归因分析**: 对于开源模型（Llama, Qwen），提取 tool schema token 的 attention weights。测量不同 schema 区域（参数名 vs 描述 vs 类型标注）的 attention 占比。假说: 模型对描述区域的 attention 最高，因此描述改写的影响最大。

2. **Token 分布散度与误差的关联**: 计算原始 schema 与变体 schema 的 token-level KL 散度。绘制 KL(original, variant) vs ΔAccuracy 的散点图。如果存在线性关系，这提供了一个简单的理论框架："token 分布变化量直接预测准确率下降"。

3. **Schema 编码的有效信息量**: 使用 probing 实验测量模型内部表示中保留了多少 schema 结构信息。对比: 改名后 probing 准确率是否下降？如果是，说明模型的 schema 理解是"浅层"的（依赖表面 token 而非结构语义）。

### Failure Modes and Diagnostics

- **语义等价验证失败**: BERTScore 阈值可能不够严格。对策: 人工验证 + 多阈值 sensitivity analysis。
- **结果不够 dramatic**: 如果模型对 schema 扰动高度鲁棒。对策: 这本身是一个关于 SFT 泛化的重要正面发现，重新框架为 "LLMs have achieved schema invariance through tool-use SFT"。
- **BFCL schema 已被训练数据覆盖**: 模型可能在训练中见过 BFCL 的 schema。对策: 额外使用 FuncBenchGen 的合成 schema（设计为无数据泄漏）进行验证。

### Novelty and Elegance Argument

- **最接近工作**: SGD-X (AAAI 2022) — 为对话 schema 创建语义等价变体并测量敏感性
- **精确差异**: (1) 领域迁移: 对话系统 → tool calling (2) 因子隔离: SGD-X 不区分扰动维度，SchemaSpread 做全因子分析 (3) 连续测量: SGD-X 是二值比较（原始 vs 变体），SchemaSpread 绘制连续剂量-响应曲线 (4) 标准化指标: SIS 提供了 SGD-X 缺少的可复用评估维度
- **为什么这是聚焦的贡献**: 一个实验框架 + 一个指标 + 一组发现 = 一篇完整的论文。不需要新模型、新训练方法。

## Evaluation Sketch

- **验证方式**: 在 6+ 模型（GPT-4o, GPT-5, Claude Sonnet/Opus, Gemini, Llama-3-70B, Qwen2.5-72B）上执行全因子实验 + 剂量-响应 + 位置偏差测试。
- **关键指标**: (1) 各扰动维度的 ΔAccuracy (2) SIS 的跨模型区分度 (3) 剂量-响应曲线的形状（线性 vs 相变） (4) 位置偏差的 U 型程度
- **成功标志**: (1) 至少一个扰动维度导致 ≥ 10pp 准确率下降 (2) SIS 在模型间有显著差异 (3) 剂量-响应曲线非线性（相变或 sigmoid）
- **失败标志**: 所有维度的影响 < 3pp（结果不 dramatic）——但这仍可发表为 "LLMs 已达到 schema 不变性" 的正面发现

## Resource Estimate

- **Scale**: MEDIUM (4-6 person-weeks)
- **Compute**: LOW — 纯 API 调用。估计 ~50,000 次推理调用（200 工具 × 48 条件 × 约 5 模型），API 成本 ~$500-1000
- **Data**: Available — BFCL 已公开，FuncBenchGen 已公开
