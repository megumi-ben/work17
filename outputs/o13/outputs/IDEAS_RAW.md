# 生成的研究 Ideas（原始）

**方向**: 多智能体中的会话漂移与共享记忆退化（Conversation Drift in Multi-Agent Shared Memory）
**日期**: 2026-03-18
**模型**: gpt-5.4 (xhigh reasoning)
**景观来源**: outputs/LANDSCAPE.md（25篇论文的系统综述）
**生成数量**: 12
**Codex Thread ID**: 019d0111-a442-7a02-adc5-fc7442a0e899

---

## IDEA-01: Contamination Thresholds in Shared Conversational Memory
- **Thesis**: We show that irreversible multi-agent drift appears only when shared-memory contamination has reproduction number R_mem > 1 by modeling write-read-summarize loops as a branching process.
- **Gap addressed**: G1（漂移-退化因果闭环未建模）, G8（错误传播放大效应缺乏实证）
- **Core mechanism**: 把"错误记忆项"视为可繁殖对象，定义 R_mem 为一条错误写入在后续轮次中诱发的错误后代数；用单点注错+回放估计临界点。骨架实验：注入1条错事实，观察20轮后错误后代是否爆炸。
- **Non-obvious because**: 直觉会说漂移太语义化，不可能被低维动力学描述；但如果一个标量阈值能跨模型/任务预测崩溃，说明关键不在措辞，而在反馈拓扑。
- **Contribution type**: theoretical result
- **Risk**: HIGH — 动力学抽象可能过粗，但即使阈值不存在，负结果也很锋利
- **Effort**: 6-8 person-weeks
- **Closest work**: Drift No More (Dongre et al., 2025) — delta: 从单向漂移过程变为写-读-摘要闭环污染过程，给出临界阈值而非均衡描述

---

## IDEA-02: Stale but Stable: Why Strong Memory Consistency Can Increase Multi-Agent Drift
- **Thesis**: We show that bounded staleness reduces collective lock-in to early mistakes by preserving temporary belief diversity during coordination.
- **Gap addressed**: G2（记忆一致性模型缺失）, G9（时序/因果一致性协议空白）
- **Core mechanism**: 设计多版本共享记忆，控制 agent 读当前版、因果版、τ步旧版；根据"共识形成速度"自适应调 staleness。骨架实验：早期塞入高置信错摘要，对比强一致/因果一致/有界陈旧。
- **Non-obvious because**: 直觉会说"越新越好"；错在新鲜度也会放大早期错误的一致锁定。
- **Contribution type**: empirical finding
- **Risk**: MEDIUM — 实验很快能做，但效应可能依赖任务结构
- **Effort**: 3-5 person-weeks
- **Closest work**: Multi-Agent Memory Architecture (Yu et al., 2026) — delta: 首次把"一致性强度"作为可操纵变量做因果检验

---

## IDEA-03: MemDrift-Bench: Ground-Truth State Tracking for Shared-Memory Degradation
- **Thesis**: We show that task accuracy hides severe shared-memory decay by constructing tasks with latent state transitions that expose information loss, contradiction debt, and stale residues separately.
- **Gap addressed**: G3（共享记忆退化专用评测基准不存在）
- **Core mechanism**: 构造带隐藏真值状态的任务：真值翻转、必须更新、延迟后果；指标分离为信息丢失、矛盾债、过时残留。骨架实验：小型 text-world/QA 状态机。
- **Non-obvious because**: 直觉会说任务分数已经足够；错在短时任务可以"做对题但记错账"。
- **Contribution type**: diagnostic
- **Risk**: LOW — 即使方法没拉开差距，基准本身就有价值
- **Effort**: 4-6 person-weeks
- **Closest work**: M3MAD-Bench (2026) — delta: 专测共享记忆退化（信息损失/矛盾/过时），而非辩论轮次/agent数饱和

---

