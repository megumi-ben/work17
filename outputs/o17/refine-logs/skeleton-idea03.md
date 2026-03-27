# Skeleton: Pseudo-Conformal TTA from Prediction-Set Stability

## Problem Anchor
- **Bottom-line problem**: Conformal prediction 在分布漂移下覆盖保证失效，而现有 TTA 方法不提供任何覆盖保证。CP 与 TTA 两个领域几乎完全分离。
- **Must-solve bottleneck**: 无标签 TTA 设定下，能否利用 conformal prediction 的框架提供某种形式的覆盖控制？
- **Non-goals**: 不追求无条件覆盖保证（已被证明一般不可能）；不追求 SOTA 分类准确率
- **Constraints**: ICML；方法+理论贡献；需与 CUI/EACP 等近邻工作明确区分
- **Success condition**: (1) 理论上建立 set stability 与 coverage 的联系；(2) 实验上在覆盖率-集合大小-准确率 Pareto front 上优于 CUI/EACP

## Skeleton
**State A**: 审稿人认为 CP 和 TTA 是两个不同的问题——CP 在漂移下需要标签来重校准，TTA 不关心覆盖保证。
**State B**: 审稿人认识到可以用 prediction-set stability 作为无标签代理信号来驱动 TTA，使适配后的模型在 CP 框架下有更好的覆盖-效率 tradeoff。

**Path**:
- Step 1: 形式化 "set stability" 的度量（augmentation/view 一致的预测集不变性）
- Step 2: 理论联系——在什么假设下 set stability 隐含 coverage 保持/改善
- Step 3: 将 set stability 作为可微损失嵌入 TTA 优化
- Step 4: 联合适配模型参数 + conformal 阈值
- Step 5: 实验验证覆盖率-效率 Pareto
