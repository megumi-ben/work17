# 文献景观图: 面向分布漂移的可校准 Test-Time Adaptation

**日期**: 2026-03-19
**分析论文数**: 25
**数据源**: arXiv API, WebSearch (Google Scholar, Semantic Scholar, ACM DL, OpenReview)

## 概要综述

Test-Time Adaptation (TTA) 已经成为解决分布漂移 (distribution shift) 下模型性能退化的重要范式。自 TENT (Wang et al., 2021) 开创性地提出在测试时通过熵最小化调整 BN 层参数以来，TTA 领域经历了快速发展。当前研究呈现两条主线：**适应效果** (如何在各种分布漂移下稳定适应) 和 **适应可信度** (适应后的预测是否可靠、校准)。

然而，**TTA 与校准 (calibration) 的交叉研究仍处于早期阶段**。现有 TTA 方法（如 TENT、EATA、SAR）主要以熵最小化为目标，这本质上鼓励模型输出更高的置信度——这与校准的目标（置信度应匹配真实准确率）存在根本性张力。少数最近工作（如 EATA-C、CETA、C-TPT）开始显式地将校准纳入 TTA 目标，但尚未形成系统的方法论框架。

从会议分布来看，TTA 核心方法论文集中在 ICML/NeurIPS/ICLR，校准方法论文集中在 ICML/NeurIPS/AAAI，而两者的交叉工作尚少出现在顶会主会。ICML 2025 设有 TTA 专题 Workshop ("Putting Updates to the Test")，表明该领域正处于快速增长期。**校准驱动的 TTA 是一个时机恰当 (timely) 的研究方向**。

## 论文表

