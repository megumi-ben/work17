# Refinement Report

**问题**: LLM leaderboard 排名不稳定性的定量分析与来源分解
**初始方法**: 联合 MIRT + 投影误差分解
**日期**: 2026-03-20
**轮次**: 3 / 3 (MAX_ROUNDS)
**最终得分**: 7.8 / 10
**最终判定**: REVISE (达到 MAX_ROUNDS，使用最高分版本)

## Problem Anchor
LLM leaderboard 排名不稳定——同一模型在不同 benchmark 加权下排名差异巨大——缺乏定量框架区分结构性投影误差与统计噪声。

## Skeleton
State A → State B: 从"不稳定来自噪声"到"不稳定来自一维投影的结构性信息损失，可量化为 SIRFR"
Path: MIRT gating → SIRFR 定义 → SIRFR >> 噪声 → anchor experiment → sensitivity

## Score Evolution

| Round | Problem Fidelity | Method Specificity | Contribution Quality | Frontier Leverage | Feasibility | Validation Focus | Venue Readiness | Overall | Verdict |
|-------|------------------|--------------------|----------------------|-------------------|-------------|------------------|-----------------|---------|---------|
| 1     | 7                | 5                  | 6                    | 7                 | 6           | 6                | 6               | 6.1     | REVISE  |
| 2     | 8                | 6                  | 8                    | 7                 | 7           | 6                | 7               | 7.1     | REVISE  |
| 3     | 9                | 7                  | 8                    | 8                 | 7           | 8                | 8               | 7.8     | REVISE  |

## Round-by-Round Record

| Round | 审稿人主要关切 | Top-2 问题 | 主要修改 | 结果 |
|-------|---------------|-----------|---------|------|
| 1 | 估计量不可实现；贡献散焦 | (1) PED 定义模糊 (2) 三个平行贡献 | 用 SIRFR 替代 PED；聚焦单一贡献；局部依赖降为 robustness | 大幅改善 |
| 2 | 权重空间语义不清；缺噪声基线 | (1) vMF vs 单纯形不一致 (2) "结构性非噪声"无对比 | Dirichlet 扰动；加 bootstrap noise baseline；2D Lemma | 进一步改善 |
| 3 | Score 对象语义细化；anchor 非循环性 | (1) 潜在分数 vs 实际 benchmark 分数 (2) κ 校准可能看起来可调 | 建议方向已记录，未在 MAX_ROUNDS 内完全实现 | 达到 7.8 |

## Method Evolution Highlights
1. **最重要的聚焦**: 从三个平行贡献（MIRT 审计 + 分解框架 + 局部依赖）收缩为一个（SIRFR + 实证发现）
2. **最重要的机制升级**: 从模糊的"方差分解"到精确的 pairwise rank-flip probability with noise baseline
3. **最重要的形式化**: 2D Lemma 将 SIRFR 与 margin、角度、扰动幅度的关系形式化

## Remaining Weaknesses
- Score 对象（latent vs benchmark-level）的语义映射需要在实现中进一步精化
- Dirichlet κ 的校准需要预注册以避免看起来可调
- Anchor experiment 需要使用与 SIRFR 计算不同的扰动模式以避免循环

## Next Steps
- 方案已足够具体可以开始实验。建议先在一个 response matrix 上做 pilot，验证 MIRT 拟合和 SIRFR 计算的可行性。
- 如需进一步精炼，可运行 `/idea-refine` 针对 score 语义和 anchor experiment 设计。
