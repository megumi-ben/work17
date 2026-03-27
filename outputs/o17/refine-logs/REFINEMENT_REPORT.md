# Refinement Report

**Problem**: 推理增强系统性增加幻觉率，缺乏统一机制解释
**Initial Approach**: 用 pretraining support likelihood 量化推理链偏离预训练分布的程度
**Date**: 2026-03-19
**Rounds**: 3 / 3 (MAX_ROUNDS)
**Final Score**: 8.0 / 10
**Final Verdict**: REVISE（MAX_ROUNDS 达到，使用最佳版本）

## Problem Anchor
推理增强（RL 或长 CoT）系统性增加幻觉率，现有解释无法统一 training-time 和 test-time。需统一、可测量、可操作的机制解释。

## Skeleton
State A → State B: 从"RL 不稳定 / overthinking 是不同现象"到"共享 TSD 机制信号，temporal precedence 支持，gated 干预验证"

## Output Files
- Review summary: refine-logs/REVIEW_SUMMARY.md
- Final proposal: refine-logs/FINAL_PROPOSAL.md
- Skeleton: refine-logs/skeleton.md

## Score Evolution

| Round | Problem Fidelity | Method Specificity | Contribution Quality | Frontier Leverage | Feasibility | Validation Focus | Venue Readiness | Overall | Verdict |
|-------|------------------|--------------------|----------------------|-------------------|-------------|------------------|-----------------|---------|---------|
| 1 | 6 | 5 | 6 | 7 | 6 | 5 | 6 | 5.9 | REVISE |
| 2 | 7 | 8 | 6 | 8 | 8 | 8 | 7 | 7.3 | REVISE |
| 3 | 8 | 8 | 8 | 8 | 7 | 9 | 8 | 8.0 | REVISE |

## Round-by-Round Review Record

| Round | Main Reviewer Concerns | Top-2 Issues Targeted | What Was Changed | Result |
|-------|-------------------------|-----------------------|------------------|--------|
| 1 | 三 proxy+三 intervention = toolkit; overclaim pretraining access | 过多组件; overclaim | PPL-S 作为唯一 proxy (→TSD); 明确 operational proxy; 窄化任务 | 5.9→7.3 |
| 2 | TSD predictive 但非 mechanistic; mitigation 不验证 mechanism | 缺 temporal precedence; 缺 matched baselines | 增加 k*<h* 分析; 增加 3 个 matched baselines | 7.3→8.0 |
| 3 | k* 对 τ 敏感; h* 需精确定义 | τ robustness; h* protocol | 增加 τ sweep + lead-lag; 锁定 claim-level h* 协议 | 达 MAX_ROUNDS |

## Final Proposal Snapshot
- 一个核心可测对象: Trajectory Support Decay (TSD) — base model 对推理步骤的 length-normalized, style-normalized negative log-likelihood
- 三项证据: (1) partial correlation 控制 difficulty/length; (2) temporal precedence k* < h*; (3) TSD-gated 干预优于 matched baselines
- Training-time 作为 secondary observation，非核心 claim

## Method Evolution Highlights
1. **最重要的简化**: 从 3 proxy + 3 intervention 缩减到 1 proxy + 1 intervention + 3 matched baselines
2. **最重要的机制升级**: 增加 temporal precedence analysis，将 TSD 从 predictive 提升到 mechanism-level
3. **最重要的定位精化**: 明确 base model likelihood 是 operational proxy 而非 pretraining 直接测量

## Pushback / Drift Log
| Round | Reviewer Said | Author Response | Outcome |
|-------|---------------|-----------------|---------|
| 2 | 软化 training-time claim | 接受: primary = test-time, secondary = checkpoint | Accepted |
| 3 | checkpoint 比较移至附录 | 接受: 保持短 section 或附录 | Accepted |

## Remaining Weaknesses
1. k* 对 τ 的 robustness 尚需实际数据验证
2. h* 标注协议的 inter-annotator agreement 未确定
3. 未达到 9/10 阈值——Contribution Quality 和 Venue Readiness 各差 1-2 分
4. Pseudo-novelty risk: 写作时需强调 temporal precedence + mechanism-validating intervention 而非 likelihood scoring
