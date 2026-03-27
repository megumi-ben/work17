# 文献景观图：上下文学习（ICL）中示例顺序敏感性的几何拓扑解析与免训练去偏

**日期**: 2026-03-18
**分析论文数**: 25
**数据来源**: web (arXiv, Semantic Scholar, Google Scholar, ACL Anthology, OpenReview)

## 摘要综述

上下文学习（In-Context Learning, ICL）的示例顺序敏感性是当前 LLM 研究中一个被广泛关注但尚未彻底解决的问题。自 Lu et al. (2022) 发现不同排列可导致近SOTA到随机猜测的性能波动以来，研究沿三条主线展开：(1) **现象刻画与偏差来源**——从 recency bias、majority label bias 到 causal masking 导致的位置偏差，近期工作甚至证明 U 形位置偏差在训练前就已存在于模型架构中；(2) **机制解析**——通过 induction heads、function vectors、task vectors 和 hidden state geometry 等视角理解 ICL 的内部工作机制，但这些工作尚未系统性地将顺序敏感性与表示空间几何结构联系起来；(3) **去偏方法**——从 contextual calibration 到 batch calibration，从对比学习到排列不变架构，但现有方法要么需要微调，要么仅在输出层做校准而不触及表示空间的根因。

**关键缺口**：目前缺乏一个从几何/拓扑视角统一解释顺序敏感性如何在表示空间中产生、传播和积累的理论框架，以及基于此框架的免训练去偏方法。这正是本研究方向的核心机会。

## 论文表

