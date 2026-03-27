# Literature Landscape: 固定评测预算下非传递 LLM 评测器的极小极大赛制设计

**Date**: 2026-03-20
**Papers analyzed**: 25
**Sources**: web (arXiv, Semantic Scholar, Google Scholar, OpenReview, ACL Anthology)

## Executive Summary

本研究方向位于 **LLM-as-Judge 评测实践** 与 **噪声成对比较排序理论** 的交叉地带。当前 LLM 评测（如 Chatbot Arena、AlpacaEval）普遍采用成对比较 + Bradley-Terry (BT) 模型聚合的范式，但近期研究（2024-2025）已充分揭示 LLM judge 存在严重的 **系统偏差**（位置偏差、长度偏差）和 **非传递性**（A>B>C>A 循环），这违反了 BT 模型的基本假设。与此同时，统计学习理论领域在噪声成对比较的极小极大排序恢复方面已建立了完整的理论体系（Mao et al. 2018, Shah & Wainwright 2018），但这些理论通常假设比较器无系统偏差且满足弱随机传递性。

**关键断裂带**：LLM 评测实践社区已积累大量偏差与不一致性的实证证据，但缺乏严格的理论框架来指导赛制设计；排序理论社区已有极小极大最优的排序恢复算法，但其噪声模型与 LLM judge 的实际行为（系统偏差 + 非传递循环）不匹配。在固定评测预算约束下，什么赛制（round-robin、Swiss、knockout 或混合）和什么聚合器（BT、Copeland、谱方法）能最稳地恢复真实排序，目前尚无理论解答。

## Paper Table

