# Literature Landscape: Shift-Aware Selective Conformal Prediction

**Date**: 2026-03-20
**Papers analyzed**: 25
**Sources**: web (arXiv, Semantic Scholar, Google Scholar, OpenReview, Nature)

## Executive Summary

Conformal prediction (CP) 作为一种分布无关的不确定性量化框架，近年来在两个方向上取得了显著进展：**分布偏移下的覆盖保证**和**选择性预测/拒判机制**。然而，这两条研究线几乎是平行发展的，交叉极少。

在分布偏移方向，从 Tibshirani 等人的加权 CP（NeurIPS 2019）到 Barber 等人的超越可交换性框架（AoS 2023），再到近期使用 Wasserstein 距离（ICLR 2025）和 Lévy-Prokhorov 集（2025）刻画覆盖缺口的工作，理论工具已经相当成熟。在选择性预测方向，从 Geifman & El-Yaniv 的 selective classification（2017/2019）到 SCOP（2023）、SCRC（2025）和 OnlineSCI（2025），conformal 方法与拒判选项的结合也日趋完善。

但**关键空白在于**：当分布发生偏移时，如何利用 conformal 框架同时做出"预测还是拒判"的逐实例决策，并保持有限样本的统计保证？现有工作要么假设可交换性做选择性预测，要么处理偏移但对所有样本一视同仁。这个交叉点正是本研究方向的核心机会。

## Paper Table

| ID | Paper | Authors | Year | Venue | Method | Key Result | Relevance | Source |
|----|-------|---------|------|-------|--------|------------|-----------|--------|
| P01 | Conformal Prediction Under Covariate Shift | Tibshirani, Barber, Candès, Ramdas | 2019 | NeurIPS | 重要性加权 CP | 已知似然比时可保证覆盖率 | 基础：加权 CP 的奠基工作 | web |
| P02 | Conformal Prediction Beyond Exchangeability | Barber, Candès, Ramdas, Tibshirani | 2023 | AoS | 加权分位数 + 非对称算法 | 超越可交换性的覆盖保证 | 基础：非可交换 CP 的核心框架 | web |
| P03 | Non-exchangeable CP with Optimal Transport | Correia, Louizos | 2025 | NeurIPS | OT 重新加权 + 无标签数据 | Wasserstein 上界 + 无标签场景 | 核心：OT 视角处理偏移 | web |
| P04 | Wasserstein-Regularized CP under General Distribution Shift | Xu et al. | 2025 | ICLR | 重要性加权 + 表示学习 | 覆盖缺口降至 3.2%，集合缩小 37% | 核心：Wasserstein 界 + 协变量/概念偏移分离 | web |
| P05 | CP under Lévy-Prokhorov Distribution Shifts | Aolaritei et al. | 2025 | Preprint | LP 模糊集 + 评分函数传播 | 高维偏移→一维偏移的精确量化 | 核心：鲁棒 CP 的理论工具 | web |
| P06 | Coverage Guarantees for Pseudo-Calibrated CP under Distribution Shift | (authors TBD) | 2026 | Preprint | 伪校准 + 松弛参数 | 目标覆盖的下界 via Wasserstein + 源损失 | 核心：偏移下覆盖的新界 | web |
| P07 | Doubly Robust Calibration of Prediction Sets under Covariate Shift | Yang, Kuchibhotla, Tchetgen Tchetgen | 2022 | Preprint | 高效影响函数 + DR 估计 | 倾向得分或条件分布之一正确即可保证覆盖 | 重要：双重鲁棒方法 | web |
| P08 | Selective Conformal Risk Control | Xu, Guo, Wei | 2025 | Preprint | 两阶段风险控制 (SCRC-T, SCRC-I) | 同时保证选择覆盖和条件风险 | 核心：统一 CP + 选择性分类 | web |
| P09 | Selective Conformal Inference with FCR Control | Bao, Huo, Ren, Zou | 2023 | Biometrika (2024) | SCOP: 条件经验分布 | 精确控制 FCR，比 BY 方法更窄的区间 | 核心：选择性 conformal 推断 | web |
| P10 | Online Selective Conformal Inference | Humbert, Gazin, Heller, Roquain | 2025 | Preprint | OnlineSCI 算法 | 对抗环境下控制选择时的 IER | 核心：在线选择性 CP | web |
| P11 | Classification with Reject Option via CP | Szabadváry et al. | 2025 | Preprint / J. | CP 单例预测→拒判 | 有限样本错误率保证 | 重要：CP 拒判的理论基础 | web |
| P12 | Conformal Selective Prediction with Cost-Aware Deferral | (clinical team) | 2026 | Sci. Reports | 分层 CP + 重要性加权 + 成本感知延迟 | 偏移下错误降低 46.7-49.6% | 重要：临床应用中的偏移+拒判 | web |
| P13 | Adaptive Coverage Policies in Conformal Prediction | Gauthier, Bach, Jordan | 2025 | Preprint | e-values + 数据依赖覆盖水平 | 逐实例自适应覆盖策略 | 重要：自适应覆盖的理论基础 | web |
| P14 | Selective Classification for Deep Neural Networks | Geifman, El-Yaniv | 2017 | NeurIPS | 置信度阈值 + 风险-覆盖保证 | DNN 的选择性分类理论 | 基础：深度选择性预测 | web |
| P15 | SelectiveNet | Geifman, El-Yaniv | 2019 | ICML | 端到端选择网络 | 改进的风险-覆盖权衡 | 基础：可学习的拒判 | web |
| P16 | Learn then Test | Angelopoulos, Bates et al. | 2025 | AoAS | 多重假设检验 + 风险控制 | 一般化校准框架 | 重要：风险控制的通用工具 | web |
| P17 | Conformal Risk Control | Angelopoulos, Bates et al. | 2022→2025 | Preprint→J. | 一般化损失函数的 conformal 控制 | 超越集合覆盖的风险控制 | 重要：推广的 CP 框架 | web |
| P18 | Testable Learning with Distribution Shift | Klivans, Stavropoulos, Vasilyan | 2024 | COLT | TDS 框架：检验→学习/拒绝 | 无需测试分布假设的可证明学习 | 相关：全局拒绝 vs 逐实例拒判 | web |
| P19 | Learning Neural Networks with Distribution Shift | Chandrasekaran et al. | 2025 | Preprint | TDS + 核方法 | 首个神经网络 TDS 学习 | 相关：TDS 扩展 | web |
| P20 | Model-free Selective Inference under Covariate Shift | Jin et al. | 2023 | Preprint | 加权 conformal p-values | 有限样本 FDR 控制 | 核心：协变量偏移下的选择性推断 | web |
| P21 | Conformal Predictive Systems Under Covariate Shift | Jonkers et al. | 2024 | Preprint | WCPS: 加权 CPS | 偏移下的校准预测分布 | 相关：CPS 的偏移扩展 | web |
| P22 | Localized Conformal Prediction | Guan | 2021 | Preprint | 局部化 + 自适应构造 | 局部覆盖保证 | 相关：局部自适应 CP | web |
| P23 | Explicit Abstention Knobs for VQA | Ortiz | 2025→2026 | Preprint | 置信度阈值 + 偏移下拒判 | 分布内光滑的风险-覆盖曲线 | 相关：VLM 中的偏移感知拒判 | web |
| P24 | Selective Omniprediction and Fair Abstention | Casacuberta et al. | 2025 | NeurIPS | 多损失最优拒判 | 同时满足边际和组条件覆盖 | 相关：公平拒判 | web |
| P25 | Learning Conformal Abstention Policies | Lee et al. | 2025 | Preprint | RL + conformal abstention | 自适应阈值优于静态方法 | 相关：可学习的 conformal 拒判 | web |

