# 文献景观图：不确定性感知的 LLM-as-a-Judge / 自动评测

**日期**: 2026-03-18
**分析论文数**: 25
**数据来源**: web (arXiv, Semantic Scholar, Google Scholar)

## 摘要综述

LLM-as-a-Judge 已成为自动评测的主流范式，但其**可靠性**问题日益突出：位置偏差、冗长偏差、自我增强偏差、过度自信等系统性缺陷削弱了评测结果的可信度。近两年来，研究社区从三条路径着手解决该问题：(1) **不确定性量化**——利用 conformal prediction、verbalized confidence、token-level 概率等方法为 LLM 评分附加可靠性指标；(2) **选择性评测与升级机制**——当 judge 不确定时选择弃权或升级到更强模型/人类，并提供可证明的人类一致性保证；(3) **Judge 聚合与去偏**——通过 ensemble、judge-aware 排名、IRT 建模等方法缓解单一 judge 的偏差和异质性。

当前领域的核心趋势是：从"accuracy-centric"转向"confidence-driven, risk-aware"的评测体系。Conformal prediction 因其分布无关的统计保证和即插即用的特性，正成为连接不确定性量化与风险控制的关键桥梁。然而，**将不确定性量化深度嵌入 LLM-as-a-Judge 全流程**（从单次评分到多 judge 聚合到下游决策的端到端风险控制）仍是一个显著空白。

---

## 论文表