| ID | Paper | Authors | Year | Venue | Method | Key Result | Relevance | Source |
|----|-------|---------|------|-------|--------|------------|-----------|--------|
| P01 | Investigating Non-Transitivity in LLM-as-a-Judge | (multiple) | 2025 | ICML 2025 (Spotlight) | 实证分析 + round-robin + BT | AlpacaEval 上发现显著非传递性；round-robin+BT 将 Spearman 相关从 95.0% 提升至 96.4% | **核心论文** — 直接研究 LLM judge 非传递性 | web |
| P02 | LLM-RankFusion: Mitigating Intrinsic Inconsistency in LLM-based Ranking | (multiple) | 2024 | NeurIPS 2024 | ICL 去偏 + 校准 + 多排序器聚合 | 识别 order inconsistency 和 transitive inconsistency 两类不一致性 | **核心论文** — 提出非传递不一致性的缓解方案 | web |
| P03 | Judging the Judges: A Systematic Study of Position Bias in LLM-as-a-Judge | (multiple) | 2024 | AACL-IJCNLP 2025 | 系统性实验 | 15 个 LLM judge × 22 任务 × 150K 评测，量化位置偏差 | 位置偏差的系统实证证据 | web |
| P04 | Chatbot Arena: An Open Platform for Evaluating LLMs by Human Preference | Chiang et al. | 2024 | ICML 2024 | Elo/BT 聚合人类偏好 | 建立最大规模 LLM 评测平台 | 评测基础设施，BT 模型的标准应用 | web |
| P05 | A Statistical Framework for Ranking LLM-Based Chatbots | Ameli, Zhuang, Stoica, Mahoney | 2025 | ICLR 2025 | 含平局的因子化 BT + 协方差建模 | 改进 BT 模型处理平局和模型间相关性 | 直接改进 LLM 排名统计框架 | web |
| P06 | The Leaderboard Illusion | Singh, Nan, Wang | 2025 | NeurIPS 2025 | 审计分析 | 揭示 Chatbot Arena 的私有测试偏差、数据不平衡 | 现有评测系统的系统性缺陷 | web |
| P07 | Ranking Unraveled: Recipes for LLM Rankings in Head-to-Head AI Combat | Daynauth et al. | 2025 | ACL 2025 | Elo/BT/Glicko/Markov Chain 对比 | 系统比较不同排名算法的鲁棒性和准确性 | **核心论文** — 直接比较不同聚合器 | web |
| P08 | Length-Controlled AlpacaEval: A Simple Way to Debias Automatic Evaluators | Dubois et al. | 2024 | COLM 2024 | GLM 回归去偏 | 长度偏差去偏后 Spearman 相关从 0.94 提升至 0.98 | 单一偏差（长度）的去偏方法 | web |
| P09 | A Survey on LLM-as-a-Judge | (multiple) | 2024 | arXiv preprint | 综述 | 系统梳理 LLM-as-Judge 的方法、偏差、应用 | 领域全景综述 | web |
| P10 | Minimax Rates and Efficient Algorithms for Noisy Sorting | Mao, Weed, Rigollet | 2018 | ALT 2018 | 多阶段排序算法 | 建立 noisy sorting 模型的极小极大速率 | **理论基础** — 极小极大排序理论 | web |
| P11 | Simple, Robust and Optimal Ranking from Pairwise Comparisons | Shah, Wainwright | 2018 | JMLR 2018 | Copeland counting | 非参数极小极大最优 top-k 恢复，无需 BTL 假设 | **理论基础** — 非参数鲁棒排名 | web |
| P12 | Active Ranking from Pairwise Comparisons and when Parametric Assumptions Don't Help | Heckel, Shah, Ramchandran, Wainwright | 2019 | Annals of Statistics | 序贯 Copeland + 置信区间 | 自适应排名最优至对数因子；参数假设仅带来对数增益 | **理论基础** — 主动排名与预算效率 | web |
| P13 | Rank Centrality: Ranking from Pairwise Comparisons | Negahban, Oh, Shah | 2017 | Operations Research | 随机游走/谱方法 | 在 BTL 模型下近阶最优样本复杂度 | 谱方法排名理论 | web |
| P14 | Spectral MLE: Top-K Rank Aggregation from Pairwise Comparisons | Chen, Suh | 2015 | ICML 2015 | SpectralMLE | BTL 下 top-K 的最优样本复杂度 | top-K 恢复理论 | web |
| P15 | Active Top-K Ranking from Noisy Comparisons | Mohajer, Suh | 2017 | ICML 2017 | 主动 top-K | 主动采样相比被动采样有乘法级增益 | 主动采样排名 | web |
| P16 | The Efficacy of Tournament Designs | Sziklai, Biró, Csató | 2022 | Computers & OR | 仿真比较 | Swiss 赛制在恢复真实排名方面最优 | **核心论文** — 赛制效率比较 | web |
| P17 | Improving Ranking Quality and Fairness in Swiss-System Chess Tournaments | (multiple) | 2022 | EC 2022 | 改进 Swiss 配对规则 | 提升 Swiss 赛制的排名质量和公平性 | Swiss 赛制改进 | web |
| P18 | Fair Pairs: Fairness-Aware Ranking Recovery from Pairwise Comparisons | Ahnert, Ferrara, Wagner | 2024 | arXiv preprint | 公平性感知 PageRank + GNNRank | 群体条件下的公平排名恢复 | 偏差感知排名恢复 | web |
| P19 | Most Swiss-system tournaments are unfair: Evidence from chess | Csató | 2024 | arXiv preprint | 国际象棋数据实证 | Swiss 赛制存在系统性不公平 | Swiss 赛制的局限性 | web |
| P20 | Justice or Prejudice? Quantifying Biases in LLM-as-a-Judge | (multiple) | 2024 | arXiv preprint | 多偏差量化 | GPT-4o 相关性波动可达 0.2 | LLM judge 偏差目录 | web |
| P21 | Measuring the Inconsistency of Large Language Models in Preferential Ranking | (multiple) | 2024 | ACL 2024 Workshop | 序理论形式化 | LLMs 不满足传递性、反对称性等基本序性质 | 不一致性形式化 | web |
| P22 | Adaptive Paired Comparison Design | Jensen, Upton | 2003 | J. of Stat. Planning & Inference | Bayesian 最优设计 | KL 散度最大化配对策略 | 自适应赛制理论基础 | web |
| P23 | Optimal Full Ranking from Pairwise Comparisons | Chen, Zhang | 2022 | Annals of Statistics | 分治 + 局部 MLE | BTL 下全排序的极小极大速率（Kendall tau） | 全排序极小极大理论 | web |
| P24 | Sharp Minimax Bounds with Topology Dependence | Gao, Lu, Ma, Zhou | 2017 | JMLR | 理论分析 | 比较图拓扑对极小极大速率的影响 | 赛制拓扑与信息论下界 | web |
| P25 | Re-evaluating Automatic LLM System Ranking | (multiple) | 2025 | NAACL 2025 Findings | 自动排名方法再评估 | 自动 LLM 排名方法的可靠性分析 | LLM 评测可靠性 | web |

