# 筛选后的研究 Ideas

**方向**: 多智能体中的会话漂移与共享记忆退化（Conversation Drift in Multi-Agent Shared Memory）
**日期**: 2026-03-18
**流程**: 生成 12 个 ideas → 可行性过滤(12存活) → 新颖性快检(12存活,3需深查) → 影响力过滤(12存活) → Prof. He 4维过滤(6推荐) → 反模式检查
**景观来源**: outputs/LANDSCAPE.md（25篇论文系统综述）
**Codex Thread ID**: 019d0111-a442-7a02-adc5-fc7442a0e899

---

## 存活 Ideas（按 He 综合分排序）

### Rank 1: Contamination Thresholds in Shared Conversational Memory (IDEA-01)
- **Thesis**: 我们证明不可逆多 agent 漂移仅在共享记忆污染的再生数 R_mem > 1 时出现，通过将写-读-摘要循环建模为分枝过程。
- **Gap addressed**: G1（漂移-退化因果闭环）, G8（错误传播放大）
- **Core mechanism**: 定义 R_mem 为一条错误写入在后续轮次中诱发的错误后代数；通过单点注错+回放估计临界点。
- **Non-obvious because**: 漂移看似太语义化、无法用低维动力学描述；但如果标量阈值能跨模型/任务预测崩溃，说明关键在反馈拓扑而非措辞。
- **Contribution type**: theoretical result
- **Risk**: HIGH — 动力学抽象可能过粗，但阈值不存在的负结果同样锋利
- **Effort**: 6-8 person-weeks
- **Closest work**: Drift No More (Dongre et al., 2025) — delta: 闭环污染过程+临界阈值 vs 单向均衡描述
- **He Score**: Longevity 5 + Passion 3 + Application 4 + Uniqueness 5 = **17/20**
- **Anti-pattern flags**: 无
- **Quick novelty**: LIKELY NOVEL
- **为何排名第一**: 如果 R_mem 阈值成立，将成为该领域的基础性理论工具——类似流行病学 R0 对传染病的预测力。正负结果均可发表，ICML 理论贡献明确。

---

### Rank 2: Do Shared Rationales Rot? Causal Evidence from Multi-Agent Debate (IDEA-07)
- **Thesis**: 我们证明共享推理链比共享最终答案更加速晚轮崩溃，因为有缺陷的中间抽象被大量复用。
- **Gap addressed**: G6（辩论漂移与共享推理链退化关联未建立）
- **Core mechanism**: 对比 answer-only / rationale-only / proof-sketch / 带 provenance 过滤的 rationale；测 reasoning novelty、error recycling、最终正确率。
- **Non-obvious because**: "更多推理透明度一定更好"是常识；错在低质量 rationale 进入共享记忆后会迅速获得权威性。
- **Contribution type**: empirical finding
- **Risk**: MEDIUM — 可能依赖任务和 prompt 设计
- **Effort**: 4-6 person-weeks
- **Closest work**: DebateSim (2025) — delta: 操纵"什么推理产物被共享"做因果实验，而非仅分析 CoT 漂移
- **He Score**: Longevity 5 + Passion 3 + Application 4 + Uniqueness 5 = **17/20**
- **Anti-pattern flags**: 无
- **Quick novelty**: LIKELY NOVEL
- **为何排名第二**: 挑战"透明度总是好的"这一领域默认假设，实验设计清晰（骨架实验1周内可完成），正反结果都有价值。

---

