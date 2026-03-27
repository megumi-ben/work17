# 文献景观图: 训练过程中有害样本的在线识别与抑制（Online Detrimental Sample Detection）

**日期**: 2026-03-19
**分析论文数**: 25
**数据源**: Web搜索（arXiv, Semantic Scholar, Google Scholar）, arXiv API

## 执行摘要

训练过程中有害样本的在线识别与抑制是一个跨越多个研究子领域的问题，涉及数据影响力估计、数据集修剪、在线样本选择与重加权、噪声标签学习以及数据投毒防御。当前研究的核心矛盾在于：**精确的有害样本识别方法（如 influence function）计算代价极高，而高效的在线方法（如 loss-based reweighting）缺乏精细的有害性刻画**。

近年来（2024-2026），该领域出现了若干重要突破：(1) Outlier Gradient Analysis (OGA) 将 influence function 简化为 Hessian-free 的梯度异常检测（Chhabra et al., ICML 2025）；(2) In-Run Data Shapley 实现了单次训练内的数据归因（Wang et al., ICLR 2025）；(3) Dynamic Loss-Based Reweighting 为 LLM 预训练提供了实例级在线重加权的理论框架（Sow et al., 2025）；(4) PDS 将数据选择形式化为最优控制问题（Gu et al., ICLR 2025 Oral）。然而，**"在线识别"与"在线抑制"在现有文献中仍是两条分离的研究线，缺少将两者统一起来的端到端框架**。此外，现有方法主要关注标签噪声和冗余样本，对更广泛意义上的"有害样本"（如分布偏移样本、对抗样本、特征损坏样本）的在线检测研究不足。

## 论文列表

