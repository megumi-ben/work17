# Refinement Report — IDEA-06

**Problem**: LLM agent 工具输出验证的 pre-verbal 隐状态信号
**Initial Approach**: 构建匹配损坏 benchmark + 逐层探测 + 因果消融
**Date**: 2026-03-18
**Rounds**: 3 / 3 (MAX_ROUNDS)
**Final Score**: 8.2 / 10
**Final Verdict**: REVISE (未达 9/10 阈值，但无概念性阻碍)

## Problem Anchor
[与 FINAL_PROPOSAL.md 中相同]

## Skeleton
State A: 审稿人认为工具验证 = 文本批评阶段
State B: 隐状态中存在 pre-verbal error-handling direction，因果地调节 accept/retry
Path: 文本瓶颈 → 先验证据 → 匹配损坏 → 方向识别+decoupling → 因果中介+控制 → 边界

## Output Files
- Review summary: `refine-logs/REVIEW_SUMMARY.md`
- Final proposal: `refine-logs/FINAL_PROPOSAL.md`
- Skeleton: `refine-logs/skeleton.md`

## Score Evolution

| Round | Problem Fidelity | Method Specificity | Contribution Quality | Frontier Leverage | Feasibility | Validation Focus | Venue Readiness | Overall | Verdict |
|-------|------------------|--------------------|----------------------|-------------------|-------------|------------------|-----------------|---------|---------|
| 1     | 7                | 6                  | 6                    | 8                 | 6           | 5                | 6               | 6.4     | REVISE  |
| 2     | 9                | 7                  | 7                    | 8                 | 8           | 8                | 7               | 7.6     | REVISE  |
| 3     | 9                | 8                  | 8                    | 8                 | 8           | 9                | 8               | 8.2     | REVISE  |

## Round-by-Round Review Record

| Round | Main Concerns | Top-2 Issues | Changes | Result |
|-------|---------------|--------------|---------|--------|
| 1 | 贡献散(benchmark+probing+causal)；范围过广(4×4)；因果细节不足 | (1) 贡献散焦 (2) 范围过广 | 收窄为因果表征论文；2 tools × 2 errors；3 结果结构 | 6.4→7.6 |
| 2 | 方向可能是 policy/anomaly axis；uncertainty 控制离分布太远 | (1) 识别不干净 (2) 控制不 in-domain | 加 decoupling test；in-domain 控制；单模型 | 7.6→8.2 |
| 3 | 固定行为子集可能小；action parser 选择偏差；truncation 长度泄漏 | (无新 round，MAX_ROUNDS) | — | 8.2 (final) |

## Method Evolution Highlights
1. **最重要的聚焦**: 从 "ToolMind Benchmark paper (4×4 矩阵 + probing + causal)" → "因果表征研究 (2×2 + singular claim)"
2. **最重要的机制升级**: 加入 decoupling test (固定行为子集内探针精度)，将 claim 从 "wrongness direction" 安全缩窄为 "error-handling direction"
3. **最重要的控制升级**: 从 off-distribution QA uncertainty → in-domain hard-correct + ambiguous-correct + surface baseline + length/EOS baseline

## Pushback / Drift Log
| Round | Reviewer Said | Author Response | Outcome |
|-------|---------------|-----------------|---------|
| 1 | 应加 downstream demo | 拒绝——non-goal 中明确排除 | Rejected (anchor preserved) |
| 2 | 测试迁移到 web search | 移入 appendix，非核心 claim | Accepted as appendix |
| 3 | fixed-action 子集可能太小 | 接受——报告样本量和统计效力 | Accepted with caveat |

## Remaining Weaknesses
1. fixed-action 子集 (corrupted-but-accepted, correct-but-retried) 可能因样本量不足导致 decoupling test 统计效力弱
2. action parser coverage 需要实际数据验证——AMBIGUOUS 比例可能较高
3. truncation 的 length/EOS 泄漏风险需要 matched 长度约束和 EOS-only baseline 双重保证
4. 最终分数 8.2/10 未达 9/10 阈值，但所有维度 ≥ 8，审稿人确认无概念性阻碍

## Next Steps
- REVISE verdict: 最佳可用版本已保存为 FINAL_PROPOSAL.md
- 剩余弱点已记录，可在实际实验中逐步解决
- 建议直接进入实验阶段——proposal 已足够具体可实现
