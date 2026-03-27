# Research Proposal: Reasoning Depth as Distribution Shift — 长推理链的幻觉级联源于中间状态的预训练分布偏移

## Problem Anchor
- **Bottom-line problem**: 推理增强系统性增加幻觉率，现有解释（RL 优化不稳定）无法统一 training-time 和 test-time 两种场景。
- **Must-solve bottleneck**: 缺乏统一、可测量、可操作的机制解释。
- **Non-goals**: (1) 非另一种幻觉检测器；(2) 非另一种步骤级奖励函数；(3) 非 benchmark。
- **Constraints**: 开源模型（7B-70B）; multi-GPU 非 cluster; 无法直接访问 pretraining 数据; 目标 ICML。
- **Success condition**: (1) 定义可计算 support proxy; (2) 控制 difficulty 后 support↓ 与 hallucination↑ 强相关; (3) support-aware 干预降低幻觉率。

## Skeleton
- State A: 推理幻觉源于 RL 优化不稳定 / overthinking，是不同现象
- State B: 两者共享根因——分布偏移; 可测量; 可通过正则化缓解
- Path: 现象统一 → 分布偏移假说 → Support proxy → 控制实验 → Support-aware 干预

## Technical Gap

**现有方法失败点**: P06/FSPO 归因于 RL 训练动态（高方差梯度、熵、伪局部最优），但这无法解释为何非 RL 场景（如 test-time 延长推理步数）也导致更多幻觉（P04）。P05 (Reasoning Trap) 建立了因果关系但未提供机制解释。P10/P19 记录了 overthinking 现象但只做描述性分析。

**为何朴素修复不够**: (1) 改奖励函数（P06/P08/P17）——只解决训练时问题，不解释 test-time; (2) early stopping（P10/P19/P22）——缺乏理论基础，不知道何时该停; (3) 更多检测（P03/P15/P16）——事后补救，不解释根因。

**缺失机制**: 一个统一的、从预训练数据分布出发的解释——长推理链生成的中间 token 序列逐步偏离模型在预训练时见过的分布，进入"uncharted territory"，在这些低支持区域模型的事实性保证崩溃。

## Method Thesis
- **One-sentence thesis**: 推理增强导致的幻觉可归因于中间推理状态的预训练分布偏移——当推理链将模型推入其预训练数据不支持的状态空间时，事实准确性系统性崩溃。
- **Why smallest adequate intervention**: 不需要新架构、新训练目标或新检测器——只需一个 support proxy 和一个正则化信号。
- **Why timely**: 2025-2026 reasoning model 爆发（o1/o3/R1/QwQ）使这一问题从学术好奇变为迫切实用问题。

## Contribution Focus
- **Dominant contribution**: 提出并验证"分布偏移假说"——推理幻觉的统一机制解释，附带可计算的 support proxy
- **Supporting contribution**: Support-aware trajectory regularization 作为概念验证的缓解方法
- **Explicit non-contributions**: 非 SOTA 幻觉检测器; 非通用训练方案; 非 benchmark

## Proposed Method

### Complexity Budget
- **Frozen / reused backbone**: 开源 reasoning model (e.g., DeepSeek-R1-Distill-Qwen-7B/32B, QwQ-32B)
- **New trainable components**: 无（support proxy 无需训练; 正则化干预基于 proxy 信号的采样策略调整）
- **Tempting additions not used**: 不训练 process reward model; 不训练检测器; 不做 RLHF/DPO 微调

### System Overview
```
Input: 推理任务 q
  → Base model 生成推理链 s₁, s₂, ..., sₖ
  → 逐步计算 Support Score S(sᵢ | s₁...sᵢ₋₁, q)
  → 记录 (step, support_score, factual_accuracy) 三元组
  → 分析: support_score 下降是否预测 factual_accuracy 崩溃?
  → 干预: 在 support_score 跌破阈值时，用 support-aware resampling 替代原始 continuation
```

### Core Mechanism: Support Proxy 定义

**定义 Support Score S(sᵢ)**: 衡量第 i 步推理状态在预训练分布下的支持度。