| ID | 论文 | 作者 | 年份 | 会议/期刊 | 方法核心 | 关键结果 | 相关度 | 来源 |
|----|------|------|------|-----------|---------|---------|--------|------|
| P01 | TENT: Fully Test-Time Adaptation by Entropy Minimization | Wang et al. | 2021 | ICLR 2021 | 测试时熵最小化，更新 BN 仿射参数 | ImageNet-C SOTA | 核心基线 | web |
| P02 | EATA: Efficient Test-Time Model Adaptation without Forgetting | Niu et al. | 2022 | ICML 2022 | 主动样本选择 + Fisher 正则化防遗忘 | 降低计算成本，缓解灾难性遗忘 | 核心基线 | web |
| P03 | EATA-C: Uncertainty-Calibrated Test-Time Model Adaptation without Forgetting | Tan et al. | 2024/2025 | IEEE TPAMI 2025 | 模型不确定性(子网络分歧) + 数据不确定性(min-max 熵) 解耦校准 | 所有 15 种 corruption 上超越 EATA，校准性显著提升 | **直接相关** | web |
| P04 | SAR: Towards Stable Test-Time Adaptation in Dynamic Wild World | Niu et al. | 2023 | ICLR 2023 (Oral) | Sharpness-aware 可靠熵最小化，过滤梯度噪声样本 | 在混合漂移、小 batch、标签不平衡下稳定适应 | 高度相关 | web |
| P05 | On Pitfalls of Test-Time Adaptation | Zhao et al. | 2023 | ICML 2023 | 系统性 benchmark (TTAB)，揭示 TTA 三大陷阱 | 模型选择极难；无方法能处理所有分布漂移 | 高度相关 | web |
| P06 | CETA: Towards Test Time Adaptation via Calibrated Entropy Minimization | Yang et al. | 2024 | KDD 2024 | 校准的熵损失：同时考虑最大 logit 和次大 logit 的差距 | 在过度自信和欠自信之间取得平衡 | **直接相关** | web |
| P07 | C-TPT: Calibrated Test-Time Prompt Tuning for VLMs via Text Feature Dispersion | Yoon et al. | 2024 | ICLR 2024 | 利用 CLIP 文本特征分散度 (ATFD) 优化提示词校准 | 无需标签数据即可提升 VLM 校准 | **直接相关** | web |
| P08 | α-BN / Core: Test-time Batch Statistics Calibration for Covariate Shift | Zhou et al. | 2022 | NeurIPS 2022 | 混合源域和目标域 BN 统计量的 α-BN 公式 + Core 在线优化 | GTA5→Cityscapes 提升 28.4%→43.9% | 高度相关 | web |
| P09 | TTN: A Domain-Shift Aware Batch Normalization in TTA | Lim et al. | 2023 | ICLR 2023 | 逐层自适应插值 CBN/TBN 统计量 | 在不同漂移强度下自适应 | 相关 | web |
| P10 | CoTTA: Continual Test-Time Domain Adaptation | Wang et al. | 2022 | CVPR 2022 | 权重平均 + 增强平均伪标签 + 随机恢复 | 处理持续变化的目标域 | 相关 | web |
| P11 | RoTTA: Robust Test-Time Adaptation in Dynamic Scenarios | Yuan et al. | 2023 | CVPR 2023 | 类别平衡记忆库 + 时效性 + 鲁棒损失 | 动态场景下的鲁棒适应 | 相关 | web |
| P12 | Test-time Adaptation in Non-stationary Environments | - | 2024 | NeurIPS 2024 | 非平稳环境下的 TTA 理论与方法 | 分析自训练在非平稳流中的退化 | 高度相关 | web |
| P13 | A Comprehensive Survey on TTA under Distribution Shifts | Liang et al. | 2023/2024 | IJCV 2024 | 系统综述：按测试数据形式分类 TTA | 涵盖 batch/online/domain 三类 TTA | 综述参考 | arXiv |
| P14 | Beyond Model Adaptation at Test Time: A Survey | - | 2024 | arXiv preprint | 更广泛视角的 TTA 综述 | 涵盖数据适应、模型适应、推理策略 | 综述参考 | web |
| P15 | MemBN: Robust TTA via Batch Norm with Statistics Memory | - | 2024 | ECCV 2024 | 存储多组 BN 统计量，推理时检索最匹配的 | 解决单 batch 统计不可靠问题 | 相关 | web |
| P16 | InTEnt: Integrated Entropy Weighting for Single Image TTA | Dong et al. | 2024 | arXiv 2024 | 在训练和测试 BN 统计量之间集成，按熵加权 | 单图像医学分割 TTA 提升 2.9% Dice | 相关 | arXiv |
| P17 | AdapTable: TTA for Tabular Data via Shift-Aware Uncertainty Calibrator | Kim et al. | 2024/2025 | arXiv 2024 | 不确定性校准器 + 标签分布处理器的两阶段 TTA | 表格数据 HELOC 提升 16% | **直接相关** | arXiv |
| P18 | Test-time Adaptation with Calibration for Medical Image Classification under Label Distribution Shift | Ma et al. | 2022 | MICCAI 2022 | 分布校准学习多代表性分类器 + 一致性驱动 TTA | 应对标签分布漂移的首个方法 | **直接相关** | arXiv |
| P19 | On Calibration of Modern Neural Networks | Guo et al. | 2017 | ICML 2017 | Temperature Scaling 后处理校准 | 简单有效的校准基线 | 基础参考 | web |
| P20 | GETS: Ensemble Temperature Scaling for GNNs | Zhuang et al. | 2025 | ICLR 2025 (Spotlight) | 节点级 MoE 温度缩放 | ECE 降低 ≥25% | 校准方法参考 | web |
| P21 | Calibration Attention: Instance-wise Temperature Scaling for ViT | - | 2025 | OpenReview 2025 | 从 CLS token 动态预测实例级温度 | 输入自适应校准 | 校准方法参考 | web |
| P22 | Protected TTA via Online Entropy Matching: A Betting Approach | - | 2024 | NeurIPS 2024 | 在线熵匹配提供 TTA 安全保障 | 理论保证的安全 TTA | 高度相关 | web |
| P23 | Calibrated Diverse Ensemble Entropy Minimization for Robust TTA in Prostate Cancer Detection | - | 2024 | MICCAI 2024 | 集成多样性 + 校准的熵最小化 | 医学检测中的鲁棒 TTA | **直接相关** | web |
| P24 | COME: Test-time Adaptation by Conservatively Minimizing Entropy | - | 2024 | arXiv 2024 | 保守熵最小化，避免过度适应 | 更保守的适应策略 | 相关 | web |
| P25 | SDA: Diffusion-driven TTA via Synthetic-Domain Alignment | Guo et al. | 2024 | arXiv 2024 | 扩散模型生成合成域 + 微调源模型对齐 | 分类/分割/MLLM 全面超越 | 新范式参考 | arXiv |

