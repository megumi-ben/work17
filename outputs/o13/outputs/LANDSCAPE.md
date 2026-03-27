# 文献景观图: 多智能体中的会话漂移与共享记忆退化

**日期**: 2026-03-18
**分析论文数**: 25
**数据来源**: Web (arXiv, Semantic Scholar, Google Scholar, ACM DL)

## 摘要概述

多智能体 LLM 系统中的「会话漂移」与「共享记忆退化」是两个紧密耦合但研究相对分散的问题。近两年（2024-2026）的文献呈现三条主线：（1）**漂移现象的度量与分析**——从单 agent 的上下文漂移到多 agent 的协调漂移，研究者开始建立形式化框架（如 Agent Stability Index、Context Equilibria）；（2）**记忆架构的工程化**——从单 agent 记忆（A-MEM, LightMem）到多 agent 共享记忆（G-Memory, Collaborative Memory, MaaS），体系结构借鉴从认知科学到计算机体系结构的多学科思路；（3）**多 agent 辩论/讨论中的问题漂移**——Stay Focused、DebateSim 等工作揭示多轮交互中性能退化的根因。

然而，**几乎没有工作同时研究漂移与记忆退化的因果关系**——即共享记忆如何导致漂移，漂移又如何反过来污染共享记忆。这个因果闭环（causal loop）是最大的研究空白。此外，**多 agent 记忆一致性**被多篇综述指为最关键的未解问题，但缺乏形式化的一致性模型和相应的诊断工具。

## 论文表

