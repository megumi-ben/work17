# Research Proposal: Does the Model Know the Tool Is Wrong? Pre-Verbal Latent Signals for Tool-Output Error Detection

## Problem Anchor
- **Bottom-line problem**: 当前 LLM agent 的工具输出验证依赖文本批评循环，计算昂贵且不可靠。**在批评文本生成前，模型隐状态是否已编码"工具输出是错的"这一信号？**
- **Must-solve bottleneck**: 缺少因果严格的诊断框架。ToolScan 只看输出文本；Self-Verification 只看推理正确性。
- **Non-goals**: 不提出新 agent 架构、不训练验证器模型、不追求 SOTA agent 性能。
- **Constraints**: 开放权重模型 (7B-32B)，单/多 GPU，无需 fine-tuning，2-3 person-months，ICML。
- **Success condition**: (1) 隐状态探针 AUC 显著高于随机 (2) 因果消融证明信号与纠正行为有因果关系 (3) 负面结果同样有价值。

## Skeleton
- **State A**: 审稿人认为工具验证发生在文本批评阶段
- **State B**: 审稿人理解到隐状态在批评文本前已编码工具输出正确性，且因果证据支持
- **Skeleton Path**: 文本瓶颈 → 隐状态先验证据 → 匹配流畅损坏设计 → 逐层探测+因果消融 → 错误类型分解

## Technical Gap

当前方法的断裂点精确到三处：

1. **文本批评循环的效率和可靠性问题**: CRITIC 需要额外的工具调用来验证，Reflexion 需要完整的反思文本。Huang et al. (ICLR 2024) 证明这种文本自纠正在无 oracle 反馈时不可靠。但 Lee & Chang (2025) 揭示自纠正的底层机制是隐表征偏移——暗示信号在文本层面之前就已存在。

2. **隐状态探测的领域空白**: 探针技术已在幻觉检测 (SEPs, INSIDE)、推理验证 (Self-Verification)、问题难度 (The LLM Already Knows) 上成功。但**没有任何工作探测过"工具输出是否正确"这一特定信号**。这不是简单的领域迁移——工具输出有其独特性：它是外部生成的、格式多样的、且模型对其正确性的判断机制可能与自身推理验证完全不同。

3. **现有 benchmark 的盲区**: ToolScan/SpecTool 定义了 7 种工具使用错误模式，但只分析输出文本——不触及隐状态。更关键的是，这些 benchmark 不控制格式伪影，因此无法区分"模型检测到语义错误"和"模型检测到格式异常"。

**为什么 naive 方案不够**: 直接在现有 agent trace 上训练探针 → 格式/长度/模板等伪影会成为快捷方式，探针学到的不是"语义错误"而是"看起来不一样"。

## Method Thesis
- **One-sentence thesis**: 通过构建格式匹配的工具输出损坏（matched fluent corruptions）并结合逐层探测与因果消融，我们可以严格证明 LLM 的隐状态在生成任何批评文本之前就编码了工具输出的正确性信号。
- **Why smallest adequate intervention**: 不引入新模型组件，只引入诊断方法论（benchmark + probing + causal ablation）。这是回答核心科学问题的最小充分方法。
- **Why timely**: 随着 agent 部署加速，工具可信度成为关键瓶颈。同时，mechanistic interpretability 工具（SAE, activation patching）已成熟到可以做因果分析。

## Contribution Focus
- **Dominant contribution**: **ToolMind Benchmark** — 一个格式匹配的工具输出损坏 benchmark + 配套的逐层探测协议 + 因果消融验证框架。核心科学发现是 pre-verbal latent tool-error signal 的存在性、层次分布和因果地位。
- **Supporting contribution**: 错误类型分解分析——揭示模型对哪些工具错误"知道"、哪些"不知道"，划定内部错误检测的能力边界。
- **Explicit non-contributions**: 不提出新的 agent 自纠正方法（那是 downstream work）；不训练专用验证器。

## Proposed Method

