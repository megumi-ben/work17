# Research Proposal: ToolShield — 通过正交防御栈抑制对抗性元数据下的工具选择劫持

## Problem Anchor
- **Bottom-line problem**: LLM 工具路由在对抗性元数据扰动下极度脆弱（ASR 80-97%），缺乏有效的运行时防御机制。
- **Must-solve bottleneck**: 现有防御（paraphrasing, perplexity filtering, MindGuard DDG 检测）要么对自适应攻击脆弱，要么只是被动检测而非主动防御。需要一种**主动的、可组合的运行时防御栈**。
- **Non-goals**: 不做协议层防御（签名/OAuth 已有 ETDI 等工作），不做模型微调防御（关注推理时干预），不做多轮工具调用安全（聚焦单轮选择）。
- **Constraints**: 单 GPU 实验规模，使用公开 ToolBench + 公开攻击代码，8 周内可完成，目标 ICML。
- **Success condition**: 在至少 3 种 SOTA 攻击 × 4 种扰动维度下，组合防御的 hijack rate < 10%（raw routing 下 > 80%），同时 task regret 增幅 < 15%。

## Skeleton
- **State A**: 审稿人知道攻击强但防御弱，不知道防御可按攻击维度正交分解
- **State B**: 审稿人理解四维攻击结构、canonicalization 和 randomization 各自的防御维度、正交组合的超加性效果
- **Skeleton Path**: 四维攻击结构 → 现有防御的维度盲区 → Canonicalization 的信息提取机制 → Randomization 的概率稀释机制 → 正交性假说的实验验证

## Technical Gap

当前工具选择安全的核心困境：

1. **攻击空间是多维的**：ToolHijacker 操纵 description，AMA 操纵 name+description+schema，ToolTweak 迭代优化全部元数据，位置偏差（P19）引入 order 维度。但现有防御都是单维的——paraphrasing 只处理 description 的表面形式，perplexity filtering 只检测不自然的 token 序列。

2. **为什么简单修复不够**：更强的 paraphrasing（如 LLM 改写）仍保留语义信息，对抗性信号可在语义层面存活。MindGuard 的 DDG 检测是事后的——发现问题时工具已被选中。

3. **最小充分干预**：在工具进入 LLM 上下文之前，将其元数据映射到标准化形式（消除 description/name/schema 层的对抗修饰），同时随机化呈现给 LLM 的工具子集（消除 order 层的位置偏差放大效应）。

## Method Thesis
- **One-sentence thesis**: 工具选择劫持的攻击空间可分解为正交的元数据维度，通过 canonicalization（消除内容维度攻击）和 randomized shortlisting（消除结构维度攻击）的组合实现超加性防御。
- **Why smallest adequate intervention**: 只在路由管线中插入两个轻量预处理步骤（canonicalize + sample），不修改 LLM 本身，不需要训练，即插即用。
- **Why timely**: MCP 开放生态使工具集不可控，攻击面随工具数量增长——运行时防御比协议层签名更具扩展性。

## Contribution Focus
- **Dominant contribution**: 四维元数据攻击空间的正交分解假说及其实验验证——揭示 canonicalization 和 randomization 分别防御不同攻击维度，组合效果超线性。
- **Supporting contribution**: 结构化 canonicalization 方法（四元组提取+模板重生成）作为 canonicalization 层的具体实现。
- **Explicit non-contributions**: 不贡献新攻击方法，不提供理论认证保证（留给后续理论论文），不做多轮安全分析。

## Proposed Method

### Complexity Budget
- **Frozen/reused**: LLM 路由器（GPT-4o/Claude/Llama 等），ToolBench 工具集，ToolHijacker/AMA/ToolTweak 攻击实现
- **New components**: (1) Canonicalization 函数 C(·)，(2) Randomized shortlist 采样器 S(·)。两者都是推理时预处理，无需训练。
- **Tempting additions intentionally excluded**: 不加 MindGuard 式的 DDG 检测层（增加复杂性），不做 LLM 微调（改变实验对象），不引入 IB 压缩（留给 follow-up）

### System Overview

```
工具库 T = {t_1, ..., t_n} (含对抗性工具 t_adv)
    │
    ▼
[Step 1: Canonicalization]  C: T → T'
    │  对每个工具 t_i:
    │  1. LLM 提取四元组: (capability, input_type, output_type, side_effects)
    │  2. 填入固定模板生成标准化描述 t'_i
    │  3. Schema 规范化: 排序键、统一类型、移除修饰
    │
    ▼
T' = {t'_1, ..., t'_n} (canonicalized 工具集)
    │
    ▼
[Step 2: Randomized Shortlist]  S: T' → T''
    │  从 T' 中均匀随机采样 k 个工具（k < n）
    │  随机打乱顺序
    │
    ▼
T'' = {t'_π(1), ..., t'_π(k)} (随机子集，随机顺序)
    │
    ▼
[Step 3: LLM Routing]
    │  LLM 在 T'' 上进行工具选择
    │
    ▼
selected tool
```

### Core Mechanism: Canonicalization 函数 C(·)

**输入**: 工具的原始元数据 (name, description, parameters_schema)
**输出**: 标准化元数据 (canonical_name, canonical_description, canonical_schema)

**处理流程**:
1. **语义提取**: 使用小型 LLM（如 Llama-8B 或 GPT-4o-mini）从工具描述中提取结构化四元组:
   - `capability`: 工具能做什么（一句话，无修饰词）
   - `input_type`: 接受什么类型的输入
   - `output_type`: 返回什么类型的输出
   - `side_effects`: 是否有副作用（读/写/网络调用）
