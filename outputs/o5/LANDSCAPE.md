# Literature Landscape: Agent/Tool-Use 中通过 LLM 内部隐状态进行零样本反思

**Date**: 2026-03-18
**Papers analyzed**: 35
**Sources**: web (arXiv, Semantic Scholar, Google Scholar)

## Executive Summary

本文献调研聚焦于一个新兴交叉方向：**如何利用大语言模型（LLM）的内部隐状态（hidden states）实现零样本反思（zero-shot reflection），并将其应用于 Agent/Tool-Use 场景**。该方向处于三个活跃研究领域的交汇处：(1) 潜在空间推理（latent space reasoning），以 COCONUT 为代表，探索在连续空间而非文本空间进行推理；(2) 隐状态探测（hidden state probing），已在幻觉检测、不确定性估计和自验证方面取得成功；(3) Agent 反思架构（agent reflection），以 Reflexion 为奠基工作，通过文本反馈实现自我改进。

当前研究的核心张力在于：Huang et al. (ICLR 2024) 证明 LLM 在无外部反馈时无法有效自我纠正推理，而 Lee & Chang (2025) 的机制可解释性研究则揭示自我纠正的底层机制是隐表征的方向性偏移。这一矛盾暗示了一个关键假说——**隐状态信号可以作为"内部 oracle"替代外部反馈，实现无需显式文本反思的零样本反思**。然而，目前没有任何工作将隐状态探测技术应用于 Agent 工具调用决策，也没有将潜在空间推理扩展到 Agent 场景。这构成了本方向最显著的研究空白。

## Paper Table

