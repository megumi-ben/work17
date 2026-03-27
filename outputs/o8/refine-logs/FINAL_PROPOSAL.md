# Research Proposal: Compositional Position Bias in Multi-Hop Long-Context Reasoning

## Problem Anchor
- **底层问题**: 长上下文LLM在多跳推理中，位置偏置通过跳间传播导致证据聚合系统性失败
- **必须解决的瓶颈**: 现有去偏方法仅在单跳检索中验证，未考虑多跳中偏置通过修剪可达证据图而超线性复合
- **非目标**: 不改进位置编码本身；不构建通用多跳QA数据集；不提出新长上下文架构
- **约束**: 目标ICML；开源7B-70B模型；4-6人周
- **成功条件**: (1) 实证证明位置偏置在多跳中超线性复合 (2) 逐跳校准优于一次性去偏

## Contribution（一个主张，一个方法）
- **主要贡献**: 发现并通过反事实实验证明"位置偏置在2-hop推理中通过修剪可达证据图而超线性复合"
- **支撑贡献**: Hop-wise Attention Recalibration (HAR)——从超线性复合的因果结构自然推导出的最小干预
- **统一度量**: Reachable Evidence Mass (REM) 作为解释透镜，Hop-conditioned Support Recall (HCSR) 作为操作指标

## Skeleton
- **State A**: 审稿人相信位置偏置是单跳现象，去偏只需输入端一次校准
- **State B**: 审稿人理解位置偏置在多跳中通过证据图修剪超线性复合，逐跳校准是正确干预粒度
- **Path**: 单跳偏置→桥接实体错选 → 可达证据图修剪 → 超线性复合（形式化+实验）→ 逐跳校准优于一次性

## Technical Gap

Found-in-the-Middle 和 PINE 仅在单跳检索中去偏——校准注意力使模型找到位于中间的单个目标文档。但在多跳推理中，模型需先识别桥接实体（hop 1），再通过桥接实体找下游证据（hop 2+）。如果 hop 1 因位置偏置选错桥接实体，后续 hop 的整个证据搜索空间被错误缩小——不是"第二次位置偏置"，而是"搜索空间本身被修剪"。

朴素修复为何不够：(1) 增加上下文长度不帮助——更多无关文档加重偏置 (2) 一次性去偏只能修复 hop 1，无法预见 hop 2+ 需要什么桥接信息 (3) Self-consistency 在长上下文中已被证明无效甚至有害

## Method Thesis

位置偏置在多跳推理中通过修剪可达证据图而超线性复合，逐跳注意力校准通过在每个推理节点重新平衡位置先验来打破复合链。不改变架构、不重训练——仅在推理时跳间边界插入轻量校准。

## Method 1: Reachable Evidence Mass (REM) — 诊断透镜

**定义**: REM(h) = 对 hop h 的金标支持证据集 S_h，在给定前序跳选择结果后，S_h 中证据被模型注意力覆盖的比例。

**超线性检验**: 
- 零假设 H₀: 多跳偏差是单跳偏差的线性叠加
- 检验统计量: T = δ_joint - (δ₁ + δ₂|oracle_bridge) > 0
- δ_joint: 联合置换两跳证据位置时的 HCSR 下降
- δ₁: 仅置换 hop 1 时的 bridge accuracy 下降  
- δ₂|oracle: 给定 oracle bridge 时仅置换 hop 2 的 support recall 下降
- 使用 bootstrap 置信区间（1000次重采样）

## Method 2: Identification Experiment（因果识别，核心）

三组对比实验，全部使用 oracle hop 边界：

**实验 1: 独立单跳偏差测量**
- 对 hop 1: 固定所有 hop 2 证据位置，仅置换 hop 1 桥接证据位置（系统性遍历所有位置），测量 bridge accuracy
- 对 hop 2: 给定 oracle bridge（消除 hop 1 偏差），仅置换 hop 2 支持证据位置，测量 support recall
- 产出: 独立的 δ₁(position) 和 δ₂(position) 偏差曲线

