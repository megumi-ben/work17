# Literature Landscape: 推理深度与事实准确度的拮抗关系——多步推理中的幻觉级联放大效应

**Date**: 2026-03-19
**Papers analyzed**: 25
**Sources**: web (arXiv, Semantic Scholar, Google Scholar, ACL Anthology)

## Executive Summary

大语言模型（LLM）在推理能力上的突飞猛进带来了一个隐蔽而深刻的问题：**推理越深入，事实错误越容易积累和放大**。这一拮抗关系在多步推理场景中表现尤为突出——早期推理步骤中的微小幻觉会在后续步骤中"滚雪球"式地级联放大（snowball effect），最终导致看似逻辑自洽但事实谬误的结论。

当前研究围绕三个核心张力展开：（1）**推理增强与幻觉放大的因果关系**——通过 RL 强化推理能力会系统性地增加幻觉率（Reasoning Trap, FSPO 等工作）；（2）**推理深度的边际效用递减**——test-time compute scaling 在知识密集型任务上不仅无效，甚至会因确认偏差而加剧幻觉（overthinking 现象）；（3）**推理过程中的幻觉检测困难**——CoT 推理虽然降低了幻觉频率，但同时掩盖了用于检测的关键信号，形成"检测-推理悖论"。

该领域正处于快速发展期，2025-2026 年涌现了大量工作，但多数聚焦于单一维度（检测 OR 缓解 OR 理论分析），**缺乏对"推理深度-事实准确度"这一拮抗关系的系统性定量刻画**。特别是：尚无工作量化幻觉在推理链中的级联放大速率；步骤级幻觉检测与推理能力保持的联合优化远未成熟；推理模型的"知识边界感知"机制尚不明确。

## Paper Table

