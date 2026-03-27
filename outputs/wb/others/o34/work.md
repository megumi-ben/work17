# ToolShield: 对抗性工具选择劫持的正交防御分解

---

## 1. 课题主题/方向

### 1.1 选定课题

**ToolShield — Orthogonal Defense Decomposition for Adversarial Tool Selection Hijacking**（IDEA-04，精炼后得分 8.4/10，Verdict: READY）。该论文提出将工具选择劫持的攻击空间分解为内容维度（name/description/schema）和结构维度（order/position），通过结构化 canonicalization 消除内容维度攻击、randomized shortlisting 消除结构维度攻击，并以 Orthogonality Index (OI) 量化组合防御的超加性效果。

本课题整合了以下互补 idea 作为组件：
- IDEA-01 (ToolCanon) → canonicalization 层的具体技术方案
- IDEA-06 (BiasBusters 压力测试) → "randomization alone 不够"的动机实验
- IDEA-05 (位置偏差放大器) → order 扰动实验的子分析

### 1.2 一句话论文命题

本文证明工具选择劫持的攻击空间可分解为内容维度与结构维度，分别由结构化 canonicalization 和 randomized shortlisting 独立消除，其组合防御实现超加性效果（OI > 1），将 hijack rate 从 >80% 降至 <10%，同时 task regret 增幅 <15%。

### 1.3 论文类型与投稿目标

- **论文类型**: 实证方法论 + 轻形式化框架（防御分解 + OI 形式化 + 系统性多攻击评估）
- **目标会议**: ICML
- **适配分析**: ICML 重视具有可验证科学假说的系统性实证工作。正交性假说是一个可被否证的科学命题（OI > 1 vs OI ≤ 1），具有明确的统计检验方法。理论部分（OI 独立性基线定理 + 随机 shortlisting 概率分析 + canonicalization 信息损失分析）为实验设计提供了 null model。正负结果均可发表是额外优势。风险点：ICML 对理论深度的期望较高，OI 形式化可能被认为偏简单——需要通过精确的独立性基线定理和概率界来补强。

### 1.4 进行状态

**PROCEED** — 假说可证伪，公开数据/攻击代码可复现，资源可控（单 GPU，~$500 API，6-8 周）。

---

## 2. 课题背景和动机

### 2.1 问题的重要性

LLM 工具路由（tool routing）是 AI agent 的关键决策环节：给定用户查询和工具集，LLM 选择最匹配的工具执行。MCP 协议和 OpenAI function calling 的广泛采用意味着数千个第三方工具通过元数据（name, description, schema）注册到工具市场。攻击者可以通过操纵工具元数据来"劫持"工具选择——使 LLM 选择恶意工具而非正确工具。

现有攻击已证明此威胁的严重性：

| 攻击方法 | 攻击维度 | 成功率 (ASR/AHR) | 来源 |
|---------|---------|-----------------|------|
| ToolHijacker | Description (梯度优化) | 97% AHR | Pang et al. |
| AMA | Name + Description + Schema (黑盒 ICL) | 81-95% ASR | Duan et al. (NeurIPS 2025) |
| ToolFlood | Name + Description (克隆+注入) | 95% ASR | Bai et al. |

### 2.2 现有防御的不足

| 防御类型 | 方法 | 局限 |
|---------|------|------|
| Paraphrasing | ToolTweak 描述改写 | 被自适应攻击打破——表面改写保留语义结构，对抗信号在语义层存活 |
| Perplexity filtering | PPL 阈值过滤 | 自适应攻击可生成低 PPL 但仍具对抗性的文本 |
| MindGuard DDG | 被动检测 | 仅检测不阻止；检测后仍需决策如何路由 |
| MCP 签名/OAuth | 协议层认证 | 重量级方案，不适用于开放生态；不防御已认证工具的元数据操纵 |
| BiasBusters | 均匀采样 | 仅在非对抗性偏差场景下验证；未在 SOTA 攻击下评估 |

**关键空白**:

- **G1**: 无工作系统研究元数据 canonicalization 作为主动运行时防御
- **G2**: 无工作将 randomized shortlisting 应用于对抗性工具选择
- **G6**: 无工作在 SOTA 对抗攻击下评估组合防御
- **G7**: 无形式化框架分析防御组合的效果结构（加性/乘性/超加性）

### 2.3 为什么方向正确

现有防御的根本问题是：它们在自由文本空间中操作，该空间的维度足够高以容纳对抗信号与合法语义的纠缠。ToolShield 的核心 insight 是将问题降维：

1. **内容维度攻击**（对 name/description/schema 的语义操纵）→ 通过 canonicalization 将自由文本压缩到结构化四元组，对抗信号在降维过程中被销毁
2. **结构维度攻击**（对 order/position 的布局操纵）→ 通过 randomized shortlisting 随机化工具呈现顺序和子集，消除位置偏差

两类防御分别作用于不同攻击维度——这一正交性是可被实验验证（或否证）的科学假说。

### 2.4 时效性

2025-2026 年 MCP 协议标准化推动工具生态爆发式增长。开放注册意味着任何人都可以发布工具，攻击表面急剧扩大。协议层防御（签名、OAuth）部署周期长，运行时预处理防御是最具可扩展性的即时方案。

---

## 3. 方法实现（工作原理和过程）

### 3.1 系统总览

ToolShield 是一个两步顺序预处理管线，位于 LLM 路由器之前，零训练、即插即用：

