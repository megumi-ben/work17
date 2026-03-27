# Round 1 Review

**Score**: 5.6/10 | **Verdict**: REVISE

| Dimension | Score |
|-----------|-------|
| Problem Fidelity | 6 |
| Method Specificity | 4 |
| Contribution Quality | 6 |
| Frontier Leverage | 6 |
| Feasibility | 6 |
| Validation Focus | 8 |
| Venue Readiness | 5 |

**Top Issues**:
1. D_i is permutation-invariant → calibration story is degenerate as written (CRITICAL)
2. Claim about detecting "unknown biases" is over-scoped; method only tests within chosen G (CRITICAL)

**Key Fixes Required**:
- Commit to one exact setting with one statistic and one calibration method
- Narrow claim to "unified audit over predefined symmetry family"
- Pick one aggregation rule (not three options)
- Split exact symmetries from approximate perturbations
