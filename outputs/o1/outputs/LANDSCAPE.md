# Literature Landscape: 评测器的不确定性建模与风险控制（Uncertainty-aware LLM Evaluation）

**日期**: 2026-03-19
**论文数量**: 28
**数据来源**: Web (arXiv, Semantic Scholar, Google Scholar, ACL Anthology, OpenReview)

## 摘要总结

LLM-as-a-Judge 已成为大语言模型评测的主流范式，但评测器自身的不确定性——包括过度自信、偏差、不一致性——严重制约了其在高风险场景下的可靠部署。近两年（2024-2026），该领域呈现三条清晰的研究主线：(1) **不确定性量化方法**：从黑盒 token 概率分析到白盒线性探针，再到 Conformal Prediction 提供分布无关的区间保证；(2) **统计纠偏与风险控制**：借助 Prediction-Powered Inference (PPI) 和假设检验框架，在少量人工标注下矫正 LLM 评分偏差并控制 Type-I 错误率；(3) **选择性评测与弃权机制**：通过置信度估计实现"信任或上报"的级联决策，在保证人类一致性的同时最大化评测覆盖率。

该领域正从"LLM 评分能否替代人类"的初步验证阶段，加速迈向"如何量化并控制评测风险"的成熟阶段。Conformal Prediction 和 PPI 等统计工具的引入为评测器不确定性提供了严格的理论保证，但多个重要缺口仍待填补：多轮/生成式评测的不确定性传播、评测器集成的最优聚合、以及面向特定领域的风险控制适配等。

## 论文列表

