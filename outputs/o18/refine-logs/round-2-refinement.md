# Round 2 Refinement

## Problem Anchor
[不变]

## Top-2 Issues

### Issue 1: 观测语义和 β_0 未锁定
- 修复：q 重定义为真实二元标签（样本质量好/差），非 "Judge 是否与人工一致"
- β_0 使用 Platt scaling 校准 Judge 输出 logit → P(q=1|x)
- Self-consistency 批处理为单一行动：执行 k=5 次采样，输出多数投票结果作为单次二元观测
- 修正 corollary 为正确形式

### Issue 2: 贡献新颖性防御 + 理论-claim 对齐
- Primary framing: fixed-risk cost minimization（与 Problem Anchor 一致）
- Theorem 框架选 cost-sensitive adaptive submodularity（Golovin & Krause 的 coverage function variant）
- 新颖性防御：不是"标准 VOI + 新应用"，而是证明 LLM 评测的特殊结构（heterogeneous judge channels + conditional independence）使得理论保证成立
