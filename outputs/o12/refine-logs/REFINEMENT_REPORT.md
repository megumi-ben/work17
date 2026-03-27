# Refinement Report — IDEA-05: SO-DPO

**问题**: DPO 隐式奖励编码捷径特征，无独立 RM 可去偏
**初始方案**: 将 DPO 偏好梯度投影到远离捷径敏感策略特征的方向
**日期**: 2026-03-18
**轮次**: 3 / 3 (MAX_ROUNDS)
**最终评分**: 7.6 / 10
**最终裁决**: REVISE

⚠️ 达到 MAX_ROUNDS (3) 但未达到评分阈值 (9/10)。最佳评分: 7.6/10 来自 Round 3。使用该版本作为最终提案。

## Problem Anchor
DPO 隐式奖励 r(x,y) = β log π(y|x)/π_ref(y|x) 从偏好数据中编码捷径特征。DPO 无独立 RM 可去偏，现有 RM 去偏方法不适用。

## Skeleton
State A → State B: 从"DPO 不受 shortcut 影响"到"DPO 隐式奖励编码捷径，可通过激活梯度零空间投影消融"
Path: 隐式奖励编码捷径 → pairwise 差异表示可定位 → order-randomized 估计解耦 → backward hook 投影 → 验证

## Output Files
- Review summary: refine-logs/REVIEW_SUMMARY.md
- Final proposal: refine-logs/FINAL_PROPOSAL.md
- Skeleton: refine-logs/skeleton.md

## Score Evolution

| Round | Problem Fidelity | Method Specificity | Contribution Quality | Frontier Leverage | Feasibility | Validation Focus | Venue Readiness | Overall | Verdict |
|-------|------------------|--------------------|----------------------|-------------------|-------------|------------------|-----------------|---------|---------|
| 1     | 6                | 5                  | 7                    | 7                 | 6           | 7                | 6               | 6.2     | REVISE  |
| 2     | 8                | 6                  | 8                    | 8                 | 7           | 8                | 6               | 7.3     | REVISE  |
| 3     | 9                | 7                  | 7                    | 8                 | 8           | 9                | 6               | 7.6     | REVISE  |

## Round-by-Round Review Record

| Round | 主要审稿人关切 | Top-2 Issues | 主要修改 | 结果 |
|-------|----------------|-------------|----------|------|
| 1 | 激活 vs 参数梯度混淆；独立表示 vs 偏好差异 | (1) 维度不兼容 (2) 未对准 DPO 偏好信号 | 改为 backward hook + Δh 差异特征 | 已解决 |
| 2 | Δh 与 winner 信号混淆 | (1) Δh confound (2) 通用正则化风险 | order-randomized + RDP control | 已解决 |
| 3 | Venue 定位：需与 SamPO/LD-DPO 对比 | (1) novelty framing (2) prior art 比较缺失 | 调整 novelty 声明 + 加入 prior art baseline | 已纳入提案 |

## Method Evolution Highlights
1. **最重要的简化**: 从多捷径并行处理简化为仅长度（核心验证）
2. **最重要的机制升级**: 从参数梯度投影升级为激活梯度 backward hook + order-randomized 子空间估计
3. **最重要的现代化**: RDP control experiment 排除通用正则化解释

## Pushback / Drift Log
| Round | 审稿人建议 | 作者回应 | 结果 |
|-------|-----------|---------|------|
| 2 | format/sycophancy 应严格作为附录 | 接受，移入附录 | 接受 |
| 3 | 不应声称"first DPO shortcut fix" | 接受，重定位为"first representation-level activation-gradient intervention" | 接受 |

## Remaining Weaknesses
1. **Venue Readiness (6/10)**: 需要与 SamPO/LD-DPO 在 matched compute 下直接对比，证明表示级干预优于数据/损失级方法
2. **Token-level vs sequence-level 不匹配**: s 从 mean-pooled 序列特征学到，但逐 token 应用——可能对 late tokens 更有效
3. **单一捷径验证**: 核心仅验证长度，格式/谄媚迁移仅在附录——覆盖面窄

## Next Steps
- 裁决为 REVISE：最佳可用版本已保存至 FINAL_PROPOSAL.md
- 剩余弱点已记录。实验时重点关注: (1) 与 SamPO/LD-DPO 的 head-to-head 比较 (2) token 位置分析 (3) α 的最优选择