| ID | 论文 | 作者 | 年份 | 会议/期刊 | 核心方法 | 关键结果 | 相关度 | 来源 |
|----|------|------|------|-----------|---------|---------|--------|------|
| P01 | Analyzing Uncertainty of LLM-as-a-Judge: Interval Evaluations with Conformal Prediction | Sheng, Liu, He, Zhao, Kang | 2025 | EMNLP 2025 | Conformal prediction + 序数边界调整 | 提供有效覆盖保证的预测区间，中点评分低偏差替代 | 核心 | web |
| P02 | Black-box Uncertainty Quantification Method for LLM-as-a-Judge | Wagner, Desmond, Nair et al. | 2024 | arXiv | Token 概率混淆矩阵 → 高/低不确定性标签 | 不确定性与评测准确率强相关 | 核心 | web |
| P03 | Trust or Escalate: LLM Judges with Provable Guarantees for Human Agreement | Rechberger et al. | 2025 | ICLR 2025 (Oral) | Simulated Annotators 置信度估计 + 级联选择性评测 | 保证 80% 人类一致性，覆盖率 ~80%，使用 Mistral-7B | 核心 | web |
| P04 | Noisy but Valid: Robust Statistical Evaluation of LLMs with Imperfect Judges | Feng et al. | 2026 | ICLR 2026 | TPR/FPR 建模 + 方差校正假设检验 | 有限样本 Type-I 错误控制保证 | 核心 | web |
| P05 | Efficient Inference for Noisy LLM-as-a-Judge Evaluation | Chen et al. | 2026 | arXiv | 测量误差模型 + PPI 校正 | 纠偏残差校准，少量人工标注可行 | 核心 | web |
| P06 | How to Correctly Report LLM-as-a-Judge Evaluations | Anonymous | 2025 | arXiv | 灵敏度/特异度校正框架 | Plug-in 纠偏 + 统计推断不确定性量化 | 核心 | web |
| P07 | SCOPE: Selective Conformal Optimized Pairwise LLM Judging | Anonymous | 2026 | arXiv | Conformal risk control + 偏差中性不确定性估计器 | α=0.10 下风险保证满足，覆盖率 0.89-0.98 | 核心 | web |
| P08 | Calibrating LLM Judges: Linear Probes for Fast and Reliable Uncertainty Estimation | Radharapu et al. (Meta) | 2025 | arXiv | 线性探针 + Brier score loss 训练 | 校准优于现有方法，~10x 计算节省 | 核心 | web |
| P09 | Overconfidence in LLM-as-a-Judge: Diagnosis and Confidence-Driven Solution | Tian, Han et al. | 2025 | arXiv | TH-Score 指标 + LLM-as-a-Fuser 集成框架 | +47.14% 准确率，-53.73% ECE (JudgeBench) | 核心 | web |
| P10 | Diagnosing the Reliability of LLM-as-a-Judge via Item Response Theory | Anonymous | 2026 | arXiv | IRT-GRM 模型诊断评测器可靠性 | 区分内在一致性 vs 人类对齐两个维度 | 高 | web |
| P11 | Judge Reliability Harness: Stress Testing the Reliability of LLM Judges | Dev et al. (RAND) | 2026 | arXiv | 标签翻转/格式/改写/冗余偏差的系统测试 | 没有评测器在所有 benchmark 上一致可靠 | 高 | web |
| P12 | Conformal Risk Control | Angelopoulos, Bates, Fisch, Lei, Schuster | 2022 | ICLR 2024 | 泛化 split conformal → 控制任意单调损失期望 | 紧至 O(1/n)，支持分布偏移和对抗风险 | 基础 | web |
| P13 | Conformal Prediction for Natural Language Processing: A Survey | Campos, Farinhas, Zerva, Figueiredo, Martins | 2024 | TACL | NLP 中 conformal prediction 方法综述 | 系统梳理保证、应用与未来方向 | 高 | web |
| P14 | PRECISE: Reducing the Bias of LLM Evaluations Using Prediction-Powered Ranking Estimation | Divekar, Majumder | 2026 | AAAI 2026 (IAAI) | PPI + 稀疏 K-hot 向量 + rank 分解 | 100 条人工标注即可纠偏 Precision@K | 核心 | web |
| P15 | Generalised Probabilistic Modelling and Improved Uncertainty Estimation in Comparative LLM-as-a-judge | Fathullah et al. | 2025 | UAI 2025 | 广义 Bradley-Terry + Product-of-Experts | 减少 ~50% 所需比较次数 | 高 | web |
| P16 | Can LLM be a Personalized Judge? | Dong, Hu, Collier | 2024 | arXiv | 语言化不确定性估计 + 个性化评测 | 高置信样本一致性 >80% | 中 | web |
| P17 | Systematic Evaluation of LLM-as-a-Judge in LLM Alignment Tasks | Wei, He, Xia et al. | 2024 | arXiv | 可解释评测指标 + 内部一致性分析 | Prompt 模板显著影响评测器性能 | 中 | web |
| P18 | Can You Trust LLM Judgments? Reliability of LLM-as-a-Judge | Anonymous | 2024 | arXiv | 可靠性 vs 置信度 vs 校准 区分框架 | 三者相互关联但独立 | 中 | web |
| P19 | Do LLMs Estimate Uncertainty Well | Anonymous | 2025 | ICLR 2025 | LLM 不确定性估计的系统评估 | LLM 能在多种任务上合理估计不确定性 | 高 | web |
| P20 | Bayesian Evaluation of Large Language Model Behavior | Anonymous | 2025 | arXiv | Bayesian 框架 + 序贯实验设计 | 更高效的评测资源分配 | 高 | web |
| P21 | A Survey on Uncertainty Quantification of Large Language Models | Multiple | 2025 | ACM Computing Surveys | UQ 方法全面综述 | 分类法 + 开放挑战 + 未来方向 | 基础 | web |
| P22 | Uncertainty-Aware Machine Translation Evaluation | Glushkova, Zerva et al. | 2023 | ACL | MT 评测中的不确定性建模 | 评测指标自身的不确定性量化先驱工作 | 中 | web |
| P23 | A Survey on LLM-as-a-Judge | Multiple | 2024 | arXiv | LLM 评测方法全面综述 | 系统梳理偏差、一致性、可靠性问题 | 基础 | web |
| P24 | Conformal Prediction for Risk-Controlled Medical Entity Extraction | Anonymous | 2026 | arXiv | Risk-controlling prediction sets + FDR 保证 | 自动适应过度/不足自信两种情况 | 中 | web |
| P25 | TECP: Token-Entropy Conformal Prediction for LLMs | Anonymous | 2025 | MDPI Mathematics | Token 熵 → Conformal 量化 + 可证明错误控制 | 可靠覆盖 + 紧凑预测集 | 中 | web |
| P26 | Know Your Limits: A Survey of Abstention in Large Language Models | Wen et al. | 2025 | TACL | LLM 弃权机制综述 | 从查询/模型/价值观三维度系统分析 | 中 | web |
| P27 | Who can we trust? LLM-as-a-jury for Comparative Assessment | Anonymous | 2026 | arXiv | 多 Judge 陪审团 + Judge-aware 聚合 | 优于平均聚合的可靠性建模 | 高 | web |
| P28 | A Judge-Aware Ranking Framework for Evaluating LLMs without Ground Truth | Anonymous | 2026 | arXiv | Bradley-Terry + Judge 区分度参数 | 无监督校准 + 联合推断排名和 Judge 可靠性 | 高 | web |

