# Skeleton: IDEA-08 Anytime-Calibrated LLM Judges Under Drift

## State A
审稿人认为 LLM Judge 校准是一次性离线过程——在校准集上拟合一次就完事。模型更新或 prompt 变化后校准可能失效，但业界处理方式是"定期重新校准"的粗粒度 heuristic。

## State B
审稿人理解到：(1) Judge 校准在模型/prompt 更新后会突然断裂而非缓慢衰减；(2) 基于 e-process 的在线监控可以无分布假设地检测校准失效；(3) 仅在检测到漂移时花费少量金丝雀标签重校准，既保证了 anytime validity 又最小化了标注成本。

## Skeleton Path

Step 1: 静态校准在非平稳环境中是脆弱的
- 不可跳过：不建立此认知就不会觉得需要在线方案

Step 2: 校准残差上的 e-process 提供 anytime-valid 漂移检测
- 不可跳过：没有检测机制就无法知道何时需要重校准

Step 3: 无标签预警特征可以低成本预筛潜在漂移
- 不可跳过：如果每个样本都需标签来检测漂移，成本优势消失

Step 4: 检测触发的稀疏重校准保持 anytime validity
- 不可跳过：频繁重校准的 validity 保证是全文理论核心

Step 5: 在真实模型更新序列上验证低 false alarm + 低标签消耗 + 低 post-drift risk
- 不可跳过：无实证的理论纸上谈兵