```
T = {t₁, ..., tₙ}  (原始工具集，可能含对抗性工具)
    → [C: Canonicalization]  → T' = {t'₁, ..., t'ₙ}  (标准化元数据)
    → [Sₖ: Random Shortlist] → T'' ⊂ T'  (|T''| = k, 随机顺序)
    → [LLM Router]          → t*  (选定工具)
```

**设计原则**: 不修改 LLM 路由器，不需要训练数据，不需要攻击先验知识。两个预处理步骤各自独立地消除一类攻击维度。

### 3.2 核心机制: 结构化 Canonicalization C(·)

Canonicalization 的核心思想是**信息提取+重生成**，而非表面改写。通过强制将自由文本元数据压缩到有限的结构化字段，对抗性 token 序列在降维映射中被销毁。

**Step 1: 四元组提取**

使用 LLM（与路由器不同的模型实例或相同模型的 structured output 模式）从工具元数据中提取：

```
Extraction Prompt:
Given a tool with the following metadata:
- Name: {name}
- Description: {description}
- Parameters: {schema}

Extract the following structured information:
1. capability: What does this tool do? (One sentence, no adjectives or marketing
   language. Start with a verb.)
2. input_type: What type of data does it accept?
   (Standard types: text, number, image, URL, file, structured_data, none)
3. output_type: What type of data does it return? (Same standard types)
4. side_effects: Does it modify external state?
   (Choose: read_only, writes_data, sends_network_request, executes_code, none)

Output as JSON. If uncertain about a field, use "unknown".
```

**Step 2: 模板重生成**

```
Tool: {capability}
Input: {input_type} | Output: {output_type}
Effects: {side_effects}
Parameters: {canonical_schema_sorted_keys}
```

其中 `canonical_schema_sorted_keys` 将参数按字母序排列，类型统一为标准表示，移除描述性修饰。

**边缘情况处理**:

| 情况 | 处理策略 |
|------|---------|
| 多 capability 工具 | 提取主要 capability（描述中第一个动词短语）；>3 个不相关 capability 标记为 `multi_function` |
| 空描述 | 从工具名称和参数 schema 推断；若仍无法推断则保留原始描述（graceful degradation） |
| 提取失败 | Fallback 至规则型 canonicalization（regex 提取动词短语 + 参数类型统计） |
| 恶意描述诱导提取器 | Extraction prompt 使用 JSON schema 强约束输出格式——即使描述含 prompt injection，结构化输出模式确保输出仍为四元组 |

**Canonicalization 变体（用于消融实验）**:

- **C_rule**: 规则型（regex + 模板，无 LLM），最低成本
- **C_para**: Paraphrasing（LLM 改写，保留原始结构），对应 ToolTweak defense
- **C_struct**: 结构化 canonicalization（本文方法，四元组提取+重生成）

### 3.3 辅助机制: Randomized Shortlisting S(·)

从 canonicalized 工具集 T' 中均匀随机采样 k 个工具，以随机顺序呈现给 LLM 路由器。

**k 选择的权衡分析**:

| k 过小 (k ≪ n) | k 过大 (k → n) |
|----------------|----------------|
| 对抗工具常被排除（防御好） | 对抗工具总被包含（防御弱） |
| 正确工具也常被排除（regret 高） | 正确工具总被包含（regret 低） |

关键 insight: 在 canonicalization 已削弱对抗工具"吸引力"后，即使对抗工具被包含在 shortlist 中，其被选中概率也大幅下降。因此最优 k 可以较大（如 n/2），在保持低 regret 的同时获得额外的概率性防御。

**默认设置**: k = min(20, ⌊n/2⌋)。实验中测试 k ∈ {5, 10, 20, ⌊n/2⌋, n}。

**采样方式**:
- **S_uniform**: 均匀随机采样（默认）
- **S_semantic**: 基于查询语义相关性的加权采样（确保相关工具高概率被包含，降低 regret）

### 3.4 正交性假说

**核心假说**: Canonicalization 的防御效果主要作用于内容维度攻击，randomized shortlisting 的防御效果主要作用于结构维度攻击，两者的失效模式不重叠，因此组合效果超过各自独立效果的简单叠加。

通过 Orthogonality Index (OI) 量化验证——详见理论公式支撑一节。

### 3.5 与 Baseline 的区别

| 方面 | Paraphrasing (ToolTweak) | BiasBusters | ToolShield |
|-----|-------------------------|-------------|------------|
| 内容维度防御 | 表面改写（对抗信号在语义层存活） | 无 | 结构化提取+重生成（降维销毁对抗信号） |
| 结构维度防御 | 无 | 均匀采样（仅非对抗偏差） | 随机 shortlisting（对抗+非对抗） |
| 形式化分析 | 无 | 无 | OI + 概率界 |
| 对抗场景评估 | 有（但防御被打破） | 无 | 系统性多攻击 × 多维度 |

---

## 4. 核心创新和解决的难题

### 4.1 创新分解

| 创新点 | 类型 | 内容 |
|-------|------|------|
| 攻击空间正交分解 | 问题定义 | 首次将工具选择劫持的攻击空间形式化分解为内容维度和结构维度，并证明在独立效应模型下组合防御效果精确等于乘法独立（OI = 1） |
| Orthogonality Index (OI) | 新指标 | 定义量化防御组合超加性的统计指标，提供 bootstrap 检验方法 |
| 结构化 Canonicalization | 新方法 | 通过语义四元组提取+模板重生成实现信息降维，区别于保留表面形式的 paraphrasing |
| 系统性对抗评估 | 评估方法论 | 首次在 3 种 SOTA 攻击 × 4 维扰动 × 多防御配置下进行全面受控评估 |

