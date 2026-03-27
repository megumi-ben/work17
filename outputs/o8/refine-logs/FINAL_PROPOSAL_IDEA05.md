# Research Proposal: Copula-Scored Conformal Aggregation for Multi-Judge LLM Evaluation

## Problem Anchor
- **Bottom-line problem**: 多 LLM judge 聚合时，共享偏差导致朴素集成在联合失败场景下低估风险。
- **Must-solve bottleneck**: 朴素聚合分数（均值/多数投票）在 judge 共享盲点上产生虚假自信——这是聚合分数设计问题，非 CP 效度问题。
- **Non-goals**: 不修复单 judge CP；不训练新 judge。
- **Constraints**: J=3 judges; 校准集 ~500; pairwise preference labels; target ICML。

## Dominant Contribution
基于 survival copula 的非一致性评分设计，用于多 judge conformal selective classification。在 judge 共享盲点上实现更好的 coverage-abstention tradeoff。

## Method

### Label Space & Score
- Pairwise preference: judge j 输出 p_j(y) ∈ [0,1]
- 非一致性: e_j(y) = 1 - p_j(y)

### Two-Stage Protocol
**Fit split (~250)**: 拟合 Clayton survival copula (1 参数 θ)
**Calibration split (~250)**: 计算 copula score s(x,y) = -log Ĉ_surv(1-F̂_1(e_1(y)), ..., 1-F̂_J(e_J(y)); θ̂)

### Conformal Set
C(x) = {y ∈ {A,B} : s(x,y) ≤ q_α}
|C|=2 → abstain, |C|=1 → predict

### Theoretical Results
- **定理 1**: 标准 split CP 精确边际覆盖（因 copula 在 fit split 固定）
- **命题 1 (Score Dominance)**: 在 θ>0（正上尾依赖）下，copula score 对 shared-blind-spot 项赋予更高非一致性，使其更可能被 abstain

## Evaluation
- Synthetic: 控制尾部依赖强度 θ∈{0,0.5,1,2,5}
- Real: GPT-4o + Claude-3.5 + Gemini-2.0 on WildBench
- 6 Baselines: sum, max, logsumexp, logistic regression, CARE+CP, majority vote
- Key metric: worst-group coverage-abstention tradeoff on pre-specified shared-blind-spot slices
- Scale: LARGE (10-12 weeks), Compute: MEDIUM
