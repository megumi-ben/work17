# Round 2 Refinement

## Problem Anchor
[不变]

## Anchor Check
- 锚点保持: 是
- 拒绝的建议: 无

## Top-2 Issues Diagnosed

### Issue 1: 分析单元不一致
- 读者体验: gain(c) 定义在 condition 级别，但模型包含 reasoning-type 交互项——这在逻辑上要求分析单元是 (condition × type)
- 敌意审稿人: "你的 sign(gain) 在 gain 接近零时不稳定。一个条件下的 50 个实例分裂为 26 对 24 就被标记为 positive？"
- 结构影响: Skeleton Step 4 的统计基础不牢

### Issue 2: 验证协议冗余
- 读者体验: 80/20 split + 5-fold CV + 2 迁移测试 = 4 层验证，超出必要
- 敌意审稿人: "这是过度工程化的验证。哪个是核心结果？"
- 结构影响: 论文焦点分散

## Changes Made

### 1. 重定义分析单元为 cell = (V, D, O, type, model)
- 分层聚合: 按 reasoning type 分层，每 cell 50 实例 → 按类型约 12-15 实例
- 连续目标: 主目标为 gain(cell) ∈ [-1, 1]（连续值），sign accuracy 作为次要报告指标
- 近零过滤: 对 bootstrap 95% CI 包含零的 cell 标记为 "indeterminate"，不参与 sign accuracy 计算

### 2. 精简验证协议
- 核心: 5-fold CV on cells（足以评估预测性能）
- 迁移: HotpotQA→MuSiQue 作为主要亮点（比 benchmark 堆砌更有说服力）
- 去掉: 80/20 split（与 5-fold CV 冗余）

## Revised Proposal (Final)

# Interference Phase Diagrams: Predicting When Retrieval Hurts Multi-Hop Reasoning

## Problem Anchor
- 底线问题: RAG 在多跳推理中何时帮助/伤害，缺乏可预测的统一框架
- 必须解决: 干扰研究碎片化（长度/位置/语义各自研究），无联合预测
- 非目标: 不提新 RAG 方法；不刷 SOTA；不声称覆盖检索覆盖率
- 约束: 公开 benchmark, inference-only, ~200 GPU-hours + ~$800 API
- 成功条件: (1) 连续 gain 预测的 R² > 0.3 且 sign accuracy > 70%；(2) reasoning-type 交互项 p < 0.05；(3) 跨数据集迁移 sign accuracy > 60%

## Method Thesis
Conditional on evidence availability, retrieval-induced context interference in multi-hop reasoning can be predicted from a low-dimensional control space (V, D, O), and the interference boundary is modulated by reasoning type.

## Contribution Focus
- 主要贡献: 低维条件干扰预测框架——首次统一 volume/position/semantic 三类干扰为可预测空间
- 辅助贡献: 推理类型作为干扰调节变量的发现
- 非贡献: 不命名新模块；不提出新方法；不覆盖检索质量轴

## Method

### 三轴操作化
1. **V (Evidence Volume)**: 上下文总文档数。Gold evidence 固定包含；额外文档从 Contriever top-100 候选中随机采样。V ∈ [2, 20] 连续采样。
2. **D (Positional Dispersion)**: gold evidence 段落位置的归一化标准差 ∈ [0, 1]。D=0 为 gold 紧邻排列在上下文开头；D=1 为均匀分散。通过控制 gold 段落的插入位置实现（±0.05 容差）。
3. **O (Semantic Overlap)**: 干扰文档与 gold evidence 的平均 cosine similarity (Contriever embeddings) ∈ [0.1, 0.9]。通过从 Contriever 候选池中按 similarity band 筛选实现，使用检索器产生的真实 hard negatives。

### 采样与测量
- **空间采样**: Latin Hypercube Sampling 在 (V, D, O) 三维连续空间中采样 N=200 个条件点
- **分析单元 (cell)**: cell = (condition_point, reasoning_type, model)。每个 condition point 的实例按推理类型分层。
- **实例采样**: 每 cell 约 12-15 个实例（200 conditions × 50 instances total, ~4 reasoning types per condition）
- **目标变量**:
  - 主目标: gain(cell) = mean_q [1(correct_RAG(q, cell)) - 1(correct_NoRAG(q))] ∈ [-1, 1]（连续值）
  - 次目标: sign(gain(cell))，仅对 bootstrap 95% CI 不含零的 cell 计算
  - indeterminate 标记: CI 含零的 cell 标记为 indeterminate，不参与 sign accuracy
- **模型**: Llama-3.1-8B-Instruct + GPT-4o; temperature=0 确定性解码
- **总 inference**: ~40,000 次

### 预测模型
单一 linear model on continuous gain:

gain(cell) = β₀ + β_V·V + β_D·D + β_O·O + β_VD·V·D + β_VO·V·O + β_DO·D·O + γ_type + δ_type·[V, D, O] + ε

- β 系数捕获三轴的主效应和交互效应
- γ_type 捕获推理类型的平均干扰水平差异
- δ_type·[V, D, O] 捕获推理类型对三轴敏感度的差异（核心辅助贡献）
- OLS 拟合，报告 R², 残差诊断, VIF

Sign accuracy 从连续预测导出: sign_pred = sign(ĝain(cell))

### 校准害概率
报告 calibrated P(RAG hurts | V, D, O, type) = 1 - Φ(ĝain / σ̂)，其中 σ̂ 为残差标准差。这直接回答部署决策："在此条件下使用 RAG 的风险是多少？"

### 可视化: Interference Phase Diagrams
- 2D 切片: 固定第三轴在 median，绘制 gain 等高线和 zero-crossing boundary
- 按推理类型: 叠加不同类型的 zero-crossing boundary，展示边界位移
- 校准图: P(RAG hurts) 的热力图

### 验证协议
1. **内部预测**: 5-fold CV on cells. 报告 R², MAE, sign accuracy (excluding indeterminate cells)
2. **迁移验证** (核心亮点): 在 HotpotQA 上训练 → 在 MuSiQue 上 zero-shot 测试. 报告跨数据集 R² 和 sign accuracy
3. **推理类型效应**: δ_type 系数的 Wald test / F-test

### Failure Modes
1. 三轴共线性 → Latin Hypercube 天然低相关 + VIF 诊断
2. 边界不稳定 → 迁移测试直接检验
3. 扰动伪迹 → 检索器产生的真实 hard negatives (O 轴) + LLM-as-judge 一致性检查 10%
4. 线性假设过强 → 残差诊断；如有系统偏差，加三次项或 GAM

### Novelty and Elegance Argument
这不是 benchmark 论文，不是 RAG 方法论文。这是一篇**科学表征**论文：用受控实验和统计建模揭示一个现象的内在结构。最近似工作 Du et al. (2025) 仅扫描上下文长度单轴；GRADE (2025) 做难度矩阵但非预测模型。本工作首次将多种干扰机制统一到可预测、可迁移、可推理类型分解的低维空间中。

## Evaluation Sketch
- 成功: CV R² > 0.3, sign accuracy > 70%, δ_type p < 0.05, 迁移 sign accuracy > 60%
- 失败: R² < 0.1, sign accuracy ~50% → 有价值负结果: 干扰不可低维建模
- 关键指标: 连续 gain 的 R² (主), sign accuracy (次), 迁移泛化 (亮点)

## Resource Estimate
- Scale: MEDIUM (3-4 人周)
- Compute: LOW-MEDIUM (~200 GPU-hours + ~$800 API)
- Data: Available (HotpotQA, MuSiQue 均公开)
