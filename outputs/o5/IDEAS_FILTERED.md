# Filtered Research Ideas

**方向**: Agent/Tool-Use：通过大语言模型内部隐状态进行零样本反思（Zero-shot Reflection）
**日期**: 2026-03-18
**Pipeline**: 生成 10 个 ideas → 可行性过滤 (10/10 通过) → 新颖性快检 (10/10 通过) → 影响力过滤 (10/10 通过) → Prof. He 四维过滤 (10/10 ≥ 12/20) → 取 Top 6 → 反模式检查 → 6 个存活
**Landscape 来源**: outputs/LANDSCAPE.md (完整文献调研，35 篇论文，8 个 gap)
**Codex thread ID**: 019d0009-70d5-7b72-9d15-9dff40ca011a

---

## Surviving Ideas (按 Prof. He 综合分降序排列)

### Rank 1: Reflect Before You Speak: Zero-Shot Latent Reflection at Tool Boundaries (IDEA-02)
- **Thesis**: We show that agents can recover from tool-use errors without verbal critique by running hidden-state-only recurrence between tool observation and next action.
- **Gap addressed**: G2 (文本反思假设未检验), G3 (潜在推理→Agent), G6 (内部 oracle)
- **Core mechanism**: 在接收工具输出后，阻止 token 生成进行 k 步 latent-only 循环——将最后隐状态直接作为连续输入回馈模型，然后解码下一动作。与等量计算的 dummy-token 和额外 CoT 控制组对比。
- **Non-obvious because**: "额外计算什么都能改善"——但匹配计算控制组可测试增益是否特异于不一致的工具观测。
- **Contribution type**: new method
- **Risk**: HIGH — 潜在循环可能不稳定或仅在玩具设定有效。
- **Effort**: 6-9 person-weeks
- **Closest work**: COCONUT (ICLR 2025) — delta: 潜在循环插入 agent 的 observation-action 循环，而非纯推理。
- **He Score**: Longevity 5 + Passion 3 + Application 5 + Uniqueness 5 = **18/20**
- **Anti-pattern flags**: 无
- **Quick novelty**: LIKELY NOVEL — 无已有工作将潜在循环应用于 agent tool-use 错误恢复
- **Why this ranks #1**: 直接回答"反思是否必须是文本形式"这一核心问题，同时将 COCONUT 范式扩展到 agent 场景——两个高置信度 gap (G2, G6) 的交汇点。即使失败（潜在循环无法恢复工具错误），也是对 COCONUT 范式边界的重要界定。

---

### Rank 2: Self-Correction Without External Feedback: Probe-Guided Agent Search (IDEA-04)
- **Thesis**: We show that a hidden-state correctness probe can serve as an internal value function by ranking candidate next actions according to predicted terminal success.
- **Gap addressed**: G1 (隐状态→工具调用), G2 (文本反思假设), G6 (内部 oracle)
- **Core mechanism**: 用最终任务成功标注中间状态，训练探针，推理时采样多个候选动作选择预测成功率最高的分支。
- **Non-obvious because**: Huang et al. 认为自纠正需要外部反馈——本工作直接测试隐状态是否已承载可用的内部 oracle。
- **Contribution type**: new formulation
- **Risk**: MEDIUM — off-policy 泛化可能失败。
- **Effort**: 6-8 person-weeks
- **Closest work**: Self-Verification (2025) — delta: 将探针闭环用于控制轨迹而非仅过滤最终答案。
- **He Score**: Longevity 5 + Passion 3 + Application 5 + Uniqueness 4 = **17/20**
- **Anti-pattern flags**: 无
- **Quick novelty**: NEEDS DEEPER CHECK — Self-Verification (2025) 用探针做 early exit，但未闭环控制 agent 轨迹；STL (self-taught lookahead) 用 value model 引导搜索但不基于隐状态探针。本工作的探针→价值函数→agent 控制的完整闭环未见报道。
- **Why this ranks #2**: 直接针对 Huang et al. 的核心批评提供实验回应。如果探针可作为内部 oracle，将从根本上改变 agent 自纠正的范式——从文本反思转向隐状态引导搜索。

---

