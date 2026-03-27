# SchemaSpread: 语义等价 Schema 扰动对 LLM Tool Calling 准确率的受控因子诊断

---

## 1. 课题主题/方向

### 1.1 选定课题

**SchemaSpread**——一个受控因子实验框架，通过系统性的语义等价 tool schema 变体生成、三因子正交实验设计、Schema Invariance Score (SIS) 指标、剂量-响应曲线与位置偏差分析，首次隔离并量化参数名重命名、字段重排和描述改写三个维度对 LLM tool-calling 准确率的独立效应与交互效应。

### 1.2 一句话论文命题

本文证明 LLM tool-calling 准确率对三种语义等价 schema 表面形式变换（参数名重命名、字段重排、描述改写）具有差异化的非平凡敏感性，提出首个受控因子实验框架 SchemaSpread 和标准化鲁棒性指标 SIS，揭示了当前 tool-calling 评估中被忽视的关键自由度。

### 1.3 论文类型与投稿目标

- **论文类型**: 评估方法论 + 实证诊断（measurement/benchmark 论文，轻理论支撑）
- **目标会议**: ICML
- **适配分析**: ICML 重视新颖的实验方法论和严格的测量范式。本文引入因子实验设计 + 标准化指标 + 剂量-响应分析的组合，属于"为一个重要但未被测量的现象建立首个系统测量"这一论文范式。理论部分（SIS 性质、ANOVA 框架、相变检测）为实验设计提供统计基础，但深度不及纯理论论文。主要竞争力在于：(1) 填补 4 个 HIGH confidence 研究空白，(2) 正负结果均可发表，(3) 对 MCP/function-calling 生态有直接实用价值。

### 1.4 进行状态

**PROCEED** — 低风险，高信息价值，资源可控（纯推理评估，零 GPU，~$500–1000 API 成本）。

---

## 2. 课题背景和动机

### 2.1 问题的重要性

LLM tool calling（函数调用）已成为 AI agent 的核心能力。MCP 协议和 OpenAI function calling 的广泛采用意味着数万个 tool schema 由不同开发者以不同风格编写——参数名命名规范不统一（snake_case vs camelCase）、字段排列顺序随意、描述措辞风格各异。每一个 tool-calling 部署都隐含地假设了 schema 的表面形式不影响模型行为，但这一假设从未被系统验证。

### 2.2 三条证据线索指向同一空白

| 证据线索 | 代表工作 | 核心发现 | 与 tool schema 的关系 |
|---------|---------|---------|---------------------|
| Prompt 格式敏感性 | Sclar et al. (FormatSpread, ICLR 2024) | NL prompt 格式变化导致高达 76 个百分点的准确率波动 | Tool schema 是结构化 prompt 的一种，同样以 token 序列被模型处理 |
| Tool description 操纵 | Faghih et al. (EMNLP 2025) | 描述文本编辑可使工具使用率变化 10 倍 | 证明了 description 字段的巨大影响，但未隔离其他维度 |
| Schema robustness（他域） | SGD-X (Lee et al., AAAI 2022); Dr.Spider (NeurIPS 2023) | 语义等价 schema 变体导致模型泛化失败 | 方法论可迁移到 tool calling，但从未被迁移 |

三条线索均指向同一结论：LLM 对表面形式高度敏感。但在 tool-calling schema 这一具体领域，从未有人进行过受控的因子实验来系统测量这种敏感性。

### 2.3 现有研究的不足

1. **维度混淆**: SGD-X 将多种 schema 变体混合在一起，无法区分哪种变换造成了何种影响
2. **领域未覆盖**: Sclar et al. 的 FormatSpread 局限于 NL prompt，未扩展到结构化的 tool schema
3. **单一维度**: Faghih et al. 仅操纵了 description 文本，未触及参数名和字段顺序
4. **缺少标准指标**: 现有 benchmark（如 BFCL）在固定 schema 上评估，只反映了格式空间中的单一样本点
5. **缺少连续测量**: 无工作建立扰动强度与误差之间的函数关系

### 2.4 为什么 Naive Fix 不够

简单扩大 SFT 中 schema 变体的覆盖面临组合爆炸：N 个参数 × 4+ 命名风格 × N! 排列 × 无穷描述改写。必须首先理解哪些维度影响最大、影响的函数形式如何，才能有针对性地改进训练策略。这正是 SchemaSpread 要回答的问题。

### 2.5 时效性

2025–2026 年是 tool-calling 生态的关键增长期：MCP 协议标准化、OpenAI/Anthropic/Google 均将 function calling 作为核心能力推广、数千个第三方工具上线。如果 schema 表面形式是一个被忽视的脆弱点，越早系统测量，对生态的实际影响越大。

---

## 3. 方法实现（工作原理和过程）

### 3.1 方法概览

SchemaSpread 是一个四阶段流水线：

```
Schema Variant Generator → Factorial Experiment Engine → Statistical Analysis → SIS Scoring & Reporting
```

输入：一组工具定义（来自现有 benchmark 如 BFCL）+ 一组待评估的 LLM。

输出：(1) 每个模型在三个扰动维度上的敏感性画像，(2) SIS 分数，(3) 剂量-响应曲线，(4) 位置偏差分析，(5) 可操作的 schema 设计准则。

### 3.2 Schema Variant Generator

定义三种正交的语义等价变换操作：

**A. 参数名重命名变换 (Naming Transform, N)**

| 级别 | 操作 | 示例 (原始: `user_name`) |
|------|------|--------------------------|
| N₀ | 原始 (baseline) | `user_name` |
| N₁ | 大小写转换 | `userName` / `UserName` |
| N₂ | 同义词替换 | `account_id` / `person_name` |
| N₃ | 缩写/展开 | `usr_nm` / `user_full_name` |

