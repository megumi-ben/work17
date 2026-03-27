# Round 1 Refinement

## Problem Anchor
[不变] 推理增强系统性增加幻觉率，缺乏统一、可测量、可操作的机制解释。

## Anchor Check
- 原始瓶颈: 缺乏统一机制解释
- 修订后方法是否仍攻击此瓶颈: 是——聚焦于 trajectory support decay 作为统一可测对象
- 拒绝的审稿建议: 无（所有建议均合理，不构成 drift）

## Simplicity Check
- 修订后 dominant contribution: "Trajectory Support Decay"——推理链中 base-model likelihood 的系统性衰减预测幻觉崩溃
- 移除的组件: EMB-D 降为附录; SC-S 完全移除; Resampling/Backtracking 降为附录
- 拒绝的复杂化建议: 无
- 为何剩余机制是最小充分路线: 一个 proxy (PPL-S) + 一个干预 (logit interpolation) + 两类任务

## Top-2 Issues

### Issue 1: 过多 proxy 和干预分散了贡献
- Reader experience: 读者看到三个 proxy 和三个干预时，困惑于"哪个才是你的贡献？"
- Hostile reviewer: "这不是机制发现，而是检测方法的工具箱"
- Structural impact: Skeleton Step 3（Support proxy 定义）失焦

### Issue 2: "Pretraining distribution shift" vs "base model disagreement"
- Reader experience: 声称测量预训练分布偏移，但实际只有 base model 不同意
- Hostile reviewer: "你测的是 base model 困惑度，不是预训练分布支持度——这两者不等价"
- Structural impact: Skeleton Step 2（分布偏移假说）的可信度

## Revised Proposal

# Research Proposal: Trajectory Support Decay — 推理链中的预训练先验退化预测幻觉级联

## Problem Anchor
[不变]

## Skeleton
- State A: 推理幻觉被归因于 RL 训练动态或 overthinking，作为不同现象
- State B: 两者可通过一个统一的可测对象解释——trajectory support decay: 推理链越深，base model 对推理内容的似然越低（先验退化），而先验退化预测事实性崩溃
- Path: 现象统一 → Trajectory support decay 定义 → 控制实验证明预测力 → Support-aware decoding 缓解

## Technical Gap
P06/FSPO 归因 RL 训练动态，但无法解释 test-time 延长也加剧幻觉。缺失: 一个可同时解释两种场景的统一可测对象。

## Method Thesis
**One-sentence**: 推理链越深，其中间内容偏离 base model 先验越远（trajectory support decay），且此偏离程度在控制 task difficulty 和 response length 后仍显著预测幻觉率——这为推理幻觉提供了统一的机制解释和可操作的干预点。

## Contribution Focus
- **Dominant**: 定义并验证 trajectory support decay (TSD) 作为推理幻觉的统一预测量——一个可计算的标量信号，在 training-time（base→reasoner checkpoint）和 test-time（depth increase）两种场景下均预测幻觉
- **Supporting**: Support-aware logit interpolation 作为概念验证缓解
- **Non-contributions**: 非幻觉检测器; 非训练方案; 非 benchmark

## Proposed Method

### Complexity Budget
- **Frozen/reused**: 同家族 base + reasoning model 对（如 Qwen2.5-7B → QwQ-32B-Preview; DeepSeek-V3-Base → DeepSeek-R1-Distill）
- **New trainable components**: 无（TSD 是 inference-time 计算; logit interpolation 无需训练）
- **Intentionally excluded**: EMB-D（降至附录仅供同架构验证）; SC-S（移除）; Resampling/Backtracking（降至附录）

### System Overview
```
Input: 推理任务 q
→ Reasoning model 生成 CoT: s₁, s₂, ..., sₖ
→ 逐步计算 TSD(sᵢ) = -log p_base(sᵢ | q, s₁...sᵢ₋₁) / |sᵢ|  (length-normalized)
→ 记录 (step_index, TSD, factual_accuracy) 三元组
→ 分析: TSD 上升是否预测 factual_accuracy 崩溃?（控制 difficulty, length, entropy）
→ 干预: 当 TSD > τ 时，decoding 混合 base model logits
```

