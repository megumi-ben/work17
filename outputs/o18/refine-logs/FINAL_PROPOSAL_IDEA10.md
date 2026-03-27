# Research Proposal: Evidence Access-Use Frontier: Two Separable Dimensions of Long-Context Degradation

## Problem Anchor
- **核心问题**: "know but don't tell"和 context rot 被描述为定性现象，缺乏统一量化框架。需要可测量的指标来分别度量模型从长上下文中"找到证据"和"使用证据"的能力。
- **必须解决的瓶颈**: 当前无方法分别量化定位能力和使用能力的退化速率。
- **非目标**: 不改进模型；不训练新模型。
- **约束**: CPU/API-only；目标 ICML。
- **成功条件**: (1) A_L 和 A_U 可分离(dissociation证据) (2) A_L+A_U 比 context length 更好地预测 benchmark 退化(predictive surplus)。

## Core Definitions
- **A_L(N,K)**: 在 N-token 上下文中嵌入 K 个 4 位整数 evidence nuggets，通过 MCQ probe（4选项，hard distractors）测量 retrieval accuracy。
- **A_U(K,depth)**: 给定 K 个 nuggets 在 oracle-short 中，用统一 DSL 程序族（depth = 操作次数）测量 computation accuracy。
- **Access Frontier**: 对每个 N，A_L(N,K)=0.9 时的最大 K。
- **Use Frontier**: 对每个 K，A_U(K,depth)=0.9 时的最大 depth。

## Dominant Contribution
A_L/A_U 分解框架 + dissociation 证据（模型对在一个维度相似但另一个维度不同）+ predictive surplus（A_L+A_U 优于 context length 预测 RULER 子任务退化）。

## 测量协议
- Nuggets: 4位整数(0000-9999)，嵌入 PG19 自然文本
- A_L Probes: MCQ("以下哪个数字出现在段落X附近？" + hard distractors)
- A_U Programs: 统一 DSL（比较→算术→条件→链式推理），constrained output + exact parser
- Oracle-short 条件确保 A_U 只测使用能力

## 核心验证
1. **Dissociation**: 找到 A_L 相似但 A_U 不同的模型对，和反向模型对
2. **Predictive surplus**: A_L+A_U 线性组合预测 RULER 子任务分数的 R² 优于 context length 单因子（held-out validation + bootstrap uncertainty）
3. **Within-family scaling**: 一个 model family 3+ sizes 展示 A_L 和 A_U 的不同缩放行为

## 评估
- 模型: 4-6 API models + 1 family with 3+ sizes
- Pre-registered RULER taxonomy: retrieval-heavy / reasoning-heavy / mixed
- Main paper: 定义 → 协议 → dissociation → transfer；缩放律移入 appendix

## Resource Estimate
- Scale: MEDIUM (4-5 person-weeks)
- Compute: LOW (API ~$500)
- Data: Synthetic + RULER (public)

## Limitations
- "Separable" 而非 "independent"——行为可分离不等于机制独立
- 模型数量有限，transfer validation 统计功效受限
- Synthetic nuggets 与自然证据有差距
