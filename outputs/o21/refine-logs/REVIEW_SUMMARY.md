# Review Summary — IDEA-05: Verifier Collapse Maps

**Problem**: 过程验证器在高复杂度区间是否与推理器共同退化？
**Initial Approach**: 构造可控任务族，绘制 verifier collapse map
**Date**: 2026-03-19
**Rounds**: 3 / 3 (MAX_ROUNDS)
**Final Score**: 7.3 / 10
**Final Verdict**: REVISE

## Problem Anchor
PRM 在高复杂度推理任务中是否与推理器一同退化？现有计算最优 TTC 策略的 verifier 恒稳假设是否存在系统性偏差？

## Skeleton
State A: 审稿人相信 verifier 比 generator 稳定
State B: 审稿人理解 verifier 与 reasoner 共同退化，可通过 selective trust 缓解
Skeleton: 隐含假设 → 可控任务族 → Δ_select collapse → 策略偏差 → selective trust

## Round-by-Round Resolution Log

| Round | Main Reviewer Concerns | What This Round Simplified | Top-2 Issues | Solved? | Remaining Risk |
|-------|------------------------|---------------------------|--------------|---------|----------------|
| 1 | 任务族未定义；定理错误；贡献散；scope 太大 | 引入 Δ_select 中心对象；承诺算术推导任务；scope 减半 | 任务族规格 + 贡献聚焦 | Partial | 理论仍不准确 |
| 2 | 两类高斯模型不产生负 Δ_select；transfer 机制粗糙 | 三类 score 模型；transfer 降为 trend-only | 理论模型 + transfer 定义 | Partial | deceptive negative 可能不够逼真 |
| 3 | deceptive negatives 可能对全上下文 PRM 不够逼真；nominal D vs empirical pool composition gap | — (MAX_ROUNDS) | 逼真 deceptive 构造 + empirical pool bridge | Unresolved | 核心遗留 |

## Overall Evolution
- 方法从散乱的多指标分析聚焦到单一中心对象 Δ_select
- 贡献从 5 个并行降到 1 主 1 辅
- Scope 从 3+ reasoner × 3+ PRM 减到 2×2
- 理论从错误的 ε > 1-1/K 修正为三类 score 模型
- 未解决: deceptive negative 的逼真度和 theory-experiment bridge

## Final Status
- Anchor status: preserved
- Focus status: tight
- Modernity status: appropriately frontier-aware
- Skeleton completeness: Step 2 (deceptive construction) 仍有弱点
- Strongest parts: 中心对象定义、scope 控制、实验矩阵设计
- Remaining weaknesses: deceptive negative 逼真度; empirical pool composition vs nominal D