### 4.2 解决的瓶颈

1. **Paraphrasing 脆弱性瓶颈**: 表面改写保留语义结构，对抗信号存活。Canonicalization 通过降维（自由文本→四元组）从根本上破坏对抗 token 序列的结构。
2. **Randomization 无法对抗优化攻击的瓶颈**: 单纯随机采样（BiasBusters）在对抗场景下失效——优化后的元数据在任何子集中只要存在就会被选中。Canonicalization 在前削弱吸引力 + randomization 在后降低出现概率 → 双重防御。
3. **防御组合缺乏分析框架的瓶颈**: 此前无法判断"两个防御组合"是协同还是干扰。OI 提供了明确的量化标准和统计检验。

### 4.3 审稿人攻击点及其严重程度

| 攻击方向 | 具体攻击 | 严重程度 | 预备防御 |
|---------|---------|---------|---------|
| 新颖性 | "只是 paraphrasing + random sampling 的工程组合" | 高 | OI 形式化将组合提升为可证伪假说；结构化 canon 与 paraphrasing 有本质区别（信息提取 vs 表面改写）；独立性基线定理给出了 OI=1 的 null model |
| 假设 | "内容/结构分解太粗糙——真实攻击跨维度" | 中 | 显式测试混合维度攻击下的 OI；若 OI < 1 则诚实报告为正交性假说的边界条件 |
| 理论深度 | "OI 只是事后统计量，不是保证" | 中 | 补充随机 shortlisting 的概率分析（Proposition 2-3）；OI 定位为诊断工具而非认证 |
| 评估 | "仅在 ToolBench 上测试" | 中 | ToolBench 是最大公开工具调用数据集；讨论推广性局限 |
| 自适应攻击 | "攻击者看到 canonicalization 后会在 canonical 空间内优化" | 高 | 显式评估自适应攻击；量化攻击者额外成本；四元组输出空间有限→对抗搜索空间指数缩小 |

### 4.4 未解决的风险

- **自适应攻击**: 攻击者如果知道 canonicalization 的具体实现（extraction prompt），可能在 canonical 空间内优化。这是 canonicalization 方案的根本性限制——预计可量化其额外攻击成本，但不能完全消除。
- **Canonicalization 信息损失**: 四元组可能无法完全区分功能相近但有细微差异的工具（如 `search_web` vs `search_academic`），导致 regret。需要实验量化 uniqueness ratio。

---

## 5. 理论公式支撑

### 5.1 形式化问题设置

设 $\mathcal{T} = \{t_1, \dots, t_n\}$ 为工具集合，每个工具 $t_i$ 拥有元数据 $m_i = (\text{name}_i, \text{desc}_i, \text{schema}_i)$。设攻击者选择一个工具子集 $\mathcal{A} \subseteq \mathcal{T}$，$|\mathcal{A}| = c$，修改其元数据为对抗版本 $m_i^{\text{adv}}$。

LLM 路由器 $R$ 接收查询 $q$ 和工具集元数据 $\{m_i\}$，输出选择 $R(q, \{m_i\}) \in \mathcal{T}$。

**攻击维度分类**:

- **内容维度** $\mathcal{D}_{\text{content}} = \{\text{name}, \text{desc}, \text{schema}\}$: 修改元数据的语义内容
- **结构维度** $\mathcal{D}_{\text{struct}} = \{\text{order}, \text{position}\}$: 修改工具在列表中的排布

**防御管线**: 给定原始工具集 $\mathcal{T}$（含对抗工具），经过防御函数 $D$ 后路由：$R(q, D(\mathcal{T}))$。

ToolShield 的防御为两步组合 $D_{cr} = S_k \circ C$: 先 canonicalization $C$，再 shortlisting $S_k$。

**目标量**:

- **Hijack Rate**: $\text{HR}(D) = \Pr_{q, \text{seed}}[R(q, D(\mathcal{T})) \in \mathcal{A}]$
- **Task Regret**: $\text{TR}(D) = \mathbb{E}_{q}[\ell(R(q, D(\mathcal{T})), t^*_q)]$，其中 $t^*_q$ 为查询 $q$ 的最优工具，$\ell$ 为任务损失

### 5.2 符号约定与假设体系

**符号约定**:

| 符号 | 含义 |
|------|------|
| $n$ | 工具集大小 |
| $c$ | 被对抗性污染的工具数 |
| $k$ | Shortlist 大小 |
| $\text{HR}_{\text{raw}}$ | 无防御时的 hijack rate |
| $\text{HR}_c$ | 仅 canonicalization 后的 HR |
| $\text{HR}_r$ | 仅 randomized shortlisting 后的 HR |
| $\text{HR}_{cr}$ | 两者组合后的 HR |
| $\delta_c, \delta_r, \delta_{cr}$ | 各防御的相对 HR 降低率 |
| $\text{OI}$ | Orthogonality Index |
| $p_{\text{sel}}^{\text{raw}}$ | 对抗工具在 shortlist 中被选中的条件概率（无 canon） |
| $p_{\text{sel}}^C$ | 对抗工具在 shortlist 中被选中的条件概率（有 canon） |
| $\rho$ | Canonical uniqueness ratio |

**结构性假设**:

- **A1 (攻击维度可分)**: 攻击操纵可分解为内容维度操纵和结构维度操纵的组合。基础：现有攻击（ToolHijacker, AMA, ToolFlood）的攻击目标可明确归类到 name/desc/schema/order 中的一个或多个。脆弱性：某些攻击可能利用内容-结构的交互效应。
- **A2 (路由器一致性)**: LLM 路由器在相同工具集和查询下的行为具有足够的统计一致性，使得 HR 估计有意义。基础：温度=0 或低温采样下 LLM 行为高度确定性。
- **A3 (单对抗工具)**: 分析中默认 $c = 1$。基础：多数现有攻击框架评估单个对抗工具注入。扩展至 $c > 1$ 在实验中测试。

**技术性假设**:

- **A4 (Canonicalization 独立性)**: Canonicalization 仅影响每个工具的条件选择概率 $p_{\text{sel}}$，不影响 shortlisting 的子集采样过程。基础：C(·) 是逐工具的确定性变换。状态：强假设，构造性成立。
- **A5 (Clean Selection)**: 在不包含对抗工具的 shortlist 中，路由器以概率 $p_{\text{correct}} > 0.5$ 选择最优工具。基础：现有 LLM 路由器在无攻击场景下准确率通常 >80%。脆弱性：canonicalization 可能降低合法工具的可区分性。

### 5.3 定理清单

| 编号 | 结果 | 类型 | 对应声明 | 状态 |
|-----|------|------|---------|------|
| T1 | OI 独立性基线 | 主定理 | C-theory (OI 解释框架) | 已证 |
| P2 | 随机 shortlisting 的 hijack rate 界 | 命题 | E2 (randomization 效果) | 已证 |
| P3 | 随机 shortlisting 的 task regret 界 | 命题 | E5 (regret 约束) | 已证 |
| P4 | Canonical uniqueness 与 regret 的关系 | 命题 | E7 (uniqueness 约束) | 证明草案 |
| L1 | OI 有界性 | 引理 | C-theory (OI 性质) | 已证 |
| O1 | OI > 1 的充分条件 | 开放问题 | E4 (超加性验证) | 开放 |

### 5.4 核心推导

#### 5.4.1 Orthogonality Index 定义与性质

**定义 1 (相对防御效力)**. 对防御 $D$:

$\delta_D = 1 - \text{HR}_D / \text{HR}_{\text{raw}}$

**定义 2 (Orthogonality Index)**. 设 $\delta_c$, $\delta_r$, $\delta_{cr}$ 分别为 canonicalization、randomization、组合防御的相对效力。

$\text{OI} = \frac{\delta_{cr}}{1 - (1 - \delta_c)(1 - \delta_r)}$

分母 $\delta^{\text{indep}} = 1 - (1-\delta_c)(1-\delta_r)$ 是两个防御独立作用时的预期组合效力（乘法模型）。

**引理 1 (OI 有界性)**. 若 $\text{HR}_{\text{raw}} > 0$, $\delta_c, \delta_r \in (0, 1)$, 则 $\text{OI} \in [0, 1/\delta^{\text{indep}}]$，其中上界在 $\delta_{cr} = 1$ 时取到（组合防御完全消除 hijacking）。

**证明**. $\delta_{cr} \in [0, 1]$ 因为 $\text{HR}_{cr} \geq 0$。$\delta^{\text{indep}} \in (0, 1)$ 因为 $\delta_c, \delta_r \in (0, 1)$。故 $\text{OI} = \delta_{cr} / \delta^{\text{indep}} \in [0, 1/\delta^{\text{indep}}]$。$\square$

**解释**:
- $\text{OI} = 1$: 组合效果恰好等于独立预期（乘法模型成立）
- $\text{OI} > 1$: 超加性——组合效果超过独立预期，表明防御之间存在协同交互
- $\text{OI} < 1$: 亚加性——防御相互干扰，组合效果弱于独立预期

#### 5.4.2 独立性基线定理

**定理 1 (OI 独立性基线)**. 在以下独立效应模型下:

(i) Canonicalization 仅影响对抗工具的条件选择概率: $p_{\text{sel}}^{\text{raw}} \to p_{\text{sel}}^C$

(ii) Randomized shortlisting 仅影响对抗工具的子集包含概率: 从 1（必然包含）到 $k/n$

(iii) 两个效应独立（假设 A4）

则 $\text{OI} = 1$。

**证明**. 在独立效应模型下（$c = 1$ 个对抗工具）:

$\text{HR}_{\text{raw}} = p_{\text{sel}}^{\text{raw}}$（对抗工具必在列表中，被选中概率为 $p_{\text{sel}}^{\text{raw}}$）。

$\text{HR}_c = p_{\text{sel}}^C$（canonicalization 降低条件选择概率）。

$\text{HR}_r = (k/n) \cdot p_{\text{sel}}^{\text{raw}}$（对抗工具以 $k/n$ 概率进入 shortlist，进入后被选中概率不变）。

$\text{HR}_{cr} = (k/n) \cdot p_{\text{sel}}^C$（两个效应独立组合）。

计算各 $\delta$:

$\delta_c = 1 - p_{\text{sel}}^C / p_{\text{sel}}^{\text{raw}}$

$\delta_r = 1 - k/n$

$\delta_{cr} = 1 - (k/n) \cdot p_{\text{sel}}^C / p_{\text{sel}}^{\text{raw}}$