| ID | Paper | Authors | Year | Venue | Method | Key Result | Relevance | Source |
|----|-------|---------|------|-------|--------|------------|-----------|--------|
| P01 | How Language Model Hallucinations Can Snowball | Zhang, Press, Merrill, Liu, Smith | 2023 | ICML 2024 | 实验分析 snowball hallucination | ChatGPT/GPT-4 能识别 67%/87% 自身错误，但仍会 over-commit | 奠基性工作，首次定义 hallucination snowballing | web |
| P02 | Rethinking External Slow-Thinking: From Snowball Errors to Probability of Correct Reasoning | Gan, Liao, Liu | 2025 | ICML 2025 | 信息论分析 snowball errors | 信息损失在推理过程中可超线性积累 | 直接量化了推理链中的错误积累速率 | web |
| P03 | Streaming Hallucination Detection in Long Chain-of-Thought Reasoning | Lu, Pan, Li, Nan et al. | 2026 | Preprint | 将幻觉建模为 evolving latent state，prefix-level 信号 | 10K+ CoT 轨迹，200K+ 推理步骤，40K+ 幻觉步骤 | 首次将长 CoT 幻觉作为动态过程建模 | web |
| P04 | Test-Time Scaling in Reasoning Models Is Not Effective for Knowledge-Intensive Tasks Yet | Zhao, Hooi, Ng | 2025 | Preprint | 评估 14 个推理模型在知识密集任务上的 test-time scaling | 增加推理计算不提升知识任务准确率，甚至加剧幻觉 | 核心证据：推理深度增加不等于事实准确度提升 | web |
| P05 | The Reasoning Trap: How Enhancing LLM Reasoning Amplifies Tool Hallucination | Yin, Sha, Cui, Meng | 2025 | Preprint | 因果分析 reasoning RL 与 tool hallucination | RL 增强推理与 tool 幻觉成正比增长；存在 reliability-capability tradeoff | 揭示推理增强与幻觉放大的因果关系 | web |
| P06 | Reasoning Models Hallucinate More: Factuality-Aware RL for Large Reasoning Models | Li, Ng | 2025 | NeurIPS 2025 | FSPO：步骤级事实性验证 + token-level advantage 调整 | 推理 RL 增加幻觉；FSPO 有效缓解 | 理论分析为何 reasoning RL 导致更多幻觉 | web |
| P07 | Are Reasoning Models More Prone to Hallucination? | Yao, Liu, Chen et al. | 2025 | Preprint | 系统评估 LRM 幻觉率 | full post-training (cold-start SFT + RL) 缓解幻觉，distillation 增加幻觉 | 区分不同训练路径对幻觉的影响 | web |
| P08 | Stop Rewarding Hallucinated Steps: Faithfulness-Aware Step-Level RL | Nie, Deng, Wang et al. | 2026 | Preprint | FaithRL：步骤级忠实性奖励 + truncated resampling | 幻觉减少 3.86% (F1), 3.48% (LLM-judge) | 证明幻觉步骤会 trigger 后续错误 | web |
| P09 | Chain-of-Thought Prompting Obscures Hallucination Cues | Cheng, Su, Yuan et al. | 2025 | EMNLP 2025 Findings | 评估 CoT 对幻觉检测方法的影响 | CoT 降低幻觉频率但掩盖检测信号 | 揭示"推理-检测悖论" | web |
| P10 | Between Underthinking and Overthinking: Reasoning Length and Correctness | Su, Healey, Nakov, Cardie | 2025 | Preprint | 推理长度与正确性的经验研究 | LLM 对简单问题过度推理、对难题推理不足 | 推理深度与准确度的非单调关系 | web |
| P11 | Why Language Models Hallucinate | Kalai, Nachum, Vempala, Zhang | 2025 | Preprint (OpenAI) | 理论分析：幻觉源于训练/评估的激励错位 | 幻觉是二元分类错误；评估鼓励猜测而非承认不确定性 | 幻觉的理论根源分析 | web |
| P12 | Hallucination is Inevitable: An Innate Limitation of LLMs | Xu, Jain, Kankanhalli | 2024 | Preprint | 学习理论证明 LLM 无法学习所有可计算函数 | 幻觉在数学上不可完全消除 | 理论下界：幻觉的不可避免性 | web |
| P13 | Reasoning Large Language Model Errors Arise from Hallucinating Critical Problem Features | Heyman, Zylberberg | 2025 | Preprint | 图着色任务测试 6 个 RLLM | RLLM 倾向于幻觉出问题中不存在的约束（如虚假边） | 推理错误源于问题特征幻觉而非推理逻辑错误 | web |
| P14 | Tracking the Limits of Knowledge Propagation: LLMs Fail at Multi-Step Reasoning with Conflicting Knowledge | Feng, Chen, Wu, Zhou, Bosselut | 2026 | EACL 2026 | TRACK benchmark: 三域知识冲突多步推理 | 提供更新事实反而恶化性能；冲突越多退化越严重 | 知识冲突下多步推理的失败模式 | web |
| P15 | HARP: Hallucination Detection via Reasoning Subspace Projection | Hu, Tu, Cheng et al. | 2025 | Preprint | SVD 分解 hidden states 为语义/推理子空间 | TriviaQA AUROC 92.8%，超越前最优 7.5% | 内部表示视角的幻觉检测 | web |
| P16 | Detection and Mitigation of Hallucination in Large Reasoning Models: A Mechanistic Perspective | Sun, Wang, Wang, Zhang, Xu | 2025 | Preprint | Reasoning Score 量化推理深度；RHD 检测框架；GRPO-R 缓解 | 识别三种幻觉模式：早期深度波动、错误回溯、虚假验证 | 机制视角理解推理幻觉 | web |
| P17 | Learning to Reason for Factuality | Chen, Kulikov, Berges et al. | 2025 | Preprint (Meta) | 多维奖励函数的 online RL（事实精度+细节+相关性） | 幻觉率降低 23.1 pp，细节增加 23%，无性能退化 | 成功的推理-事实性联合优化 | web |
| P18 | Trustworthy Reasoning: Evaluating and Enhancing Factual Accuracy in LLM Intermediate Thought | Jiao, Zhang, Li | 2025 | Preprint | RELIANCE: 事实检查分类器 + enhanced GRPO + 机制可解释性 | Claude-3.7/GPT-o1 中间推理准确率仅 81.93%/82.57%；改善幅度达 49.90% | 量化了中间推理步骤的事实准确率 | web |
| P19 | Stop Spinning Wheels: Mitigating LLM Overthinking via Mining Patterns for Early Reasoning Exit | (Multiple authors) | 2025 | Preprint | 挖掘推理动态模式，实现早期退出 | 过度推理不仅浪费计算还可能损害性能 | 过度推理的缓解策略 | web |
| P20 | Reconsidering Overthinking: Penalizing Internal and External Redundancy in CoT Reasoning | (Multiple authors) | 2025 | Preprint | 惩罚 CoT 中的内部和外部冗余 | 冗余推理步骤分散注意力，导致偏离正确路径 | 推理冗余与准确度的关系 | web |
| P21 | Do LLMs Overthink Basic Math Reasoning? Benchmarking Accuracy-Efficiency Tradeoff | (Multiple authors) | 2025 | Preprint | GPT-5 等模型在数学推理中的效率评估 | 增加推理预算产生极小准确率提升，系统性低效 | 推理计算与准确度的边际效用 | web |
| P22 | Mitigating Overthinking in Large Reasoning LMs via Reasoning Path Deviation Monitoring | (Multiple authors) | 2026 | Preprint | 推理路径偏差监测 | 实时检测推理偏离正确路径 | 动态监控推理过程的质量 | web |
| P23 | FaithRL: Learning to Reason Faithfully through Step-Level Faithfulness Maximization | (Multiple authors) | 2026 | Preprint | 步骤级忠实性最大化的 RL | outcome-based RL 忽视中间步骤导致奖励黑客 | 忠实推理的强化学习 | web |
| P24 | Improving Intermediate Reasoning in Zero-Shot CoT with Filter Supervisor-Self Correction | (Multiple authors) | 2024 | Neurocomputing | 过滤器 + 自我纠正改善零样本 CoT 中间推理 | 改善中间推理质量 | 早期中间步骤修正工作 | web |
| P25 | Hallucinations Can Be Made Statistically Negligible | (Multiple authors) | 2025 | Preprint | 回应 P12，论证幻觉概率可任意降低 | 虽不可完全消除，但可统计上忽略不计 | P12 理论的精化 | web |

