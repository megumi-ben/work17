# Refinement Report

**问题**: 熵最小化 TTA 与校准的理论矛盾
**初始方法**: 推导熵梯度分解，证明 phase boundary
**日期**: 2026-03-19
**轮次**: 3 / 3 (MAX_ROUNDS)
**最终分数**: 7.4 / 10
**最终裁决**: REVISE（达到 MAX_ROUNDS，使用最高分版本）

⚠️ 达到 MAX_ROUNDS (3) 但未达到 score threshold (9/10)。最高分 7.4/10 来自 Round 3。使用该版本作为最终提案。

## Problem Anchor
[见 FINAL_PROPOSAL.md — 始终不变]

## Skeleton
State A: 审稿人认为过度自信是工程问题
State B: 这是数学必然——模糊区域 entropy min 与 calibration 不兼容
Path: Logit 分解 → Temperature 分析 → Binary theorem → K-class extension → 实验 → Skip rule

## Output Files
- Review summary: refine-logs/REVIEW_SUMMARY.md
- Final proposal: refine-logs/FINAL_PROPOSAL.md
- Skeleton: refine-logs/skeleton.md

## Score Evolution

| 轮次 | 问题忠实度 | 方法具体性 | 贡献质量 | 前沿利用 | 可行性 | 验证聚焦 | 会议就绪 | 总分 | 裁决 |
|------|-----------|-----------|---------|---------|-------|---------|---------|------|------|
| 1    | 8         | 4         | 6       | 5       | 5     | 6       | 5       | 5.5  | REVISE |
| 2    | 9         | 5         | 7       | 6       | 6     | 8       | 6       | 6.6  | REVISE |
| 3    | 9         | 7         | 8       | 7       | 6     | 8       | 6       | 7.4  | REVISE |

## Round-by-Round Review Record

| 轮次 | 主要审稿人关注点 | Top-2 Issues | 主要修改 | 结果 |
|------|-----------------|-------------|---------|------|
| 1 | G_disc/G_shrink 未定义; BN-specific; 范围过大 | (1) 定理不具体 (2) 声明范围过大 | Logit-space 重参数化; 缩窄到 temperature sharpening; demote 梯度分解为 lemma | 方法具体性 4→5, 贡献质量 6→7 |
| 2 | 定理仍 overclaim; τ* 依赖不可观测量; bridge 不够硬 | (1) "任何 entropy-reducing 更新"过强 (2) τ* 不 operational | 切换到 conditional expected Brier; binary first 再 K-class; 分离理论/操作阈值 | 方法具体性 5→7, 贡献质量 7→8 |
| 3 | Bridge lemma 是最弱环节; 可行性仍略紧 | (1) Entropy gradient ≠ temperature scaling 是攻击面 (2) 提案略过于宏大 | 将 bridge 降为经验 observation; 精简提案 | 总分 6.6→7.4 |

## Method Evolution Highlights
1. **最重要的简化**: 从"任何 entropy-reducing 更新"缩窄到"temperature-equivalent sharpening"——使定理可证明
2. **最重要的机制升级**: 在 logit space 定义径向/切向分解，用 temperature 等价性直接计算 Brier Score 导数
3. **最重要的现代化**: 实验从 BN-based TTA 转向 ViT-B/16 + frozen features + head adaptation

## Pushback / Drift Log
| 轮次 | 审稿人说 | 作者回应 | 结果 |
|------|---------|---------|------|
| 1 | 应该去掉 BN-specific 语言 | 接受——重新在 logit space 表述 | 采纳 |
| 2 | "任何 entropy-reducing 更新"太强 | 接受——缩窄到 temperature sharpening | 采纳 |
| 3 | Bridge lemma 不应是 hard claim | 接受——降为经验 observation | 采纳 |

## Remaining Weaknesses
1. **Entropy gradient → temperature bridge** 仍是最弱环节——经验观察而非证明
2. **可行性**: 5-6 人周对完整 binary + K-class + real 验证偏紧
3. **Venue readiness**: 需要定理完全 airtight 才能过 ICML 理论审稿人

## Next Steps
- 裁决为 REVISE: 最佳版本已保存在 FINAL_PROPOSAL.md。剩余弱点已记录。
- 建议: 先完成 binary theorem 的完整证明，验证 synthetic 实验对齐，再决定 K-class 扩展的深度。
