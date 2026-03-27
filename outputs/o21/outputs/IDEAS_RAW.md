# Generated Research Ideas (Raw)

**Direction**: 面向"过度思考"失效区间的测试时计算分配机制
**Date**: 2026-03-19
**Model**: gpt-5.4
**Landscape source**: LANDSCAPE.md (27 papers, 10 gaps)
**Ideas generated**: 10
**Codex thread ID**: 019d04ea-ca37-7e92-b74c-f279ab5c9531

---

## IDEA-01: The Overthinking Hazard Function
- **Thesis**: We show that 从"有效思考"到"过度思考"的相变可以通过对部分 CoT 前缀的反事实续写估计 per-token 边际准确率 hazard 函数来精确定位。
- **Gap addressed**: G1（缺乏相变边界形式化模型）, G9（缺乏推理质量实时度量）
- **Core mechanism**: 在多个前缀长度 t 处分叉——短续写并直接答题——估计"再给 Δ tokens"的边际收益；当 hazard 持续为负时定义相变边界。
- **Non-obvious because**: 直觉认为相变太嘈杂无法形式化；错在看 raw accuracy 而不是看"条件于 prefix 状态的边际收益"。
- **Contribution type**: diagnostic + new formulation
- **Risk**: MEDIUM — 需要大量反事实续写，计算开销可控但 hazard 估计可能方差大
- **Effort**: 6 person-weeks
- **Closest work**: Towards Thinking-Optimal Scaling (P03) — delta: 从"域级最优长度"变成"instance/prefix 级临界边界"

---

## IDEA-02: Twenty Tokens Beat Zero: Micro-Probes for Near-Zero-Step Compute Allocation
- **Thesis**: We show that prompt-only 难度估计是不可识别的，但 5-20 token 的 micro-probes 可以恢复足够信号来做出近最优预算决策。
- **Gap addressed**: G2（"零步"难度估计根本困难未解决）
- **Core mechanism**: 先构造 prompt-only 难度估计的不可能性例子（信息论下界），再用 3 个超短 probe（直接猜、关键 lemma、一步分解）之间的不一致度/熵作为近零步难度信号。
- **Non-obvious because**: 怀疑者认为"zero-step 不行，5-20 token 也不行"；错在 micro-probe 不是看表面 prompt，而是 probing 模型的局部解流形。
- **Contribution type**: theoretical result + new method
- **Risk**: HIGH — 不可能性结果需要严格的信息论证明，micro-probe 可能不够稳定
- **Effort**: 9 person-weeks
- **Closest work**: TALE (P14) / SelfBudgeter (P15) — delta: 明确证明 prompt-only 不可识别，并给出 near-zero-step 替代方案

---

## IDEA-03: Give-Up-and-Switch: TTC Policies with Explicit Failure Abstention
- **Thesis**: We show that 逆向 TTC 缩放可以通过添加第三动作"abstain-and-switch"来缓解——将可能完全失效的情况路由到宽度搜索、工具调用或后备模型，而不是继续推理或简单早退。
- **Gap addressed**: G3（早退方法不处理完全失效区间）, G5（并行vs串行资源分配）
- **Core mechanism**: 控制器在 {stop, continue, switch} 上决策；特征用早期 subgoal 重写频率、跨分支分歧度、答案熵上升趋势等；目标是固定 budget 下期望准确率最大化。
- **Non-obvious because**: 常见反对——"早期根本不知道链里有没有正确答案"；但完全失效轨迹在推理前中期就有可识别动态特征（答案不收敛、subgoal 循环重写）。
- **Contribution type**: new method
- **Risk**: MEDIUM — 控制器训练需要失效轨迹数据，但可从现有模型采样获得
- **Effort**: 7 person-weeks
- **Closest work**: Dynamic Early Exit (P07) — delta: 不再假设正确答案已在链中，允许显式放弃并切换策略

---

## IDEA-04: When Breadth Beats Depth: A Phase Diagram for Parallel vs Serial Reasoning
- **Thesis**: We show that 固定预算推理应在分支相关性和深度依赖性衰减超过可测阈值时，从串行深思切换到并行浅采样。
- **Gap addressed**: G5（并行采样vs串行深思的最优资源分配缺乏理论分析）
- **Core mechanism**: 将推理形式化为具有"深度收益递减 + 分支相关性 + verifier 噪声"的搜索过程，导出 breadth/depth 切换边界，再用少量 resampling 估计充分统计量。
- **Non-obvious because**: 反对意见——"breadth vs depth 太 task-specific"；错在真正决定策略的不是任务语义，而是几个可测的统计量（分支相关、深度衰减率）。
- **Contribution type**: theoretical result + empirical validation
- **Risk**: HIGH — 理论需要对搜索过程做简化假设，可能与实际推理差距大
- **Effort**: 10 person-weeks
- **Closest work**: Snell et al. (P13) — delta: 给出显式 phase diagram 而非一般性预算优化

---

