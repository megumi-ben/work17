# Research Proposal: Behavioral Prefix Probes — 面向黑盒 API 的过度思考检测与自适应计算控制

## Problem Anchor
- **核心问题**: 黑盒 LLM API 用户无法访问 logits/hidden states，因此现有过度思考检测方法全部不可用，但过度思考问题同样存在。
- **必须解决的瓶颈**: 所有已有检测方法（DEER、NEAT、EAT、Path Deviation Monitoring）依赖模型内部信息。EAT 尝试黑盒但仍需 proxy model。
- **非目标**: 不训练模型；不替代白盒方法；不追求超越白盒方法的精度。
- **约束**: 仅使用 API 返回信息（文本、token 计数、延迟）；额外调用成本必须低于过度思考浪费（净正收益）。
- **成功条件**: (1) 多 provider 检测 AUROC > 0.75；(2) 自适应控制净 token 节省 > 20%（精度损失 < 1%）；(3) temporal stability。

## Skeleton
- State A: 过度思考检测需要内部信息，API 用户无能为力
- State B: 外部行为特征足以检测过度思考并实现自适应控制
- Path: 行为痕迹存在 → 低成本采集 → 可靠预测 → 净正收益控制 → 跨 provider 迁移

## Technical Gap

**当前流水线失效点**: 所有过度思考检测方法都假设 white-box access。DEER 需要 trial answer 的 logit 置信度；NEAT 监控神经元激活；EAT 追踪 </think> 后 token 的 entropy（虽然可用 proxy model，但这本身就是一个需要部署和维护的额外模型）。对于仅通过 HTTP API 访问 GPT-5/Claude 等 closed-source 模型的用户——这是绝大多数实际用户——这些方法完全不可用。

**为什么 naive 修复不够**: (1) 固定 max_tokens 是一刀切，无法区分需要长推理的难题和会过度思考的简单题；(2) 简单地"设短一点"会导致 underthinking；(3) 基于 prompt 的长度控制（如"请简洁回答"）被证明无效（Batch Prompting 论文指出模型要么忽略要么牺牲精度）。

**最小充分干预**: 利用 API 的 `max_tokens` 参数作为受控截断工具，通过在多个截断点采集模型的外部行为（答案内容、答案稳定性），构建一个纯行为特征的过度思考检测器。

**核心技术声明**: 过度思考的 LLM 在推理过程中会展现可从外部观测的行为特征——特别是 **answer oscillation**（随着允许的 token 增加，最终答案在不同选项间反复切换）和 **marginal agreement decay**（额外 token 带来的 self-consistency 增益递减直至为负）——这些特征无需任何内部信息即可检测。

## Method Thesis
- **一句话论点**: 通过在少量截断点上观测答案稳定性模式，可以在纯黑盒条件下检测过度思考并实现自适应 token 预算控制，且检测成本远低于过度思考浪费。
- **为何是最小充分干预**: 不引入任何模型、不需要训练、不需要 logits——仅利用 API 已有的 max_tokens 参数和返回的文本。
- **为何适合当前时代**: 随着 o1/o3/R1/Claude 等 reasoning model 成为主流 API 产品，黑盒过度思考控制是一个紧迫的实际需求。

## Contribution Focus
- **主导贡献**: Prefix Probing Protocol — 一种纯黑盒的过度思考检测方法，基于多截断点答案行为特征。
- **支撑贡献**: Adaptive Token Budget Controller — 基于检测器的在线自适应 max_tokens 设定策略。
- **明确不做**: 不做新的推理模型；不做白盒方法的改进；不做 prompt engineering。

## Proposed Method

### Complexity Budget
- **冻结/复用**: 目标 LLM API（黑盒，不做任何修改）
- **新组件**: (1) Prefix Probing Protocol（无训练，纯算法）；(2) 轻量行为特征分类器（logistic regression 或小型 gradient boosting，≤ 100 个特征）
- **有意不做**: 不用 proxy model；不用 neural network 分类器（过重）；不做 fine-tuning

### System Overview

```
Input: query q, candidate max_tokens T_max

Step 1: Probe Phase
  对 query q，在 K 个截断点 {T_1, T_2, ..., T_K} 上分别调用 API
  T_i = T_base * 2^(i-1)，例如 T_base=128, K=4 → {128, 256, 512, 1024}
  收集每个截断点的: 最终答案 a_i, 生成 token 数 n_i, 延迟 l_i

Step 2: Feature Extraction
  从 K 个截断点的输出中提取行为特征:
  - Answer Oscillation Score (AOS): 相邻截断点答案变化次数 / (K-1)
  - Marginal Agreement Rate (MAR): 连续截断点答案一致的比例
  - Answer Entropy: 答案分布的 Shannon entropy
  - Convergence Speed: 首次答案稳定的截断点索引
  - Compression Ratio: 最短答案长度 / 最长答案长度
  - Latency Slope: 延迟随 token 增长的斜率归一化值

Step 3: Overthinking Prediction
  f(features) → p_overthink ∈ [0, 1]
  使用 logistic regression 分类器
  训练数据: 对校准集中的题目做 full-length 生成，标注哪些在 T_max 时准确率低于 T_optimal 时

Step 4: Adaptive Control
  if p_overthink > τ:
    final_answer = a_{convergence_point}  # 使用答案稳定时的截断点输出
  else:
    final_answer = call API with max_tokens=T_max  # 正常生成
```