剂量控制：重命名比例 r = 被重命名参数数 / 总参数数，r ∈ {0, 0.2, 0.4, 0.6, 0.8, 1.0}。

**B. 字段重排变换 (Ordering Transform, O)**

| 级别 | 操作 | Kendall τ 距离 |
|------|------|---------------|
| O₀ | 原始顺序 | τ = 0 |
| O₁ | 字母序 | τ = τ(original, alphabetical) |
| O₂ | 逆序 | τ ≈ 1.0 |
| O₃ | 随机排列 (seed=42) | τ ∈ (0, 1) |

剂量控制：Kendall tau 距离 τ ∈ {0, 0.2, 0.4, 0.6, 0.8, 1.0}。

**C. 描述改写变换 (Description Transform, D)**

| 级别 | 操作 | 语义保持度 |
|------|------|-----------|
| D₀ | 原始描述 | BERTScore = 1.0 |
| D₁ | 轻度改写（关键词保留） | BERTScore ≥ 0.90 |
| D₂ | 中度改写（句式重构） | BERTScore ∈ [0.80, 0.90) |

剂量控制：δ = 1 − BERTScore(original, rewritten)，δ ∈ {0, 0.05, 0.10, 0.15, 0.20, 0.25}。

**语义等价验证协议**:

1. 使用 GPT-4o 生成改写候选
2. BERTScore 自动过滤（阈值 0.80）
3. 50 条随机抽样进行人工验证（3 名标注者，≥ 2/3 一致判定为语义等价）
4. 报告人工验证一致率（预期 ≥ 95%）

### 3.3 因子实验引擎

**全因子设计**: 4(N) × 4(O) × 3(D) = 48 条件/工具/模型。

在 BFCL 的 200+ 工具定义上，对 6+ 模型执行全因子实验。总计约 57,600 次推理调用（仅计全因子主实验）。

每次调用记录：模型 ID、工具 ID、schema 变体 ID、扰动级别三元组 (n, o, d)、模型输出、AST 匹配结果、执行验证结果。

### 3.4 统计分析管线

**三因子 ANOVA**: 以 Acc 为因变量，N、O、D 为三个因子。报告：

- 各维度主效应的 F 值、p 值、效应量 η²
- 两两交互效应 (N×O, N×D, O×D)
- 三因子交互效应 (N×O×D)

**剂量-响应分析**: 对每个维度，在 6 个强度级别上拟合三种模型（线性、sigmoid、分段回归），用 AIC/BIC 选择最佳拟合，检测是否存在相变点。

**位置偏差分析**: 对参数数 ≥ 5 的工具（约 80+），将目标参数放在不同位置，拟合二次模型检验 U 型偏差。

### 3.5 SIS 评分与报告

计算多层级 SIS：

- Per-tool: SIS(M, t) — 单个工具的鲁棒性
- Per-dimension: SIS_N(M), SIS_O(M), SIS_D(M) — 分维度鲁棒性
- Per-model: SIS(M) = 𝔼_t[SIS(M, t)] — 模型整体鲁棒性

生成雷达图（模型间分维度 SIS 对比）、热力图（工具 × 条件的准确率矩阵）、剂量-响应曲线图。

### 3.6 与 Baseline 的区别

| 方面 | 现有 Benchmark (BFCL 等) | SchemaSpread |
|------|------------------------|--------------|
| Schema 表面形式 | 固定（单一样本点） | 系统变化（48 条件） |
| 敏感性测量 | 无 | SIS 指标 |
| 扰动维度隔离 | 无 | 三因子正交设计 |
| 扰动强度 | 二值（有/无） | 连续剂量控制 |
| 位置效应 | 未考虑 | 显式建模 |

---

## 4. 核心创新和解决的难题

### 4.1 创新分解

| 创新点 | 类型 | 具体内容 |
|-------|------|---------|
| 因子实验框架 | 评估方法论 | 首次在 tool-calling 领域引入三因子正交实验设计，隔离参数名、字段顺序、描述三个扰动维度的独立效应和交互效应 |
| SIS 指标 | 新指标 | 提出标准化的 Schema Invariance Score，将 schema 鲁棒性从隐含假设变为可量化、可比较的评估维度 |
| 剂量-响应曲线 | 新测量范式 | 将扰动强度建模为连续变量，建立强度-误差函数关系，检测潜在的相变点 |
| 位置偏差发现 | 新实证发现 | 首次检验 "Lost in the Middle" 效应是否延伸到 JSON schema 字段层面 |
| SchemaSpread-Bench | 新 Benchmark | 发布可复用的 schema 变体 benchmark，使未来的 tool-calling 评估能够包含 schema 鲁棒性维度 |

### 4.2 解决的瓶颈

1. **维度混淆瓶颈**: 此前的 schema 变体研究将多种变换混合施加，无法归因。SchemaSpread 的正交设计解决了因果识别问题。
2. **测量缺失瓶颈**: 现有 benchmark 在固定 schema 上评估，无法判断性能是否因 schema 格式而虚高或虚低。SIS 填补了这一评估盲点。
3. **定性→定量瓶颈**: 已有证据提示 schema 表面形式有影响，但缺少量化。剂量-响应曲线提供了精确的函数关系。

### 4.3 审稿人可能的攻击点及其严重程度