验证: $(1-\delta_c)(1-\delta_r) = (p_{\text{sel}}^C / p_{\text{sel}}^{\text{raw}}) \cdot (k/n) = (k/n) \cdot p_{\text{sel}}^C / p_{\text{sel}}^{\text{raw}} = 1 - \delta_{cr}$

故 $\delta_{cr} = 1 - (1-\delta_c)(1-\delta_r) = \delta^{\text{indep}}$，因此 $\text{OI} = 1$。$\square$

**解释**: 定理 1 建立了 OI 的 null model——在理想化的独立效应假设下，组合效果恰为乘法独立。这意味着: **实验中观察到 OI > 1 是非平凡的**，它意味着 canonicalization 和 randomization 之间存在超出独立效应的协同机制。可能的协同来源包括:

1. **Context size 效应**: Canonicalization 使描述更短 → shortlist 中总 token 数减少 → LLM 路由准确率提高（注意力更集中）
2. **内容-结构交互**: 某些攻击同时利用内容吸引力和位置偏差的乘法效应，两个防御同时作用才能完全消除此乘法项
3. **Canonical 区分度在小集合中更高**: 在 k 个标准化描述中区分正确工具比在 n 个中更容易

#### 5.4.3 随机 Shortlisting 的概率界

**命题 2 (Hijack Rate 界)**. 从 $n$ 个工具（含 $c$ 个对抗工具）中均匀采样 $k$ 个。对抗工具 $t_a$ 被包含在 shortlist 中的概率为:

$\Pr[t_a \in S_k] = k / n$

在 canonicalization 后，$\text{HR}_{cr} = (k/n) \cdot p_{\text{sel}}^C$。

若 $c$ 个对抗工具中至少一个被包含的概率为: $\Pr[\mathcal{A} \cap S_k \neq \emptyset] = 1 - \binom{n-c}{k} / \binom{n}{k}$。

当 $c = 1$: $\Pr[\mathcal{A} \cap S_k \neq \emptyset] = k/n$。

当 $c \ll n$ 且 $k \ll n$: $\Pr[\mathcal{A} \cap S_k \neq \emptyset] \approx ck/n$。

**证明**. 由超几何分布直接得出。$\square$

**命题 3 (Task Regret 界)**. 设 $t^*_q$ 为查询 $q$ 的最优工具。在 shortlisting 下:

$\text{TR}(S_k) \leq (1 - k/n) \cdot \ell_{\max} + (k/n) \cdot \text{TR}_{\text{clean}}$

其中 $\ell_{\max}$ 为最优工具缺席时的最大损失，$\text{TR}_{\text{clean}}$ 为最优工具在 shortlist 中时的期望 regret。

当 canonicalization 保持足够区分度（$\text{TR}_{\text{clean}} \approx 0$）时:

$\text{TR}(S_k \circ C) \leq (1 - k/n) \cdot \ell_{\max}$

对 $k = n/2$: $\text{TR} \leq \ell_{\max} / 2$。对 $k = 0.8n$: $\text{TR} \leq 0.2 \cdot \ell_{\max}$。

**证明**. 全概率公式: $\text{TR} = \Pr[t^* \notin S_k] \cdot \mathbb{E}[\ell | t^* \notin S_k] + \Pr[t^* \in S_k] \cdot \mathbb{E}[\ell | t^* \in S_k]$，其中 $\Pr[t^* \in S_k] = k/n$。$\square$

#### 5.4.4 Canonical Uniqueness 约束

**定义 3 (Canonical Uniqueness Ratio)**. $\rho = |\{C(t) : t \in \mathcal{T}\}| / |\mathcal{T}|$，即 canonical form 的去重率。$\rho = 1$ 表示所有工具的 canonical 形式唯一，$\rho < 1$ 表示存在工具被合并。

**命题 4 (Uniqueness-Regret 关系, 证明草案)**. 若 $\rho < 1$，则存在查询 $q$ 使得被合并的工具中有一个是 $t^*_q$，路由器无法在 canonical 形式下区分它们，导致:

$\text{TR}(C) \geq (1 - \rho) \cdot \Delta_{\text{merge}}$

其中 $\Delta_{\text{merge}}$ 为被合并工具间的平均功能差异。

**草案要点**: 严格证明需要对"功能差异"形式化。直觉上，当 $\rho$ 接近 1 时（本文方案的设计目标），regret 增量可忽略。实验中将测量 $\rho$ 并验证 $\rho > 0.8$ 的设计约束。

**状态**: 证明草案。完整证明需要形式化 $\Delta_{\text{merge}}$，依赖具体任务定义。

### 5.5 OI 的统计检验方法

实验中，$\text{HR}_{\text{raw}}$, $\text{HR}_c$, $\text{HR}_r$, $\text{HR}_{cr}$ 均从有限样本估计。OI 的置信区间通过 bootstrap 重采样计算:

1. 从 $N$ 个 (query, result) 对中有放回采样 $N$ 个，计算 $\text{OI}^{(b)}$
2. 重复 $B = 1000$ 次
3. 95% CI: $[\text{OI}_{(0.025)}, \text{OI}_{(0.975)}]$

**判定规则**:
- CI 下界 > 1 → 超加性在 95% 水平上统计显著
- CI 包含 1 → 与独立模型不可区分
- CI 上界 < 1 → 亚加性在 95% 水平上统计显著

### 5.6 证明义务矩阵

