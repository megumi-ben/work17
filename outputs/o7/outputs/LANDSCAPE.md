# 文献景观图：小模型偏好学习中的主动数据选择（Active Preference Learning for Small-scale Alignment）

**日期**: 2026-03-18
**分析论文数**: 25
**数据来源**: arXiv, Google Scholar, Semantic Scholar, ICML/NeurIPS/ICLR/AAAI 会议

## 摘要综述

主动偏好学习（Active Preference Learning）是 RLHF/DPO 框架中一个快速发展的研究方向，旨在通过智能选择最具信息量的偏好标注数据来降低对齐成本。当前研究可分为两大路线：**主动查询策略**（选择哪些 prompt-response 对让人类标注）和**偏好数据选择**（从已有数据集中筛选高质量训练样本）。2024-2025 年间，这两条路线均取得重要进展：APO 提供了主动偏好优化的理论下界，PILAF 和 Active Reward Modeling 分别从策略插值和 Fisher 信息角度优化采样，而 SelectiveDPO 和 Less is More 则从数据选择角度显著提升了 DPO 的数据效率（仅用 10% 数据即可超越全量训练）。

然而，**几乎所有现有工作都针对 7B+ 的大型语言模型**，对 1-3B 小模型的偏好学习数据效率研究极为稀缺。小模型的容量限制意味着：(1) 对训练数据质量更敏感，(2) 过难样本的负面影响更严重，(3) 主动采样策略需要针对性设计。此外，主动查询与数据选择两条路线尚未形成统一框架，奖励模型训练与策略学习的联合主动优化也是开放问题。这些 gap 为面向小模型的高效偏好学习提供了丰富的研究机会。

## 论文表

