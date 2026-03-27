# Refinement Report: IDEA-08

**问题**: 域偏移下仅最后层无标注校准
**方法**: Distributionally Robust Bias Recalibration
**日期**: 2026-03-20
**轮数**: 3 / 3 (MAX_ROUNDS)
**最终分数**: 7.0 / 10
**最终裁决**: REVISE（已达 PROCEED 阈值 7.0，但未达 READY 阈值 9.0）

## Problem Anchor
[见 FINAL_PROPOSAL.md]

## Score Evolution

| 轮次 | Problem Fidelity | Method Specificity | Contribution Quality | Frontier Leverage | Feasibility | Validation Focus | Venue Readiness | Overall | Verdict |
|------|------------------|--------------------|----------------------|-------------------|-------------|------------------|-----------------|---------|---------|
| 1    | 6                | 5                  | 6                    | 7                 | 6           | 6                | 6               | 5.9     | REVISE  |
| 2    | 6                | 6                  | 7                    | 8                 | 6           | 8                | 6               | 6.7     | REVISE  |
| 3    | 7                | 6                  | 7                    | 8                 | 8           | 8                | 6               | 7.0     | REVISE  |

## Round-by-Round Review Record

| 轮次 | 主要审稿人关注 | Top-2 Issues | 主要变更 | 结果 |
|------|---------------|-------------|---------|------|
| 1 | 凸性声称不可信; Brier ≠ calibration; ρ-adaptive 稀释焦点 | 凸性错误 + 证书脱节 | 限制为 bias-only; 添加 Brier 分解; 移除 ρ-adaptive | 部分解决 |
| 2 | 凸性仍错（Brier 对 bias 不全局凸）; 证书 scope 过强 | 凸性定理仍错 + 证书 overclaim | 删除凸性定理; 替换为光滑性+多起点; 精确定界 scope | 部分解决 |
| 3 | Ambiguity set 定义不一致 (joint vs conditional KL); 新颖性需诚实定位 | 形式化一致性 + 新颖性定位 | 改为 conditional KL; 诚实定位为应用级合成 | 达标 7.0 |

## Method Evolution Highlights
1. **最重要简化**: 从 full (W,b) 限制为 bias-only Δb ∈ R^K
2. **最重要机制升级**: 证书-优化解耦——证书对任何可行解有效，不需全局最优
3. **最重要诚实化**: 删除虚假凸性定理，替换为光滑性命题

## Remaining Weaknesses
1. Ambiguity set 形式化需最终检查 conditional KL vs joint KL 的一致性
2. Venue readiness 仍为 6/10——需精确定理措辞
3. Method Specificity 仍为 6/10——dual 推导细节需补齐

## 最终提案摘要
- KL-DRO bias recalibration: 只动 K 个 bias 参数
- 4 个定理/命题: strong duality + 条件证书 + Brier→reliability + 优化实践
- 证书-优化解耦是核心理论创新
- Scale: SMALL, CPU on cached logits

## Next Steps
- 裁决为 REVISE: 最佳版本已保存为 FINAL_PROPOSAL.md
- 剩余弱点已记录
- 后续 /idea-refine 可针对 ambiguity set 形式化和定理措辞继续精炼