## 主题分析

### 主题 1: 熵最小化 TTA 方法及其稳定性
**状态**: active
**主导范式**: 基于信息熵最小化的自监督 TTA
**论文**: P01, P02, P04, P05, P06, P22, P24

TENT (P01) 开创了通过最小化预测熵来更新 BN 仿射参数的范式。然而，后续研究系统揭示了其局限：(1) 过度自信问题——熵最小化本质上推动模型给出更高置信度，即使预测错误 (P06)；(2) 模型崩溃——噪声样本的梯度可导致模型退化为 trivial 解 (P04)；(3) 灾难性遗忘——在分布内数据上性能下降 (P02)。

SAR (P04) 通过 sharpness-aware 优化和梯度过滤部分解决了稳定性问题。CETA (P06) 首次从校准角度重新审视熵目标，提出同时考虑最大和次大 logit 来平衡过度/欠自信。COME (P24) 采用保守策略限制适应幅度。Protected TTA (P22) 提供了理论安全保障。

**核心共识**: 纯熵最小化不够可靠，需要额外机制约束适应过程。
**开放争论**: 约束应来自数据筛选 (P02, P04)、损失函数设计 (P06)、还是理论框架 (P22)？

### 主题 2: BN 统计量校准与适应
**状态**: active
**主导范式**: 源域/目标域统计量混合或记忆
**论文**: P08, P09, P15, P16

α-BN (P08) 提出了源域和目标域 BN 统计量的线性插值公式，奠定了 BN 校准的基础框架。TTN (P09) 进一步提出逐层自适应的插值系数。MemBN (P15) 使用统计量记忆库来解决小 batch 下统计估计不准的问题。InTEnt (P16) 在训练和测试统计量之间按熵加权集成。

**核心共识**: BN 统计量对 TTA 至关重要，直接使用测试 batch 统计量在 non-i.i.d. 或小 batch 场景下不可靠。
**开放争论**: 最优的统计量混合策略是什么？是否存在理论最优的混合比例？

### 主题 3: 校准感知的 TTA
**状态**: emerging
**主导范式**: 将校准目标显式纳入 TTA 流程
**论文**: P03, P06, P07, P17, P18, P23

这是本研究方向的核心主题。EATA-C (P03) 是最系统的工作，将不确定性分解为模型不确定性（可通过适应减少）和数据不确定性（应保留），设计了分歧损失和 min-max 熵正则化。C-TPT (P07) 在 VLM 的测试时提示调优中引入校准。CETA (P06) 通过修改熵目标来平衡校准。AdapTable (P17) 在表格数据 TTA 中引入不确定性校准器。Ma et al. (P18) 在医学图像分类中应对标签分布漂移的校准问题。

**核心共识**: 适应准确率和校准需要同时优化，但二者可能存在 trade-off。
**开放争论**: (1) 如何在无标签条件下评估校准质量？(2) 什么是 TTA 场景下的最优校准指标？(3) 是否应该对高不确定性样本"拒绝预测"而非强行适应？

### 主题 4: 持续/非平稳环境下的 TTA
**状态**: active
**主导范式**: 记忆机制 + 抗遗忘策略
**论文**: P10, P11, P12

CoTTA (P10) 和 RoTTA (P11) 分别从伪标签质量和记忆库设计角度解决持续变化的目标域问题。NeurIPS 2024 的工作 (P12) 提供了非平稳环境下 TTA 的理论分析。

**核心共识**: 非平稳流中的误差累积是核心挑战，简单的自训练会随时间退化。
**开放争论**: 何时应该"重置"模型？校准信号能否作为重置触发器？

### 主题 5: 后处理校准方法
**状态**: mature → 向 instance-wise/adaptive 方向演进
**主导范式**: Temperature Scaling 及其变体
**论文**: P19, P20, P21

