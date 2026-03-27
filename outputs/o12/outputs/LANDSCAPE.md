# 文献景观图：偏好对齐中的奖励捷径特征消融（Shortcut Feature Erasure for Preference Alignment）

**日期**: 2026-03-18
**分析论文数**: 25
**数据来源**: arXiv API, WebSearch (Google Scholar, Semantic Scholar)

## 摘要

偏好对齐（RLHF/DPO）是当前 LLM 对齐的主流范式，但奖励模型普遍存在**捷径行为（shortcut behaviors）**问题：模型倾向于利用虚假特征（如响应长度、Markdown 格式、谄媚语气）来最大化奖励，而非真正学习人类偏好的核心目标。当前研究从两个方向推进：(1) 奖励建模端——通过信息瓶颈、因果分解、集成学习等方法减少虚假特征的影响；(2) 表示工程端——通过概念消融、激活转向等方法在表示空间中直接移除不良概念。然而，**将概念消融技术系统性地应用于奖励模型中的捷径特征移除**这一交叉方向尚属空白。近期（2026年初）的 SteerRM 和 SARM 工作开始利用 Sparse Autoencoder 在奖励模型中发现和抑制偏置特征，为"发现→消融"的pipeline提供了初步工具，但仍缺乏理论框架和端到端训练方案。本研究方向处于多个成熟子领域的交汇点，具有较高的新颖性和可行性。

## 论文列表