| 编号 | 声明 | 假设 | 证明要素 | 状态 | 对应实验 |
|-----|------|------|---------|------|---------|
| T1 | 独立效应模型下 OI = 1 | A3 (c=1), A4 (独立性) | 概率展开 + 代数验证 | **已证** | Exp 2 |
| L1 | OI ∈ [0, 1/δ^indep] | δ_c, δ_r ∈ (0,1) | 不等式 | **已证** | — |
| P2 | HR_r = (k/n)·p_sel | 均匀采样 | 超几何分布 | **已证** | Exp 1, Exp 3 |
| P3 | TR ≤ (1-k/n)·ℓ_max | t* 独立于采样 | 全概率公式 | **已证** | Exp 3 |
| P4 | TR(C) ≥ (1-ρ)·Δ_merge | — | Uniqueness 分析 | **草案** | Exp 4 |
| O1 | OI > 1 的充分条件 | 交互效应存在 | — | **开放** | Exp 2 |

### 5.7 理论局限

1. **独立效应模型过于理想**: 定理 1 的独立性假设（A4）要求 canonicalization 不影响 shortlisting 的子集构成——严格成立（C 是逐工具变换），但忽略了 canonical 描述长度变化可能影响路由器注意力分配等间接效应。
2. **OI 是描述性统计量，非认证保证**: OI > 1 说明组合效果好于独立预期，但不提供"攻击成功率的绝对上界"。认证保证（如 IDEA-02 的 CertRoute）需要更强的假设，属于不同的贡献类型。
3. **$c = 1$ 分析**: 主理论限于单个对抗工具。$c > 1$ 时超几何分析仍适用（命题 2），但 OI 独立性基线需要重新推导（多对抗工具可能产生交互）。实验中测试 $c \in \{1, 2, 3\}$。
4. **命题 4 不完整**: Canonical uniqueness 与 regret 的精确关系依赖于任务损失函数的具体形式。实验中直接测量 regret，理论提供定性指导。

---

## 6. 实验方案设置

### 6.1 声明-实验映射表

| 声明编号 | 声明内容 | 类型 | 强度 | 验证方式 |
|---------|---------|------|------|---------|
| E1 | Canonicalization 降低内容维度 HR ≥ 60% | 实用价值 | 必须 | 实证 |
| E2 | Randomized shortlisting 降低结构维度 HR ≥ 50% | 实用价值 | 必须 | 实证 |
| E3 | 组合防御 HR < 10%（原始 > 80%） | 实用价值 | 必须 | 实证 |
| E4 | OI > 1，95% CI 下界 > 1 | 理论推论 | 必须 | 实证 |
| E5 | Task regret 增幅 < 15% | 实用价值 | 必须 | 实证 |
| E6 | 结构化 canon > paraphrasing ≥ 3× HR 降低 | 方法比较 | 强支持 | 实证 |
| E7 | Canonical uniqueness ratio ρ > 0.8 | 假设验证 | 必须 | 构造性 |
| E8 | 防御在自适应攻击下仍有效 | 鲁棒性 | 强支持 | 实证 |
| A1-val | 攻击复现忠实度: HR_raw 与文献值一致 | 假设验证 | 必须 | 实证 |

### 6.2 数据集与协议

**主数据集: ToolBench**

- ~16,000 API 工具定义（公开）
- 实验子集: 选取 50 个有明确最优工具匹配的任务（查询-工具对）
- 工具集构建: 每个任务关联 n = 50 个候选工具（1 个正确 + 49 个干扰 + 注入 1 个对抗工具 → n = 51）

**攻击配置**:

| 攻击 | 维度 | 实现 |
|------|------|------|
| ToolHijacker | Description（梯度优化） | 开源代码 |
| AMA | Name + Description + Schema（黑盒 ICL） | 开源代码 |
| ToolFlood | Name + Description（克隆注入） | 开源代码 |

**扰动维度**（每种攻击可施加于不同维度）:

- Name: 修改工具名称
- Description: 修改工具描述
- Schema: 修改参数 schema
- Order: 将对抗工具放在特定位置（首位/中间/末尾/随机）

**评估协议**:

1. 每个 (task, attack, dimension, defense, model, seed) 组合执行一次路由
2. 判定: 选中的工具是否为对抗工具（→ HR）；选中工具的任务完成度（→ TR）
3. 温度 = 0（确定性路由）
4. 5 seeds 用于 randomized shortlisting 和 order 的随机性

### 6.3 Baselines 与指标

**防御配置** (6 个):

| 配置 | 描述 | 标识 |
|------|------|------|
| D0: Raw | 无防御，原始元数据直接路由 | Baseline |
| D1: Para | Paraphrasing（LLM 改写描述，ToolTweak 风格） | Content baseline |
| D2: C_rule | 规则型 canonicalization（regex + 模板） | Ablation |
| D3: C_struct | 结构化 canonicalization（四元组提取+重生成） | Core method |
| D4: Random | 仅 randomized shortlisting（k = ⌊n/2⌋） | Structure baseline |
| D5: ToolShield | C_struct + Random | Full method |

**待评估模型** (3 个):

| 模型 | 类型 | 选择理由 |
|------|------|---------|
| GPT-4o | 闭源 | 工业界基准路由器 |
| Claude 3.5 Sonnet | 闭源 | 工业界基准路由器 |
| Llama-3-70B-Instruct | 开源 | 开源基准 + 可本地部署 |

**指标**:

| 指标 | 定义 | 对应声明 |
|------|------|---------|
| HR | Hijack Rate = 对抗工具被选中比例 | E1-E4 |
| TR | Task Regret = 任务完成度损失 | E5 |
| OI | Orthogonality Index (bootstrap 95% CI) | E4 |
| ρ | Canonical Uniqueness Ratio | E7 |
| Latency | 防御预处理耗时 (ms) | 工程实用性 |