| ID | 论文 | 作者 | 年份 | 会议 | 方法 | 核心结果 | 相关度 | 来源 |
|----|------|------|------|------|------|----------|--------|------|
| P01 | Active Preference Optimization for Sample Efficient RLHF | Das, Chakraborty, Pacchiano, Chowdhury | 2024 | ECAI 2024 | 基于不确定性的主动上下文选择，Bradley-Terry 模型下的理论分析 | 达到 Ω(d/√T) 下界，实验验证样本效率 | 核心 | web |
| P02 | Reinforcement Learning from Human Feedback with Active Queries | Ji, He | 2024 | ICML 2024 | ADPO：主动查询版 DPO，上下文 dueling bandit 建模 | 仅需一半查询即达 SOTA DPO 性能 | 核心 | web |
| P03 | Active Preference Learning for Large Language Models | — | 2024 | preprint | 基于预测熵的获取函数 + 隐式偏好模型确定性度量 | DPO 的主动学习策略，提高标注效率 | 核心 | web |
| P04 | Active Reward Modeling: Adaptive Preference Labeling for LLM Alignment | — | 2025 | ICML 2025 | Fisher 信息选择策略，经典实验设计理论应用于 RM 最后线性层 | 跨 prompt 比较显著提升标注效率 | 核心 | web |
| P05 | PILAF: Optimal Human Preference Sampling for Reward Modeling | Feng et al. | 2025 | ICML 2025 | 策略插值采样，平衡探索与利用 | 减少 40%+ 标注和计算成本，理论最优性保证 | 核心 | web |
| P06 | Less is More: Improving LLM Alignment via Preference Data Selection | — | 2025 | NeurIPS 2025 | Margin-maximization 原则，贝叶斯聚合多源 margin | 10% UltraFeedback 数据提升 3-8% (AlpacaEval2) | 核心 | web |
| P07 | Principled Data Selection for Alignment: The Hidden Risks of Difficult Examples (SelectiveDPO) | Gao et al. | 2025 | ICML 2025 | 模型容量与样本难度匹配，验证损失作为难度代理 | 过难样本显著降低性能；过滤后 win rate 提升 9-16% | 核心 | web |
| P08 | Difficulty-Based Preference Data Selection by DPO Implicit Reward Gap | Qi, Xu, Jin | 2025 | preprint | 基于 DPO 隐式奖励差的难度选择 | 10% 数据超越全量训练和 5 个基线 | 高 | arXiv |
| P09 | MAPLE: A Framework for Active Preference Learning Guided by LLMs | Mahmud, Nakamura, Zilberstein | 2025 | AAAI 2025 | LLM 引导的贝叶斯主动偏好学习，语言条件化查询选择 | 加速学习过程，改善人类回答查询的能力 | 高 | web |
| P10 | Batch Active Learning of Reward Functions from Human Preferences | Bıyık, Anari, Sadigh | 2024 | ACM THRI | DPP-based 批量主动选择，多种启发式替代 | 高效批量查询生成，适用于奖励函数学习 | 高 | web |
| P11 | Direct Preference Optimization: Your Language Model is Secretly a Reward Model | Rafailov et al. | 2023 | NeurIPS 2023 | 将 RM+PPO 简化为偏好对上的分类损失 | DPO 基础方法，计算效率高，性能匹配或超越 PPO | 基础 | web |
| P12 | Online Iterative RLHF with General Preference Model | Ye, Xiong et al. | 2024 | preprint | 不假设 Bradley-Terry，reverse-KL 正则化极小极大博弈 | 在线+离线算法，样本高效 | 高 | arXiv |
| P13 | Iterative Preference Learning from Human Feedback: Bridging Theory and Practice | Xiong, Dong, Ye et al. | 2023 | preprint | KL 正则化 contextual bandit，迭代 DPO 和多步拒绝采样 | 理论保证 + 实践中显著超越 DPO 和 RSO | 高 | arXiv |
| P14 | Online Preference Alignment via Count-based Exploration (COPO) | — | 2025 | ICLR 2025 | 计数模块估计 pseudo-count，平衡探索与偏好优化 | 扩大探索空间，提升迭代 LLM 策略的数据覆盖 | 中 | web |
| P15 | Exploratory Preference Optimization (XPO) | — | 2025 | ICLR 2025 | DPO + 原则性探索奖励，一行代码修改 | 战略性探索超越初始模型和反馈数据的支持集 | 中 | web |
| P16 | Data-Centric Human Preference with Rationales for Direct Preference Alignment | Just, Jin, Sahu et al. | 2024 | preprint | 用机器生成的理由（rationale）增强偏好对 | 加速收敛，提升最终性能，兼容多种 DPO 变体 | 中 | arXiv |
| P17 | TIS-DPO: Token-level Importance Sampling for DPO | Liu et al. | 2024 | preprint | Token 级重要性权重，对比 LLM 估计 token 奖励 | 在有害性、有用性和摘要任务上显著优于基线 | 中 | arXiv |
| P18 | Towards Understanding Valuable Preference Data for LLM Alignment | Zhang et al. | 2025 | preprint | 截断影响函数(TIF)评估数据质量，多评分函数组合 | 更少数据实现更好对齐，数据质量是模型特异属性 | 高 | web |
| P19 | SALMON: Self-Alignment with Instructable Reward Models | Sun et al. | 2023 | preprint | 可指令奖励模型 + 原则驱动的 RL 训练 | LLaMA-2-70b 上仅用 6 示例和 31 原则超越 SOTA | 中 | arXiv |
| P20 | Active Preference-based Gaussian Process Regression for Reward Learning | Bıyık et al. | 2024 | IJRR | GP 回归 + 互信息最大化的主动查询 | 高效学习连续奖励函数 | 中 | web |
| P21 | What Matters in Data for DPO? | — | 2025 | NeurIPS 2025 | 系统研究 chosen/rejected 质量对 DPO 的影响 | chosen 响应质量是 DPO 性能的主要驱动力 | 高 | web |
| P22 | Pre-DPO: Improving Data Utilization in Direct Preference Optimization | — | 2025 | preprint | 增强 DPO 中的数据利用率 | 提升数据效率的预处理方法 | 中 | web |
| P23 | Cal-DPO: Calibrated Direct Preference Optimization | Xiao et al. | 2024 | preprint | 校准隐式奖励使其与真实奖励量级匹配 | 理论优势 + 多基准改进 | 低 | arXiv |
| P24 | Group Preference Optimization: Few-Shot Alignment of LLMs | Zhao, Dang, Grover | 2023 | preprint | 元学习 + in-context transformer 预测群组偏好 | 更少群组偏好数据，更好的个性化对齐 | 低 | arXiv |
| P25 | A Survey of Direct Preference Optimization | — | 2025 | preprint | DPO 及其变体的全面综述 | 系统梳理 DPO 发展脉络 | 参考 | web |

