# Round 2 Refinement

## Problem Anchor
[不变]

## Anchor Check
- 原始瓶颈: 统一机制解释
- 修订后仍攻击此瓶颈: 是——增加 temporal-locality 分析和 mechanism-validating baselines
- 被拒审稿建议: 无，所有建议强化而非偏移核心 claim

## Top-2 Issues

### Issue 1: TSD 是 predictive object 但非 mechanism object
- Hostile reviewer: "你只是展示相关性，没有证明因果——也许 TSD 高只是幻觉的副产品而非先行信号"
- Fix: 增加 temporal-locality analysis——证明 TSD 在第一个幻觉声明之前就上升（Granger-like precedence）

### Issue 2: Mitigation 不验证 mechanism
- Hostile reviewer: "logit interpolation 只是让模型更保守，任何 ensembling 都能做到"
- Fix: 增加 matched baselines——constant interpolation + entropy-gated interpolation，匹配平均 base model 权重

## Revised Proposal

# Research Proposal: Trajectory Support Decay — 推理链中的先验退化作为幻觉级联的统一机制

## Problem Anchor
[不变]

## Skeleton
Path: 现象统一 → TSD 定义 → **Temporal precedence 验证** → 控制实验 → **Mechanism-validating 干预**

## Method Thesis
推理链越深，base model 对中间推理内容的似然系统性衰减（Trajectory Support Decay, TSD）。TSD 衰减在时间上先于（而非伴随）幻觉出现，且基于 TSD 的 gated 干预优于匹配计算预算的非机制性 baselines——这表明 TSD 不仅是预测量，更是幻觉级联的机制信号。

## Contribution Focus
- **Dominant**: TSD 作为推理幻觉的统一机制信号——跨设置、轨迹局部、在因果意义上先于幻觉
- **Supporting**: TSD-gated logit interpolation 作为 mechanism-validating 干预
- **Non-contributions**: 非检测器; 非训练方案; 非 benchmark

## Proposed Method

### Core Mechanism: TSD（不变）
TSD(sᵢ) = -1/|sᵢ| × Σⱼ log p_base(tⱼ | q, s₁...sᵢ₋₁, t₁...tⱼ₋₁)
Style-normalized, length-normalized, base model 是 operational proxy。

### 新增: Temporal Precedence Analysis

核心分析三件套:

**A. Support-collapse step 定义**: 定义 τ-collapse step = 推理链中 TSD 首次超过阈值 τ 的步骤 k*。

**B. Precedence test**: 对每条推理轨迹，比较:
- k* (support-collapse step)
- h* (first hallucinated factual claim step, 由外部标注确定)

如果 TSD 是机制信号而非副产品，则应观察 k* < h*（support 先崩溃，幻觉后出现）在大多数轨迹中成立。

**C. Conditional risk jump**: 计算 P(hallucination | step > k*) vs P(hallucination | step ≤ k*)。如果 TSD 有机制意义，则 support collapse 后的幻觉率应显著高于之前。

这三项分析不需要新组件，只需对已有 TSD 时间序列做统计分析。

### 新增: Mechanism-Validating Baselines for Intervention

主实验: TSD-gated logit interpolation（不变）

新增 matched baselines（匹配平均 base model 权重 ᾱ）:
1. **Constant interpolation**: p_mixed = (1-ᾱ) × p_reason + ᾱ × p_base，在所有步骤使用相同权重
2. **Entropy-gated interpolation**: α = σ((H(p_reason) - τ_H) / temp)，用 reasoning model 的 entropy 而非 TSD 决定权重
3. **Random-gated interpolation**: α 在每步随机，但均值 = ᾱ

如果 TSD-gated 显著优于这三个 matched baselines，说明"在正确的步骤干预"比"平均更保守"更重要——这验证了 TSD 的机制角色。

### Training-Time Validation（软化声明）

不再声称"统一训练时和推理时"。改为:
- **Primary claim**: TSD 在 test-time depth variation 中稳定预测幻觉（强 claim，完整验证）
- **Secondary observation**: TSD 在 base → reasoning checkpoint 对比中也呈现一致模式（报告但不作为核心 claim）
- 如果能获得中间 checkpoint: 追踪 TSD 随 training step 的变化作为 bonus 分析

### Evaluation Sketch
1. **TSD 预测力**: partial ρ(TSD, hallucination | difficulty, length, entropy) 跨两个模型家族
2. **Temporal precedence**: k* < h* 比例 + conditional risk jump
3. **Mechanism-validating intervention**: TSD-gated vs constant vs entropy-gated vs random-gated（匹配 ᾱ）
4. **Cross-setting**: test-time depth sweep + base/reasoner checkpoint 对比

**Success**: (1) partial ρ > 0.4; (2) k* < h* 在 >70% 轨迹中成立; (3) TSD-gated 在匹配 ᾱ 下显著优于三个 baselines
**Failure**: k* < h* 不显著, 或 constant interpolation 与 TSD-gated 无差异

## Resource Estimate
- Scale: MEDIUM (5-7 person-weeks, slightly more due to baseline comparisons)
- Compute: MEDIUM (multi-GPU inference)
- Data: Available + step-level hallucination annotation (via GPT-5.4 as judge)