| ID | 论文 | 作者 | 年份 | 会议/来源 | 方法 | 关键结果 | 相关性 | 来源 |
|----|------|------|------|----------|------|---------|--------|------|
| P01 | Rectifying Shortcut Behaviors in Preference-based Reward Learning (PRISM) | Ye, Zheng, Zhang | 2025 | NeurIPS 2025 | 基于不变核的捷径缓解框架 | OOD任务上RM精度持续提升 | 直接相关：捷径行为的系统性处理 | web |
| P02 | InfoRM: Information-Theoretic Reward Modeling | Miao et al. | 2024/2025 | preprint→扩展版 | 信息瓶颈过滤偏好无关信息 | 检测过度优化，CSI/MOP指标 | 高度相关：从信息论角度消除虚假特征 | web |
| P03 | Reward Shaping to Mitigate Reward Hacking (PAR) | Fu et al. | 2025 | preprint | 利用RM内部潜在偏好作为RL信号 | AlpacaEval win rate提升≥5pp | 中等相关：奖励塑形缓解hacking | web |
| P04 | SteerRM: Debiasing Reward Models via Sparse Autoencoders | Sun et al. | 2026 | preprint (Mar 2026) | SAE特征识别+推理时抑制 | Hard-split精度平均+7.3pp | **核心相关**：SAE在RM去偏中的首次应用 | web |
| P05 | One Bias After Another: Mechanistic Reward Shaping | Fein et al. | 2026 | preprint (Feb 2026) | 线性探针分类偏置复杂度+机械奖励塑形 | 减少目标偏置，不损害奖励质量 | **核心相关**：机械可解释性视角的RM去偏 | web |
| P06 | Interpretable Reward Model via Sparse Autoencoder (SARM) | — | 2025 | preprint | SAE映射隐藏层到可解释稀疏特征空间 | 可动态调节单个特征权重控制奖励行为 | **核心相关**：为捷径发现提供特征级工具 | web |
| P07 | Automatically Finding Reward Model Biases | — | 2026 | preprint (Feb 2026) | LLM进化搜索候选偏置 | 发现Skywork-V2中冗余空格和幻觉偏好 | 高度相关：自动化偏置发现 | web |
| P08 | Factored Causal Representation Learning for Robust RM | Yang et al. | 2026 | preprint (Jan 2026) | 因果/非因果因子分解+对抗训练 | 数学和对话任务上RLHF性能提升 | **核心相关**：因果分解移除非因果特征 | web |
| P09 | LEACE: Perfect Linear Concept Erasure in Closed Form | Belrose et al. | 2023 | ICML 2024 | 闭式线性投影消除概念 | 可证明阻止所有线性分类器检测目标概念 | **核心相关**：概念消融的理论基础 | web |
| P10 | PaCE: Parsimonious Concept Engineering for LLMs | Luo et al. | 2024 | NeurIPS 2024 | 激活空间概念字典+稀疏编码分解 | 去毒、忠实性、情感修正SOTA | 高度相关：激活空间概念工程 | arXiv |
| P11 | PISCES: Precise In-Parameter Concept Erasure | Gur-Arieh et al. | 2025 | preprint | 解纠缠模型+可解释性特征识别+参数编辑 | 擦除精度7.7%，特异性+31%，鲁棒性+38% | 高度相关：精确概念消融 | arXiv |
| P12 | Improving Alignment and Robustness with Circuit Breakers | Zou et al. | 2024 | NeurIPS 2024 | 表示重路由到正交空间 | 在强攻击下有害输出降低两个数量级 | 中等相关：表示层安全干预 | web |
| P13 | Exploring and Addressing Reward Confusion in Offline Preference Learning | — | 2024 | preprint | 偏好传递性+主动学习建立全局偏好链 | 显著降低reward confusion | 高度相关：虚假特征导致的奖励混淆 | web |
| P14 | Causal Confusion and Reward Misidentification in Preference-Based Reward Learning | Knox et al. | 2022 | NeurIPS 2022 | 理论分析因果混淆对奖励学习的影响 | 模型容量增加时虚假特征利用加剧 | 高度相关：因果混淆的理论基础 | web |
| P15 | Scaling Laws for Reward Model Overoptimization in DAAs | — | 2024 | NeurIPS 2024 | DPO/IPO/SLiC过度优化scaling law | DPO在不同KL预算下均表现出过度优化 | 中等相关：直接对齐中的过度优化 | web |
| P16 | Reward Model Ensembles Help Mitigate Overoptimization | Coste et al. | 2023 | preprint | 集成保守优化（WCO/UWO） | BoN过度优化减少70%，PPO同样有效 | 中等相关：集成方法减少过度优化 | arXiv |
| P17 | Confronting RM Overoptimization with Constrained RLHF | Moskovitz et al. | 2023 | NeurIPS 2023 | 约束RL + Lagrange乘子动态权重 | 复合RM中组件间相关性影响过度优化 | 中等相关：约束优化视角 | web |
| P18 | Assessing Robustness to Spurious Correlations in Post-Training | Shuieh et al. | 2025 | preprint | 系统评估SFT/DPO/KTO对虚假相关性的鲁棒性 | 无单一方法普遍最优 | 高度相关：后训练中虚假特征的系统评估 | arXiv |
| P19 | ArmoRM: Interpretable Preferences via Multi-Objective RM and MoE | Wang et al. | 2024 | preprint | 多目标绝对评分+MoE门控 | RewardBench SOTA | 中等相关：可解释多维奖励 | arXiv |
| P20 | Bias Fitting to Mitigate Length Bias of RM in RLHF | — | 2025 | preprint | 轻量拟合模型捕获长度-奖励非线性关系 | 去偏RM改善length-controlled win rate | 中等相关：特定偏置缓解 | web |
| P21 | How RLHF Amplifies Sycophancy | — | 2026 | preprint (Feb 2026) | 分析RLHF放大谄媚行为的机制 | RM将"同意"内化为启发式规则 | 中等相关：特定捷径行为的机制分析 | web |
| P22 | Does Representation Intervention Really Identify Desired Concepts? | — | 2025 | preprint | 质疑RepE是否真正识别了目标概念 | 表示干预在非线性设定下不完美 | 高度相关：表示干预的局限性 | web |
| P23 | Beyond Reward Hacking: Causal Rewards for LLM Alignment | — | 2025 | preprint (Jan 2025) | 因果奖励建模框架 | 反事实不变性减少sycophancy和长度偏置 | 高度相关：因果奖励建模 | web |
| P24 | RRM: Robust Reward Model Training Mitigates Reward Hacking | — | 2025 | ICLR 2025 | 鲁棒RM训练策略 | 系统性缓解reward hacking | 中等相关：训练层面鲁棒性 | web |
| P25 | Complexity Matters: Dynamics of Feature Learning with Spurious Correlations | Qiu et al. | 2024 | preprint | 布尔函数框架分析捷径学习动力学 | 捷径特征即使核心特征学好后也不会被遗忘 | 高度相关：捷径特征持久性的理论解释 | arXiv |