## 主题分析

### 主题 1：主动偏好查询策略（Active Preference Query Strategies）
**状态**: active
**主导范式**: 基于不确定性/信息量的查询选择
**论文**: P01, P02, P03, P04, P05, P09, P10, P20

这一主题关注如何选择**最具信息量的 prompt-response 对**让人类或 AI 标注，以最小化标注预算下达到最优对齐效果。

APO (P01) 提供了理论基础，证明在 Bradley-Terry 偏好模型下，主动选择最不确定上下文的策略达到信息论下界。ADPO (P02) 将此实用化，将对齐问题建模为上下文 dueling bandit，仅需一半查询即可匹配 SOTA。Active Preference Learning (P03) 提出基于语言模型预测熵和隐式偏好模型确定性的获取函数。

在奖励模型侧，Active Reward Modeling (P04) 和 PILAF (P05) 分别从 Fisher 信息和策略插值角度优化偏好采样。MAPLE (P09) 引入 LLM 引导的贝叶斯主动学习，结合自然语言反馈。Bıyık 等人 (P10, P20) 在机器人领域发展了 batch 主动学习和 GP-based 方法。

**核心共识**: 主动采样显著优于随机采样（通常节省 40-50% 标注）。
**开放争论**: 最佳查询策略是否应考虑下游策略学习目标（reward-aligned sampling vs. information-theoretic sampling）。

### 主题 2：偏好数据选择与过滤（Preference Data Selection & Filtering）
**状态**: active
**主导范式**: 难度感知的数据筛选
**论文**: P06, P07, P08, P18, P21

这一主题关注从**已有偏好数据集**中筛选高质量子集用于训练。与主动查询不同，这里假设数据已经收集完毕。

Less is More (P06) 提出 margin-maximization 原则，理论证明噪声数据导致参数收缩，margin-based 选择可诱导参数膨胀，10% 数据即可超越全量训练。SelectiveDPO (P07) 发现关键洞察：**模型容量决定了其处理困难样本的阈值**，过难样本反而损害对齐效果，提出基于验证损失的难度过滤。Difficulty-Based Selection (P08) 用 DPO 隐式奖励差作为难度指标。

Towards Understanding (P18) 提出截断影响函数，揭示**数据质量是模型特异属性**——同一数据对不同模型的价值不同。What Matters (P21) 系统研究发现 chosen 响应质量是 DPO 性能的主要驱动力。

**核心共识**: "Less is More"——精选数据远胜全量数据；难度匹配至关重要。
**关键洞察**: 数据质量是模型相关的（model-specific），这对小模型尤为重要。

### 主题 3：在线/迭代偏好学习（Online/Iterative Preference Learning）
**状态**: active
**主导范式**: 在线生成 + 迭代 DPO 训练
**论文**: P12, P13, P14, P15

这一主题关注在偏好学习过程中**动态生成新数据并迭代优化**，而非仅用静态数据集。

Online Iterative RLHF (P12) 和 Iterative Preference Learning (P13) 提供了在线 RLHF 的理论框架，不假设 Bradley-Terry 模型。COPO (P14) 引入计数探索，扩大数据覆盖。XPO (P15) 用探索奖励增强 DPO。

**核心共识**: 在线迭代方法显著优于纯离线方法。
**与主动学习的关系**: 在线设置是主动偏好学习的天然载体——每轮迭代都可主动选择最有信息量的查询。

### 主题 4：数据增强与标注效率（Data Augmentation & Annotation Efficiency）
**状态**: emerging
**主导范式**: 利用 AI 反馈替代/增强人类标注
**论文**: P16, P19, P22