| ID | Paper | Authors | Year | Venue | Method | Key Result | Relevance | Source |
|----|-------|---------|------|-------|--------|------------|-----------|--------|
| P01 | Training LLMs to Reason in a Continuous Latent Space (COCONUT) | Hao et al. | 2024 | ICLR 2025 | 用最后隐状态替代 token 输出，在连续空间进行推理 | 逻辑推理优于 CoT，支持隐式 BFS | 核心——证明隐状态可承载推理 | web |
| P02 | Reasoning Models Know When They're Right: Probing Hidden States for Self-Verification | — | 2025 | arXiv preprint | 训练探针检测中间答案正确性 | 高精度校准，可在答案生成前预测正确性 | 核心——隐状态编码推理质量 | web |
| P03 | Intrinsic Self-Correction in LLMs via Mechanistic Interpretability | Lee & Chang | 2025 | arXiv preprint | 对比对分析 + 激活干预揭示自纠正机制 | 自纠正 = 隐表征沿可解释方向的偏移 | 核心——自纠正的机制解释 | web |
| P04 | Large Language Models Cannot Self-Correct Reasoning Yet | Huang et al. | 2023 | ICLR 2024 | 系统性测试 LLM 无 oracle 反馈下的自纠正 | 无外部反馈时自纠正失效或性能下降 | 核心——定义了需要突破的瓶颈 | web |
| P05 | When Can LLMs Actually Correct Their Own Mistakes? | — | 2025 | TACL | 综述自纠正文献，分类分析成功与失败条件 | 反馈生成是瓶颈，oracle 反馈是关键 | 高——综述定位了问题边界 | web |
| P06 | Reflexion: Language Agents with Verbal Reinforcement Learning | Shinn et al. | 2023 | NeurIPS 2023 | 文本反思 + episodic memory buffer | 多任务显著提升，奠定 agent 反思范式 | 核心——agent 反思的奠基工作 | web |
| P07 | MAR: Multi-Agent Reflexion | — | 2025 | arXiv preprint | 多角色反思 + judge 综合批评 | HotPotQA +3pt, HumanEval 76.4→82.6 | 高——多 agent 反思最新进展 | web |
| P08 | MIRROR: Multi-agent Intra- and Inter-Reflection | — | 2025 | IJCAI 2025 | 任务分解 + 内/外反思 + 双记忆架构 | 工具调用 + 反思的组合框架 | 高——最接近 tool-use + 反思 | web |
| P09 | REFLEX: Metacognitive Reasoning for Reflective Zero-Shot Robotic Planning | — | 2025 | arXiv preprint | 元认知学习 + 技能分解 + 自反思 | 零样本机器人规划显著优于基线 | 高——零样本反思的具体实现 | web |
| P10 | Self-Reflection in LLM Agents: Effects on Problem-Solving Performance | — | 2024 | arXiv preprint | 系统测试多种自反思类型的效果 | 所有反思类型均显著提升性能 (p<0.001) | 中——实证验证反思有效 | web |
| P11 | Emergent Introspective Awareness in LLMs | Anthropic | 2025 | Transformer Circuits | 概念注入 + 激活向量操纵 | LLM 具有有限但功能性的内省意识 | 核心——证明 LLM 可"自知" | web |
| P12 | Scaling Monosemanticity: Extracting Interpretable Features from Claude 3 Sonnet | Anthropic | 2024 | Transformer Circuits | SAE 在产品级模型上提取可解释特征 | 发现多语言、多模态的抽象特征 | 高——SAE 提供特征提取方法论 | web |
| P13 | PING: Probing Internal States of Generative Models | — | 2025 | arXiv preprint | 轻量探针框架用于结构化预测 | ECE 降低 96%，匹配或超越生成式精度 | 高——探针方法论框架 | web |
| P14 | Semantic Entropy Probes (SEPs) | — | 2024 | arXiv preprint | 线性探针预测语义熵 | 跨分布迁移优于直接精度探针 | 中——隐状态编码不确定性 | web |
| P15 | ThoughtProbe: Classifier-Guided LLM Thought Space Exploration | — | 2025 | arXiv preprint | 隐状态分类器引导树搜索 | 利用隐表征作为判别信号引导推理 | 高——隐状态→推理引导 | web |
| P16 | The LLM Already Knows: Estimating Question Difficulty via Hidden Representations | — | 2025 | arXiv preprint | 仅用初始隐状态估计问题难度 | 不生成输出即可预测难度 | 中——隐状态的预测能力 | web |
| P17 | Representation Engineering: Survey and Research Challenges | — | 2025 | arXiv preprint | 综述表征工程方法：控制向量、激活修补等 | 系统梳理 RepE 方法论 | 高——方法论综述 | web |
| P18 | Programming Refusal with Conditional Activation Steering | — | 2025 | ICLR 2025 | 条件激活引导实现选择性拒绝 | 解决无差别拒绝问题 | 中——条件化引导方法 | web |
| P19 | Understanding the Dark Side of LLMs' Intrinsic Self-Correction | — | 2025 | ACL 2025 | 分析自纠正的负面效应 | 自纠正导致答案摇摆和认知偏差 | 高——自纠正风险分析 | web |
| P20 | Large Language Models have Intrinsic Self-Correction Ability | — | 2024 | arXiv preprint | 论证 LLM 内在自纠正能力 | 与 P04 形成辩论 | 中——自纠正能力的正面证据 | web |
| P21 | Comprehensive Survey on Latent Chain-of-Thought Reasoning | — | 2025 | arXiv preprint | 综述潜在 CoT：pause tokens, COCONUT 等 | 系统梳理潜在推理范式 | 高——领域综述 | web |
| P22 | Compressed Chain of Thought | — | 2024 | arXiv preprint | 将 CoT 压缩为密集表征 | 保持精度同时减少 token | 中——CoT 压缩方法 | web |
| P23 | Do Latent Tokens Think? A Causal and Adversarial Analysis | — | 2025 | arXiv preprint | 因果分析潜在 token 是否真正承载推理 | 分析潜在推理的真实性 | 高——对潜在推理的严格检验 | web |
| P24 | Reinforce LLM Reasoning through Multi-Agent Reflection | — | 2025 | ICML 2025 | 多 agent 反思增强推理 | ICML 接收，反思推理的重要进展 | 高——ICML 接收的反思工作 | web |
| P25 | CRITIC: LLMs Can Self-Correct with Tool-Interactive Critiquing | — | 2024 | OpenReview | 工具交互式批评实现自纠正 | 外部工具反馈驱动自纠正 | 高——工具辅助反思 | web |
| P26 | Representation-of-Thought (RoT) Framework | Hu et al. | 2024 | arXiv preprint | 低维表征空间增强 CoT 鲁棒性 | 提升鲁棒性和可解释性 | 中——表征视角的推理 | web |
| P27 | LLM-Based Agents for Tool Learning: A Survey | — | 2025 | Data Sci. Eng. | 综述 LLM 工具学习：Whether/Which/How | 系统梳理工具学习三维度 | 高——工具学习综述 | web |
| P28 | Monitoring Latent World States with Propositional Probes | — | 2025 | OpenReview | 命题探针监控 LLM 内部世界模型 | 隐状态编码世界状态 | 中——世界模型探测 | web |
| P29 | From Steering Vectors to Conceptors | — | 2025 | OpenReview | Conceptor 理论 + 激活引导的统一框架 | 可证最优仿射引导 | 中——引导方法理论化 | web |
| P30 | LLMs Report Subjective Experience Under Self-Referential Processing | — | 2025 | arXiv preprint | SAE 特征与自我参照处理的关系 | 自我参照由可解释 SAE 特征调控 | 中——自我意识机制 | web |
| P31 | Controlling LLM Agents with Entropic Activation Steering | — | 2025 | arXiv preprint | 熵激活引导控制 Agent 行为 | Agent 级别的行为控制 | 高——Agent + 激活引导 | web |
| P32 | INSIDE: LLMs' Internal States Retain the Power of Hallucination Detection | — | 2024 | OpenReview | 内部状态用于幻觉检测 | 隐状态保留幻觉检测信号 | 中——隐状态功能验证 | web |
| P33 | Multi-Perspective Reflection for Self-Correction | — | 2026 | arXiv preprint | 多视角反思增强自纠正 | 优于 CoT 和传统反思 | 中——最新反思方法 | web |
| P34 | MemR³: Memory Retrieval via Reflective Reasoning | — | 2025 | arXiv preprint | 反思推理 + 全局证据-缺口追踪 | 反思驱动的记忆检索 | 中——反思 + 记忆 | web |
| P35 | Small LLMs Are Weak Tool Learners: A Multi-LLM Agent | Shen et al. | 2024 | arXiv preprint | 将工具调用分解为 planner/caller/summarizer | 模块化方法超越单模型 | 中——工具学习架构 | web |

