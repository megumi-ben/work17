# Skeleton: IDEA-06 VOI Control for Budgeted LLM Evaluation

## State A
审稿人认为 LLM 评测中的不确定性处理是二元问题（信任/升级），成本优化靠工程 heuristic，没有统一的决策理论框架。

## State B
审稿人理解到评测是多行动序贯决策问题，VOI 驱动的约束停止策略在理论上有近最优保证，实践中显著优于固定级联。

## Skeleton Path

Step 1: 评测成本瓶颈来自于固定决策结构
- 不可跳过：不建立此认知就不会觉得需要新框架

Step 2: 评测可建模为约束 POMDP（多行动、有成本、有风险约束）
- 不可跳过：没有形式化就没有最优性概念

Step 3: VOI 在此 POMDP 中可高效近似（贪心 VOI + 后验更新）
- 不可跳过：没有可计算性就无法实现

Step 4: 近最优性保证成立（submodularity 或 regret bound）
- 不可跳过：没有理论保证 ICML 审稿人不会接受

Step 5: 实证验证在多任务多成本下稳定优于强 baseline
- 不可跳过：理论无实证支撑不完整