| ID | 论文 | 作者 | 年份 | 会议 | 方法 | 关键结果 | 相关性 | 来源 |
|----|------|------|------|------|------|----------|--------|------|
| P01 | Fantastically Ordered Prompts and Where to Find Them | Lu, Bartolo, Moore, Riedel, Stenetorp | 2022 | ACL | 基于熵统计的排列选择 | 不同排列导致近SOTA到随机猜测波动；entropy-based选择提升13% | 奠基性工作，首次系统研究ICL顺序敏感性 | web |
| P02 | Calibrate Before Use: Improving Few-Shot Performance of Language Models | Zhao, Wallace, Feng, Klein, Singh | 2021 | ICML | Contextual calibration（内容无关输入估计偏差） | 识别majority label bias、recency bias、common token bias；校准后提升30% | 首次识别ICL三大偏差来源 | web |
| P03 | Addressing Order Sensitivity of In-Context Demonstration Examples in Causal Language Models | Xiang, Yan, Gui, He | 2024 | ACL Findings | 对比学习 + 一致性损失对齐不同位置表示 | CausalLM比PrefixLM更敏感；因果注意力掩码导致不同位置感受野不同 | 直接相关：分析因果掩码导致的表示差异，但需要微调 | web |
| P04 | Rethinking Invariance in In-Context Learning | Fang, Wang, Gatmiry, Fang, Wang | 2025 | ICLR | InvICL：满足信息不泄漏+上下文相互依赖的排列不变ICL | 超越已有不变性和非不变性方法 | 直接相关：排列不变性架构设计，但需要架构修改 | web |
| P05 | On the Emergence of Position Bias in Transformers | Wu et al. | 2025 | ICLR/ICML | 图论框架分析多层注意力的位置偏差 | 因果掩码固有偏向早期位置；与RoPE的竞争效应 | 高度相关：从图论角度解析位置偏差的涌现机制 | web |
| P06 | Lost in the Middle at Birth: An Exact Theory of Transformer Position Bias | (anonymous) | 2026 | arXiv preprint | 精确数学理论：因果掩码→Primacy Tail，残差连接→Recency Delta | U形位置偏差在初始化时就存在；训练不能克服拓扑谷 | 高度相关：证明位置偏差是架构拓扑性质，非训练产物 | web |
| P07 | A Residual-Aware Theory of Position Bias in Transformers | (anonymous) | 2026 | arXiv preprint | 残差连接对位置偏差的理论分析 | 残差连接保证recency bias；与因果掩码的primacy bias共同塑造U形 | 补充P06的理论框架 | web |
| P08 | Unifying Attention Heads and Task Vectors via Hidden State Geometry in ICL | Yang et al. | 2025 | NeurIPS | 隐状态几何分析：separability + alignment两阶段 | 早期层产生可分离性（Previous Token Heads），后期层产生对齐（Induction Heads + task vectors） | 高度相关：ICL隐状态几何的层级演化机制 | web |
| P09 | The Atlas of In-Context Learning: How Attention Heads Shape ICL Retrieval Augmentation | (anonymous) | 2025 | NeurIPS | 系统性注意力头图谱 | 不同类型注意力头在ICL中的角色图谱 | 相关：ICL机制的注意力头层面解析 | web |
| P10 | Localizing Task Recognition and Task Learning in ICL via Attention Head Analysis | (anonymous) | 2025 | arXiv | 区分TR heads和TL heads | TR heads对齐隐状态与任务子空间；TL heads在子空间内旋转向正确标签 | 高度相关：几何视角的任务识别与学习机制 | web |
| P11 | Batch Calibration: Rethinking Calibration for ICL and Prompt Engineering | Han et al. | 2024 | ICLR | 批量校准消除上下文偏差 | 零样本、仅推理时、几乎无额外开销 | 相关：免训练校准方法，但在输出层操作 | web |
| P12 | A Study on the Calibration of In-context Learning | Zhang et al. | 2024 | NAACL | 系统研究ICL校准特性 | 示例增多时准确率↑但校准先恶化再改善 | 相关：ICL校准的经验性发现 | web |
| P13 | Enhancing In-context Learning via Linear Probe Calibration | Abbas et al. | 2024 | AISTATS | 线性探针校准，免微调 | 线性探针作为校准层 | 相关：免训练校准方法 | web |
| P14 | Surprise Calibration for Better In-Context Learning | (anonymous) | 2025 | EMNLP | 基于surprise信号的校准 | 预测与真实标签不匹配产生surprise→行为漂移 | 相关：新颖的校准视角 | web |
| P15 | Debiasing In-Context Learning by Instructing LLMs How to Follow Demonstrations | Li et al. | 2024 | ACL Findings | 指令引导去偏 | 通过指令减轻示例偏差 | 相关：去偏方法，但依赖提示工程 | web |
| P16 | Optimizing Example Ordering for In-Context Learning | (anonymous) | 2025 | arXiv | 基于对数概率的排列评分与选择 | 6-10.5个百分点的一致提升 | 相关：运行时排列优化，但计算开销随示例数增长 | web |
| P17 | Order Matters: Rethinking Prompt Construction in In-Context Learning | (anonymous) | 2025 | arXiv | 系统比较选择效应vs排序效应 | 排序方差可比于不同示例集的方差 | 相关：排序效应的经验性深度分析 | web |
| P18 | In-Context Example Ordering Guided by Label Distributions | (anonymous) | 2024 | arXiv | 基于标签分布的排序策略 | 标签分布引导的排序改善ICL | 相关：启发式排序方法 | web |
| P19 | In-context Learning and Induction Heads | Olsson et al. | 2022 | Transformer Circuits | Induction heads的发现与分析 | ICL能力与induction heads的形成相关 | 基础性工作：ICL核心机制 | web |
| P20 | Hidden Holes: Topological Aspects of Language Models | Fitz, Romero, Schneider | 2024 | arXiv | Persistent homology分析LM隐状态 | 深层表示在训练中发展复杂拓扑结构；引入"perforation"度量 | 高度相关：拓扑分析方法直接适用于ICL表示分析 | web |
| P21 | Lost in the Middle: How Language Models Use Long Contexts | Liu et al. | 2023 | TACL | 经验性分析LLM对长上下文的位置偏差 | 中间位置信息检索准确率显著下降（U形曲线） | 基础性工作：位置偏差的经验证据 | web |
| P22 | In-context Vectors: Making ICL More Effective and Controllable Through Latent Space Steering | Liu et al. | 2024 | arXiv | 从示例前向传播提取in-context vectors用于潜空间引导 | 不需要示例即可复现ICL行为 | 相关：ICL的潜空间表示与操控 | web |
| P23 | A Survey on In-context Learning | Dong et al. | 2023 | arXiv | 全面综述ICL | 系统梳理ICL的训练、推理、分析视角 | 背景综述 | web |
| P24 | The Origins of Representation Manifolds in LLMs | (anonymous) | 2025 | arXiv | LLM表示流形的起源分析 | LLM编码连续语义变量为流形；特征表示是从概念度量空间到表示空间的同胚映射 | 高度相关：表示空间的几何/拓扑结构理论 | web |
| P25 | Revisiting In-Context Learning Inference Circuit in Large Language Models | (anonymous) | 2025 | ICLR | ICL推理电路分析 | 分解ICL为原子操作：编码、任务识别、预测 | 相关：ICL内部机制的模块化理解 | web |

