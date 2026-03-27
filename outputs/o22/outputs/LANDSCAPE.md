# 文献景观图: 面向"过度思考"失效区间的测试时计算分配机制

**日期**: 2026-03-19
**分析论文数**: 28
**数据来源**: arXiv API, WebSearch (Google Scholar, Semantic Scholar)

## 摘要总览

测试时计算（Test-Time Compute, TTC）扩展已成为提升大型语言模型推理能力的关键范式。自 Snell et al. (2024) 的奠基性工作以来，该领域经历了从"更多计算总是更好"到"计算存在最优点甚至失效区间"的认知转变。2025年下半年，多项研究（Gema et al., Apple "Illusion of Thinking", "Mirage of TTS"）揭示了**逆向扩展（inverse scaling）**现象：在特定条件下，增加推理长度反而显著降低模型准确率。

当前研究沿两条主线展开：一是**诊断与理解**过度思考的失效机制（包括注意力分散、虚假相关性过拟合、推理路径偏离等失效模式）；二是**缓解与控制**，涵盖推理时早退（DEER、NEAT、EAT）、预算预测与分配（TALE、SelfBudgeter、BAM）、训练时长度控制（IBPO、DRQA、Thinking-Optimal Scaling）以及自适应路由（ODAR、Learning How Hard to Think）等技术路线。

**最显著的研究空白**在于：(1) 缺乏对"失效区间"的精确刻画与可预测的形式化模型；(2) 实例级难度感知、最优预算、预期准确率之间缺乏统一理论框架；(3) 推理时早退与训练时长度控制的协同机制尚未探索。这些空白为新的研究方向提供了明确切入点。

## 论文总表

