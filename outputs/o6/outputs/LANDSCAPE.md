# Literature Landscape: 机器遗忘中的低成本遗忘质量评估（Cheap Diagnostics for Machine Unlearning）

**Date**: 2026-03-19
**Papers analyzed**: 25
**Sources**: web (arXiv API, WebSearch — Google Scholar, Semantic Scholar)

## Executive Summary

机器遗忘（Machine Unlearning）领域近年来快速发展，但**如何高效、可靠地评估遗忘质量**已成为制约该领域进步的核心瓶颈。当前主流评测方法面临三大困境：（1）"金标准"方法（从头重训练后比较）计算成本极高，无法作为日常诊断工具；（2）代理指标（如 Unlearning Accuracy, MIA）已被多项研究证明不可靠——它们可能显示"成功遗忘"但实际上信息仍残留在模型内部表示中（"fake unlearning"问题）；（3）现有基准（TOFU, WMDP）被 CMU 等多个团队批评为"弱评测"，因为它们将遗忘集和保留集独立测试，忽略了数据间的依赖关系。

2024-2026年的最新进展主要集中在三个方向：一是**新型评测指标的提出**，包括基于 conformal prediction 的可靠性指标、基于电路级可解释性的遗忘难度指标（CUD）、以及样本级遗忘完整性度量（IAM）；二是**统一评测框架的构建**，如 MUSE（六维评估）、OpenUnlearning（13个方法+16个指标的统一框架）、Easy Data Unlearning Bench（KLoM 指标）；三是**理论层面的反思**，如 retrain equivalence 在多阶段训练下被证明不可能实现，以及遗忘验证被证明可被对抗性绕过。

然而，一个关键空白依然存在：**缺乏一个统一的、低成本的、能同时覆盖多个维度的遗忘质量快速诊断工具**。现有工作要么聚焦单一维度（如仅测隐私泄露），要么需要昂贵的基础设施（如预计算模型集合），要么仅在特定模态上验证。这为"低成本遗忘质量评估"这一研究方向提供了巨大的机会空间。

## Paper Table

