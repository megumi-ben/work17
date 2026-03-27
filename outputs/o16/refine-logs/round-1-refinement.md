# Round 1 Refinement

## Problem Anchor
[与 round-0 完全相同]
- 底线问题: RAG 在多跳推理中何时帮助、何时伤害，缺乏可预测的统一框架。
- 必须解决的瓶颈: 现有干扰研究碎片化，无法联合预测。
- 非目标: 不提出新 RAG 方法；不刷 SOTA。
- 约束: 公开 benchmark；单机多 GPU；inference-only。
- 成功条件: held-out 预测准确率 >70%；推理类型边界显著不同。

## Anchor Check
- 原始瓶颈: 干扰碎片化 → 需统一预测框架
- 修订后方法仍解决此问题: 是——收窄为"条件干扰预测"，更精确地锚定问题
- 拒绝的审稿建议: 无明显需要拒绝的；接受"收窄 claim 为条件干扰"的建议

## Simplicity Check
- 修订后主要贡献: 一个诊断框架——低维条件干扰预测模型
- 移除/合并: 去掉 APPG/PBE 命名（统一为一个框架）；RF 移入 appendix；去掉推理种子用 bootstrap
- 拒绝的复杂性建议: 无

## Top-2 Issues Diagnosed

### Issue 1: Method Specificity — 轴操作化不可复现
- 读者体验: 读到 D/O/C 轴定义时，无法确定如何从给定数据集出发构造扰动，也不确定 sign(RAG_gain) 的统计单位
- 敌意审稿人攻击: "D 轴的'分散'具体如何量化？O 轴的 cosine sim 阈值如何选择？C 轴的 bridge entity 混合如何实现？这些扰动是否引入了轴间混淆？"
- 结构影响: Skeleton Step 2（四轴参数化）不完整

### Issue 2: Feasibility — 全网格扫描不可行
- 读者体验: 5^4×3 benchmark×4 LLM×3 seeds = 数百万次 inference，明显超出 MEDIUM 预算
- 敌意审稿人攻击: "计算预算自相矛盾。要么降低规模，要么承认这是 LARGE 项目。"
- 结构影响: Skeleton Step 3（受控扫描）不可执行

## Skeleton Gap Check
| Skeleton Step | 覆盖段落 | 评估 | 需要行动？ |
|---------------|----------|------|-----------|
| Step 1: 碎片化 | Technical Gap | 充分 | 否 |
| Step 2: 四轴参数化 | Core Mechanism | 不充分——D/O/C 不可复现 | 是：精确定义操作 |
| Step 3: 受控扫描 | System Overview | 不充分——规模不可行 | 是：改用 Latin Hypercube |
| Step 4: 拟合预测 | PBE | 充分但需简化 | 是：统一模型+交互项 |
| Step 5: 推理类型差异 | 推理类型分析 | 充分 | 否 |

## Changes Made

### 1. 轴操作化精确化
- 审稿人说: D/O/C 不够可复现
- 行动: 为每个轴定义精确的算法操作符，指定统计单位
- 影响: Skeleton Step 2 完整化

### 2. 扫描协议可行化
- 审稿人说: 全网格不可行
- 行动: Latin Hypercube Sampling (N=200 conditions)；2 个 LLM（1 开源+1 闭源）；1 主 benchmark + 1 迁移 benchmark；bootstrap CI 替代推理种子
- 影响: Skeleton Step 3 可行化

## Revised Proposal

# Research Proposal: Interference Phase Diagrams — Predicting When Retrieval Hurts Multi-Hop Reasoning

## Problem Anchor
[同上，不变]

## Skeleton
State A: 审稿人知道 RAG 有时有害，但只有散落单轴观察
State B: 条件干扰可压缩到低维控制空间，边界可 held-out 预测，边界因推理类型而异
Path: Step1(碎片化) → Step2(三轴精确参数化+可选第四轴) → Step3(高效采样扫描) → Step4(单一预测模型+交互项) → Step5(推理类型调节效应)

## Technical Gap
[同 round-0，不变]

## Method Thesis
- 一句话: Conditional on evidence availability, retrieval-induced context interference in multi-hop reasoning can be predicted from a low-dimensional control space (V, D, O) with reasoning-type interaction terms.
- 收窄 claim: 不声称覆盖检索质量/覆盖率；明确限定为"给定 evidence 可用时的条件干扰预测"。

## Contribution Focus
- 主要贡献: 低维条件干扰预测框架——首个将 volume/position/semantic 三类干扰统一为可预测空间的工作
- 辅助贡献: 推理类型作为干扰的调节变量
- 显式非贡献: 不提出新 RAG 方法；不声称四轴完备；不覆盖检索覆盖率轴

## Proposed Method

### Complexity Budget
- 冻结/复用: Llama-3.1-8B-Instruct + GPT-4o（1 开源 1 闭源）；HotpotQA (主) + MuSiQue (迁移)；Contriever 检索器
- 新组件: 扰动生成协议 + 单一预测模型（logistic regression with interactions）
- 有意不用: 命名模块（APPG/PBE）；RF baseline（移入 appendix）；推理种子