### Rank 3: Stale but Stable: Why Strong Memory Consistency Can Increase Multi-Agent Drift (IDEA-02)
- **Thesis**: 我们证明有界陈旧（bounded staleness）通过保持信念多样性减少对早期错误的集体锁定。
- **Gap addressed**: G2（一致性模型缺失）, G9（时序/因果协议空白）
- **Core mechanism**: 多版本共享记忆，控制 agent 读当前版/因果版/τ步旧版；自适应调 staleness。
- **Non-obvious because**: "越新越好"是直觉；错在新鲜度放大早期错误的一致锁定。
- **Contribution type**: empirical finding
- **Risk**: MEDIUM — 实验很快能做，但效应可能依赖任务结构
- **Effort**: 3-5 person-weeks
- **Closest work**: Multi-Agent Memory Architecture (Yu et al., 2026) — delta: 首次把"一致性强度"作为可操纵变量做因果检验
- **He Score**: Longevity 4 + Passion 3 + Application 5 + Uniqueness 4 = **16/20**
- **Anti-pattern flags**: 无
- **Quick novelty**: LIKELY NOVEL
- **为何排名第三**: 最短路径到可发表结果（3-5周），反直觉发现对系统设计有直接指导意义。

---

### Rank 4: Drift as Equilibrium Below Threshold, Degeneration Above It (IDEA-09)
- **Thesis**: 我们证明领域中竞争的漂移理论是同一系统的两个 regime，通过引入共享记忆场强度和反馈增益到有界KL动力学中。
- **Gap addressed**: G5（漂移度量理论分歧未解）, G1（因果闭环）
- **Core mechanism**: 给 drift 动力学加入"外部共享记忆场"和"反馈增益"参数，推导 bifurcation diagram，用模拟+真实 trace 验证。
- **Non-obvious because**: 均衡论和退化论看似矛盾；实际可能是同一系统不同参数区间的表现。
- **Contribution type**: new formulation
- **Risk**: HIGH — 统一失败也有价值，但理论需足够干净
- **Effort**: 8-10 person-weeks
- **Closest work**: Drift No More (Dongre et al., 2025) — delta: 引入共享记忆场，把 benign equilibrium 和 pathological degeneration 放进同一相图
- **He Score**: Longevity 5 + Passion 3 + Application 3 + Uniqueness 5 = **16/20**
- **Anti-pattern flags**: 无
- **Quick novelty**: LIKELY NOVEL
- **为何排名第四**: 理论野心最大——如果成功将统一领域内两个竞争框架。投入较高但收益可能改变领域理解。

---

### Rank 5: No Free Merge: Impossibility Results for Commutative Shared Memory in Agent Dialogue (IDEA-12)
- **Thesis**: 我们证明语义安全的共享记忆不可能同时具备可交换性、单调性和矛盾有界性，通过将对话合并形式化为依赖声明组合。
- **Gap addressed**: G2（一致性模型缺失）, G9（协议空白）
- **Core mechanism**: 证明在带依赖/互斥世界状态的设置下不存在同时满足三性质的通用 merge；给出最小放松版本。
- **Non-obvious because**: CRDT 已解决合并问题是常识；错在语义蕴含使"各自正确的摘要"合起来仍可能产生伪结论。
- **Contribution type**: theoretical result
- **Risk**: HIGH — 假设若不自然会被质疑，但站住脚会非常强
- **Effort**: 7-9 person-weeks
- **Closest work**: Multi-Agent Memory Architecture (Yu et al., 2026) — delta: merge semantics 不可能性定理 vs 内存层级设计
- **He Score**: Longevity 5 + Passion 3 + Application 3 + Uniqueness 5 = **16/20**
- **Anti-pattern flags**: 无
- **Quick novelty**: LIKELY NOVEL
- **为何排名第五**: CAP 定理级别的贡献潜力——为整个领域划定理论边界。

---

