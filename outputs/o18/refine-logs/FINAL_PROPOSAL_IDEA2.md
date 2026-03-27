# Research Proposal: Probing Latent Knowledge Associations via Editor-Aligned Influence Analysis

## Problem Anchor
- **底线问题**: LLM 编码了 KG 无法覆盖的隐式知识关联，现有评估框架无法发现
- **瓶颈**: 所有涟漪评估假设关联由外部 KG 定义
- **非目标**: 不改善编辑器，不做校准预测（EditShadow 的职责）
- **成功条件**: 用模型内部信息刻画关联结构，揭示模型关联与 KG 的差异

## 核心方法

### Editor-Aligned Influence Score
I_j = |u_f^T · G_j · v_f|
其中 G_j = ∇_{W_l} log p(a_j|q_j)，ΔW_f = u_f·v_f^T 是 ROME 的 rank-1 更新。
Layer l = 编辑器写入层。一次反向传播 + 两次点积。

### Paraphrase Consistency Filter
Top-50 候选做 3 paraphrase，取中位数。Relation-swap control 过滤表面伪影。

### 结构分析（主要贡献）
1. KG 偏离分析：模型关联与 Wikidata 的重合/分歧
2. 关联对称性：f→q 强时 q→f 是否也强
3. 关系类型分层：不同关系类型的关联扇面宽度

## 评估
LLaMA-3-8B + ROME on RippleEdits (500 edits)
指标: AUC/P@k/R@k + signed influence vs actual Δlog p 相关性验证
Baselines: KG-Assoc, SemanticSim, GradCos, Random

## 状态: REVISE (7.1/10) — 方法数学已 sound，需聚焦 1-2 个核心发现而非探索性分析