## IDEA-05: Verifier Collapse Maps
- **Thesis**: We show that 过程验证器在高复杂度区间与推理器一同退化，因此假设 verifier 质量恒定的计算最优策略存在系统性偏差。
- **Gap addressed**: G4（过程验证器在失效区间的可靠性未被研究）
- **Core mechanism**: 构造可控任务族，独立操纵 proof length、错误链 plausibility、answer-space size；同时测 reasoner/verifier 的失效曲面，再重跑 verifier-based allocation 观察策略偏差。
- **Non-obvious because**: 多数人默认 verifier 比 generator 更稳定；但恰恰在"看起来很像对"的错误链增多时，verifier 更容易一起坍塌。
- **Contribution type**: diagnostic / negative result
- **Risk**: LOW — 实验设计清晰，负结果同样有价值
- **Effort**: 4 person-weeks
- **Closest work**: Snell et al. (P13) — delta: 验证其核心假设在 failure regime 是否成立

---

## IDEA-06: Reasoning Velocity, Not Length
- **Thesis**: We show that 答案后验的在线变化（而非 token 数量）是正确的停止统计量：一旦后验速度变为振荡或负值，继续思考就是有害的。
- **Gap addressed**: G9（缺乏推理"质量"实时度量）, G3（早退方法不处理失效区间）
- **Core mechanism**: 每 16-32 个 thought tokens 做一次廉价的 answer readout，跟踪收敛速度、符号翻转、振荡幅度；进入过度思考区后 stop 或 switch。
- **Non-obvious because**: 质疑点——"posterior 太嘈杂太昂贵"；但稀疏 probing 很便宜，且比 token 长度/置信度更稳定。
- **Contribution type**: new method + diagnostic
- **Risk**: MEDIUM — 需要 answer readout 不干扰主推理流程
- **Effort**: 5 person-weeks
- **Closest work**: NEAT (P09) / Dynamic Early Exit (P07) — delta: 不看神经元或转折点置信度，而看答案后验动力学

---

## IDEA-07: Anti-Curriculum Immunization Against Overthinking
- **Thesis**: We show that 模型可以通过对比最小充分链与合成过度延伸有害链的偏好学习来训练出对逆向 TTC 缩放的免疫力。
- **Gap addressed**: G7（训练时免疫过度思考的方法不足）
- **Core mechanism**: 为同一题构造 (good-short, bad-long) 配对轨迹，用 preference/margin objective 奖励"加更多 tokens 后答案质量不下降"。
- **Non-obvious because**: 第一反应——"这只是教模型偷懒"；但目标不是短，而是对额外思考的鲁棒单调性。
- **Contribution type**: new method
- **Risk**: MEDIUM — 需要高质量配对数据构造，可能存在相关训练工作
- **Effort**: 8 person-weeks
- **Closest work**: Think Clearly (P20) — delta: 从 inference-time pruning 转向 training-time immunization

---

## IDEA-08: Complexity Ladders: Disentangling Overthinking Factors
- **Thesis**: We show that 现有 benchmark 混淆了 proof length、distractor density 和 verifiability，解耦后揭示出多个不同的过度思考边界而非单一通用难度轴。
- **Gap addressed**: G1（缺乏相变边界形式化模型）, G6（跨任务通用性未验证）
- **Core mechanism**: 构造 synthetic/semi-synthetic 任务梯度，独立控制最短证明长度、似然错误分解数量、验证代价，跨 math/code/logic/planning 绘制 regime maps。
- **Non-obvious because**: 常见反对——"synthetic 不重要"；但要识别因果因子而非刷分，synthetic 正是必要工具。
- **Contribution type**: new benchmark + diagnostic
- **Risk**: LOW — 实验设计清晰，只需构造任务集并评估
- **Effort**: 5 person-weeks
- **Closest work**: The Illusion of Thinking (P02) — delta: 从粗粒度复杂度分桶变成正交因子控制

---

## IDEA-09: A Two-Axis Scaling Law for Cross-Task TTC
- **Thesis**: We show that 跨域的最优测试时计算主要由两个任务属性预测：solution-branch entropy 和 ex-post verifier identifiability。
- **Gap addressed**: G6（缺少跨任务通用的计算分配理论）
- **Core mechanism**: 用短独立 thoughts 估计 branch entropy，用答案可检查性估计 verifier identifiability；拟合同时预测最优 TTC 和 overthinking onset 的跨任务 scaling law。
- **Non-obvious because**: 直觉认为跨任务不可能压成两维；但要压缩的是 compute-allocation behavior，不是全部性能差异。
- **Contribution type**: new formulation + empirical finding
- **Risk**: HIGH — 两维可能不够，跨任务拟合可能很差
- **Effort**: 10 person-weeks
- **Closest work**: Thinking-Optimal Scaling (P03) — delta: 从"每个 domain 一条曲线"到"跨 domain 的统一低维律"

---

## IDEA-10: Heterogeneous Compute Portfolios
- **Thesis**: We show that 额外 TTC 预算的最佳使用方式往往是购买跨模型和推理策略的多样性，而非同一链的更多 tokens。
- **Gap addressed**: G10（多模型/多策略组合的计算分配未被探索）, G5
- **Core mechanism**: 将 direct answer、short-CoT ensemble、long-CoT、tool-augmented、second-model fallback 视为 portfolio arms，用 contextual bandit 基于早期 failure signal 分配预算。
- **Non-obvious because**: 反对——模型切换有协调开销；但过度思考损失高度集中，粗粒度 routing 就可能显著优于继续单链深想。
- **Contribution type**: new method / systems result
- **Risk**: MEDIUM — 需要多模型部署基础设施
- **Effort**: 6 person-weeks
- **Closest work**: AdaptiveComp (P16) / Snell et al. (P13) — delta: 从单模型内的标量预算分配扩展到异质策略组合