| ID | 论文 | 作者 | 年份 | 会议/期刊 | 方法 | 关键结果 | 相关性 | 来源 |
|----|-------|---------|------|-------|--------|------------|-----------|--------|
| P01 | Agent Drift: Quantifying Behavioral Degradation in Multi-Agent LLM Systems Over Extended Interactions | Rath | 2026 | arXiv preprint | Agent Stability Index (ASI), 12维度量框架 | 600轮交互中近50%工作流出现语义漂移 | ★★★ 核心——直接定义并度量多 agent 漂移 | web |
| P02 | Stay Focused: Problem Drift in Multi-Agent Debate | Becker, Kaesberg, Stephan, Wahle, Ruas, Gipp | 2025 | arXiv preprint | DRIFTJudge + DRIFTPolicy | 170组讨论分析：进展不足(35%)、反馈质量差(26%)、清晰度不足(25%)为漂移主因 | ★★★ 核心——多 agent 辩论中问题漂移的诊断与缓解 | web |
| P03 | Drift No More? Context Equilibria in Multi-Turn LLM Interactions | Dongre, Rossi, Lai, Yoon, Hakkani-Tür, Bui | 2025 | arXiv preprint | 基于 KL 散度的随机过程均衡模型 | 漂移可被建模为可控均衡而非不可逆退化；简单提醒干预有效 | ★★★ 核心——漂移的理论形式化 | web |
| P04 | Multi-Agent Memory from a Computer Architecture Perspective | Yu, Yu, Zhang, Ni, Yin, Yang, Zhao, Zhao | 2026 | arXiv preprint (SIGARCH) | 三层记忆层次(I/O, cache, memory)；共享/分布式范式 | 识别缓存共享和结构化访问控制为两大协议空白；一致性为核心挑战 | ★★★ 核心——多 agent 记忆架构的系统化分析 | web |
| P05 | G-Memory: Tracing Hierarchical Memory for Multi-Agent Systems | Zhang, Fu, Wan, Yu, Wang, Yan | 2025 | arXiv preprint | 三层图层次(insight, query, interaction) | 具身任务成功率提升20.89%，知识QA准确率提升10.12% | ★★★ 核心——多 agent 层次化记忆系统 | web |
| P06 | Collaborative Memory: Multi-User Memory Sharing in LLM Agents with Dynamic Access Control | Rezazadeh, Li, Lou, Zhao, Wei, Bao | 2025 | arXiv preprint | 双层记忆(private/shared) + 动态访问控制 | 实现细粒度读写策略和可审计知识共享 | ★★☆ 高相关——共享记忆的访问控制框架 | web |
| P07 | Memory Sharing for Large Language Model based Agents (INMS) | Gao, Zhang | 2024 | arXiv preprint | 异步交互范式，共享对话记忆池 | 跨三个领域显著提升响应精度 | ★★☆ 高相关——多 agent 记忆共享的早期工作 | web |
| P08 | A-MEM: Agentic Memory for LLM Agents | Xu, Liang, Mei, Gao, Tan, Zhang | 2025 | arXiv preprint | Zettelkasten 方法 + Ebbinghaus 遗忘曲线 | 动态记忆组织和自适应遗忘机制 | ★★☆ 高相关——单 agent 遗忘机制，可推广至多 agent | web |
| P09 | LightMem: Lightweight and Efficient Memory-Augmented Generation | Fang, Deng et al. | 2025 | ICLR 2026 | Atkinson-Shiffrin 三阶段记忆模型 + 压缩 | Token使用降低10x-38x，准确率提升2-6% | ★★☆ 高相关——高效记忆管理，主题分割防止信息干扰 | web |
| P10 | MAGMA: A Multi-Graph based Agentic Memory Architecture | Jiang, Li, Li, Li | 2026 | arXiv preprint | 多图(语义/时序/因果/实体)解耦记忆 | 推理准确率提升45.5%，token消耗降低95% | ★★☆ 高相关——记忆表征解耦设计 | web |
| P11 | Memory as a Service (MaaS) | Li | 2025 | arXiv position paper | 将记忆从绑定状态解耦为独立可调用服务 | 提出记忆的公私二重性和按需互操作 | ★★☆ 高相关——共享记忆的服务化架构思路 | web |
| P12 | MemIndex: Agentic Event-based Distributed Memory Management for Multi-agent Systems | Saleh, Tarkoma et al. | 2025 | ACM TAAS | 意图索引二部图 + 发布/订阅模型 | 延迟降低34-56%，CPU降低57-75%，内存降低23-76% | ★★☆ 高相关——分布式记忆管理的工程实现 | web |
| P13 | Intrinsic Memory Agents: Heterogeneous Multi-Agent LLM Systems through Structured Contextual Memory | Yuen, Gomez Medina, Su, Du, Sobey | 2025 | arXiv preprint | Agent 特有的内在记忆模板 | PDDL/FEVER/ALFWorld上达到或超过现有方法 | ★★☆ 高相关——异构 agent 的独立记忆演化 | web |
| P14 | Improving Factuality and Reasoning in Language Models with Multiagent Debate | Du, Li, Torralba, Tenenbaum, Mordatch | 2023 | ICML 2024 | 多 agent 辩论提升事实性 | 辩论可提升推理质量但有规模上限 | ★☆☆ 基础——多 agent 辩论的开创性工作 | web |
| P15 | M3MAD-Bench: Are Multi-Agent Debates Really Effective Across Domains and Modalities? | 多位作者 | 2026 | arXiv preprint | 5领域多模态统一评测框架 | Agent 数量饱和效应；轮次增加超过阈值后性能下降 | ★★☆ 高相关——漂移/退化的评测基准 | web |
| P16 | DebateSim: CoT Drift in Multi-Agent Debate Systems | 多位作者 | 2025 | Workshop paper | 多角色辩论架构 + CoT漂移分析 | 测量辩论轮次间的引用密度和反驳率变化 | ★★☆ 高相关——CoT漂移的专门分析 | web |
| P17 | Memory for Autonomous LLM Agents: Mechanisms, Evaluation, and Emerging Frontiers | 多位作者 | 2026 | arXiv survey | 系统综述：记忆形成/演化/检索 | 识别记忆一致性和多 agent 同步为关键挑战 | ★★☆ 高相关——最新记忆综述 | web |
| P18 | Memory in the Age of AI Agents: A Survey | Liu et al. | 2025 | arXiv survey | 全面综述 agent 记忆机制 | 涵盖记忆类型分类、评估框架和新兴方向 | ★★☆ 高相关——权威综述 | web |
| P19 | Rethinking Memory Mechanisms of Foundation Agents | 多位作者 | 2026 | arXiv survey | 记忆机制的重新审视 | 关注记忆动态、整合和遗忘的新范式 | ★★☆ 高相关——最新记忆机制综述 | web |
| P20 | Anatomy of Agentic Memory: Taxonomy and Empirical Analysis | 多位作者 | 2026 | arXiv preprint | 记忆评估和系统限制的实证分析 | 建立记忆机制分类法并揭示评估局限 | ★★☆ 高相关——记忆机制的系统性分析 | web |
| P21 | Collaborative Multi-Agent Optimization for Personalized Memory System | 多位作者 | 2026 | arXiv preprint | 多 agent 协作优化个性化记忆 | 通过协作优化提升记忆个性化质量 | ★☆☆ 中等相关 | web |
| P22 | Memory Management and Contextual Consistency for Long-Running Low-Code Agents | 多位作者 | 2025 | arXiv preprint | 长期运行 agent 的上下文一致性管理 | 解决长时运行中的记忆管理和上下文保持 | ★★☆ 高相关——上下文一致性的工程方案 | web |
| P23 | Free-MAD: Consensus-Free Multi-Agent Debate | Cui, Fu, Zhang | 2025 | arXiv preprint | 无共识多 agent 辩论 | 避免虚假共识，保持观点多样性 | ★☆☆ 中等相关——辩论中共识形成的替代方案 | web |
| P24 | AgentRM: An OS-Inspired Resource Manager for LLM Agent Systems | 多位作者 | 2026 | arXiv preprint | 操作系统启发的 agent 资源管理 | 包括记忆资源的统一管理框架 | ★☆☆ 中等相关——系统层面的资源管理视角 | web |
| P25 | Agentic Memory: Learning Unified Long-Term and Short-Term Memory Management | 多位作者 | 2026 | arXiv preprint | 统一长短期记忆管理 | 通过学习策略平衡记忆保留与遗忘 | ★★☆ 高相关——记忆管理的学习方法 | web |