## Thematic Analysis

### Theme 1: LLM-as-Judge 偏差与不一致性
**Status**: active
**Dominant approach**: 实证发现偏差 → 提出去偏/缓解方法
**Papers**: P01, P02, P03, P06, P08, P09, P20, P21

这是当前最活跃的研究方向。2024-2025 年大量工作揭示了 LLM judge 的各类偏差：位置偏差（P03, P20）、长度偏差（P08）、非传递性（P01, P02, P21）、以及更广泛的评分不稳定性（P06, P20）。P01 是该方向的最新突破，作为 ICML 2025 Spotlight 论文首次系统研究了非传递性问题，发现 round-robin + BT 优于简单 baseline 比较。P02 在信息检索场景下发现了类似的非传递不一致性。然而，现有工作主要停留在 **实证观察 + 启发式修补** 层面，缺乏统一的理论框架。各类偏差（位置、长度、非传递）被独立研究，尚无工作将它们统一建模为 "带系统偏差的非传递比较器"。

**关键共识**：LLM judge 存在严重且系统性的偏差和不一致性，不能简单当作 "噪声但无偏" 的比较器。
**核心争论**：BT 模型是否仍是合适的聚合框架？P01 认为 round-robin+BT 仍可行（只要赛制合理），但 P02 和 P21 暗示需要超越 BT 的方法。

### Theme 2: LLM 评测排名系统与聚合方法
**Status**: active
**Dominant approach**: BT/Elo 模型 + 各种扩展
**Papers**: P04, P05, P07, P25

Chatbot Arena（P04）确立了 "人类成对偏好 + BT/Elo 聚合" 的评测范式。P05 通过引入平局因子和协方差建模改进了统计框架。P07 系统比较了 Elo、BT、Glicko、Markov Chain 四种聚合器的鲁棒性。P06 则从审计视角揭示了 Chatbot Arena 在数据采集层面的系统偏差（私有测试、采样不平衡）。

**关键发现**：不同聚合器在不同条件下表现差异显著（P07），但目前缺乏在 **固定预算** 约束下的最优性分析。现有工作假设比较数据是 "给定的"（被动观测），而非 "可设计的"（主动选择比较对）。

### Theme 3: 噪声成对比较的极小极大排序理论
**Status**: mature
**Dominant approach**: 信息论下界 + 匹配算法
**Papers**: P10, P11, P12, P23, P24

这是最成熟的理论分支。P10 建立了 noisy sorting 模型的极小极大速率；P11 给出了非参数（无 BTL 假设）的 Copeland 计数算法并证明其极小极大最优；P12 扩展到主动/序贯设置，证明参数假设仅带来对数级增益；P23 给出了 BTL 下全排序的极小极大速率（Kendall tau 距离）；P24 分析了比较图拓扑对极小极大速率的影响。

**核心结论**：排序恢复的样本复杂度已被精确刻画，且非参数方法（如 Copeland）几乎与参数方法一样好（P12 的 "参数假设无用" 结论）。但这些理论通常假设 **弱随机传递性 (WST)** 和 **无系统偏差**，这与 LLM judge 的实际行为不符。

### Theme 4: 谱方法与参数化排名恢复
**Status**: mature
**Dominant approach**: 谱方法 + MLE
**Papers**: P13, P14, P15

P13 提出 Rank Centrality（随机游走谱方法），P14 提出 SpectralMLE 用于 top-K 恢复，P15 展示主动采样在 top-K 恢复中的乘法级增益。这些方法在 BTL 参数模型下有优雅的理论保证，但当 BTL 假设被违反时（如存在非传递循环），理论保证可能失效。

### Theme 5: 赛制设计与效率
**Status**: active (跨领域迁移机会)
**Dominant approach**: 仿真比较 + 运筹优化
**Papers**: P16, P17, P19, P22

P16 通过大规模仿真发现 **Swiss 赛制在恢复真实排名方面最优**，优于 knockout 和 round-robin。P17 改进了 Swiss 的配对规则以提升公平性。P19 却发现 Swiss 赛制存在系统性不公平（先手优势）。P22 提出自适应配对的 Bayesian 最优设计。这些工作主要来自体育科学和运筹学领域，**尚未与 LLM 评测场景结合**。

