# 文献景观图: Final-Layer-Only Test-Time Calibration

**日期**: 2026-03-20
**分析论文数**: 24
**数据来源**: web (arXiv, Semantic Scholar, Google Scholar)

## 摘要总结

Test-time calibration（测试时校准）是一个活跃的研究领域，位于后验校准（post-hoc calibration）和测试时自适应（test-time adaptation, TTA）的交汇处。当前研究主要沿两条路线推进：一是以 temperature scaling 为核心的后验校准方法族，已从单一全局参数发展到多域、自适应、实例级变体；二是测试时自适应方法，通过在推理阶段调整模型参数来应对分布偏移。

然而，**"只动最后一层"的测试时校准**仍是一个显著的研究空白。现有 TTA 方法多调整 BatchNorm 层或全模型参数，现有 post-hoc 校准方法多需目标域标注数据。贝叶斯最后一层方法（VBLL、LLEB）提供了优雅的不确定性估计框架，但尚未被显式连接到测试时分布偏移场景。此外，该领域缺乏将在线学习理论（如 regret bounds）与校准问题结合的理论框架，这为理论密集型的 ICML 论文提供了极佳机会。

关键趋势：(1) 从全局温度标量向实例自适应温度的演进；(2) 无监督/无标注校准方法的兴起；(3) 贝叶斯最后一层作为轻量级不确定性估计手段的崛起；(4) 理论基础（proper scoring rules、PAC-Bayes bounds）的逐步完善。

## 论文列表