## Thematic Analysis

### Theme 1: 推理增强与幻觉放大的因果关系
**Status**: active（快速发展）
**Dominant approach**: 通过 RL 强化推理能力，观察幻觉率变化
**Papers**: P05, P06, P07, P08, P23

推理能力与幻觉之间存在系统性的因果关系，而非单纯的相关。P05 (Reasoning Trap) 建立了最直接的因果证据：通过 RL 逐步增强推理能力，tool hallucination 与任务性能同比例增长，且这一效应在 SFT 和推理时提示（step-by-step thinking）中同样存在，说明并非特定训练方法的副作用。P06 (FSPO) 从理论角度分析了三个根本原因：高方差梯度、熵诱导的随机性、易陷入伪局部最优。P07 发现训练路径对幻觉有决定性影响——完整后训练（cold-start SFT + RL）缓解幻觉，而蒸馏则加剧。

**关键争论**: P05 发现了 reliability-capability tradeoff（降低幻觉必然损害能力），但 P17 (Learning to Reason for Factuality) 证明通过精心设计的多维奖励函数，可以同时降低幻觉率和提升回答质量。这一矛盾暗示 tradeoff 并非绝对，而是取决于奖励函数设计。

### Theme 2: Snowball Effect 与推理链中的错误级联
**Status**: active
**Dominant approach**: 实验分析 + 信息论建模
**Papers**: P01, P02, P03, P14

P01 首次定义了 hallucination snowballing：模型 over-commit 到早期错误，导致本不会产生的后续错误。P02 将其推进到信息论框架，证明推理链中的信息损失可以超线性积累——这意味着多步推理中的幻觉增长速率可能远超线性。P03 将长 CoT 幻觉建模为 evolving latent state，构建了大规模数据集（10K+ 轨迹、200K+ 步骤、40K+ 幻觉步骤）进行流式检测。P14 从知识冲突角度发现，提供更新事实不仅无法帮助多步推理，反而恶化性能，且冲突越多退化越严重。

