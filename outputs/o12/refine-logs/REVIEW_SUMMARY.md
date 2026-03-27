# Review Summary — IDEA-05: SO-DPO

**问题**: DPO 隐式奖励编码捷径特征
**初始方案**: DPO 偏好梯度投影到远离捷径方向
**日期**: 2026-03-18
**轮次**: 3 / 3
**最终评分**: 7.6 / 10
**最终裁决**: REVISE

## Problem Anchor
DPO 隐式奖励 r(x,y) = β log π(y|x)/π_ref(y|x) 从偏好数据中编码捷径特征。DPO 无独立 RM 可去偏。

## Skeleton
State A: DPO 绕过 RM 不受 shortcut 影响
State B: DPO 隐式奖励编码捷径，可通过激活梯度零空间投影消融
Path: 隐式奖励编码捷径 → pairwise 差异表示可定位 → order-randomized 估计解耦 → backward hook 投影 → 验证 + RDP control

## Round-by-Round Resolution Log

| Round | 主要审稿人关切 | 本轮简化/现代化 | Top-2 Issues | 解决? | 剩余风险 |
|-------|----------------|-----------------|-------------|-------|---------|
| 1 | 维度不兼容；未对准DPO偏好信号 | 改为backward hook + Δh差异特征 | 激活vs参数混淆; 独立表示vs差异 | 是 | Δh仍可能混入winner信号 |
| 2 | Δh与winner信号混淆；通用正则化风险 | order-randomized + RDP control | confound; pseudo-novelty | 是 | Venue定位需与prior art对比 |
| 3 | 需与SamPO/LD-DPO对比；novelty定位 | novelty声明调整 + prior art baseline | framing; prior art缺失 | 已纳入提案 | token-level匹配; venue score仍6 |

## Overall Evolution
- 方法从模糊的"参数梯度投影"变为精确的"post-residual backward hook + order-randomized pairwise subspace"
- 主贡献从宽泛的"DPO shortcut erasure"收窄为"DPO-specific activation-gradient intervention with deconfounded shortcut estimation"
- 删除了多捷径并行处理、SAE特征发现等不必要复杂性
- 三轮中未发生 anchor drift

## Final Status
- Anchor status: **preserved**
- Focus status: **tight**
- Modernity status: **appropriately frontier-aware**
- Skeleton completeness: **all steps covered**
- 最强部分: order-randomized 子空间估计解耦 winner/shortcut; RDP control 排除正则化解释; 零额外参数
- 剩余弱点: venue readiness (需 SamPO/LD-DPO 对比); token-level 匹配
