# Generated Research Ideas (Raw)

**方向**: Agent/Tool-Use：通过大语言模型内部隐状态进行零样本反思（Zero-shot Reflection）
**日期**: 2026-03-18
**模型**: gpt-5.4 (xhigh reasoning effort)
**Landscape 来源**: outputs/LANDSCAPE.md (完整文献调研，35 篇论文)
**生成数量**: 10
**Codex thread ID**: 019d0009-70d5-7b72-9d15-9dff40ca011a

---

## IDEA-01: Knowing You Need Search Before You Search
- **Thesis**: We show that frozen hidden states encode whether an external tool will change the final answer by separating latent answer confidence from latent source-mismatch signals.
- **Gap addressed**: G1 (隐状态→工具调用决策), G6 (内部 oracle), G7 (评估框架)
- **Core mechanism**: 构建匹配的反事实任务对——表面形式和答案熵受控，但仅一个版本真正需要外部信息（时效性、隐藏表格、部分观测），然后探测 pre-action 状态中的"工具是否会改变答案"信号。
- **Non-obvious because**: 显而易见的反驳是"这只是不确定性"，但通过置信度匹配对可以分离不确定性和工具必要性。
- **Contribution type**: diagnostic
- **Risk**: LOW — 数据集/探针流程简单，空结果直接证伪一个常见假设。
- **Effort**: 3-4 person-weeks
- **Closest work**: The LLM Already Knows (2025) — delta: 预测外部动作的必要性，而非泛化的问题难度。

---

## IDEA-02: Reflect Before You Speak: Zero-Shot Latent Reflection at Tool Boundaries
- **Thesis**: We show that agents can recover from tool-use errors without verbal critique by running hidden-state-only recurrence between tool observation and next action.
- **Gap addressed**: G2 (文本反思假设), G3 (潜在推理→Agent), G6 (内部 oracle)
- **Core mechanism**: 在接收工具输出后，阻止 token 生成进行 k 步 latent-only 循环——将最后隐状态直接作为连续输入回馈模型，然后再解码下一动作。与等量计算的 dummy-token 和额外 CoT 控制组在注入的工具故障上进行对比。
- **Non-obvious because**: 第一反驳是"额外计算什么都能改善"，但匹配计算控制组可以测试增益是否特异于不一致的工具观测。
- **Contribution type**: new method
- **Risk**: HIGH — 潜在循环可能不稳定或仅在玩具设定中有效。
- **Effort**: 6-9 person-weeks
- **Closest work**: COCONUT (ICLR 2025) — delta: 潜在循环插入 agent 的 observation-action 循环中，而非纯推理。

---

## IDEA-03: Trust the Tool Only When the Update Is Coherent
- **Thesis**: We show that tool-output correctness can be inferred without explicit critique by measuring whether post-tool hidden-state updates lie on a coherent evidence-assimilation manifold.
- **Gap addressed**: G1 (隐状态→工具调用), G2 (文本反思假设), G6 (内部 oracle)
- **Core mechanism**: 拟合正确工具证据诱导的状态转移的低维子空间，然后通过离流形残差评分新的工具输出——用该分数决定接受、重试或触发验证。
- **Non-obvious because**: 怀疑者会说大幅更新只是说明证据有信息量，但正确证据应沿任务条件流形移动而非任意方向。
- **Contribution type**: new method
- **Risk**: MEDIUM — 几何结构可能是层/模型特定的，但这一负面结果本身有用。
- **Effort**: 4-6 person-weeks
- **Closest work**: Semantic Entropy Probes (2024) — delta: 评分工具观测附近的隐状态转移几何，而非输出文本不确定性。

---

## IDEA-04: Self-Correction Without External Feedback: Probe-Guided Agent Search
- **Thesis**: We show that a hidden-state correctness probe can serve as an internal value function by ranking candidate next actions according to predicted terminal success.
- **Gap addressed**: G1 (隐状态→工具调用), G2 (文本反思假设), G6 (内部 oracle)
- **Core mechanism**: 用最终任务成功标注中间状态，训练探针，然后在推理时采样多个候选动作或潜在延续，选择预测成功率最高的分支。
- **Non-obvious because**: Huang et al. 认为自纠正需要外部反馈；本工作直接测试隐状态是否已承载可用的内部 oracle——失败本身是一个强负面结果。
- **Contribution type**: new formulation
- **Risk**: MEDIUM — off-policy 泛化可能失败。
- **Effort**: 6-8 person-weeks
- **Closest work**: Self-Verification (2025) — delta: 将探针闭环用于控制轨迹，而非仅过滤最终答案。

---

## IDEA-05: Reflection as a Direction: Activation Steering for Post-Tool Skepticism
- **Thesis**: We show that a linear activation direction can induce verification and retry behavior by steering middle-layer states toward post-tool skepticism.
- **Gap addressed**: G4 (自纠正机制→Agent), G8 (激活引导→反思)
- **Core mechanism**: 对比正确验证可疑工具结果的轨迹与过早提交的轨迹的中间层状态，提取结果向量，仅在工具观测后注入。
- **Non-obvious because**: 怀疑者认为反思太离散且工具特定，不适合线性控制——但如果反思是表征级的模式切换，简单方向应可泛化。
- **Contribution type**: new method
- **Risk**: MEDIUM — 方向可能将健康怀疑与泛化犹豫纠缠。
- **Effort**: 4-7 person-weeks
- **Closest work**: Lee & Chang (2025) — delta: 从去毒化自纠正转向 Agent 工具后验证。