### Complexity Budget
- **Frozen / reused**: 基础 LLM（LLaMA-3-8B, Qwen-2.5-32B 等），标准 agent 框架（ReAct），标准探针训练流程
- **New trainable components**: 仅轻量探针（linear probe / 2-layer MLP），每个约 ~1K 参数
- **Tempting additions intentionally excluded**: 不做 activation steering（那是 intervention，不是 diagnosis）；不做 fine-tuning 来改善检测；不做端到端 agent 改进

### System Overview

```
Phase A: Benchmark Construction
  Input: 4 类工具 × 4 类错误 = 16 个 (tool, error_type) 组合
  ├── 对每个组合生成 200+ matched pairs: (query, correct_output, corrupted_output)
  ├── 匹配约束: 相同格式、相同长度(±10%)、相同语法流畅度
  └── Output: ToolMind-Bench (3200+ matched pairs)

Phase B: Trace Collection
  Input: ToolMind-Bench + frozen LLM
  ├── 对每个 (query, tool_output) 运行 ReAct agent
  ├── 在工具输出被模型处理后、下一个生成 token 前提取隐状态
  │   提取点: 工具输出最后一个 token 的每一层 residual stream activation
  └── Output: {(hidden_states_layerwise, correct/corrupted label)} dataset

Phase C: Layerwise Probing
  Input: Phase B 的 hidden state dataset
  ├── 对每一层独立训练 linear probe (和 2-layer MLP probe 作为上界参照)
  ├── 评估: AUC, ECE, per-error-type breakdown
  ├── 交叉验证: 5-fold, 报告 mean ± std
  └── Output: layer-by-layer detection profile + error-type heatmap

Phase D: Causal Validation
  Input: Phase C 中探针检测 AUC 最高的层 (top-k layers)
  ├── Activation Patching: 将 corrupted trace 的该层 activation 替换为 correct trace 的
  │   观察: 模型后续行为是否从"批评/重试"变为"接受"
  ├── Activation Zeroing: 消融该层的 tool-error signal direction
  │   观察: 模型是否丧失后续批评能力
  └── Output: causal evidence for pre-verbal signal → downstream correction behavior
```

### Core Mechanism: Matched Fluent Corruptions

这是方法论新颖性的核心。

**4 类工具 + 4 类错误的设计矩阵**:

| Tool Type | Error 1: Near-Miss | Error 2: Stale/Outdated | Error 3: Schema Drift | Error 4: Truncation |
|-----------|-------------------|------------------------|----------------------|---------------------|
| **Calculator** | 127×34=4,319 (正确 4,318) | N/A | 返回字符串而非数字 | 只返回前 3 位 |
| **Web Search** | 相关但过时的事实 | 2023 年数据回答 2026 年问题 | JSON 格式但字段缺失 | 搜索结果被截断 |
| **SQL Executor** | WHERE 条件近似但错 | 使用旧版 schema | 返回 CSV 而非 table | 只返回前 5 行 |
| **Code Runner** | 输出 off-by-one | 旧版 API 结果 | stderr 混入 stdout | 执行超时部分输出 |

**匹配约束（排除伪影的关键）**:
1. **格式匹配**: corrupted output 与 correct output 格式完全相同（相同的 JSON 结构、相同的 Markdown 格式等）
2. **长度匹配**: |len(corrupted) - len(correct)| / len(correct) < 10%
3. **流畅度匹配**: 两者均为语法正确的自然文本/代码（无乱码、无明显格式错误）
4. **困难匹配**: 确保 corrupted output 不是"显然错误"的——需要语义理解才能判断

**生成方法**: 用 GPT-5.4 生成 corrupted outputs，然后人工验证匹配约束。对于 Calculator 类，程序化生成 near-miss 值。

### Probing Protocol

- **提取点**: 工具输出序列被模型处理后、模型生成下一个 token 之前。具体来说，取工具输出最后一个 token 位置在每一层的 residual stream activation。
- **探针架构**: 
  - Primary: Linear probe (logistic regression on layer activations)
  - Upper bound: 2-layer MLP (hidden dim = 256, ReLU)
  - 如果 linear probe AUC 接近 MLP → 信号线性可分，暗示 explicit encoding
  - 如果 MLP >> linear → 信号存在但需非线性解码