### Rank 3: Knowing You Need Search Before You Search (IDEA-01)
- **Thesis**: We show that frozen hidden states encode whether an external tool will change the final answer by separating latent answer confidence from latent source-mismatch signals.
- **Gap addressed**: G1 (隐状态→工具调用决策), G6 (内部 oracle), G7 (评估框架)
- **Core mechanism**: 构建匹配的反事实任务对（表面形式和答案熵受控，但仅一个版本需要外部信息），探测 pre-action 状态中的"工具是否会改变答案"信号。
- **Non-obvious because**: "这只是不确定性"——但通过置信度匹配对可分离不确定性和工具必要性。
- **Contribution type**: diagnostic
- **Risk**: LOW — 数据集/探针流程简单，空结果直接证伪常见假设。
- **Effort**: 3-4 person-weeks
- **Closest work**: The LLM Already Knows (2025) — delta: 预测外部动作必要性而非泛化问题难度。
- **He Score**: Longevity 5 + Passion 3 + Application 4 + Uniqueness 4 = **16/20**
- **Anti-pattern flags**: 无
- **Quick novelty**: LIKELY NOVEL — 将隐状态探测从"模型知道什么"扩展到"模型知道自己需要什么外部信息"
- **Why this ranks #3**: 低风险高确定性。即使空结果也有价值（证明不确定性和工具必要性不可分离），实验周期短（3-4 周），适合快速出成果。作为 Rank 1 和 Rank 2 的前置诊断工作尤其有价值。

---

### Rank 4: Introspection Is Not Reflection: Latent Readouts Beat Self-Reports for Tool Decisions (IDEA-07)
- **Thesis**: We show that natural-language self-assessment is a lossy interface to a richer latent error signal by comparing self-reports and probes on identical states.
- **Gap addressed**: G2 (文本反思假设), G5 (内省→功能化), G6 (内部 oracle)
- **Core mechanism**: 在冻结 agent 轨迹上，同时让模型文本自报告和训练隐状态 readout 做相同决策（call/no-call, trust/distrust, retry/stop），量化 readout gap。
- **Non-obvious because**: Anthropic 式内省意识不意味着在决策压力下的忠实序列化——本实验直接测量这一瓶颈。
- **Contribution type**: empirical finding
- **Risk**: LOW — 实验简单，任何结果都有趣。
- **Effort**: 2-4 person-weeks
- **Closest work**: Anthropic Introspective Awareness (2025) — delta: 比较潜在 vs 文本访问用于真实 agent 控制决策而非自知 QA。
- **He Score**: Longevity 5 + Passion 3 + Application 3 + Uniqueness 5 = **16/20**
- **Anti-pattern flags**: 无
- **Quick novelty**: NEEDS DEEPER CHECK — "Looking Inward" (2024) 比较自报告 vs 探针但用于一般知识而非 agent 决策。本工作聚焦 agent 工具决策的 readout gap 未见报道。
- **Why this ranks #4**: 最短实验周期（2-4 周），核心发现"文本自报告是隐状态的有损接口"将为整个方向提供理论基础。如果 gap 显著，直接证明隐状态反思优于文本反思。

---

### Rank 5: Call the Tool Only if Latent Futures Disagree (IDEA-08)
- **Thesis**: We show that selective tool use can be driven by disagreement among latent-only rollouts by triggering calls only when short latent futures fail to converge.
- **Gap addressed**: G3 (潜在推理→Agent), G6 (内部 oracle)
- **Core mechanism**: 工具调用前从当前状态运行多个短潜在循环；若动作分布收敛则跳过工具，若分叉则调用。
- **Non-obvious because**: 潜在共识可能只是共享幻觉——但这恰恰是可发表的测试。
- **Contribution type**: new method
- **Risk**: HIGH — 潜在 rollout 可能脆弱或不可解释。
- **Effort**: 7-10 person-weeks
- **Closest work**: COCONUT (ICLR 2025) — delta: 潜在分支用于工具调用门控而非内部推理搜索。
- **He Score**: Longevity 4 + Passion 3 + Application 4 + Uniqueness 5 = **16/20**
- **Anti-pattern flags**: ⚠️ **Scale-dependent** — 潜在 rollout 需要开放权重模型，7B-32B 规模可行但更大模型的效果未知。
- **Quick novelty**: LIKELY NOVEL — 无已有工作用潜在未来分歧作为工具调用门控
- **Why this ranks #5**: 高风险高回报。如果成功，将开创一种全新的选择性工具使用范式。但实验周期较长且不确定性高。

---

