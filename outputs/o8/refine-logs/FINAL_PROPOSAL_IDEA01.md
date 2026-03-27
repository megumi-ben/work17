# Research Proposal: Position-Mediated Citation Distortion: A Causal Audit Protocol for Long-Context LLMs

## Problem Anchor
- **底层问题**: 位置偏置在引用失真中的因果角色是什么？是通过证据选择间接导致，还是直接影响引用格式？
- **必须解决的瓶颈**: 无法区分"位置→选错证据→引用失真"和"位置→引用格式偏好→失真"两条因果路径
- **非目标**: 不提出去偏方法；不构建基准；不修改架构
- **约束**: ICML；开源模型；2-3人周；无训练
- **成功条件**: 定量分解引用失真中位置偏置通过证据选择通道的间接效应 vs 直接效应

## Contribution（一个：因果审计协议）
- **主要贡献**: Position-Citation Mediation Audit (PCMA)——通过硬干预分解位置偏置对引用忠实性的 Controlled Direct Effect 和 Interventional Indirect Effect
- **非贡献**: 不提出去偏方法（但分解结果直接指导策略选择）

## Causal Framework

**因果图**: T(Position) → M(Evidence Selection) → Y(Citation Fidelity); T → Y

**变量定义**:
- T ∈ {beginning, middle, end}: 金标支持文档的位置区域
- M: 模型在 Stage 1 选出的证据文档集合（不是二元变量，而是选出的doc id集合）
- Y: Citation Fidelity = |cited_docs ∩ gold_support| / |cited_docs|

**两阶段Pipeline**:
- Stage 1: 给定完整上下文 C(T) + 查询 Q → 输出证据文档列表 M
- Stage 2: 给定完整上下文 C(T)（保留全部文档和位置信息）+ 查询 Q + **高亮的证据文档** M → 生成答案 + 引用原始文档ID

**关键设计**: Stage 2 **保留完整上下文和位置信息**，仅通过高亮标记指示应使用的证据。这保持了直接路径（T→Y）的可观测性——模型仍可能因位置偏好而引用非高亮文档。

**因果效应**:
- Controlled Direct Effect (CDE): 固定 M = oracle 证据集，变化 T。如果 CF 仍随 T 变化 → 位置直接影响引用行为
- Interventional Indirect Effect (IIE): 固定 T，将 M 从自然选择替换为 oracle 选择。CF 的改善 = 证据选择通道的贡献
- 总效应 = CDE + IIE（通过实验设计保证可加性）

## Experimental Design

**数据**: NaturalQuestions + HotpotQA bridge，20篇文档长上下文版
**Position Treatment**: 3-zone blocked randomization，每zone ~7个位置
**模型**: Llama-3.1-8B-Instruct（主实验台），Qwen-2.5-72B-Instruct（确认）
**指标**: Citation Fidelity, Support Recall, Answer EM（独立报告）
**统计**: Bootstrap 95% CI (1000 resamples)

## Resource Estimate
- **规模**: SMALL-MEDIUM (2-3人周)
- **计算**: MEDIUM (推理only)
- **数据**: Available

## 审稿人模拟评分
- 新颖性: 8.0/10 | 会议评分(ICML): 估计 Weak Accept | 精炼评分: 7.0/10 (Round 2)
- **关键强项**: 问题定义清晰；因果框架形式化；单一聚焦贡献
- **关键弱项**: 估量命名需更严谨；前沿模型覆盖可加强
