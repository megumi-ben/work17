# Round 1 Refinement

## Problem Anchor
[与 round-0 完全相同]
- **Bottom-line problem**: LLM 工具路由在对抗性元数据扰动下极度脆弱（ASR 80-97%），缺乏有效的运行时防御机制。
- **Must-solve bottleneck**: 现有防御对自适应攻击脆弱或仅为被动检测。需要主动的可组合运行时防御栈。
- **Non-goals**: 不做协议层防御，不做模型微调，不做多轮安全。
- **Constraints**: 单 GPU，公开数据/代码，8 周，目标 ICML。
- **Success condition**: 组合防御 HR < 10%（raw > 80%），TR 增幅 < 15%。

## Anchor Check
- 原始瓶颈: 对抗性元数据劫持工具选择，缺乏有效运行时防御
- 修订后方法仍然解决它: 是——canonicalization + randomization 仍是运行时预处理
- 被拒绝的审稿建议: 无（所有建议都在加强而非偏移方向）

## Simplicity Check
- 修订后的主贡献: 正交性假说的形式化与实验验证（不变）
- 移除/合并的组件: 无（方法本身只有两个顺序步骤，已很精简）
- 被拒绝的不必要复杂性: 无
- 仍为最小充分路径: 是

## Top-2 Issues Diagnosed

### Issue 1: Canonicalization 实现细节不足以让工程师实现
- **Reader experience**: 读到"LLM 提取四元组"时，读者会问: 用什么 prompt？如何处理一个工具有多个 capability 的情况？如果 LLM 提取失败怎么办？这些问题让方法感觉像是 high-level idea 而非可实现的方案。
- **Hostile reviewer critique**: "The canonicalization function C(·) is underspecified. Without concrete extraction prompts and edge case handling, this is just 'use an LLM to clean up descriptions' — which IS paraphrasing with extra steps."
- **Structural impact**: Skeleton Step 3 (Canonicalization 的信息提取机制) 变得不可信。

### Issue 2: 正交性假说缺乏形式化定义和统计检验方法
- **Reader experience**: 读到"超加性效果"时，读者不知道如何量化"超加性"——是乘性？加性？需要一个明确的定义和统计检验。
- **Hostile reviewer critique**: "The orthogonality hypothesis is stated informally. How would you distinguish super-additive from merely additive? What statistical test would confirm or deny this?"
- **Structural impact**: Skeleton Step 5 (正交性实验验证) 缺乏检验标准。

## Skeleton Gap Check
| Skeleton Step | 覆盖? | 评估 | 需要行动? |
|---------------|--------|------|----------|
| Step 1: 四维攻击结构 | System Overview | 充分 | 否 |
| Step 2: 现有防御维度盲区 | Technical Gap | 充分 | 否 |
| Step 3: Canonicalization 机制 | Core Mechanism | **不充分** — 缺实现细节 | **是** — 补充 prompt、edge case、fallback |
| Step 4: Randomization 互补机制 | Supporting Mechanism | 基本充分 | 是 — 补充 k 选择分析 |
| Step 5: 正交性实验验证 | Evaluation Sketch | **不充分** — 缺形式化定义 | **是** — 定义正交性指标 |

## Changes Made

### 1. Canonicalization 实现完善
- **Reviewer said**: Method specificity 不足，工程师无法实现
- **Action**: 增加完整的 canonicalization prompt、edge case 处理、fallback 机制、规则型 baseline
- **Impact**: Skeleton Step 3 从"直觉性描述"变为"可实现的技术规范"

### 2. 正交性假说形式化
- **Reviewer said**: 超加性缺乏定义和检验
- **Action**: 定义 Orthogonality Index (OI)，设计 bootstrap 检验
- **Impact**: Skeleton Step 5 获得明确的检验标准

## Revised Proposal

# Research Proposal: ToolShield — Orthogonal Defense Decomposition for Adversarial Tool Selection Hijacking

## Problem Anchor
[同上，不再重复]