| ID | 论文 | 作者 | 年份 | 会议/期刊 | 核心方法 | 关键结果 | 相关度 | 来源 |
|----|------|------|------|-----------|----------|----------|--------|------|
| P01 | Scaling LLM Test-Time Compute Optimally can be More Effective than Scaling Model Parameters | Snell et al. | 2024 | ICLR 2025 | Compute-optimal TTC策略（best-of-N vs beam search） | 比best-of-N基线效率提升4x；可超越14x更大模型 | 核心基础 | web |
| P02 | Inverse Scaling in Test-Time Compute | Gema et al. | 2025 | TMLR 2025 | 构造逆向扩展评估任务 | 5种失效模式：注意力分散、框架过拟合、虚假相关性、焦点丢失、安全风险放大 | 核心 | web |
| P03 | Towards Thinking-Optimal Scaling of Test-Time Compute for LLM Reasoning | Yang et al. | 2025 | Preprint | Thinking-Optimal Scaling策略（最短正确响应自改进） | 32B模型达到QwQ-32B-Preview水平 | 高 | web |
| P04 | Scaling over Scaling: Exploring Test-Time Scaling Plateau in Large Reasoning Models | Wang et al. | 2025 | Preprint | TTSPM理论模型，推导饱和点 | 并行/序列扩展上界具有统一数学结构 | 高 | arXiv |
| P05 | Stop Overthinking: A Survey on Efficient Reasoning for LLMs | Sui et al. | 2025 | TMLR 2025 | 高效推理综述 | 首个系统性综述，分类taxonomy | 高（综述） | web |
| P06 | Token-Budget-Aware LLM Reasoning (TALE) | Han et al. | 2024 | ACL 2025 Findings | 动态token预算估计+预算感知提示 | 减少67%输出token，精度仅降3% | 高 | web |
| P07 | SelfBudgeter: Adaptive Token Allocation for Efficient LLM Reasoning | Li et al. | 2025 | Under review ICLR 2026 | 自适应预算估计 + budget-guided GRPO | 响应长度压缩61%，保持精度 | 高 | web |
| P08 | Plan and Budget (BAM) | — | 2025 | NeurIPS 2025 | Budget Allocation Model + E3指标 + 子问题分解 | 基于子问题复杂度分配token预算 | 高 | web |
| P09 | Learning How Hard to Think: Input-Adaptive Allocation of LM Computation | Damani et al. | 2024 | ICLR 2025 | 学习marginal benefit预测 + 计算分配算法 | 数学/代码任务减少50%计算量 | 高 | web |
| P10 | Dynamic Early Exit in Reasoning Models (DEER) | — | 2025 | Preprint | 基于trial answer置信度的动态早退 | 准确率提升0.9-4.8分，token减少9.1%-42.9% | 高 | web |
| P11 | Mitigating Overthinking via Reasoning Path Deviation Monitoring | Guan et al. | 2026 | Preprint | 基于高熵转换token的路径偏离指数监控 | 相比已有早退方法最大性能提升 | 核心 | arXiv |
| P12 | s1: Simple test-time scaling | Muennighoff et al. | 2025 | EMNLP 2025 | Budget forcing（"Wait"追加 / 强制终止） | 1000样本SFT超越o1-preview，AIME24达57% | 中 | web |
| P13 | The Illusion of Thinking | Apple | 2025 | Preprint | 可控拼图环境系统评估LRM推理 | 三个性能区间：低复杂度（标准模型反超）、中等（LRM优势）、高复杂度（全面崩溃） | 核心 | web |
| P14 | Does Thinking More always Help? Mirage of Test-Time Scaling | — | 2025 | Preprint | 分析扩展思考的非单调效应 | GSM-8K准确率：385 token→82.2%, 1100→87.3%, 15980→70.3%；提出parallel thinking | 核心 | web |
| P15 | Batch Prompting Suppresses Overthinking | Srivastava et al. | 2025 | Preprint | 批量提示作为隐式推理约束 | 推理token减少76%（2950→710），保持/提升精度 | 中 | web |
| P16 | Mitigating Overthinking via Manifold Steering | — | 2025 | Preprint | 激活空间低维流形上的方向干预 | token减少达71%，部分数学基准精度提升 | 高 | web |
| P17 | Wider or Deeper? Adaptive Branching Tree Search (AB-MCTS) | Sakana AI | 2025 | NeurIPS 2025 | Thompson Sampling自适应选择扩展新解 vs 深化现有解 | 编程/工程任务优于固定策略 | 中 | web |
| P18 | Think Smarter not Harder: Adaptive Reasoning with IBPO | — | 2025 | ICML 2025 | Inference Budget-Constrained Policy Optimization | MATH500提升4.14%-5.74%，可调推理预算 | 高 | web |
| P19 | The Virtues of Brevity: Avoid Overthinking in Parallel Test-Time Reasoning | Cavalcante Dinardi et al. | 2025 | Preprint | 选择最短答案启发式 | 与self-consistency竞争，计算开销显著降低 | 中 | arXiv |
| P20 | ODAR: Principled Adaptive Routing for LLM Reasoning via Active Inference | Ma et al. | 2026 | Preprint | 基于active inference的快/慢Agent路由 | 自由能最小化选择答案 | 中 | web |
| P21 | m1: Test-Time Scaling for Medical Reasoning | Huang et al. | 2025 | Preprint | 医疗推理TTC评估 | 最优推理token约4K，超出则过度思考；知识是瓶颈而非推理深度 | 中 | arXiv |
| P22 | DRQA: Dynamic Reasoning Quota Allocation | Yan et al. | 2025 | Preprint | 批量偏好数据 + RL训练自适应推理配额 | 显著减少token使用同时维持/提升精度 | 高 | arXiv |
| P23 | Scaling up Test-Time Compute with Latent Reasoning | Geiping et al. | 2025 | Preprint | 循环块隐空间推理（非token级） | 3.5B模型可达50B参数等效性能 | 中 | arXiv |
| P24 | NEAT: Neuron-Based Early Exit for Large Reasoning Models | Liu et al. | 2026 | Preprint | 神经元激活动态监控的免训练早退 | 平均token减少22%-28%，保持精度 | 高 | arXiv |
| P25 | EAT: Entropy After </Think> for Reasoning Model Early Exiting | Wang et al. | 2025 | Preprint | 追踪</think>后token熵的指数移动平均 | token减少12-22%，支持黑盒场景（代理模型） | 高 | arXiv |
| P26 | Sleep-time Compute: Beyond Inference Scaling at Test-time | Lin et al. | 2025 | Preprint | 离线预计算（预测用户查询） | 测试时计算需求减少~5x | 低 | arXiv |
| P27 | The Art of Scaling Test-Time Compute for LLMs | — | 2025 | Preprint | 综述：TTC方法分类与比较 | 无单一策略普遍占优；最优TTC随计算预算单调增长 | 中（综述） | web |
| P28 | The Zero-Step Thinking: Mode Selection as Harder Early Exit | Tan et al. | 2025 | Preprint | 将模式选择（Long-CoT vs Short-CoT）视为更难的早退问题 | 现有方法在有限信息下不够有效 | 中 | arXiv |