**关键发现**: 错误级联不是线性的。P02 的超线性积累结论意味着推理链越长，每一步的边际错误概率也在增加——这与 P10 的"overthinking 损害准确度"现象高度吻合。

### Theme 3: 推理深度与准确度的非单调关系（Overthinking/Underthinking）
**Status**: active（2025 年爆发式增长）
**Dominant approach**: 经验研究 + 推理效率优化
**Papers**: P04, P10, P19, P20, P21, P22

大量 2025 年工作揭示了一个反直觉的现象：**更多的推理并不总是更好**。P04 在知识密集型任务上的评估最为直接——14 个推理模型增加 test-time compute 后不仅准确率不提升，还因确认偏差导致更多过度自信的幻觉。P10 发现 LLM 对简单问题过度推理、对难题推理不足，且准确率在超过某一推理长度阈值后不升反降。P21 发现 GPT-5 在中等和高推理预算下准确率完全相同，零边际收益。P19/P20 分析了过度推理的机制：冗余推理步骤分散注意力，验证和过度探索是主要驱动因素。

**关键争论**: 推理深度的最优值是否可以自适应确定？P22 提出了推理路径偏差监测，试图实时判断何时停止推理，但这本身就依赖于对"正确推理路径"的了解。

### Theme 4: 推理过程中的幻觉检测
**Status**: active（新兴方向）
**Dominant approach**: 内部表示分析 + 步骤级监督
**Papers**: P03, P09, P15, P16, P18

检测推理过程中的幻觉面临独特挑战。P09 揭示了"检测-推理悖论"：CoT 降低幻觉频率但掩盖检测信号，使得常用检测方法失效。P15 (HARP) 通过将 hidden states 分解为语义/推理子空间，在 TriviaQA 上达到 92.8% AUROC。P16 提出 Reasoning Score 量化推理深度，识别出三种幻觉模式（早期深度波动、错误回溯、虚假验证导致的 overthinking）。P18 (RELIANCE) 量化了令人震惊的数据：即使是 Claude-3.7 和 GPT-o1，中间推理步骤的事实准确率也仅有约 82%。P03 将幻觉作为动态过程建模，实现流式检测。

**关键发现**: P18 的 82% 中间步骤准确率意味着一个 5 步推理链中，至少一步包含事实错误的概率约为 1-(0.82)^5 ≈ 63%。这为"级联放大效应"提供了强有力的经验基础。

### Theme 5: 幻觉的理论基础
**Status**: mature（理论框架已建立）
**Dominant approach**: 计算理论 + 统计学分析
**Papers**: P11, P12, P25

P12 从学习理论证明 LLM 无法学习所有可计算函数，因此作为通用问题求解器时幻觉不可避免。P25 精化了这一结论，指出虽然在无限输入集上不可完全消除，但幻觉概率可以通过改进算法和训练数据任意降低。P11 (OpenAI) 提出了更实用的视角：幻觉源于训练/评估的激励错位——模型被优化为"善于考试"，不确定时猜测比承认不知道能获得更高分数。

**共识与分歧**: 理论界达成共识——幻觉不可完全消除但可以大幅降低。分歧在于实用边界：P11 认为重新设计评估基准即可显著改善，而 P12 的框架暗示某些任务类型天然更容易触发幻觉。

### Theme 6: 步骤级忠实性与奖励设计
**Status**: emerging（2026 年新兴热点）
**Dominant approach**: 步骤级 RL + 过程奖励模型
**Papers**: P06, P08, P17, P23

传统 outcome-based RL 仅奖励最终答案正确性，忽视中间步骤的忠实性，导致"奖励黑客"——模型可能通过不忠实的推理偶然获得正确答案。P06 (FSPO) 和 P08 (FaithRL) 分别从不同角度引入步骤级事实性/忠实性奖励。P17 设计了综合事实精度、细节和相关性的多维奖励，实现了 23.1pp 的幻觉率降低。P23 发现 outcome-based RL 的标量奖励"遮蔽了步骤级保真度"。

