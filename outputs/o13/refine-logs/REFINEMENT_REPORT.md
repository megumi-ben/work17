# Refinement Report: IDEA-02 — Stale but Stable

**问题**: 多 agent 共享记忆中 read freshness 对集体锁定的因果效应
**初始方法**: 多版本共享记忆 + 一致性策略操纵
**日期**: 2026-03-18
**轮次**: 3 / 3 (MAX_ROUNDS)
**最终评分**: 8.1 / 10
**最终裁决**: READY

## Problem Anchor
- 根本问题: 共享记忆的一致性策略如何影响集体行为漂移？
- 必须解决的瓶颈: 缺乏因果实验证据
- 非目标: 不构建新架构、不做 adaptive controller
- 成功条件: U-shape 在控制 token budget 和随机多样性后显著

## Skeleton
State A: 审稿人默认强一致性最优
State B: 审稿人理解到 read freshness 与 lock-in 非单调；lagged reads 提供结构化纠错窗口
Path: 强一致性有隐性代价 → 早期错误+强一致=锁定 → Lagged reads 保留正确少数派 → τ* 方向可预测 → 因果实验验证

## Output Files
- Skeleton: `refine-logs/skeleton.md`
- Final proposal: `refine-logs/FINAL_PROPOSAL.md`
- Review summary: `refine-logs/REVIEW_SUMMARY.md`

## Score Evolution

| Round | Problem Fidelity | Method Specificity | Contribution Quality | Frontier Leverage | Feasibility | Validation Focus | Venue Readiness | Overall | Verdict |
|-------|------------------|--------------------|----------------------|-------------------|-------------|------------------|-----------------|---------|---------|
| 1     | 8                | 6                  | 7                    | 7                 | 6           | 6                | 6               | 6.7     | REVISE  |
| 2     | 8                | 8                  | 8                    | 8                 | 7           | 8                | 6               | 7.7     | REVISE  |
| 3     | 9                | 8                  | 8                    | 8                 | 7           | 9                | 8               | 8.1     | READY   |

## Round-by-Round Review Record

| Round | 主要审稿人意见 | Top-2 问题 | 做了什么改变 | 结果 |
|-------|---------------|-----------|-------------|------|
| 1 | IV 定义不精确；eval 太宽；story 混杂 | (1) CAUSAL 不可区分 (2) 3 tasks × 多 baselines 过宽 | 删 CAUSAL；聚焦 1 primary + 1 transfer；τ* 降级为 heuristic；structured outputs | 7.7 |
| 2 | framing 超出 IV 范围；summarizer 是潜在混淆因素 | (1) title/claim 超出 read-lag (2) summarizer confound | 重新命名为 "Read Freshness vs Lock-In"；固定确定性摘要器；pre-register 1 primary endpoint；加 scope limitation | 8.1 READY |

## Method Evolution Highlights
1. **最重要的简化**: 删除 CAUSAL 条件和多个 baselines，将 3 task × 6 τ × 多 baseline 收敛为 1 primary + 1 transfer + 1 non-injection
2. **最重要的机制升级**: 从模糊的"一致性策略"到精确的"Read-Lag Policy L(τ)"操作定义
3. **最重要的 claim 控制**: 从"强一致性增加漂移"到"read freshness 与 lock-in 在版本化摘要记忆中非单调"——scope-experiment alignment

## Pushback / Drift Log
| Round | 审稿人说 | 作者回应 | 结果 |
|-------|---------|---------|------|
| 1 | 加更多 tasks | 拒绝——深度>广度 | 保持 1+1 |
| 2 | 不要 claim consistency broadly | 接受——重命名为 Read Freshness | 采纳 |

## Remaining Weaknesses
1. Lock-in Fraction 需在注入后窗口精确定义（minor，执行时处理）
2. 摘要器虽确定性但仍可能系统性偏向——需 sanity check
3. τ* heuristic 的预测力可能有限——已降级为分析工具

## Next Steps
- READY: 提案已达到 venue-ready 标准，可直接进入实验执行
- 建议先做 pilot sweep 确认 U-shape 存在性，再投入 full seed count
