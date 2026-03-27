# Skeleton: Shift-Aware Selective Conformal Prediction via Distribution Repair

## Problem Anchor
- **Bottom-line problem**: 当测试分布偏移时，conformal prediction 的覆盖保证失效。现有方法要么对所有测试点全局加权（覆盖恢复但预测集过大），要么在可交换性假设下做选择性预测（偏移下失效）。需要一个框架能逐实例决定"预测 vs 拒判"，同时保持有限样本统计保证。
- **Must-solve bottleneck**: 偏移 CP 和选择性 CP 的理论断裂——没有统一框架能同时处理两者。
- **Non-goals**: 不做在线/streaming 设置；不做概念偏移（label shift）；不做模型训练/微调；不需要大规模计算。
- **Constraints**: 理论密集（ICML theory track）；极低计算资源；1.5 天可跑完实验；合成数据 + 1-2 个小型真实数据集。
- **Success condition**: (1) 一个clean的定理证明裁剪=有效选择性CP (2) 一个范式级公式化将选择性预测重新理解为分布修复 (3) 合成+真实实验验证。

## Skeleton

**State A**: 审稿人认为偏移下 CP 和选择性 CP 是两个独立问题。偏移 CP 用加权恢复全局覆盖，选择性 CP 在可交换性下选择拒判。两者交叉点是空白。

**State B**: 审稿人理解到选择性预测本质上就是分布修复——通过拒判修剪目标分布直到与校准分布近似可交换，从而在 accepted 子集上恢复精确覆盖保证。裁剪权重的常见启发式是这个框架的一个自然特例。

**Skeleton Path**:
1. **Step 1**: 偏移下加权 CP 的覆盖退化是由局部有效样本量不足驱动的（不可跳过：建立问题的定量刻画）
2. **Step 2**: 权重裁剪（clipping）如果被重新解释为拒判策略，可以精确恢复 accepted 子集上的选择性覆盖（不可跳过：第一个 warm-up 定理，简洁可记忆）
3. **Step 3**: 更一般地，最优选择性 CP = 最大保留子集使目标分布可修剪到与校准近似可交换（不可跳过：核心范式转换）
4. **Step 4**: IPM 对偶性将这个优化问题转化为 witness 函数上的阈值，给出具体的拒判得分（不可跳过：从理论到算法的桥梁）
5. **Step 5**: 覆盖松弛 O(ε) + 实验验证（不可跳过：定理→实践的可信度）