从经典的 Temperature Scaling (P19) 出发，最近工作向实例级 (P21)、节点级 (P20) 的自适应校准方向发展。这些方法需要标注验证集来拟合参数，在纯 TTA 场景下（无标签）面临根本限制。

**核心共识**: 全局温度缩放在分布漂移下失效，需要更自适应的策略。
**开放争论**: 能否将后处理校准与 TTA 过程统一？是否可以用测试数据的自监督信号替代标注验证集？

### 主题 6: 新范式 TTA
**状态**: emerging
**主导范式**: 适应输入而非模型权重
**论文**: P25

SDA (P25) 代表了 TTA 的新范式——通过扩散模型转换输入数据来适应，而非修改模型参数。这种范式对校准的影响尚未被研究。

**核心共识**: 输入适应避免了模型参数更新带来的不稳定性。
**开放争论**: 输入适应是否天然保持更好的校准？

## Gap Identification Matrix

| Gap ID | Gap 描述 | 证据论文 | Gap 类型 | 置信度 |
|--------|---------|---------|---------|--------|
| G1 | **TTA 中缺乏在线校准质量评估机制**：现有校准感知 TTA 方法（P03, P06）在训练时引入校准目标，但没有方法能在测试时实时监测并调节校准质量，因为传统校准指标（ECE）需要标签 | P03, P06, P22 | missing diagnostic | HIGH |
| G2 | **熵最小化与校准的理论矛盾未被形式化**：熵最小化鼓励过度自信，校准要求匹配真实准确率，二者存在根本张力，但缺乏理论分析来量化这种 trade-off 并指导最优损失设计 | P01, P03, P06 | untested assumption | HIGH |
| G3 | **非平稳环境下的校准维持问题未被研究**：持续 TTA 方法（P10, P11, P12）只关注准确率维持，没有考虑校准在时间域上的退化（calibration drift） | P10, P11, P12, P03 | cross-domain transfer | HIGH |
| G4 | **后处理校准方法未与 TTA 统一**：实例级温度缩放 (P21) 等新型校准方法需要标注验证集，尚未有工作将其适配为 TTA 兼容的无监督版本 | P19, P20, P21, P03 | overlooked formulation | MEDIUM |
| G5 | **TTA 中缺乏选择性预测/拒绝预测机制**：当校准信号表明预测不可靠时，应该允许模型"拒绝"给出预测而非强行输出，但现有 TTA 框架缺乏这种设计 | P03, P04, P05 | missing diagnostic | HIGH |
| G6 | **BN 统计量校准 (P08) 与预测校准 (P03) 的联合优化缺失**：BN 统计量的 α 混合比例影响特征分布，进而影响预测校准，但两者是独立优化的 | P08, P09, P03 | overlooked formulation | MEDIUM |
| G7 | **校准感知 TTA 在大规模视觉基础模型 (ViT, CLIP) 上的验证不足**：EATA-C 仅在 ResNet-50 和 ViT-Base 上验证，C-TPT 仅针对 CLIP；在更大模型和更多模态上的效果未知 | P03, P07, P05 | scaling frontier | MEDIUM |
| G8 | **标签分布漂移下的 TTA 校准**：多数 TTA 工作关注协变量漂移（输入分布变化），但标签/先验分布漂移下的校准问题仅有 P18 初步探索 | P17, P18 | cross-domain transfer | MEDIUM |
| G9 | **扩散驱动 TTA (P25) 等新范式对校准的影响未知**：输入适应范式是否天然保持更好的校准？这是一个完全未被探索的问题 | P25 | untested assumption | LOW |
| G10 | **校准指标在 TTA 场景下的适用性分析缺失**：ECE 在有限样本和分布漂移下的统计性质存疑，TTA 场景需要新的校准诊断工具 | P05, P19 | missing diagnostic | MEDIUM |

## Trajectory Analysis

未执行轨迹追踪 (Trajectory tracing was not performed)。运行 `-- trace: true` 以启用。

## 参考文献

