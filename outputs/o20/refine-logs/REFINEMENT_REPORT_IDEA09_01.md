# Refinement Report

**Problem**: 长上下文中"证据定位失败"与"证据使用失败"的可分离建模
**Initial Approach**: IDEA-09(可辨识性理论) + IDEA-01(BiPPL诊断)合并
**Date**: 2026-03-19
**Rounds**: 3 / 3 (MAX_ROUNDS)
**Final Score**: 8.4 / 10
**Final Verdict**: REVISE (⚠️ 达到 MAX_ROUNDS 未达 threshold 9/10，使用最高分版本)

## Problem Anchor
长上下文LLM性能退化来自两类不同失败——"证据定位失败"和"证据使用失败"——但现有方法无法区分。

## Skeleton
State A: 审稿人默认task score可直接归因失败类型
State B: 审稿人认识到统计上不可辨识，但干预下可近似辨识
Path: 操作化定义 → 不可辨识性 → 近似可辨识性 → BiPPL → 实证

## Score Evolution

| Round | Problem Fidelity | Method Specificity | Contribution Quality | Frontier Leverage | Feasibility | Validation Focus | Venue Readiness | Overall | Verdict |
|-------|------------------|--------------------|----------------------|-------------------|-------------|------------------|-----------------|---------|---------|
| 1     | 7                | 5                  | 6                    | 8                 | 6           | 7                | 6               | 6.4     | REVISE  |
| 2     | 8                | 6                  | 8                    | 8                 | 6           | 8                | 7               | 7.2     | REVISE  |
| 3     | 9                | 8                  | 8                    | 9                 | 8           | 9                | 8               | 8.4     | REVISE  |

## Round-by-Round Review Record

| Round | Main Concerns | Top-2 Issues | Changes | Result |
|-------|---------------|--------------|---------|--------|
| 1 | 方法不够具体；定理过于trivial；输出过度承诺 | (1)BiPPL算法级定义缺失 (2)理论需近似识别版本 | 加定理2'(近似可辨识性)；完整伪代码；收窄范围；弃权机制 | 6.4→7.2 |
| 2 | logprob≠P(correct)；δ̂定位模糊；denominator不稳定 | (1)MCQ-first解决概率语义 (2)δ̂诚实定位为proxy | MCQ格式；mandatory abstain；partial identification；rank-based比较 | 7.2→8.4 |
| 3 | P_guess假设需显式化；interval构造需形式化 | [最终轮，已收敛] | — | 8.4 (final) |

## Method Evolution Highlights
1. **最重要的收紧**: 从"通用长上下文诊断"收窄为"MCQ格式+near-unique evidence"——消除了logprob语义问题
2. **最重要的理论升级**: 加入定理2'(近似可辨识性)——使论文从"代数恒等式"升级为"鲁棒分析"
3. **最重要的诚实声明**: δ̂是sensitivity proxy不是bound estimator；输出是连续分数不是标签

## Remaining Weaknesses
- A0假设(失败=猜测)未完全形式化——需在论文中作为显式假设
- Interval construction rule需要从定理推导，不能只是伪代码
- 跨API的logprob可比性仍是practical concern

## Output Files
- Review summary: refine-logs/REVIEW_SUMMARY.md (not written separately — covered here)
- Final proposal: refine-logs/FINAL_PROPOSAL.md
- Skeleton: refine-logs/skeleton.md