## 主题分析

### 主题1：ICL顺序敏感性的现象刻画与偏差分类
**状态**: active
**主导方法**: 经验性分析 + 偏差分类学
**论文**: P01, P02, P17, P18, P21

自 Lu et al. (P01) 首次系统揭示 ICL 顺序敏感性以来，Zhao et al. (P02) 进一步将偏差分解为 majority label bias、recency bias 和 common token bias。后续工作 (P17) 发现排序效应可与示例选择效应相当，P18 则提出基于标签分布的排序优化。Liu et al. (P21) 从长上下文视角发现了 "lost in the middle" 的 U 形偏差模式。

**共识**：顺序敏感性是普遍存在的，且在不同模型、不同规模、不同任务中表现不一致。好的排列与差的排列之间的性能差异可达SOTA到随机猜测的全幅。

**争议**：排序效应的相对重要性（vs 示例选择）是否被低估？大模型是否自然缓解了顺序敏感性？

### 主题2：位置偏差的理论解析（因果掩码与架构拓扑）
**状态**: active（2025-2026 快速发展）
**主导方法**: 图论分析 + 精确数学理论
**论文**: P03, P05, P06, P07

这一新兴主题在 2025-2026 年快速发展。Xiang et al. (P03) 首先指出因果注意力掩码导致不同位置具有不同感受野。Wu et al. (P05) 建立图论框架，量化因果掩码如何固有偏向早期位置。最重要的突破来自 P06，证明 U 形位置偏差在初始化时（Step 0）就已存在——因果掩码代数上保证了 Primacy Tail（对数发散），残差连接保证了 Recency Delta（O(1)锚点），两者之间是一个"阶乘死区"。P07 从残差连接视角补充了这一理论。

**关键发现**：位置偏差不是训练的产物，而是架构的拓扑性质。标准预训练无法克服这一拓扑谷。

**开放问题**：这些理论尚未与 ICL 的具体任务执行机制（如 induction heads）联系起来；也未提出基于理论的去偏方案。

### 主题3：ICL内部机制与隐状态几何
**状态**: active
**主导方法**: 注意力头分析 + 隐状态几何 + 因果干预
**论文**: P08, P09, P10, P19, P22, P25

从 Olsson et al. (P19) 发现 induction heads 是 ICL 核心机制以来，研究逐渐深入到几何层面。Yang et al. (P08) 提出统一框架，揭示 ICL 涉及两阶段几何演化：早期层通过 Previous Token Heads 产生 separability（可分离性），后期层通过 Induction Heads 和 task vectors 产生 alignment（对齐）。P10 进一步区分了 TR heads（将隐状态投影到任务子空间）和 TL heads（在子空间内旋转向正确标签）。P22 展示了从示例中提取 in-context vectors 用于潜空间引导。

**关键发现**：ICL 在表示空间中有清晰的几何结构演化，且不同功能由不同类型的注意力头承担。

**缺口**：这些几何分析尚未系统研究排列变化如何改变隐状态的几何结构（separability、alignment 如何随排列变化？），也未将拓扑工具（如 persistent homology）应用于此。

### 主题4：ICL校准与去偏方法
**状态**: active
**主导方法**: 输出层校准 / 对比学习 / 架构修改
**论文**: P02, P03, P04, P11, P12, P13, P14, P15, P16

去偏方法可分三类：(a) 输出层校准——Contextual Calibration (P02)、Batch Calibration (P11)、Linear Probe Calibration (P13)、Surprise Calibration (P14)，均在输出logits层面操作，免训练但不触及表示空间根因；(b) 微调方法——对比学习对齐 (P03)，有效但需要训练；(c) 架构修改——InvICL (P04)，实现排列不变但需修改注意力机制。运行时优化 (P16) 通过枚举排列选最优，但计算开销大。

**共识**：免训练方法更实用但效果有限；微调和架构修改效果好但部署成本高。