1. Wang, D., Shelhamer, E., Liu, S., Olshausen, B., & Darrell, T. (2021). Tent: Fully Test-Time Adaptation by Entropy Minimization. ICLR 2021. https://arxiv.org/abs/2006.10726
2. Niu, S., Wu, J., Zhang, Y., et al. (2022). Efficient Test-Time Model Adaptation without Forgetting. ICML 2022. https://proceedings.mlr.press/v162/niu22a.html
3. Tan, M., et al. (2024). Uncertainty-Calibrated Test-Time Model Adaptation without Forgetting. IEEE TPAMI 2025. https://arxiv.org/abs/2403.11491
4. Niu, S., Wu, J., Zhang, Y., et al. (2023). Towards Stable Test-Time Adaptation in Dynamic Wild World (SAR). ICLR 2023 (Oral). https://arxiv.org/abs/2302.12400
5. Zhao, H., Liu, Y., Alahi, A., & Lin, T. (2023). On Pitfalls of Test-Time Adaptation. ICML 2023. https://arxiv.org/abs/2306.03536
6. Yang, H., Wang, M., Jiang, J., & Zhou, Y. (2024). Towards Test Time Adaptation via Calibrated Entropy Minimization (CETA). KDD 2024. https://dl.acm.org/doi/10.1145/3637528.3671672
7. Yoon, H.S., et al. (2024). C-TPT: Calibrated Test-Time Prompt Tuning for VLMs. ICLR 2024. https://arxiv.org/abs/2403.14119
8. Zhou, K., et al. (2022). Test-time Batch Statistics Calibration for Covariate Shift (α-BN/Core). NeurIPS 2022. https://arxiv.org/abs/2110.04065
9. Lim, H., et al. (2023). TTN: A Domain-Shift Aware Batch Normalization in TTA. ICLR 2023. https://arxiv.org/abs/2302.05155
10. Wang, Q., et al. (2022). Continual Test-Time Domain Adaptation (CoTTA). CVPR 2022. https://arxiv.org/abs/2203.13591
11. Yuan, L., Xie, B., & Li, S. (2023). Robust Test-Time Adaptation in Dynamic Scenarios (RoTTA). CVPR 2023.
12. Test-time Adaptation in Non-stationary Environments. NeurIPS 2024.
13. Liang, J., He, R., & Tan, T. (2023). A Comprehensive Survey on TTA under Distribution Shifts. IJCV 2024. https://arxiv.org/abs/2303.15361
14. Beyond Model Adaptation at Test Time: A Survey. arXiv 2024. https://arxiv.org/abs/2411.03687
15. MemBN: Robust TTA via Batch Norm with Statistics Memory. ECCV 2024.
16. Dong, H., et al. (2024). InTEnt: Integrated Entropy Weighting for Single Image TTA. arXiv 2024. https://arxiv.org/abs/2402.09604
17. Kim, C., et al. (2024). AdapTable: TTA for Tabular Data via Shift-Aware Uncertainty Calibrator. arXiv 2024. https://arxiv.org/abs/2407.10784
18. Ma, W., et al. (2022). Test-time Adaptation with Calibration for Medical Image Classification under Label Distribution Shift. MICCAI 2022. https://arxiv.org/abs/2207.00769
19. Guo, C., Pleiss, G., Sun, Y., & Weinberger, K.Q. (2017). On Calibration of Modern Neural Networks. ICML 2017.
20. Zhuang, D., et al. (2025). GETS: Ensemble Temperature Scaling for GNNs. ICLR 2025. https://arxiv.org/abs/2410.09570
21. Calibration Attention: Instance-wise Temperature Scaling for ViT. OpenReview 2025.
22. Protected TTA via Online Entropy Matching: A Betting Approach. NeurIPS 2024.
23. Calibrated Diverse Ensemble Entropy Minimization for Robust TTA. MICCAI 2024.
24. COME: Test-time Adaptation by Conservatively Minimizing Entropy. arXiv 2024. https://arxiv.org/abs/2410.10894
25. Guo, J., et al. (2024). SDA: Diffusion-driven TTA via Synthetic-Domain Alignment. arXiv 2024. https://arxiv.org/abs/2406.04295