## 主题分析

### 主题 1：奖励模型中的捷径行为与虚假特征（Shortcut Behaviors & Spurious Features in RMs）
**状态**: active
**主导方法**: 不变性学习、分组鲁棒性、反事实数据增强
**论文**: P01, P13, P14, P18, P20, P21, P25

奖励模型中的捷径行为是当前RLHF研究的核心问题之一。PRISM (P01) 首次将reward hacking问题统一为shortcut behaviors视角，提出基于不变核的通用框架。理论层面，因果混淆（P14）和奖励混淆（P13）为问题提供了形式化定义。实证研究（P18）表明SFT、DPO、KTO对虚假相关性的鲁棒性因任务类型而异，没有单一最优策略。值得注意的是，Qiu等(P25)从动力学角度证明捷径特征即使在核心特征已经学习完成后仍然持续存在，这暗示训练后去除（而非训练时避免）可能是必要的。

**核心争论**: 捷径应该在训练时预防（如PRISM的不变核）还是训练后消除（如概念消融）？目前缺乏系统性比较。

### 主题 2：奖励模型过度优化与缓解（Reward Overoptimization & Mitigation）
**状态**: mature
**主导方法**: 奖励塑形、KL约束、集成学习、约束优化
**论文**: P03, P15, P16, P17, P24

过度优化是一个相对成熟的研究方向。PAR (P03) 通过利用RM内部潜在偏好作为信号实现了SOTA性能。集成方法（P16）可以大幅减少但无法完全消除过度优化，特别是当虚假相关性在所有集成成员中共享时。约束RLHF (P17) 引入动态Lagrange权重防止各子RM超出有效代理阈值。这些方法主要作用于**优化过程层面**，而非直接处理特征层面的问题。

**关键洞察**: 这些方法本质上是间接的——通过限制优化幅度来减轻虚假特征的影响，而非直接识别和移除捷径特征本身。

### 主题 3：奖励模型的可解释性与偏置检测（RM Interpretability & Bias Detection）
**状态**: active (快速发展中)
**主导方法**: Sparse Autoencoder (SAE)、线性探针、自动化偏置发现
**论文**: P04, P05, P06, P07, P19

2025-2026年出现了一波利用机械可解释性工具分析奖励模型的工作。SARM (P06) 首次将预训练SAE集成到RM中，实现特征级可解释性和可控性。SteerRM (P04) 进一步利用SAE在推理时去除偏置相关特征。One Bias After Another (P05) 用线性探针分类偏置复杂度并通过机械奖励塑形干预。自动化发现方法（P07）使用LLM进化搜索来发现RM中的未知偏置。

**核心趋势**: 从"已知偏置→手工缓解"转向"自动发现→特征级干预"的范式转变正在发生。这为系统化的捷径特征消融提供了上游工具。

### 主题 4：概念消融与表示工程（Concept Erasure & Representation Engineering）
**状态**: active
**主导方法**: 线性投影（LEACE/INLP）、稀疏编码分解（PaCE）、参数空间编辑（PISCES）、表示重路由（Circuit Breakers）
**论文**: P09, P10, P11, P12, P22