| ID | Paper | Authors | Year | Venue | Method | Key Result | Relevance | Source |
|----|-------|---------|------|-------|--------|------------|-----------|--------|
| P01 | Easy Data Unlearning Bench | Rinberg, Puigdemont, Pawelczyk, Cevher | 2026 | arXiv preprint | KLoM (KL divergence of Margins) 指标 + 预计算模型集合 | 标准化评测套件，降低评测工程开销 | 直接相关：低成本评测框架，但仍需预计算 oracle | web |
| P02 | Evaluating Machine Unlearning via Epistemic Uncertainty | Becker, Liebig | 2022 | arXiv preprint | 基于 epistemic uncertainty 的评测指标 | 首个通用遗忘评测指标定义 | 直接相关：早期低成本指标尝试 | web |
| P03 | Towards Probabilistic Verification of Machine Unlearning | Sommer, Song, Wagh, Mittal | 2020 | arXiv preprint | Backdoor-based 验证 + 假设检验框架 | 5% 用户参与、30次查询即可验证，FPR/FNR < 10^-3 | 直接相关：低成本验证协议的开创性工作 | web |
| P04 | Verification of Machine Unlearning is Fragile | Zhang, Chen, Shen, Li | 2024 | arXiv preprint | 对抗性遗忘流程绕过验证 | 现有验证策略可被模型提供者规避 | 高度相关：暴露了验证方法的脆弱性 | web |
| P05 | MUSE: Machine Unlearning Six-Way Evaluation | Shi et al. | 2024 | ICLR 2025 | 六维评估：verbatim/knowledge memorization, privacy, utility, scalability, sustainability | 大多数算法防不住隐私泄露；仅1个算法不导致严重泄露 | 高度相关：最全面的多维评估框架 | web |
| P06 | Redefining Machine Unlearning: A Conformal Prediction-Motivated Approach | — | 2025 | arXiv preprint | Conformal prediction 启发的遗忘可靠性指标 | 揭示 "fake unlearning"，UA 平均提升 6.6% | 直接相关：新型低成本可靠性诊断 | web |
| P07 | On the Impossibility of Retrain Equivalence in Machine Unlearning | Yu, He, Goyal, Arora | 2025 | arXiv preprint | 理论证明多阶段训练下 retrain equivalence 不可能 | 不同训练路径导致遗忘行为差异 > 20% | 高度相关：动摇了评测"金标准" | web |
| P08 | Machine Unlearning Fails to Remove Data Poisoning Attacks | Pawelczyk et al. | 2025 | ICLR 2025 | 评估8个SOTA遗忘算法对数据中毒的防御 | 遗忘无法有效移除数据中毒影响 | 相关：评测维度的扩展（安全性） | web |
| P09 | LLM Unlearning Benchmarks are Weak Measures of Progress | CMU ML Blog | 2025 | Blog/Workshop | 分析 TOFU/WMDP 基准缺陷 | 基准高估遗忘效果，WMDP 简单修改导致 28% 准确率下降 | 直接相关：现有评测不可靠的核心证据 | web |
| P10 | OpenUnlearning: Unified Benchmarking of Methods and Metrics | Pawelczyk et al. | 2025 | NeurIPS D&B 2025 | 13个方法+16个指标+3个基准的统一框架 + 元评估 | ES 和 EM 被元评估确认为最可靠指标 | 直接相关：统一评测 + 指标可靠性元评估 | web |
| P11 | TOFU: A Task of Fictitious Unlearning for LLMs | Maini et al. | 2024 | NeurIPS 2024 | 200个虚构作者的问答对 + KS 检验 | 即使1%遗忘集，也无法完美遗忘而不降低效用 | 相关：LLM遗忘基准，但被批评存在缺陷 | web |
| P12 | Measuring Sample-level Unlearning Completeness (IAM) | Wang et al. | 2025 | USENIX Security 2025 | Interpolated Approximate Measurement，样本级遗忘完整性 | 仅需1个预训练shadow模型，可扩展到LLM | 直接相关：低成本样本级诊断 | web |
| P13 | Toward Understanding Unlearning Difficulty: Circuit-Guided Difficulty Metric | — | 2026 | arXiv preprint | 基于模型电路的遗忘难度预测指标 CUD | 易遗忘样本依赖短浅交互路径，难遗忘样本依赖深层路径 | 直接相关：先验遗忘难度诊断 | web |
| P14 | MIAU: Membership Inference Attack Unlearning Score | — | — | OpenReview | 系统化 MIA 遗忘评分 | 量化遗忘模型与重训练模型的行为接近度 | 相关：标准化 MIA 指标 | web |
| P15 | Rethinking Evaluation Metrics for Machine Unlearning | — | — | OpenReview | Conformal prediction 启发的新指标 | UA/MIA 不足以捕捉遗忘可靠性 | 直接相关：诊断指标不足的分析 | web |
| P16 | Are we making progress in unlearning? NeurIPS Competition | Kurmanji et al. | 2024 | NeurIPS 2023 | 竞赛评测框架：遗忘质量 + 模型效用 + 效率 | 近1200支队伍，top方案超越已有算法 | 相关：大规模评测实践经验 | web |
| P17 | An Information Theoretic Approach to Machine Unlearning | Foster et al. | 2024 | arXiv preprint | 信息论视角的零样本遗忘，梯度几何方法 | 竞争力的零样本遗忘性能 | 间接相关：信息论启发的评测视角 | web |
| P18 | Silver Linings in the Shadows: Harnessing MIA for Unlearning | Sula et al. | 2024 | arXiv preprint | MIA loss 引导遗忘过程 | 遗忘效果和隐私保护同时改善 | 间接相关：MIA 作为在线诊断信号 | web |
| P19 | Rethinking Machine Unlearning for LLMs | Liu et al. | 2024 | Nature Machine Intelligence 2025 | 综合LLM遗忘框架：方法、指标、应用 | 多维效用评估框架提出 | 高度相关：LLM遗忘评估体系综述 | web |
| P20 | OPC: One-Point-Contraction Unlearning | Jung et al. | 2025 | arXiv preprint | 基于特征收缩的"深度遗忘"理论准则 | 抗 performance recovery attack 和 gradient inversion | 间接相关：定义了"深度遗忘"可验证标准 | web |
| P21 | Towards Reliable Forgetting: A Survey on Machine Unlearning Verification | — | 2025 | arXiv preprint | 首个遗忘验证系统性综述：行为验证 vs 参数验证 | 验证方法碎片化，缺乏统一框架 | 直接相关：验证方法全景 | web |
| P22 | Fast Machine Unlearning Without Retraining Through SSD | Foster et al. | 2023 | AAAI 2024 | Fisher 信息矩阵选择性参数衰减 | 免重训练，性能接近重训练方法 | 间接相关：Fisher信息可作为诊断信号 | web |
| P23 | Rectifying Privacy and Efficacy Measurements (RULI) | Naderloui et al. | 2025 | USENIX Security 2025 | 两个似然检验 Λ（隐私泄露）和 Ψ（遗忘效力） | 平衡设计下的MIA评估修正 | 直接相关：修正现有MIA评估偏差 | web |
| P24 | Apollo: A Posteriori Label-Only MIA towards MU | Tang, Joshi, Kundu | 2025 | arXiv preprint | 仅标签输出的事后MIA | 弱威胁模型下仍可推断遗忘状态 | 间接相关：最小信息下的遗忘检测 | web |
| P25 | Rethinking LLM Unlearning Objectives: A Gradient Perspective | — | 2025 | OpenReview | G-effect 指标：从梯度视角量化遗忘目标影响 | 梯度视角揭示不同遗忘目标的本质差异 | 直接相关：梯度作为低成本诊断信号 | web |

