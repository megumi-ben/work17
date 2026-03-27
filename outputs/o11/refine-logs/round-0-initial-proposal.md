# Research Proposal: Order Nullspace Projection — 通过表示空间零空间投影实现冻结语言模型的免训练ICL顺序去偏

## Problem Anchor
- **底线问题**: ICL示例排列变化导致性能从近SOTA到随机猜测波动，现有免训练方法仅在输出logits层校准而不触及表示空间根因。
- **必须解决的瓶颈**: 排列引起的隐状态偏差在表示空间积累，输出层校准无法修复表示层面的任务信号损坏。
- **非目标**: 不追求排列不变架构（需修改模型）；不追求最优排列搜索（计算开销大）；不涉及微调。
- **约束**: 免训练、推理时干预、兼容冻结LLM、额外开销可控（≤5次额外前向传播）。
- **成功条件**: 在多个模型和任务上，排列方差下降≥50%，同时平均准确率不低于最佳单排列。

## Skeleton
- State A: 审稿人知道ICL顺序敏感但不知根因在表示空间哪层、是否可分离、能否免训练修复
- State B: 审稿人相信alignment层是主要受害者，偏移是低秩且与任务正交的，零空间投影可免训练修复
- Path: Step 1(差异化影响) → Step 2(Alignment是受害者) → Step 3(低秩结构) → Step 4(正交性) → Step 5(投影去偏)

## Technical Gap

**现有方法失败点**: Contextual/Batch Calibration在输出logits层操作，本质上是调整决策边界而非修复被排列破坏的表示。当排列导致后层alignment严重偏移时，输出校准只能部分补偿，因为底层表示已丢失排列不变的任务信号。

**朴素方案不足**: (1) 枚举排列取平均——计算开销O(k!)；(2) 随机采样多排列投票——不利用表示空间结构信息；(3) InvICL——需要架构修改，不适用于现有冻结模型。

**缺失机制**: 一种在表示空间中识别并移除排列特异性偏差、同时保留排列不变任务信号的免训练干预方法。

## Method Thesis
- **一句话**: 我们证明ICL排列偏差主要发生在alignment阶段并具有低秩正交结构，据此提出Order Nullspace Projection (ONP)——仅需3-5次swap前向传播即可估计并移除排列干扰子空间，实现冻结LLM的免训练顺序去偏。
- **为何是最小充分干预**: 不改变模型、不增加训练、不枚举排列——仅在关键层做一次线性投影。
- **为何当下可行**: Yang et al. 2025 提供了separability/alignment两阶段框架；Localizing TR/TL 2025 提供了头功能分类；Lost in the Middle at Birth 2026 提供了位置偏差的架构理论——三者汇合使得精确定位+定向干预成为可能。

## Contribution Focus
- **主贡献**: Order Nullspace Projection (ONP) 方法——首个在表示空间（而非输出层）进行免训练排列去偏的方法。
- **支撑贡献**: 排列对separability vs alignment差异化影响的诊断发现——alignment层是主要受害者。
- **明确非贡献**: 不提出新架构；不做排列选择优化；不需要任何训练。

## Proposed Method

### Complexity Budget
- **冻结/复用**: LLM backbone全冻结；Yang 2025的separability/alignment度量直接复用
- **新组件**: (1) Nuisance Basis Estimator（无可训练参数——纯线性代数）(2) Nullspace Projector（无参数）
- **有意排除**: 可训练的去偏网络、排列选择模块、多轮迭代优化

### System Overview
```
输入: prompt P = [demo_1, ..., demo_k, query]

阶段1 — 诊断（离线，一次性）:
  对任意prompt集，生成 M 个相邻swap排列 P'_1, ..., P'_M
  对每个 P'_m 做前向传播，提取层l的query隐状态 h_l(P'_m)
  计算swap差异向量: Δ_m = h_l(P'_m) - h_l(P)
  对Δ矩阵做SVD: [Δ_1; ...; Δ_M] = UΣV^T
  取前r个右奇异向量作为nuisance basis: V_nuis = V[:, :r]

阶段2 — 干预（在线，每次推理）:
  对新prompt做一次前向传播
  在TL-heavy层（alignment layers），投影query隐状态到nuisance的零空间:
    h'_l = h_l - V_nuis V_nuis^T h_l
  继续前向传播得到去偏输出

阶段3 — 验证:
  度量separability（Grassmann距离）和alignment（余弦相似度）在投影前后的变化
  确认: separability保持，alignment跨排列趋于一致
```