**关键缺口**：缺乏在表示空间（而非输出空间）进行免训练几何干预的方法——即直接在隐状态层面消除排列导致的几何偏差。

### 主题5：神经网络表示的拓扑分析
**状态**: emerging
**主导方法**: Persistent homology + 流形分析
**论文**: P20, P24

Fitz et al. (P20) 首次将 persistent homology 应用于语言模型隐状态，发现深层表示在训练中发展复杂拓扑结构（"perforation"），但浅层嵌入的拓扑基本不变。P24 研究了 LLM 表示流形的起源，发现特征表示可形式化为从概念度量空间到表示空间的同胚映射。

**关键发现**：拓扑分析工具可以揭示传统线性探针无法捕捉的表示结构信息。

**缺口**：这些工具尚未被应用于分析 ICL 顺序敏感性——即不同排列下隐状态拓扑结构的变化。这是一个明显的交叉应用机会。

## Gap Identification Matrix

| Gap ID | Gap 描述 | 证据论文 | Gap 类型 | 置信度 |
|--------|----------|----------|----------|--------|
| G1 | 缺乏从几何/拓扑视角统一解释ICL顺序敏感性如何在表示空间中产生、传播和积累的理论框架。位置偏差理论(P05,P06)和隐状态几何(P08,P10)是两条平行线，尚未交叉。 | P05, P06, P08, P10 | resolution opportunity | HIGH |
| G2 | Persistent homology等拓扑工具(P20)从未被用于分析ICL中不同排列导致的隐状态拓扑变化（如Betti数、persistence diagram的排列依赖性）。 | P08, P20, P24 | cross-domain transfer | HIGH |
| G3 | 现有免训练去偏方法(P02,P11,P13)均在输出logits层操作，缺乏在表示空间/隐状态层面进行免训练几何干预（如投影、旋转、正则化）的方法。 | P02, P03, P04, P11 | overlooked formulation | HIGH |
| G4 | Separability和alignment两阶段机制(P08)在不同排列下如何变化？是separability先崩溃还是alignment先偏移？缺乏系统性的排列-几何因果实验。 | P08, P01, P03 | untested assumption | HIGH |
| G5 | 因果掩码的拓扑死区理论(P06)预测中间位置示例的梯度信息结构性弱——但这一理论对ICL推理时（非训练时）不同位置示例的表示质量有何具体影响尚不清楚。 | P06, P21, P08 | untested assumption | MEDIUM |
| G6 | InvICL(P04)等排列不变架构从设计上消除了顺序敏感性，但其信息处理效率是否受损？排列不变是否必然牺牲某些位置编码带来的有用归纳偏置？ | P04, P05 | untested assumption | MEDIUM |
| G7 | P10揭示TR heads和TL heads有不同的几何操作（投影vs旋转），但这些操作的排列敏感性是否不同？是否可以仅对排列敏感的头做干预？ | P10, P08 | missing diagnostic | MEDIUM |
| G8 | 缺乏一个标准化的benchmark来衡量ICL顺序去偏的效果——现有工作使用不同数据集、不同评估指标、不同模型，难以横向比较。 | P01, P03, P04, P16 | missing diagnostic | MEDIUM |
| G9 | 在长上下文ICL（>10个示例）中顺序敏感性是否质变而非量变？长上下文的拓扑结构是否有特殊性质？ | P17, P21 | scaling frontier | MEDIUM |
| G10 | 将in-context vectors(P22)或function vectors的提取与排列无关性结合——从多个排列中提取排列不变的task representation——是否可行？ | P22, P08, P10 | overlooked formulation | MEDIUM |

## Trajectory Analysis

本次调研未启用深度轨迹追踪（trajectory tracing）。以下基于论文分布的初步观察：

- **位置偏差理论**方向在 2025-2026 年加速发展，从经验到理论的转变明显（P05→P06→P07），呈收敛趋势。
- **隐状态几何**方向以 NeurIPS 2025 为标志进入成熟期（P08），可能很快扩展到更多分析视角。
- **拓扑分析 × NLP** 仍处于早期（P20），但基础工具已就绪，存在交叉应用窗口。
- 整体趋势：从"观察现象→分类偏差→设计启发式→建立理论→几何/拓扑统一框架"的演进路径正在形成，但最后一步尚未完成。