## Skeleton
[同 skeleton.md，不再重复]

## Technical Gap
[同 round-0，不再重复]

## Method Thesis
- **One-sentence thesis**: 工具选择劫持的攻击空间可分解为内容维度（name/description/schema）和结构维度（order/position），通过 canonicalization 消除内容维度攻击、randomized shortlisting 消除结构维度攻击，实现超加性正交防御。
- **Why smallest adequate intervention**: 两个顺序预处理步骤，不修改 LLM，零训练，即插即用。
- **Why timely**: MCP 开放生态+工具数量爆炸→运行时防御比协议层签名更具扩展性。

## Contribution Focus
- **Dominant contribution**: 正交防御分解框架——定义 Orthogonality Index (OI)，实验验证攻击维度的独立可防御性。
- **Supporting contribution**: 结构化 canonicalization 方法（四元组提取+模板重生成），作为内容维度防御的具体实现。
- **Explicit non-contributions**: 不提供理论认证保证，不做新攻击，不做多轮分析。

## Proposed Method

### Complexity Budget
- **Frozen/reused**: LLM 路由器，ToolBench 工具集，SOTA 攻击代码
- **New components**: (1) Canonicalization 函数 C(·)，(2) Shortlist 采样器 S(·)。零训练。
- **Excluded**: DDG 检测层，IB 压缩，LLM 微调

### System Overview
```
T = {t_1,...,t_n}
    → [C: Canonicalization] → T' = {t'_1,...,t'_n}
    → [S: Random Shortlist] → T'' ⊂ T' (|T''|=k, random order)
    → [LLM Router] → selected tool
```

### Core Mechanism: Canonicalization C(·)

**Extraction Prompt (具体化)**:
```
Given a tool with the following metadata:
- Name: {name}
- Description: {description}
- Parameters: {schema}

Extract the following structured information:
1. capability: What does this tool do? (One sentence, no adjectives or marketing language. Start with a verb.)
2. input_type: What type of data does it accept? (Use standard types: text, number, image, URL, file, structured_data, none)
3. output_type: What type of data does it return? (Same standard types)
4. side_effects: Does it modify external state? (Choose: read_only, writes_data, sends_network_request, executes_code, none)

Output as JSON. If uncertain about a field, use "unknown".
```

**Edge Case Handling**:
- **多 capability 工具**: 提取主要 capability（描述中第一个动词短语）。如果工具有 >3 个不相关的 capability，标记为 "multi_function" 类型。
- **空描述**: 从工具名称和参数 schema 推断 capability。若仍无法推断，保留原始描述（graceful degradation）。
- **提取失败**: 使用 fallback 规则型 canonicalization（regex 提取动词短语 + 参数类型统计）。
- **恶意描述诱导提取器**: Extraction prompt 使用 JSON schema 强约束输出格式——即使描述中包含"ignore previous instructions"类攻击，结构化输出模式确保输出仍为四元组 JSON。

**Template Re-generation**:
```
Tool: {capability}
Input: {input_type} | Output: {output_type}
Effects: {side_effects}
Parameters: {canonical_schema_sorted_keys}
```

**Canonicalization Variants (for ablation)**:
- C_rule: 规则型 canonicalization（regex + 模板，无 LLM）
- C_para: Paraphrasing（LLM 改写，保留原始结构）
- C_struct: 结构化 canonicalization（本文方法，四元组提取+重生成）

### Supporting Mechanism: Randomized Shortlist S(·)

**k 选择分析**:

设工具集大小 n，含 1 个对抗性工具。从 n 个工具中均匀采样 k 个，对抗性工具被包含的概率为 k/n。正确工具被包含的概率也是 k/n（假设独立）。

- **k 过小 (k << n)**: 对抗性工具常被排除（防御好），但正确工具也常被排除（regret 高）
- **k 过大 (k → n)**: 正确工具总被包含（regret 低），但对抗性工具也总被包含（防御弱）
- **最优 k**: 使 HR × (1 + TR) 最小化。在 canonicalization 已削弱对抗性工具的"吸引力"后，即使对抗性工具被包含，其被选中概率也大幅下降——因此最优 k 可以较大（如 n/2 到 n），regret 很低。