## Thematic Analysis

### Theme 1: 分布偏移下的 Conformal Prediction
**Status**: active
**Dominant approach**: 重要性加权 (importance weighting) + 距离度量界 (Wasserstein/LP/TV)
**Papers**: P01, P02, P03, P04, P05, P06, P07, P21

这是最成熟也最活跃的研究主题。从 Tibshirani 等人 (P01) 提出加权 CP 处理协变量偏移开始，Barber 等人 (P02) 将框架推广到超越可交换性。近两年的进展集中在两个方面：(1) 更精细的覆盖缺口刻画——WR-CP (P04) 使用 Wasserstein 距离分离协变量偏移和概念偏移的影响，LP 方法 (P05) 将高维偏移降维到一维精确量化；(2) 减少对标签的依赖——OT-CP (P03) 利用无标签测试数据构建辅助分布。

**关键共识**: 偏移下的覆盖保证需要对偏移程度进行某种形式的量化（似然比、Wasserstein 距离等）。

**核心争论**: 当似然比未知或估计不准时，覆盖保证退化的程度如何控制？双重鲁棒方法 (P07) 和 pseudo-calibration (P06) 提供了不同的答案。

### Theme 2: 选择性预测与 Conformal 拒判
**Status**: active
**Dominant approach**: 基于 conformal 集合大小/得分的拒判规则 + FCR/FDR 控制
**Papers**: P08, P09, P10, P11, P14, P15, P20, P24, P25

从经典的 Chow reject option 到 Geifman & El-Yaniv (P14, P15) 的深度选择性分类，再到 conformal 方法的引入，选择性预测已形成成熟的研究体系。SCRC (P08) 统一了 conformal 预测和选择性分类的两阶段框架，SCOP (P09) 解决了选择后推断的 FCR 控制，OnlineSCI (P10) 将框架扩展到在线场景。

