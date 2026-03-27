# Review Summary: IDEA-02

**问题**: 熵最小化 TTA 与校准的理论不兼容性
**日期**: 2026-03-19
**轮次**: 3/3
**最终分数**: 7.4/10
**最终裁决**: REVISE

## Overall Evolution
- 方法从模糊的梯度分解 → 精确的 logit-space temperature sharpening theorem
- 贡献从分散 (theorem + decomposition + monitor) → 聚焦 (one theorem + supporting lemma + corollary)
- 实验从 benchmark sweep → 最小化验证 (synthetic boundary + one real dataset trend)
- 架构依赖从 BN-specific → logit-level (适用于任何架构)
