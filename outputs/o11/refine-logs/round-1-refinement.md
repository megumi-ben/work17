# Round 1 Refinement

## Problem Anchor
[同round-0，不变]
- 底线问题: ICL排列导致性能大幅波动，现有免训练方法仅在logits层操作
- 必须解决: 表示空间层面的排列偏差
- 非目标: 不改架构、不微调、不搜索排列
- 约束: 免训练、推理时、冻结LLM、额外开销可控
- 成功条件: 排列方差↓≥50%，准确率不降

## Anchor Check
- 原始瓶颈: 表示空间排列偏差
- 修订后方法仍解决: 是——零空间投影直接作用于隐状态
- 被拒绝的审稿建议: 不移除诊断发现作为支撑（但降级为分析/动机而非co-equal贡献）

## Simplicity Check
- 修订后主贡献: ONP方法（一个SVD+一个投影=免训练排序去偏）
- 移除的组件: oblique projection分支、正交性验证步骤（从主方法移除，放入分析）
- 被拒绝的审稿复杂化: 无（审稿人要求简化，方向一致）

## Top-2 Issues

### Issue 1: Method Specificity — V_nuis操作定义模糊
- 读者体验: 读到"提取query隐状态做SVD"时无法确定具体是哪个token、哪个层、多少校准样本
- 恶意审稿: "这个方法有太多需要选择的：层、秩、swap数量、缓存粒度——这不是一个方法，是一堆启发式"
- 骨架影响: Step 3(低秩结构)和Step 5(投影去偏)都缺乏可复现的具体性

### Issue 2: Feasibility — 前向传播预算超标
- 读者体验: 声称≤5次额外传播但5-shot需要11次，自相矛盾
- 恶意审稿: "约束都满足不了，怎么相信方法可行"
- 骨架影响: Step 5的实用性立论崩塌

## Skeleton Gap Check
| Step | 覆盖? | 评估 | 需要行动? |
|------|--------|------|-----------|
| Step 1 差异化影响 | 是(分析段) | 充分 | 否 |
| Step 2 Alignment受害 | 是(诊断段) | 充分 | 否 |
| Step 3 低秩结构 | 部分 | 缺操作定义 | 是：精确定义估计协议 |
| Step 4 正交性 | 部分 | 需简化 | 是：改为后验验证而非方法组件 |
| Step 5 投影去偏 | 部分 | 缺可行性 | 是：修复前向传播预算 |

## Changes Made

### 1. 精确化ONP协议（修复Method Specificity）
- 审稿人说: V_nuis操作定义不清
- 行动: 定义单一精确协议——
  - 隐状态: 最后一个query token在verbalizer预测前的hidden state
  - 层: 固定为最后2层（不搜索——简化）
  - 秩: r = min(3, M/2)，硬上限
  - 校准: 对固定demo集，3-4次随机相邻swap + 1次原始 = 4-5次总传播
  - 缓存: per demo-set（换demo集需重估计）
- 推理: 精确协议消除了启发式印象

### 2. 修复前向传播预算（修复Feasibility）
- 审稿人说: M=2k次swap超出约束
- 行动: 改为仅3-4次随机相邻swap（而非穷举2k次）。理由：如果nuisance真的是低秩的，少量随机方向即可覆盖主要变异。总计4-5次前向传播（含原始），满足≤5约束。
- 推理: 这也强化了低秩声明——如果4次swap就能估计好，说明nuisance确实低秩

### 3. 合并贡献（修复Contribution Quality）
- 审稿人说: 三个贡献削弱优雅性
- 行动: 合并为单一声明——"ICL排列偏差在后层形成低秩nuisance subspace，零空间投影可免训练移除"。诊断（alignment更敏感）降级为分析动机，不作为独立贡献。移除oblique projection从主方法。

## Revised Proposal

# Research Proposal: Order Nullspace Projection (ONP)

## Problem Anchor
[同上，不变]

## Skeleton
[同上，不变]