## Thematic Analysis

### Theme 1: 评测基准与统一框架（Benchmarks & Unified Frameworks）
**Status**: active
**Dominant approach**: 构建标准化基准套件 + 预计算 oracle 对比
**Papers**: P01, P05, P10, P11, P16

该主题聚焦于为遗忘评估提供标准化基础设施。TOFU (P11) 和 MUSE (P05) 分别为 LLM 遗忘提供了虚构数据基准和六维评估框架。OpenUnlearning (P10) 更进一步，统一了13个方法和16个指标，并首次进行了指标元评估（meta-evaluation），发现 Extraction Strength 和 Exact Memorization 是最可靠的指标。Easy Data Unlearning Bench (P01) 通过 KLoM 指标和预计算模型集合大幅降低了评测工程开销。NeurIPS 2023 竞赛 (P16) 则提供了大规模实践验证。

然而，这些框架仍有显著局限：它们通常需要预计算模型集合或 oracle，本身的计算成本不低；且多聚焦于特定模态或任务类型。更关键的是，TOFU 和 WMDP 被证明存在根本性缺陷（P09），其评测结果可能是"misleading"的。

### Theme 2: 评估指标设计与可靠性分析（Metric Design & Reliability）
**Status**: active
**Dominant approach**: 提出新指标以替代不可靠的 UA/MIA
**Papers**: P02, P06, P13, P14, P15, P23, P25

这是最活跃的研究前沿之一。早期工作 (P02) 提出基于 epistemic uncertainty 的评测指标。Conformal prediction 启发的指标 (P06, P15) 揭示了"fake unlearning"问题——即使 UA 和 MIA 显示遗忘成功，ground truth label 仍可能在 conformal prediction set 中。CUD (P13) 从电路级可解释性角度预测遗忘难度，而非事后评估遗忘质量。RULI (P23) 修正了 MIA 在遗忘评估中的统计偏差。G-effect (P25) 从梯度视角提供了遗忘目标的影响度量。

核心争议在于：什么是一个"好"的遗忘指标？学界目前没有共识。OpenUnlearning (P10) 的元评估是朝正确方向迈出的第一步，但仅限于 LLM 场景。

### Theme 3: 遗忘验证与审计（Unlearning Verification & Auditing）
**Status**: active
**Dominant approach**: 基于假设检验 / MIA / 后门的验证协议
**Papers**: P03, P04, P12, P21, P24

该主题关注第三方或数据所有者如何验证模型是否真正执行了遗忘。Sommer et al. (P03) 的开创性工作提出基于后门的验证协议，仅需30次查询。但 Zhang et al. (P04) 证明现有验证策略可被对抗性绕过——模型提供者可以"假装遗忘"。IAM (P12) 提出样本级遗忘完整性度量，仅需一个预训练 shadow model，计算成本较低。Apollo (P24) 则在仅标签输出的极端弱威胁模型下仍能推断遗忘状态。验证方法综述 (P21) 指出该领域高度碎片化，缺乏统一分类体系。

