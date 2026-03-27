# Research Proposal: The Prefix Locality Barrier — A Lower Bound for Omission Detection and the Necessity of Coverage State

## Problem Anchor
- **底线问题**: 现有LLM在多约束查询中系统性遗漏用户意图，所有检测方法均为后验。需要回答：prefix-local解码器能否在原理上保证低遗漏率？
- **必须解决的瓶颈**: 缺乏关于遗漏检测可行性的形式化界限。领域默认假设"更大模型终将解决"从未被形式化验证。
- **非目标**: 不提出新的缓解方法（constructive method仅作配套验证）；不做exhaustive benchmark；不分析具体架构细节。
- **约束**: 理论假设需自然（non-adversarial）；实验在开源LLM (7B-70B)；无需训练新模型。
- **成功条件**: 证明自然指令族上任何prefix-local检测器有非平凡遗漏下界，并在真实LLM上观测到经验见证。

## Skeleton
- **State A**: 审稿人认为遗漏是能力不足问题，更好的模型/探针终将解决。
- **State B**: 审稿人认识到prefix-local信息在结构上不足，显式覆盖状态是架构必要条件。
- **Skeleton Path**: 定义检测器类 → 构造等价前缀指令族 → 证明遗漏下界 → 经验验证 → Constructive对比

## 技术差距

当前方法的关键失败点：所有遗漏检测方法（AbsenceBench的后验检测、DeCRIM的Critique步骤、FAITHQA的Constraint Score）都在生成完成后才检查约束是否被满足。少数在线方法（entropy、attention probes、hidden-state classifiers）仅利用前缀局部信息，但为何这类方法系统性地不可靠，缺乏形式化解释。

**为什么朴素修复不够**:
- 更大的模型：AbsenceBench显示即使Claude-3.7也仅69.6% F1；这是结构性问题而非规模问题。
- 更好的探针：探针只能利用前缀中已有的信息，如果该信息不包含区分不同约束集的信号，探针无论多复杂都无法成功。
- 更多上下文：前缀中的信息是关于"已生成内容"的，而遗漏检测需要的是"尚未生成内容"的信息——两者在信息论上是不对称的。

**最小充分干预**: 不需要新模型或新训练——需要的是一个不可能性定理，证明prefix-local观察的信息论不足，并用一个简单的stateful对比验证。

**核心技术主张**: 存在自然指令族 F，使得对任何仅依赖前缀局部可观察量的检测器 D，D 在 F 上的期望遗漏错误率 ≥ ε > 0，其中 ε 是非平凡的（不依赖于模型大小）。

## Method Thesis
- **一句话论点**: 我们证明prefix-local可观察量在信息论上不足以可靠检测意图遗漏，并通过构造自然指令族和简单stateful对比来论证显式覆盖状态的架构必要性。
- **为什么这是最小充分干预**: 一个定理+一个构造+一个简单对比实验，不需要任何新的可训练模型或复杂管线。
- **为什么在foundation-model时代是及时的**: 随着LLM被部署到更复杂的多约束场景（agent、助手、RAG），理解遗漏的根本限制变得紧迫——这不是一个可以被"scaling"解决的问题。

## Contribution Focus
- **主导贡献**: Prefix-local遗漏检测的信息论不可能性定理（Theorem 1）+ 自然指令族构造
- **支撑贡献**: 在开源LLM上的经验验证 + 简单stateful decoder的constructive对比
- **显式非贡献**: 不提出通用遗漏缓解方法；不构建benchmark；不分析特定架构

## Proposed Method

### Complexity Budget
- **冻结/复用**: 开源LLM (Llama-3, Qwen-2.5等) 作为测试平台；FAITHQA/IFEval作为约束来源
- **新可训练组件**: 无（零训练论文）
- **刻意排除的诱人加法**: 不训练专门的遗漏检测器；不做大规模benchmark；不提出新的解码算法

### 系统概述

```
Phase 1 (理论):
  输入: 约束集合空间 C, 指令空间 I, 前缀观察函数 O_t
  → 定义prefix-local检测器类 D_local
  → 构造指令族 F = {(I_a, I_b)} s.t. O_t(I_a) ≈ O_t(I_b) 但 C_unsatisfied(I_a) ≠ C_unsatisfied(I_b)
  → 证明 ∀D ∈ D_local, E_{F}[omission_error(D)] ≥ ε

Phase 2 (经验验证):
  → 在Llama-3-8B/70B, Qwen-2.5-72B上实例化F中的指令对
  → 测量prefix-local检测器(entropy, attention probe, linear probe)的错误率
  → 验证错误率 ≥ ε

Phase 3 (Constructive对比):
  → 实现简单stateful decoder: 维护constraint checklist，每生成一段后更新
  → 在相同测试用例上测量stateful检测器的错误率
  → 证明stateful << prefix-local (gap有统计显著性)
```

### 核心机制

#### 1. Prefix-Local检测器类的形式化定义

**定义 (Prefix-Local Observable)**:  给定一个自回归LLM M 和已生成的前缀 y_{1:t}，prefix-local可观察量 O_t 定义为在时刻 t 可从模型状态中提取的信息的函数：

O_t = f(h_t^{(1:L)}, p_t, A_t)

