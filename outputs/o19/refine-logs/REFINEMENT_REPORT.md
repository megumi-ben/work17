# Refinement Report

**Problem**: Judge 偏置的统一可交换性检验
**Initial Approach**: Omnibus exchangeability test via orbit discrepancy
**Date**: 2026-03-19
**Rounds**: 3 / 3
**Final Score**: 7.8 / 10
**Final Verdict**: REVISE (best available at MAX_ROUNDS; interaction contrast fix applied post-review)

## Problem Anchor
- Bottom-line problem: Judge 偏置检测缺少统一检验框架
- Must-solve bottleneck: 一次检验覆盖多种偏置 + 有限样本 validity
- Non-goals: 不去偏; 不训练; 不设计 benchmark
- Constraints: CPU/API only, 3 person-weeks
- Success: Power ≥ 0.8, FWER ≤ 0.05

## Skeleton (Final)
State A → State B via: 偏置=symmetry违反 → 2^K factorial design → maxT over 7 contrasts → 合成+真实验证

## Score Evolution

| Round | PF | MS | CQ | FL | Feas | VF | VR | Overall | Verdict |
|-------|----|----|----|----|------|----|----|---------|---------|
| 1     | 6  | 4  | 6  | 6  | 6    | 8  | 5  | 5.6     | REVISE  |
| 2     | 8  | 6  | 7  | 7  | 8    | 8  | 6  | 7.0     | REVISE  |
| 3     | 8  | 7  | 8  | 8  | 8    | 8  | 7  | 7.8     | REVISE  |

## Round-by-Round Review Record

| Round | Main Issues | Top-2 Targeted | Changes | Result |
|-------|-------------|----------------|---------|--------|
| 1 | D_i permutation-invariant; "unknown bias" overclaim | Calibration 退化; scope overclaim | orbit → factorwise paired contrast; maxT only; scope narrowed | Resolved both |
| 2 | Joint validity needs row-wise symmetry; bias injection tautology | Shared-baseline breaks joint validity; cost claim loose | Full 2^K factorial design; prompt-level injection | Resolved validity |
| 3 | T_max only tests main effects but claims interactions | Interaction contrasts missing | Added all 7 factorial contrasts to maxT | Applied post-review |

## Method Evolution Highlights
1. **最重要的简化**: 从"任意 transformation group orbit"缩窄到"3 个 binary involution 的 2^K factorial"——更小但更精确
2. **最重要的机制升级**: 从 orbit discrepancy → paired contrast → full factorial + product-group randomization——修复了核心 validity 问题
3. **最重要的定位调整**: 从"检测未知偏置"→"统一审计预定义 symmetry family"——诚实且仍有意义

## Pushback / Drift Log
| Round | Reviewer Said | Author Response | Outcome |
|-------|---------------|-----------------|---------|
| 1 | "detect unknown biases" is overclaim | Narrowed to "unified audit over predefined symmetry family" | Accepted |
| 2 | Drop closed testing from main paper | Moved to appendix | Accepted |
| 3 | Add interaction contrasts or narrow claim | Added all 7 contrasts | Accepted |

## Remaining Weaknesses
1. **未达到 9/10 threshold**: 主要差距在 Method Specificity (7) 和 Venue Readiness (7)——需要实际实现验证设计的可行性
2. **成本优势表述**: SymmetryAudit per-item 成本是 CALM 的 4×，需在 power-per-call 而非 absolute calls 上论证优势
3. **K=3 的限制**: 超过 3-4 个 factor 时 2^K 指数增长不可持续；论文需讨论 fractional factorial 作为扩展

## Output Files
- Review summary: refine-logs/REVIEW_SUMMARY.md
- Final proposal: refine-logs/FINAL_PROPOSAL.md
- Skeleton: refine-logs/skeleton.md
- Score history: refine-logs/score-history.md