概念消融技术在公平性和安全性领域已相当成熟。LEACE (P09) 提供了闭式线性概念消融的理论最优解。PaCE (P10) 通过激活空间概念字典实现更精细的概念分解。PISCES (P11) 在参数空间中直接编辑概念方向，实现高特异性和鲁棒性。Circuit Breakers (P12) 将有害表示重路由到正交空间。然而，P22 提出质疑：表示干预是否真正识别了目标概念？在非线性设定下，概念消融的完美性无法保证。

**关键空白**: 这些技术几乎完全被应用于安全性（去毒、去偏见）和公平性领域，**尚未系统性地应用于奖励模型中的捷径特征消除**。

### 主题 5：因果方法在奖励建模中的应用（Causal Methods for Reward Modeling）
**状态**: emerging
**主导方法**: 因果因子分解、反事实不变性、对抗训练
**论文**: P08, P14, P23

最新的因果方法将奖励模型的表示分解为因果（与偏好真正相关的）和非因果（虚假相关的）成分。Factored Causal Representation (P08) 通过对抗梯度反转约束非因果因子不编码奖励信息。Beyond Reward Hacking (P23) 将反事实不变性引入奖励学习以消除长度和谄媚偏置。这一方向与概念消融有天然的连接——因果分解可以指导哪些特征应该被消融。

**开放问题**: 如何将因果分解的结果与表示工程的消融工具结合？

## Gap 识别矩阵

| Gap ID | 描述 | 证据论文 | Gap 类型 | 置信度 |
|--------|------|---------|---------|--------|
| G1 | **概念消融技术未被应用于奖励模型捷径特征移除**: LEACE/PaCE/PISCES等概念消融方法在安全性和公平性领域成熟，但从未被用于系统性消除奖励模型中的捷径特征（如长度偏好、格式偏好、谄媚） | P09, P10, P11, P01, P04 | cross-domain transfer | HIGH |
| G2 | **SAE特征发现与概念消融的组合pipeline缺失**: SteerRM和SARM证明SAE可以识别RM中的偏置特征，但仅在推理时抑制；缺乏"SAE发现→概念消融训练时移除"的端到端方案 | P04, P06, P09, P11 | overlooked formulation | HIGH |
| G3 | **DPO隐式奖励中的捷径特征未被分析**: DPO绕过显式RM训练，其隐式奖励是否同样受捷径特征影响？是否可以对policy模型的表示进行捷径消融以改善DPO？ | P15, P18 | untested assumption | MEDIUM |
| G4 | **缺乏统一的奖励捷径特征基准**: 当前研究分散处理长度偏置、格式偏置、谄媚等个别问题，缺乏包含多种捷径类型的统一评测基准 | P01, P07, P18, P20 | missing diagnostic | HIGH |
| G5 | **消融后对齐性能的保持/恢复策略不清**: 概念消融可能同时移除有用信息（P22质疑），奖励模型消融后的性能保持/恢复策略缺乏研究 | P22, P09 | untested assumption | MEDIUM |
| G6 | **多种偏置的交互效应缺乏系统研究**: 长度偏置、谄媚、格式偏好等捷径特征之间的交互（如消除一种是否加剧另一种）未被系统探究 | P05, P20, P21 | untested assumption | MEDIUM |
| G7 | **训练时消融 vs 推理时消融的效率和效果缺乏对比**: SteerRM在推理时抑制SAE特征，PRISM在训练时学习不变核，但两种范式未被直接比较 | P01, P04, P09 | resolution opportunity | MEDIUM |
| G8 | **因果特征分解与表示工程工具的结合**: 因果方法（P08）识别的非因果因子可以指导LEACE/PaCE的消融目标，但这一连接尚未建立 | P08, P09, P10, P23 | cross-domain transfer | MEDIUM |

## 轨迹分析

未执行完整轨迹追踪（trajectory tracing）。基于现有论文集观察：

**新兴方向信号**:
- SAE 作为 RM 可解释性和干预的核心工具正快速发展（P04, P06, P07 均为2025-2026年）
- 因果方法在奖励建模中的应用正从理论走向实践（P08, P23）
- "发现→干预"的自动化pipeline是明确趋势（P07→P04/P05）