| ID | 论文 | 作者 | 年份 | 会议/期刊 | 方法 | 核心结果 | 相关度 | 来源 |
|----|------|------|------|-----------|------|----------|--------|------|
| P01 | A Survey on LLM-as-a-Judge | Gu et al. | 2024 | arXiv (preprint, 持续更新) | 综述：LLM-as-a-Judge 系统设计与可靠性 | 全面梳理 bias、一致性、评测方法论 | 核心 | web |
| P02 | LLMs-as-Judges: A Comprehensive Survey on LLM-based Evaluation Methods | — | 2024 | arXiv | 综述：LLM 评测方法分类 | 系统分类评测方法和 meta-evaluation 策略 | 核心 | web |
| P03 | Trust or Escalate: LLM Judges with Provable Guarantees for Human Agreement | — | 2025 | **ICLR 2025 (Oral)** | Simulated Annotators + Cascaded Selective Evaluation + conformal-style 保证 | Mistral-7B 在选择性评测下达到 >80% 人类一致性 (80% 覆盖率) | 核心 | web |
| P04 | Analyzing Uncertainty of LLM-as-a-Judge: Interval Evaluations with Conformal Prediction | Sheng, Liu, He, Zhao, Kang | 2025 | **EMNLP 2025** | Conformal prediction 构建 LLM 评分预测区间 + ordinal boundary adjustment | 有效覆盖保证；区间中点优于原始分数 | 核心 | arXiv |
| P05 | SCOPE: Selective Conformal Optimized Pairwise LLM Judging | Badshah, Emami, Sajjad | 2026 | arXiv (preprint) | Bidirectional Preference Entropy + conformal 选择性判断 | α=0.10 下一致满足风险约束，覆盖率达 0.89-0.98 | 核心 | web |
| P06 | Overconfidence in LLM-as-a-Judge: Diagnosis and Confidence-Driven Solution | Tian et al. | 2025 | arXiv (preprint) | TH-Score (校准度量) + LLM-as-a-Fuser (ensemble) | JudgeBench 上 +47.14% accuracy, -53.73% ECE | 核心 | web |
| P07 | Justice or Prejudice? Quantifying Biases in LLM-as-a-Judge (CALM) | Ye et al. | 2025 | **ICLR 2025** | CALM 框架：12 类 bias 自动检测 + attack-detect 方法 | 识别位置偏差、冗长偏差等多种系统性偏差 | 高 | web |
| P08 | Diagnosing the Reliability of LLM-as-a-Judge via Item Response Theory | — | 2026 | arXiv (preprint) | IRT (Graded Response Model) 诊断 judge 可靠性 | 分离 intrinsic consistency 和 human alignment | 核心 | web |
| P09 | A Judge-Aware Ranking Framework for Evaluating LLMs without Ground Truth | — | 2026 | arXiv (preprint) | 扩展 Bradley-Terry-Luce 模型，引入 judge-specific discrimination | 无需参考标签，联合估计模型质量和 judge 可靠性 | 核心 | web |
| P10 | Who can we trust? LLM-as-a-jury for Comparative Assessment (BT-σ) | — | 2026 | arXiv (preprint) | BT-σ: judge-aware Bradley-Terry + discriminator 参数 | 从 pairwise 比较中推断 judge 可靠性和 item 排名 | 高 | web |
| P11 | Judging the Judges: A Systematic Study of Position Bias | Shi et al. | 2024 | arXiv (持续更新至 2025) | 系统研究 LLM judge 位置偏差：3 个度量 + 15 个 judge | 位置偏差非随机，受质量差异强烈影响 | 高 | arXiv |
| P12 | Systematic Evaluation of LLM-as-a-Judge: Explainable Metrics | Wei et al. | 2024 | arXiv (更新至 2025) | 可解释评测指标 + prompt template 影响分析 | Prompt 模板显著影响 judge 表现；judge-human 对齐水平中等 | 高 | arXiv |
| P13 | Can LLM be a Personalized Judge? | Dong, Hu, Collier | 2024 | arXiv | Verbal uncertainty estimation + 个性化 judge | 高确定性样本上一致性 >80%；不确定时弃权大幅提升可靠性 | 高 | arXiv |
| P14 | Judge Reliability Harness: Stress Testing the Reliability of LLM Judges | Dev et al. (RAND) | 2026 | arXiv (preprint) | 开源测试框架：标签翻转、格式变化、冗长偏差、随机稳定性 | 4 个 SOTA judge 在 4 个 benchmark 上可靠性差异显著 | 高 | web |
| P15 | Do LLMs Estimate Uncertainty Well in Instruction-Following? | — | 2025 | **ICLR 2025** | Verbalized confidence vs. logit-based UQ | Verbalized confidence 在简单任务上优于 logit 方法；但存在过度自信 | 高 | web |
| P16 | On Verbalized Confidence Scores for LLMs | — | 2025 | **ICLR 2025** | Prompt 策略对 verbalized confidence 校准的影响 | 特定 prompt 策略可获得良好校准的置信度分数 | 中 | web |
| P17 | SelectLLM — Calibrating LLMs for Selective Prediction | — | 2025 | **NeurIPS 2025** | 单 selection head + 联合微调：选择性预测 | 显著改善弃权行为，同时保持高准确率；跨域泛化 | 高 | web |
| P18 | Know Your Limits: A Survey of Abstention in LLMs | Wen et al. | 2025 | **TACL 2025** | 综述：LLM 弃权机制 (token likelihood, semantic entropy, consistency) | AURC 度量；弃权是高风险领域的安全机制 | 高 | web |
| P19 | Uncertainty Quantification and Confidence Calibration in LLMs: A Survey | — | 2025 | **KDD 2025** | 综述：UQ 方法分类 (input/reasoning/parameter/prediction uncertainty) | 系统梳理 UQ 方法、校准策略、评测指标 | 中 | web |
| P20 | Benchmarking UQ Methods for LLMs with LM-Polygraph | — | 2025 | **TACL 2025** | 开源 UQ 基准框架：12+ UQ 算法统一评测 | 大规模实验识别最有效 UQ 方法；white-box vs black-box 对比 | 中 | web |
| P21 | Uncertainty Quantification for Language Models: UQLM Suite | Bouchard, Chauhan | 2025 | **TMLR 2025** | Black-box + white-box + LLM-judge UQ → 标准化置信度分数 + ensemble | Ensemble 方法优于单一 UQ 方法和现有检测方法 | 高 | web |
| P22 | Conformal Prediction for NLP: A Survey | Campos et al. | 2024 | **TACL 2024** | 综述：Conformal prediction 在 NLP 中的应用和保证 | 梳理 CP 方法、保证类型、NLP 应用方向 | 高 | web |
| P23 | Taming Variability: Randomized and Bootstrapped Conformal Risk Control for LLMs | — | 2025 | arXiv (preprint) | Batched Bootstrap CRC + Randomized Batched Weighted-Average CRC | 更高计算效率的风险控制方法 | 中 | web |
| P24 | Conformal Risk Control | Angelopoulos et al. | 2022 (更新至 2025) | **TMLR** | 通用 conformal risk control 框架：控制任意单调损失函数的期望值 | 泛化 split conformal prediction；广泛应用于 NLP | 中 | web |
| P25 | How Reliable is Multilingual LLM-as-a-Judge? | — | 2025 | **EMNLP 2025 Findings** | 多语言 LLM judge 一致性评估 | 跨语言一致性弱 (Fleiss' Kappa ≈ 0.3) | 中 | web |

---

## 主题分析

### 主题 1：LLM-as-a-Judge 的偏差与可靠性诊断
**状态**: active
**主导方法**: 系统性 bias 检测 + 可解释性度量
**论文**: P01, P02, P07, P08, P11, P12, P14, P25

LLM-as-a-Judge 面临多种系统性偏差：位置偏差（GPT-4 约 40% 不一致）、冗长偏差（约 15% 评分膨胀）、自我增强偏差（5-7% 提升）。CALM 框架（P07, ICLR 2025）定义了 12 类偏差并提出自动检测方法。IRT 方法（P08）首次将心理测量学的分析框架引入 LLM judge 诊断，分离"内在一致性"和"人类对齐"两个维度。Judge Reliability Harness（P14）提供了开源压力测试工具。多语言一致性极低（P25, Fleiss' Kappa ≈ 0.3），提示 judge 的跨语言可靠性是一个严重问题。

**核心共识**: 没有任何单一 LLM judge 在所有任务和场景下均可靠。偏差的严重程度取决于任务难度、候选质量差异和 prompt 设计。

**开放争论**: 偏差是否可通过 prompt 工程完全消除？还是需要结构性方法（如 ensemble、选择性评测）？

### 主题 2：不确定性量化方法在 LLM 评测中的应用
**状态**: emerging → active
**主导方法**: Conformal prediction, verbalized confidence, token-level probability
**论文**: P04, P05, P06, P15, P16, P19, P20, P21

这是本调研的核心主题。P04（EMNLP 2025）首次将 conformal prediction 应用于 LLM-as-a-Judge，为评分构建预测区间。P05（SCOPE, 2026）将 conformal 方法扩展到 pairwise 评测场景，结合双向偏好估计消除位置偏差。P06 诊断了 LLM judge 的过度自信现象，提出 TH-Score 校准指标和 ensemble fusion 方案。

Verbalized confidence（P15, P16）是一种无需 logit 访问的黑盒 UQ 方法，在简单任务上有效但易过度自信。LM-Polygraph（P20）和 UQLM（P21）提供了标准化 UQ 工具包。UQ 方法的分类（P19）涵盖输入不确定性、推理不确定性、参数不确定性和预测不确定性四个维度。

**关键缺口**: 现有工作大多聚焦单次评分的不确定性；**如何将 UQ 信号传播到下游决策**（如模型排名、选择性部署、人机协作）仍缺乏系统方法。

### 主题 3：选择性评测与人机协作升级
**状态**: active
**主导方法**: Selective prediction + cascading + conformal guarantees
**论文**: P03, P05, P13, P17, P18

"Trust or Escalate"（P03, ICLR 2025 Oral）是该方向的里程碑工作：通过 simulated annotators 校准 judge 置信度，实现级联式选择性评测，用低成本模型处理简单案例、仅在不确定时升级到强模型或人类。SelectLLM（P17, NeurIPS 2025）通过联合微调实现选择性预测。弃权综述（P18）系统梳理了弃权机制，将其定位为高风险场景的安全阀门。

**核心创新**: 从"所有样本用同一 judge"转向"根据不确定性动态分配评测资源"，在保证质量的同时降低成本。

**开放问题**: 升级策略目前主要在二分类/pairwise 场景验证；在多维度评分和复杂评测 rubric 下的有效性未知。

### 主题 4：多 Judge 聚合与去偏
**状态**: emerging
**主导方法**: Judge-aware ranking, ensemble fusion, Bayesian aggregation
**论文**: P06, P09, P10

Judge-aware 排名（P09, P10）是 2026 年初的新兴方向，通过扩展 Bradley-Terry 模型引入 judge-specific discrimination 参数，联合估计模型质量和 judge 可靠性。LLM-as-a-Fuser（P06）提出将 LLM 从 passive judge 转变为 active fuser，融合多模型决策和理由。

**关键洞察**: 将所有 judge 等同看待是统计上不正确的——忽视 judge 异质性会导致有偏排名和无效的不确定性量化。

### 主题 5：Conformal Prediction 理论基础与 NLP 应用
**状态**: mature (理论) → active (LLM 应用)
**主导方法**: Split conformal prediction, conformal risk control
**论文**: P22, P23, P24

CP for NLP 综述（P22）梳理了方法论基础。Conformal Risk Control（P24）提供了控制任意单调损失的通用框架。Taming Variability（P23）提出更高效的 bootstrapped 变体。

**与 LLM Judge 的连接**: P04 和 P05 已将 CP 应用于 LLM Judge，但仅覆盖了最基础的场景。**CP 在多轮评测、多维度评分、judge 选择策略中的应用**基本空白。

---

## Gap Identification Matrix

| Gap ID | Gap 描述 | 证据论文 | Gap 类型 | 置信度 |
|--------|----------|----------|----------|--------|
| G1 | **端到端不确定性传播**: 现有工作量化单次评分的不确定性，但未建立从评分不确定性到下游决策（模型排名、选择性部署）的端到端传播框架 | [P04], [P05], [P09] | overlooked formulation | HIGH |
| G2 | **多维度评分的联合不确定性**: LLM Judge 通常输出多维度评分（如 helpfulness, safety, coherence），但现有 UQ 方法仅处理单一维度；维度间相关性和联合不确定性未被建模 | [P04], [P12] | overlooked formulation | HIGH |
| G3 | **Judge 异质性下的 conformal 保证**: Judge-aware ranking (P09, P10) 建模了 judge 异质性，conformal prediction (P04, P05) 提供了统计保证，但两者尚未结合——在多 judge 异质聚合下如何保持 conformal 覆盖保证？ | [P04], [P05], [P09], [P10] | resolution opportunity | HIGH |
| G4 | **选择性评测在复杂 rubric 下的扩展**: "Trust or Escalate" (P03) 和 SCOPE (P05) 在 pairwise/二分类场景下验证了选择性评测；在复杂多维评分 rubric（如 5 维 Likert 量表）下的有效性未知 | [P03], [P05], [P17] | scaling frontier | MEDIUM |
| G5 | **评测器不确定性的根因归因**: 现有方法量化"多不确定"但未回答"为什么不确定"——是因为输入模糊、评分标准歧义、还是模型能力不足？ | [P06], [P08], [P15] | missing diagnostic | HIGH |
| G6 | **不确定性感知的动态评测预算分配**: 如何根据不确定性信号动态分配评测资源（选择哪个 judge、分配多少次重复评测、何时升级到人类）的最优策略缺乏理论框架 | [P03], [P06], [P09] | overlooked formulation | HIGH |
| G7 | **跨语言/跨域场景的 UQ 迁移**: LLM judge 的跨语言一致性极低 (Fleiss' Kappa ≈ 0.3)，但 UQ 方法的跨语言/跨域校准迁移性未被研究 | [P25], [P20] | cross-domain transfer | MEDIUM |
| G8 | **LLM Judge 的对抗鲁棒不确定性**: 现有 UQ 方法在 benign 场景下工作，但当被评测的输出刻意操纵 judge 时（如 verbosity attack），不确定性估计的鲁棒性未知 | [P07], [P14], [P11] | untested assumption | MEDIUM |
| G9 | **不确定性驱动的 judge 微调**: SelectLLM (P17) 微调模型以实现选择性预测，但未将 UQ 信号作为微调目标的一部分；通过不确定性感知训练可能同时提升准确性和校准性 | [P17], [P06] | cross-domain transfer | MEDIUM |
| G10 | **Benchmark 缺失**: 缺乏专门评测 LLM judge 不确定性质量的标准化 benchmark——现有 benchmark (JudgeBench, RewardBench) 聚焦准确性，未系统评估校准性、覆盖率、风险控制质量 | [P14], [P20] | missing diagnostic | HIGH |

---

## Trajectory Analysis

*Trajectory tracing 未执行（论文数量充足但已覆盖核心方向）。如需执行，请使用 `-- trace: true` 参数。*

基于论文分析的方向判断：
- **Conformal prediction + LLM Judge** 是 2025-2026 的最活跃交叉方向（P04→P05 形成清晰演进链）
- **Judge-aware aggregation** 是 2026 年初的新兴方向（P09, P10 几乎同时出现）
- **过度自信诊断与校准** 正从诊断阶段（P06, P15）走向解决方案阶段
- 预计下一步热点：**端到端 uncertainty-aware evaluation pipeline** 和 **UQ-driven resource allocation**

---

## 参考文献

1. [P01] Gu, J. et al. "A Survey on LLM-as-a-Judge." arXiv:2411.15594, 2024.
2. [P02] "LLMs-as-Judges: A Comprehensive Survey on LLM-based Evaluation Methods." arXiv:2412.05579, 2024.
3. [P03] "Trust or Escalate: LLM Judges with Provable Guarantees for Human Agreement." ICLR 2025. arXiv:2407.18370.
4. [P04] Sheng, H. et al. "Analyzing Uncertainty of LLM-as-a-Judge: Interval Evaluations with Conformal Prediction." EMNLP 2025. arXiv:2509.18658.
5. [P05] Badshah, S., Emami, A., Sajjad, H. "SCOPE: Selective Conformal Optimized Pairwise LLM Judging." arXiv:2602.13110, 2026.
6. [P06] Tian, Z. et al. "Overconfidence in LLM-as-a-Judge: Diagnosis and Confidence-Driven Solution." arXiv:2508.06225, 2025.
7. [P07] Ye, J. et al. "Justice or Prejudice? Quantifying Biases in LLM-as-a-Judge." ICLR 2025. arXiv:2410.02736.
8. [P08] "Diagnosing the Reliability of LLM-as-a-Judge via Item Response Theory." arXiv:2602.00521, 2026.
9. [P09] "A Judge-Aware Ranking Framework for Evaluating LLMs without Ground Truth." arXiv:2601.21817, 2026.
10. [P10] "Who can we trust? LLM-as-a-jury for Comparative Assessment." arXiv:2602.16610, 2026.
11. [P11] Shi, L. et al. "Judging the Judges: A Systematic Study of Position Bias in LLM-as-a-Judge." arXiv:2406.07791, 2024.
12. [P12] Wei, H. et al. "Systematic Evaluation of LLM-as-a-Judge in LLM Alignment Tasks." arXiv:2408.13006, 2024.
13. [P13] Dong, Y.R., Hu, T., Collier, N. "Can LLM be a Personalized Judge?" arXiv:2406.11657, 2024.
14. [P14] Dev, S. et al. "Judge Reliability Harness: Stress Testing the Reliability of LLM Judges." arXiv:2603.05399, 2026.
15. [P15] "Do LLMs Estimate Uncertainty Well in Instruction-Following?" ICLR 2025.
16. [P16] "On Verbalized Confidence Scores for LLMs." ICLR 2025.
17. [P17] "SelectLLM — Calibrating LLMs for Selective Prediction: Balancing Coverage and Risk." NeurIPS 2025.
18. [P18] Wen, B. et al. "Know Your Limits: A Survey of Abstention in Large Language Models." TACL 2025.
19. [P19] "Uncertainty Quantification and Confidence Calibration in Large Language Models: A Survey." KDD 2025. arXiv:2503.15850.
20. [P20] "Benchmarking UQ Methods for LLMs with LM-Polygraph." TACL 2025. arXiv:2406.15627.
21. [P21] Bouchard, D., Chauhan, M.S. "Uncertainty Quantification for Language Models: A Suite of Black-Box, White-Box, LLM Judge, and Ensemble Scorers." TMLR 2025. arXiv:2504.19254.
22. [P22] Campos, M. et al. "Conformal Prediction for Natural Language Processing: A Survey." TACL 2024.
23. [P23] "Taming Variability: Randomized and Bootstrapped Conformal Risk Control for LLMs." arXiv:2509.23007, 2025.
24. [P24] Angelopoulos, A. et al. "Conformal Risk Control." TMLR. arXiv:2208.02814.
25. [P25] "How Reliable is Multilingual LLM-as-a-Judge?" EMNLP 2025 Findings.