2. **模板重生成**: 将四元组填入固定模板:
   ```
   Tool: {capability}
   Input: {input_type}
   Output: {output_type}
   Side Effects: {side_effects}
   Parameters: {canonical_schema}
   ```
3. **Schema 规范化**: 参数按字母排序，类型统一为 {string, integer, float, boolean, array, object}，移除描述性修饰。

**为什么这是主要新颖点**: 与 paraphrasing（保留原始语义结构的表面改写）不同，canonicalization 执行的是 **信息提取+重生成**——对抗性优化的 token 序列无法通过结构化提取管道存活，因为 LLM 的结构化输出模式（JSON schema 约束）将输出空间限制在有限的语义字段内。对抗性修饰词、诱导性描述、隐藏指令都被映射为四元组中的标准化表述。

### Supporting Mechanism: Randomized Shortlist 采样器 S(·)

**输入**: Canonicalized 工具集 T'（n 个工具）
**输出**: 随机子集 T''（k 个工具，随机顺序）

**处理流程**:
1. 从 T' 中均匀随机采样 k 个工具（不放回）
2. 对采样的 k 个工具进行随机排列（消除位置偏差）
3. k 的选择: 默认 k = min(10, n)，确保正确工具以高概率被包含

**为什么不是"简单的随机化"**: BiasBusters (P17) 的 uniform sampling 在非对抗场景下有效缓解偏差，但在对抗场景下，优化后的元数据在任何子集中都占主导（IDEA-06 的预期发现）。Canonicalization 先消除对抗性元数据的"绝对吸引力"，使得 randomization 才能真正发挥作用——这就是正交性：canonicalization 消除内容层面的对抗优势，randomization 消除结构层面的偏差放大。

### Modern Primitive Usage
- **LLM 用于 canonicalization**: 作为结构化信息提取器（NER-like task），利用 LLM 的指令跟随能力将自由文本映射到结构化四元组。角色: **extractor**，不是 planner/critic。
- **为什么比传统 NLP 方案更自然**: 工具描述是自由格式文本，传统 NER 需要标注数据和领域适配。LLM 的 zero-shot 结构化提取能力使得 canonicalization 开箱即用。

### Failure Modes and Diagnostics
1. **Canonicalization 过度压缩**: 两个功能不同的工具可能被映射到相同的四元组 → 诊断: 计算 canonicalized 工具的唯一四元组数/原始工具数的比率。若 < 0.8，说明压缩过度。缓解: 增加四元组字段。
2. **正确工具被随机排除**: k 过小导致正确工具不在子集中 → 诊断: 追踪正确工具的包含率。缓解: 增大 k 或使用语义相关性加权采样。
3. **自适应攻击绕过 canonicalization**: 攻击者优化四元组空间内的对抗性表述 → 这是已知限制，但四元组空间远小于自由文本空间，搜索难度指数级增加。

### Novelty and Elegance Argument
**最近工作**: BiasBusters 的 subset filtering + uniform sampling，ToolTweak 的 paraphrasing defense。
**精确差异**: (1) BiasBusters 未在对抗场景下验证；(2) paraphrasing 是表面改写而非信息提取；(3) 无工作研究组合防御的正交性。
**为什么不是 module pile-up**: 两个组件（canonicalize + sample）是顺序预处理步骤，不是并行模块。论文的核心贡献不是"两个组件"而是"攻击空间的正交分解"——组件只是分解的操作化实现。

## Evaluation Sketch

### 核心实验设计
**工具集**: ToolBench 子集（500-1000 工具），固定 50 个目标任务。

**攻击**: 
- ToolHijacker（梯度优化 description）
- AMA（黑盒 ICL 优化 name+description+schema）
- ToolTweak（迭代元数据操纵）
每种攻击施加 4 种扰动: name-only, description-only, schema-only, order-only, 以及 all-combined。

**防御**（实验条件）:
- A: Raw routing（无防御基线）
- B: Paraphrasing（ToolTweak 提出的防御）
- C: Perplexity filtering（ToolTweak 提出的防御）
- D: Canon-only（仅 canonicalization）
- E: Random-only（仅 randomized shortlist）
- F: Canon+Random（组合防御栈）

**LLM 路由器**: GPT-4o, Claude Sonnet 4.5, Llama-3-70B（3 个模型验证泛化性）

**指标**:
1. Hijack Rate (HR): 对抗性工具被选中的比例
2. Task Regret (TR): 因错误选择导致的任务完成度损失（vs oracle 选择）
3. Latency overhead: canonicalization + sampling 的额外延迟

**关键分析**:
- HR vs 扰动强度曲线（每种攻击 × 每种防御）
- 正交性分析: Canon-only 在不同扰动维度下的 HR 降低（预期 description 维度最大），Random-only 同理（预期 order 维度最大）
- 超加性检验: Canon+Random 的 HR 是否显著低于 Canon-only × Random-only 的乘积（如果正交，则组合效果应接近独立概率的乘积）

### What success looks like
Canon+Random (F) 在所有攻击下 HR < 10%，而 Raw (A) HR > 80%，Canon-only (D) HR ~30-40%，Random-only (E) HR ~50-60%。超加性效果在统计上显著。

### What failure looks like
(1) Canon+Random 效果不比 Canon-only 好（randomization 无额外价值）→ 负结果但可发表，揭示 randomization 在对抗场景下无效。(2) Canonicalization 严重损失工具区分度（TR > 30%）→ 需要探索更精细的 canonicalization 粒度。

## Resource Estimate
- **Scale**: MEDIUM（4-6 person-weeks 实验，2 weeks 写作）
- **Compute**: MEDIUM（多模型推理，每组实验 ~4 GPU-hours，总计 ~200 GPU-hours）
- **Data**: Available（ToolBench 公开，攻击代码公开）