## IDEA-04: Forgetting Together: Dependency-Aware Shared-Memory Pruning for Multi-Agent Systems
- **Thesis**: We show that coordinated forgetting beats local recency pruning by retaining low-frequency but high-liability facts according to downstream dependency.
- **Gap addressed**: G4（单agent遗忘策略未扩展到多agent）, G11（认知遗忘模型适用性未验证）
- **Core mechanism**: 从读写 provenance 构图，按"未来依赖度+忘掉后矛盾风险+重推导成本"做全局裁剪，而非按 recency/frequency。骨架实验：在现有框架上加 tracing 后，对比 recency/Ebbinghaus。
- **Non-obvious because**: 直觉会说保留最近或最常见内容即可；错在低频但高承诺的事实最不能忘。
- **Contribution type**: new method
- **Risk**: MEDIUM — 依赖图质量决定上限
- **Effort**: 5-7 person-weeks
- **Closest work**: A-MEM (Xu et al., 2025) — delta: 从单agent遗忘曲线变成多agent共享预算与依赖责任最优化

---

## IDEA-05: Type-Aware Consistency for Heterogeneous Multi-Agent Memory
- **Thesis**: We show that a uniform consistency rule is suboptimal in heterogeneous teams by committing factual, temporal, and strategic claims with dimension-specific quorums.
- **Gap addressed**: G7（异构agent记忆一致性挑战）, G2（一致性模型缺失）
- **Core mechanism**: 先给 claim 做类型化（事实/时序/策略），再给不同 agent 按维度建立可靠性画像；事实写入要工具/证据 quorum，策略写入要多样性 quorum。骨架实验：planner + 小模型 retriever + calculator tool。
- **Non-obvious because**: 直觉会说"最强模型写就行"；错在异构团队里，强 generalist 并不在每个维度都最可靠。
- **Contribution type**: new method
- **Risk**: MEDIUM — claim typing 和校准可能噪声较大
- **Effort**: 6-8 person-weeks
- **Closest work**: Collaborative Memory (Rezazadeh et al., 2025) — delta: 从访问控制走到"按 claim 维度定义提交语义"

---

## IDEA-06: MemoryScope: Leading Indicators of Shared-Memory Decay
- **Thesis**: We show that memory decay is predictable several rounds before task failure by tracking unsupported summary mass, contradiction velocity, and stale exposure online.
- **Gap addressed**: G10（记忆退化可观测性工具缺失）, G8（错误传播放大）
- **Core mechanism**: 在线记录每条摘要的支撑度、矛盾增长速度、过时记忆暴露率，做 failure hazard 预测或作为 repair trigger。骨架实验：一个 tracing 层 + 简单 hazard model。
- **Non-obvious because**: 直觉会说失败前看不出来；错在 memory-object 级别的异常会早于最终输出崩溃。
- **Contribution type**: diagnostic
- **Risk**: LOW — 即使预测不完美，也会成为后续 benchmark/method 的标配仪表盘
- **Effort**: 3-4 person-weeks
- **Closest work**: Agent Drift (Rath, 2026) — delta: "记忆对象级早期预警"，不是"行为级事后打分"

---

## IDEA-07: Do Shared Rationales Rot? Causal Evidence from Multi-Agent Debate
- **Thesis**: We show that sharing rationales accelerates late-round collapse more than sharing final answers by increasing reuse of flawed intermediate abstractions.
- **Gap addressed**: G6（辩论漂移与共享推理链退化关联未建立）
- **Core mechanism**: 对比 answer-only、rationale-only、proof-sketch、带 provenance 的 rationale 过滤；测 reasoning novelty、error recycling、最终正确率。骨架实验：HotpotQA/MMLU debate 即可。
- **Non-obvious because**: 直觉会说"更多推理透明度一定更好"；错在低质量 rationale 一旦进入共享记忆会迅速获得权威性。
- **Contribution type**: empirical finding
- **Risk**: MEDIUM — 可能强依赖任务与 prompt
- **Effort**: 4-6 person-weeks
- **Closest work**: DebateSim (2025) — delta: 操纵"什么推理产物被共享"做因果实验，不只是分析 CoT 漂移

---

## IDEA-08: CausalGuard: Commit-Time Validation for Shared Conversational Memory
- **Thesis**: We show that many harmful memory writes are causally invalid rather than factually false by blocking summaries that violate event-time and dependency constraints before publication.
- **Gap addressed**: G9（时序/因果一致性协议空白）, G2（一致性模型缺失）
- **Core mechanism**: 每条记忆写入附带来源片段、时间戳、依赖前提；commit 时检查偏序与支撑是否满足，不满足就拒绝发布。骨架实验：长程规划/text-world。
- **Non-obvious because**: 直觉会说 fact checking 就够；错在很多灾难性写入"句子看着真"但因果上根本不成立。
- **Contribution type**: new method
- **Risk**: MEDIUM — 支撑抽取若不稳会拖累效果
- **Effort**: 6-8 person-weeks
- **Closest work**: MAGMA (Jiang et al., 2026) — delta: "可执行的提交协议"，不是"图式存储分解"