| ID | 论文 | 作者 | 年份 | 会议/期刊 | 方法 | 关键结果 | 相关性 | 来源 |
|----|------|------|------|-----------|------|----------|--------|------|
| P01 | Outlier Gradient Analysis: Efficiently Identifying Detrimental Training Samples | Chhabra et al. | 2024/2025 | ICML 2025 | 梯度异常检测替代 influence function | Hessian-free，适用于 LLM fine-tuning | **核心** — 直接面向有害样本识别 | web |
| P02 | Data Shapley in One Training Run | Wang et al. | 2024 | ICLR 2025 | In-Run Data Shapley，训练中在线归因 | 单次训练内完成数据归因，可扩展至预训练 | **核心** — 在线数据价值评估 | web |
| P03 | Dynamic Loss-Based Sample Reweighting for LLM Pretraining | Sow et al. | 2025 | Preprint | 基于 loss 的实例级在线重加权 | 7B LLM 预训练加速收敛，首个收敛性理论分析 | **核心** — 在线样本抑制 | arXiv |
| P04 | Learning to Reweight Examples for Robust Deep Learning | Ren et al. | 2018 | ICML 2018 | 元学习样本权重，基于梯度方向 | 利用小型干净验证集指导训练 | 基础性工作 | web |
| P05 | Revisiting Meta-Learning with Noisy Labels: Reweighting Dynamics and Theoretical Guarantees | Zhang et al. | 2025 | Preprint | 三阶段训练动态分析，轻量代理方法 | 证明 meta-reweighting 的 alignment-filtering-post 三阶段 | **核心** — 重加权理论分析 | arXiv |
| P06 | Dataset Pruning: Reducing Training Data by Examining Generalization Influence | Yang et al. | 2022 | ICLR 2023 | 基于泛化影响的优化修剪 | CIFAR-10 修剪 40% 仅损失 1.3% 精度 | 高相关 | web |
| P07 | Deep Learning on a Data Diet: Finding Important Examples Early in Training | Paul et al. | 2021 | NeurIPS 2021 | EL2N score, GraNd score | 训练初期（几个 epoch）即可识别重要样本 | **核心** — 早期信号检测 | web |
| P08 | Beyond Neural Scaling Laws: Beating Power Law Scaling via Data Pruning | Sorscher et al. | 2022 | NeurIPS 2022 | 理论证明数据修剪可突破 power law | 中等难度样本最有价值，指数级 scaling 改进 | 高相关 | web |
| P09 | D2 Pruning: Message Passing for Balancing Diversity and Difficulty in Data Pruning | — | 2023 | ICLR 2024 | 图消息传递平衡多样性与难度 | 高修剪率（70%）下改善核心集选择 | 相关 | web |
| P10 | TRAK: Attributing Model Behavior at Scale | Park et al. | 2023 | ICML 2023 | 随机投影 after kernel 近似 | 少量模型检查点即可匹配需训练千次的方法 | 高相关 — 可扩展归因 | web |
| P11 | Data Selection via Optimal Control for Language Models (PDS) | Gu et al. | 2024 | ICLR 2025 Oral | Pontryagin 最大值原理，最优控制框架 | LM 学习加速，下游任务持续提升，数据需求降低 1.8x | **核心** — 理论驱动的数据选择 | web |
| P12 | ALinFiK: Linearized Future Influence Kernel for LLM Data Valuation | Pan et al. | 2025 | Preprint | 线性化未来影响核 + 学习近似 | 超越现有基线的 LLM 数据价值评估 | 高相关 | arXiv |
| P13 | Meta-Weight-Net: Learning an Explicit Mapping for Sample Weighting | Shu et al. | 2019 | NeurIPS 2019 | 显式映射网络学习样本权重 | MLP 替代双层优化进行权重学习 | 基础性工作 | web |
| P14 | Influence Based Defense Against Data Poisoning in Online Learning | Seetharaman et al. | 2021 | Preprint | 在线学习中基于 influence function 的防御 | 结合数据消毒与影响函数在线防御 | **核心** — 在线防御场景 | arXiv |
| P15 | Coverage-centric Coreset Selection (CCS) | Zheng et al. | 2022 | ICLR 2023 | 分布覆盖 + 重要性联合优化 | 高修剪率（90%）下显著优于 SOTA | 相关 | web |
| P16 | Lightweight Dataset Pruning (DUAL Score) | — | 2025 | Preprint | 难度 + 不确定性联合度量，Beta 分布采样 | 无需完整训练即可修剪，早期阶段识别 | 高相关 | web |
| P17 | When Less is More: Data Pruning for Pretraining LLMs at Scale | — | 2023 | NeurIPS 2024 | 困惑度、EL2N、记忆化三种度量 | 50% 数据修剪训练的模型优于 EL2N 和记忆化修剪 | 高相关 | web |
| P18 | Training Data Influence Analysis and Estimation: A Survey | Hammoudeh & Atasever | 2023 | Machine Learning (Springer) | 综述：影响函数、TracIn、DataModels 等 | 首个形式化多种训练数据影响定义的综述 | 参考文献 | web |
| P19 | Coreset Selection Survey (A Coreset Selection of Coreset Selection Literature) | Moser et al. | 2025 | Preprint | 综述：training-free, training-oriented, label-free 分类法 | 统一三大核心集研究线，涵盖子模函数、双层优化 | 参考文献 | arXiv |
| P20 | SWaST: Simultaneous Weight and Sample Tailoring | Wan et al. | 2025 | Preprint | 权重修剪与核心集选择交替进行 | 发现 critical double-loss 现象，协同优化提升 17.83% | 高相关 — 样本-模型交互 | arXiv |
| P21 | Utility-Diversity Aware Online Batch Selection for LLM SFT (UDS) | Zou et al. | 2025/2026 | Preprint | logit 核范数度量 utility + diversity，memory buffer | 无需外部资源的在线批次选择 | **核心** — 在线选择 | web |
| P22 | LILAW: Lightweight Learnable Adaptive Weighting | — | 2025 | Preprint | 3 个可训练参数学习样本难度权重 | 元学习在 easy/moderate/hard 阶段自适应 | 相关 | web |
| P23 | Abstract Gradient Training (AGT) | — | 2025 | Preprint | 混合整数二次约束认证框架 | 统一数据投毒、遗忘、差分隐私认证 | 相关 — 理论认证 | web |
| P24 | Scalable Influence and Fact Tracing for LLM Pretraining (TrackStar) | — | 2024 | Preprint | 可扩展影响力追踪 | 首个适用于 LLM 预训练规模的影响力追踪 | 高相关 | web |
| P25 | SubZeroCore: Training-Free Coreset Selection | Moser et al. | 2025 | Preprint | 子模覆盖 + 密度统一目标，闭合形式解 | 无需训练即匹配训练方法，噪声标签鲁棒 | 相关 | arXiv |

## 主题分析

### 主题 1: 训练数据影响力估计与归因 (Training Data Influence & Attribution)
**状态**: active（2024-2025 爆发增长）
**主导方法**: 从经典 influence function 向可扩展近似方法演进
**论文**: P01, P02, P10, P12, P18, P24

该主题致力于量化单个训练样本对模型行为的影响。经典 influence function (Koh & Liang 2017) 需要计算 Hessian 逆，计算代价为 O(np²)，难以扩展至大模型。2023 年 TRAK [P10] 通过随机投影 neural tangent kernel 实现了大规模归因，但仍需多个模型检查点。

