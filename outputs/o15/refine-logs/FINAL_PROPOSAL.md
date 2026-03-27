# Research Proposal: Interference Phase Diagrams — Predicting When Retrieval Hurts Multi-Hop Reasoning

## Problem Anchor
- **底线问题**: RAG 在多跳推理中何时帮助/伤害，缺乏可预测的统一框架
- **必须解决**: 干扰研究碎片化（长度/位置/语义各自研究），无联合预测
- **非目标**: 不提新 RAG 方法；不刷 SOTA；不声称覆盖检索覆盖率
- **约束**: 公开 benchmark, inference-only, ~200 GPU-hours + ~$800 API
- **成功条件**: (1) 连续 gain 预测 R² > 0.3 且 sign accuracy > 70%；(2) reasoning-type 交互项 p < 0.05；(3) 跨数据集迁移 sign accuracy > 60%

## Method Thesis
Conditional on evidence availability, retrieval-induced context interference in multi-hop reasoning can be predicted from a low-dimensional control space (V, D, O), and the interference boundary is modulated by reasoning type.

## Contribution Focus
- **主要贡献**: 低维条件干扰预测框架——首次统一 volume/position/semantic 三类干扰为可预测空间
- **辅助贡献**: 推理类型作为干扰调节变量的发现
- **非贡献**: 不命名新模块；不提出新方法；不覆盖检索质量轴

## Method

### 三轴操作化
1. **V (Evidence Volume)**: 上下文总文档数。Gold evidence 固定包含；额外文档从 Contriever top-100 候选中随机采样。V ∈ [2, 20] 连续采样。
2. **D (Positional Dispersion)**: gold evidence 段落位置的归一化标准差 ∈ [0, 1]。D=0 为 gold 紧邻在开头；D=1 为均匀分散。
3. **O (Semantic Overlap)**: 干扰文档与 gold evidence 的平均 cosine similarity (Contriever embeddings) ∈ [0.1, 0.9]。使用检索器产生的真实 hard negatives。

### 采样与测量
- **空间采样**: Latin Hypercube Sampling 在 (V, D, O) 三维连续空间中采样 N=200 个条件点
- **分析单元**: cell = (condition_point, reasoning_type, model)
- **目标变量**:
  - 主目标: gain(cell) = mean_q [1(correct_RAG) - 1(correct_NoRAG)] ∈ [-1, 1]
  - 次目标: sign(gain(cell))，仅对 bootstrap 95% CI 不含零的 cell 计算（预注册排除规则）
- **模型**: Llama-3.1-8B-Instruct + GPT-4o; temperature=0
- **总 inference**: ~40,000 次

### 预测模型
gain(cell) = β₀ + β_V·V + β_D·D + β_O·O + β_VD·V·D + β_VO·V·O + β_DO·D·O + γ_type + δ_type·[V, D, O] + ε

- OLS 拟合，加权（按 cell 内有效实例数）
- δ_type 系数通过 Wald test 检验推理类型调节效应

### 校准害概率
P(RAG hurts | V, D, O, type) 通过 bootstrap 预测区间估计（而非固定正态假设）。直接回答部署决策："此条件下使用 RAG 的风险？"

### 可视化
- 2D 切片等高线图: gain 值 + zero-crossing boundary
- 推理类型叠加: 不同类型的 zero-crossing boundary 位移
- 校准热力图: P(RAG hurts)

### 验证
1. **内部预测**: 5-fold CV on cells → R², MAE, sign accuracy
2. **迁移** (核心亮点): HotpotQA → MuSiQue zero-shot → R², sign accuracy
3. **推理类型**: δ_type 系数 Wald test / F-test

### Failure Modes
1. 共线性 → Latin Hypercube + VIF
2. 边界不稳定 → 迁移测试
3. 扰动伪迹 → 真实 hard negatives + LLM-as-judge 10%
4. 线性假设过强 → 残差诊断；如有偏差加 GAM

### Novelty Argument
科学表征论文而非方法论文。Du et al. (2025) 仅单轴；GRADE (2025) 做难度矩阵非预测模型。首次将多种干扰统一到可预测、可迁移、推理类型可分解的低维空间。

## Evaluation Sketch
- 成功: R² > 0.3, sign accuracy > 70%, δ_type p < 0.05, 迁移 > 60%
- 失败: R² < 0.1 → 有价值负结果

## Resource Estimate
- Scale: MEDIUM (3-4 人周)
- Compute: LOW-MEDIUM (~200 GPU-hours + ~$800 API)
- Data: Available