| ID | 论文 | 作者 | 年份 | 会议 | 方法 | 关键结果 | 相关性 | 来源 |
|----|------|------|------|------|------|----------|--------|------|
| P01 | On Calibration of Modern Neural Networks | Guo et al. | 2017 | ICML | Temperature Scaling | 单参数 TS 即可显著降低 ECE | 奠基性工作，TS 是所有后续方法的基线 | web |
| P02 | Robust Calibration with Multi-domain Temperature Scaling | Yu, Bates, Ma, Jordan | 2022 | NeurIPS | Multi-domain TS | 利用多域异质性提升 OOD 校准，理论证明可降低 OOD 风险上界 | 直接相关：多域 TS 理论框架 | web |
| P03 | Parameterized Temperature Scaling (PTS) | Tomani, Cremers, Buettner | 2021 | preprint | 神经网络参数化实例级温度 | 在保持精度前提下一致性优于 TS | 高度相关：实例级温度预测 | web |
| P04 | Post-hoc Uncertainty Calibration for Domain Drift | Tomani et al. | 2021 | preprint | 验证集扰动 + post-hoc 校准 | 标准 post-hoc 方法在域偏移下严重过自信 | 直接相关：揭示域偏移下校准退化 | web |
| P05 | Consistency-Guided Temperature Scaling (CTS) | Liang et al. | 2024 | AAAI | 风格/内容一致性引导 TS | 无需目标域数据，仅用源域即可改善 OOD 校准 | 高度相关：无标注 OOD 校准 | web |
| P06 | Unsupervised Temperature Scaling (UTS) | (OpenReview) | 2019 | workshop | 加权 NLL 无监督损失 | 无需标注即可在测试分布上校准 | 核心相关：无标注测试时校准先驱 | web |
| P07 | Variational Bayesian Last Layers (VBLL) | Harrison, Willes, Snoek | 2024 | ICLR | 变分贝叶斯最后一层 | 无采样单次前向传播，改善校准与 OOD 检测 | 核心相关：轻量最后一层不确定性 | web |
| P08 | Last Layer Empirical Bayes (LLEB) | Villecroze et al. | 2025 | ICLR workshop | Normalizing flow 作为最后层先验 | 在 BNN 和集成之间插值，ECE 表现有竞争力 | 高度相关：最后一层贝叶斯方法 | web |
| P09 | GETS: Ensemble Temperature Scaling | Zhuang et al. | 2025 | ICLR (Spotlight) | Graph MoE 架构做节点级温度 | ECE 降低 ≥25%（GNN 场景） | 中等相关：MoE 思路可迁移但限于图 | web |
| P10 | Post-hoc Calibration by g-Layers | Rahimi et al. | 2020 | preprint | 在基础网络上添加 g 层 | 理论证明 post-hoc 添加层可恢复校准 | 核心相关：最后层 post-hoc 校准理论基础 | web |
| P11 | DATS: Distance-Aware Temperature Scaling | (arXiv) | 2025 | preprint | 基于样本距离的自适应温度 | Class-incremental learning 场景校准改善 | 中等相关：距离感知温度自适应 | web |
| P12 | Improving Calibration by Relating Focal Loss, TS, and Properness | (arXiv) | 2024 | ECAI | Focal Calibration + TS 统一框架 | 揭示 focal loss → 温度变换 → proper loss 分解 | 高度相关：校准理论基础 | web |
| P13 | Probability Bounding via Box-Constrained Softmax | Atarashi et al. | 2025 | preprint | BCSoftmax 限制概率上下界 | O(K log K) 算法，理论保证 | 中等相关：softmax 层新 post-hoc 方法 | web |
| P14 | Comprehensive Survey on TTA | Liang, He, Tan | 2023 | IJCV | 综述 400+ TTA 方法 | TTA 分类法：模型/推理/归一化/样本/提示 | 参考文献：TTA 全景 | web |
| P15 | In-Place Test-Time Training | (ICLR 2026) | 2026 | ICLR | MLP 最后投影矩阵作为快权重 | Drop-in 设计，无需架构修改 | 高度相关：最后层测试时训练 | web |
| P16 | Efficient Test-Time Scaling via Self-Calibration | (arXiv) | 2025 | preprint | Self-Consistency 蒸馏到模型自身 | 单次前向即可估计置信度 | 中等相关：自校准效率方法 | web |
| P17 | Uncertainty-Calibrated Test-Time Model Adaptation (EATA-C) | (arXiv) | 2024 | preprint | 仅更新 BN 仿射参数 + min-max 熵正则 | 抗遗忘同时校准 | 高度相关：TTA + 校准联合 | web |
| P18 | PETSA: Parameter-Efficient Test-Time Adaptation | Medeiros et al. | 2025 | preprint | 低秩适配器 + 动态门控 | 更少参数达到更好适配 | 中等相关：参数高效 TTA | web |
| P19 | Coverage Guarantees for Pseudo-Calibrated Conformal Prediction | (arXiv) | 2026 | preprint | Wasserstein 度量偏移 + 膨胀 conformal 阈值 | 保证偏移下目标覆盖率下界 | 中等相关：conformal 校准理论 | web |
| P20 | Understanding Linear Probing then Fine-tuning | (NeurIPS 2024) | 2024 | NeurIPS | LP→FT 范式分析 | LP 阶段线性头范数增大导致校准退化，TS 可修正 | 高度相关：最后层训练与校准关系 | web |
| P21 | Calibration in Deep Learning: A Survey | Wang | 2023 | preprint | 综述校准方法 | 全面覆盖 post-hoc、train-time、evaluation 方法 | 参考文献：校准方法全景 | web |
| P22 | Meta-Cal: Well-controlled Post-hoc Calibration | Ma, Blaschko | 2021 | preprint | 基准校准器 + 排序模型 | 高概率校准约束理论保证 | 高度相关：有理论保证的 post-hoc 方法 | web |
| P23 | Scaling of Class-wise Training Losses for Post-hoc Calibration | Jung et al. | 2023 | preprint | 类级 scaling factor 同步训练损失 | 保持精度同时改善校准，对不平衡数据有效 | 中等相关：类级 post-hoc 校准 | web |
| P24 | Calibrating Language Models with Adaptive Temperature Scaling | (EMNLP 2024) | 2024 | EMNLP | LLM 自适应温度 | 显著优于其他 LLM 校准方法 | 低相关但可迁移思路 | web |