**关键共识**: 用 conformal 集合大小作为拒判信号是自然且有效的——集合过大意味着不确定性高，应该拒判。

**核心空白**: 几乎所有选择性 CP 工作都假设可交换性。一旦分布偏移，conformal 集合本身的有效性就受到质疑，基于其大小的拒判规则也随之失效。

### Theme 3: 广义 Conformal 风险控制
**Status**: mature → active
**Dominant approach**: 多重假设检验 + 风险函数最小化
**Papers**: P13, P16, P17, P22

Learn then Test (P16) 和 Conformal Risk Control (P17) 将 conformal 方法从集合覆盖推广到一般风险控制。Gauthier 等人 (P13) 进一步引入 e-values 实现逐实例自适应覆盖。这些通用框架为"偏移感知的选择性预测"提供了潜在的理论工具，但尚未被直接应用于该场景。

### Theme 4: 分布偏移检测与可检验学习
**Status**: emerging
**Dominant approach**: TDS 框架：统计检验→学习/拒绝全局
**Papers**: P18, P19

TDS 框架 (P18) 提出了一种新范式：学习器可以在检测到分布偏移时拒绝整个测试分布。但这是**全局拒绝**，不是逐实例的选择性预测。将 TDS 的思想与 conformal 的逐实例保证结合，是一个未被探索的方向。

### Theme 5: 分布偏移 × 选择性 Conformal (核心交叉)
**Status**: emerging（仅 2-3 篇直接相关）
**Papers**: P12, P10 (部分), P20 (部分)

**这是最关键的主题**。直接同时处理分布偏移和选择性 conformal 预测的工作极少：
- P12 (临床分流) 是应用导向的，使用重要性加权 CP + 成本感知延迟，但缺乏严格的理论框架。
- P10 (OnlineSCI) 处理非可交换性但关注在线设置，未明确刻画偏移。
- P20 (加权 conformal p-values) 处理协变量偏移下的选择性推断但聚焦 FDR 控制。

没有任何现有工作完整地回答：**在给定偏移度量下，最优的逐实例拒判策略是什么？其覆盖保证如何？拒判率与残余覆盖之间的 Pareto 前沿如何刻画？**

## Gap Identification Matrix

| Gap ID | Gap Description | Evidence (papers) | Gap Type | Confidence |
|--------|----------------|-------------------|----------|------------|
| G1 | **偏移下逐实例最优拒判策略缺失**：现有 selective CP (P08, P09, P11) 假设可交换性；偏移 CP (P01-P07) 对所有样本一视同仁。无工作给出偏移下"预测 vs 拒判"的最优逐实例决策规则及有限样本保证。 | P01, P02, P08, P09, P04 | overlooked formulation | HIGH |
| G2 | **覆盖缺口 → 最优拒判率的理论联系缺失**：Wasserstein/LP 界 (P04, P05) 量化了覆盖退化，但未将其转化为"需要拒判多少样本才能恢复目标覆盖"的定量关系。 | P04, P05, P08 | overlooked formulation | HIGH |
| G3 | **Conformal 得分本身作为偏移检测器未被充分利用**：现有方法要么全局检测偏移 (P18)，要么用外部似然比加权 (P01)。用 conformal 得分分布的变化来同时检测偏移和指导逐实例拒判是一个未探索的方向。 | P02, P18, P13 | cross-domain transfer | HIGH |
| G4 | **权重估计误差对选择性覆盖的影响未知**：加权 CP 依赖似然比估计，双重鲁棒方法 (P07) 减轻了部分风险，但在选择性设置下权重误差如何传播到选择覆盖和 FCR 缺乏分析。 | P01, P07, P09, P20 | untested assumption | MEDIUM |
| G5 | **TDS 全局拒绝 → Conformal 逐实例拒判的桥梁缺失**：TDS (P18) 是全有全无的，conformal 是逐实例的。将 TDS 的可检验性思想降级到逐实例粒度，同时保留计算效率保证，是理论上的空白。 | P18, P19, P08 | cross-domain transfer | MEDIUM |
| G6 | **在线选择性 CP 缺乏显式偏移刻画**：OnlineSCI (P10) 在对抗环境下工作但不区分偏移类型/程度；偏移感知的在线选择性 conformal 方法是空白。 | P10, P03, P04 | resolution opportunity | MEDIUM |
| G7 | **自适应覆盖策略 (P13) 未与偏移检测结合**：e-value 方法 (P13) 允许数据依赖的覆盖水平但假设可交换性，将其与偏移量化结合可能产生"偏移越大→覆盖要求越高→更多拒判"的自适应框架。 | P13, P04, P05 | cross-domain transfer | MEDIUM |
| G8 | **缺乏在偏移下 risk-coverage 曲线的理论刻画**：Geifman (P14) 刻画了 i.i.d. 下的 risk-coverage tradeoff，但在偏移下这条曲线如何变形、是否可以通过选择性 conformal 恢复接近 i.i.d. 的曲线，缺乏理论分析。 | P14, P11, P04 | missing diagnostic | MEDIUM |