**关键突破**:
- P01 (OGA) 发现梯度异常值与 influence function 高度相关，提供 Hessian-free 的有害样本检测，但该方法本质上是离线的
- P02 (In-Run Data Shapley) 首次实现了训练过程中在线计算数据 Shapley 值，利用迭代优化的 Taylor 展开，额外开销可忽略不计
- P12 (ALinFiK) 提出线性化未来影响核，专门面向 LLM 场景

**共识**: 精确的影响力计算在大模型上不可行，需要高效近似。
**争议**: 影响力估计是否应该针对特定模型实例（P02 支持）还是通用（传统方法）。
**局限**: 现有方法多为事后分析或需要额外前向传播，真正的零开销在线检测仍未实现。

### 主题 2: 数据集修剪与核心集选择 (Dataset Pruning & Coreset Selection)
**状态**: mature（基础方法成熟，近期向 LLM 扩展）
**主导方法**: 基于难度/重要性评分的静态修剪
**论文**: P06, P07, P08, P09, P15, P16, P17, P19, P20, P25

该主题关注在训练前或训练早期识别并移除冗余或有害样本。核心度量包括 EL2N score [P07]、forgetting score、困惑度 [P17]、泛化影响 [P06] 等。

**关键发现**:
- P07 证明仅需几个 epoch 的 EL2N score 即可有效识别重要样本
- P08 从理论上证明数据修剪可突破 power law scaling，**中等难度样本最有价值**
- P09 (D2 Pruning) 强调难度与多样性需要平衡
- P20 (SWaST) 发现了 **critical double-loss 现象**：同时修剪大量权重和样本会导致重要权重与其支持性样本被同时错误移除，造成不可逆的模型退化

**共识**: 并非所有训练数据都有正面贡献；适度修剪可提升泛化能力。
**争议**: 高修剪率（>70%）下基于评分的方法是否优于随机采样（P15 和相关工作表明不一定）。
**局限**: **绝大多数方法是离线的**——需要在完整数据集上预计算评分，再进行静态选择。真正的在线修剪（训练过程中动态修剪）研究极少。

### 主题 3: 在线/动态样本选择与重加权 (Online/Dynamic Sample Selection & Reweighting)
**状态**: active（2025-2026 新兴热点，尤其是 LLM 场景）
**主导方法**: 基于 loss 的在线重加权，元学习驱动
**论文**: P03, P04, P05, P11, P13, P21, P22

这是与研究方向最直接相关的主题。核心问题是在训练过程中动态调整每个样本的贡献权重。

**关键突破**:
- P04 (Learning to Reweight, ICML 2018) 奠基性工作：通过梯度方向在干净验证集上的表现来元学习样本权重
- P05 揭示了元重加权的 **三阶段动态**：alignment（放大一致样本）→ filtering（噪声权重趋零）→ post-filtering（失去鉴别力）
- P03 首次为 LLM 预训练提供了实例级 loss-based 在线重加权的收敛性理论分析
- P11 (PDS) 将数据选择形式化为最优控制问题，用 Pontryagin 最大值原理推导最优选择策略，可扩展至 400B 参数
- P21 (UDS) 提出无需外部资源的在线批次选择，利用 logit 核范数同时度量 utility 和 diversity

**共识**: 在线动态重加权优于静态等权训练，尤其在数据质量不均匀时。
**争议**: 是否需要干净验证集（P04, P13 需要 vs P03, P21 不需要）；group-level vs instance-level 重加权的效果对比。
**局限**: **现有在线方法主要关注"降权低质量样本"而非"识别并主动抑制有害样本"**。重加权隐含假设有害样本只是"不够有用"，但真正有害的样本（如对抗样本、误导性样本）可能需要完全排除而非仅降低权重。

### 主题 4: 噪声标签学习 (Learning with Noisy Labels)
**状态**: mature（研究成熟，但与在线检测的结合是新方向）
**主导方法**: 样本选择 + 标签修正的混合策略
**论文**: P05, P16, P25（与主题 3 部分重叠）

噪声标签是"有害样本"的一个重要子类。该领域已积累大量方法（如 MixUp、DivideMix、Co-teaching），核心思想是利用"网络先学简单/干净样本"的 early learning 现象进行样本分离。

**与本方向的关系**: 噪声标签检测可视为在线有害样本检测的特例。但噪声标签研究通常假设有害性仅来自标签错误，而更广泛的有害样本还包括特征损坏、分布偏移、对抗扰动等。

### 主题 5: 数据投毒防御 (Data Poisoning Defense)
**状态**: active（安全领域持续关注）
**主导方法**: 基于数据消毒和异常检测
**论文**: P14, P23