## 主题分析

### 主题一：Temperature Scaling 方法族
**状态**: active
**主导方法**: 从单一全局 T 到实例自适应 T(x)
**论文**: P01, P02, P03, P05, P06, P09, P11, P12, P24

Temperature scaling (Guo et al. 2017, P01) 是 post-hoc 校准的基石。单参数模型 z/T 简洁有效，但在分布偏移下退化严重。近年的发展沿三条线：

1. **多域/鲁棒 TS** (P02): Yu et al. 利用多域数据的异质性学习鲁棒温度，并给出 OOD 风险上界理论保证。关键局限：需要多个源域训练数据。
2. **实例自适应 TS** (P03, P05, P09, P11): 用神经网络 (PTS)、风格/内容一致性 (CTS)、MoE (GETS)、距离度量 (DATS) 来为每个样本预测温度。优势是适应性强；劣势是引入额外参数。
3. **无监督 TS** (P06): UTS 用加权 NLL 在无标注测试数据上直接优化温度。唯一的纯无监督方法，但理论基础薄弱。

**共识**: 全局单温度不足以应对偏移。**争议**: 实例自适应温度是否值得额外复杂度？在极轻量场景下如何权衡？

### 主题二：域偏移下的 Post-hoc 校准
**状态**: active
**主导方法**: 验证集扰动、多域学习
**论文**: P02, P04, P05, P06, P19, P22

该主题的核心问题是：标准 post-hoc 校准在域偏移下严重退化（P04 证实）。现有解法包括：

1. **数据增强法** (P04): 在验证集注入扰动模拟偏移。简单但缺乏理论保证偏移覆盖度。
2. **多域泛化法** (P02, P05): 利用多源域学习跨域鲁棒温度。需多域数据。
3. **无监督法** (P06): 利用测试数据自身无监督优化。最符合"仅测试时"场景但理论最弱。
4. **Conformal 方法** (P19): 提供有限样本覆盖保证但不直接给出校准概率。

**关键空白**: 缺乏一个在仅有无标注测试数据、理论有保证、且只动最后一层的统一框架。

### 主题三：贝叶斯最后一层方法
**状态**: emerging
**主导方法**: 变分推断 / 经验贝叶斯
**论文**: P07, P08, P10

VBLL (P07) 提出了确定性变分公式训练贝叶斯最后层，无需采样，单次前向传播，计算开销与标准训练相当。LLEB (P08) 用 normalizing flow 做最后层先验，在 BNN 和集成之间提供连续插值。g-Layers 理论 (P10) 从理论上证明了在基础网络上添加 post-hoc 层可以恢复校准性。

**关键洞察**: 这些方法提供了优雅的不确定性估计，但目前都在训练时设定，**没有被显式应用于测试时自适应场景**。将贝叶斯最后层与在线更新结合是一个未被探索的方向。

### 主题四：测试时自适应 (TTA)
**状态**: active
**主导方法**: BN 层调整、自训练、参数高效适配
**论文**: P14, P15, P17, P18

TTA 综述 (P14) 将方法分为五类：模型、推理、归一化、样本、提示。大多数 TTA 方法调整 BN 统计量或全模型参数。EATA-C (P17) 是少数显式考虑校准的 TTA 方法。In-Place TTT (P15) 创新地只更新 MLP 最后投影矩阵作为"快权重"，是最接近"只动最后层"的 TTA 工作。PETSA (P18) 用低秩适配器实现参数高效 TTA。

**关键空白**: TTA 领域关注的是准确性而非校准性。校准在 TTA 中几乎被视为附带效果而非核心目标。

### 主题五：校准理论基础
**状态**: active
**主导方法**: Proper scoring rules、概率约束、理论保证
**论文**: P10, P12, P13, P19, P22