**实验 2: 联合多跳偏差测量**
- 同时置换 hop 1 和 hop 2 证据位置，不给 oracle bridge
- 测量最终 support recall（受 hop 1 偏差影响）
- 产出: 联合偏差 δ_joint(pos1, pos2)

**实验 3: 反事实桥接救援**
- 在实验 2 的失败案例中（hop 1 选错 bridge），人工注入正确 bridge 到 hop 2 的推理
- 如果 hop 2 support recall 恢复到接近实验 1（oracle bridge 条件）水平 → 确认 hop 1 偏差通过图修剪传播
- 如果不恢复 → 说明 hop 2 有独立的偏差源

## Method 3: Hop-wise Attention Recalibration (HAR) — 干预方法

**算法合约（可直接实现）**:

```
Input: 长上下文 C (N篇文档), 多跳查询 Q, oracle hop边界 {h₁, h₂}

For each hop h ∈ {h₁, h₂}:
  1. 确定当前hop的query token集合 T_q(h)
     - hop 1: 原始查询tokens
     - hop 2: bridge entity tokens + 子查询tokens
  
  2. 计算实际pre-softmax attention logits
     L_real(h) ∈ R^{|T_q| × N}
     对所有层取均值（8B用所有32层，70B用所有80层）
     对所有头取均值
  
  3. 估计位置模板
     构建content-masked版本：将所有文档内容替换为随机token，保留位置结构和分隔符
     计算 L_pos(h) = attention_logits(content_masked_prompt, T_q(h))
  
  4. 校准
     L_cal(h) = L_real(h) - α · L_pos(h)
     α ∈ {0.1, 0.2, ..., 1.0}，在合成验证集(100实例)上grid search
  
  5. 用 softmax(L_cal(h)) 替代原始注意力权重
     推理当前hop，提取桥接实体或支持证据

Output: 校准后的最终答案 + 逐跳引用路径
```

**与 Found-in-the-Middle 的精确区别**: FitM 计算一次全局 L_pos 并校准一次；HAR 对每个 hop 独立估计 L_pos(h)，因为 hop 2 的有效 query（包含 bridge entity）与 hop 1 不同，位置偏置模式也不同。

## Evaluation（精简到最小充分）

**设置**:
- **合成**: 2-hop 受控档案。每个档案 20 篇文档，1 个桥接文档 + 2 个支持文档 + 17 个干扰文档。桥接和支持位置系统性遍历（20×20网格）。500 个实例。
- **自然**: HotpotQA bridge 类问题，扩展上下文到 20 篇文档（用 BM25 检索的干扰文档填充）
- **模型**: Llama-3.1-8B-Instruct（完整消融工作台）, Llama-3.1-70B-Instruct（确认模型）

**基线**: 
1. 无去偏（原始模型）
2. Found-in-the-Middle 全局一次性校准
3. Oracle bridge 控制（方法上界）

**指标（仅三个）**: 
- Hop-1 bridge accuracy
- Hop-2 support recall (HCSR)  
- Final answer EM

**消融**:
- HAR 仅在 hop 1 vs 仅在 hop 2 vs 两跳都做
- α 敏感性分析
- 模型规模效应 (8B vs 70B)：超线性效应是否在更大模型中持续

## Failure Modes
1. **超线性不成立**: T ≤ 0 → 发表为重要负结果（多跳偏置线性可加），解释证据图修剪在实践中为何不显著
2. **HAR 无显著增益**: → 说明逐跳校准的额外信息不足以弥补校准误差
3. **合成→自然迁移失败**: → 分析 HotpotQA 与合成任务的结构差异（hop 边界模糊性、证据冗余）

## Resource Estimate
- **规模**: MEDIUM (4人周: 1周合成数据+框架, 1周实验1-3, 1周HAR+基线, 1周写作)
- **计算**: MEDIUM (70B推理需多GPU，但无训练)
- **数据**: Available (合成自动生成 + HotpotQA 公开)