数据投毒攻击通过注入恶意样本来降低模型性能或植入后门。在线防御需要在训练过程中实时检测投毒样本。

**关键发现**:
- P14 首次将 influence function 应用于在线学习的投毒防御
- P23 (AGT) 提供了统一的理论认证框架

**局限**: 投毒防御研究通常假设攻击者有特定目标（如降低特定类的精度），而自然有害样本没有这种对抗性结构，检测更困难。

### 主题 6: LLM 预训练数据质量与选择 (LLM Pretraining Data Quality)
**状态**: emerging（2024-2026 快速增长）
**主导方法**: 模型驱动的数据筛选和混合优化
**论文**: P03, P11, P17, P21, P24

随着 LLM 训练规模指数增长，数据质量成为关键瓶颈。该主题关注如何在海量语料中选择高质量数据。

**关键趋势**: 从 rule-based filtering（启发式过滤）向 model-based filtering（模型驱动过滤）转变；从 offline selection（离线选择）向 online selection（在线选择）演进。

## Gap 识别矩阵

| Gap ID | Gap 描述 | 证据论文 | Gap 类型 | 置信度 |
|--------|---------|----------|----------|--------|
| G1 | **在线识别与在线抑制的端到端统一框架缺失** — 现有工作将"识别有害样本"（P01, P02, P10）和"抑制有害样本"（P03, P04, P05）作为两个独立问题研究，缺少将两者统一为实时闭环的框架 | P01, P02, P03, P04 | resolution opportunity | HIGH |
| G2 | **样本有害性的动态性建模不足** — 有害性随训练阶段变化（P05 三阶段动态表明样本相对重要性在训练中剧烈变化），但现有度量多为静态（EL2N、forgetting score 在固定 epoch 计算） | P05, P07, P08 | untested assumption | HIGH |
| G3 | **超越标签噪声的有害样本类型学缺失** — 现有方法主要关注标签噪声和冗余，对更广泛的"有害"（如特征损坏、分布偏移样本、对抗扰动、冗余但误导性的重复样本）缺乏系统分类和针对性检测 | P01, P14, P18 | missing diagnostic | HIGH |
| G4 | **在线检测的计算-精度-延迟三维权衡理论空白** — P02 实现了近零开销但仅限于 Shapley 值，P01 高精度但仅离线，P03 在线但仅基于 loss，缺少刻画三者权衡边界的理论框架 | P01, P02, P03, P11 | overlooked formulation | MEDIUM |
| G5 | **大模型训练中在线有害样本检测的可扩展性瓶颈** — 现有高精度方法（influence function, TRAK）在百亿参数模型上仍不可行，而可扩展方法（loss-based）检测能力粗糙 | P10, P12, P24 | scaling frontier | HIGH |
| G6 | **有害样本抑制策略的系统比较研究缺失** — 删除 vs 降权 vs 修正（label correction）vs 梯度裁剪四种策略在不同有害类型下的最优选择未被系统研究 | P03, P04, P05 | missing diagnostic | MEDIUM |
| G7 | **在线检测信号的理论最优性分析** — 哪些在线可计算信号（loss、gradient norm、gradient direction、logit pattern）是检测有害样本的充分统计量？现有方法基于直觉而非理论最优性 | P01, P07, P11 | overlooked formulation | MEDIUM |
| G8 | **训练早期的有害样本预警机制** — P07 证明几个 epoch 即可通过 EL2N 识别重要样本，但能否在训练最初期（1-2 个 batch）就检测有害样本？这对大规模训练极有价值 | P07, P16 | untested assumption | MEDIUM |
| G9 | **样本间交互效应对有害性的影响** — P20 发现 critical double-loss 表明样本与模型参数之间存在复杂依赖，单个样本的有害性可能依赖于其他样本的存在，但现有方法独立评估每个样本 | P02, P06, P20 | overlooked formulation | MEDIUM |
| G10 | **面向多模态训练的在线有害样本检测** — 多模态模型（如 vision-language models）的训练数据有害性来源更复杂（文图不匹配、模态偏差），但现有在线检测方法几乎全部面向单模态 | P10, P19 | cross-domain transfer | LOW |

## Trajectory Analysis

未执行轨迹追踪。运行 `-- trace: true` 可启用。

## 参考文献