## 参考文献

1. Lu, Y., Bartolo, M., Moore, A., Riedel, S., & Stenetorp, P. (2022). Fantastically Ordered Prompts and Where to Find Them: Overcoming Few-Shot Prompt Order Sensitivity. ACL 2022. https://arxiv.org/abs/2104.08786
2. Zhao, T. Z., Wallace, E., Feng, S., Klein, D., & Singh, S. (2021). Calibrate Before Use: Improving Few-Shot Performance of Language Models. ICML 2021. https://arxiv.org/abs/2102.09690
3. Xiang, Y., Yan, H., Gui, L., & He, Y. (2024). Addressing Order Sensitivity of In-Context Demonstration Examples in Causal Language Models. ACL Findings 2024. https://arxiv.org/abs/2402.15637
4. Fang, L., Wang, Y., Gatmiry, K., Fang, L., & Wang, Y. (2025). Rethinking Invariance in In-Context Learning. ICLR 2025. https://arxiv.org/abs/2505.04994
5. Wu, X. et al. (2025). On the Emergence of Position Bias in Transformers. ICLR 2025. https://arxiv.org/abs/2502.01951
6. (2026). Lost in the Middle at Birth: An Exact Theory of Transformer Position Bias. arXiv preprint. https://arxiv.org/abs/2603.10123
7. (2026). A Residual-Aware Theory of Position Bias in Transformers. arXiv preprint. https://arxiv.org/abs/2602.16837
8. Yang, H. et al. (2025). Unifying Attention Heads and Task Vectors via Hidden State Geometry in In-Context Learning. NeurIPS 2025. https://arxiv.org/abs/2505.18752
9. (2025). The Atlas of In-Context Learning: How Attention Heads Shape In-Context Retrieval Augmentation. NeurIPS 2025. https://arxiv.org/abs/2505.15807
10. (2025). Localizing Task Recognition and Task Learning in ICL via Attention Head Analysis. arXiv preprint. https://arxiv.org/abs/2509.24164
11. Han, S. et al. (2024). Batch Calibration: Rethinking Calibration for In-Context Learning and Prompt Engineering. ICLR 2024. https://arxiv.org/abs/2309.17249
12. Zhang, P. et al. (2024). A Study on the Calibration of In-context Learning. NAACL 2024. https://aclanthology.org/2024.naacl-long.340/
13. Abbas, M. et al. (2024). Enhancing In-context Learning via Linear Probe Calibration. AISTATS 2024.
14. (2025). Surprise Calibration for Better In-Context Learning. EMNLP 2025.
15. Li, S. et al. (2024). Debiasing In-Context Learning by Instructing LLMs How to Follow Demonstrations. ACL Findings 2024. https://aclanthology.org/2024.findings-acl.430/
16. (2025). Optimizing Example Ordering for In-Context Learning. arXiv preprint. https://arxiv.org/abs/2501.15030
17. (2025). Order Matters: Rethinking Prompt Construction in In-Context Learning. arXiv preprint. https://arxiv.org/abs/2511.09700
18. (2024). In-Context Example Ordering Guided by Label Distributions. arXiv preprint. https://arxiv.org/abs/2402.11447
19. Olsson, C. et al. (2022). In-context Learning and Induction Heads. Transformer Circuits. https://transformer-circuits.pub/2022/in-context-learning-and-induction-heads/
20. Fitz, S., Romero, P., & Schneider, J. J. (2024). Hidden Holes: Topological Aspects of Language Models. arXiv preprint. https://arxiv.org/abs/2406.05798
21. Liu, N. F. et al. (2023). Lost in the Middle: How Language Models Use Long Contexts. TACL 2023.
22. Liu, S. et al. (2024). In-context Vectors: Making ICL More Effective and Controllable Through Latent Space Steering. https://arxiv.org/abs/2311.06668
23. Dong, Q. et al. (2023). A Survey on In-context Learning. arXiv preprint. https://arxiv.org/abs/2301.00234
24. (2025). The Origins of Representation Manifolds in Large Language Models. arXiv preprint. https://arxiv.org/abs/2505.18235
25. (2025). Revisiting In-Context Learning Inference Circuit in Large Language Models. ICLR 2025. https://arxiv.org/abs/2410.13981