## 主题分析

### 主题 1: 多 Agent 行为漂移的度量与形式化
**状态**: emerging（2025-2026年快速发展）
**主导方法**: 提出漂移分类（语义漂移/协调漂移/行为漂移）+ 量化度量指标
**论文**: P01, P02, P03, P15, P16

Agent Drift (P01) 首次系统定义了多 agent 系统中的行为漂移，提出 Agent Stability Index (ASI) 覆盖12个维度。Stay Focused (P02) 聚焦于多 agent 辩论场景中的「问题漂移」，通过170组人工标注讨论识别三大漂移根因。Drift No More (P03) 提供了最强的理论贡献——将漂移形式化为有界随机过程中的可控均衡现象，而非不可逆退化。

**关键共识**: 漂移是多 agent 系统中普遍存在的现象，在600轮交互中可影响近50%的工作流。
**关键分歧**: 漂移是否可逆？P01倾向于认为漂移是渐进退化，P03则论证漂移本质上是可控均衡。
**空白**: 现有度量主要关注单一场景（辩论或任务执行），缺乏跨场景通用的漂移度量框架。

### 主题 2: 多 Agent 共享记忆架构
**状态**: active（大量2024-2026工作）
**主导方法**: 层次化记忆 + 访问控制 + 图结构
**论文**: P04, P05, P06, P07, P10, P11, P12, P13

这是文献最密集的方向。Multi-Agent Memory (P04) 从计算机体系结构角度提出三层记忆层次（I/O/cache/memory），识别缓存共享和访问控制为两大协议空白。G-Memory (P05) 使用三层图层次管理交互轨迹。Collaborative Memory (P06) 引入 private/shared 双层记忆和动态访问控制。INMS (P07) 是早期异步记忆共享工作。MAGMA (P10) 通过语义/时序/因果/实体四图解耦记忆表征。MaaS (P11) 提出将记忆解耦为独立服务。

