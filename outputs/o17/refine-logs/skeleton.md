# Skeleton: Reasoning Depth as Distribution Shift

## Problem Anchor

- **Bottom-line problem**: 推理增强（通过 RL 或长 CoT）系统性地增加幻觉率，但现有解释（RL 优化不稳定、熵随机性、伪局部最优）都是从训练动态角度出发，无法解释为何推理时间越长也越容易幻觉，且无法指导除"改奖励函数"之外的缓解路径。
- **Must-solve bottleneck**: 缺乏一个统一的、可测量的、可操作的机制解释来回答"推理增强为何导致更多幻觉"——该解释需能同时覆盖 reasoning RL 训练时和 test-time scaling 推理时两种场景。
- **Non-goals**: (1) 不是提出另一种幻觉检测方法；(2) 不是设计另一种步骤级奖励函数；(3) 不是构建 benchmark。
- **Constraints**: 需要能在开源模型（7B-70B）上验证；计算预算中等（multi-GPU，非 cluster）；无法直接访问商业模型的 pretraining 数据分布；目标会议 ICML。
- **Success condition**: (1) 定义可计算的 support proxy 衡量中间推理状态的预训练支持度；(2) 经验性地证明幻觉飙升与 support proxy 下降之间存在强相关（控制 task difficulty）；(3) 展示 support-aware 干预能实际降低幻觉率。

## Skeleton

**State A**: 推理增强导致更多幻觉是因为 RL 训练的优化不稳定性。更长推理有时有害是因为 overthinking / 确认偏差。这些是不同现象，需不同方案。

**State B**: 推理增强幻觉和推理延长幻觉共享根因——长推理链将模型推入预训练不支持的中间状态空间（distribution shift），可测量且可通过正则化到高支持区域缓解。

**Skeleton Path**:
1. 现象统一 → 推理 RL 幻觉增加和 test-time overthinking 幻觉增加共享更基础的机制
2. 分布偏移假说 → 长推理链中间状态系统性偏离预训练数据分布
3. Support proxy 定义与可计算性 → 可计算 proxy 衡量每个中间状态的预训练支持度
4. 经验验证（控制实验）→ 控制 task difficulty 后 support 下降与幻觉飙升强相关
5. Support-aware 干预 → 正则化到高支持区域可降低幻觉率