### Core Mechanism
- **输入**: 冻结LLM + 一组ICL示例 + query
- **输出**: 去偏后的预测（排列方差降低）
- **关键操作**: 在alignment层（通常为模型后1/3层）的query隐状态上做零空间投影
- **为何是主要新颖性**: 
  (1) 首次将排列偏差定位到特定几何阶段（alignment而非separability）
  (2) 首次证明排列偏差在表示空间具有低秩可分离结构
  (3) 首次在隐状态层面做免训练去偏（而非输出logits）

### Nuisance Basis Estimation 细节
- **swap策略**: 对k个示例，生成M=2k个相邻swap（每对相邻示例交换位置各一次，正反各一次）
- **层选择**: 通过预实验选择alignment开始的层（Yang 2025的方法：CCA alignment score开始上升的层）
- **秩选择**: 通过scree plot或保留解释≥90%swap方差的奇异向量确定r
- **计算开销**: M+1次前向传播（M次swap + 1次原始），SVD的d×M矩阵（d为隐层维度，M≈2k≈10-20）

### 正交性验证
- **假设**: V_nuis ⊥ V_task（nuisance basis与task subspace正交）
- **验证方法**: 
  - 从多排列的正确分类的隐状态提取task subspace（PCA前几个主成分）
  - 计算V_nuis与V_task之间的principal angles
  - 如果最大余弦相似度<0.1，正交假设成立
- **如果正交性不完美**: 使用oblique projection代替正交projection，最小化对task子空间的干扰

### Failure Modes and Diagnostics
- **失败模式1**: Nuisance subspace非低秩 → swap差异分散在高维空间
  - 诊断: scree plot无明显肘部
  - 缓解: 增加swap数量；或改用per-head投影而非per-layer
- **失败模式2**: Nuisance与task子空间不正交 → 投影损害任务性能
  - 诊断: 投影后准确率下降>2%
  - 缓解: 使用oblique projection；减小投影秩r
- **失败模式3**: 跨prompt/跨任务nuisance basis不稳定 → 需每次重新估计
  - 诊断: 不同prompt集的V_nuis相关性低
  - 缓解: 从多个prompt集估计通用basis（类似PCA的训练集）

### Novelty and Elegance Argument
与最近工作的精确区别：
- vs Batch Calibration (2024): BC在logits层做偏差消除 → ONP在隐状态层做偏差消除
- vs Xiang et al. (2024): 需无监督微调对齐表示 → ONP完全免训练
- vs InvICL (2025): 需修改注意力架构 → ONP适用于任何冻结LLM
- vs Concept Erasure (Belrose 2023): 擦除社会偏差概念 → ONP擦除排列干扰方向
- 优雅之处: 整个方法的核心是一个线性代数操作（SVD + projection），没有可训练参数，没有超参数搜索（r由数据自动确定），没有迭代优化。

## Evaluation Sketch
- **验证方式**: 在LLaMA-2-7B, Pythia-6.9B, GPT-2-XL上，对SST-2, AGNews, TREC, DBPedia, CB五个分类任务，测量ONP前后的排列方差和平均准确率。与Contextual Cal., Batch Cal., 多排列投票(k=5)对比。
- **关键指标**: 排列方差降低百分比（主）、平均准确率变化（辅）
- **成功标志**: 排列方差下降≥50%，准确率不降或略升
- **失败标志**: 正交性不成立（余弦>0.3）或投影后准确率下降>3%

## Resource Estimate
- Scale: MEDIUM (3-5 person-weeks)
- Compute: LOW-MEDIUM (单GPU可运行，多GPU加速排列实验)
- Data: Available (标准分类benchmark)