**关键共识**: 多 agent 记忆需要层次化组织，且需要某种形式的访问控制。
**关键分歧**: 共享记忆应该是集中式（P06, P07）还是分布式（P12, P04 分布式范式）？图结构（P05, P10）是否优于简单的键值存储？
**空白**: **记忆一致性模型严重缺失**——P04明确指出这是最关键的未解问题，但没有任何工作给出形式化的一致性保证。

### 主题 3: 单 Agent 记忆管理与遗忘机制
**状态**: active（快速迭代中）
**主导方法**: 认知科学启发的记忆架构 + 自适应遗忘
**论文**: P08, P09, P25

A-MEM (P08) 将 Zettelkasten 方法与 Ebbinghaus 遗忘曲线结合，实现自适应记忆强度调节。LightMem (P09, ICLR 2026) 基于 Atkinson-Shiffrin 模型实现三阶段记忆，通过主题分割防止信息干扰。这些单 agent 方法为理解记忆退化机制提供了基础，但尚未扩展到多 agent 共享场景中的退化问题。

**关键共识**: 智能遗忘（而非简单删除）是维持记忆质量的关键。
**关键分歧**: 遗忘策略应该是基于时间的（Ebbinghaus, P08）还是基于主题/语义的（P09）？
**空白**: 单 agent 遗忘策略如何推广到共享记忆？当 Agent A 的记忆被遗忘但 Agent B 仍然引用时会发生什么？

### 主题 4: 多 Agent 辩论中的性能退化
**状态**: active
**主导方法**: 多轮辩论 + 性能追踪 + 干预策略
**论文**: P02, P14, P15, P16, P23

多 agent 辩论（MAD）是研究漂移的天然实验场。M3MAD-Bench (P15) 揭示了关键的规模效应：agent 数量增加时性能先升后饱和，辩论轮次增加超过阈值后性能显著下降。Free-MAD (P23) 发现强制共识可能导致「集体妄想」（Collective Delusion），提出无共识替代方案。

**关键共识**: 多 agent 辩论存在最优轮次/agent数量，超过后出现退化。
**关键分歧**: 退化主因是上下文污染（P15）还是错误传播（P01）？
**空白**: 辩论中的漂移研究主要关注最终任务性能，缺乏对底层共享状态（如共享推理链）退化的细粒度分析。

### 主题 5: Agent 记忆综述与基准
**状态**: mature（2025-2026综述密集发表）
**主导方法**: 综合综述 + 分类法 + 评测框架
**论文**: P17, P18, P19, P20

多篇高质量综述（P17, P18, P19, P20）系统梳理了 agent 记忆的全貌，但普遍指出多 agent 记忆是最薄弱的环节。P20的实证分析揭示了现有记忆评估的局限性。

**关键共识**: 多 agent 记忆一致性是首要未解挑战。
**空白**: 缺乏专门评测多 agent 共享记忆退化的基准（benchmark）。

## Gap Identification Matrix