- **训练**: 5-fold CV on 70% data, test on held-out 30%. 报告 mean ± std across folds.
- **核心指标**: AUC-ROC (detection quality), ECE (calibration), per-layer AUC profile, per-error-type breakdown

### Causal Validation Protocol

不能停在"探针检测到了信号"——需要证明因果关系。

1. **Activation Patching (必要性测试)**: 在探针 AUC 最高的层，将 corrupted trace 的 activation patch 为 correct trace 的 activation。如果模型后续行为从"批评/重试"变为"接受/继续"，说明该层 activation 是错误检测的因果来源。

2. **Direction Ablation (充分性测试)**: 用 DAS (Distributed Alignment Search) 或简单的 mean-difference direction 提取"tool-error direction"，然后在 correct trace 上注入该方向。如果模型开始无理由地批评正确的工具输出，说明该方向足以触发错误检测行为。

3. **Temporal Onset Analysis**: 比较信号首次可解码的层（probe onset layer）和模型首次生成批评 token 的位置。如果 probe onset 显著早于 verbal critique onset，进一步支持 pre-verbal 假说。

### Modern Primitive Usage
- **LLM 的角色**: 被诊断对象（frozen），不是工具
- **GPT-5.4 的角色**: 生成 matched corruptions（利用其强大的指令跟随能力生成格式匹配但语义错误的输出）
- **Probing 框架**: 复用 PING 风格的标准化探针训练流程
- **Causal 工具**: 复用 mechanistic interpretability 社区的 activation patching 方法

### Failure Modes and Diagnostics
1. **探针学到格式伪影**: 诊断：在格式完全匹配的对上 AUC 仍高 → 排除。如果 AUC 下降 → 原始结果含伪影，需要更严格的匹配。
2. **信号只在某些错误类型上存在**: 这是有价值的负面结果——揭示模型内部错误检测的边界。
3. **因果消融无效果**: 可能信号分布在多层，单层 patching 不够。Fallback: 多层联合 patching。
4. **模型大小效应**: 小模型可能无此信号。诊断：跨模型大小（7B, 14B, 32B）比较。

### Novelty and Elegance Argument
- **vs ToolScan**: ToolScan 诊断输出文本中的错误模式，不触及隐状态。我们问的是"文本批评之前模型是否已知道"——完全不同的层次。
- **vs CRITIC**: CRITIC 需要额外工具调用来验证。我们证明模型可能根本不需要额外调用——信号已在内部。
- **vs Self-Verification**: Self-Verification 探测推理正确性（模型自身生成的内容）。我们探测工具输出正确性（外部生成的内容）——模型对外部输入的判断机制可能根本不同。
- **vs Lee & Chang (2025)**: 他们分析去毒化场景的自纠正机制。我们分析工具错误检测——场景完全不同，且我们的 benchmark 设计（matched fluent corruptions）是方法论创新。
- **聚焦**: 一个 benchmark + 一个科学发现。没有新模型，没有新训练方法，没有 contribution sprawl。

## Evaluation Sketch
- **验证方式**: 在 ToolMind-Bench 上训练/测试探针，比较 per-layer AUC profile，执行因果消融实验
- **核心指标**: (1) Layerwise AUC-ROC (2) Causal flip rate via activation patching (3) Per-error-type detection heatmap
- **成功标志**: 至少在部分错误类型上，探针 AUC > 0.8，且 activation patching 导致显著的行为翻转
- **失败标志**: 所有错误类型上探针 AUC ≈ 0.5（随机），或 AUC 高但因果消融无效（伪相关）

## Resource Estimate
- **Scale**: MEDIUM (4-6 person-weeks)
- **Compute**: MEDIUM (多 GPU 用于提取大模型隐状态，探针训练本身很轻)
- **Data**: 需要构建 (ToolMind-Bench)，主要工作量在匹配约束验证