## 主题分析

### 主题 1：Conformal Prediction 在 LLM 评测中的应用
**状态**: active（活跃）
**主导方法**: Split conformal prediction + 序数调整，扩展到 pairwise 评测和风险控制
**论文**: P01, P07, P12, P13, P24, P25

Conformal Prediction (CP) 为 LLM 评测提供了**分布无关、有限样本**的不确定性保证，是当前最具理论吸引力的工具之一。P01 (Sheng et al., EMNLP 2025) 首次将 CP 用于 LLM-as-a-Judge 的评分区间构建，设计了序数边界调整以处理离散评分任务，实验表明其预测区间具有有效覆盖保证。P07 (SCOPE, 2026) 进一步将 conformal risk control 扩展到 pairwise 评测场景，结合偏差中性不确定性估计器，在 α=0.10 约束下达到 0.89-0.98 的覆盖率。

基础工作 P12 (Angelopoulos et al., ICLR 2024) 建立了 Conformal Risk Control 的通用框架，将 split conformal prediction 推广到任意单调损失函数的期望控制。P13 (TACL 2024) 综述了 CP 在 NLP 中的应用，指出其在评测领域的巨大潜力。P24 展示了 risk-controlling prediction sets 在医学实体抽取中的 FDR 控制，P25 提出基于 token 熵的 conformal 方法。

**共识**: CP 能提供严格的统计保证，是不确定性量化的"黄金标准"。
**争议/开放问题**: CP 的覆盖保证是边际的（marginal），对条件覆盖（conditional coverage）的保证较弱；在生成式任务（非评分/分类）中的应用仍然困难。

### 主题 2：LLM Judge 的不确定性量化方法
**状态**: active（活跃）
**主导方法**: 从 token 概率、隐状态探针到语言化置信度和集成方法
**论文**: P02, P08, P09, P16, P19, P20

该主题关注如何**测量** LLM Judge 的不确定性。P02 (Wagner et al., 2024) 提出黑盒方法，通过 token 概率构建混淆矩阵导出不确定性标签。P08 (Radharapu et al., Meta, 2025) 走白盒路线，在 Judge 隐状态上训练线性探针，用 Brier score loss 获得校准的不确定性估计，计算开销仅为多次采样方法的 ~1/10。

P09 (Tian et al., 2025) 深入诊断了 LLM Judge 的**过度自信**现象，提出 TH-Score 指标量化置信度-准确率对齐度，并通过 LLM-as-a-Fuser 集成多 Judge 判断来改善校准。P16 探索了语言化不确定性估计在个性化评测中的应用，P19 系统评估了 LLM 自身的不确定性估计能力，P20 提出了 Bayesian 评测框架和序贯实验设计。