**关键趋势**: 从 outcome-level 到 step-level 的奖励粒度细化是明确方向，但步骤级事实性验证本身的成本和可靠性仍是瓶颈。

## Gap Identification Matrix

| Gap ID | Gap Description | Evidence (papers) | Gap Type | Confidence |
|--------|----------------|-------------------|----------|------------|
| G1 | **缺乏多步推理中幻觉级联放大速率的定量模型**：P02 证明信息损失可超线性积累，P18 提供了步骤级准确率数据，但无工作建立"推理步骤数→幻觉率"的精确数学模型（如衰减函数、相变点） | P02, P18, P01 | overlooked formulation | HIGH |
| G2 | **推理增强-幻觉放大 tradeoff 的可突破条件未明确**：P05 发现 reliability-capability tradeoff，但 P17 实现了同时改善——何时/为何 tradeoff 可突破缺乏系统研究 | P05, P17, P06 | resolution opportunity | HIGH |
| G3 | **知识边界感知缺失**：推理模型不知道自己"不知道什么"，在推理中超越知识边界时无法检测和停止，导致幻觉。P04/P11 暗示此问题但无直接解决方案 | P04, P11, P13 | missing diagnostic | HIGH |
| G4 | **CoT 检测悖论的解决方案空白**：P09 发现 CoT 掩盖检测信号，P15/P16 从内部表示角度检测，但两条线未交汇——如何在保持推理能力的同时保留可检测性？ | P09, P15, P16 | resolution opportunity | HIGH |
| G5 | **跨推理步骤的幻觉传播机制未被可解释性工具研究**：P15/P16 分析了单步的内部表示，但幻觉如何从第 k 步的表示传播到第 k+1 步的机制未知 | P15, P16, P03 | cross-domain transfer | MEDIUM |
| G6 | **Overthinking 的最优停止准则缺乏理论基础**：P10/P19/P22 经验性地研究了何时停止推理，但缺乏基于信息论或决策论的最优停止准则 | P10, P19, P22, P02 | overlooked formulation | MEDIUM |
| G7 | **多步推理幻觉的标准化 benchmark 缺失**：P03 构建了长 CoT 数据集但聚焦于检测；P14 (TRACK) 聚焦知识冲突。缺乏专门评估"推理步数 vs 幻觉率"关系的 benchmark | P03, P14, P18 | missing diagnostic | HIGH |
| G8 | **推理幻觉的领域差异未被系统研究**：数学推理 vs 常识推理 vs 知识推理中幻觉级联的表现可能截然不同，但多数工作聚焦单一领域 | P14, P13, P21 | untested assumption | MEDIUM |
| G9 | **步骤级事实性验证的可扩展性瓶颈**：P06/P08/P17 的步骤级奖励依赖外部验证器，对于开放域推理的可扩展性存疑 | P06, P08, P17 | scaling frontier | MEDIUM |
| G10 | **推理过程中幻觉的自我纠正能力极其有限**：P01 显示模型能事后识别 67-87% 的错误但事前无法避免，P13 显示模型会幻觉出问题约束——自我纠正在推理中间步骤的有效性未被验证 | P01, P13, P24 | untested assumption | MEDIUM |

## Trajectory Analysis

轨迹追踪未执行（纸数量充足但搜索集中于主题而非作者）。基于已有文献的趋势判断：

**领域方向判断**:
1. **从结果级到步骤级** — 奖励、检测、评估均在从最终答案向中间步骤迁移
2. **从静态到动态** — 幻觉被越来越多地视为推理过程中的动态现象而非单次事件
3. **从经验到理论** — 2025 后期开始出现信息论和计算理论框架
4. **从单模型到系统** — 多模型交叉验证、agentic 纠错正在兴起

## References