校准理论近年取得显著进展。P12 揭示了 focal loss → 温度变换 → proper loss 的深刻联系。P10 提供了 post-hoc 层恢复校准的理论证明。P13 引入 box-constrained softmax 提供显式概率边界保证。P22 给出了高概率校准约束。P19 将 conformal prediction 扩展到分布偏移场景。

**关键空白**: 缺乏将在线学习/regret theory 与校准结合的工作——这为理论密集型论文提供了绝佳机会。

### 主题六：LLM/大模型校准
**状态**: emerging
**主导方法**: 自适应温度、校准演化分析
**论文**: P16, P20, P24

LLM 校准是新兴方向。P24 提出 LLM 自适应温度。P20 发现 linear probing → fine-tuning 范式中线性头范数增大导致校准退化。P16 通过 Self-Consistency 蒸馏实现自校准。

**与本课题关系**: 可迁移的思路包括自校准机制和最后层校准分析，但计算假设不同。

## Gap Identification Matrix

| Gap ID | Gap 描述 | 证据论文 | Gap 类型 | 置信度 |
|--------|---------|----------|----------|--------|
| G1 | 不存在"只动最后一层"的测试时校准统一框架：TTA 方法（P14, P17）关注全模型或 BN 层，post-hoc 方法（P01-P06）假设有验证集或多域数据，二者从未在"仅最后层 + 无标注测试数据"设定下被整合 | P01, P06, P14, P17 | overlooked formulation | HIGH |
| G2 | 温度标度的在线/流式更新缺乏理论收敛保证：UTS (P06) 提供了无监督损失但无 regret bound 或收敛速率分析；Multi-domain TS (P02) 有 OOD bound 但假设离线设置 | P02, P06 | untested assumption | HIGH |
| G3 | 贝叶斯最后一层方法（VBLL P07, LLEB P08）从未被连接到测试时分布偏移校准场景：它们仅在训练时 in-distribution 评估，忽略了在线后验更新的自然适配场景 | P07, P08 | cross-domain transfer | HIGH |
| G4 | 校准问题从未被形式化为在线凸优化/regret minimization 问题：尽管校准目标（ECE 最小化等）可以自然表述为在线损失，但目前无此方向的工作 | P02, P12, P22 | overlooked formulation | HIGH |
| G5 | 缺乏专门针对"最后一层校准"的分布偏移基准：现有 TTA 基准（CIFAR-10C, ImageNet-C）评估全模型适应的准确性而非校准性 | P04, P14 | missing diagnostic | MEDIUM |
| G6 | Conformal prediction 的覆盖保证（P19）与温度标度的概率校准（P01）从未被统一：两者都追求"概率可靠"但从不同角度，未被结合 | P01, P13, P19 | resolution opportunity | MEDIUM |
| G7 | 实例自适应温度 T(x) 与贝叶斯后验温度 p(T|x) 的关系从未被形式化：PTS (P03) 用神经网络参数化 T(x)，VBLL (P07) 对最后层做贝叶斯推断，二者数学上可统一但未有工作尝试 | P03, P07 | overlooked formulation | MEDIUM |
| G8 | In-Place TTT (P15) 只更新最后层但目标是准确性而非校准：将其快权重更新机制重新设计为校准目标可产生"测试时校准训练" | P15 | cross-domain transfer | MEDIUM |
| G9 | Focal-TS 分解 (P12) 揭示的训练损失→温度变换联系未被扩展到测试时：理论上可设计测试时 focal calibration map 来替代学习温度 | P12 | scaling frontier | LOW |

## 参考文献

[P01] C. Guo, G. Pleiss, Y. Sun, K. Q. Weinberger. "On Calibration of Modern Neural Networks." ICML 2017. https://arxiv.org/abs/1706.04599

[P02] Y. Yu, S. Bates, Y. Ma, M. I. Jordan. "Robust Calibration with Multi-domain Temperature Scaling." NeurIPS 2022. https://arxiv.org/abs/2206.02757