## Trajectory Analysis

未执行轨迹追踪 (Trajectory tracing was not performed)。但从论文时间线可观察到：
- **Angelopoulos & Bates** 群组正从基础 CP 走向一般化风险控制和自适应策略
- **Barber, Candès, Ramdas, Tibshirani** 群组持续推动非可交换/偏移 CP 的理论前沿
- **Ren, Zou** 群组（中国）在选择性 conformal 推断方向活跃
- **Bach, Jordan** 群组（法国/Berkeley）引入 e-values 做自适应 CP
- 2025-2026 年有明显的汇聚趋势：偏移 CP 和选择性 CP 开始交叉（P12, P10）

## References

1. Tibshirani, R.J., Barber, R.F., Candès, E.J., Ramdas, A. (2019). Conformal Prediction Under Covariate Shift. NeurIPS 2019. arXiv:1904.06019
2. Barber, R.F., Candès, E.J., Ramdas, A., Tibshirani, R.J. (2023). Conformal Prediction Beyond Exchangeability. Annals of Statistics, 51(2), 816-845.
3. Correia, A.H.C., Louizos, C. (2025). Non-exchangeable Conformal Prediction with Optimal Transport. NeurIPS 2025. arXiv:2507.10425
4. Xu, R. et al. (2025). Wasserstein-Regularized Conformal Prediction under General Distribution Shift. ICLR 2025. arXiv:2501.13430
5. Aolaritei, L. et al. (2025). Conformal Prediction under Lévy-Prokhorov Distribution Shifts. arXiv:2502.14105
6. (2026). Coverage Guarantees for Pseudo-Calibrated Conformal Prediction under Distribution Shift. arXiv:2602.14913
7. Yang, Y., Kuchibhotla, A.K., Tchetgen Tchetgen, E. (2022). Doubly Robust Calibration of Prediction Sets under Covariate Shift. arXiv:2203.01761
8. Xu, Y., Guo, W., Wei, Z. (2025). Selective Conformal Risk Control. arXiv:2512.12844
9. Bao, Y., Huo, Y., Ren, H., Zou, C. (2023→2024). Selective Conformal Inference with False Coverage-Statement Rate Control. Biometrika.
10. Humbert, P., Gazin, U., Heller, R., Roquain, E. (2025). Online Selective Conformal Inference. arXiv:2508.10336
11. Szabadváry, J.H. et al. (2025). Classification with Reject Option: Distribution-free Error Guarantees via Conformal Prediction. arXiv:2506.21802
12. (2026). Conformal Selective Prediction with Cost-Aware Deferral for Safe Clinical Triage under Distribution Shift. Scientific Reports.
13. Gauthier, E., Bach, F., Jordan, M.I. (2025). Adaptive Coverage Policies in Conformal Prediction. arXiv:2510.04318
14. Geifman, Y., El-Yaniv, R. (2017). Selective Classification for Deep Neural Networks. NeurIPS 2017. arXiv:1705.08500
15. Geifman, Y., El-Yaniv, R. (2019). SelectiveNet: A Deep Neural Network with an Integrated Reject Option. ICML 2019.
16. Angelopoulos, A.N., Bates, S. et al. (2025). Learn then Test: Calibrating Predictive Algorithms to Achieve Risk Control. Annals of Applied Statistics.
17. Angelopoulos, A.N., Bates, S. et al. (2022→2025). Conformal Risk Control. arXiv:2208.02814
18. Klivans, A., Stavropoulos, K., Vasilyan, A. (2024). Testable Learning with Distribution Shift. COLT 2024.
19. Chandrasekaran, G. et al. (2025). Learning Neural Networks with Distribution Shift. arXiv:2502.16021
20. Jin, Y. et al. (2023). Model-free Selective Inference under Covariate Shift via Weighted Conformal P-values. arXiv:2307.09291
21. Jonkers, J. et al. (2024). Conformal Predictive Systems Under Covariate Shift. arXiv:2404.15018
22. Guan, L. (2021). Localized Conformal Prediction. arXiv:2106.08460
23. Ortiz, J. (2025→2026). Explicit Abstention Knobs for Predictable Reliability in VQA. arXiv:2601.00138
24. Casacuberta, S. et al. (2025). Selective Omniprediction and Fair Abstention. NeurIPS 2025.
25. Lee, M. et al. (2025). Learning Conformal Abstention Policies. arXiv:2502.06884