- [P01] Zhang, M., Press, O., Merrill, W., Liu, A., Smith, N.A. (2023). How Language Model Hallucinations Can Snowball. arXiv:2305.13534. ICML 2024.
- [P02] Gan, Z., Liao, Y., Liu, Y. (2025). Rethinking External Slow-Thinking: From Snowball Errors to Probability of Correct Reasoning. arXiv:2501.15602. ICML 2025.
- [P03] Lu, H., Pan, M., Li, R., Nan, G. et al. (2026). Streaming Hallucination Detection in Long Chain-of-Thought Reasoning. arXiv:2601.02170.
- [P04] Zhao, J.X., Hooi, B., Ng, S.-K. (2025). Test-Time Scaling in Reasoning Models Is Not Effective for Knowledge-Intensive Tasks Yet. arXiv:2509.06861.
- [P05] Yin, C., Sha, Z., Cui, S., Meng, C. (2025). The Reasoning Trap: How Enhancing LLM Reasoning Amplifies Tool Hallucination. arXiv:2510.22977.
- [P06] Li, J., Ng, H.T. (2025). Reasoning Models Hallucinate More: Factuality-Aware RL for Large Reasoning Models. arXiv:2505.24630. NeurIPS 2025.
- [P07] Yao, Z., Liu, Y., Chen, Y. et al. (2025). Are Reasoning Models More Prone to Hallucination? arXiv:2505.23646.
- [P08] Nie, S., Deng, H., Wang, C. et al. (2026). Stop Rewarding Hallucinated Steps: Faithfulness-Aware Step-Level RL. arXiv:2602.05897.
- [P09] Cheng, J., Su, T., Yuan, J. et al. (2025). Chain-of-Thought Prompting Obscures Hallucination Cues. arXiv:2506.17088. EMNLP 2025 Findings.
- [P10] Su, J., Healey, J., Nakov, P., Cardie, C. (2025). Between Underthinking and Overthinking. arXiv:2505.00127.
- [P11] Kalai, A.T., Nachum, O., Vempala, S.S., Zhang, E. (2025). Why Language Models Hallucinate. arXiv:2509.04664.
- [P12] Xu, Z., Jain, S., Kankanhalli, M. (2024). Hallucination is Inevitable: An Innate Limitation of LLMs. arXiv:2401.11817.
- [P13] Heyman, A., Zylberberg, J. (2025). Reasoning LLM Errors Arise from Hallucinating Critical Problem Features. arXiv:2505.12151.
- [P14] Feng, Y., Chen, Z., Wu, H., Zhou, J., Bosselut, A. (2026). Tracking the Limits of Knowledge Propagation. arXiv:2601.15495. EACL 2026.
- [P15] Hu, J., Tu, G., Cheng, S. et al. (2025). HARP: Hallucination Detection via Reasoning Subspace Projection. arXiv:2509.11536.
- [P16] Sun, Z., Wang, Q., Wang, H., Zhang, X., Xu, J. (2025). Detection and Mitigation of Hallucination in Large Reasoning Models: A Mechanistic Perspective. arXiv:2505.12886.
- [P17] Chen, X., Kulikov, I., Berges, V.-P. et al. (2025). Learning to Reason for Factuality. arXiv:2508.05618.
- [P18] Jiao, R., Zhang, Y., Li, J. (2025). Trustworthy Reasoning: Evaluating and Enhancing Factual Accuracy in LLM Intermediate Thought. arXiv:2507.22940.
- [P19] (2025). Stop Spinning Wheels: Mitigating LLM Overthinking via Mining Patterns for Early Reasoning Exit. arXiv:2508.17627.
- [P20] (2025). Reconsidering Overthinking: Penalizing Internal and External Redundancy in CoT Reasoning. arXiv:2508.02178.
- [P21] (2025). Do LLMs Overthink Basic Math Reasoning? arXiv:2507.04023.
- [P22] (2026). Mitigating Overthinking in Large Reasoning LMs via Reasoning Path Deviation Monitoring. arXiv:2603.14251.
- [P23] (2026). FaithRL: Learning to Reason Faithfully through Step-Level Faithfulness Maximization. arXiv:2602.03507.
- [P24] (2024). Improving Intermediate Reasoning in Zero-Shot CoT with Filter Supervisor-Self Correction. Neurocomputing.
- [P25] (2025). Hallucinations Can Be Made Statistically Negligible. arXiv:2502.12187.