| 攻击方向 | 具体攻击 | 严重程度 | 预备防御 |
|---------|---------|---------|---------|
| 新颖性 | "这只是 FormatSpread 搬到 tool schema" | 中 | 因子隔离 + SIS 指标 + 剂量-响应 + 位置偏差均为 FormatSpread 未涉及的贡献；SGD-X 不区分维度 |
| 假设 | "BERTScore ≥ 0.8 不保证语义等价" | 中 | 人工验证协议（50 样本, 3 标注者, ≥95% 一致率）+ BERTScore 阈值敏感性分析 |
| 理论深度 | "SIS 只是变异系数，过于简单" | 低-中 | 价值在于测量框架和 benchmark，非指标公式本身；证明 SIS 的分析性质以示严谨 |
| 评估 | "BFCL 工具不代表生产环境" | 中 | 在 FuncBenchGen 上交叉验证；讨论代表性局限 |
| 效应量 | "如果所有效应 < 3pp 怎么办" | 低 | 预注册解读框架：< 3pp = "SFT 泛化成功"的正面发现，同样是首次受控证据 |

### 4.4 未解决的风险

- **结果 dramatic 程度不确定**: 如果现代 LLM 经过充分的 tool-use SFT 后已对 schema 格式高度鲁棒，效应量可能不够大。缓解：负面结果同样有价值，可重新框架为"schema 表面形式鲁棒性的首个定量证据"。
- **Attention 归因的因果性**: Attention weight 分布与敏感性的相关性不等于因果关系。缓解：诚实报告为"相关性观察"，不声称因果。

---

## 5. 理论公式支撑

### 5.1 形式化问题设置

设 $\mathcal{M}$ 为待评估的 LLM 集合，$\mathcal{T} = \{t_1, \dots, t_N\}$ 为 tool 定义集合。对每个 tool $t$，其 schema 可在语义等价变换下生成变体集 $\mathcal{S}(t) = \{s_1, \dots, s_K\}$。

每个 schema 变体 $s$ 由扰动三元组 $(n, o, d) \in \mathcal{N} \times \mathcal{O} \times \mathcal{D}$ 唯一确定，其中：

- $\mathcal{N} = \{N_0, N_1, N_2, N_3\}$：参数名变换级别
- $\mathcal{O} = \{O_0, O_1, O_2, O_3\}$：字段重排级别
- $\mathcal{D} = \{D_0, D_1, D_2\}$：描述改写级别

设 $\text{Acc}(M, t, s) \in [0, 1]$ 为模型 $M$ 在工具 $t$、schema 变体 $s$ 下的 tool-calling 准确率（由 AST 匹配或执行验证判定）。

**核心科学问题**: 固定 $M$ 和 $t$，$\text{Acc}(M, t, \cdot)$ 关于 $s$ 的变异结构是什么？各维度的独立贡献和交互如何？

### 5.2 符号约定与假设体系

**符号约定**:

| 符号 | 含义 |
|-----|------|
| $\text{Acc}_{ijkl}$ | 模型在第 $i$ 个命名级别、第 $j$ 个排序级别、第 $k$ 个描述级别、第 $l$ 个工具上的准确率 |
| $\mu$ | 总体均值 $\mathbb{E}[\text{Acc}]$ |
| $\alpha_i$ | 命名因子第 $i$ 水平的主效应 |
| $\beta_j$ | 排序因子第 $j$ 水平的主效应 |
| $\gamma_k$ | 描述因子第 $k$ 水平的主效应 |
| $(\alpha\beta)_{ij}$, $(\alpha\gamma)_{ik}$, $(\beta\gamma)_{jk}$ | 两因子交互效应 |
| $(\alpha\beta\gamma)_{ijk}$ | 三因子交互效应 |
| $\varepsilon_{ijkl}$ | 随机误差 |
| $r$ | 重命名比例 ∈ [0, 1] |
| $\tau$ | Kendall tau 重排距离 ∈ [0, 1] |
| $\delta$ | 描述偏离度 = 1 − BERTScore ∈ [0, ~0.5] |
| $K$ | 每个工具的 schema 变体数 |
| $\text{CV}$ | 变异系数 = $\sigma / \mu$ |
| $\text{SIS}$ | Schema Invariance Score |

**结构性假设**:

- **A1 (语义等价)**: 所有生成的 schema 变体 $\{s_1, \dots, s_K\}$ 在语义上等价，即一个理想解析器在所有变体上产生相同的函数调用。验证手段：BERTScore ≥ 0.8 自动过滤 + 人工抽样验证。
- **A2 (独立性)**: 不同工具定义之间的评估结果条件独立（给定模型和扰动级别）。基础：BFCL 中工具定义相互独立。
- **A3 (正交性)**: 三种变换操作在设计层面正交，即任意两种变换不产生系统性的共变。基础：由实验设计（全因子）保证。

**技术性假设**:

- **A4 (BERTScore 有效性)**: BERTScore 足以近似人类对语义等价性的判断。状态：已有文献部分支持，本文通过人工验证补充。注意此假设有脆弱性——BERTScore 可能对某些改写类型不敏感。
- **A5 (BFCL 代表性)**: BFCL 中 200+ 工具定义在参数数量、类型分布、描述长度等方面足以代表生产环境。状态：部分支持（BFCL 是当前最大的 tool-calling benchmark），但生产环境 schema 更多样。

### 5.3 定理清单

| 编号 | 结果 | 类型 | 对应声明 | 状态 |
|-----|------|------|---------|------|
| T1 | SIS 基本性质 | 命题 | 方法声明 (SIS 的分析特性) | 已证 |
| T2 | SIS 尺度不变性 | 命题 | 方法声明 (SIS 与任务难度正交) | 已证 |
| T3 | ANOVA 方差分解 | 应用定理 | 实证声明 (维度独立效应可识别) | 已证（经典结果） |
| T4 | 相变检测的统计功效 | 命题 | 实证声明 E4 (非线性曲线) | 证明草案 |
| T5 | SIS 区分度的检验功效 | 引理 | 实证声明 E3 (SIS 跨模型差异) | 证明草案 |
| O1 | Attention-sensitivity 因果关系 | 开放问题 | 理论声明 (机制解释) | 开放 |