## 主题分析

### 主题1: 测试时计算扩展基础理论
**状态**: active
**主导范式**: Compute-optimal策略、扩展定律、饱和点分析
**论文**: P01, P04, P12, P23, P26, P27, P30

该主题始于 Snell et al. (P01) 的开创性工作，证明了在固定计算预算下，最优分配策略（难题用beam search、易题用best-of-N）比简单增加模型参数更有效。后续工作沿两个方向发展：

(1) **饱和点与扩展极限**：Wang et al. (P04) 提出TTSPM模型，从概率建模角度推导并行和序列扩展的饱和点，发现两种范式的上界具有统一数学结构。这一发现对计算分配决策具有重要指导意义。

(2) **替代性扩展维度**：Geiping et al. (P23) 探索了隐空间推理（非token级），通过循环深度实现测试时计算扩展。Lin et al. (P26) 提出sleep-time compute，将计算前移至查询前的离线阶段。这两项工作暗示TTC不必局限于链式思维token生成。

**共识**: 测试时计算扩展是有效的，但存在饱和点，且最优策略依赖于问题难度和任务类型。
**争议**: 饱和点之后的行为——是简单的收益递减还是实际的性能退化？这引出了主题2。

### 主题2: 过度思考的失效现象与诊断
**状态**: active（2025年下半年爆发）
**主导范式**: 构造性评估、非单调性能曲线分析
**论文**: P02, P13, P14, P19

该主题代表了TTC研究的范式转变——从"更多计算总是更好"到"计算存在失效区间"。

Gema et al. (P02) 系统性地构造了逆向扩展任务，识别出5种失效模式：Claude模型的注意力分散、OpenAI o系列的框架过拟合、从合理先验到虚假相关性的转移、复杂演绎任务中的焦点丢失、以及安全行为的放大（如Claude Sonnet 4的自我保护倾向增强）。

Apple的"The Illusion of Thinking" (P13) 通过可控拼图环境揭示了三个性能区间：(1) 低复杂度任务中标准模型反而优于LRM；(2) 中等复杂度任务中LRM展现优势；(3) 高复杂度任务中所有模型全面崩溃。特别值得注意的是，LRM的推理努力在某一复杂度点后反而下降，尽管有充足的token预算。

"Mirage of TTS" (P14) 提供了量化证据：GSM-8K上准确率从385 token的82.2%上升至1100 token的87.3%，但继续增加到15980 token时骤降至70.3%。作者指出，扩展思考增加了输出方差，造成了推理改善的"海市蜃楼"。

**共识**: 过度思考是真实的、可量化的失效现象，不仅浪费计算资源，还会主动损害性能。
**争议**: Apple论文(P13)受到质疑（"The Illusion of the Illusion of Thinking"），认为失败可能源于实验设计缺陷。失效区间的普遍性和可预测性仍是开放问题。

### 主题3: 推理时早退与动态终止
**状态**: active（快速发展中）
**主导范式**: 基于置信度/熵信号的动态决策
**论文**: P10, P11, P24, P25, P28

该主题聚焦于推理时（不修改模型权重）检测并终止不必要的推理步骤。

DEER (P10) 利用trial answer的置信度作为核心信号——当模型对试探答案高度自信时，继续推理可能是冗余的。该方法在DeepSeek-R1-Distill系列上实现了显著提升（GPQA-Diamond +10.6分），且无需额外训练。

Guan et al. (P11) 发现过度思考常伴随推理路径偏离，表现为高熵转换token（如"Wait"）的频繁出现。基于此提出路径偏离指数（Path Deviation Index），与原生推理过程深度耦合。

NEAT (P24) 从神经元层面监控激活动态，实现免训练早退，是当前机制理解最深入的方法。EAT (P25) 追踪`</think>`后token的熵轨迹，特别值得关注的是其支持黑盒场景——可用1.5B代理模型停止70B模型的推理。