**关键研究群体**:
- Dacheng Tao 团队（InfoRM, 偏置分析）：从信息论切入RM鲁棒性
- GraySwanAI/Representation Engineering 社区：Circuit Breakers, RepE
- EleutherAI（LEACE）：概念消融理论
- 清华/北大系（SteerRM, Bias Fitting）：SAE应用于RM

## 参考文献

1. [P01] Ye, Zheng, Zhang. "Rectifying Shortcut Behaviors in Preference-based Reward Learning." NeurIPS 2025. arXiv:2510.19050
2. [P02] Miao et al. "InfoRM: Mitigating Reward Hacking in RLHF via Information-Theoretic Reward Modeling." arXiv:2402.09345 / 2510.13694
3. [P03] Fu et al. "Reward Shaping to Mitigate Reward Hacking in RLHF." arXiv:2502.18770
4. [P04] Sun et al. "SteerRM: Debiasing Reward Models via Sparse Autoencoders." arXiv:2603.12795 (Mar 2026)
5. [P05] Fein et al. "One Bias After Another: Mechanistic Reward Shaping and Persistent Biases in Language Reward Models." arXiv:2603.03291 (Feb 2026)
6. [P06] "Interpretable Reward Model via Sparse Autoencoder (SARM)." arXiv:2508.08746
7. [P07] "Automatically Finding Reward Model Biases." arXiv:2602.15222 (Feb 2026)
8. [P08] Yang et al. "Factored Causal Representation Learning for Robust Reward Modeling in RLHF." arXiv:2601.21350 (Jan 2026)
9. [P09] Belrose et al. "LEACE: Perfect Linear Concept Erasure in Closed Form." ICML 2024. arXiv:2306.03819
10. [P10] Luo et al. "PaCE: Parsimonious Concept Engineering for Large Language Models." NeurIPS 2024. arXiv:2406.04331
11. [P11] Gur-Arieh et al. "PISCES: Precise In-Parameter Concept Erasure." arXiv:2505.22586
12. [P12] Zou et al. "Improving Alignment and Robustness with Circuit Breakers." NeurIPS 2024. arXiv:2406.04313
13. [P13] "Exploring and Addressing Reward Confusion in Offline Preference Learning." arXiv:2407.16025
14. [P14] Knox et al. "Causal Confusion and Reward Misidentification in Preference-Based Reward Learning." NeurIPS 2022. arXiv:2204.06601
15. [P15] "Scaling Laws for Reward Model Overoptimization in Direct Alignment Algorithms." NeurIPS 2024. arXiv:2406.02900
16. [P16] Coste et al. "Reward Model Ensembles Help Mitigate Overoptimization." arXiv:2310.02743
17. [P17] Moskovitz et al. "Confronting Reward Model Overoptimization with Constrained RLHF." NeurIPS 2023. arXiv:2310.04373
18. [P18] Shuieh et al. "Assessing Robustness to Spurious Correlations in Post-Training Language Models." arXiv:2505.05704
19. [P19] Wang et al. "ArmoRM: Interpretable Preferences via Multi-Objective Reward Modeling and Mixture-of-Experts." arXiv:2406.12845
20. [P20] "Bias Fitting to Mitigate Length Bias of Reward Model in RLHF." arXiv:2505.12843
21. [P21] "How RLHF Amplifies Sycophancy." arXiv:2602.01002 (Feb 2026)
22. [P22] "Does Representation Intervention Really Identify Desired Concepts and Elicit Alignment?" arXiv:2505.18672
23. [P23] "Beyond Reward Hacking: Causal Rewards for Large Language Model Alignment." arXiv:2501.09620
24. [P24] "RRM: Robust Reward Model Training Mitigates Reward Hacking." ICLR 2025. arXiv:2409.13156
25. [P25] Qiu et al. "Complexity Matters: Dynamics of Feature Learning in the Presence of Spurious Correlations." arXiv:2403.03375
