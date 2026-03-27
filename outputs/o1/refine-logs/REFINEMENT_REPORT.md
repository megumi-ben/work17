# Refinement Report

**Problem**: Value-of-Information Control for Budgeted LLM Evaluation
**Date**: 2026-03-19
**Rounds**: 3 / 3 (MAX_ROUNDS)
**Final Score**: 7.4 / 10
**Final Verdict**: REVISE

## Problem Anchor
核心问题：评测框架只能二元决策，缺乏多行动预算分配理论。在固定风险下 VOI 策略应显著降低成本。

## Skeleton
State A → State B via: 固定结构瓶颈 → 异构 channels 形式化 → 贪心 VOI → Adaptive submodularity → 实证

## Score Evolution

| Round | Problem Fidelity | Method Specificity | Contribution Quality | Frontier Leverage | Feasibility | Validation Focus | Venue Readiness | Overall | Verdict |
|-------|------------------|--------------------|----------------------|-------------------|-------------|------------------|-----------------|---------|---------|
| 1     | 8.0              | 5.5                | 6.0                  | 7.0               | 6.0         | 6.0              | 6.0             | 6.4     | REVISE  |
| 2     | 7.5              | 6.5                | 6.8                  | 8.0               | 7.5         | 8.0              | 6.8             | 7.1     | REVISE  |
| 3     | 8.5              | 6.8                | 6.9                  | 8.2               | 8.0         | 8.3              | 6.4             | 7.4     | REVISE  |

## Round-by-Round Review Record

| Round | Main Reviewer Concerns | Top-2 Issues | Changes | Result |
|-------|------------------------|--------------|---------|--------|
| 1 | Risk 函数凸性错误；行动空间过大；POMDP headline 分散贡献 | Risk 定理错误；5 行动 drift | 改用 adaptive submodularity；砍至 3 行动；二元目标 | 分数 6.4→7.1 |
| 2 | β_0 未具体化；q 是 judge correctness 而非 true label；corollary 公式错 | 观测语义模糊；贡献防御弱 | q 改为 true label；Platt scaling β_0；SC 批处理；修正 corollary | 分数 7.1→7.4 |
| 3 | 定理对 Bayes error 的 submodularity 需更严格证明；固定风险成本保证不自动从预算保证推出 | 定理-claim 对齐；venue readiness | 将成本保证降为经验结果；保持预算保证为定理 | 最终 7.4 |

## Method Evolution Highlights
1. **最重要的简化**: 5 行动 → 3 行动，去掉 rubric refinement 和 evidence retrieval（drift risk）
2. **最重要的机制升级**: 错误的凸性论证 → 正确的 adaptive submodularity 框架
3. **最重要的现代化**: Platt-calibrated β_0 + conformal stop threshold

## Pushback / Drift Log
| Round | Reviewer Said | Author Response | Outcome |
|-------|---------------|-----------------|---------|
| 1 | 加 RL 策略 | 拒绝：贪心有保证，RL 无保证且数据不足 | rejected |
| 2 | q 定义为 judge correctness | 接受：改为 true label | accepted |
| 3 | 固定风险成本保证需要 cover theorem | 接受：降为经验结果 | accepted |

## Remaining Weaknesses
1. **定理严谨性**: Bayes error R(β) = min(β, 1-β) 的 adaptive submodularity 需要更严格的证明（可能需要改用 surrogate utility）
2. **Venue readiness**: 6.4/10 — ICML reviewer 会攻击定理假设的精确性
3. **贡献新颖性防御**: 仍有"经典 VOI + 新应用"的质疑风险

## Output Files
- Review summary: refine-logs/REVIEW_SUMMARY.md
- Final proposal: refine-logs/FINAL_PROPOSAL.md
- Skeleton: refine-logs/skeleton.md

## Next Steps
- Verdict 为 REVISE: 最佳版本已保存为 FINAL_PROPOSAL.md
- 剩余工作集中在定理层：需要严格证明 Bayes error utility 的 adaptive submodularity，或选择一个已有保证的 surrogate
- 建议：在正式写论文前先完成定理证明的数学细节