**共识**: LLM Judge 存在系统性过度自信；token 概率是黑盒 UQ 的主要信号源。
**争议**: 白盒方法（P08）需要模型内部访问，限制了对闭源 API 的适用性；语言化置信度（P16）与实际校准之间的关系仍不稳定。

### 主题 3：统计纠偏与带噪评测的推断框架
**状态**: active（活跃，快速发展）
**主导方法**: Prediction-Powered Inference (PPI)、测量误差模型、假设检验
**论文**: P04, P05, P06, P14, P29

这一主题将 LLM Judge 视为**有噪声的标注器**，利用少量人工标注来校准偏差并提供统计推断保证。P04 (ICLR 2026) 是该方向的标志性工作，建立了带噪评测的假设检验框架，通过估计 Judge 的 TPR/FPR 构建方差校正检验统计量，保证有限样本 Type-I 错误控制。P05 结合测量误差模型和 PPI 校正残差，P06 提出基于灵敏度/特异度的 plug-in 纠偏方法。

P14 (PRECISE, AAAI 2026) 将 PPI 扩展到排名评测，通过稀疏 K-hot 向量和 rank 分解使 PPI 在大规模排名场景下可计算，仅需 100 条人工标注即可纠偏 Precision@K。

**共识**: LLM Judge 的系统性偏差可以通过统计方法矫正；PPI 框架在最优效率下提供渐近正态性和置信区间。
**争议**: 校准集大小与偏差估计精度之间的权衡尚未充分研究；当 Judge 偏差随输入变化时（异质误差），现有方法的有效性存疑。

### 主题 4：选择性评测与弃权机制
**状态**: active（活跃）
**主导方法**: 置信度阈值 + 级联评测 + 弃权理论
**论文**: P03, P07, P26

当 Judge 不确定时，不应强行给出评分，而应**弃权或上报**。P03 (Trust or Escalate, ICLR 2025 Oral) 是该方向的代表作，提出 Simulated Annotators 置信度估计方法和级联选择性评测框架，保证在指定的人类一致性水平下最大化覆盖率。P07 (SCOPE) 从 conformal risk control 角度实现选择性 pairwise 评测。P26 综述了 LLM 弃权机制。

**共识**: 选择性评测是提升评测可靠性的实用策略；弃权是正当的评测输出。
**开放问题**: 何时弃权、弃权后的处理策略（人工接管 vs 更强模型 vs 集成）仍需系统研究。

### 主题 5：Judge 可靠性诊断与度量
**状态**: active（活跃）
**主导方法**: IRT 模型、stress test 框架、概率排名模型
**论文**: P10, P11, P15, P17, P18, P23, P27, P28

从"评测器评测"的角度系统诊断 Judge 可靠性。P10 引入 Item Response Theory (IRT) 诊断框架，区分内在一致性和人类对齐两个维度。P11 (Judge Reliability Harness, RAND) 构建了系统化的 stress test 套件，包括标签翻转、格式变化、改写、冗余偏差等测试，发现没有 Judge 在所有 benchmark 上一致可靠。

P15 (UAI 2025) 提出广义 Bradley-Terry 概率模型和改进的不确定性估计方法，将所需比较次数减少 ~50%。P27 和 P28 探索 Judge-aware 的聚合方法，联合推断排名和 Judge 可靠性。

**共识**: 现有评测器在鲁棒性上存在严重不足；需要超越简单一致性指标的可靠性度量。
**争议**: IRT 模型的适用假设是否在 LLM 评测场景下成立；可靠性诊断的计算成本与实用性之间的权衡。

### 主题 6：LLM 不确定性估计基础理论
**状态**: mature（成熟，作为下游应用的基础）
**主导方法**: 综述与理论框架
**论文**: P19, P21, P22, P26

P21 (ACM Computing Surveys) 提供了 LLM 不确定性量化的全面分类法和研究路线图。P19 (ICLR 2025) 系统评估了 LLM 自身估计不确定性的能力。P22 是 MT 评测不确定性建模的先驱工作，将不确定性量化引入自动评测指标。这些工作为上述应用主题提供了理论基础。