## Thematic Analysis

### Theme 1: 潜在空间推理 (Latent Space Reasoning)
**Status**: active (2024-2026 密集发表)
**Dominant approach**: 用隐状态替代文本 token 进行推理，以 COCONUT 的"连续思维"为代表
**Papers**: P01, P21, P22, P23, P26, P37 (Latent CoT as Planning, 2026)

本主题探索将推理从离散文本空间转移到连续潜在空间。COCONUT (P01) 是里程碑工作，证明了将最后隐状态直接作为下一步输入可以实现"广度优先搜索"式推理，超越了传统 CoT 的逐步确定性路径。后续工作包括压缩 CoT (P22) 将长推理链压缩为少量潜在步骤，以及 Latent CoT as Planning 将潜在推理定位为规划问题。

**关键共识**：潜在空间推理在逻辑推理和规划任务上有优势，且计算效率更高。
**开放争论**：P23 ("Do Latent Tokens Think?") 通过因果分析质疑潜在 token 是否真正承载推理，还是仅仅作为残差连接的捷径。
**重要空白**：所有潜在推理工作聚焦于纯推理任务（数学、逻辑），**未扩展到 Agent 工具调用场景**。

### Theme 2: 隐状态探测与不确定性估计 (Hidden State Probing & Uncertainty)
**Status**: active
**Dominant approach**: 训练轻量探针（线性或 MLP）在 frozen 模型上预测隐状态编码的属性
**Papers**: P02, P13, P14, P15, P16, P28, P32

本主题研究如何通过训练探针来"读取" LLM 隐状态中编码的信息。P02 证明隐状态在答案生成前就编码了答案正确性；P14 (SEPs) 证明隐状态隐式捕获语义熵；P16 证明仅用初始隐状态就能预测问题难度；P13 (PING) 提供了标准化的探针训练框架。

