# Refinement Report — IDEA-05: Verifier Collapse Maps

**Problem**: 过程验证器在高复杂度区间是否与推理器共同退化
**Date**: 2026-03-19
**Rounds**: 3 / 3 (MAX_ROUNDS)
**Final Score**: 7.3 / 10
**Final Verdict**: REVISE

## Problem Anchor
PRM 在高复杂度推理任务中是否与推理器一同退化？Verifier 恒稳假设是否导致 TTC 策略系统性偏差？

## Skeleton
隐含假设 → 可控任务族 → Δ_select collapse → 策略偏差 → selective trust

## Output Files
- Review summary: refine-logs/REVIEW_SUMMARY.md
- Final proposal: refine-logs/FINAL_PROPOSAL.md
- Skeleton: refine-logs/skeleton.md

## Score Evolution

| Round | Problem Fidelity | Method Specificity | Contribution Quality | Frontier Leverage | Feasibility | Validation Focus | Venue Readiness | Overall | Verdict |
|-------|------------------|--------------------|----------------------|-------------------|-------------|------------------|-----------------|---------|---------|
| 1     | 8                | 5                  | 6                    | 8                 | 6           | 5                | 6               | 6.4     | REVISE  |
| 2     | 9                | 6                  | 7                    | 8                 | 7           | 8                | 6               | 7.2     | REVISE  |
| 3     | 9                | 6                  | 7                    | 8                 | 8           | 8                | 6               | 7.3     | REVISE  |

## Round-by-Round Review Record

| Round | Main Reviewer Concerns | Top-2 Issues | What Was Changed | Result |
|-------|------------------------|--------------|------------------|--------|
| 1 | 任务族未定义；定理 ε>1-1/K 错误；5 个并行贡献 | 任务族规格 + 贡献聚焦 | 引入 Δ_select; 承诺算术推导; scope 减半; 分离 intrinsic/end-to-end | resolved: scope + contribution; partial: theory |
| 2 | 两类高斯不产生负 Δ_select; transfer 粗糙 | 理论模型 + transfer 定义 | 三类 score 模型; transfer 降为 trend-only; panel bridge 明确 | partial: theory improved; partial: venue readiness |
| 3 | deceptive negatives 对全上下文 PRM 不逼真; nominal D vs empirical pool gap | deceptive 逼真度 + empirical bridge | MAX_ROUNDS reached — improvements noted as future work in proposal | unresolved (documented) |

## Method Evolution Highlights
1. **最重要的聚焦**: 从 5 个并行指标收敛到单一中心对象 Δ_select
2. **最重要的机制升级**: 从错误的两类噪声模型到正确的三类组合性模型（deceptive negatives 是关键）
3. **最重要的简化**: Scope 从 3+×3+×4K 减到 2×2×2K，transfer 从 instance-level 降到 trend-only

## Remaining Weaknesses
1. Deceptive negative 构造可能不够逼真——需更复杂的 wrong subgoal decomposition
2. Theory-experiment bridge 应通过 empirical pool composition 而非 nominal D
3. Venue Readiness 卡在 6——需解决上述两个问题才能达到 ICML 信心水平
