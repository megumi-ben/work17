# Generated Research Ideas (Raw)

**Direction**: 推理深度与事实准确度的拮抗关系：多步推理中的幻觉级联放大效应
**Date**: 2026-03-19
**Model**: gpt-5.4
**Landscape source**: LANDSCAPE.md (25 papers, 10 gaps)
**Ideas generated**: 12
**Codex thread ID**: 019d01c5-9dcb-7800-b558-e696af7f6271

---

## IDEA-01: Hallucination Percolation in Chain-of-Thought Graphs
- **Thesis**: We show that hallucination cascade has a measurable phase transition by modeling each reasoning step as a noisy state update with step-specific gain and recovery coefficients.
- **Gap addressed**: G1 (缺乏级联放大速率的定量模型), G6 (最优停止准则缺乏理论基础)
- **Core mechanism**: 将每个推理步骤建模为带有步骤特定增益和恢复系数的噪声状态更新，拟合 branching/percolation 模型，估计临界增益 g* —— 超过此值时局部事实错误将导致全系统答案腐败
- **Non-obvious because**: 反对意见认为 CoT 太语义化、太异质化，简单动力学定律无法适用；正因如此，正面结果本身就很有趣，而负面结果也可发表——因为它否证了领域隐含的"平滑积累"假设
- **Contribution type**: theoretical result + diagnostic
- **Risk**: MEDIUM — 模型可能无法拟合开放域推理，但即使失败也能严格约束哪些级联律是合理的
- **Effort**: 4-6 person-weeks
- **Closest work**: P02 (Gan et al., ICML 2025) — delta: 从"正确性概率超线性衰减"推进到具有预测性停止阈值的可辨识相变模型

---

## IDEA-02: Factuality Margin: A Knowledge-Boundary Signal for When Reasoning Should Stop
- **Thesis**: We show that models can detect when they are leaving their knowledge frontier by measuring the divergence between semantic certainty and retrievable evidence support at each step.
- **Gap addressed**: G3 (知识边界感知缺失), G6 (最优停止准则)
- **Core mechanism**: 定义逐步 margin = 内部置信度 vs 检索支持度 vs 复述一致性；当置信度上升但支持度停滞或下降时，标记"认知越界"并停止推理
- **Non-obvious because**: 反对意见认为不确定性估计校准太差无法使用；反驳：不需要绝对校准，只需在同一轨迹内跨步骤的相对比较
- **Contribution type**: new method + new formulation
- **Risk**: LOW — 即使只有中等预测能力也能产生有用的停止基线
- **Effort**: 3-4 person-weeks
- **Closest work**: P14 (Feng et al., EACL 2026) — delta: 不是展示更新事实恶化推理，而是预测模型越过知识边界的时刻并停止

---

## IDEA-03: The Breakability Frontier of the Reasoning–Hallucination Tradeoff
- **Thesis**: We show that the tradeoff is breakable only in regimes where reward assigns negative value to unsupported intermediate commitments rather than only to final wrong answers.
- **Gap addressed**: G2 (tradeoff 可突破条件未明确)
- **Core mechanism**: 沿两个轴（最终答案正确性 vs 逐步可支持性）变化 RL 奖励分解，在不同知识密度任务上映射 Pareto 前沿；关键输出是条件图而非更好的模型
- **Non-obvious because**: 会被认为只是另一个奖励消融研究；非显然之处在于声称存在尖锐的体制边界而非平滑改善曲线，且此边界取决于任务证据密度
- **Contribution type**: empirical finding + new formulation
- **Risk**: MEDIUM — 奖励调优昂贵，但无论前沿是否可突破结果都有价值
- **Effort**: 6-8 person-weeks
- **Closest work**: P17 (Chen et al., Meta 2025) — delta: 不是提出更好的事实性训练方案，而是识别 tradeoff 本身消失的必要/充分条件

---

## IDEA-04: When More Thinking Hides the Crime: Recovering Hallucination Signals from Residual Dynamics
- **Thesis**: We show that CoT obscures surface detection cues but amplifies a stable residual-stream signature that can be decoded without using the generated chain itself.
- **Gap addressed**: G4 (CoT 检测悖论未解决), G5 (跨步骤幻觉传播机制)
- **Core mechanism**: 比较 direct-answer vs long-CoT 生成的 token-level residual trajectory geometry，识别低维"无支持承诺"方向，构建完全忽略文本内容的检测器
- **Non-obvious because**: hidden-state 检测器已存在；但核心声明是更长推理帮助内部检测，即使它损害文本检测——逆转了通常的检测-推理悖论
- **Contribution type**: diagnostic + new method
- **Risk**: MEDIUM — 需要模型激活访问，但单模型证据即有价值
- **Effort**: 4-6 person-weeks
- **Closest work**: P15 (HARP, Hu et al., 2025) — delta: 从静态子空间投影检测推进到动态 residual 轨迹分析，专门解释为何 CoT 掩盖表面线索