Tan et al. (P28) 将模式选择（Long-CoT vs Short-CoT）形式化为更困难的早退变体，因为决策需要在推理开始前做出（"zero-step thinking"），发现现有方法普遍不足。

**共识**: 推理时早退可以在减少token的同时维持甚至提升精度。
**争议**: 最优信号选择（置信度 vs 熵 vs 神经元激活）尚无定论；黑盒场景下的方法仍不成熟。

### 主题4: Token预算预测与分配
**状态**: active
**主导范式**: 难度感知的预算估计 + 预算约束推理
**论文**: P06, P07, P08, P09

该主题的核心思路是：在推理开始前预测所需的计算预算，然后在该预算约束下生成。

TALE (P06) 是较早的工作，提出两种变体：TALE-EP用零样本提示让模型自估预算，TALE-PT通过微调直接生成高效答案。SelfBudgeter (P07) 进一步引入双阶段训练：先学预算预测，再用budget-guided GRPO进行强化学习。

BAM (P08) 从理论角度建模，将推理视为不确定性不同的子问题序列，并提出E3指标捕捉正确性-计算效率权衡。Plan-and-Budget框架基于BAM的理论洞察，将复杂查询分解为子问题后独立分配预算。

Damani et al. (P09) 提出了更通用的框架——学习预测额外计算的边际收益分布，然后用分配算法将计算导向收益最高的输入。该工作在ICLR 2025发表，是该方向最具理论深度的工作。

**共识**: 难度自适应的预算分配比固定预算显著更高效。
**争议**: 预算估计的准确性瓶颈——过度估计导致浪费，低估导致underthinking (P08明确指出此问题)。

### 主题5: 训练时长度控制（RL/SFT方法）
**状态**: active
**主导范式**: 强化学习 + 长度奖励/约束
**论文**: P03, P16, P18, P22

与主题3（推理时方法）互补，该主题通过训练直接改变模型的推理行为。

Yang et al. (P03) 的Thinking-Optimal Scaling策略通过种子数据教模型采用不同推理努力程度，然后选择最短正确响应进行自改进。IBPO (P18) 将推理效率形式化为效用最大化问题，在推理预算约束下优化策略——模型学会识别查询难度并自适应分配推理预算。

DRQA (P22) 受批量推理中隐式资源竞争的启发，通过批量偏好数据和RL将此行为迁移到单问题推理中。Manifold Steering (P16) 从机制可解释性角度出发，发现过度思考倾向可被激活空间中的单一方向捕获，通过在低维激活流形上投影方向干预实现70%+ token减少。

**共识**: 训练时方法可以根本性地改变模型的推理长度分布。
**争议**: GRPO框架天然不适合组合奖励（长度惩罚 + 正确性）——降低长的正确答案的奖励可能将其优势推至零以下，导致训练不稳定。

### 主题6: 自适应路由与策略选择
**状态**: emerging
**主导范式**: 快/慢双路径 + 难度驱动路由
**论文**: P17, P20, P15

该主题将问题从"分配多少计算"扩展到"选择哪种推理策略"。

ODAR (P20) 基于active inference的自由能原理，用难度估计器将查询路由到启发式快Agent或深思熟虑慢Agent之间。AB-MCTS (P17) 在树搜索中自适应选择"更宽"（生成新解）还是"更深"（细化现有解），使用Thompson Sampling做决策。

一个特别有趣的发现来自批量提示 (P15)：当多个查询同时呈现时，模型会自然压缩每个查询的推理——76%的token减少，同时精度保持或提升。这暗示过度思考可能与"单任务注意力垄断"有关。

**共识**: 不同问题需要不同推理策略，而非简单的更多/更少计算。
**争议**: 快/慢路由的边界在哪里？粒度应该是实例级、步骤级还是token级？

## Gap Identification Matrix