## Gap Identification Matrix

| Gap ID | Gap 描述 | 证据论文 | Gap 类型 | 置信度 |
|--------|---------|----------|----------|--------|
| G1 | **评测器不确定性的条件覆盖保证缺失**: 现有 CP 方法（P01, P07）提供的是边际覆盖保证，对于特定子群（如特定领域、特定难度的样本），覆盖率可能严重不足。条件覆盖（conditional coverage）在 LLM 评测中尚未被系统研究。 | P01, P07, P12, P13 | untested assumption | HIGH |
| G2 | **多轮/对话评测中的不确定性传播未被建模**: 现有方法聚焦于单次评分的不确定性，但多轮对话评测中，前轮评分的不确定性如何影响后续轮次的判断完全未被研究。 | P01, P02, P09, P23 | overlooked formulation | HIGH |
| G3 | **异质性偏差下的统计纠偏**: P04, P05 假设 Judge 的 TPR/FPR 在所有输入上相同（同质误差），但实际中 Judge 偏差随输入难度、领域、风格等因素变化。输入依赖（input-dependent）的偏差校正方法缺失。 | P04, P05, P06, P14 | untested assumption | HIGH |
| G4 | **评测器集成的最优聚合理论缺失**: P09 使用 Fuser 集成、P15 使用 PoE、P27 使用 jury，但缺乏关于多 Judge 聚合的最优统计理论——何时集成优于单一 Judge？最优权重如何分配？集成的不确定性如何量化？ | P09, P15, P27, P28 | missing diagnostic | MEDIUM |
| G5 | **Conformal Prediction 在生成式评测中的应用空白**: P01 和 P07 处理评分/排序任务，但对于开放式文本生成质量评测（如摘要、创意写作），如何构造有意义的 conformal 预测集仍然未知。 | P01, P07, P13, P25 | scaling frontier | MEDIUM |
| G6 | **不确定性感知的评测成本-质量权衡框架缺失**: P03 的级联评测和 P20 的 Bayesian 序贯设计分别触及成本优化，但缺乏将不确定性量化与评测预算约束统一的决策理论框架——在有限预算下如何最优分配人工标注和 LLM 评测。 | P03, P05, P14, P20 | overlooked formulation | MEDIUM |
| G7 | **领域特定的风险控制适配缺失**: P24 在医学领域展示了 risk-controlling sets，但 LLM 评测中特定高风险领域（如法律、金融、安全）的风险控制阈值和损失函数设计未被系统研究。 | P12, P24, P04 | cross-domain transfer | MEDIUM |
| G8 | **评测器校准的在线/持续学习**: 现有校准方法（P06, P08）是静态的——在校准集上一次性完成。但评测器性能可能随模型更新、prompt 变化等动态变化，需要在线更新校准参数的方法。 | P06, P08, P11 | overlooked formulation | MEDIUM |
| G9 | **评测器不确定性的可解释性不足**: 现有方法输出不确定性分数/区间，但不解释不确定性的来源（语义歧义？评测标准模糊？Judge 能力不足？）。将不确定性归因到具体因素可指导评测改进。 | P02, P08, P10, P18 | missing diagnostic | MEDIUM |
| G10 | **Pairwise 评测与 Pointwise 评测的不确定性统一框架缺失**: P01 处理 pointwise 评分区间，P07 处理 pairwise 选择性评测，P15 处理概率排名，但缺乏统一不同评测范式下不确定性建模的通用框架。 | P01, P07, P15, P28 | overlooked formulation | LOW |

## Trajectory Analysis

未执行轨迹追踪（Trajectory tracing was not performed）。可通过 `-- trace: true` 启用。

## 参考文献