### 5.4 核心推导

#### 5.4.1 Schema Invariance Score (SIS)

**定义 1 (SIS)**. 对模型 $M$、工具 $t$ 及其 $K$ 个语义等价变体 $\{s_1, \dots, s_K\}$:

$$\text{SIS}(M, t) = 1 - \text{CV}(M, t) = 1 - \frac{\sigma(\text{Acc}(M, t, s_i))}{\mu(\text{Acc}(M, t, s_i))}$$

其中 $\sigma$ 为标准差，$\mu$ 为均值，均对 $i = 1, \dots, K$ 计算。

**命题 1 (SIS 基本性质)**.

(a) 若 $\mu > 0$，则 $\text{SIS}(M, t) = 1$ 当且仅当 $\text{Acc}(M, t, s_i)$ 对所有 $i$ 相同（完美不变性）。

(b) 若所有 $\text{Acc}(M, t, s_i) \in [0, 1]$ 且 $\mu > 0$，则 $\text{SIS}(M, t) \geq 1 - \sqrt{K-1}$（下界），取等条件为仅一个变体准确率为 1、其余为 0。

(c) 实际场景中（$\mu \geq 0.3$，即工具非极难），$\text{SIS} \in [0, 1]$。

**证明**. (a) 由 $\sigma = 0 \Leftrightarrow$ 所有值相等直接得出。(b) 考虑使 $\text{CV}$ 最大化的极端情况：设 $K-1$ 个变体准确率为 0，1 个为 $a$。则 $\mu = a/K$，$\sigma = a\sqrt{(K-1)/K^2} = a\sqrt{K-1}/K$，故 $\text{CV} = \sqrt{K-1}$。(c) 当 $\mu \geq 0.3$ 时，由 $\text{Acc} \in [0,1]$ 知 $\sigma \leq 0.5$，故 $\text{CV} \leq 0.5/0.3 \approx 1.67$。实际中 $K = 48$ 变体的方差远小于此极端情况，$\text{CV} < 1$ 几乎总是成立。$\square$

**命题 2 (SIS 尺度不变性)**. 若对所有变体施加同一线性变换 $\text{Acc}' = c \cdot \text{Acc}$（$c > 0$），则 $\text{SIS}$ 不变。

**证明**. $\text{CV}' = (c \cdot \sigma) / (c \cdot \mu) = \sigma / \mu = \text{CV}$。$\square$

**解释**: SIS 的尺度不变性意味着它测量的是"不同 schema 变体之间的相对波动"，与任务本身的绝对难度无关。一个难任务（$\mu = 0.4$）和一个简单任务（$\mu = 0.9$）可以有相同的 SIS——前者鲁棒，后者也鲁棒——这正是我们需要的性质。

**局限**: 当 $\mu$ 接近 0 时（极难任务），SIS 可能变为负数或剧烈波动。实践中建议对 $\mu < 0.1$ 的工具不报告 SIS，或报告时标注"低基线警告"。

**聚合定义**:

Per-dimension SIS（仅沿某一维度变化，其他维度固定于 baseline）：$\text{SIS}_N(M) = \mathbb{E}_t[\text{SIS}_N(M, t)]$，$\text{SIS}_O(M)$ 和 $\text{SIS}_D(M)$ 类似定义。

Per-model SIS：$\text{SIS}(M) = \mathbb{E}_t[\text{SIS}(M, t)]$，在全部变体上计算。

#### 5.4.2 三因子 ANOVA 模型

**模型设定**. 对固定模型 $M$:

$$\text{Acc}_{ijkl} = \mu + \alpha_i + \beta_j + \gamma_k + (\alpha\beta)_{ij} + (\alpha\gamma)_{ik} + (\beta\gamma)_{jk} + (\alpha\beta\gamma)_{ijk} + \varepsilon_{ijkl}$$

其中 $i \in \{0,1,2,3\}$ 为命名级别，$j \in \{0,1,2,3\}$ 为排序级别，$k \in \{0,1,2\}$ 为描述级别，$l \in \{1,\dots,N_t\}$ 为工具索引（作为重复），$\varepsilon_{ijkl} \sim \mathcal{N}(0, \sigma_\varepsilon^2)$。

**效应量指标**: 偏 $\eta^2$（partial eta-squared）:

$$\eta^2_{\text{factor}} = \frac{SS_{\text{factor}}}{SS_{\text{factor}} + SS_{\text{error}}}$$

**命题 3 (方差分解的完备性, 经典结果)**. 在全因子平衡设计下:

$$SS_{\text{total}} = SS_N + SS_O + SS_D + SS_{N \times O} + SS_{N \times D} + SS_{O \times D} + SS_{N \times O \times D} + SS_{\text{error}}$$

该分解是完备且唯一的。各项 $\eta^2$ 之和（不考虑交叉项）可能超过 1（偏 $\eta^2$），但 $SS$ 之和严格等于 $SS_{\text{total}}$。

**与研究问题的对应**: $\eta^2_N$、$\eta^2_O$、$\eta^2_D$ 分别回答"参数名/排序/描述各解释了多少 schema 敏感性方差"。交互项回答"这些维度是否存在协同或抵消效应"。