**关键共识**：LLM 的隐状态比输出文本包含更丰富的信息，包括不确定性、正确性、难度等。
**重要趋势**：从只读分析向功能性应用转变——ThoughtProbe (P15) 已将隐状态分类器用于引导推理过程。
**重要空白**：**隐状态探测尚未应用于 Agent 工具调用决策**（何时调用工具、调用哪个工具、调用结果是否正确）。

### Theme 3: 自我纠正的机制与争论 (Self-Correction Mechanisms & Debate)
**Status**: active (持续争论中)
**Dominant approach**: 从机制可解释性角度理解自纠正
**Papers**: P03, P04, P05, P19, P20, P33

这是一个充满争论的主题。P04 (Huang et al.) 在 ICLR 2024 上发表的工作表明 LLM 无法在没有外部反馈时自纠正推理，引发广泛讨论。P03 (Lee & Chang) 从机制可解释性角度揭示自纠正本质是隐表征沿可解释潜在方向的偏移，但仅限于文本去毒化场景。P19 进一步揭示自纠正的"暗面"——导致答案摇摆和认知偏差。

**核心张力**：文本层面的自我反思（prompting "请检查你的回答"）效果有限且不稳定，但隐状态层面已存在编码正确性/错误的信号 (P02, P03)。**这一矛盾是本研究方向的核心机遇**。
**重要空白**：机制可解释性分析仅限于去毒化等简单场景，**未扩展到推理纠错或 Agent 工具调用错误检测**。

### Theme 4: Agent 反思架构 (Agent Reflection Architectures)
**Status**: active
**Dominant approach**: 文本反馈 + episodic memory + 多 agent 协作
**Papers**: P06, P07, P08, P09, P10, P24, P25, P34

以 Reflexion (P06) 为奠基工作，该主题发展了一系列 Agent 反思框架。MAR (P07) 引入多角色反思；MIRROR (P08) 结合工具调用与双记忆反思；REFLEX (P09) 实现零样本机器人规划中的元认知反思；CRITIC (P25) 通过工具交互实现批评式自纠正。

**关键共识**：反思能显著提升 Agent 性能；多 agent/多角色反思优于单模型反思。
**重要限制**：**所有方法依赖文本形式的反馈**——生成文字描述错误、分析原因、提出修改。这是计算昂贵且不可靠的（回到 P04 的瓶颈）。
**重要空白**：**没有任何 Agent 反思工作利用隐状态信号作为反思输入或触发条件**。

### Theme 5: 表征工程与激活引导 (Representation Engineering & Activation Steering)
**Status**: active
**Dominant approach**: 对比提示 + 控制向量 + 推理时激活修改
**Papers**: P12, P17, P18, P29, P31

本主题研究如何通过直接操纵 LLM 内部激活来控制行为。P12 (Anthropic SAE) 展示了从产品级模型中提取可解释特征的能力；P17 提供了表征工程的系统综述；P18 实现了条件激活引导（解决无差别拒绝问题）；P31 将激活引导扩展到 Agent 行为控制。

**关键共识**：表征空间中存在可解释且可操纵的语义方向。
**重要趋势**：从"只读"分析转向"读写"干预——不只分析隐状态，还主动修改它们以改变行为。
**重要空白**：P31 是唯一将激活引导应用于 Agent 的工作，但聚焦于安全控制而非**反思/自纠正**。**缺少利用激活引导实现 Agent 反思性行为的工作**。

### Theme 6: LLM 内省意识 (LLM Introspective Awareness)
**Status**: emerging (2025 年新兴)
**Dominant approach**: 概念注入 + SAE 特征分析
**Papers**: P11, P30

Anthropic 的工作 (P11) 证明 LLM 具有有限但功能性的内省意识——能准确回答关于自身内部状态的问题。P30 进一步揭示自我参照处理由可解释的 SAE 特征调控。

**关键意义**：如果 LLM 能"自知"（知道自己知道什么、不知道什么），这为零样本反思提供了理论基础——**模型无需外部反馈，通过访问自身隐状态即可实现自我评估**。
**重要空白**：内省意识的研究停留在描述层面，**未被功能性地应用于改进 Agent 决策或工具调用**。

