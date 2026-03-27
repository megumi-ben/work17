# Research Proposal: How Fragile Are LLM Leaderboards? Quantifying Presentation-Induced Rank Uncertainty

## Problem Anchor
- **Bottom-line problem**: LLM leaderboard 排名基于 judge 点估计，忽略 presentation bias 对 pairwise ranking 的影响
- **Must-solve bottleneck**: 缺少量化 presentation transformations 对 pairwise ranking 影响的方法
- **Non-goals**: 不去偏; 不训练; 不声称 generic bias-robustness
- **Constraints**: CPU/API only, 4 weeks, 1 judge, 1 dataset, 5 models
- **Success condition**: 展示 meaningful fraction of model pairs 排名在 presentation 变换下不稳定; bootstrap coverage verified

## Method Thesis
对模型对进行 2×2 factorial presentation perturbation study (position × anonymization)，量化 presentation-averaged win rate W̄ 及其 uncertainty，构建 dominance graph（用 SCC condensation 处理 cycles）和 admissible rank sets。

## Method

### Estimand
W̄(m,m') = (1/4) Σ_{c∈{00,01,10,11}} W_J(m,m'|c)

### Data Collection
C(5,2)=10 pairs × 80 items × 4 conditions × 3 reps = 9600 API calls

### Two-Layer Inference
**Layer 1**: Within-item permutation test for existence of presentation effects (exact p-value, Holm correction)
**Layer 2**: Clustered paired bootstrap over items for CIs on W̄(m,m') (simultaneous CIs via Bonferroni-bootstrap)

### Dominance Graph + SCC Rank Sets
- Edge m → m' if simultaneous CI(W̄(m,m')) entirely > 0.5
- Compute SCC condensation of dominance graph (handle cycles)
- Rank sets computed on the DAG of SCCs
- Report cycles explicitly as "presentation-unstable clusters"

### 2×2 Factorial Decomposition
Main effects Δ_pos, Δ_anon and interaction Δ_int as effect sizes on W̄

## Evaluation
GPT-4o, MT-Bench 80 items, 5 models, synthetic coverage verification, width-coverage frontier

## Resources: 4 weeks, CPU, ~10000 API calls

## Refinement History
- Round 1 (5.8): conformal approach rejected → switched to randomization inference
- Round 2 (7.4): RI ≠ CI clarified → two-layer approach; partial order → dominance graph
- Round 3 (7.9): SCC condensation for cycles; simultaneous bootstrap CIs