**关键发现**：Swiss 赛制经验上最优（P16），但缺乏极小极大理论保障；且当比较器本身有系统偏差时，Swiss 的配对规则（基于当前胜负记录）可能放大偏差。

### Theme 6: 公平性与偏差感知排名恢复
**Status**: emerging
**Dominant approach**: 公平性约束下的排名恢复
**Papers**: P18

P18 是新兴方向，研究当成对比较本身存在群体偏差时的排名恢复。与 LLM judge 场景的联系在于：LLM judge 的偏差可以视为一种 "系统偏差"，但 P18 关注的是社会公平性偏差而非评测偏差。

## Gap Identification Matrix

| Gap ID | Gap Description | Evidence (papers) | Gap Type | Confidence |
|--------|----------------|-------------------|----------|------------|
| G1 | **LLM judge 非传递性缺乏理论刻画**：P01 和 P02 实证发现了 LLM judge 的非传递循环，但没有形式化模型描述循环的强度、频率和结构。不清楚非传递性是 "轻微违反 WST" 还是 "根本性违反"，这直接影响理论工具的选择。 | P01, P02, P21 | untested assumption | HIGH |
| G2 | **固定预算下 LLM 评测的最优赛制设计完全空白**：赛制设计文献（P16, P17）和 LLM 评测文献（P04, P07）互不引用。没有工作研究 "给定 N 个模型和 B 次 LLM judge 调用的预算，什么赛制最小化排序恢复误差"。 | P16, P04, P07, P12 | cross-domain transfer | HIGH |
| G3 | **带系统偏差的非参数排名恢复缺乏理论**：P11 的 Copeland 方法和 P12 的主动排名都假设比较器无系统偏差（虽然不假设参数形式）。但 LLM judge 有已知的位置偏差和长度偏差，现有理论无法处理。 | P11, P12, P03, P08 | overlooked formulation | HIGH |
| G4 | **自适应配对选择未应用于 LLM 评测**：P12 和 P15 证明主动采样有显著增益，P22 提出了 Bayesian 最优配对设计，但 Chatbot Arena（P04）仍使用随机/均匀配对。将主动排名理论应用于 LLM 评测场景可能大幅提升预算效率。 | P12, P15, P22, P04 | cross-domain transfer | HIGH |
| G5 | **非传递比较下的极小极大最优聚合器未知**：P10 和 P23 的极小极大理论假设 WST 或 BTL，P11 的 Copeland 方法虽然非参数但仍假设 WST。当 WST 被违反（存在真正的循环）时，极小极大最优的排名恢复方法是什么？ | P10, P11, P23 | overlooked formulation | HIGH |
| G6 | **Swiss 赛制缺乏极小极大理论分析**：P16 通过仿真发现 Swiss 最优，但没有理论证明。Swiss 在什么噪声模型下是极小极大最优的？与最优主动排名算法（P12）的关系是什么？ | P16, P12, P24 | missing diagnostic | MEDIUM |
| G7 | **多偏差联合建模缺失**：位置偏差（P03）、长度偏差（P08）、非传递性（P01）被独立研究。LLM judge 同时存在这些偏差，需要统一模型刻画 "带多类系统偏差的非传递比较器"。 | P03, P08, P01, P20 | overlooked formulation | MEDIUM |
| G8 | **比较图拓扑与 LLM 评测效率的联系未建立**：P24 分析了拓扑对极小极大速率的影响，但未与实际赛制（round-robin=完全图, Swiss=自适应稀疏图, knockout=树）对应。将拓扑理论映射到赛制选择是一个直接可做的理论工作。 | P24, P16, P04 | cross-domain transfer | MEDIUM |
| G9 | **缺少针对 LLM judge 特性的标准诊断工具**：如何在评测开始前快速估计 LLM judge 的非传递性程度和系统偏差结构，以自适应选择赛制？目前无标准方法。 | P01, P21 | missing diagnostic | MEDIUM |
| G10 | **Chatbot Arena 的预算分配可能远非最优**：P06 揭示了严重的采样不平衡，P12 证明主动采样有乘法级增益。但无人量化 Chatbot Arena 当前策略与信息论最优策略之间的效率差距。 | P06, P12, P04 | scaling frontier | MEDIUM |