关键挑战：验证需要在低计算成本和高鲁棒性之间取得平衡——目前没有方法能同时做到。

### Theme 4: 基准缺陷与理论不可能性（Benchmark Flaws & Impossibility Results）
**Status**: emerging
**Dominant approach**: 批判性分析现有评测范式
**Papers**: P07, P08, P09

这一新兴主题对遗忘评测的根基提出了挑战。Yu et al. (P07) 从理论上证明了在多阶段训练（如 LLM 后训练）下，retrain equivalence 是不适定的（ill-posed）目标。CMU 团队 (P09) 系统性地证明了 TOFU 和 WMDP 基准的缺陷：它们高估遗忘效果，简单修改即可暴露遗忘的脆弱性。Pawelczyk et al. (P08) 进一步证明遗忘无法有效防御数据中毒攻击。

这些结果的深层含义是：如果"金标准"本身是不可能的，那么评估遗忘质量就需要全新的定义和诊断方法论。

### Theme 5: 轻量化遗忘方法中的评估启示（Lightweight Unlearning Methods → Diagnostic Signals）
**Status**: active
**Dominant approach**: 利用模型内部信号（Fisher信息、梯度、特征几何）指导遗忘
**Papers**: P17, P18, P20, P22

虽然这些工作的主要贡献是遗忘方法而非评估，但它们揭示了可作为低成本诊断信号的模型内部量。SSD (P22) 使用 Fisher 信息矩阵识别对遗忘集不成比例重要的参数。Foster et al. (P17) 的信息论方法连接了样本影响和信息增益。OPC (P20) 定义了"深度遗忘"的理论准则——特征向单点收缩。这些内部信号（Fisher信息、梯度范数、特征几何距离）有潜力被提取为低成本的遗忘质量诊断指标，但目前尚无工作系统性地将它们作为诊断工具进行评估和对比。

## Gap Identification Matrix

| Gap ID | Gap Description | Evidence (papers) | Gap Type | Confidence |
|--------|----------------|-------------------|----------|------------|
| G1 | 缺乏统一的低成本遗忘质量诊断指标，能同时覆盖多维度（遗忘完整性、隐私泄露、模型效用保持）而无需预计算 oracle 或模型集合 | P01, P05, P10, P12 | missing diagnostic | HIGH |
| G2 | 现有代理指标（UA, MIA）已被多项工作证明不可靠，但学界尚无共识的可靠替代方案 | P06, P09, P15, P23 | missing diagnostic | HIGH |
| G3 | 基于机械可解释性（circuit-level）的遗忘诊断（如 CUD）才刚起步，尚未与主流评测框架（MUSE, OpenUnlearning）整合 | P13, P10, P05 | cross-domain transfer | MEDIUM |
| G4 | 样本级遗忘完整性度量（如 IAM）仍需 shadow model，计算成本对大模型来说依然较高 | P12 | scaling frontier | MEDIUM |
| G5 | Conformal prediction 启发的遗忘可靠性指标仅在图像分类上验证，未扩展到 LLM 和生成模型 | P06, P15 | scaling frontier | MEDIUM |
| G6 | 现有验证方法被证明脆弱（可被对抗性绕过），缺乏在低计算成本下仍鲁棒的验证协议 | P03, P04 | missing diagnostic | HIGH |
| G7 | 遗忘难度的先验预测（CUD）与遗忘质量的事后评估之间缺乏桥梁——能否用难度信号预测遗忘质量？ | P13, P06 | overlooked formulation | MEDIUM |
| G8 | 多阶段训练（如 LLM SFT → RLHF）下的遗忘评估缺乏专门指标——retrain equivalence 已被证明不适用 | P07 | untested assumption | MEDIUM |
| G9 | 评测指标的元评估（meta-evaluation）刚起步（仅 OpenUnlearning 做了初步尝试），缺乏系统性的指标可靠性排名体系 | P10 | missing diagnostic | MEDIUM |
| G10 | 不同模态（视觉/语言/图/推荐系统）的遗忘评估方法高度碎片化，缺乏跨模态统一诊断工具 | P05, P02, P01 | cross-domain transfer | HIGH |
| G11 | 模型内部信号（Fisher 信息、梯度范数、特征几何）作为低成本遗忘诊断指标的潜力未被系统性探索 | P22, P17, P25, P20 | overlooked formulation | HIGH |