### Rank 6: Forgetting Together: Dependency-Aware Shared-Memory Pruning for Multi-Agent Systems (IDEA-04)
- **Thesis**: 我们证明协调遗忘优于局部近因裁剪，通过按下游依赖度保留低频但高承诺的事实。
- **Gap addressed**: G4（单agent遗忘未扩展到多agent）, G11（认知遗忘模型适用性）
- **Core mechanism**: 从读写 provenance 构图，按"未来依赖度+忘掉后矛盾风险+重推导成本"做全局裁剪。
- **Non-obvious because**: 保留最近/最常见内容是常识；错在低频但高承诺的事实最不能忘。
- **Contribution type**: new method
- **Risk**: MEDIUM — 依赖图质量决定上限
- **Effort**: 5-7 person-weeks
- **Closest work**: A-MEM (Xu et al., 2025) — delta: 从单agent遗忘曲线到多agent共享预算与依赖责任优化
- **He Score**: Longevity 4 + Passion 3 + Application 4 + Uniqueness 4 = **15/20**
- **Anti-pattern flags**: 无
- **Quick novelty**: LIKELY NOVEL
- **为何排名第六**: 最实用的方法贡献——直接可集成到现有多agent框架，解决迫切的工程问题。

---

## 淘汰 Ideas

| # | Idea | 阶段 | 原因 |
|---|------|------|------|
| IDEA-03 | MemDrift-Bench | He Filter (14/20, 保留但未进 top 6) | MEMTRACK (2025) 已覆盖邻近空间；Uniqueness 分较低 (3)。⚠️ 反模式：agent 记忆 benchmark 赛道日趋拥挤 |
| IDEA-05 | Type-Aware Consistency | He Filter (15/20, 保留但未进 top 6) | 与 IDEA-02 存在主题重叠（均涉及一致性模型），IDEA-02 更反直觉 |
| IDEA-06 | MemoryScope | He Filter (15/20, 保留但未进 top 6) | "From Spark to Fire" (2026) 已提供类似的早期风险判据；Uniqueness 分降至 3 |
| IDEA-08 | CausalGuard | He Filter (14/20, 保留但未进 top 6) | 方法本身扎实但创新度不如 IDEA-01/12 的理论贡献；有"A+B stitching"倾向 |
| IDEA-10 | One Bad Write | He Filter (14/20, 保留但未进 top 6) | "From Spark to Fire" (Xie et al., 2026) 已建模类似的错误级联与放大；Uniqueness 分降至 3 |
| IDEA-11 | Checkpoint on Dissent | He Filter (15/20, 保留但未进 top 6) | 扎实的方法贡献，但 dissent-to-memory 映射的稳定性是主要风险 |

> **注意**: 所有淘汰 idea 分数均 ≥ 14/20（远超阈值 12/20），属于"优中选优"。特别是 IDEA-05（Type-Aware Consistency）和 IDEA-11（Checkpoint on Dissent）可作为 backup。

---

## 存活 Ideas 的风险分布
| 风险等级 | 数量 | Ideas |
|----------|------|-------|
| HIGH | 3 | IDEA-01, IDEA-09, IDEA-12 |
| MEDIUM | 2 | IDEA-02, IDEA-07 |
| LOW | 1 | IDEA-04 |

---

## 建议下一步
1. 运行 `/idea-screen` 对 top 6 ideas 进行深度多维筛选（新颖性验证 + 审稿人模拟 + 战略评估）
2. 运行 `/idea-refine` 对 #1 和 #2 ranked ideas 进行迭代精炼
3. 推荐组合策略：
   - **主攻**: IDEA-01（理论贡献，定义领域框架）
   - **副攻**: IDEA-07（实验贡献，挑战常识假设）
   - **保底**: IDEA-02（最快出结果，3-5周）

---

## 方法论说明
- 头脑风暴模型: gpt-5.4 with xhigh reasoning effort
- 过滤流程: 可行性 → 新颖性快检 → 影响力 → Prof. He 4维 (阈值: 12/20) → 反模式检查
- 新颖性检查为快速版（每 idea 2-3次搜索）；运行 `/idea-screen` 可获得深度新颖性验证
- He 分数为研究者无关评估（Passion 默认 3），如有用户偏好信息可调整
- 关键新发现："From Spark to Fire" (Xie et al., 2026) 部分覆盖了错误级联建模，影响 IDEA-06/10 的独特性评估