## Trajectory Analysis

基于搜索结果的趋势分析（非完整轨迹追踪）：

**趋势 1: LLM 评测从 "能用就行" 走向 "理论保障"**
2024 年以前，LLM 评测主要关注实用性（Chatbot Arena, AlpacaEval）。2024-2025 年，大量工作开始审视这些系统的统计可靠性（P05, P06, P07），暗示社区对理论基础的需求正在增长。

**趋势 2: 非传递性从边缘话题变为核心问题**
P01 被选为 ICML 2025 Spotlight，标志着非传递性问题获得了主流关注。预计 2025-2026 年会有更多理论和实证工作跟进。

**趋势 3: 赛制设计文献开始关注 AI 应用**
P16-P19 表明赛制设计领域正在活跃，且 P19 对 Swiss 赛制公平性的质疑为新赛制设计打开了空间。

## References

1. [P01] "Investigating Non-Transitivity in LLM-as-a-Judge", ICML 2025 Spotlight. arXiv:2502.14074
2. [P02] "LLM-RankFusion: Mitigating Intrinsic Inconsistency in LLM-based Ranking", NeurIPS 2024. arXiv:2406.00231
3. [P03] "Judging the Judges: A Systematic Study of Position Bias in LLM-as-a-Judge", AACL-IJCNLP 2025. arXiv:2406.07791
4. [P04] "Chatbot Arena: An Open Platform for Evaluating LLMs by Human Preference", ICML 2024. arXiv:2403.04132
5. [P05] "A Statistical Framework for Ranking LLM-Based Chatbots", ICLR 2025. arXiv:2412.18407
6. [P06] "The Leaderboard Illusion", NeurIPS 2025. arXiv:2504.20879
7. [P07] "Ranking Unraveled: Recipes for LLM Rankings in Head-to-Head AI Combat", ACL 2025. arXiv:2411.14483
8. [P08] "Length-Controlled AlpacaEval: A Simple Way to Debias Automatic Evaluators", COLM 2024. arXiv:2404.04475
9. [P09] "A Survey on LLM-as-a-Judge", arXiv preprint 2024. arXiv:2411.15594
10. [P10] "Minimax Rates and Efficient Algorithms for Noisy Sorting", ALT 2018. arXiv:1710.10388
11. [P11] "Simple, Robust and Optimal Ranking from Pairwise Comparisons", JMLR 2018. arXiv:1512.08949
12. [P12] "Active Ranking from Pairwise Comparisons and when Parametric Assumptions Don't Help", Annals of Statistics 2019. arXiv:1606.08842
13. [P13] "Rank Centrality: Ranking from Pairwise Comparisons", Operations Research 2017. arXiv:1209.1688
14. [P14] "Spectral MLE: Top-K Rank Aggregation from Pairwise Comparisons", ICML 2015.
15. [P15] "Active Top-K Ranking from Noisy Comparisons", ICML 2017.
16. [P16] "The Efficacy of Tournament Designs", Computers & Operations Research 2022. arXiv:2103.06023
17. [P17] "Improving Ranking Quality and Fairness in Swiss-System Chess Tournaments", EC 2022. arXiv:2112.10522
18. [P18] "Fair Pairs: Fairness-Aware Ranking Recovery from Pairwise Comparisons", arXiv preprint 2024. arXiv:2408.13034
19. [P19] "Most Swiss-system tournaments are unfair: Evidence from chess", arXiv preprint 2024. arXiv:2410.19333
20. [P20] "Justice or Prejudice? Quantifying Biases in LLM-as-a-Judge", arXiv preprint 2024.
21. [P21] "Measuring the Inconsistency of Large Language Models in Preferential Ranking", ACL 2024 Workshop.
22. [P22] "Adaptive Paired Comparison Design", J. of Stat. Planning & Inference 2003.
23. [P23] "Optimal Full Ranking from Pairwise Comparisons", Annals of Statistics 2022.
24. [P24] "Sharp Minimax Bounds with Topology Dependence", JMLR 2017.
25. [P25] "Re-evaluating Automatic LLM System Ranking", NAACL 2025 Findings.