| Gap ID | Gap 描述 | 证据论文 | Gap 类型 | 置信度 |
|--------|---------|----------|----------|--------|
| G1 | **漂移-退化因果闭环未建模**: 共享记忆退化导致 agent 漂移，漂移又污染共享记忆，但没有工作形式化这个因果闭环 | P01, P03, P04, P05 | overlooked formulation | HIGH |
| G2 | **多 agent 记忆一致性模型缺失**: 体系结构论文(P04)明确指出一致性为最关键挑战，但无形式化一致性模型（如类似分布式系统的线性一致性/因果一致性定义） | P04, P06, P07 | missing diagnostic | HIGH |
| G3 | **共享记忆退化的专用评测基准不存在**: 现有漂移度量(ASI)关注行为层面，无专门测量共享记忆内容退化（信息损失、矛盾累积、过时残留）的基准 | P01, P15, P20 | missing diagnostic | HIGH |
| G4 | **单 agent 遗忘策略未扩展到多 agent 共享场景**: A-MEM(P08)和LightMem(P09)的遗忘机制仅适用于单 agent，多 agent 共享记忆的协调遗忘（谁决定遗忘什么？遗忘后如何通知其他agent？）完全未探索 | P08, P09, P05, P06 | cross-domain transfer | HIGH |
| G5 | **漂移度量的理论分歧未解**: P01视漂移为退化，P03视为可控均衡——这两种框架在多 agent 共享记忆场景下是否可以统一？ | P01, P03 | resolution opportunity | MEDIUM |
| G6 | **辩论漂移与共享推理链退化的关联未建立**: 多 agent 辩论研究(P02, P16)关注最终任务性能，未分析底层共享推理状态（链式推理、共享证据）的退化过程 | P02, P16, P14 | untested assumption | MEDIUM |
| G7 | **记忆一致性在异构 agent 系统中的挑战未研究**: 不同能力的 agent (如 GPT-4 vs 小模型) 共享记忆时，记忆理解和使用的不一致性如何影响系统行为？ | P04, P13 | scaling frontier | MEDIUM |
| G8 | **错误传播的记忆放大效应缺乏实证**: 多篇论文假设 agent A 的错误输出进入 agent B 的上下文会被放大，但缺乏系统实证研究这种放大效应的速率和边界条件 | P01, P15 | untested assumption | MEDIUM |
| G9 | **时序一致性与因果一致性的记忆协议设计空白**: P04识别了需要，MAGMA(P10)解耦了时序/因果图，但无协议保证多 agent 看到的记忆在时序和因果上是一致的 | P04, P10 | overlooked formulation | MEDIUM |
| G10 | **记忆退化的可观测性工具缺失**: 在生产系统中实时监测共享记忆退化（如信息熵变化、矛盾检测、覆盖率下降）的工具和方法完全空白 | P04, P12, P22 | missing diagnostic | MEDIUM |
| G11 | **认知科学遗忘模型(Ebbinghaus等)在多 agent 协作场景的适用性未验证**: P08引入遗忘曲线但仅用于单 agent，多 agent 场景中的集体遗忘是否遵循类似规律？ | P08, P09 | untested assumption | LOW |

## 轨迹分析

（未执行完整轨迹追踪。以下为基于已分析论文的初步观察。）

**核心趋势**:
1. **从单 agent 到多 agent 记忆**: 2024年大部分工作聚焦单 agent 记忆（A-MEM, LightMem），2025-2026年明显转向多 agent 场景（G-Memory, Collaborative Memory, 体系结构视角论文）
2. **从工程到理论**: 早期工作以系统构建为主（INMS, MemIndex），近期开始出现理论化尝试（Drift No More 的均衡理论, Agent Drift 的度量框架）
3. **计算机体系结构类比日趋流行**: P04将多 agent 记忆重新框架化为体系结构问题，这一视角可能催生缓存一致性协议在 agent 系统中的移植

**活跃研究组**:
- Rutgers大学 Yongfeng Zhang 组：INMS (P07), A-MEM (P08)——从单 agent 记忆共享发展到 agentic memory
- UC San Diego Jishen Zhao 组：P04——计算机体系结构视角的记忆框架化
- Skywork AI / NUS Shuicheng Yan 组：G-Memory (P05)——层次化图记忆

## 参考文献

