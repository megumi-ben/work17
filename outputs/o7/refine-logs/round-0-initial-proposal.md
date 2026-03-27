# Research Proposal: Policy-Leverage Active Reward Modeling for 1-3B RLHF

## Problem Anchor
- **底层问题**: 现有主动偏好学习方法通过最大化 RM 的信息增益来选择标注样本，但 RM 精度提升不等价于下游策略质量提升，尤其在 1-3B 小模型容量受限场景下。
- **必须解决的瓶颈**: RM 训练的主动采样目标与策略改进目标脱节——许多标签改进的是策略无法利用的 RM 区域。
- **非目标**: 不设计新偏好优化算法（DPO/PPO 本身不变）；不处理多目标/安全对齐；不针对 7B+ 大模型。
- **约束**: 1-3B 模型（Qwen-1.5B, Llama-3B），单节点 4×A100 以内，公开数据集（UltraFeedback, HH-RLHF），目标 ICML。
- **成功条件**: 固定标注预算和计算预算下，policy-leverage 采样在下游 win rate 上显著优于 RM-uncertainty 采样和随机采样，且收益在多个模型族和 OOD 测试上一致。

## Skeleton
- State A: 审稿人认为 RM 不确定性采样是信息论最优的主动偏好学习策略
- State B: 审稿人理解 "RM 最优 ≠ 策略最优"，尤其小模型下应以策略改进为导向
- Path: Step 1 (分歧实证) → Step 2 (leverage 定义) → Step 3 (高效近似) → Step 4 (实验验证) → Step 5 (覆盖性分析)

## Technical Gap

### 当前管线的失效点
在标准 RLHF 管线中，主动采样阶段优化的是 RM 的信息增益（Fisher information、预测不确定性等）。这在 RM 与策略能力匹配时是合理的——RM 更准确自然导致策略更好。但在 1-3B 小模型中，这一假设失效：

1. **RM 能力 > 策略能力**: RM 可以区分的偏好差异，策略可能根本无法表达（受限于生成能力）
2. **高信息样本 ≠ 高策略价值样本**: RM 最不确定的区域往往是策略也无法有效利用的区域
3. **标注浪费**: 在固定预算下，大量标注被花费在对策略改进无贡献的 RM 区域

### 为何朴素修补不够
- 更大 RM: 不解决策略能力瓶颈
- 更多标注: 预算约束下不可行
- SelectiveDPO 式后过滤: 标注已花费，过滤只能部分挽回

### 最小充分干预
将主动采样的优化目标从 "maximize RM information gain" 重新定义为 "maximize expected policy improvement"。这是一个目标层面的改变，而非模块堆叠。

## Method Thesis
- **一句话论点**: 用候选标签对下游策略梯度的预期杠杆效应（policy leverage）评分替代 RM 不确定性评分，在固定预算下实现更高效的小模型偏好对齐。
- **为何是最小充分干预**: 不改变 DPO/PPO 算法本身，不添加新模块，仅改变采样准则。
- **为何在基础模型时代及时**: 小模型对齐（1-3B）正成为独立研究方向（边缘部署、手机端推理），标注效率至关重要。

## Contribution Focus
- **主贡献**: Policy Leverage Score——一种以策略改进为导向的主动偏好采样准则，及其高效近似方法
- **支撑贡献**: 实证揭示 RM 精度与策略质量在小模型上的系统性分歧
- **明确不做**: 不提出新的偏好优化损失函数；不改变 RM 架构；不引入额外可训练模块

## Proposed Method

### Complexity Budget
- **冻结/复用**: 基础 LM（Qwen-1.5B / Llama-3B），DPO 训练框架，标准 RM 架构
- **新增可训练组件**: 无（leverage score 是推断时计算的评分函数，不需要训练）
- **有意不做的诱人添加**: 不训练专门的 acquisition model；不用 RL 优化采样策略

### System Overview
```
Prompt Pool (P) → [对每个 prompt 生成 response pairs] →
候选偏好对集合 C = {(x, y_w, y_l)} →
  ├── RM Uncertainty Score: u(c) = Fisher info / predictive entropy of RM
  ├── Policy Leverage Score: ℓ(c) = ||∇_θ L_DPO(c; π_θ)||² × confidence(RM, c)
  └── 选择 top-K by ℓ(c) 进行标注 →
标注后加入训练集 → DPO 训练 → 迭代
```

### Core Mechanism: Policy Leverage Score