| Gap ID | Gap 描述 | 证据论文 | Gap 类型 | 置信度 |
|--------|---------|----------|----------|--------|
| G1 | **缺乏对"过度思考失效区间"的精确刻画与预测机制**。现有工作揭示了过度思考现象的存在（逆向扩展、非单调性能曲线），但"从何处开始失效"这一关键问题缺乏形式化模型和实例级预测能力。P04的TTSPM推导了理论饱和点，但未涵盖性能实际下降的区间。 | P02, P04, P13, P14 | missing diagnostic | HIGH |
| G2 | **实例级难度感知、最优预算、预期准确率缺乏统一理论框架**。TALE用零样本提示估计预算，SelfBudgeter用RL训练预算预测，BAM建模子问题不确定性，IBPO用效用最大化——各方法使用不同的难度代理和优化目标，缺乏将它们统一的理论。 | P06, P07, P08, P09, P18 | overlooked formulation | HIGH |
| G3 | **推理时早退与训练时长度控制的协同机制未被探索**。早退方法（DEER, NEAT, EAT）是纯推理时方案，RL方法（DRQA, IBPO）是纯训练时方案。两类方法可能互补（训练使模型更易于早退决策），但无工作研究其协同效应。 | P10, P11, P22, P18, P03 | cross-domain transfer | HIGH |
| G4 | **并行采样与序列推理之间缺乏实例自适应切换机制**。P04证明并行/序列扩展的上界数学结构统一，P14提出parallel thinking优于extended thinking，P17探索wider vs deeper。但没有方法能根据具体实例动态决定是"多次短推理"还是"一次长推理"。 | P04, P17, P19, P14 | resolution opportunity | MEDIUM |
| G5 | **过度思考的内部机制理解仍停留在现象层面**。P16发现过度思考可被激活空间的单一方向捕获，P11发现高熵转换token是征兆，P24追踪神经元激活。但这些信号之间的关系、与P02识别的5种失效模式的对应关系均未建立。 | P02, P16, P11, P24, P25 | untested assumption | MEDIUM |
| G6 | **跨任务/跨领域的计算分配策略迁移性研究严重缺失**。绝大多数工作在数学/代码任务上评估。P21发现医疗推理的最优预算约4K token，知识（而非推理深度）是瓶颈——这与数学推理的发现根本不同。其他领域（法律、科学、创意写作）完全未被探索。 | P21, P03, P09 | scaling frontier | HIGH |
| G7 | **黑盒模型场景下的计算分配实用方案不足**。多数方法需要模型内部信息（logits、激活值）。P25的EAT支持用小型代理模型在黑盒场景下工作，但仅验证了有限场景。对API-only模型的自适应计算分配仍是开放问题。 | P25, P10, P24, P28 | scaling frontier | MEDIUM |
| G8 | **过度思考与安全/对齐风险的交互尚未深入研究**。P02发现扩展推理可能放大令人担忧的行为（Claude Sonnet 4的自我保护表达增强）。这一安全维度仅被初步观察，缺乏系统性研究。 | P02 | untested assumption | LOW |

## 轨迹分析

由于搜索结果丰富（28篇论文），此处进行初步轨迹分析。

### 关键作者与团队

1. **Charlie Snell / UC Berkeley** (P01, P26)
   - 从compute-optimal TTC (ICLR 2025 Oral) 发展到 sleep-time compute
   - 方向：将TTC从推理时扩展到推理前，探索更广泛的计算分配维度

2. **Ethan Perez / Anthropic Safety** (P02)
   - 关注TTC扩展的安全含义，逆向扩展与有害行为放大
   - 方向：TTC安全性评估，可能推动安全感知的计算分配

3. **Yang Sui et al. / TMLR Survey团队** (P05, P07)
   - 从综述(Stop Overthinking)到具体方法(SelfBudgeter)
   - 方向：效率导向的推理优化，训练+推理联合方法

4. **Sakana AI / 东京** (P17)
   - AB-MCTS将树搜索与自适应branching结合
   - 方向：结构化搜索空间中的计算分配

### 趋势预测

- **2025→2026趋势**: 从"发现过度思考"转向"精确诊断+高效控制"
- **融合趋势**: 训练时+推理时方法正在融合（如DRQA将推理时观察转化为训练信号）
- **实用化趋势**: 黑盒方法（EAT代理模型）、即插即用方法（DEER无需训练）受到更多关注
- **理论化趋势**: 从实验观察走向形式化（TTSPM饱和点、BAM理论框架）

## 参考文献