## Method Thesis
ICL排列偏差在模型后层形成共享的低秩nuisance subspace。ONP通过4次额外前向传播估计此子空间，然后在推理时做一次零空间投影，免训练地移除排列偏差。

## 单一贡献
Order Nullspace Projection：首个在表示空间（而非输出logits）进行免训练ICL排序去偏的方法。支撑分析：alignment层比separability层对排列更敏感（动机，非独立贡献）。

## ONP 精确协议

### 输入
- 冻结LLM（开放权重，支持隐状态访问）
- ICL prompt: [demo_1, ..., demo_k, query]

### Step 1: Nuisance Basis Estimation（离线，per demo-set）
1. 对原始prompt P做前向传播，记录最后2层中最后query token的hidden state: h_orig ∈ R^d
2. 随机采样3次相邻swap（从k-1个可能的相邻对中随机选3个，交换），得到P'_1, P'_2, P'_3
3. 对每个P'_i做前向传播，得到h_i
4. 计算差异矩阵: D = [h_1 - h_orig; h_2 - h_orig; h_3 - h_orig] ∈ R^{3×d}
5. 对D做SVD: D = UΣV^T
6. 取前r = min(2, 奇异值>max_σ×0.3的个数)个右奇异向量: V_nuis ∈ R^{d×r}
7. 缓存V_nuis

**总计**: 4次前向传播（1原始 + 3 swap）
**缓存粒度**: per demo-set。同一demo集、不同query复用同一V_nuis

### Step 2: Nullspace Projection（在线，per query）
1. 对新query做一次标准前向传播
2. 在最后2层，hook query token的hidden state:
   h' = h - V_nuis @ V_nuis^T @ h
3. 用h'替换h，继续前向传播到输出

**额外推理开销**: 零（V_nuis已缓存，投影是O(d×r)矩阵乘法）

### 秩选择规则
- 硬上限: r ≤ 2（对于典型的3-5 shot ICL）
- 自适应: 仅保留奇异值 > max(σ) × 0.3 的方向
- 直觉: 排列偏差主要沿1-2个方向（primacy/recency轴）

### 层选择
- 固定规则: 模型最后2层
- 理由: Yang et al. 2025表明alignment集中在最后几层；固定避免了层搜索启发式

### 诊断动机（分析，非独立贡献）
作为ONP的动机，我们展示:
- Grassmann距离（separability度量）在排列间稳定（相对标准差<5%）
- 标签方向余弦相似度（alignment度量）在排列间剧烈变化（标准差>0.3）
- 这解释了为什么输出层校准不够——损伤发生在alignment层

### Failure Modes
1. 低秩假设不成立: 3次swap的奇异值无明显主方向 → 报告阴性结果（排列偏差是高秩的，投影方法不适用——这本身是有价值的发现）
2. 投影损害准确率: 投影后准确率下降>2% → 减小r到1或放弃该层的投影

### Novelty Argument
- 整个方法=1次SVD+1次投影，无可训练参数
- vs Batch Cal.: logits层→隐状态层
- vs Xiang 2024: 需微调→免训练
- vs InvICL 2025: 需改架构→冻结LLM兼容
- 定位: "表示空间的nuisance removal for ICL"——activation editing视角

## Evaluation Sketch
- 模型: LLaMA-3-8B (主), Pythia-6.9B, Qwen-2-7B (次)
- 任务: SST-2, AGNews, TREC, DBPedia, CB
- Baselines: Contextual Cal., Batch Cal., 5-permutation majority vote
- 关键实验: 从相邻swap估计V_nuis → 在**未见的随机排列**上测试去偏效果（审稿人指出必须验证迁移性）
- 对照: 随机同秩投影（sanity check）
- 指标: 排列方差↓%, 平均准确率变化
- 消融: r的选择, 层的选择, swap数量

## Resource Estimate
- Scale: MEDIUM (3-4 person-weeks)
- Compute: LOW (单GPU，每次实验<1小时)
- Data: Available