### Core Mechanism: Trajectory Support Decay (TSD)

**定义**: 对推理链的第 i 步 sᵢ（一个句子或推理段落），

TSD(sᵢ) = -1/|sᵢ| × Σⱼ log p_base(tⱼ | q, s₁...sᵢ₋₁, t₁...tⱼ₋₁)

其中 p_base 是冻结 base model 的条件概率，tⱼ 是 sᵢ 中的第 j 个 token。

**关键设计选择**:
- 使用 **base model**（非 reasoning model）的 likelihood —— 因为 base model 的概率反映预训练分布下的先验，reasoning model 的概率已被 RL/SFT 偏移
- **Length normalization** —— 避免长步骤天然获得更高 TSD
- **Style normalization** —— 对 TSD 减去同 prefix 下 base model 自身生成的平均 TSD，以去除 reasoning 风格（如"Let me think..."）带来的固有 perplexity

**明确表述**: Base model likelihood 是预训练分布支持度的 **operational proxy**，不是直接测量。我们不声称 TSD 等于分布偏移；我们声称 TSD 与幻觉风险之间存在稳定的预测关系，且这种关系在 difficulty/length 控制后依然显著。

**为何此对比是有洞察力的**: Reasoning model 和 base model 共享预训练知识但有不同的行为分布。当 reasoning model 生成 base model 认为"不可能"的内容时，意味着推理过程将模型推出了其原始知识覆盖范围——这正是幻觉风险飙升的信号。

### Support-aware Logit Interpolation（干预）

在 decoding 的每一步:

p_mixed(t) = (1 - α(TSD)) × p_reason(t) + α(TSD) × p_base(t)

其中 α(TSD) = σ((TSD - τ) / temperature)，是一个基于 TSD 的软开关:
- 当 TSD 低（推理在 base 先验支持范围内）: α ≈ 0，完全使用 reasoning model
- 当 TSD 高（推理偏离先验）: α 增大，base model 的保守先验"拉回"推理轨迹

τ 和 temperature 通过小型 held-out set 校准。

### Failure Modes and Diagnostics
1. **TSD 与 difficulty 混淆**: 难题 TSD 天然更高 → 控制变量: 按题目 difficulty 分层后仍测 TSD-hallucination 相关
2. **干预过于保守**: α 过大导致退化为 base model → 报告 accuracy-hallucination Pareto 曲线, 用 τ 扫描
3. **Base model 质量差**: 弱 base model 的 TSD 信号噪声大 → 使用强 base model (如 Qwen2.5-72B-Instruct 作为非 reasoning 版本)

## Evaluation Sketch
- **两类任务**: (1) 开放域知识密集 QA (TriviaQA / Natural Questions) 可控推理深度; (2) 多跳推理 (HotpotQA / 2WikiMultiHopQA) 自然深度变化
- **核心分析**:
  1. 推理深度增加时 TSD 是否系统性上升?
  2. TSD 上升是否预测 step-level 幻觉?（partial correlation 控制 difficulty, length, entropy）
  3. 跨 base→reasoner checkpoint 后 TSD 是否系统性跳变?（验证 training-time 场景）
- **干预验证**: Logit interpolation 的 accuracy vs hallucination Pareto
- **Success**: partial correlation ρ(TSD, hallucination | difficulty, length) > 0.4 跨两个模型家族; 干预降幻觉 > 10%
- **Failure**: ρ < 0.2 或模型间不一致

## Resource Estimate
- Scale: MEDIUM (4-6 person-weeks)
- Compute: MEDIUM (multi-GPU inference on 7B/32B, 72B 仅 confirmation)
- Data: Available (TriviaQA, HotpotQA + step-level hallucination annotation via GPT-5.4)