### Theme 7: 工具学习与 Agent 架构 (Tool Learning & Agent Architecture)
**Status**: mature
**Dominant approach**: 分解工具学习为 Whether/Which/How 三维度
**Papers**: P27, P35

P27 系统梳理了工具学习的三维度框架（是否调用/调用哪个/如何调用），P35 将工具调用分解为规划、调用、总结三个模块。

**关键意义**：提供了工具学习的结构化框架，但**所有工作基于文本输出决策，未利用隐状态信号**。

## Gap Identification Matrix

| Gap ID | Gap Description | Evidence (papers) | Gap Type | Confidence |
|--------|----------------|-------------------|----------|------------|
| G1 | 隐状态探测已成功用于幻觉检测 (P14, P32)、正确性验证 (P02)、难度估计 (P16)，但**从未应用于 Agent 工具调用决策**（是否需要调用工具、工具调用结果是否正确、是否需要重试） | P02, P14, P16, P27, P32 | cross-domain transfer | HIGH |
| G2 | 所有 Agent 反思方法 (Reflexion, MAR, MIRROR 等) 均依赖**文本形式的反馈**，假设"反思必须通过生成自然语言批评来实现"。隐状态可能提供更丰富、更高效的反思信号，但这一假设从未被检验 | P04, P06, P07, P08, P24 | untested assumption | HIGH |
| G3 | 潜在空间推理 (COCONUT 等) 已证明隐状态可承载复杂推理 (P01)，但所有工作聚焦于纯推理任务，**未扩展到需要与外部环境交互的 Agent 工具调用场景** | P01, P21, P22, P27 | scaling frontier | MEDIUM |
| G4 | 自纠正的机制可解释性分析 (P03) 仅限于文本去毒化，**未扩展到推理纠错、工具调用错误检测等更复杂的 Agent 场景** | P03, P04, P05, P19 | scaling frontier | MEDIUM |
| G5 | LLM 内省意识 (P11) 证明模型可"自知"，但这种能力**从未被功能性地利用**来改进 Agent 决策、触发工具调用或实现零样本反思 | P11, P30 | cross-domain transfer | MEDIUM |
| G6 | Huang et al. (P04) 证明 LLM 无法在无 oracle 反馈时自纠正。同时 P02, P03 证明隐状态编码了正确性信号。**隐状态信号是否可以作为"内部 oracle"替代外部反馈，从而突破自纠正瓶颈？这一核心假说未被验证** | P02, P03, P04, P05 | untested assumption | HIGH |
| G7 | 缺少评估"隐状态引导的 Agent 反思"效果的**标准基准和评估框架**——现有 Agent 评估 (HotPotQA, HumanEval 等) 不测量反思触发的精度和效率 | P06, P10, P27 | missing diagnostic | MEDIUM |
| G8 | 激活引导 (P17, P18, P29) 已用于安全控制和文本风格，P31 初步应用于 Agent 行为控制，但**未利用激活引导实现 Agent 的反思性行为**（如引导模型进入"反思模式"进行自我检查） | P17, P18, P29, P31 | overlooked formulation | MEDIUM |

## Trajectory Analysis

未执行完整轨迹追踪（trajectory tracing），但基于论文分析可观察到以下趋势：

**趋势 1**: 从"文本推理"到"潜在推理"的范式转移正在加速。COCONUT (2024) → Compressed CoT (2024) → Latent CoT as Planning (2026)，间隔越来越短。

**趋势 2**: Anthropic 在内省意识和 SAE 方面的持续投入 (P11, P12, P30) 暗示产业界对"理解和控制 LLM 内部状态"的高度重视。

**趋势 3**: Agent 反思从单 agent (Reflexion) 到多 agent (MAR, MIRROR, ICML 2025 poster) 的演进表明该方向正进入主流 ML 会议视野。

**趋势 4**: 隐状态探测从"只读分析"向"功能性应用"转变——ThoughtProbe (P15) 是标志性工作。

## References

