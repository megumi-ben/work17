# Refinement Report

**Problem**: Shift-Aware Selective Conformal Prediction
**Initial Approach**: IDEA-02 (Clipping=Abstention) + IDEA-09 (Distribution Repair) 合并
**Date**: 2026-03-20
**Rounds**: 3 / 3 (MAX_ROUNDS)
**Final Score**: 7.8 / 10
**Final Verdict**: REVISE

## Problem Anchor
- Bottom-line problem: 偏移下逐实例"预测 vs 拒判" + 有限样本选择性覆盖保证
- Must-solve bottleneck: 偏移 CP 与选择性 CP 的理论断裂
- Non-goals: 在线设置、概念偏移、模型训练
- Constraints: ICML theory track, 极低计算, 1.5天实验

## Skeleton (Final)
State A: 裁剪是有偏启发式 → State B: 裁剪是精确最优的选择性 conformal 规则
Path: 动机 → Thm 1 (exact selective validity via Q_A) → Thm 2 (optimality via rearrangement) → Thm 3 (plug-in via TV) → 实验 → Discussion

## Output Files
- Review summary: refine-logs/REVIEW_SUMMARY.md
- Final proposal: refine-logs/FINAL_PROPOSAL.md
- Skeleton: refine-logs/skeleton.md

## Score Evolution

| Round | Problem Fidelity | Method Specificity | Contribution Quality | Frontier Leverage | Feasibility | Validation Focus | Venue Readiness | Overall | Verdict |
|-------|------------------|--------------------|----------------------|-------------------|-------------|------------------|-----------------|---------|---------|
| 1 | 6.0 | 4.0 | 5.0 | 5.0 | 5.0 | 8.0 | 4.0 | 5.0 | RETHINK |
| 2 | 8.5 | 6.5 | 8.0 | 6.5 | 7.5 | 8.0 | 6.5 | 7.4 | REVISE |
| 3 | 9.0 | 6.8 | 8.3 | 7.2 | 8.2 | 8.4 | 6.9 | 7.8 | REVISE |

## Round-by-Round Review Record

| Round | Main Reviewer Concerns | Top-2 Issues | What Changed | Result |
|-------|------------------------|--------------|--------------|--------|
| 1 | IPM on X ≠ coverage; two disconnected halves; Thm statements too loose | (1) 协变量 IPM ≠ conformal coverage (2) Thm 1 条件覆盖不严谨 | Collapsed to Part A dominant, formalized Q_A + truncated ratio, added Thm 2 optimality, demoted repair to extension | Resolved: anchor preserved, contribution focused |
| 2 | Thm 2 proof "NP variant" too loose; Thm 3 estimator-specific + missing gate error | (1) Thm 2 需要 rearrangement proof (2) Thm 3 需要 measure-level reformulation | Rewrote Thm 2 as rearrangement result, Thm 3 as estimator-agnostic with TV(Q_Â, Q̂_Â) | Mostly resolved: Thm 2 convincing, Thm 3 nearly clean |
| 3 | Thm 3 TV object precision; uniqueness claim unnecessary; logistic corollary assumptions | (1) Thm 3 induced measure Q̂_Â 定义 (2) Venue readiness 需要 airtight theorems | Rewrote Thm 3 at measure level with Q̂_Â, demoted logistic to appendix corollary | Partial: Thm 3 much better but reviewer wants even more precision |

## Method Evolution Highlights
1. **最重要的简化**: 将"分布修复"从主定理降级为 Discussion 中的未来方向，使论文从两个半成品变为一个完整的 theorem stack
2. **最重要的机制升级**: Theorem 2 从 "NP variant" 口号升级为基于 layer-cake 分解的 1-page self-contained proof
3. **最重要的精确化**: Theorem 3 从 estimator-specific (logistic regression) 重写为 estimator-agnostic (TV between induced measures)

## Pushback / Drift Log
| Round | Reviewer Said | Author Response | Outcome |
|-------|---------------|-----------------|---------|
| 1 | "Part B drifts into domain adaptation" | Agreed, demoted to extension | Accepted |
| 2 | "Drop logistic-specific theory" | Agreed, made estimator-agnostic | Accepted |
| 3 | "Uniqueness claim in Thm 2 not automatic" | Removed uniqueness, kept existence + attainment | Accepted |

## Remaining Weaknesses
1. **Venue Readiness (6.9/10)**: 仍需要 Theorem 3 的最终 measure-theoretic 精确化
2. **Method Specificity (6.8/10)**: Plug-in guarantee 的 TV 上界的显式速率需要在具体 estimator 下给出（已降级为 corollary）
3. **Distribution Repair 方向未完成**: Score-regularity extension 仍在 Discussion 中，未来可作为 follow-up paper

## ⚠️ Note
达到 MAX_ROUNDS (3) 但未达到 score threshold (9/10)。Best score: 7.8/10 from Round 3。使用该版本作为 final proposal。方向可行，需要在定理层面进一步打磨后投稿。