**多模型扩展**: 对 $|\mathcal{M}|$ 个模型分别执行 ANOVA，得到模型-维度的 $\eta^2$ 矩阵 $[\eta^2_{M,\text{factor}}]$，构成"敏感性画像"。

#### 5.4.3 剂量-响应模型与相变检测

设 $x$ 为某维度的扰动强度（$r$、$\tau$ 或 $\delta$），$y(x)$ 为对应的平均准确率。拟合三种候选模型：

**模型 L (线性退化)**:

$$y(x) = a_0 - b \cdot x, \quad b \geq 0$$

**模型 S (Sigmoid / logistic 衰减)**:

$$y(x) = \frac{L}{1 + e^{k(x - x_0)}} + c$$

其中 $x_0$ 为拐点位置，$k$ 控制衰减速率，$L$ 和 $c$ 为缩放和平移参数。

**模型 B (分段线性 / Breakpoint Regression)**:

$$y(x) = \begin{cases} a_0 - b_1 x & x < x^* \\ a_0 - b_1 x^* - b_2(x - x^*) & x \geq x^* \end{cases}$$

其中 $x^*$ 为断点（相变点），$b_1$ 为相变前斜率，$b_2$ 为相变后斜率。

**模型选择**: 使用 AIC 和 BIC 在三种模型间选择：

$$\text{AIC} = 2p - 2\ln(\hat{L}), \quad \text{BIC} = p\ln(n) - 2\ln(\hat{L})$$

其中 $p$ 为参数数（L: 2, S: 4, B: 4），$n$ 为数据点数，$\hat{L}$ 为最大似然。

**命题 4 (相变检测的统计功效, 证明草案)**. 假设真实模型为模型 B，断点处的斜率突变量为 $\Delta b = b_2 - b_1$，每个强度级别有 $n_{\text{level}}$ 个独立工具测量。则 F 检验检测 $H_0: b_1 = b_2$ vs $H_1: b_1 \neq b_2$ 的功效为:

$$\text{Power} = 1 - \Phi\left(z_{1-\alpha/2} - \frac{\Delta b \cdot \sqrt{n_{\text{level}} \cdot \sum_j (x_j - x^*)^2_+}}{\sigma_\varepsilon}\right)$$

其中 $(x_j - x^*)_+ = \max(0, x_j - x^*)$，$\sigma_\varepsilon$ 为残差标准差。

**草案要点**: 此式来自分段回归的标准 F 检验功效计算。当 $n_{\text{level}} = 200$（工具数）、$\Delta b \geq 0.1$（斜率突变 10pp 每单位强度）、$\sigma_\varepsilon \leq 0.2$ 时，功效 > 0.90。具体数值需根据先导实验的 $\sigma_\varepsilon$ 估计值确认。

**状态**: 证明草案。完整证明依赖于先导实验对 $\sigma_\varepsilon$ 的估计。

**解释**: 如果存在相变，其含义是"模型的 schema 理解存在容量上限——当扰动跨过临界点后，模型从'识别原始 schema'模式切换到'猜测'模式"，类似于 percolation transition。如果不存在相变（线性模型最优），则说明 schema 敏感性是渐进退化的，没有突然崩溃——这同样是有价值的实证发现。

#### 5.4.4 位置偏差模型

对参数数 $n \geq 5$ 的工具，设目标参数在 schema 中的位置为 $\text{pos} \in \{1, 2, \dots, n\}$。拟合二次模型：

$$\text{Acc}(\text{pos}) = a \cdot \text{pos}^2 + b \cdot \text{pos} + c + \varepsilon$$

**检验**: $H_0: a = 0$（无 U 型偏差） vs $H_1: a > 0$（U 型偏差，中间位置准确率低）。

**理论联系**: 若 U 型偏差显著，其形态可与 Liu et al. (2024) 在检索任务中发现的 "Lost in the Middle" 效应对比。这将证明 JSON schema 字段在 LLM 处理中并非结构化数据，而是受序列注意力偏差 (sequential attention bias) 影响的 token 序列。

**规范化**: 为使不同参数数量的工具可比较，对位置做规范化：$\text{pos}_{\text{norm}} = (\text{pos} - 1) / (n - 1) \in [0, 1]$。

### 5.5 Attention 归因框架（探索性）

对开源模型（Llama-3、Qwen2.5），提取 schema token 的注意力权重，将 schema 分区为四个区域：参数名 tokens ($R_N$)、类型标注 tokens ($R_T$)、描述 tokens ($R_D$)、结构 tokens ($R_S$, 如括号、逗号)。

**归因量**: $W_{R}(M, t, s) = \sum_{i \in R} \text{attn}(i) / \sum_{j} \text{attn}(j)$，在最后一层所有注意力头上平均。

**假说**: 注意力占比最高的区域对应敏感性最高的扰动维度，即 $\text{corr}(W_{R_N}, \eta^2_N) > 0$。

**状态**: 开放问题 (O1)。注意力权重与功能敏感性之间是否存在因果关系，本文仅报告相关性，不声称因果。

### 5.6 证明义务矩阵

| 编号 | 声明 | 假设 | 证明要素 | 状态 | 对应实验验证 |
|-----|------|------|---------|------|------------|
| T1 | SIS ∈ [1-√(K-1), 1]，SIS=1 ↔ 完美不变 | μ > 0 | CV 的极值分析 | **已证** | Exp 2 |
| T2 | SIS 尺度不变 | 线性缩放 | 代数消去 | **已证** | — |
| T3 | ANOVA 方差分解完备 | 全因子平衡设计 + 正态性 | 经典结果 | **已证** | Exp 1 |
| T4 | 断点回归功效 ≥ 0.90 | Δb ≥ 0.1, σ_ε ≤ 0.2, n=200 | F 检验功效公式 | **草案** | Exp 3 |
| T5 | Kruskal-Wallis 可区分 SIS | 模型间 SIS 分布不同 | 非参数检验功效 | **草案** | Exp 2 |
| O1 | Attention 权重因果解释敏感性 | Attention = 信息流 | 因果推断 | **开放** | Exp 5 |