## Trajectory Analysis

Trajectory tracing was not explicitly requested. Based on the paper analysis, key directional observations:

- **Martin Pawelczyk** (CMU/EPFL): 从遗忘方法 → 遗忘评测框架 → 元评估，是评测方向的核心推动者
- **Locus Lab (CMU)**: TOFU → OpenUnlearning → 基准缺陷批评，正在重新定义评测范式
- **Sommer/Mittal 组 (Princeton)**: 遗忘验证的开创者，但后续被对抗性脆弱性研究挑战
- **Foster et al.**: 从 SSD（免重训练遗忘）→ 信息论遗忘，关注零样本/低成本场景

## References

1. Rinberg, R., Puigdemont, P., Pawelczyk, M., & Cevher, V. (2026). Easy Data Unlearning Bench. arXiv:2602.16400.
2. Becker, A., & Liebig, T. (2022). Evaluating Machine Unlearning via Epistemic Uncertainty. arXiv:2208.10836.
3. Sommer, D. M., Song, L., Wagh, S., & Mittal, P. (2020). Towards Probabilistic Verification of Machine Unlearning. arXiv:2003.04247.
4. Zhang, B., Chen, Z., Shen, C., & Li, J. (2024). Verification of Machine Unlearning is Fragile. arXiv:2408.00929.
5. Shi, W., et al. (2024). MUSE: Machine Unlearning Six-Way Evaluation for Language Models. ICLR 2025. arXiv:2407.06460.
6. Redefining Machine Unlearning: A Conformal Prediction-Motivated Approach. (2025). arXiv:2501.19403.
7. Yu, J., He, Y., Goyal, A., & Arora, S. (2025). On the Impossibility of Retrain Equivalence in Machine Unlearning. arXiv:2510.16629.
8. Pawelczyk, M., et al. (2025). Machine Unlearning Fails to Remove Data Poisoning Attacks. ICLR 2025.
9. Choi, J., et al. (2025). LLM Unlearning Benchmarks are Weak Measures of Progress. CMU ML Blog.
10. Pawelczyk, M., et al. (2025). OpenUnlearning: Unified Benchmarking of Methods and Metrics. NeurIPS D&B 2025. arXiv:2506.12618.
11. Maini, P., et al. (2024). TOFU: A Task of Fictitious Unlearning for LLMs. NeurIPS 2024. arXiv:2401.06121.
12. Wang, C. L., et al. (2025). Measuring Sample-level Unlearning Completeness. USENIX Security 2025. arXiv:2506.06112.
13. Toward Understanding Unlearning Difficulty: Circuit-Guided Difficulty Metric. (2026). arXiv:2601.09624.
14. MIAU: Membership Inference Attack Unlearning Score. OpenReview.
15. Rethinking Evaluation Metrics for Machine Unlearning. OpenReview.
16. Kurmanji, M., et al. (2024). Are we making progress in unlearning? NeurIPS 2023 Competition. arXiv:2406.09073.
17. Foster, J., et al. (2024). An Information Theoretic Approach to Machine Unlearning. arXiv:2402.01401.
18. Sula, N., et al. (2024). Silver Linings in the Shadows: Harnessing MIA for Machine Unlearning. arXiv:2407.00866.
19. Liu, S., et al. (2024). Rethinking Machine Unlearning for LLMs. Nature Machine Intelligence 2025. arXiv:2402.08787.
20. Jung, J., et al. (2025). OPC: One-Point-Contraction Unlearning. arXiv:2507.07754.
21. Towards Reliable Forgetting: A Survey on Machine Unlearning Verification. (2025). arXiv:2506.15115.
22. Foster, J., Schoepf, S., & Brintrup, A. (2023). Fast Machine Unlearning Without Retraining Through SSD. arXiv:2308.07707.
23. Naderloui, et al. (2025). Rectifying Privacy and Efficacy Measurements in Machine Unlearning. USENIX Security 2025.
24. Tang, L., Joshi, J., & Kundu, A. (2025). Apollo: A Posteriori Label-Only MIA towards MU. arXiv:2506.09923.
25. Rethinking LLM Unlearning Objectives: A Gradient Perspective. OpenReview.