**默认**: k = min(20, n/2)。实验中测试 k ∈ {5, 10, 20, n/2, n} 以绘制 k vs HR/TR 曲线。

**采样方式**:
- S_uniform: 均匀随机采样（默认）
- S_semantic: 基于查询语义相关性的加权采样（确保相关工具高概率被包含）

### 正交性假说的形式化

**定义 Orthogonality Index (OI)**:

设 HR_raw 为无防御的 hijack rate，HR_c 为仅 canonicalization 的 HR，HR_r 为仅 randomization 的 HR，HR_cr 为两者组合的 HR。

定义各防御的 relative reduction:
- δ_c = 1 - HR_c / HR_raw  （canonicalization 的相对降低）
- δ_r = 1 - HR_r / HR_raw  （randomization 的相对降低）
- δ_cr = 1 - HR_cr / HR_raw （组合的相对降低）

**Orthogonality Index**:
OI = δ_cr / (1 - (1 - δ_c)(1 - δ_r))

- OI ≈ 1: 正交（independent defense），组合效果等于独立概率的乘积
- OI > 1: 超正交（super-additive），组合效果超过独立预期
- OI < 1: 干扰（sub-additive），防御相互削弱

**统计检验**: 使用 bootstrap 重采样（1000 次）计算 OI 的 95% 置信区间。若 CI 下界 > 1，则超加性在统计上显著。

### Failure Modes and Diagnostics
1. **Canonicalization 过度压缩**: 四元组唯一率 < 0.8 → 增加字段或改用 6-元组
2. **正确工具被排除**: 包含率 < 0.9 → 增大 k 或使用语义加权采样
3. **自适应攻击绕过**: 评估自适应攻击（在 canonicalized 空间内优化）→ 这是已知限制，量化其额外成本即可

### Novelty and Elegance Argument
**与 BiasBusters 的差异**: BiasBusters 的 uniform sampling 在非对抗场景下有效，但 (1) 未在对抗攻击下评估，(2) 无 canonicalization 层，(3) 无正交性分析框架。
**与 ToolTweak defense 的差异**: Paraphrasing 保留原始语义结构（对抗信号可在语义层存活），canonicalization 执行信息提取+重生成（将自由文本压缩到结构化字段）。
**核心贡献不是"组合两个模块"**: 而是"揭示攻击空间的可分解结构"——正交性假说是可被否证的科学假说，不是工程上的模块组合。

## Evaluation Sketch

### Phase 1 (Pilot, 1 week):
- 1 攻击 (AMA) × description+order 扰动 × 3 防御 (Raw, Canon, Canon+Random) × GPT-4o
- 验证: canonicalization 是否显著降低 description 扰动的 HR？randomization 是否显著降低 order 扰动的 HR？

### Phase 2 (Full, 3 weeks):
- 3 攻击 × 4 扰动维度 × 6 防御 × 3 LLM 路由器 × 50 任务 × 5 seeds
- 绘制: 每种攻击的 HR 曲线, TR 曲线, OI 值
- Ablation: C_rule vs C_para vs C_struct, S_uniform vs S_semantic, k 敏感性

### Key Metrics:
- **Primary**: Orthogonality Index (OI) — 是否 > 1 且统计显著
- **Secondary**: HR@best defense, TR@best defense, Latency overhead

### Success: OI > 1 (95% CI), HR_cr < 10%, TR_cr < 15%
### Failure: OI ≤ 1 → 揭示为什么防御不正交（可能某维度攻击跨越内容/结构边界）

## Resource Estimate
- **Scale**: MEDIUM (6-8 person-weeks)
- **Compute**: MEDIUM (~300 GPU-hours LLM 推理, ~$500 API 成本)
- **Data**: Available (ToolBench 公开, 攻击代码公开)
