# Round 1 Review

**Overall Score**: 6.7/10
**Verdict**: REVISE

## Scores
| Dimension | Score |
|-----------|-------|
| Problem Fidelity | 8/10 |
| Method Specificity | 6/10 |
| Contribution Quality | 7/10 |
| Frontier Leverage | 7/10 |
| Feasibility | 6/10 |
| Validation Focus | 6/10 |
| Venue Readiness | 6/10 |

## Critical Issues
1. g(q) 未精确定义；"affected" 需操作性定义；编辑器接口需明确为 "export rank-k virtual update at layer l"
2. Vanilla conformal prediction 不直接给出 per-edit recall 保证；需切换到 conformal risk control 或明确降为 marginal query-level coverage
3. Scope 过大——主论文应 one model + one editor，第二编辑器仅作兼容性证据
4. 缺少 baselines: gradient norm only, semantic neighborhood heuristic
5. "Distribution-free coverage" overclaim——需缩窄到 "marginal recall over future (edit,query) from same distribution and fixed pool"