1. Chhabra, A., Li, B., Chen, J., Mohapatra, P., & Liu, H. (2024). Outlier Gradient Analysis: Efficiently Identifying Detrimental Training Samples for Deep Learning Models. ICML 2025. arXiv:2405.03869
2. Wang, J. T., Mittal, P., Song, D., & Jia, R. (2024). Data Shapley in One Training Run. ICLR 2025. arXiv:2406.11011
3. Sow, D., Woisetschläger, H., Bulusu, S., Wang, S., Jacobsen, H.-A., & Liang, Y. (2025). Dynamic Loss-Based Sample Reweighting for Improved LLM Pretraining. arXiv:2502.06733
4. Ren, M., Zeng, W., Yang, B., & Urtasun, R. (2018). Learning to Reweight Examples for Robust Deep Learning. ICML 2018. arXiv:1803.09050
5. Zhang, Y., Holtz, C., Mishne, G., & Cloninger, A. (2025). Revisiting Meta-Learning with Noisy Labels: Reweighting Dynamics and Theoretical Guarantees. arXiv:2510.12209
6. Yang, S., Xie, Z., Peng, H., Xu, M., Sun, M., & Li, P. (2022). Dataset Pruning: Reducing Training Data by Examining Generalization Influence. ICLR 2023. arXiv:2205.09329
7. Paul, M., Ganguli, S., & Dziugaite, G. K. (2021). Deep Learning on a Data Diet: Finding Important Examples Early in Training. NeurIPS 2021. arXiv:2107.07075
8. Sorscher, B., Geirhos, R., Shekhar, S., Ganguli, S., & Morcos, A. S. (2022). Beyond Neural Scaling Laws: Beating Power Law Scaling via Data Pruning. NeurIPS 2022. arXiv:2206.14486
9. D2 Pruning: Message Passing for Balancing Diversity and Difficulty in Data Pruning. ICLR 2024. arXiv:2310.07931
10. Park, S. M., Georgiev, K., Ilyas, A., Leclerc, G., & Madry, A. (2023). TRAK: Attributing Model Behavior at Scale. ICML 2023. arXiv:2303.14186
11. Gu, Y., Dong, L., Wang, H., Hao, Y., Dong, Q., Wei, F., & Huang, M. (2024). Data Selection via Optimal Control for Language Models. ICLR 2025 Oral. arXiv:2410.07064
12. Pan, Y., Lin, H., Ran, Y., et al. (2025). ALinFiK: Learning to Approximate Linearized Future Influence Kernel for Scalable Third-Party LLM Data Valuation. arXiv:2503.01052
13. Shu, J., Xie, Q., Yi, L., Zhao, Q., et al. (2019). Meta-Weight-Net: Learning an Explicit Mapping For Sample Weighting. NeurIPS 2019. arXiv:1902.07379
14. Seetharaman, S., Malaviya, S., KV, R., Shukla, M., & Lodha, S. (2021). Influence Based Defense Against Data Poisoning Attacks in Online Learning. arXiv:2104.13230
15. Zheng, H., Liu, R., Lai, F., & Prakash, A. (2022). Coverage-centric Coreset Selection for High Pruning Rates. ICLR 2023. arXiv:2210.15809
16. Lightweight Dataset Pruning without Full Training via Example Difficulty and Prediction Uncertainty (DUAL). 2025. arXiv:2502.06905
17. When Less is More: Investigating Data Pruning for Pretraining LLMs at Scale. NeurIPS 2024. arXiv:2309.04564
18. Hammoudeh, Z. & Atasever, B. (2023). Training Data Influence Analysis and Estimation: A Survey. Machine Learning, Springer. arXiv:2212.04612
19. Moser, B. B., Shanbhag, A. S., et al. (2025). A Coreset Selection of Coreset Selection Literature: Introduction and Recent Advances. arXiv:2505.17799
20. Wan, W., Yi, F., Zhang, W., Zhou, Q., & Jin, C. (2025). Explore and Establish Synergistic Effects Between Weight Pruning and Coreset Selection (SWaST). arXiv:2511.09901
21. Zou, H., Mao, Y., Qu, Y., Wang, Q., & Ji, X. (2025). Utility-Diversity Aware Online Batch Selection for LLM Supervised Fine-tuning (UDS). arXiv:2510.16882
22. LILAW: Lightweight Learnable Adaptive Weighting to Meta-Learn Sample Difficulty. 2025. arXiv:2509.20786
23. Abstract Gradient Training: A Unified Certification Framework for Data Poisoning, Unlearning, and Differential Privacy. 2025. arXiv:2511.09400
24. Scalable Influence and Fact Tracing for LLM Pretraining (TrackStar). 2024. arXiv:2410.17413
25. Moser, B. B., Nauen, T. C., et al. (2025). SubZeroCore: A Submodular Approach with Zero Training for Coreset Selection. arXiv:2509.21748