### 5.7 理论局限

1. **SIS 非万能指标**: SIS 基于变异系数，对准确率分布的高阶矩不敏感。如果分布是双峰的（部分变体 100%、部分 0%），SIS 可能不如直接报告 max-min gap 信息丰富。建议同时报告 SIS 和 max-min gap。
2. **ANOVA 正态性假设**: FC 准确率是 [0, 1] 有界变量，严格来说不满足正态假设。缓解：(a) 对 200+ 工具的平均可由中心极限定理近似正态，(b) 补充非参数检验（Kruskal-Wallis）作为稳健性检查。
3. **相变模型的过拟合风险**: Sigmoid 和分段回归模型有 4 个参数，线性仅 2 个。当数据点少时可能过拟合。缓解：AIC/BIC 惩罚参数数量；要求 Δ(AIC) > 10 才宣称非线性显著优于线性。
4. **Attention 归因的解释性瓶颈**: 注意力权重是否反映信息流是 NLP 领域的持续争论。本文将 attention 分析定位为"探索性分析"，不作为核心贡献。

---

## 6. 实验方案设置

### 6.1 声明-实验映射表

| 声明编号 | 声明内容 | 类型 | 强度 | 验证方式 |
|---------|---------|------|------|---------|
| E1 | 至少一个扰动维度导致 ≥ 10pp 的准确率下降 | 实用价值 | 必须 | 实证 |
| E2 | 三个维度的效应量（η²）存在显著差异 | 机制 | 必须 | 实证 |
| E3 | SIS 在模型间存在统计显著差异 | 方法有效性 | 必须 | 实证 |
| E4 | 剂量-响应曲线至少在一个维度上呈非线性 | 理论推论 | 强支持 | 实证 |
| E5 | 参数位置存在 U 型准确率偏差 | 实证发现 | 强支持 | 实证 |
| E6 | Attention 权重分布与敏感性维度相关 | 机制 | 可选 | 实证 |
| E7 | 在 FuncBenchGen 上交叉验证核心发现 | 泛化性 | 强支持 | 实证 |
| A1-val | 语义等价假设的人工验证一致率 ≥ 95% | 假设验证 | 必须 | 构造性 |

### 6.2 数据集与协议

**主数据集: BFCL (Berkeley Function Calling Leaderboard)**

- 200+ 工具定义，覆盖多种 API 领域
- 自带 AST 匹配 + 执行验证评估框架
- 开源，可复现

**验证数据集: FuncBenchGen (Maekawa et al., ICLR 2026)**

- 自动生成的 tool-calling 测试用例，含 DAG 结构
- 与 BFCL 互补（生成式 vs 手写）
- 用于交叉验证核心发现

**评估协议**:

1. 对每个工具定义，使用 Schema Variant Generator 生成 48 个等价变体（全因子）
2. 额外生成 6 个剂量级别的变体（per dimension），用于剂量-响应分析
3. 对每个 (模型, 工具, 变体) 三元组执行 tool-calling 推理
4. 使用 BFCL 的 AST 匹配 + 执行验证判定准确率
5. 温度设为 0（确定性输出）或报告多次采样的均值

### 6.3 Baselines 与指标

**Baselines**:

- **B0 (Original)**: BFCL 原始 schema（现有 benchmark 评估结果）
- **B1 (Random perturbation)**: 在等价空间中随机采样 K 个变体的平均准确率
- **B2 (Canonical form)**: 全部标准化（snake_case + 字母序 + 标准模板描述）后的准确率

**指标**:

| 指标 | 含义 | 对应声明 |
|-----|------|---------|
| $\text{Acc}(M, t, s)$ | 单条件准确率 | 所有 |
| $\Delta\text{Acc}_{\text{dim}}$ | 各维度最优与最差级别的准确率差 | E1 |
| $\eta^2_{\text{dim}}$ | 各维度的 ANOVA 效应量 | E2 |
| $\text{SIS}(M)$ | 模型整体 Schema 不变性得分 | E3 |
| $\text{SIS}_{\text{dim}}(M)$ | 分维度 SIS | E3 |
| AIC/BIC | 剂量-响应模型选择 | E4 |
| $x^*$ | 相变点位置（如存在） | E4 |
| $a$ (二次系数) | 位置偏差 U 型系数 | E5 |
| max-min gap | 最优与最差变体的准确率差 | 补充 |

**待评估模型** (6+):

| 模型 | 类型 | 选择理由 |
|-----|------|---------|
| GPT-4o | 闭源 | 工业界基准 |
| Claude 3.5 Sonnet | 闭源 | 工业界基准 |
| Gemini 1.5 Pro | 闭源 | 工业界基准 |
| Llama-3-70B-Instruct | 开源 | Attention 分析 + 开源基准 |
| Qwen2.5-72B-Instruct | 开源 | Attention 分析 + 开源基准 |
| GPT-4o-mini | 闭源 | 小模型对比 |

### 6.4 主实验设计

#### Exp 1: 全因子实验（声明 E1, E2）

