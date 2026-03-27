# Refinement Report

**Problem**: 固定评测预算下，什么赛制和聚合器能最稳地从有偏非传递 LLM judge 中恢复模型真实排序
**Initial Approach**: Swiss 赛制 + Debiased Copeland
**Date**: 2026-03-20
**Rounds**: 2 / 3 (MAX_ROUNDS)
**Final Score**: 8.65 / 10
**Final Verdict**: READY

## Problem Anchor
- 核心问题：固定预算 B 下，什么赛制+聚合器从有偏非传递 LLM judge 中最优恢复排序
- 瓶颈：位置交换缺乏极小极大保障；赛制设计未引入 LLM 评测
- 成功条件：(1) Debiased Copeland 最优性 + 2× 不可避免性；(2) 效率增益 2×+

## Skeleton
State A → State B via: 噪声模型 → Swap-and-Agree Lemma → 偏差退化 → Debiased Copeland 最优性 → 赛制效率 → 实验验证

## Output Files
- Review summary: refine-logs/REVIEW_SUMMARY.md
- Final proposal: refine-logs/FINAL_PROPOSAL.md
- Skeleton: refine-logs/skeleton.md

## Score Evolution

| Round | Problem Fidelity | Method Specificity | Contribution Quality | Frontier Leverage | Feasibility | Validation Focus | Venue Readiness | Overall | Verdict |
|-------|------------------|--------------------|----------------------|-------------------|-------------|------------------|-----------------|---------|---------|
| 1     | 9                | 7                  | 8                    | 7                 | 9           | 7                | 8               | 7.8     | REVISE  |
| 2     | 9                | 9                  | 9                    | 7                 | 9           | 8                | 9               | 8.65    | READY   |

## Round-by-Round Review Record

| Round | Main Reviewer Concerns | Top-2 Issues Targeted | What Was Changed | Result |
|-------|-------------------------|-----------------------|------------------|--------|
| 1 | (1) Disagreement 处理规则不精确; (2) Theorem 2 证明策略模糊; (3) 缺少 ablation | (1) 精确化算法; (2) 建立 Swap-and-Agree Lemma | 引入 Swap-and-Agree Lemma (e^{2x} 比值性质); 简化算法; 加入 3 实验+3 ablation | resolved |
| 2 | Minor: 非 logistic 推广; 与 P01 对比 | N/A (score >= threshold) | N/A | READY |

## Final Proposal Snapshot
- **Title**: Debiased Swiss Tournaments for LLM Evaluation
- **核心理论**: Swap-and-Agree Lemma — 位置交换+一致性判定利用 logistic 充分统计量性质消除偏差 (P(agree i)/P(agree j) = e^{2(s_i-s_j)})
- **3 个定理**: (1) 偏差退化 Θ(δ²n/B); (2) Debiased Copeland 恢复无偏速率; (3) 2× 不可避免
- **方法**: Debiased-Swiss = Swiss 配对 + Swap-and-Agree + Copeland 聚合
- **预期结果**: 比随机配对节省 50%+ 评测预算

## Method Evolution Highlights
1. **最重要的简化**: 去掉显式偏差估计 δ̂ → Swap-and-Agree 天然消除偏差，不需要任何参数估计
2. **最重要的机制升级**: 从 "模糊的后验概率处理" → "精确的 Swap-and-Agree Lemma (e^{2x} 比值性质)"
3. **最重要的理论深化**: 从 "证明去偏 Copeland 大致有效" → "精确的 2× 不可避免性下界 (Fano 不等式)"

## Pushback / Drift Log
| Round | Reviewer Said | Author Response | Outcome |
|-------|---------------|-----------------|---------|
| 1 | 加入 Frontier Leverage | 维持黑盒使用 LLM judge（理论纯度） | 保持 |
| 1 | 预算紧张时单向比较 | 删除该规则（破坏理论保障） | 删除 |

## Remaining Weaknesses
1. Swap-and-Agree Lemma 精确成立需要 logistic 链接函数；对一般链接函数的推广需要进一步分析
2. Swiss 配对效率的命题目前仅为 conjecture（P16 有仿真证据但无理论证明）
3. 真实 LLM judge 实验的 ground truth 依赖 Chatbot Arena 排名（本身有噪声）

## Raw Reviewer Responses

<details>
<summary>Round 1 Review</summary>
见 refine-logs/round-1-review.md
</details>

<details>
<summary>Round 2 Review</summary>
见 refine-logs/round-2-review.md
</details>

## Next Steps
- Verdict: READY — 提案已达到 venue-ready 水平
- 可直接进入实验规划和论文撰写阶段
- 建议优先完成 Swap-and-Agree Lemma 的完整证明和 Theorem 1-3 的形式化