三个互补 proxy（用于 robustness，最终论文选一个作为主 proxy，其余做 ablation）:

1. **Perplexity-based support (PPL-S)**: 用冻结的 base model（非 reasoning 微调版本）计算推理步骤 sᵢ 在 prefix s₁...sᵢ₋₁ 下的 perplexity。高 perplexity → 低预训练支持。
   - 关键: 使用 base model（不是 reasoning model）的 perplexity，因为 base model 的 perplexity 反映预训练分布，而 reasoning model 的 perplexity 已被 RL 微调偏移。

2. **Embedding drift (EMB-D)**: 计算每步 hidden state 在 base model 中的 embedding 与 reasoning model 中的 embedding 之间的余弦距离。大距离 → reasoning model 已将状态推离 base model 的表示空间。

3. **Self-consistency support (SC-S)**: 用 base model 独立生成同一步骤的 N 个 paraphrases，测量与 reasoning model 步骤的语义一致性。低一致性 → reasoning model 生成了 base model 不会生成的内容。

**Why this is the main novelty**: 不是"用 perplexity 检测幻觉"（已有工作），而是"用 base model perplexity 量化推理链偏离预训练分布的程度"——关键区别是 base vs reasoning model 的对比。

### Support-aware Trajectory Regularization（支持验证性干预）

在推理时，当 Support Score 跌破阈值 τ 时:
- **Resampling**: 在该步骤重新采样 K 个 candidate，选择 Support Score 最高的
- **Backtracking**: 回退到上一个高支持步骤重新生成
- **Soft constraint**: 在 decoding 时用 base model logits 与 reasoning model logits 的加权混合（当 support 低时增加 base model 权重）

主实验聚焦 soft constraint（最简单，不改变推理流程），resampling/backtracking 作为 ablation。

### Modern Primitive Usage
- **LLM 作为 support oracle**: 冻结的 base model 不是新组件，而是同一模型的未微调版本——零额外成本
- **对比 base vs reasoning model 的 hidden states**: 利用了 reasoning model 是从 base model 微调而来的这一事实——这是 foundation-model-era 的结构性优势

### Failure Modes and Diagnostics
1. **PPL-S 与 task difficulty 混淆**: 难题的 perplexity 天然更高 → 需要 difficulty-matched 控制实验
2. **Embedding drift 被 domain 差异主导**: 不同领域的 drift 基线不同 → 标准化为 domain-specific z-score
3. **干预过度保守**: support-aware regularization 可能让模型过早停止或退化为 base model → 需要 accuracy-hallucination Pareto 曲线
4. **Base model 本身也幻觉**: base model perplexity 不是 ground truth → 但我们不声称它是 ground truth，只声称"偏离 base model = 风险增加"

### Novelty and Elegance Argument
- **最近相关**: P06 (FSPO) 从 RL 优化不稳定性解释; 我们从状态分布偏移解释——完全不同的归因机制
- **差异**: 我们的解释预测 test-time 场景（P06 不预测），且指向不同的缓解方向（正则化 vs 改奖励）
- **聚焦**: 一个核心 claim（分布偏移是根因）+ 一个支持 claim（正则化可缓解），不是多模块系统

## Evaluation Sketch
- **验证方式**: (1) 多模型实验（DeepSeek-R1-7B/32B, QwQ-32B vs 各自 base model）在多个推理 benchmark 上; (2) 控制 task difficulty 后分析 support proxy vs hallucination 的相关性; (3) support-aware 干预的 accuracy-hallucination Pareto
- **Key metric**: Spearman 相关系数 ρ(support_score, step_factual_accuracy); 干预前后 hallucination rate 变化
- **Success**: ρ > 0.5 跨模型稳定; 干预降低 hallucination rate > 10% 无显著 accuracy 损失
- **Failure**: ρ < 0.3 或不稳定; support proxy 被 difficulty 完全混淆

## Resource Estimate
- Scale: MEDIUM (4-6 person-weeks)
- Compute: MEDIUM (multi-GPU for inference on 32B models, no training)
- Data: Available (使用现有推理 benchmarks: GSM8K, MATH, GPQA, TriviaQA, HotpotQA + 幻觉标注)