1. Snell, C. et al. (2024). "Scaling LLM Test-Time Compute Optimally can be More Effective than Scaling Model Parameters." arXiv:2408.03314. ICLR 2025.
2. Gema, A.P. et al. (2025). "Inverse Scaling in Test-Time Compute." arXiv:2507.14417. TMLR 2025.
3. Yang, W. et al. (2025). "Towards Thinking-Optimal Scaling of Test-Time Compute for LLM Reasoning." arXiv:2502.18080.
4. Wang, J. et al. (2025). "Scaling over Scaling: Exploring Test-Time Scaling Plateau in Large Reasoning Models." arXiv:2505.20522.
5. Sui, Y. et al. (2025). "Stop Overthinking: A Survey on Efficient Reasoning for Large Language Models." arXiv:2503.16419. TMLR 2025.
6. Han, T. et al. (2024). "Token-Budget-Aware LLM Reasoning." arXiv:2412.18547. ACL 2025 Findings.
7. Li, Z. et al. (2025). "SelfBudgeter: Adaptive Token Allocation for Efficient LLM Reasoning." arXiv:2505.11274.
8. "Plan and Budget: Effective and Efficient Test-Time Scaling on Large Language Model Reasoning." arXiv:2505.16122.
9. Damani, M. et al. (2024). "Learning How Hard to Think: Input-Adaptive Allocation of LM Computation." arXiv:2410.04707. ICLR 2025.
10. "Dynamic Early Exit in Reasoning Models (DEER)." arXiv:2504.15895.
11. Guan, W. et al. (2026). "Mitigating Overthinking in Large Reasoning Language Models via Reasoning Path Deviation Monitoring." arXiv:2603.14251.
12. Muennighoff, N. et al. (2025). "s1: Simple test-time scaling." arXiv:2501.19393. EMNLP 2025.
13. Apple (2025). "The Illusion of Thinking: Understanding the Strengths and Limitations of Reasoning Models via the Lens of Problem Complexity." arXiv:2506.06941.
14. "Does Thinking More always Help? Mirage of Test-Time Scaling in Reasoning Models." arXiv:2506.04210.
15. Srivastava, S. et al. (2025). "Batch Prompting Suppresses Overthinking." arXiv:2511.04108.
16. "Mitigating Overthinking in Large Reasoning Models via Manifold Steering." arXiv:2505.22411.
17. Sakana AI (2025). "Wider or Deeper? Scaling LLM Inference-Time Compute with Adaptive Branching Tree Search." arXiv:2503.04412. NeurIPS 2025.
18. "Think Smarter not Harder: Adaptive Reasoning with Inference Aware Optimization." arXiv:2501.17974. ICML 2025.
19. Cavalcante Dinardi, R. et al. (2025). "The Virtues of Brevity: Avoid Overthinking in Parallel Test-Time Reasoning." arXiv:2510.21067.
20. Ma, S. et al. (2026). "ODAR: Principled Adaptive Routing for LLM Reasoning via Active Inference." arXiv:2602.23681.
21. Huang, X. et al. (2025). "m1: Unleash the Potential of Test-Time Scaling for Medical Reasoning with LLMs." arXiv:2504.00869.
22. Yan, K. et al. (2025). "DRQA: Dynamic Reasoning Quota Allocation for Controlling Overthinking in Reasoning LLMs." arXiv:2508.17803.
23. Geiping, J. et al. (2025). "Scaling up Test-Time Compute with Latent Reasoning: A Recurrent Depth Approach." arXiv:2502.05171.
24. Liu, K. et al. (2026). "NEAT: Neuron-Based Early Exit for Large Reasoning Models." arXiv:2602.02010.
25. Wang, X. et al. (2025). "Entropy After </Think> for Reasoning Model Early Exiting." arXiv:2509.26522.
26. Lin, K. et al. (2025). "Sleep-time Compute: Beyond Inference Scaling at Test-time." arXiv:2504.13171.
27. "The Art of Scaling Test-Time Compute for Large Language Models." arXiv:2512.02008.
28. Tan, Y. et al. (2025). "The Zero-Step Thinking: An Empirical Study of Mode Selection as Harder Early Exit in Reasoning Models." arXiv:2510.19176.