---

## IDEA-05: Counterfactual Step Editing Reveals the Causal Pathways of Snowball Hallucinations
- **Thesis**: We show that a small subset of early unsupported commitments causally determines most downstream answer failures by counterfactually rewriting single reasoning steps and measuring trajectory collapse or recovery.
- **Gap addressed**: G5 (跨步骤幻觉传播机制), G10 (自我纠正能力有限)
- **Core mechanism**: 受控步骤编辑——将一个中间声明替换为经验证的替代方案，同时保持后续上下文不变；估计每步的因果放大分数
- **Non-obvious because**: 编辑后的轨迹是 off-manifold 的；但正因如此，比较"原位编辑"和"前缀重新生成"就能揭示级联是语义的、上下文的还是表示层的
- **Contribution type**: diagnostic
- **Risk**: LOW — 干预框架简单，即使只展示弱因果集中性也可发表
- **Effort**: 2-3 person-weeks
- **Closest work**: P01 (Zhang et al., ICML 2024) — delta: 从记录 snowballing 推进到步骤级因果干预，量化哪些错误真正驱动了级联

---

## IDEA-06: Optimal Stopping for Reasoning under Factual Risk
- **Thesis**: We show that reasoning depth should be treated as a sequential decision problem, and that a learned stopping policy can dominate fixed-depth and self-consistency baselines on knowledge-intensive tasks.
- **Gap addressed**: G6 (最优停止准则缺乏理论基础), G7 (标准化 benchmark 缺失)
- **Core mechanism**: 将每个额外推理步骤建模为支付计算成本、同时增加预期答案效用和事实风险的决策；使用 contextual bandits 或 offline RL 从轨迹前缀学习停止规则
- **Non-obvious because**: 停止不就是另一个置信度阈值吗？不是——策略优化的是在当前轨迹状态下"再走一步"的条件价值，而非绝对置信度
- **Contribution type**: new formulation + new method
- **Risk**: MEDIUM — 效用估计可能有噪声，但负面结果也会挑战当前 test-time-scaling 实践
- **Effort**: 5-7 person-weeks
- **Closest work**: P10 (Su et al., 2025) — delta: 从描述性的非单调关系推进到规范性的决策论控制器

---

## IDEA-07: A Benchmark for Reasoning-Length Sensitivity of Factual Error
- **Thesis**: We show that models differ not just in final hallucination rate but in their error elasticity with respect to enforced reasoning depth, and that this elasticity is a stable benchmarkable property.
- **Gap addressed**: G7 (标准化 benchmark 缺失), G8 (领域差异未被系统研究)
- **Core mechanism**: 构建证据充分性已知的配对任务，强制模型在 shallow/matched/excessive 步骤预算下回答；报告弹性曲线、临界长度和恢复率
- **Non-obvious because**: "只是一个 benchmark"？要点在于当前论文无法比较，因为混淆了任务难度和推理长度；标准化弹性指标将改变被优化的目标
- **Contribution type**: benchmark + diagnostic
- **Risk**: LOW — 即使只是适度的首次发布也会被社区立即使用
- **Effort**: 3-5 person-weeks
- **Closest work**: P04 (Zhao et al., 2025) — delta: 将关于 test-time scaling 无效的一次性经验发现转化为以长度敏感系数为中心的可复用 benchmark

---

## IDEA-08: Domain-Specific Cascade Regimes: Why Law, Biomedicine, and Multi-Hop QA Fail Differently
- **Thesis**: We show that hallucination cascades are governed by domain-specific regimes, with retrieval-rich domains failing through evidence misbinding and abstract domains failing through unsupported latent variable invention.
- **Gap addressed**: G8 (领域差异未被系统研究), G1 (定量模型)
- **Core mechanism**: 将级联分解为错误原语（实体替换、关系漂移、前提虚构、证据错误绑定），在匹配推理深度下比较不同领域的转移矩阵
- **Non-obvious because**: 领域倾向于假设通用幻觉机制；有趣的声明是同样的"更长推理有害"效应可能源于不同底层转移结构，这改变了缓解设计
- **Contribution type**: empirical finding + diagnostic
- **Risk**: MEDIUM — 跨域标注繁琐，但即使主要展示异质性也高价值
- **Effort**: 5-6 person-weeks
- **Closest work**: P16 (Sun et al., 2025) — delta: 从 LRM 中的通用幻觉模式推进到跨推理步骤的领域条件传播律