### 三轴精确操作化

**Axis 1: Evidence Volume (V)**
- 定义: 上下文中的总文档数
- 操作: gold evidence 固定在上下文中。额外文档从 Contriever top-100 候选中按随机采样添加。
- 水平: V ∈ {2, 5, 10, 15, 20}
- 单位: 文档数

**Axis 2: Positional Dispersion (D)**
- 定义: gold evidence 段落在上下文中位置的标准差，归一化到 [0, 1]
- 操作: 固定 V，改变 gold evidence 段落在上下文中的插入位置。
  - D=0: 所有 gold evidence 段落紧邻排列在上下文开头
  - D=0.5: gold evidence 均匀分散在上下文的 1/4 和 3/4 位置
  - D=1: gold evidence 段落均匀分散在整个上下文中
- 水平: D ∈ {0, 0.25, 0.5, 0.75, 1.0}
- 实现: 对每个实例，先确定 gold evidence 段落数 k，然后在 V 个位置中选择 k 个位置使位置标准差匹配目标 D 值（允许 ±0.05 容差）

**Axis 3: Semantic Overlap (O)**
- 定义: 干扰文档与 gold evidence 的平均 cosine similarity（Contriever embeddings）
- 操作: 从 Contriever top-100 候选中按 similarity band 筛选干扰文档
  - O_low: 随机文档，cosine sim ∈ [0.1, 0.3]
  - O_med: 主题相关但非 evidence，cosine sim ∈ [0.4, 0.6]
  - O_high: 高度相似 hard negatives，cosine sim ∈ [0.7, 0.9]
- 水平: O ∈ {0.2, 0.35, 0.5, 0.65, 0.8}（连续值，取 band 中位数）

**可选 Axis 4: Inter-hop Coupling (C)**
- 仅在 V/D/O 三轴模型的预测残差中发现系统性模式时引入
- 若引入: C = bridge entity 出现在干扰文档中的比例 ∈ {0, 0.25, 0.5, 0.75, 1.0}

### 采样协议
- **Latin Hypercube Sampling**: 在 (V, D, O) 三维空间中采样 N=200 个条件点（而非 5^3=125 全网格）
- **每条件**: 采样 M=50 个 QA 实例
- **统计单位**: 每个条件点 c 的 RAG 增益定义为 gain(c) = mean_q [1(correct_RAG(q,c)) - 1(correct_NoRAG(q))]
- **目标变量**: y(c) = sign(gain(c))，即该条件下 RAG 是平均帮助还是伤害
- **确定性解码**: temperature=0，无需推理种子
- **总 inference 次数**: 200 条件 × 50 实例 × 2 (RAG+NoRAG) × 2 模型 = 40,000 次
- **估计 GPU-hours**: Llama-3.1-8B ~200 GPU-hours；GPT-4o ~$800 API 费用

### 预测模型
- **主模型**: Logistic regression: P(y=1 | V, D, O, type) = σ(β₀ + β_V·V + β_D·D + β_O·O + β_VD·V·D + β_VO·V·O + β_DO·D·O + γ_type + δ_type·[V,D,O])
  - 其中 γ_type 捕获推理类型的截距偏移，δ_type 捕获推理类型与干扰轴的交互
- **评估**: 80/20 条件级 split（160 train / 40 test）；5-fold CV on train；报告 sign prediction accuracy + AUC-ROC + 校准图
- **边界可视化**: 2D 切片（固定第三轴在 median），绘制决策边界等高线
- **推理类型分析**: 通过 δ_type 系数的 Wald test 检验交互项显著性

### 迁移验证
- 在 HotpotQA 上训练预测模型
- 在 MuSiQue 上测试（zero-shot transfer）：报告跨数据集预测准确率
- 跨模型测试：在 Llama 上训练，在 GPT-4o 上测试（zero-shot transfer across model families）

### Failure Modes and Diagnostics
1. 三轴共线性 → 报告 VIF；Latin Hypercube 天然减少共线性
2. 边界不稳定 → 跨模型/跨数据集迁移测试
3. 扰动伪迹 → 50 个扰动实例的 LLM-as-judge 一致性检查 + 10 个人工审计

### Novelty and Elegance Argument
不命名新模块，不引入训练组件。核心新颖性在三处：(1) 首次将散落的单轴干扰观察统一到可预测的低维空间；(2) 预测模型使"何时不用 RAG"从试错变为查表；(3) 推理类型交互项揭示了干扰的任务依赖结构。论文读起来应该像物理学的相图实验，不像工程系统论文。

## Evaluation Sketch
- 核心实验: held-out 40 条件的 sign prediction accuracy + AUC-ROC
- 推理类型: δ_type 交互项的 Wald test p-value
- 迁移: 跨数据集和跨模型族的 zero-shot prediction accuracy
- 成功: prediction >70%, type interactions p<0.05, cross-transfer >60%
- 失败: prediction ~50%（有价值负结果：干扰不可低维建模）

## Resource Estimate
- Scale: MEDIUM (3-4 person-weeks)
- Compute: LOW-MEDIUM (~200 GPU-hours + ~$800 API)
- Data: Available
