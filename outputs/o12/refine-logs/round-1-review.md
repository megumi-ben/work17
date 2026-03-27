# Round 1 Review

**Score**: 6.2/10
**Verdict**: REVISE

## Scores
| Dimension | Score | Weight |
|-----------|-------|--------|
| Problem Fidelity | 6 | 15% |
| Method Specificity | 5 | 25% |
| Contribution Quality | 7 | 25% |
| Frontier Leverage | 7 | 15% |
| Feasibility | 6 | 10% |
| Validation Focus | 7 | 5% |
| Venue Readiness | 6 | 5% |

## Critical Issues
1. Conflating activation-space shortcut directions with parameter-space gradients — g_L is ill-posed as written
2. Shortcut subspace should be defined on DPO-relevant pairwise difference features Δh, not standalone hidden states

## Important Issues
1. Start with length only; sycophancy labels are not simple heuristics
2. Claims too strong relative to what method can justify
