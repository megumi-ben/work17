# Refinement Report

**Problem**: 机器遗忘黑盒验证的信息论下界与白盒最小证书
**Idea**: IDEA-09 Minimax Proxy Certificates
**Date**: 2026-03-19
**Rounds**: 3 / 3 (MAX_ROUNDS)
**Final Score**: 7.9 / 10
**Final Verdict**: REVISE (接近 READY，仅剩定理维度一致性需最终打磨)

## Problem Anchor
- Bottom-line problem: 黑盒遗忘验证是否存在信息论层面的根本脆弱性？
- Must-solve bottleneck: 所有 Q-query 黑盒验证者是否都可被欺骗？
- Success condition: 下界定理 + 白盒证书 + 实证验证

## Skeleton
State A → State B: 从"工程可修复"到"信息论壁垒 + 最小白盒接口"
Path: 验证博弈形式化 → LoRA 不可区分构造 → 查询复杂度下界 → Fisher subspace witness → 实证

## Score Evolution

| Round | Problem Fidelity | Method Specificity | Contribution Quality | Frontier Leverage | Feasibility | Validation Focus | Venue Readiness | Overall | Verdict |
|-------|------------------|--------------------|----------------------|-------------------|-------------|------------------|-----------------|---------|---------|
| 1     | 6                | 4                  | 6                    | 6                 | 5           | 6                | 6               | 5.5     | REVISE  |
| 2     | 8                | 6                  | 8                    | 8                 | 7           | 8                | 7               | 7.4     | REVISE  |
| 3     | 8                | 6                  | 9                    | 9                 | 8           | 8                | 8               | 7.9     | REVISE  |

## Round-by-Round Review Record

| Round | Main Concerns | Top-2 Issues | Changes | Result |
|-------|---------------|--------------|---------|--------|
| 1 | 下界松散; 证书 overclaim; 范围太广 | (1) 定理不够精确 (2) Universal certificate 不可信 | 缩窄到 LoRA; 降级证书; 精化定理 | 大幅改善 |
| 2 | 维度参数不一致; 输出维度未纳入 | (1) r_eff 定义不清 (2) 查询输出维度被忽略 | 引入 m (输出维度); 统一为 √(mQ/p) | 进一步改善 |
| 3 | 维度 bookkeeping 最后一步 | (1) 主定理标量/向量输出统一 | 已在最终版本中体现 | 接近 READY |

## Method Evolution Highlights
1. **最重要的聚焦**: 从"任意深度网络的 universal minimal certificate"缩窄到"LoRA 模型的 restricted witness"——这一改变使 Contribution Quality 从 6 跃升至 9
2. **最重要的机制升级**: 从粗糙的 gradient trace 升级为 adapter-space Fisher subspace discrepancy——捕捉方向信息而非仅幅度
3. **最重要的现代化**: 整个理论和实验框架锚定在 LoRA/PEFT 上，而非通用参数空间

## Remaining Weaknesses
- Method Specificity 仍为 6：定理维度参数（mQ vs p）在标量/向量输出场景间的统一表述需最后打磨
- 白盒 witness 的充分性证明需要更严格的信息几何论证
- 8B LLM 实验的工程可行性需实际验证

## Next Steps
- 最终打磨定理维度表述（标量输出先行，向量输出作 corollary）
- 实现 shallow-masking 攻击并验证黑盒 proxy 确实失败
- 实现 adapter Fisher subspace discrepancy 并验证检测能力