---

## IDEA-09: Sparse Verification Is Enough: Active Fact-Checking at Only the Most Dangerous Steps
- **Thesis**: We show that verifying a strategically chosen 10-20% of reasoning steps captures most of the benefit of full step-level verification.
- **Gap addressed**: G9 (步骤级验证可扩展性), G10 (自我纠正有限)
- **Core mechanism**: 训练 hazard 模型预测哪些中间声明有最高的下游放大潜力，仅在那里分配验证器调用；核心声明关于风险集中性而非更廉价的验证
- **Non-obvious because**: 跳过任何无支持步骤都会毁掉整条链？反假设是级联高度倾斜，少数"瓶颈声明"主导最终失败
- **Contribution type**: new method + empirical finding
- **Risk**: MEDIUM — 成功取决于 hazard 集中性，但失败也揭示验证能否扩展
- **Effort**: 4-5 person-weeks
- **Closest work**: P08 (Nie et al., 2026) — delta: 不是用步骤级忠实性奖励训练，而是问选择性验证能否在推理或数据收集时近似完全监督

---

## IDEA-10: Self-Correction Is Mostly Prefix Rewriting, Not Belief Revision
- **Thesis**: We show that apparent self-correction in long reasoning is usually superficial prefix rewriting that preserves the same latent false commitment, explaining why self-repair rarely improves factuality.
- **Gap addressed**: G10 (自我纠正有限), G5 (跨步骤传播机制)
- **Core mechanism**: 识别纠正事件，追踪纠正前后的 latent-state 相似度，测试真正的信念修正是否比纯文本矛盾更好地预测最终准确率
- **Non-obvious because**: 许多人假设显式的"等等，那是错的"表明成功内省；声明是大多数此类事件是修辞性编辑，并未将内部状态移出原始错误流形
- **Contribution type**: empirical finding + diagnostic
- **Risk**: HIGH — 从激活中测量"信念修正"困难且可能模型特定，但清晰的零结果同样引人注目
- **Effort**: 6-8 person-weeks
- **Closest work**: P03 (Lu et al., 2026) — delta: 超越流式检测，区分真正的内部纠正和表面的文本纠正

---

## IDEA-11: Reasoning Depth as Distribution Shift: Training on Long CoT Creates Unsupported Intermediate States
- **Thesis**: We show that the extra hallucination from reasoning enhancement comes from exposing the model to intermediate states absent from pretraining, not from reasoning per se.
- **Gap addressed**: G2 (tradeoff 条件), G5 (传播机制)
- **Core mechanism**: 通过预训练支持似然或检索支持来表征中间 CoT 状态，测试幻觉是否恰好在轨迹进入低支持潜在区域时飙升；缓解措施是正则化到高支持中间状态
- **Non-obvious because**: 通常的解释归咎于 RL 奖励设计错误或熵问题；此想法认为真正的元凶是长推理引发的状态分布偏移，这是不同的且更可证伪的机制
- **Contribution type**: theoretical result + empirical finding
- **Risk**: HIGH — 估计预训练支持度是间接的，但如果成立则统一了多个不相关的观察
- **Effort**: 7-9 person-weeks
- **Closest work**: P06 (Li & Ng, NeurIPS 2025) — delta: 用状态分布偏移解释替代优化不稳定性解释，解释为何推理 RL 增加幻觉

---

## IDEA-12: The Anti-Overthinking Curriculum: Training Models to Prefer Short Correct Proofs over Long Wrong Ones
- **Thesis**: We show that length preference, not reasoning competence alone, drives hallucination amplification, and can be reversed by pairwise supervision that rewards shortest-supporting derivations.
- **Gap addressed**: G2 (tradeoff 条件), G6 (停止准则), G10 (自我纠正)
- **Core mechanism**: 构建配对数据：短证据支持链 vs 长似是而非但无支持链到达相同/不同答案，训练偏好模型或 DPO 目标偏好最小充分推理
- **Non-obvious because**: 领域通常将更长推理视为明确的能力信号；声明是冗长本身就是可与能力解耦的学习吸引子
- **Contribution type**: new method
- **Risk**: MEDIUM — 数据构建是主要瓶颈，但即使部分成功也会挑战当前"更多思考更安全"的直觉
- **Effort**: 5-7 person-weeks
- **Closest work**: P17 (Chen et al., Meta 2025) — delta: 不是一般性地学习事实推理，而是专门针对模型对短支持 vs 长无支持链的偏好排序
