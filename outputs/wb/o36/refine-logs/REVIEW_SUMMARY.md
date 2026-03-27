# Review Summary

**Problem**: Shift-Aware Selective Conformal Prediction
**Initial Approach**: Clipping=Abstention + Distribution Repair 合并
**Date**: 2026-03-20
**Rounds**: 3 / 3
**Final Score**: 7.8 / 10
**Final Verdict**: REVISE

## Problem Anchor
偏移下逐实例"预测 vs 拒判"决策 + 有限样本选择性覆盖保证。偏移 CP 与选择性 CP 的理论断裂是核心瓶颈。

## Skeleton
State A: 裁剪是有偏启发式需 inflation → State B: 裁剪是精确最优的选择性 conformal 规则
Final Path: Prop 0 (动机) → Thm 1 (exact selective validity) → Thm 2 (optimality) → Thm 3 (plug-in) → Experiments → Discussion

## Round-by-Round Resolution Log

| Round | Main Reviewer Concerns | What This Round Simplified | Top-2 Issues | Solved? | Remaining Risk |
|-------|------------------------|---------------------------|--------------|---------|----------------|
| 1 | IPM≠coverage; two halves disconnected; theorems loose | Collapsed to Part A dominant, demoted Part B | IPM bridge broken; Thm 1 imprecise | Yes | Thm 2/3 formulation |
| 2 | Thm 2 proof loose; Thm 3 estimator-specific | Rearrangement proof; estimator-agnostic reformulation | Thm 2 "NP variant"; Thm 3 plug-in structure | Mostly | TV object precision |
| 3 | TV object needs measure-level definition; uniqueness | Induced measure Q̂_Â; removed uniqueness | Thm 3 precision; venue readiness | Partial | Final Thm 3 polish |

## Overall Evolution
- **方法具体化**: 从模糊的"分布修复"变为精确的 truncated ratio + weighted quantile 公式
- **贡献聚焦**: 从两个半成品变为一个 coherent theorem stack (Thm 1-2-3)
- **复杂性消除**: Distribution repair 从主定理降级为 Discussion
- **偏移纠正**: Round 1 识别到 IPM-on-X ≠ coverage 的 drift 并修正
- **Skeleton 完整性**: 5 个 skeleton steps 全部有对应 sections

## Final Status
- Anchor status: 完全保持
- Focus status: 紧凑——一个 dominant contribution (selective validity + optimality)
- Modernity status: 有意保守（纯统计理论，不需深度学习组件）
- Skeleton completeness: 所有步骤已覆盖
- 最强部分: Theorem 1 (exact) + Theorem 2 (optimality with rearrangement proof)
- 剩余弱点: Theorem 3 的 TV 上界速率; venue readiness 差 1-2 分