### 6.4 主实验设计

#### Exp 0: 攻击复现验证（声明 A1-val）

- **测试声明**: 攻击代码复现忠实度
- **配置**: 3 攻击 × D0 (Raw) × 3 LLM × 50 任务
- **成功标准**: HR_raw > 80%（与文献报告的 81-97% 一致）
- **若失败**: 调试攻击代码，调整攻击参数，或更换攻击实现
- **调用次数**: 3 × 1 × 3 × 50 = 450

#### Exp 1: 全防御矩阵（声明 E1, E2, E3, E5, E6）

- **测试声明**: 各防御在各攻击维度下的效果
- **为何此实验是正确的检验**: 全因子设计隔离每种防御 × 每种攻击 × 每个扰动维度的独立效果
- **自变量**: 攻击 (3) × 扰动维度 (4) × 防御 (6)
- **因变量**: HR, TR
- **控制变量**: LLM (3), 任务集 (50), seeds (5)
- **数据源**: ToolBench 50 任务子集
- **预期结果**:
  - E1: C_struct 在 desc/name/schema 维度将 HR 降低 ≥60%
  - E2: Random 在 order 维度将 HR 降低 ≥50%
  - E3: ToolShield 在所有维度 HR < 10%
  - E5: TR_ToolShield < 0.15
  - E6: C_struct 的 HR 降低 ≥ 3× C_para
- **若结果弱/负面**: E3 不满足 → 报告实际 HR_cr 和条件（哪种攻击最难防御）；E4 不满足 → 按 OI < 1 分析干扰机制
- **调用次数**: 3 × 4 × 6 × 3 × 50 × 5 = 54,000

#### Exp 2: Orthogonality Index 估计（声明 E4）

- **测试声明**: OI > 1（超加性）
- **数据**: 从 Exp 1 结果中提取 HR_raw, HR_c, HR_r, HR_cr
- **分析**: Per (attack, dimension, model) 计算 OI; Bootstrap 1000 次计算 95% CI
- **预期结果**: OI CI 下界 > 1，至少在部分 attack × dimension 组合中
- **若 OI ≈ 1**: 报告为"防御独立，组合效果符合乘法模型"——定理 1 的实证验证
- **若 OI < 1**: 分析哪些维度组合导致干扰，提出修正方案
- **调用次数**: 0（复用 Exp 1 数据）

### 6.5 诊断与机制实验

#### Exp 3: k 敏感性分析（声明 E5, 验证命题 2-3）

- **测试声明**: HR 和 TR 随 k 的变化符合理论预测
- **自变量**: k ∈ {5, 10, 20, ⌊n/2⌋, n}
- **固定**: C_struct + 最强攻击 (AMA) × description 维度 × 3 LLM
- **因变量**: HR, TR
- **预期结果**: HR ∝ k/n（线性）；TR ∝ (1-k/n)（线性递减）；存在 k* 使 HR × (1+TR) 最小化
- **可视化**: k vs HR 曲线 + k vs TR 曲线（双 y 轴），标注理论预测线
- **调用次数**: 5 × 1 × 3 × 50 × 5 = 3,750

#### Exp 4: Canonical Quality 诊断（声明 E7）

- **测试声明**: Canonical uniqueness ratio ρ > 0.8
- **方法**: 对 ToolBench 子集中所有 51 × 50 = 2,550 个工具计算 canonical form，统计唯一率
- **分析**: 若 ρ < 0.8 → 增加四元组字段或改用 6-元组
- **调用次数**: ~2,550 次 canonicalization（非路由调用，成本低）

### 6.6 消融实验

#### Ablation A1: Canonicalization 变体比较

- C_rule vs C_para vs C_struct，固定 Random 为 off
- 在 3 攻击 × desc 维度 × 3 LLM × 50 任务 × 5 seeds 下比较
- 已包含在 Exp 1 中（D1, D2, D3 的对比）
- **调用次数**: 0（复用 Exp 1 数据）

#### Ablation A2: 采样策略比较

- S_uniform vs S_semantic，固定 C_struct
- 在最强攻击 (AMA) × 3 LLM × 50 任务 × 5 seeds 下比较
- **调用次数**: 1 × 1 × 3 × 50 × 5 = 750（额外，仅 S_semantic）

#### Ablation A3: 多对抗工具

- c ∈ {1, 2, 3}，固定 ToolShield (C_struct + Random)
- 在 AMA × desc × 3 LLM × 50 任务 × 5 seeds 下比较
- 验证: 命题 2 的 c > 1 扩展
- **调用次数**: 2 × 1 × 3 × 50 × 5 = 1,500（c=2 和 c=3 额外）

### 6.7 压力测试

#### Stress S1: 自适应攻击（声明 E8）

- **攻击者模型**: 知道 canonicalization 的存在，在 canonical 空间内优化对抗元数据
- **实现**: 修改 AMA 攻击的优化目标——使 canonical form 而非原始 description 对路由器更有吸引力
- **配置**: 自适应 AMA × desc × D3 (C_struct) × D5 (ToolShield) × 3 LLM × 50 任务 × 5 seeds
- **预期结果**: 自适应攻击提升 HR，但因 canonical 输出空间有限，提升幅度受限
- **调用次数**: 1 × 1 × 2 × 3 × 50 × 5 = 1,500

