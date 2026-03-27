# Review Summary

**Problem**: 固定评测预算下的最优赛制+聚合器设计（有偏非传递 LLM judge）
**Initial Approach**: Swiss 赛制 + Copeland 去偏
**Date**: 2026-03-20
**Rounds**: 2 / 3
**Final Score**: 8.65 / 10
**Final Verdict**: READY

## Problem Anchor
固定预算 B 下，什么赛制+聚合器最稳地从有偏非传递 LLM judge 中恢复模型排序。

## Skeleton
State A: 审稿人知道 LLM judge 有偏+非传递，不知道赛制理论如何连接
State B: 审稿人相信 Swap-and-Agree 消除偏差、Debiased Copeland 极小极大最优、2× 不可避免、Debiased-Swiss 是近最优实用赛制

## Round-by-Round Resolution Log

| Round | Main Reviewer Concerns | What This Round Simplified/Modernized | Top-2 Issues Targeted | Solved? | Remaining Risk |
|-------|-------------------------|----------------------------------------|-----------------------|---------|----------------|
| 1 | 算法不精确; 证明策略模糊; 缺 ablation | 引入 Swap-and-Agree Lemma; 删除 δ̂ 估计; 删除单向比较规则 | (1) 精确化算法 (2) 建立证明路径 | Yes | Logistic 假设推广 |
| 2 | Minor items only | N/A (已达阈值) | N/A | N/A | 同上 |

## Overall Evolution
- 方法从 "模糊的后验概率处理" 变为 "精确的 Swap-and-Agree Lemma (e^{2x})"
- 贡献从 "Swiss + 去偏两个独立贡献" 聚焦为 "Swap-and-Agree 是核心理论洞察，Swiss 是应用载体"
- 不必要的复杂性（δ̂ 估计、单向比较规则）被删除
- Skeleton 所有步骤在 Round 1 后完全覆盖

## Final Status
- Anchor status: preserved
- Focus status: tight — 一个 dominant contribution (Swap-and-Agree + Debiased Copeland)
- Modernity status: intentionally conservative — 黑盒使用 LLM judge 是正确选择
- Skeleton completeness: all steps covered
- Strongest parts: Swap-and-Agree Lemma 的优雅性; 2× 不可避免性下界
- Remaining weaknesses: logistic 假设; Swiss 效率命题缺乏理论证明