**定义**: 对于候选偏好对 c = (x, y_w, y_l)，定义其 policy leverage 为：

```
ℓ(c) = ||∇_θ L_DPO(c; π_θ)||² × σ(r(y_w) - r(y_l))
```

其中：
- `∇_θ L_DPO(c; π_θ)` 是该偏好对在当前策略参数下的 DPO 梯度
- `||·||²` 是梯度范数的平方（衡量该样本对策略参数的潜在影响大小）
- `σ(r(y_w) - r(y_l))` 是 RM 对该对的偏好置信度（sigmoid of reward gap）
- 直觉：选择那些 **策略可被大幅移动** 且 **RM 对标注有一定信心** 的样本

**为何不是单纯梯度范数**: 纯梯度范数会选择 RM 极不确定的样本（高梯度但随机方向）。乘以 RM 置信度确保只选择"策略可被有意义地推动"的样本。

**为何不是 RM uncertainty**: RM uncertainty 选择 RM 最困惑的样本，但这些样本可能在策略梯度空间中方向混乱或范数极小（策略对其不敏感）。

### 高效近似

精确计算每个候选的完整梯度代价高（O(|C| × |θ|)）。我们提出两级近似：

1. **LoRA-projected gradient**: 仅计算 LoRA adapter 参数的梯度（|θ_LoRA| << |θ|），大幅降低每个候选的计算成本
2. **Random projection**: 将 LoRA 梯度投影到 d=256 维随机子空间，进一步降至 O(|C| × d)
3. **Batch computation**: 在 mini-batch 中并行计算所有候选的投影梯度

**计算成本分析**:
- 每个候选的成本：1 次 forward pass（已有 RM score）+ 1 次 backward pass through LoRA layers
- 总额外成本：约 1.5× forward-only 的 RM uncertainty 评分
- 关键：这一额外成本远低于节省的标注成本

### Coverage Regularization

为防止 leverage 采样导致覆盖坍缩，引入轻量正则：

```
score(c) = ℓ(c) - λ · max_similarity(c, S_selected)
```

其中 `S_selected` 是已选样本集，similarity 在 prompt embedding 空间中计算。λ 是超参数（默认 0.1）。

这确保采样在高 leverage 的同时保持 prompt 多样性。

### Modern Primitive Usage
- **LLM 角色**: 策略模型（被对齐的对象）和 RM（标注信号提供者），均为标准用法
- **无额外 LLM 调用**: leverage score 完全在已有模型参数上计算

### Failure Modes and Diagnostics
1. **Leverage 估计噪声过大**: 监控 leverage ranking 在不同 random seeds 下的 Kendall's tau；若 < 0.5，增大投影维度
2. **覆盖坍缩**: 追踪 selected prompts 的 embedding 空间覆盖率；若下降 > 20%，增大 λ
3. **计算成本超预算**: 若额外计算 > 2× baseline，降级为 leverage 估计仅在每 K 步执行一次

### Novelty and Elegance Argument
- **与 Active Reward Modeling (ICML 2025) 的本质区别**: ARM 优化 RM 的 Fisher 信息，我们优化策略的梯度杠杆。目标函数不同。
- **与 ActiveDPO (2025) 的区别**: ActiveDPO 用 LLM 本身参数化 RM 做主动选择，但仍以 RM 不确定性为目标。我们显式引入策略梯度。
- **为何聚焦**: 方法仅改变采样准则的计算方式，不引入新架构、新损失或新训练阶段。

## Evaluation Sketch
- **验证方式**: 在 Qwen-1.5B 和 Llama-3B 上，固定标注预算 {1k, 3k, 10k}，比较 policy-leverage vs RM-uncertainty vs random vs ActiveDPO 四种采样策略下的 DPO 训练结果
- **核心指标**: AlpacaEval 2 win rate, Arena-Hard score, MT-Bench
- **成功**: 在 ≤ 3k 标注预算下，leverage 采样 win rate 显著优于 uncertainty 采样（≥ 3% 绝对提升），且在 OOD prompt slice 上无退化
- **失败**: 如果 leverage 和 uncertainty 采样在所有预算下无显著差异，则说明 RM-策略分歧假说在当前设置下不成立（负结果同样可发表）

## Resource Estimate
- **Scale**: MEDIUM（4-6 人周）
- **Compute**: MEDIUM（4×A100，每次 DPO 训练 ~4h for 1.5B, ~12h for 3B）
- **Data**: Available（UltraFeedback, HH-RLHF, 公开 prompt pools）