[P03] C. Tomani, D. Cremers, F. Buettner. "Parameterized Temperature Scaling for Boosting the Expressive Power in Post-Hoc Uncertainty Calibration." 2021. https://arxiv.org/abs/2102.12182

[P04] C. Tomani, S. Gruber, M. E. Erdem, D. Cremers, F. Buettner. "Post-hoc Uncertainty Calibration for Domain Drift Scenarios." 2021. https://arxiv.org/abs/2012.10988

[P05] "Consistency-Guided Temperature Scaling Using Style and Content Information for Out-of-Domain Calibration." AAAI 2024. https://arxiv.org/abs/2402.15019

[P06] "Unsupervised Temperature Scaling: Robust Post-processing Calibration for Domain Shift." OpenReview 2019. https://openreview.net/forum?id=Hyg5TRNtDH

[P07] J. Harrison, J. Willes, J. Snoek. "Variational Bayesian Last Layers." ICLR 2024. https://arxiv.org/abs/2404.11599

[P08] Villecroze et al. "Last Layer Empirical Bayes." ICLR 2025 Workshop. https://arxiv.org/abs/2505.15888

[P09] D. Zhuang et al. "GETS: Ensemble Temperature Scaling for Calibration in Graph Neural Networks." ICLR 2025 Spotlight. https://arxiv.org/abs/2410.09570

[P10] A. Rahimi, T. Mensink, K. Gupta, T. Ajanthan, C. Sminchisescu, R. Hartley. "Post-hoc Calibration of Neural Networks by g-Layers." 2020. https://arxiv.org/abs/2006.12807

[P11] "DATS: Distance-Aware Temperature Scaling for Calibrated Class-Incremental Learning." 2025. https://arxiv.org/abs/2509.21161

[P12] "Improving Calibration by Relating Focal Loss, Temperature Scaling, and Properness." ECAI 2024. https://arxiv.org/abs/2408.11598

[P13] K. Atarashi, S. Oyama, H. Arai, H. Kashima. "Probability Bounding: Post-Hoc Calibration via Box-Constrained Softmax." 2025. https://arxiv.org/abs/2506.10572

[P14] J. Liang, R. He, T. Tan. "A Comprehensive Survey on Test-Time Adaptation under Distribution Shifts." IJCV 2024. https://arxiv.org/abs/2303.15361

[P15] "In-Place Test-Time Training." ICLR 2026. https://openreview.net/pdf?id=dTWfCLSoyl

[P16] "Efficient Test-Time Scaling via Self-Calibration." 2025. https://arxiv.org/abs/2503.00031

[P17] "Uncertainty-Calibrated Test-Time Model Adaptation." 2024. https://arxiv.org/pdf/2403.11491

[P18] H. R. Medeiros et al. "PETSA: Accurate Parameter-Efficient Test-Time Adaptation for Time Series Forecasting." 2025. https://arxiv.org/abs/2506.23424

[P19] "Coverage Guarantees for Pseudo-Calibrated Conformal Prediction under Distribution Shift." 2026. https://arxiv.org/abs/2602.14913

[P20] "Understanding Linear Probing then Fine-tuning." NeurIPS 2024. https://proceedings.neurips.cc/paper_files/paper/2024/file/fcc22e5b7d5d2155d994da22d045f0a6-Paper-Conference.pdf

[P21] C. Wang. "Calibration in Deep Learning: A Survey of the State-of-the-Art." 2023. https://arxiv.org/abs/2308.01222

[P22] X. Ma, M. B. Blaschko. "Meta-Cal: Well-controlled Post-hoc Calibration by Ranking." 2021. https://arxiv.org/abs/2105.04290

[P23] S. Jung, S. Seo, Y. Jeong, J. Choi. "Scaling of Class-wise Training Losses for Post-hoc Calibration." 2023. https://arxiv.org/abs/2306.10989

[P24] "Calibrating Language Models with Adaptive Temperature Scaling." EMNLP 2024. https://arxiv.org/abs/2409.19817