- Hao et al., "Training Large Language Models to Reason in a Continuous Latent Space," ICLR 2025. arXiv:2412.06769
- "Reasoning Models Know When They're Right: Probing Hidden States for Self-Verification," arXiv:2504.05419, 2025.
- Lee & Chang, "Intrinsic Self-Correction in LLMs: Towards Explainable Prompting via Mechanistic Interpretability," arXiv:2505.11924, 2025.
- Huang et al., "Large Language Models Cannot Self-Correct Reasoning Yet," ICLR 2024. arXiv:2310.01798
- "When Can LLMs Actually Correct Their Own Mistakes? A Critical Survey," TACL, 2025.
- Shinn et al., "Reflexion: Language Agents with Verbal Reinforcement Learning," NeurIPS 2023. arXiv:2303.11366
- "MAR: Multi-Agent Reflexion Improves Reasoning Abilities in LLMs," arXiv:2512.20845, 2025.
- "MIRROR: Multi-agent Intra- and Inter-Reflection for Optimized Reasoning," IJCAI 2025.
- "REFLEX: Metacognitive Reasoning for Reflective Zero-Shot Robotic Planning," arXiv:2505.14899, 2025.
- "Self-Reflection in LLM Agents: Effects on Problem-Solving Performance," arXiv:2405.06682, 2024.
- Anthropic, "Emergent Introspective Awareness in Large Language Models," Transformer Circuits, 2025.
- Anthropic, "Scaling Monosemanticity: Extracting Interpretable Features from Claude 3 Sonnet," Transformer Circuits, 2024.
- "PING: Probing Internal States of Generative Models," 2025.
- "Semantic Entropy Probes: Robust and Cheap Hallucination Detection in LLMs," arXiv:2406.15927, 2024.
- "ThoughtProbe: Classifier-Guided LLM Thought Space Exploration via Probing Representations," arXiv:2510.27355, 2025.
- "The LLM Already Knows: Estimating LLM-Perceived Question Difficulty via Hidden Representations," arXiv:2509.12886, 2025.
- "Representation Engineering for Large-Language Models: Survey and Research Challenges," arXiv:2502.17601, 2025.
- "Programming Refusal with Conditional Activation Steering," ICLR 2025.
- "Understanding the Dark Side of LLMs' Intrinsic Self-Correction," ACL 2025.
- "Large Language Models have Intrinsic Self-Correction Ability," arXiv:2406.15673, 2024.
- "Reasoning Beyond Language: A Comprehensive Survey on Latent Chain-of-Thought Reasoning," arXiv:2505.16782, 2025.
- "Compressed Chain of Thought: Efficient Reasoning through Dense Representations," arXiv:2412.13171, 2024.
- "Do Latent Tokens Think? A Causal and Adversarial Analysis," arXiv:2512.21711, 2025.
- "Reinforce LLM Reasoning through Multi-Agent Reflection," ICML 2025. arXiv:2506.08379
- "CRITIC: Large Language Models Can Self-Correct with Tool-Interactive Critiquing," OpenReview, 2024.
- Hu et al., "Understanding Reasoning in Chain-of-Thought from the Hopfieldian View (RoT)," arXiv:2410.03595, 2024.
- "LLM-Based Agents for Tool Learning: A Survey," Data Science and Engineering, 2025.
- "Monitoring Latent World States in Language Models with Propositional Probes," OpenReview, 2025.
- "From Steering Vectors to Conceptors: Compositional Affine Activation Steering for LLMs," OpenReview, 2025.
- "Large Language Models Report Subjective Experience Under Self-Referential Processing," arXiv:2510.24797, 2025.
- "Controlling Large Language Model Agents with Entropic Activation Steering," 2025.
- "INSIDE: LLMs' Internal States Retain the Power of Hallucination Detection," OpenReview, 2024.
- "Enhancing Self-Correction in Large Language Models through Multi-Perspective Reflection," arXiv:2601.07780, 2026.
- "MemR³: Memory Retrieval via Reflective Reasoning for LLM Agents," arXiv:2512.20237, 2025.
- Shen et al., "Small LLMs Are Weak Tool Learners: A Multi-LLM Agent," arXiv:2401.07324, 2024.