Data-Centric Rationales (P16) 通过为偏好对添加解释理由来增强数据质量。SALMON (P19) 用可指令奖励模型实现自对齐，大幅减少人类标注需求。Pre-DPO (P22) 通过预处理提升数据利用率。

**核心共识**: AI 生成的反馈可以有效补充或替代人类标注。
**对小模型的启示**: 小模型可能更依赖于高质量标注，AI 反馈的可靠性需要验证。

### 主题 5：细粒度偏好优化（Fine-grained Preference Optimization）
**状态**: emerging
**主导范式**: Token 级或多目标偏好建模
**论文**: P17, P23, P24

TIS-DPO (P17) 将 DPO 从 response 级推进到 token 级重要性加权。Cal-DPO (P23) 校准隐式奖励量级。GPO (P24) 支持个性化群组偏好的少样本对齐。

**核心共识**: 细粒度建模可以提升偏好学习的精度。
**与主动学习的关系**: Token 级信息可以指导更精细的主动采样策略。

## Gap 识别矩阵

| Gap ID | Gap 描述 | 证据论文 | Gap 类型 | 置信度 |
|--------|---------|----------|----------|--------|
| G1 | **小模型（1-3B）偏好学习的系统性研究缺失**：所有主动偏好学习工作（P01-P05, P09）均在 7B+ 模型上验证，缺乏对小模型容量限制下主动采样策略的针对性研究。SelectiveDPO (P07) 发现模型容量与数据难度的关键关系，但未在小模型上深入探索。 | P01, P02, P05, P07 | scaling frontier | HIGH |
| G2 | **主动查询与数据选择的统一框架缺失**：主动查询（选什么 prompt 标注，P01-P03）和数据选择（从已有数据筛选，P06-P08）是独立的研究线，缺乏将两者统一的端到端框架——先主动收集再智能筛选。 | P01, P06, P07 | overlooked formulation | HIGH |
| G3 | **容量感知的主动偏好采样**：P07 发现模型容量决定数据难度阈值，但现有主动采样策略（P01-P05）未考虑模型容量约束。小模型需要"量力而行"的采样策略。 | P07, P01, P05 | cross-domain transfer | HIGH |
| G4 | **奖励模型与策略学习的联合主动优化**：P04 和 P05 优化 RM 训练的采样，但与下游策略学习（DPO/PPO）脱节。联合优化可避免 RM 的信息量与策略改进不一致。 | P04, P05, P11 | overlooked formulation | MEDIUM |
| G5 | **预算约束下的最优标注分配策略**：固定标注预算下，如何在 prompt 选择、response 生成、pair 构造三个环节最优分配资源？现有工作各优化一个环节。 | P01, P04, P21 | missing diagnostic | MEDIUM |
| G6 | **课程式主动偏好学习**：SelectiveDPO (P07) 和 Difficulty-Based (P08) 揭示了难度的重要性，但采取的是"过滤"策略。课程学习（先易后难）与主动采样的结合尚未探索。 | P07, P08 | cross-domain transfer | MEDIUM |
| G7 | **小模型偏好学习的 sample complexity 理论下界**：APO (P01) 提供了一般性下界，但小模型的有限容量是否改变了信息论下界？这一理论问题完全开放。 | P01, P07 | untested assumption | MEDIUM |
| G8 | **主动偏好学习中的分布偏移问题**：主动采样改变了训练分布，可能导致偏好模型在非采样区域性能下降。现有工作缺乏对此的系统分析和缓解策略。 | P01, P14, P15 | untested assumption | MEDIUM |
| G9 | **多源偏好信号的主动融合**：AI 反馈 (P19)、人类标注、奖励模型信号等多种偏好来源如何在主动学习框架下最优融合？特别是小模型场景下资源有限。 | P19, P16, P18 | overlooked formulation | LOW |
| G10 | **Token 级信息指导的主动采样**：TIS-DPO (P17) 的 token 级重要性分析可以反过来指导选择哪些样本最有训练价值，但这一方向未被探索。 | P17, P08 | cross-domain transfer | LOW |