### Core Mechanism: Prefix Probing Protocol

**输入**: query q, 截断点序列 {T_1, ..., T_K}
**输出**: 行为特征向量 + 过度思考概率

**关键设计决策**:

1. **截断点选择**: 使用指数间隔（128, 256, 512, 1024），而非线性间隔。原因: 过度思考的 onset 通常发生在 token 数量级变化时，指数间隔在低成本下覆盖更大范围。

2. **Answer Oscillation Score (AOS)**: 这是核心检测信号。定义: 对于截断点序列 {a_1, ..., a_K}，AOS = |{i : a_i ≠ a_{i+1}}| / (K-1)。直觉: 正常推理中，随着 token 增加，答案趋于稳定（AOS → 0）；过度思考中，答案反复切换（AOS → 1）。这与 Cavalcante Dinardi et al. (2025) 的"两 regime 理论"一致——concise confident regime vs verbose overthinking regime。

3. **Marginal Agreement Rate (MAR)**: 补充 AOS 的粒度信号。MAR_i = 1[a_i == a_{i+1}]。MAR 序列的模式（如 [1,1,0,0] vs [0,0,1,1]）区分了"先确定后偏移"（过度思考）和"先探索后收敛"（正常推理）。

4. **成本控制**: K=4 个 probe 调用的总 token ≤ T_1 + T_2 + T_3 + T_4 = 128+256+512+1024 = 1920 token。如果检测到过度思考并在 T_2=256 截断，节省 = T_max - 256 - 1920（probe 成本）。当 T_max ≥ 4096 时净节省为正。

**训练信号**: 在小型校准集（~500 题）上，对每题做 full sweep（从 128 到 T_max），标注 T_optimal（准确率最高的截断点）。如果 T_optimal < 0.5 * T_max，标为"会过度思考"。

### 为何机制保持简洁
- Logistic regression 而非 neural network: 特征维度低（~10 个），不需要复杂模型；可解释性更好；避免过拟合到特定 provider
- 不用 proxy model: 这是与 EAT 的根本区别——proxy model 本身就引入了维护成本和 provider-specific 依赖
- 指数截断而非均匀采样: 用 4 次调用覆盖 128-1024 范围，比 10 次均匀调用更经济

### Frontier Primitive Usage
- **使用的现代原语**: LLM API 的 `max_tokens` 参数作为受控实验工具（而非生成控制工具）
- **角色**: 将 max_tokens 从"生成长度限制"重新定义为"行为探针的控制变量"
- **为何优于传统方案**: 传统黑盒分析需要多次完整生成然后比较；本方法通过截断实现了低成本的"反事实窗口"

### Failure Modes and Diagnostics
1. **答案格式不稳定**: 截断可能导致答案格式不完整 → 使用 answer extraction regex 或让 API 在截断前输出答案标记
2. **Provider 行为差异**: 不同 API 的截断行为不同（有些是 hard cut，有些允许完成当前句子）→ 在 feature extraction 中加入 provider-aware normalization
3. **低截断点答案质量差**: 128 token 可能不够形成任何有意义的答案 → 动态调整 T_base（如果 a_1 为空则翻倍 T_base）
4. **Probe 成本超过节省**: 对简单题（本身不需要长推理）probe 是浪费 → 加入 query complexity pre-filter（基于 query 长度和关键词）

### Novelty and Elegance Argument
- **与 EAT 的精确区别**: EAT 需要 proxy model 计算 entropy；本方法完全不需要任何模型，仅用 API 返回的文本和元数据
- **与 DEER 的区别**: DEER 需要 logit-level 置信度；本方法在 logit 不可用时工作
- **与 Batch Prompting 的区别**: Batch Prompting 是 prompt-level 干预；本方法是 observation-level 诊断
- **核心新颖性**: 将 max_tokens 从生成控制参数重新定义为行为诊断工具，并证明 answer oscillation 是过度思考的外部可观测 signature

## Evaluation Sketch
- **验证方式**: 在 3+ 个 LLM API（如 GPT-5/o3、Claude、DeepSeek-R1）上，对 MATH-500、GPQA、AIME 2025 等推理 benchmark 做实验。收集 full-length 生成作为 ground truth，然后评估 prefix probing 的检测 AUROC 和自适应控制的 accuracy-token tradeoff。
- **关键指标**: (1) 过度思考检测 AUROC；(2) 净 token 节省率（扣除 probe 成本）；(3) 精度变化（Δacc）；(4) 跨 provider 迁移性（在 A 上训练分类器，在 B 上测试）
- **成功标志**: AUROC > 0.75，净节省 > 20%，|Δacc| < 1%，跨 provider AUROC > 0.65
- **失败标志**: AOS 在正常/过度思考间无显著差异；或 probe 成本 > 节省

## Resource Estimate
- Scale: SMALL (2-3 person-weeks)
- Compute: LOW (仅 API 调用费用，估计 $500-$2000)
- Data: Available (MATH-500, GPQA, AIME 均公开)