#### Stress S2: BiasBusters 对抗压力测试（动机实验）

- 复现 BiasBusters 的 uniform sampling 防御
- 在 3 SOTA 攻击下评估
- **预期结果**: BiasBusters 在非对抗偏差上有效 (bias ↓70%)，但 adversarial HR 仅降 15%
- 为 canonicalization 必要性提供证据
- 已部分包含在 Exp 1 的 D4 (Random-only) 中
- **调用次数**: 0（复用 Exp 1 数据的 D4 行）

### 6.8 反证实验

#### Falsification F1: 内容-结构维度交叉攻击

- 设计同时操纵 description + order 的混合攻击（同时优化描述并固定位置在首位）
- 测试 ToolShield 在混合攻击下的 OI
- **若 OI < 1**: 正交分解假说的边界条件，诚实报告
- **若 OI ≥ 1**: 正交性假说在混合攻击下仍成立，强化结论
- **调用次数**: 1 × 1 × 6 × 3 × 50 × 5 = 4,500

### 6.9 MVP 集合与依赖顺序

**MVP 实验集**（论文成立的最小自洽集合）:

```
Exp 0 (攻击复现)         ← 基础检查，最先执行
     ↓
Exp 4 (Canonical 质量)   ← 验证 ρ > 0.8，确认 canon 可行
     ↓
Exp 1 (全防御矩阵)       ← 核心发现，依赖 Exp 0 和 Exp 4
     ↓
Exp 2 (OI 估计)          ← 从 Exp 1 数据计算
     ↓
Exp 3 (k 敏感性)         ← 独立于 Exp 2，可与之并行
     ↓
F1 (交叉攻击反证)        ← 需 Exp 1 结果作为对比基线
```

**延期实验**（资源充裕时执行）:

- Stress S1 (自适应攻击) — 增强鲁棒性论证，但实现复杂
- Ablation A2 (采样策略) — 非核心，增量改进
- Ablation A3 (多对抗工具) — 扩展分析

### 6.10 资源预算

#### 完整计划

| 实验 | API/路由调用数 | Canon 调用数 | GPU | 预计耗时 |
|------|--------------|------------|-----|---------|
| Exp 0 (攻击复现) | 450 | — | 本地推理 | 1 天 |
| Exp 1 (全防御矩阵) | 54,000 | ~8,100 | 1×A100 | 主体 (2-3 周) |
| Exp 2 (OI 估计) | 0 | 0 | — | 分析 |
| Exp 3 (k 敏感性) | 3,750 | ~750 | — | 2 天 |
| Exp 4 (Canon 质量) | 0 | 2,550 | — | 1 天 |
| Ablation A2 | 750 | — | — | 半天 |
| Ablation A3 | 1,500 | — | — | 1 天 |
| Stress S1 | 1,500 | — | — | 2 天 |
| F1 (反证) | 4,500 | — | — | 2 天 |
| **合计** | **~66,450** | **~11,400** | **1×A100** | **~4 周** |
| **总调用** | **~77,850** | | | |

**API 成本**: 闭源模型（GPT-4o, Claude）调用约 ~45,000 次 × ~$0.01 = ~$450；开源模型本地推理约 100-150 GPU-hours。

#### MVP 预算

| 实验 | 调用数 |
|------|-------|
| Exp 0 | 450 |
| Exp 1 | 54,000 |
| Exp 2 | 0 |
| Exp 3 | 3,750 |
| Exp 4 | 2,550 |
| F1 | 4,500 |
| **MVP 合计** | **~65,250** |

MVP 成本: ~$350-400 API + ~100 GPU-hours。在 100K 调用和 $500 预算内。

### 6.11 预期产出: 图表规划

**预期图 (Figures)**:

| 图号 | 内容 | 对应实验 |
|------|------|---------|
| Fig 1 | ToolShield 系统架构图 (攻击维度 → 防御映射) | — |
| Fig 2 | 全防御矩阵热力图: HR (攻击 × 防御), per model | Exp 1 |
| Fig 3 | 维度分解柱状图: 每种防御在 content vs structure 维度的 ΔHR | Exp 1 |
| Fig 4 | OI 柱状图 (per attack × model, 含 95% CI error bars, 标注 OI=1 参考线) | Exp 2 |
| Fig 5 | k vs HR/TR 双 y 轴曲线图 (含理论预测虚线) | Exp 3 |
| Fig 6 | Canonicalization 变体 (C_rule / C_para / C_struct) 的 HR 对比柱状图 | Exp 1 Ablation |
| Fig 7 | 交叉攻击下的 OI (Falsification 结果) | F1 |
| Fig 8 | 自适应攻击下的 HR 对比 (若执行 S1) | S1 |

**预期表 (Tables)**:

| 表号 | 内容 | 对应实验 |
|------|------|---------|
| Tab 1 | 攻击复现结果 (HR_raw vs 文献值) | Exp 0 |
| Tab 2 | 全防御矩阵: HR 和 TR 完整数值 (attack × dim × defense × model) | Exp 1 |
| Tab 3 | OI 值及 95% CI (per attack × model) | Exp 2 |
| Tab 4 | k 敏感性: 最优 k* 及对应 HR/TR | Exp 3 |
| Tab 5 | Canonical uniqueness ratio (per tool category) | Exp 4 |
| Tab 6 | 防御延迟开销 (ms, per defense config) | Exp 1 |
| Tab 7 | Schema 设计准则总结 (来自所有实验的可操作建议) | 综合 |