---

## IDEA-09: Drift as Equilibrium Below Threshold, Degeneration Above It
- **Thesis**: We show that the field's competing drift theories are two regimes of the same system by adding shared-memory field strength and feedback gain to bounded-KL dynamics.
- **Gap addressed**: G5（漂移度量理论分歧未解）, G1（因果闭环）
- **Core mechanism**: 给现有 drift 动力学加入"外部共享记忆场"和"反馈增益"，推导 bifurcation diagram，再用模拟+真实 trace 验证不同 regime。
- **Non-obvious because**: 直觉会说"均衡论"和"退化论"彼此冲突；错在它们可能只是同一系统不同参数区间。
- **Contribution type**: new formulation
- **Risk**: HIGH — 统一失败也很有价值，但理论要足够干净
- **Effort**: 8-10 person-weeks
- **Closest work**: Drift No More (Dongre et al., 2025) — delta: 引入共享记忆场，把 benign equilibrium 和 pathological degeneration 放进同一相图

---

## IDEA-10: One Bad Write Is Enough: Measuring Memory Error Amplification in Agent Teams
- **Thesis**: We show that a small minority of writes explains most downstream failure by estimating each memory item's amplification factor through counterfactual replay.
- **Gap addressed**: G8（错误传播放大效应）, G10（可观测性）
- **Core mechanism**: 定义 MAF（Memory Amplification Factor）：一条写入带来的未来错误质量增量；通过删除/重插/回放估计。骨架实验：离线 trace 上做单项 ablation。
- **Non-obvious because**: 直觉会说数错写入数或矛盾数就行；错在破坏力取决于复用中心性，而不是数量。
- **Contribution type**: diagnostic
- **Risk**: LOW — 即使暂时不做修复，集中度结果本身就很 publishable
- **Effort**: 4-5 person-weeks
- **Closest work**: Stay Focused (Becker et al., 2025) + From Spark to Fire (Xie et al., 2026) — delta: 到"记忆项级别"的因果归因，而非工作流级根因分类或消息级传播模型

---

## IDEA-11: Checkpoint on Dissent: Using Structured Disagreement to Repair Shared Memory
- **Thesis**: We show that disagreement is the best trigger for memory repair by branching, verifying, and merging only when dissent targets the same high-centrality memory item.
- **Gap addressed**: G1（因果闭环）, G8（错误放大）, G9（记忆协议空白）
- **Core mechanism**: 把 dissent 对齐到具体 memory object；仅在高中心性对象上触发分支、验证、合并，替代固定周期 reconciliation。骨架实验：周期注错，对比 periodic checkpoint。
- **Non-obvious because**: 直觉会说分歧只是噪声；错在分歧恰好提供了"哪里最不确定"的局部化信号。
- **Contribution type**: new method
- **Risk**: MEDIUM — 难点在于把 dissent 稳定映射到记忆对象
- **Effort**: 5-7 person-weeks
- **Closest work**: Free-MAD (Cui et al., 2025) — delta: 把"不共识"从推理策略变成记忆维护控制信号

---

## IDEA-12: No Free Merge: Impossibility Results for Commutative Shared Memory in Agent Dialogue
- **Thesis**: We show that semantically safe shared memory cannot be simultaneously commutative, monotonic, and contradiction-bounded by formalizing conversational merge as dependent claim composition.
- **Gap addressed**: G2（一致性模型缺失）, G9（时序/因果协议空白）
- **Core mechanism**: 形式化 conversational memory merge，证明在带依赖/互斥世界状态的设置下不存在同时满足三性质的通用 merge；再给出最小放松版本。骨架实验：合成 counterexample suite。
- **Non-obvious because**: 直觉会说 CRDT 已经解决合并问题；错在语义蕴含使"各自正确的摘要"合起来仍可能生成伪结论。
- **Contribution type**: theoretical result
- **Risk**: HIGH — 定理假设若不自然会被质疑，但一旦站住脚会非常强
- **Effort**: 7-9 person-weeks
- **Closest work**: Multi-Agent Memory Architecture (Yu et al., 2026) — delta: merge semantics 的不可能性/放松定理，而非另一种内存层级设计