1. Rath, A. (2026). Agent Drift: Quantifying Behavioral Degradation in Multi-Agent LLM Systems Over Extended Interactions. arXiv:2601.04170.
2. Becker, J., Kaesberg, L.B., Stephan, A., Wahle, J.P., Ruas, T., & Gipp, B. (2025). Stay Focused: Problem Drift in Multi-Agent Debate. arXiv:2502.19559.
3. Dongre, V., Rossi, R.A., Lai, V.D., Yoon, D.S., Hakkani-Tür, D., & Bui, T. (2025). Drift No More? Context Equilibria in Multi-Turn LLM Interactions. arXiv:2510.07777.
4. Yu, Z., Yu, N., Zhang, H., Ni, W., Yin, M., Yang, J., Zhao, Y., & Zhao, J. (2026). Multi-Agent Memory from a Computer Architecture Perspective: Visions and Challenges Ahead. arXiv:2603.10062.
5. Zhang, G., Fu, M., Wan, G., Yu, M., Wang, K., & Yan, S. (2025). G-Memory: Tracing Hierarchical Memory for Multi-Agent Systems. arXiv:2506.07398.
6. Rezazadeh, A., Li, Z., Lou, A., Zhao, Y., Wei, W., & Bao, Y. (2025). Collaborative Memory: Multi-User Memory Sharing in LLM Agents with Dynamic Access Control. arXiv:2505.18279.
7. Gao, H. & Zhang, Y. (2024). Memory Sharing for Large Language Model based Agents. arXiv:2404.09982.
8. Xu, W., Liang, Z., Mei, K., Gao, H., Tan, J., & Zhang, Y. (2025). A-MEM: Agentic Memory for LLM Agents. arXiv:2502.12110.
9. Fang et al. (2025). LightMem: Lightweight and Efficient Memory-Augmented Generation. ICLR 2026. arXiv:2510.18866.
10. Jiang, D., Li, Y., Li, G., & Li, B. (2026). MAGMA: A Multi-Graph based Agentic Memory Architecture for AI Agents. arXiv:2601.03236.
11. Li, H. (2025). Memory as a Service (MaaS): Rethinking Contextual Memory as Service-Oriented Modules for Collaborative Agents. arXiv:2506.22815.
12. Saleh et al. (2025). MemIndex: Agentic Event-based Distributed Memory Management for Multi-agent Systems. ACM TAAS.
13. Yuen, S., Gomez Medina, F., Su, T., Du, Y., & Sobey, A.J. (2025). Intrinsic Memory Agents: Heterogeneous Multi-Agent LLM Systems through Structured Contextual Memory. arXiv:2508.08997.
14. Du, Y., Li, S., Torralba, A., Tenenbaum, J.B., & Mordatch, I. (2023). Improving Factuality and Reasoning in Language Models with Multiagent Debate. ICML 2024.
15. M3MAD-Bench authors (2026). M3MAD-Bench: Are Multi-Agent Debates Really Effective Across Domains and Modalities? arXiv:2601.02854.
16. DebateSim authors (2025). DebateSim: CoT Drift in Multi-Agent Debate Systems. Workshop paper.
17. Memory survey authors (2026). Memory for Autonomous LLM Agents: Mechanisms, Evaluation, and Emerging Frontiers. arXiv:2603.07670.
18. Liu et al. (2025). Memory in the Age of AI Agents: A Survey. arXiv:2512.13564.
19. Memory rethinking authors (2026). Rethinking Memory Mechanisms of Foundation Agents. arXiv:2602.06052.
20. Anatomy authors (2026). Anatomy of Agentic Memory: Taxonomy and Empirical Analysis. arXiv:2602.19320.
21. Collaborative optimization authors (2026). Collaborative Multi-Agent Optimization for Personalized Memory System. arXiv:2603.12631.
22. Long-running agents authors (2025). Memory Management and Contextual Consistency for Long-Running Low-Code Agents. arXiv:2509.25250.
23. Cui, Y., Fu, H., & Zhang, H. (2025). Free-MAD: Consensus-Free Multi-Agent Debate. arXiv:2509.11035.
24. AgentRM authors (2026). AgentRM: An OS-Inspired Resource Manager for LLM Agent Systems. arXiv:2603.13110.
25. Agentic Memory authors (2026). Agentic Memory: Learning Unified Long-Term and Short-Term Memory Management. arXiv:2601.01885.