### Rank 6: Does the Model Know the Tool Is Wrong? A Causal Benchmark for Latent Tool-Error Detection (IDEA-06)
- **Thesis**: We show that hidden states encode tool-output corruption before critique text by probing matched fluent corruptions immediately after observation.
- **Gap addressed**: G1 (隐状态→工具调用), G4 (自纠正机制→Agent), G7 (评估框架)
- **Core mechanism**: 构建基准——格式匹配的正确 vs 损坏工具输出（近似算术错误、过时检索、schema 偏移 SQL、截断执行），逐层探测观测后状态，因果消融排除伪影。
- **Non-obvious because**: "探针只会检测格式伪影"——匹配的流畅损坏使这一点可测试。
- **Contribution type**: diagnostic
- **Risk**: LOW — 基准构建直接，空结果仍有意义。
- **Effort**: 3-5 person-weeks
- **Closest work**: CRITIC (2024) — delta: 问模型是否在交互式批评之前就内部检测到工具失败。
- **He Score**: Longevity 4 + Passion 3 + Application 4 + Uniqueness 4 = **15/20**
- **Anti-pattern flags**: 无
- **Quick novelty**: LIKELY NOVEL — ToolScan/SpecTool 评估输出文本中的工具错误模式，不探测隐状态
- **Why this ranks #6**: 提供社区基础设施（benchmark），为 Rank 1-5 的方法工作提供评估平台。低风险，结果对整个领域有价值。

---

## Eliminated Ideas

| # | Idea | Stage | Reason |
|---|------|-------|--------|
| IDEA-10 | Is Reflection a General Skill or a Tool-Specific Heuristic? | He Filter (15/20，rank 7) | 分数达标但排名靠后——Longevity 4, Application 4, 迁移问题有趣但不如前 6 紧迫 |
| IDEA-03 | Trust the Tool Only When the Update Is Coherent | He Filter (14/20，rank 8) | Uniqueness 3——几何分析方法较常规，与 SEPs 的差异化不够鲜明 |
| IDEA-05 | Reflection as a Direction: Activation Steering for Post-Tool Skepticism | He Filter (14/20，rank 9) | Uniqueness 3——已有 ASA (2026) 做工具调用域适配的激活引导，差异化风险 |
| IDEA-09 | A Preverbal Error Register for Agents | He Filter (14/20，rank 10) | Application 3——偏诊断性，直接应用场景较窄 |

注：所有淘汰 idea 均通过可行性、新颖性和影响力过滤，仅因 He 综合分排名靠后未进入 Top 6。它们仍是有价值的研究方向。

---

## Risk Distribution of Survivors
| Risk Level | Count | Ideas |
|------------|-------|-------|
| HIGH | 2 | IDEA-02 (Rank 1), IDEA-08 (Rank 5) |
| MEDIUM | 1 | IDEA-04 (Rank 2) |
| LOW | 3 | IDEA-01 (Rank 3), IDEA-07 (Rank 4), IDEA-06 (Rank 6) |

---

## 建议的研究策略

**推荐组合**：先做 IDEA-07 + IDEA-01（2-4 周，低风险诊断，验证核心假设），再做 IDEA-02 或 IDEA-04（6-9 周，高回报方法工作），以 IDEA-06 提供的 benchmark 贯穿始终。

1. **Phase A (诊断验证, 2-4 周)**: 先跑 IDEA-07 (readout gap) + IDEA-01 (工具必要性探测)——若 gap 显著或探针有效，为后续方法工作提供坚实动机
2. **Phase B (方法突破, 6-9 周)**: 基于 Phase A 结果选择 IDEA-02 (潜在循环) 或 IDEA-04 (探针引导搜索)
3. **基础设施**: IDEA-06 的 benchmark 可并行构建，服务于所有实验

---

## Suggested Next Steps
1. 对 Top 2 ideas 运行 `/idea-screen` 进行深度多维筛选
2. 对 #1 ranked idea 运行 `/idea-refine` 进行迭代打磨
3. 文献调研已完成，landscape 数据充分

---

## Methodology Notes
- 头脑风暴模型: gpt-5.4, xhigh reasoning effort
- 过滤流程: 可行性 → 新颖性快检 (2-3 搜索/idea) → 影响力 → Prof. He 四维 (阈值 12/20) → 反模式检查
- 新颖性检查为快速检查；运行 `/idea-screen` 可获得深度新颖性验证
- Prof. He 分数为研究者无关评估（Passion 默认 3），除非用户提供偏好信息