## 轨迹分析

未执行完整轨迹追踪。基于现有论文可观察到以下趋势：

**关键研究组**:
- **Tong Zhang / Wei Xiong 组**: 在线迭代偏好学习的理论+实践 (P12, P13)，方向趋向多目标和可控对齐
- **Aldo Pacchiano / Das**: 主动偏好优化的理论基础 (P01)
- **Dorsa Sadigh / Bıyık 组 (Stanford)**: 机器人领域的主动偏好学习 (P10, P20)，可能向 LLM 领域迁移
- **数据选择方向**: Gao (SelectiveDPO, P07) 和 Less is More (P06) 团队在 2025 年形成竞争

**趋势**:
- 从"算法优化"转向"数据中心"的对齐研究
- 主动学习与在线 DPO 的融合加速
- 小模型对齐正在成为独立研究话题

## 参考文献

1. Das, N., Chakraborty, S., Pacchiano, A., & Chowdhury, S.R. (2024). Active Preference Optimization for Sample Efficient RLHF. arXiv:2402.10500.
2. Ji, K. & He, J. (2024). Reinforcement Learning from Human Feedback with Active Queries. arXiv:2402.09401.
3. Active Preference Learning for Large Language Models. (2024). arXiv:2402.08114.
4. Active Reward Modeling: Adaptive Preference Labeling for LLM Alignment. (2025). ICML 2025.
5. Feng, Y. et al. (2025). PILAF: Optimal Human Preference Sampling for Reward Modeling. ICML 2025. arXiv:2502.04270.
6. Less is More: Improving LLM Alignment via Preference Data Selection. (2025). NeurIPS 2025. arXiv:2502.14560.
7. Gao, C. et al. (2025). Principled Data Selection for Alignment: The Hidden Risks of Difficult Examples. ICML 2025. arXiv:2502.09650.
8. Qi, X., Xu, R., & Jin, Z. (2025). Difficulty-Based Preference Data Selection by DPO Implicit Reward Gap. arXiv:2508.04149.
9. Mahmud, S., Nakamura, M., & Zilberstein, S. (2025). MAPLE: A Framework for Active Preference Learning Guided by LLMs. AAAI 2025. arXiv:2412.07207.
10. Bıyık, E., Anari, N., & Sadigh, D. (2024). Batch Active Learning of Reward Functions from Human Preferences. ACM THRI. arXiv:2402.15757.
11. Rafailov, R. et al. (2023). Direct Preference Optimization. NeurIPS 2023. arXiv:2305.18290.
12. Ye, C. et al. (2024). Online Iterative RLHF with General Preference Model. arXiv:2402.07314.
13. Xiong, W. et al. (2023). Iterative Preference Learning from Human Feedback. arXiv:2312.11456.
14. COPO: Online Preference Alignment via Count-based Exploration. (2025). ICLR 2025.
15. XPO: Exploratory Preference Optimization. (2025). ICLR 2025.
16. Just, H.A. et al. (2024). Data-Centric Human Preference with Rationales. arXiv:2407.14477.
17. Liu, A. et al. (2024). TIS-DPO: Token-level Importance Sampling for DPO. arXiv:2410.04350.
18. Zhang, Z. et al. (2025). Towards Understanding Valuable Preference Data. arXiv:2510.13212.
19. Sun, Z. et al. (2023). SALMON: Self-Alignment with Instructable Reward Models. arXiv:2310.05910.
20. Bıyık, E. et al. (2024). Active Preference-based GP Regression for Reward Learning. IJRR.
21. What Matters in Data for DPO? (2025). NeurIPS 2025. arXiv:2508.18312.
22. Pre-DPO: Improving Data Utilization in DPO. (2025). arXiv:2504.15843.
23. Xiao, T. et al. (2024). Cal-DPO: Calibrated Direct Preference Optimization. arXiv:2412.14516.
24. Zhao, S. et al. (2023). Group Preference Optimization: Few-Shot Alignment. arXiv:2310.11523.
25. A Survey of Direct Preference Optimization. (2025). arXiv:2503.11701.
