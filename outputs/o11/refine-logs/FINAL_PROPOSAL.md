# Research Proposal: Order Nullspace Projection (ONP) — 通过表示空间零空间投影实现冻结语言模型的免训练ICL顺序去偏

## Problem Anchor
- **底线问题**: ICL示例排列变化导致性能从近SOTA到随机猜测波动，现有免训练方法仅在输出logits层校准而不触及表示空间根因。
- **必须解决的瓶颈**: 排列引起的隐状态偏差在表示空间积累，输出层校准无法修复表示层面的任务信号损坏。
- **非目标**: 不追求排列不变架构（需修改模型）；不追求最优排列搜索（计算开销大）；不涉及微调。
- **约束**: 免训练、推理时干预、兼容冻结开放权重LLM、固定demo集场景。
- **成功条件**: 在多个模型和任务上，排列方差下降≥50%，同时平均准确率不低于最佳输出层校准方法。

## 单一贡献
**Order Nullspace Projection (ONP)**: 首个在表示空间（而非输出logits）进行免训练ICL排序去偏的方法。通过少量swap的隐状态差异估计低秩排列干扰子空间，在alignment层做零空间投影移除排列偏差。

支撑分析（动机，非独立贡献）：alignment层比separability层对排列显著更敏感——解释了为什么输出层校准效果有限。

## Method Thesis
ICL排列偏差在模型后层（alignment layers）形成共享的低秩nuisance subspace。ONP利用少量无标签校准查询的swap差异估计此子空间，然后在推理时做零空间投影免训练地移除排列偏差。关键发现是该nuisance subspace可从局部swap迁移到未见的随机排列和未见的查询。

## ONP 精确协议

### 符号
- Demo集 S = {demo_1, ..., demo_k}（固定）
- 校准池 Q_cal = {q_1, ..., q_C}（C=5-10个无标签查询，来自任务输入分布）
- 干预层: L-1, L（模型最后2层）

### Step 1: Nuisance Basis Estimation（离线，per demo-set）

对每个校准查询 q_c ∈ Q_cal:
1. 构造 prompt P_c = [S; q_c]，前向传播 → 记录层L-1和L中最后query token的hidden state: h_orig^(l)(q_c)
2. 从k-1个可能的相邻对中随机采样3个，交换得 S'_1, S'_2, S'_3
3. 前向传播 [S'_j; q_c], j=1,2,3 → h_j^(l)(q_c)
4. 差异向量: δ_{c,j}^(l) = h_j^(l)(q_c) - h_orig^(l)(q_c)

对每层 l ∈ {L-1, L}:
5. 堆叠所有差异: D^(l) = [δ_{1,1}^(l); ...; δ_{C,3}^(l)] ∈ R^{3C × d}
6. SVD: D^(l) = U Σ V^T
7. 秩选择: r^(l) = count(σ_i > 0.3 × σ_1), 上限 r ≤ 2
8. V_nuis^(l) = V[:, :r^(l)] ∈ R^{d × r^(l)}

缓存 {V_nuis^(L-1), V_nuis^(L)}，per demo-set复用。

**总离线开销**: C × 4 次前向传播（C=5时为20次），一次性摊销到所有测试查询。

### Step 2: Nullspace Projection（在线，per query）

对每个新测试查询 q_test（不在Q_cal中）:
1. 标准前向传播 [S; q_test]
2. 在层L-1和L，hook最后query token的hidden state h^(l):
   h'^(l) = h^(l) - V_nuis^(l) (V_nuis^(l))^T h^(l)
3. 用h'^(l)替换h^(l)，继续前向传播 → 去偏输出

**每查询额外开销**: 零（两次O(d×r)矩阵乘法，使用缓存的basis）。

### 所有设计选择（固定，无需调优）
- 隐状态: 最后query token, pre-verbalizer, 层L-1和L
- 校准池: 5-10个无标签查询（无需标签）
- 每个校准查询的swap数: 3次随机相邻swap
- 秩: r ≤ 2, 由 σ > 0.3 × σ_1 自动确定
- 每层独立 V_nuis^(l)
- 算法中无基于准确率的回退分支

### 诊断动机（分析，非独立贡献）
- Separability（任务子空间形成，早-中层）: 跨排列稳定
- Alignment（标签读出旋转，最后几层）: 跨排列剧烈变化
- 因此: 排序偏差集中在alignment层 → 定向干预
- 低秩证据: 如果3C个swap差异（C=5 → 15个向量）坍塌到r≤2个主方向，nuisance确实低维

### Failure Modes（后验分析，非算法分支）
1. 无主导奇异值 → 报告阴性发现（排列偏差是高秩的，投影方法不适用——对领域有价值的发现）
2. 投影后准确率下降 → 报告nuisance与task子空间重叠的证据（同样有价值）

### 新颖性与定位
- **定位**: 激活空间nuisance removal for ICL，承接representation engineering (Zou et al. 2023)和activation steering (Turner et al. 2023)的范式，但专门针对排序偏差
- vs Batch Calibration (ICLR 2024): logits层 → 隐状态层
- vs Xiang et al. (ACL 2024): 需微调 → 免训练
- vs InvICL (ICLR 2025): 需改架构 → 冻结LLM兼容
- **优雅性**: 整个方法 = 1次SVD + 1次投影/层，零可训练参数，零超参搜索

## 评估计划

### 主实验: 跨查询迁移测试（决定性证据）
- 从Q_cal（5个校准查询+swap）估计V_nuis
- 在Q_test（持出查询）上、**未见的随机排列**下测试去偏效果
- 直接证明核心声明: 局部swap的nuisance方向可泛化

### 对照
- 随机同秩投影（证明特定方向重要，非仅降维效果）
- 无干预（identity）

### Baselines
- Contextual Calibration (Zhao et al. 2021)
- Batch Calibration (Han et al. 2024)
- 5-permutation majority vote

### 模型与任务
- 主: LLaMA-3-8B
- 辅: Pythia-6.9B, Qwen-2-7B
- 任务: SST-2, AGNews, TREC, DBPedia, CB
- 每个测试点20+随机排列用于方差估计

### 消融
- r（秩）: 1 vs 2 vs 无上限
- 层: 最后1 vs 最后2 vs 最后3
- 校准池大小: C = 1, 3, 5, 10
- 每查询swap数: 1, 2, 3

### 关键指标
- 主: 排列方差降低百分比
- 辅: 平均准确率变化
- 成功: 方差↓≥50%，准确率不降
- 失败: 正交性不成立或准确率下降>3%

## 资源估计
- 规模: MEDIUM（3-4人周）
- 算力: LOW（单A100，每次实验<2小时）
- 数据: 全部公开可用

## 适用范围声明
- ONP适用于**固定demo集**场景（同一组示例用于多个查询）
- 开放权重模型（需隐状态访问）
- 分类任务（verbalizer-based prediction）
- 未来扩展方向: 动态demo集场景、生成任务