- **测试声明**: E1 (扰动导致准确率下降) + E2 (维度效应量不同)
- **为何此实验是正确的检验**: 全因子设计是隔离多维度独立效应和交互效应的标准方法
- **自变量**: N (4 levels) × O (4 levels) × D (3 levels) = 48 条件
- **因变量**: FC 准确率 (AST 匹配 + 执行验证)
- **控制变量**: 模型、温度 (=0)、prompt 格式 (固定)、工具集 (BFCL)
- **数据源**: BFCL 200+ 工具
- **模型**: 6 个
- **Baseline**: B0 (Original = N₀O₀D₀)
- **指标**: Acc, ΔAcc, η², F 值, p 值
- **预期结果（若声明成立）**: 至少一个维度的 ΔAcc ≥ 10pp; η² 在维度间有显著差异（如 η²_D > η²_O > η²_N 或其他排序）
- **若结果弱/负面的解读**: 所有 ΔAcc < 3pp → 重新框架为"SFT 泛化成功的首个定量证据"
- **调用次数**: 200 × 48 × 6 = 57,600

#### Exp 2: SIS 跨模型比较（声明 E3）

- **测试声明**: E3 (SIS 区分模型)
- **自变量**: 模型 (6 个)
- **因变量**: SIS(M), SIS_N(M), SIS_O(M), SIS_D(M)
- **数据**: 直接从 Exp 1 数据计算，无额外调用
- **分析**: Kruskal-Wallis 检验 SIS 跨模型差异; 事后检验 (Dunn's test)
- **预期结果**: 模型间 SIS 分布显著不同 (p < 0.01); 开源 vs 闭源可能存在系统差异
- **可视化**: 雷达图 (模型 × 维度 SIS)，箱线图 (模型间 SIS 分布)
- **调用次数**: 0 (复用 Exp 1 数据)

#### Exp 3: 剂量-响应曲线（声明 E4）

- **测试声明**: E4 (非线性响应 / 相变)
- **自变量**: 扰动强度 x ∈ {0, 0.2, 0.4, 0.6, 0.8, 1.0} per dimension
- **因变量**: 平均 FC 准确率
- **控制变量**: 其他两个维度固定于 baseline (N₀, O₀, D₀)
- **数据源**: BFCL 200 工具
- **模型**: 6 个
- **分析**: 拟合线性/sigmoid/分段回归; AIC/BIC 模型选择; 报告 x*
- **预期结果**: 至少一个维度呈非线性（sigmoid 或分段模型 ΔAIC > 10）
- **若结果弱**: 所有维度线性最优 → 报告为"渐进退化，无相变"
- **调用次数**: 部分与 Exp 1 重叠。额外调用: 对 Naming 和 Ordering 维度的中间强度级别需新的变体。估计额外 200 × 8 条件 × 6 模型 = 9,600（去除与 Exp 1 重叠后）

#### Exp 4: 位置偏差（声明 E5）

- **测试声明**: E5 (U 型位置偏差)
- **自变量**: 目标参数位置 pos ∈ {1, ..., n}
- **因变量**: 目标参数的填充准确率
- **控制变量**: Schema 其他部分不变 (baseline N₀D₀)
- **数据源**: BFCL 中参数数 ≥ 5 的工具（约 80 个）
- **模型**: 6 个
- **分析**: 二次回归; 检验 a > 0; 与 Lost-in-the-Middle U 型曲线形态对比
- **预期结果**: a > 0 显著 (p < 0.05)，中间位置参数准确率低于首尾
- **若结果弱**: a 不显著 → 报告为"JSON schema 字段位置不影响处理——LLM 在此场景中展现了结构化理解"
- **调用次数**: 80 × 7 (avg positions) × 6 = 3,360

### 6.5 诊断与机制实验

#### Exp 5: Attention 归因（声明 E6, 可选）

- **测试声明**: E6 (Attention 与敏感性相关)
- **模型**: Llama-3-70B, Qwen2.5-72B（仅开源模型）
- **数据**: 50 工具 × 10 变体 = 500 前向传播 per model
- **分析**: 提取最后层 attention weights; 计算区域占比 W_R; Spearman 相关 (W_R, η²_dim)
- **预期结果**: 正相关 (ρ > 0.3, p < 0.05)
- **资源**: 本地 GPU 推理，1×A100 约 2-3 小时
- **调用次数**: 0 API 调用（本地推理）

#### Exp 6: 语义等价验证（声明 A1-val）

- **测试声明**: A1 (BERTScore ≥ 0.8 保证语义等价)
- **协议**: 随机抽取 50 对 (原始, 改写) schema; 3 名标注者独立判断是否语义等价
- **指标**: 标注者间一致率 (Fleiss' κ); 语义等价判定率
- **成功标准**: 一致率 ≥ 0.85 (substantial agreement); ≥ 95% 判定为语义等价
- **资源**: 约 150 次人工标注

### 6.6 消融实验

#### Ablation A1: BERTScore 阈值敏感性

- 在 BERTScore 阈值 {0.70, 0.75, 0.80, 0.85, 0.90} 下重新过滤描述改写变体
- 对每个阈值重跑 Exp 1 的 Description 维度（N₀O₀ 固定）
- 报告 ΔAcc 随阈值的变化，检验 A4 假设的稳健性
- 调用次数: 200 × 3 levels × 5 thresholds × 2 models (代表性子集) = 6,000

#### Ablation A2: 工具复杂度分层

- 按参数数量将 200 工具分为: 简单 (1-3 参数), 中等 (4-7), 复杂 (8+)
- 分层报告 Exp 1 的效应量
- 检验 schema 敏感性是否与工具复杂度交互
- 调用次数: 0 (复用 Exp 1 数据，仅分层分析)

### 6.7 压力测试

#### Stress S1: FuncBenchGen 交叉验证（声明 E7）

- 在 FuncBenchGen 的 50 工具上重复 Exp 1 全因子设计
- 模型: GPT-4o + Llama-3-70B（2 个代表模型）
- 验证 BFCL 上的核心发现是否在不同工具集上重现
- 调用次数: 50 × 48 × 2 = 4,800

#### Stress S2: 模型版本稳定性

- 如果 GPT-4o 在实验期间更新，在新旧版本上各跑一次子集（50 工具 × 48 条件）
- 检验发现是否对模型版本敏感
- 调用次数: 视情况，最多 4,800

### 6.8 反证实验

#### Falsification F1: 规范化消除效应

- 将所有 schema 规范化为标准形式（snake_case + 字母序 + 标准描述模板）
- 与 baseline 和随机变体结果对比
- **如果规范化后敏感性消失**: 支持"表面形式是主要原因"的叙事
- **如果规范化后敏感性仍在**: 反证表面形式解释，提示更深层原因
- 调用次数: 200 × 1 condition × 6 = 1,200

### 6.9 MVP 集合与依赖顺序

**MVP 实验集**（论文成立的最小自洽集合）:

```
Exp 6 (语义等价验证)        ← 基础检查，最先执行
     ↓
Exp 1 (全因子)             ← 核心发现，依赖 A1 验证
     ↓
Exp 2 (SIS 比较)          ← 从 Exp 1 数据直接计算
     ↓
Exp 3 (剂量-响应)          ← 需额外数据，依赖 Exp 1 pipeline
     ↓
Exp 4 (位置偏差)           ← 独立于 Exp 1-3，可并行
     ↓
Falsification F1           ← 需 Exp 1 结果作为对比基线
```

**延期实验**（资源充裕时执行）:

- Exp 5 (Attention 归因) — 需要 GPU，且结果为探索性
- Ablation A1 (BERTScore 阈值) — 重要但非核心
- Stress S1 (FuncBenchGen 交叉验证) — 增强泛化性论证
- Stress S2 (版本稳定性) — 视模型更新情况决定

### 6.10 资源预算

#### 完整计划

| 实验 | API 调用数 | 本地 GPU | 人工标注 | 预计耗时 |
|-----|-----------|---------|---------|---------|
| Exp 1 (全因子) | 57,600 | — | — | 主体 |
| Exp 2 (SIS) | 0 (复用) | — | — | 分析 |
| Exp 3 (剂量-响应) | 9,600 | — | — | 额外 |
| Exp 4 (位置偏差) | 3,360 | — | — | 可并行 |
| Exp 5 (Attention) | 0 | 1×A100, ~3h | — | 可选 |
| Exp 6 (人工验证) | 0 | — | 150 次 | 最先 |
| Abl A1 (BERTScore) | 6,000 | — | — | 消融 |
| Abl A2 (复杂度) | 0 (复用) | — | — | 分析 |
| Stress S1 (FuncBenchGen) | 4,800 | — | — | 延期 |
| Stress S2 (版本) | ≤ 4,800 | — | — | 视情况 |
| Falsification F1 | 1,200 | — | — | 收尾 |
| **合计** | **≤ 87,360** | **1×A100, ~3h** | **150 次** | — |

API 成本估算：以平均 $0.01/call 计，约 $500–900。

#### MVP 预算

| 实验 | API 调用数 |
|-----|-----------|
| Exp 1 | 57,600 |
| Exp 2 | 0 |
| Exp 3 | 9,600 |
| Exp 4 | 3,360 |
| Exp 6 | 0 (人工) |
| F1 | 1,200 |
| **MVP 合计** | **71,760** |

MVP 成本: ~$400–720。在 100K 调用和 $1000 预算内。

### 6.11 预期产出：图表规划

**预期图 (Figures)**:

| 图号 | 内容 | 对应实验 |
|-----|------|---------|
| Fig 1 | SchemaSpread 框架示意图（pipeline 总览） | — |
| Fig 2 | 48 条件准确率热力图 (per model, N×O 为行列, D 为色深) | Exp 1 |
| Fig 3 | η² 柱状图: 三维度 + 交互项的效应量排序 | Exp 1 |
| Fig 4 | 剂量-响应曲线 (3 panel: Naming/Ordering/Description, 每 panel 6 条模型曲线) | Exp 3 |
| Fig 5 | 位置-准确率 U 型曲线 (规范化位置 vs Acc, 附 Lost-in-the-Middle 对比) | Exp 4 |
| Fig 6 | SIS 雷达图 (6 模型, 3 维度 + 整体) | Exp 2 |
| Fig 7 | Attention 权重区域分布 (开源模型, 可选) | Exp 5 |
| Fig 8 | 规范化前后准确率对比 (Falsification 结果) | F1 |

**预期表 (Tables)**:

| 表号 | 内容 | 对应实验 |
|-----|------|---------|
| Tab 1 | 三因子 ANOVA 完整结果 (F, p, η², per model) | Exp 1 |
| Tab 2 | SIS 跨模型对比 (SIS, SIS_N, SIS_O, SIS_D, max-min gap) | Exp 2 |
| Tab 3 | 剂量-响应模型选择 (AIC/BIC, 最优模型, 相变点 x*) | Exp 3 |
| Tab 4 | 位置偏差系数 (a, b, p-value, per model) | Exp 4 |
| Tab 5 | Schema 设计准则总结 (来自所有实验的可操作建议) | 综合 |
| Tab 6 | 语义等价人工验证结果 (Fleiss' κ, 一致率) | Exp 6 |
| Tab 7 | FuncBenchGen 交叉验证对比 (如执行) | S1 |