---

## IDEA-06: Does the Model Know the Tool Is Wrong? A Causal Benchmark for Latent Tool-Error Detection
- **Thesis**: We show that hidden states encode tool-output corruption before critique text by probing matched fluent corruptions immediately after observation.
- **Gap addressed**: G1 (隐状态→工具调用), G4 (自纠正机制→Agent), G7 (评估框架)
- **Core mechanism**: 构建基准——格式匹配的正确 vs 损坏工具输出（近似算术错误、过时检索、schema 偏移 SQL、截断执行），逐层探测观测后的状态，用因果消融排除快捷学习。
- **Non-obvious because**: 显然的反驳是探针只会检测格式伪影——而匹配的流畅损坏使这一点可测试。
- **Contribution type**: diagnostic
- **Risk**: LOW — 基准构建直接，空结果仍有意义。
- **Effort**: 3-5 person-weeks
- **Closest work**: CRITIC (2024) — delta: 问的是模型是否在任何交互式批评或额外工具调用之前就内部检测到工具失败。

---

## IDEA-07: Introspection Is Not Reflection: Latent Readouts Beat Self-Reports for Tool Decisions
- **Thesis**: We show that natural-language self-assessment is a lossy interface to a richer latent error signal by comparing self-reports and probes on identical states.
- **Gap addressed**: G2 (文本反思假设), G5 (内省→功能化), G6 (内部 oracle)
- **Core mechanism**: 在冻结的 agent 轨迹上，既让模型文本自报告 call/no-call、trust/distrust、retry/stop，也同时训练隐状态 readout 做相同决策。关键量化指标是探针精度与自报告精度之间的 readout gap。
- **Non-obvious because**: Anthropic 式内省意识不意味着在决策压力下的忠实序列化——而本实验直接测量这一瓶颈。
- **Contribution type**: empirical finding
- **Risk**: LOW — 实验简单，任何结果都有趣。
- **Effort**: 2-4 person-weeks
- **Closest work**: Anthropic Introspective Awareness (2025) — delta: 比较潜在 vs 文本访问用于真实 agent 控制决策，而非自知 QA。

---

## IDEA-08: Call the Tool Only if Latent Futures Disagree
- **Thesis**: We show that selective tool use can be driven by disagreement among latent-only rollouts by triggering calls only when short latent futures fail to converge.
- **Gap addressed**: G3 (潜在推理→Agent), G6 (内部 oracle)
- **Core mechanism**: 在工具调用前，从当前状态运行多个短潜在循环；若结果动作分布收敛则跳过工具，若分叉则调用。
- **Non-obvious because**: 自然反驳是潜在共识可能只是共享幻觉——但这恰恰是可发表的测试：潜在推理是否能扩展到外部动作决策。
- **Contribution type**: new method
- **Risk**: HIGH — 潜在 rollout 可能脆弱或不可解释。
- **Effort**: 7-10 person-weeks
- **Closest work**: COCONUT (ICLR 2025) — delta: 潜在分支用于工具调用门控而非内部推理搜索。

---

## IDEA-09: A Preverbal Error Register for Agents
- **Thesis**: We show that reflection is a latent computation rather than a post-hoc narration by localizing verifiability and retry signals before reflective text appears.
- **Gap addressed**: G2 (文本反思假设), G4 (自纠正机制→Agent)
- **Core mechanism**: 在工具观测和首个反思 token 之间对齐轨迹，训练时间分辨的逐层探针，然后因果消融或 patch 最早可解码切片以测试对后续验证行为的必要性。
- **Non-obvious because**: 怀疑者会说反思文本本身创造了信号——而因果起始定位直接测试这一声称。
- **Contribution type**: diagnostic
- **Risk**: MEDIUM — 大模型中的因果定位有噪声但问题尖锐。
- **Effort**: 5-7 person-weeks
- **Closest work**: Lee & Chang (2025) — delta: agent 反思的时间分辨机制分析，而非去毒化纠正。

---

## IDEA-10: Is Reflection a General Skill or a Tool-Specific Heuristic?
- **Thesis**: We show that agent reflection factorizes into transferable and tool-specific components by measuring zero-shot cross-tool transfer of probes and steering vectors.
- **Gap addressed**: G1 (隐状态→工具调用), G7 (评估框架), G8 (激活引导→反思)
- **Core mechanism**: 在一类工具（如计算器）上训练探针或控制向量，然后零样本迁移到搜索、SQL、代码工具，控制答案熵和任务难度；用子空间分解分离工具身份和反思。
- **Non-obvious because**: 如果迁移成功，反思是真正的元认知变量；如果失败，当前很多"反思"增益可能只是工具启发式。
- **Contribution type**: new formulation
- **Risk**: MEDIUM — 迁移可能弱，但弱迁移本身就是结果。
- **Effort**: 4-6 person-weeks
- **Closest work**: PING (2025) — delta: 跨工具迁移成为科学对象，而非仅标准化探针评估。