1. Sheng H, Liu X, He H, Zhao J, Kang J. "Analyzing Uncertainty of LLM-as-a-Judge: Interval Evaluations with Conformal Prediction." EMNLP 2025. arXiv:2509.18658
2. Wagner N, Desmond M, Nair R, et al. "Black-box Uncertainty Quantification Method for LLM-as-a-Judge." arXiv:2410.11594, 2024.
3. Rechberger et al. "Trust or Escalate: LLM Judges with Provable Guarantees for Human Agreement." ICLR 2025 (Oral). arXiv:2407.18370
4. Feng et al. "Noisy but Valid: Robust Statistical Evaluation of LLMs with Imperfect Judges." ICLR 2026. arXiv:2601.20913
5. Chen et al. "Efficient Inference for Noisy LLM-as-a-Judge Evaluation." arXiv:2601.05420, 2026.
6. Anonymous. "How to Correctly Report LLM-as-a-Judge Evaluations." arXiv:2511.21140, 2025.
7. Anonymous. "SCOPE: Selective Conformal Optimized Pairwise LLM Judging." arXiv:2602.13110, 2026.
8. Radharapu B et al. "Calibrating LLM Judges: Linear Probes for Fast and Reliable Uncertainty Estimation." arXiv:2512.22245, 2025.
9. Tian, Han et al. "Overconfidence in LLM-as-a-Judge: Diagnosis and Confidence-Driven Solution." arXiv:2508.06225, 2025.
10. Anonymous. "Diagnosing the Reliability of LLM-as-a-Judge via Item Response Theory." arXiv:2602.00521, 2026.
11. Dev S et al. "Judge Reliability Harness: Stress Testing the Reliability of LLM Judges." RAND, arXiv:2603.05399, 2026.
12. Angelopoulos AN, Bates S, Fisch A, Lei L, Schuster T. "Conformal Risk Control." ICLR 2024. arXiv:2208.02814
13. Campos M, Farinhas A, Zerva C, Figueiredo MAT, Martins AFT. "Conformal Prediction for Natural Language Processing: A Survey." TACL, 12:1497-1516, 2024.
14. Divekar A, Majumder A. "PRECISE: Reducing the Bias of LLM Evaluations Using Prediction-Powered Ranking Estimation." AAAI 2026 (IAAI). arXiv:2601.18777
15. Fathullah et al. "Generalised Probabilistic Modelling and Improved Uncertainty Estimation in Comparative LLM-as-a-judge." UAI 2025. PMLR 286:1266-1288.
16. Dong YR, Hu T, Collier N. "Can LLM be a Personalized Judge?" arXiv:2406.11657, 2024.
17. Wei H, He S, Xia T, et al. "Systematic Evaluation of LLM-as-a-Judge in LLM Alignment Tasks." arXiv:2408.13006, 2024.
18. Anonymous. "Can You Trust LLM Judgments? Reliability of LLM-as-a-Judge." arXiv:2412.12509, 2024.
19. Anonymous. "Do LLMs Estimate Uncertainty Well." ICLR 2025.
20. Anonymous. "Bayesian Evaluation of Large Language Model Behavior." arXiv:2511.10661, 2025.
21. Multiple authors. "A Survey on Uncertainty Quantification of Large Language Models." ACM Computing Surveys, 2025.
22. Glushkova, Zerva et al. "Uncertainty-Aware Machine Translation Evaluation." ACL 2023.
23. Multiple authors. "A Survey on LLM-as-a-Judge." arXiv:2411.15594, 2024.
24. Anonymous. "Conformal Prediction for Risk-Controlled Medical Entity Extraction Across Clinical Domains." arXiv:2603.00924, 2026.
25. Anonymous. "TECP: Token-Entropy Conformal Prediction for LLMs." MDPI Mathematics 13(20):3351, 2025.
26. Wen B et al. "Know Your Limits: A Survey of Abstention in Large Language Models." TACL, 2025.
27. Anonymous. "Who can we trust? LLM-as-a-jury for Comparative Assessment." arXiv:2602.16610, 2026.
28. Anonymous. "A Judge-Aware Ranking Framework for Evaluating Large Language Models without Ground Truth." arXiv:2601.21817, 2026.