其中 h_t^{(l)} 是第 l 层在位置 t 的隐状态，p_t = softmax(logits_t) 是下一个token概率分布，A_t 是位置 t 的注意力权重矩阵。

**定义 (Prefix-Local Detector)**: 检测器 D: O_{1:t} → {0,1}^{|C|} 是一个映射，将前缀观察序列映射到每个约束是否有被遗漏风险的预测。

关键约束：D 只能访问 O_{1:t}，不能访问完整的指令分解或独立的约束跟踪状态。

#### 2. 等价前缀指令族的构造

**构造策略 (Constraint-Permuting Instructions)**:

给定一个包含 n 个约束 {c_1, ..., c_n} 的基础查询模板 Q，构造指令对 (I_a, I_b)：
- I_a 要求按照约束的自然语序回答，使得满足 c_1, ..., c_k 后，模型在前 t 步的行为主要由已满足约束决定
- I_b 将约束重新排列/替换，使得前 k 个约束的满足产生相似的前缀分布，但剩余未满足约束集不同

**关键性质**:
- **前缀不可区分性**: 对于前 t 步，||O_t(I_a) - O_t(I_b)||_TV ≤ δ（δ 足够小）
- **约束集分歧**: C_unsatisfied(I_a, t) ≠ C_unsatisfied(I_b, t)
- **自然性**: 两条指令都是用户可能提出的合理查询（非对抗性构造）

构造家族包括三类：
1. **排列型**: 相同约束不同顺序，利用"先满足的约束占据前缀"
2. **替换型**: 前k个约束相同，后n-k个约束不同但语义域相似
3. **条件型**: 约束间有条件依赖，前缀无法揭示哪条分支会被激活

#### 3. 不可能性定理

**Theorem 1 (Prefix-Local Omission Lower Bound)**:

设 F 是上述构造的指令族，|C| = n ≥ 4。对于任何 prefix-local 检测器 D 和任何前缀长度 t ≤ T（T 是典型响应长度的 p 分位数），存在 ε = Ω(1/n) 使得：

E_{(I_a, I_b) ~ F} [omission_error(D, I)] ≥ ε

其中 omission_error(D, I) = |{c ∈ C_unsatisfied : D 未预测 c 有遗漏风险}| / |C_unsatisfied|。

**证明思路**: 基于前缀不可区分性，D在(I_a, I_b)上必须给出相似的预测。但由于C_unsatisfied不同，D在至少一个指令上的遗漏预测必然错误。通过对指令族的平均化，得到非平凡下界。

**推论 (Coverage State Necessity)**: 任何能保证 omission_error < ε 的检测器必须维护超越 O_t 的额外状态——即显式的约束覆盖追踪。

### 支撑组件: Stateful Coverage Decoder

一个极简的对比基线：
- 在生成开始前，将指令分解为约束清单 {c_1, ..., c_n}
- 每生成一个句子后，用LLM自身（few-shot）判断该句子是否满足了某个约束
- 维护一个二元向量 s_t ∈ {0,1}^n 记录每个约束的满足状态
- 当接近生成结束时（基于长度），如果存在未满足约束，发出警告

这不是一个新方法贡献——它是用来证明"有覆盖状态 vs 无覆盖状态"的差异的工具。

### Foundation-Model-Era Primitive 的使用
- **LLM作为测试平台**: 开源LLM作为不可能性定理的经验验证对象
- **LLM作为约束验证器**: 在stateful decoder中用few-shot prompting判断约束满足
- **角色**: 不是方法的核心，而是实验基础设施

### 失败模式与诊断
- **构造过于人工**: 缓解方案——使用三类构造（排列/替换/条件），并在真实数据集（FAITHQA查询）上验证构造的自然性
- **下界太松**: 缓解方案——在实验中测量实际错误率，若远高于理论下界则表明定理保守
- **Stateful decoder太简单**: 有意为之——目的不是提出SOTA方法，而是证明stateful > stateless的定性结论

### 新颖性与优雅性论证

**最近似工作对比**:
- AbsenceBench (Fu et al., 2025): 经验性地发现LLM难以检测缺失信息，归因于"attention无法attend to gaps"。我们的工作将这一经验观察升级为信息论不可能性定理，从"hard"到"provably impossible for prefix-local detectors"。
- FAITHQA Constraint Score (Hao et al., 2025): 提出后验约束评估。我们的工作解释了为什么后验评估是必要的——因为在线prefix-local评估在原理上不够。

**为什么这是机制级贡献而非模块堆叠**: 这是一个纯理论+经验验证的论文，不引入任何新模块。贡献在于概念层面——改变了领域对遗漏检测可行性的理解。

## Evaluation Sketch
- **验证方式**: (1) 在3个开源LLM家族上实例化指令族F，测量4种prefix-local检测器的错误率；(2) 与stateful detector对比
- **核心指标**: Omission error rate (per-constraint false negative rate)
- **成功标志**: prefix-local检测器的错误率统计显著高于stateful检测器，且与理论下界一致
- **失败标志**: prefix-local检测器在自然指令族上的错误率接近0，说明理论构造过于人工

## Resource Estimate
- **规模**: MEDIUM (3-5 人周——理论证明2-3周 + 实验验证1-2周)
- **算力**: LOW (仅推理，不训练；单GPU可完成)
- **数据**: Available (FAITHQA约束作为构造源，开源LLM作为测试对象)
