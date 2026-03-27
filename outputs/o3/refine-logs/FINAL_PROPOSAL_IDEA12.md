# Research Proposal: The Credibility-Gap Law — When Retrieved Evidence Can Overturn Parametric Belief

## Problem Anchor
- **根本问题**: RAG 系统中，检索证据何时能覆写 LLM 的参数化记忆？目前无生成前的预测性法则。
- **瓶颈**: CK-PLUG 测量事后熵变；Astute RAG 做可靠性估计但无阈值形式化。均不能在生成前预测冲突解决结果。
- **非目标**: 不做新的 RAG 方法；不做路由系统。
- **约束**: ICML；理论+实证；小团队；标准 GPU 推理即可。
- **成功条件**: (1) log-odds 空间的可信度阈值法则 (2) 生成前预测冲突解决 (3) 跨模型可迁移。

## Skeleton
- **State A**: 审稿人认为参数/上下文知识偏好是不可预测的黑盒行为。
- **State B**: 审稿人相信存在模型特定但可估计的可信度阈值——证据可信度超过阈值时模型翻转答案。
- **Path**: 现象量化 → 阈值假说 → 因子分解估计 → 跨模型验证 → 预测性应用

## Method Thesis

存在 Credibility-Gap Law: 模型翻转答案当且仅当证据可靠性 R_evidence 与先验置信度 C_prior 的差值超过模型特定阈值 τ_model。形式化：

```
P(flip | q, d) = σ(α · (R_evidence(d) - C_prior(q)) - τ_model)
```

其中 C_prior 从无上下文答案熵估计，R_evidence 从检索特征估计。τ_model 是模型特定常数。

## Contribution Focus
- **主贡献**: Credibility-Gap Law 的形式化、实证验证和可证伪性测试
- **辅助**: 跨模型 τ_model 的可迁移性证据
- **非贡献**: 不做新 RAG 方法

## Proposed Method

### 先验置信度 C_prior(q)
- 对查询 q，在无检索上下文下计算 LLM 的答案分布 P(a|q)
- C_prior = -H(P(a|q))（负熵，高值=高置信）
- 温度缩放校准到 [0,1]

### 证据可靠性 R_evidence(d)
- 三个检索特征的线性组合:
  (1) BM25/dense 检索分数（归一化）
  (2) 查询-文档语义相似度
  (3) 多文档一致性分数（同一答案出现在 top-k 中的比例）
- 系数在小 calibration set (~200 样本) 上拟合

### 核心实验: 阈值验证
- 冲突数据集构建: 选择 LLM 参数记忆答案 A ≠ 检索证据答案 B 的查询
- 系统扫描: C_prior × R_evidence 的二维网格
- 测量: 每个 (C_prior, R_evidence) bin 的 flip_rate
- 验证三个可证伪预测:
  (P1) flip_rate 在 (R - C) 空间呈 sigmoid 形状
  (P2) sigmoid 拐点位置 τ 在同一模型的不同域上稳定（跨域方差 < 0.1）
  (P3) τ 可由模型特征（参数量、训练数据量）粗略预测

### 模型覆盖
- 3 个模型: Llama-3-8B, Mistral-7B, Qwen-2.5-7B
- 3 个域: 常识 (TriviaQA), 生物医学 (BioASQ), 时事 (FreshQA-style)

### 预测性验证
- Held-out 冲突集上预测 flip/no-flip
- 基线: CK-PLUG post-hoc entropy, Astute RAG reliability, random, always-flip
- 指标: prediction AUC, Expected Calibration Error (ECE)

### Failure Modes
1. 非 sigmoid → 关系非阈值性 → 可发表的负面结果
2. τ 不稳定 → 法则是 dataset-specific → 降格为 heuristic
3. AUC 弱 → 法则存在但不实用
4. 循环定义风险 → C_prior 和 R_evidence 的估计必须不依赖冲突行为本身

### Novelty
- CK-PLUG: 事后 token 级熵变度量
- Astute RAG: 可靠性估计+迭代整合
- **本文**: 生成前的预测性法则 + log-odds 形式化 + 可证伪的阈值假说 + 跨模型迁移

## Evaluation Sketch
- **核心指标**: prediction AUC, ECE, τ 跨域方差
- **成功**: AUC > 0.80, ECE < 0.10, τ 跨域方差 < 0.1
- **失败**: AUC ≈ 0.5, τ 不稳定

## Resource Estimate
- **规模**: SMALL-MEDIUM (3-5 人周)
- **计算**: LOW — 仅推理，~50 GPU-hours total
- **数据**: TriviaQA/BioASQ 已公开；需构建冲突配对 (~1 周)
