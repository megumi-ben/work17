# Research Proposal: Trajectory Support Decay — 推理链中的先验退化作为幻觉级联的统一机制

## Problem Anchor
- **Bottom-line problem**: 推理增强（RL 或长 CoT）系统性增加幻觉率，现有解释（RL 优化不稳定）无法统一 training-time 和 test-time 两种场景。
- **Must-solve bottleneck**: 缺乏统一、可测量、可操作的机制解释。
- **Non-goals**: 非幻觉检测器; 非步骤级奖励函数; 非 benchmark。
- **Constraints**: 开源模型 7B-70B; multi-GPU 非 cluster; 无法直接访问 pretraining 数据; 目标 ICML。
- **Success condition**: (1) 定义可计算 TSD proxy; (2) TSD temporal precedence 成立; (3) TSD-gated 干预优于匹配 baselines。

## Skeleton
- **State A**: 推理幻觉源于 RL 优化不稳定 / overthinking，被视为不同现象
- **State B**: 两者共享可测信号——trajectory support decay（TSD），TSD 在时间上先于幻觉出现，且基于 TSD 的 gated 干预验证了其机制角色
- **Path**: 现象统一 → TSD 定义 → Temporal precedence → 控制实验 → Mechanism-validating 干预

## Technical Gap
P06/FSPO 归因 RL 训练动态（高方差梯度、伪局部最优），无法解释 test-time 延长也加剧幻觉（P04）。P05 建立因果关系但无机制。P10/P19 记录 overthinking 但只做描述。缺失: 从预训练先验退化角度的统一解释。

## Method Thesis
推理链越深，base model 对中间推理内容的似然系统性衰减（Trajectory Support Decay, TSD）。TSD 衰减在时间上先于幻觉出现（temporal precedence），且基于 TSD 的 gated 干预优于匹配计算预算的非机制性 baselines——TSD 不仅是预测量，更是幻觉级联的机制信号。

## Contribution Focus
- **Dominant**: TSD 作为推理幻觉的统一机制信号——跨设置、轨迹局部、temporal precedence 支持
- **Supporting**: TSD-gated logit interpolation 作为 mechanism-validating 干预
- **Non-contributions**: 非检测器; 非训练方案; 非 benchmark

## Proposed Method

### Complexity Budget
- **Frozen/reused**: 同家族 base + reasoning model 对
- **New trainable components**: 无（TSD 是 inference-time 计算; logit interpolation 无需训练）
- **Intentionally excluded**: EMB-D（附录）; SC-S（移除）; Resampling/Backtracking（附录）

### Core Mechanism: Trajectory Support Decay (TSD)

**定义**: 对推理链第 i 步 sᵢ，

TSD(sᵢ) = -1/|sᵢ| × Σⱼ log p_base(tⱼ | q, s₁...sᵢ₋₁, t₁...tⱼ₋₁)

- 使用冻结 base model（非 reasoning model）的 likelihood
- Length-normalized
- Style-normalized: 减去 base model 自身生成在同 prefix 下的平均 TSD
- 明确表述: base model likelihood 是预训练分布支持度的 **operational proxy**

### Temporal Precedence Analysis

**A. Support-collapse step**: k* = 推理链中 TSD 首次超过阈值 τ 的步骤

**B. Precedence test**: 比较 k*（support collapse）与 h*（first hallucinated factual claim, 由 claim-level 标注协议确定——每步提取事实声明，用外部验证器判断真假，h* = 首个包含虚假声明的步骤）。机制假说预测 k* < h* 在大多数轨迹中成立。

**C. Conditional risk jump**: P(hallucination | step > k*) vs P(hallucination | step ≤ k*)

**D. Robustness**: 对 τ 做 sweep 报告 precedence 比例的稳定性; 补充连续 hazard/lead-lag 分析不依赖阈值

### Support-aware Logit Interpolation（Mechanism-Validating 干预）

p_mixed(t) = (1 - α(TSD)) × p_reason(t) + α(TSD) × p_base(t)
α(TSD) = σ((TSD - τ) / temperature)

**Mechanism-validating baselines（匹配平均 ᾱ）**:
1. Constant interpolation: 所有步骤使用相同 ᾱ
2. Entropy-gated: α 基于 reasoning model entropy 而非 TSD
3. Random-gated: α 每步随机，均值 = ᾱ

如果 TSD-gated 显著优于三个 matched baselines → 验证"在正确步骤干预"比"平均更保守"更重要 → 支持 TSD 的机制角色

### Modern Primitive Usage
- 冻结 base model 作为先验 oracle: 零额外成本
- Base vs reasoning model 对比: 利用 reasoning model 从 base 微调的结构性优势
- Test-time logit interpolation: 无需训练的轻量干预

### Failure Modes
1. TSD 与 difficulty 混淆 → 按 difficulty 分层 + partial correlation 控制
2. k* 对 τ 敏感 → τ sweep + 连续 lead-lag 分析
3. 干预过度保守 → accuracy-hallucination Pareto 曲线
4. h* 标注噪声 → 多标注器一致性检验

## Evaluation Sketch
- **任务**: 知识密集 QA (TriviaQA/NQ) + 多跳推理 (HotpotQA)
- **核心分析**:
  1. Partial ρ(TSD, hallucination | difficulty, length, entropy) 跨 2 个模型家族
  2. k* < h* 比例 + conditional risk jump + τ robustness
  3. TSD-gated vs 3 matched baselines
  4. Secondary: base→reasoner checkpoint 对比 TSD 模式（附录或 short section）
- **Success**: partial ρ > 0.4; k* < h* 在 >70% 轨迹; TSD-gated 显著优于 matched baselines
- **Failure**: k* < h* 不显著; constant interpolation ≈ TSD-gated

## Resource Estimate
- Scale: MEDIUM (5-7 person-weeks)
- Compute: MEDIUM (multi-GPU inference, no training)
- Data: Available (TriviaQA, HotpotQA + step-level hallucination annotation via LLM-as-judge)

## Novelty and Elegance Argument
- **最近相关**: P06 从 RL 优化不稳定解释; 本工作从状态分布偏移解释——完全不同归因
- **核心区别**: 本工作的 TSD 解释同时覆盖 test-time（P06 不覆盖）和 training-time
- **novelty 不是"用 perplexity 检测幻觉"**: 而是"trajectory support decay with temporal precedence plus mechanism-validating gated intervention"——一个统一的轨迹级机制信号
