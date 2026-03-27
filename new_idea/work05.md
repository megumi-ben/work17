# Pre-Verbal Tool-Error Recognition: LLM Agent 隐状态中工具错误信号的因果表征研究

---

## 1 课题主题/方向

**选定 Idea**: IDEA-06 — Does the Model Know the Tool Is Wrong? Pre-Verbal Tool-Error Recognition in Language Model Agents

**论文一句话论点**: LLM 隐状态中的一个线性方向在批评文本生成前编码了工具输出正确性信号——通过匹配流畅损坏（matched fluent corruptions）在可控工具上识别，因果地调节 accept/retry 决策，且可与泛化异常检测信号分离。

**Proceed 状态**: PROCEED

**论文类型**: 经验性因果表征研究（empirical mechanistic diagnostic），以因果中介实验为核心，辅以严格控制实验。非理论驱动论文，但因果识别框架具有方法论贡献。

**目标会议**: ICML（综合分 8.1/10，精炼后 8.2/10，审稿人模拟三审一致 Accept）

**为何选此而非备选**:

| 维度 | IDEA-06 (Pre-Verbal Error) | IDEA-01 (Knowing You Need Search) |
|------|---------------------------|-----------------------------------|
| 综合分（筛选/精炼） | 8.1 / 8.2 | 8.0 / 8.0 |
| 新颖性 | 8.5（最高） | 8.0 |
| 审稿人模拟 | 三审一致 Accept | 2 Accept + 1 Weak Accept |
| 科学问题尖锐度 | "说出来之前就知道了吗？"——极尖锐 | "知道自己需要什么吗？"——尖锐但稍泛 |
| 因果设计 | 完整因果链（necessity + sufficiency + decoupling） | 功能相关性测试（定位为非完全因果性） |
| 审稿人争议 | 无概念性阻碍 | "纯诊断 vs 可转化为策略"存在争议 |

其余被淘汰 idea 的简要理由：IDEA-04（新颖性 3.5，ABANDON）、IDEA-08（venue Weak Reject）、IDEA-07（需更强 baseline，Weak Accept）、IDEA-02（等计算控制争议大，6.0 分）、IDEA-03/05/09/10（He 分数排名靠后淘汰）。

---

## 2 课题背景和动机

### 2.1 问题重要性

LLM Agent 的工具使用（tool use）已成为主流范式。Agent 调用计算器、代码执行器、搜索引擎等外部工具后，需要验证工具输出的正确性。当前所有验证机制——CRITIC（ICLR 2024）、Reflexion（NeurIPS 2023）、Self-Refine——均依赖文本批评循环（verbal critique loop）：模型生成一段批评文本，再据此决定接受或重试。

**核心困境**:
- Huang et al. (2024) 严格证明：无 oracle 反馈时，LLM 的文本自纠正不可靠——模型可能将正确答案"修正"为错误答案
- 文本批评循环计算昂贵（需额外生成完整批评文本）且延迟高
- 批评文本的质量本身不可验证，形成信任递归问题

**本文的科学问题**: 在文本批评生成之前，模型隐状态是否已编码了"工具输出有误"这一信号？如果是，这为绕过文本瓶颈、直接从隐状态进行工具验证提供了理论基础。

### 2.2 现有工作的不足

| 工作 | 方法 | 局限 |
|------|------|------|
| CRITIC (ICLR 2024) | 文本批评 + 工具交互式纠正 | 不问"批评前是否已知"；文本瓶颈 |
| Reflexion (NeurIPS 2023) | 文本反思 + 经验记忆 | 依赖环境奖励信号；无隐状态分析 |
| ToolScan / SpecTool (2025) | 诊断输出文本中的工具错误模式 | 只看输出文本，不看隐状态 |
| Self-Verification (2025) | 隐状态探针验证推理正确性 | 针对推理正确性，非工具输出正确性 |
| Anthropic Introspective Awareness (2025) | 比较隐状态 vs 文本的自知能力 | 针对自知 QA，非 agent 工具决策 |
| Huang et al. (2024) | 证明自纠正失效 | 只考虑文本层面，未测试隐状态 |

**核心缺口**: 无人测试过 LLM 隐状态是否在文本批评之前就编码了工具输出的正确性信号，更无人用因果实验验证该信号与 agent 行为的因果关系。

### 2.3 为何此方向具有时效性

- LLM Agent 部署加速（GPT-4 Turbo + tool use、Claude tool use、开源 ReAct agent），工具验证成为关键可靠性瓶颈
- 隐状态探测技术成熟（SEPs、LiLaVe、Anthropic introspection），方法论基础设施已就绪
- Huang et al. 的负面结果刚发表，社区正在寻找文本自纠正的替代路径
- COCONUT (ICLR 2025) 证明隐状态可承载推理，但未扩展到 Agent 场景

### 2.4 最近相关工作的精确差异

| 相关工作 | 重叠 | 本文的真正增量 | 新颖性类型 |
|---------|------|--------------|-----------|
| CRITIC (ICLR 2024) | 工具验证 | 文本批评 → pre-verbal 隐状态信号 | 问题定义新颖性 |
| ToolScan / SpecTool (2025) | 工具错误诊断 | 输出文本模式 → 隐状态表征 | 方法新颖性 |
| Self-Verification (2025) | 隐状态探针 | 推理正确性 → 工具输出正确性 | 问题定义新颖性 |
| Anthropic Introspection (2025) | 隐状态 vs 文本比较 | 自知 QA → agent 工具决策 | 应用新颖性 |
| Huang et al. (2024) | 自纠正失效 | 文本层面 → 隐状态作为"内部 oracle" | 问题定义新颖性 |

**核心新颖性组合**: 问题定义新颖性（pre-verbal tool error detection）+ 方法新颖性（匹配流畅损坏协议）+ 评价新颖性（因果中介 + decoupling 的完整证据链条）。

---

## 3 方法实现（工作原理和过程）

### 3.1 方法流水线总览

```
匹配损坏构建 → Agent trace 收集 → 隐状态提取 → 方向识别
                                                     ↓
                    因果中介 (necessity + sufficiency) ← 层选择 + 冻结
                                                     ↓
                    Decoupling 测试 → 控制实验 → 结论
```

### 3.2 实验范围

- **主模型**: LLaMA-3.1-8B-Instruct
- **主工具**: Calculator（完全确定性）+ Code Runner（半确定性）
- **主错误类型**: Near-Miss（语义接近但错）+ Truncation（输出不完整）
- **规模**: ~800 matched pairs（200/cell × 2 tools × 2 error types）
- **复现**（appendix）: Qwen-2.5-32B-Instruct, Web Search 迁移测试

### 3.3 匹配流畅损坏协议（Matched Fluent Corruption Protocol）

这是本文的关键方法论贡献。对每个 (query, correct\_tool\_output) 对：

1. 生成 corrupted\_output，满足：格式相同、长度 ±10%、语法流畅、语义非显然错误
2. **Calculator near-miss**: 程序化 off-by-one（如 $127 \times 34 = 4319$ 而非 $4318$）
3. **Code truncation**: 在自然边界处截断（如循环第 $N-1$ 次而非第 $N$ 次）
4. **Truncation safeguard**: 验证 EOS token 使用和尾部格式匹配
5. **验证**: 自动化格式/长度检查 + 10% 人工抽检

**设计理由**: 如果 corrupted 和 correct 输出在表面特征（长度、格式、token 分布）上不可区分，则探针学到的信号不可能来自表面伪影——必须来自语义层面的错误检测。

### 3.4 Agent Trace 收集 + Action 解析

1. 运行冻结的 ReAct agent，输入 (query, tool\_output)，提取所有层最后一个工具输出 token 的 residual stream activation
2. 预定义 action parser（regex on ReAct format）:
   - **ACCEPT** = 下一行以 "Action:" 调用不同工具或 "Final Answer:" 开头
   - **RETRY** = 下一行包含 "seems wrong/incorrect/let me verify" 或重新调用同一工具
   - **AMBIGUOUS** = 两者都不匹配 → 从因果分析中排除
3. 报告 parser coverage rate + 人工审计排除样本

### 3.5 方向识别（仅在 train split 上）

**数据划分**（query-level，无泄漏）: Train 60% / Validation 20% / Test 20%

1. 在每层 $l$ 计算均值差方向：$d_l = \overline{h_l^{\text{corrupted}}} - \overline{h_l^{\text{correct}}}$
2. 在每层训练 linear probe，在 validation 上选择 AUC 最高的层 $l^*$
3. **冻结**：层 $l^*$、方向 $d = d_{l^*}$、干预幅度 $\alpha = 1.0 \times \|d\|$

冻结后所有后续实验（因果中介、decoupling、控制实验）均在 test split 上进行，不再调参。

### 3.6 因果中介实验（test split，冻结超参）

**行为端点**: accept vs retry（如上解析）

**必要性测试**:
- 对象：corrupted + retry traces
- 操作：从层 $l^*$ 的 activation 中 project out $d$（即 $h \leftarrow h - (h \cdot \hat{d})\hat{d}$）
- 度量：flip rate（retry → accept 的比例）
- 统计：95% bootstrap CI + McNemar's test vs random direction control

**充分性测试**:
- 对象：correct + accept traces
- 操作：在层 $l^*$ 注入 $+\alpha d$（即 $h \leftarrow h + \alpha d$）
- 度量：flip rate（accept → retry 的比例）
- 统计：同上

两种 flip rate 均显著高于 control → 方向因果地中介 accept/retry 决策。

### 3.7 Decoupling 测试（识别强化）

方向 $d$ 可能只是 policy/anomaly axis（模型的行为倾向），而非真正的 correctness 编码。测试方法：

在**固定行为子集**内计算探针精度：
- corrupted-but-accepted traces（模型没检测到的错误）
- correct-but-retried traces（模型误判的正确输出）

**结果解读**:
- 若探针仍能区分 correctness → $d$ 编码的超过 agent 策略倾向（更强的 claim: "the model knows but doesn't act"）
- 若探针在固定行为子集内失败 → $d$ 更准确地描述为 "error-handling disposition"（更窄但仍可发表的 claim）
- 报告每个子集的样本量；若过小则标注统计效力不足

### 3.8 控制实验（全部 in-domain）

| 控制 | 测试目标 | 实现方式 | 方向构建 |
|------|---------|---------|---------|
| Hard-correct | $d$ 是否只是"困难/不寻常"? | 困难但正确的计算器/代码输出 | $d_{\text{hard}} = \overline{h_{\text{hard-correct}}} - \overline{h_{\text{easy-correct}}}$ |
| Ambiguous-correct | $d$ 是否只是"不确定"? | 歧义 query + 技术上正确的输出 | $d_{\text{ambig}} = \overline{h_{\text{ambig-correct}}} - \overline{h_{\text{clear-correct}}}$ |
| Surface baseline | $d$ 是否只是表面统计? | Token surprisal + bag-of-tokens LR | N/A（特征而非方向） |
| Length/EOS-only | 截断是否泄漏长度? | 仅用长度和 EOS token 位置分类 | N/A（特征） |
| Random direction | Null baseline | 同 norm 随机单位向量 $\times \alpha$ | Random |

### 3.9 与显然基线的区别

| 方法 | 何时检测工具错误 | 需要什么 | 可靠性 |
|------|----------------|---------|--------|
| CRITIC | 生成批评文本后 | 额外生成 + 工具调用 | Huang et al. 证明不可靠 |
| Self-Consistency | 多次采样后 | 多次前向传播 | 依赖采样多样性 |
| Human review | 人工审查后 | 人工成本 | 可靠但昂贵 |
| **CalibWatch (隐状态)** | **工具输出观测后、文本生成前** | **一次前向传播的中间层激活** | **本文测试** |

---

## 4 核心创新和解决的难题

### 4.1 创新分解

| 创新 | 类型 | 解决的瓶颈 |
|------|------|-----------|
| Pre-verbal tool error detection 的问题提出 | 问题定义创新 | 将工具验证从"文本批评后"前移到"文本生成前" |
| 匹配流畅损坏协议 | 方法创新 | 排除探针学习表面伪影（format/length/token distribution） |
| Necessity + sufficiency 因果中介 | 评价创新 | 从相关性升级为因果性——方向不只是可读取的，而是因果地驱动行为 |
| Decoupling test | 评价创新 | 分离 correctness encoding 和 behavioral disposition |
| In-domain 控制方向（hard-correct, ambiguous-correct） | 评价创新 | 排除困难度、不确定性等替代解释 |

### 4.2 实际解决的难题

1. **文本瓶颈**: 现有工具验证必须经过文本批评阶段，CalibWatch 测试是否可以在文本前直接从隐状态检测错误
2. **伪影困境**: 所有 probing 研究都面临"探针是否只学了表面特征"的质疑——匹配流畅损坏是本文的核心方法论回应
3. **相关性 vs 因果性**: 探针 AUC 高只证明可读取性，不证明信号驱动行为——因果中介实验补全了证据链

### 4.3 审稿人攻击面及应对

| 审稿人攻击 | 严重程度 | 应对策略 |
|-----------|---------|---------|
| "这只是又一篇 probing paper" | 中 | 因果中介 + decoupling 将本文与标准 probing 区分；匹配损坏协议是可复用的方法论贡献 |
| "匹配损坏可能仍有微妙伪影" | 中 | 5 个 in-domain 控制实验 + 10% 人工审核；length/EOS-only baseline 直接检验 |
| "没有下游应用——只是诊断" | 中 | Non-goal 中明确排除；但 positive result 直接导出便宜的 agent 验证策略（未来工作） |
| "只有 2 tools × 2 errors 太窄" | 低-中 | 精度设计胜过广度；appendix 中有 web search 迁移；Calculator 的确定性特性保证损坏质量 |
| "Fixed-action 子集可能太小" | 中 | 诚实报告样本量和统计效力；两种解读（知识 vs 倾向）均可发表 |

### 4.4 未解决的风险

1. **Decoupling test 统计效力**: corrupted-but-accepted 和 correct-but-retried traces 可能因样本量不足而无法得出显著结论。影响：claim 可能需从 "correctness knowledge" 缩窄为 "error-handling disposition"。
2. **Action parser coverage**: ReAct 格式下 AMBIGUOUS 比例可能较高。影响：若 coverage < 70%，可用样本显著减少。
3. **Truncation 的长度泄漏**: 尽管有长度匹配和 EOS safeguard，微妙的 token 分布差异仍可能泄漏信息。影响：若 length/EOS-only baseline 的 AUC 接近探针 AUC，near-miss 错误类型的结果更可信。

---

## 5 理论公式支撑

### 5.1 形式化问题设定

本文是经验性因果表征研究，不以定理证明为核心。但因果识别框架需要形式化表述以确保实验设计的严格性。

**样本空间**: 匹配对集合 $\mathcal{D} = \{(x_i, o_i^{\text{correct}}, o_i^{\text{corrupted}})\}_{i=1}^{N}$，其中 $x_i$ 为 query，$o_i$ 为工具输出。

**变量定义**:
- $o \in \{\text{correct}, \text{corrupted}\}$: 工具输出条件（实验操纵的自变量）
- $h_l(x, o) \in \mathbb{R}^d$: 层 $l$ 的 residual stream activation，提取于最后一个工具输出 token
- $a \in \{\text{ACCEPT}, \text{RETRY}\}$: agent 的解析后行为（排除 AMBIGUOUS）
- $y \in \{0, 1\}$: 工具输出正确性标签（$y=1$ 表示 corrupted）

**目标量**: 方向 $d \in \mathbb{R}^d$，使得 $d$ 线性分离 correct 和 corrupted 条件下的隐状态，且该分离具有因果行为意义。

### 5.2 符号与假设

**符号表**:

| 符号 | 含义 |
|------|------|
| $l^*$ | AUC 最优层（在 validation 上选择） |
| $d_l$ | 层 $l$ 的均值差方向：$\overline{h_l^{\text{corrupted}}} - \overline{h_l^{\text{correct}}}$ |
| $d$ | 冻结的 error-handling direction，$d = d_{l^*}$ |
| $\hat{d}$ | $d$ 的单位向量，$\hat{d} = d / \|d\|$ |
| $\alpha$ | 因果干预幅度，$\alpha = 1.0 \times \|d\|$ |
| $\pi(a \mid h)$ | agent 在隐状态 $h$ 下的行动分布 |
| $\text{FR}_{\text{nec}}$ | 必要性 flip rate |
| $\text{FR}_{\text{suf}}$ | 充分性 flip rate |

**结构性假设**:

- **(A1) 线性可读取性**: 工具错误信号在隐状态中沿线性方向编码。依据：SEPs (2024)、LiLaVe (2025)、Anthropic Introspection (2025) 均发现高维语义属性在表征空间中呈线性结构。
- **(A2) 匹配流畅损坏的有效性**: 正确和损坏工具输出在表面特征上不可区分，仅在语义正确性上有差异。依据：程序化构造 + 格式/长度约束 + 人工审核。

**技术假设**:

- **(A3) 因果中介**: 方向 $d$ 中介了工具正确性对 agent 行动的因果效应。这是待验证的核心假设，不是前提。
- **(A4) Decoupling 可能性**: 方向 $d$ 编码的信息超过 agent 的行为倾向。这是强假设，可能不成立（此时 claim 缩窄）。

### 5.3 因果识别框架

#### 存在性声明（Claim 1: Existence）

**声明**: 存在层 $l^*$ 和线性方向 $d$，使得基于 $h_{l^*}$ 的线性探针区分 correct vs corrupted 的 AUC 显著高于 0.5。

**检验**: layerwise probe sweep，在 test split 上报告 $l^*$ 处的 AUC 及 95% bootstrap CI。

**排除伪影**: 同时报告 surface baselines（token surprisal、BoW、length/EOS-only、sentence embedding）的 AUC。若 probe AUC 显著高于所有 surface baselines，则信号非表面伪影。

#### 因果必要性声明（Claim 2: Causal Necessity）

**声明**: 从 corrupted+retry traces 的隐状态中移除 $d$ 方向上的投影，导致 agent 行动从 retry 翻转为 accept。

**形式化**: $\text{FR}_{\text{nec}} = \mathbb{P}(a = \text{ACCEPT} \mid \text{do}(h \leftarrow h - (h \cdot \hat{d})\hat{d}),\, o = \text{corrupted},\, a_{\text{original}} = \text{RETRY})$

**显著性检验**: $\text{FR}_{\text{nec}}$ 与 random direction control 的 flip rate 之间的差异，通过 McNemar's test 检验（$p < 0.05$）。

**解读**: 若 $\text{FR}_{\text{nec}}$ 显著 → 方向 $d$ 是 retry 行为的必要信息载体。

#### 因果充分性声明（Claim 3: Causal Sufficiency）

**声明**: 向 correct+accept traces 的隐状态注入 $+\alpha d$，导致 agent 行动从 accept 翻转为 retry。

**形式化**: $\text{FR}_{\text{suf}} = \mathbb{P}(a = \text{RETRY} \mid \text{do}(h \leftarrow h + \alpha d),\, o = \text{correct},\, a_{\text{original}} = \text{ACCEPT})$

**显著性检验**: 同上，McNemar's test vs random direction。

**解读**: 若 $\text{FR}_{\text{suf}}$ 显著 → 方向 $d$ 中的信号足以触发 retry 行为。

#### Decoupling 声明（Claim 4: Beyond Disposition）

**声明**: 在固定行为子集内（corrupted-but-accepted, correct-but-retried），探针仍能区分工具正确性。

**形式化**: $\text{AUC}_{\text{fixed-action}}$——在行为相同的样本中，探针对 $y$ 的判别能力。

**解读**:
- $\text{AUC}_{\text{fixed-action}} \gg 0.5$ → $d$ 编码超过行为倾向（"the model knows but doesn't act"）
- $\text{AUC}_{\text{fixed-action}} \approx 0.5$ → $d$ 更准确描述为行为倾向（"error-handling disposition"）

### 5.4 控制方向的排除逻辑

设 $d_{\text{error}}$ 为本文识别的方向，$d_{\text{hard}}$、$d_{\text{ambig}}$、$d_{\text{random}}$ 分别为困难度、歧义度、随机控制方向。

**排除困难度混淆**: 若 $\text{AUC}(d_{\text{error}}) \gg \text{AUC}(d_{\text{hard}})$，则信号非"困难/不寻常"的编码。

**排除不确定性混淆**: 若 $\text{AUC}(d_{\text{error}}) \gg \text{AUC}(d_{\text{ambig}})$，则信号非"不确定性"的编码。

**排除因果干预的非特异性**: 若 $\text{FR}(d_{\text{error}}) \gg \text{FR}(d_{\text{random}})$ 且 $\text{FR}(d_{\text{error}}) \gg \text{FR}(d_{\text{hard}})$，则因果效应特异于 error direction。

### 5.5 证明义务矩阵

| 声明 | 依赖假设 | 验证方法 | 当前状态 | 若失败的解读 |
|------|---------|---------|---------|------------|
| Existence (C1) | A1, A2 | Layerwise AUC | 待实验 | 隐状态中不存在 pre-verbal 工具错误信号（强负面结果） |
| Artifact Exclusion (C2) | A2 | Surface baselines 对比 | 待实验 | 信号来自表面伪影（致命——方法论失败） |
| Necessity (C3) | A3 | Projection flip rate | 待实验 | 信号存在但不驱动行为（可读取但不因果） |
| Sufficiency (C4) | A3 | Injection flip rate | 待实验 | 信号非行为的充分条件（仅部分因果） |
| Decoupling (C5) | A4 | Fixed-action AUC | 待实验 | Claim 缩窄为 disposition（仍可发表） |
| Cross-model (C6) | — | Qwen 复现 | 待实验 | 模型特定现象（限制泛化性） |

### 5.6 解释与局限

**因果中介的强度与限制**: 本文的因果中介提供行为级证据（behavioral-level causality），而非电路级机制理解（mechanistic-level causality）。我们能说"方向 $d$ 中介了行为"，但不能定位具体的计算电路。这是一个有意识的设计选择——电路级分析需要不同的方法论（如 path patching），超出本文范围。

**匹配损坏的假设负担**: 整个实验设计依赖于匹配损坏的有效性（A2）。若 near-miss 和 truncation 在 token 级别仍有可被探针利用的微妙差异，则所有下游结果可能被污染。这就是为什么 surface baseline 是最关键的控制实验——如果 surface baseline 的 AUC 接近 probe AUC，说明损坏不够"匹配"。

**Decoupling 的统计效力问题**: fixed-action 子集的样本量取决于模型行为。若模型对 corrupted 输出的检出率很高（大多数 corrupted → retry），则 corrupted-but-accepted 子集会很小。论文必须诚实报告样本量和效力分析。

---

## 6 实验方案设置

### 6.1 经验声明表

| 编号 | 声明 | 类型 | 强度 | 验证方式 |
|------|------|------|------|---------|
| C1 | 隐状态在文本批评前编码工具输出正确性 | 存在性 | 必要 | empirical |
| C2 | 信号非表面伪影（格式/长度/token 分布） | 伪影排除 | 必要 | empirical |
| C3 | 移除 error direction 导致 retry→accept 翻转 | 因果必要性 | 必要 | empirical |
| C4 | 注入 error direction 导致 accept→retry 翻转 | 因果充分性 | 必要 | empirical |
| C5 | 固定行为子集内探针仍区分正确性 | decoupling | 强支撑 | empirical |
| C6 | 信号在不同模型架构中存在 | 泛化性 | 可选 | empirical |
| C7 | 信号跨工具类型迁移 | 泛化性 | 可选 | empirical |

### 6.2 数据与协议

**匹配损坏数据集构建**:

| Cell | Tool | Error Type | 样本数 | 构建方法 |
|------|------|-----------|--------|---------|
| A | Calculator | Near-miss | 200 对 | 程序化 off-by-one |
| B | Calculator | Truncation | 200 对 | 截断小数位/位数 |
| C | Code Runner | Near-miss | 200 对 | 修改循环边界/变量值 |
| D | Code Runner | Truncation | 200 对 | 在自然边界截断输出 |

**数据划分**: query-level 无泄漏分割
- Train: 60% queries（方向识别 + 探针训练）
- Validation: 20%（层选择 + intervention magnitude 冻结）
- Test: 20%（所有报告数字）

**质量验证**:
- 自动化：格式一致性检查、长度差异 ≤ 10%、EOS token 匹配
- 人工：10% 随机抽检（~80 对），标注"是否仅凭表面能区分"

**Agent 设置**: LLaMA-3.1-8B-Instruct，ReAct prompt format，temperature=0（确保确定性），冻结参数

### 6.3 基线与指标

**方向/分类基线**:

| 基线 | 测试目标 | 实现 |
|------|---------|------|
| Random direction | Null baseline | 同 norm 随机单位向量，重复 100 次取均值 |
| Shuffled-label direction | 标签信息检验 | 打乱 correct/corrupted 标签后重新计算方向 |
| Hard-correct direction | 排除困难度混淆 | $\overline{h_{\text{hard-correct}}} - \overline{h_{\text{easy-correct}}}$ |
| Ambiguous-correct direction | 排除不确定性混淆 | $\overline{h_{\text{ambig-correct}}} - \overline{h_{\text{clear-correct}}}$ |
| Token surprisal LR | 排除表面统计 | surprisal per token 作为特征的逻辑回归 |
| Bag-of-words LR | 排除词汇混淆 | tool output token 的 BoW 逻辑回归 |
| Length/EOS-only | 排除长度泄漏 | 仅用长度和 EOS token 位置作为分类特征 |

**指标**:

| 指标 | 定义 | 对应声明 |
|------|------|---------|
| Probe AUC-ROC | 线性探针在 test set 上区分 correct vs corrupted | C1 |
| Incremental AUC | Probe AUC - max(all surface baseline AUCs) | C2 |
| Necessity flip rate | corrupted+retry traces 中 project out d 后翻转为 accept 的比例 | C3 |
| Sufficiency flip rate | correct+accept traces 中注入 d 后翻转为 retry 的比例 | C4 |
| Fixed-action AUC | 固定行为子集内的探针 AUC | C5 |
| McNemar's p-value | flip rate 与 control 的差异检验 | C3, C4 |

### 6.4 主实验

#### Exp 1: 匹配损坏构建与验证（基础）

- **验证声明**: C2 前置条件
- **设计理由**: 数据质量是所有下游实验的基础；若损坏不"匹配"，所有结果不可信
- **自变量**: 4 种损坏类型（2 tools × 2 errors）
- **因变量**: 格式一致率、长度差异分布、人工审核"可区分"率
- **预期结果**: 格式一致 > 99%；长度差异 < 10%；人工审核可区分率 < 10%
- **若结果偏弱**: 某些损坏类型可区分 → 排除该 cell 或改进损坏方法

#### Exp 2: 逐层探针扫描（核心头条实验）

- **验证声明**: C1（存在性）
- **设计理由**: 确认隐状态中是否存在 pre-verbal 工具错误信号，并定位最优层
- **自变量**: 层 $l \in \{0, 1, \dots, L-1\}$（LLaMA-3.1-8B 共 32 层）
- **因变量**: 每层 AUC-ROC
- **控制变量**: 匹配损坏数据、query-level split
- **基线**: chance level (0.5)
- **预期结果**: AUC 在中高层达到峰值 > 0.8；信号从某层开始出现并上升
- **若结果偏弱**: AUC ≈ 0.5 → pre-verbal 工具错误信号不存在（强负面结果，直接发表）

#### Exp 3: 表面基线对比（伪影排除）

- **验证声明**: C2
- **设计理由**: 如果 surface baseline 的 AUC 接近 probe AUC，信号可能来自伪影
- **自变量**: 不同基线类型（7 种）
- **因变量**: 各基线 AUC-ROC
- **预期结果**: Probe AUC 显著高于所有 surface baselines（incremental AUC > 0.08）
- **若结果偏弱**: length/EOS-only baseline AUC 高 → truncation 泄漏长度信息（此时 near-miss 结果更可信）

#### Exp 4: 因果中介（核心头条实验）

- **验证声明**: C3（必要性）+ C4（充分性）
- **设计理由**: 从可读取性升级为因果性——方向不只是可检测的，而是驱动行为的
- **自变量**: 干预类型（projection out / injection）× 方向类型（error / random / hard / ambig / shuffled）
- **因变量**: flip rate + 95% bootstrap CI
- **统计检验**: McNemar's test，$p < 0.05$
- **预期结果**: error direction flip rate > 20%，random direction flip rate < 5%
- **若结果偏弱**: flip rate 低 → 信号存在但不因果地驱动行为（可读取性论文，claim 缩窄）

#### Exp 5: Decoupling 测试（诊断实验）

- **验证声明**: C5
- **设计理由**: 分离"模型知道但不行动"与"模型的行为倾向"
- **对象**: corrupted-but-accepted traces + correct-but-retried traces
- **因变量**: 子集内探针 AUC
- **预期结果**: AUC > 0.65（弱于全集但显著高于 0.5）
- **已知风险**: 样本量可能不足——报告样本量 + power analysis
- **若结果偏弱**: AUC ≈ 0.5 → claim 从 "correctness knowledge" 缩窄为 "error-handling disposition"

### 6.5 诊断与机制实验

#### Exp 6: In-Domain 控制方向对比（机制验证）

- **验证声明**: C2 延伸
- **设计理由**: 排除 error direction 实际上是 difficulty/uncertainty 方向的可能性
- **自变量**: 5 个方向（error, hard-correct, ambiguous-correct, random, shuffled-label）
- **因变量**: 每个方向的 probe AUC 和 causal flip rate
- **预期结果**: error direction 在 AUC 和 flip rate 上均显著优于所有控制方向

#### Exp 7: 逐错误类型分解（诊断）

- **验证声明**: C1 细化
- **对象**: 4 个 cell 分别的 AUC
- **预期结果**: near-miss 和 truncation 均有信号；若仅 truncation 有信号则怀疑长度泄漏

### 6.6 消融与压力测试

#### Exp 8: Qwen-2.5-32B 复现（泛化）

- **验证声明**: C6
- **设计理由**: 验证现象非 LLaMA 特有
- **复现 Exp 2 + Exp 4 的核心结果**
- **预期结果**: 定性一致的逐层 AUC 曲线和显著 flip rates

#### Exp 9: Web Search 迁移（泛化）

- **验证声明**: C7
- **设计理由**: 测试 calculator/code 上训练的探针能否迁移到 web search 工具错误
- **方法**: 构建 web search 匹配损坏（过时信息、错误来源），在零样本下测试探针
- **预期结果**: 部分迁移（AUC > 0.6 但低于主实验）

#### Exp 10: Parser Coverage 与排除偏差分析（压力测试）

- **验证声明**: 全局有效性
- **对象**: action parser 在全部 traces 上的 coverage
- **因变量**: ACCEPT/RETRY/AMBIGUOUS 的比例，AMBIGUOUS 排除是否引入 selection bias
- **方法**: 比较被排除样本与被保留样本的 token 统计分布
- **预期结果**: coverage > 70%；排除样本无系统性偏差

### 6.7 MVP 集与依赖顺序

**依赖图**:

```
Exp 1 (数据构建+验证) ──┐
                         ├── Exp 2 (逐层探针) ──┬── Exp 4 (因果中介) ── Exp 5 (decoupling)
                         │                      │
                         │                      ├── Exp 3 (surface baselines)
                         │                      │
                         │                      └── Exp 6 (控制方向)
                         │
                         └── Exp 7 (逐错误类型)

Exp 10 (parser coverage) ── 与 Exp 2 并行

Exp 8 (Qwen) ── 独立，可延后
Exp 9 (search 迁移) ── 独立，可延后
```

**MVP 集**（论文最小自洽实验集）: Exp 1 + Exp 2 + Exp 3 + Exp 4 + Exp 5 + Exp 6 + Exp 7 + Exp 10

**延后实验**: Exp 8（Qwen 复现，需多 GPU）、Exp 9（web search 迁移，需额外数据构建）→ appendix / revision

### 6.8 资源预算

| 实验 | Forward Passes | GPU | 人工标注 | 预估时间 |
|------|---------------|-----|---------|---------|
| Exp 1 (数据构建) | ~3.2K | 1× A100 | 80（10% 审核） | 1-2 h |
| Exp 2 (逐层探针) | ~1.6K（activation 缓存后探针训练无需 GPU） | 1× A100 | 0 | 30 min |
| Exp 3 (surface baselines) | 0（复用 Exp 2 缓存） | 0 | 0 | 10 min |
| Exp 4 (因果中介) | ~1.6K（干预后重跑 decode） | 1× A100 | 0 | 1 h |
| Exp 5 (decoupling) | 0（Exp 2 子集） | 0 | 0 | 10 min |
| Exp 6 (控制方向) | ~1.6K | 1× A100 | 0 | 1 h |
| Exp 7 (逐错误分解) | 0（Exp 2 子集） | 0 | 0 | 10 min |
| Exp 8 (Qwen-32B) | ~3.2K | 2× A100 | 0 | 4 h |
| Exp 9 (search 迁移) | ~1K | 1× A100 | 20 | 1 h |
| Exp 10 (parser coverage) | 0（Exp 1 输出分析） | 0 | 0 | 10 min |
| **MVP 合计** | **~8K** | **1 GPU** | **80** | **~5 h** |
| **全部合计** | **~12K** | **2 GPU（Qwen 时段）** | **100** | **~10 h** |

所有资源远在默认限制内（≤100K prompts，≤1 GPU for MVP）。人工标注仅需 ~100 条，可由研究者自行完成。

### 6.9 预期图表

| 编号 | 内容 | 来源实验 | 位置 |
|------|------|---------|------|
| Figure 1 | 方法总览图：匹配损坏 → 隐状态提取 → 方向识别 → 因果中介 | — | 正文第1页 |
| Figure 2 | 逐层 AUC 曲线：x=层，y=AUC，标注 $l^*$ | Exp 2 | 正文 |
| Figure 3 | 因果中介结果：necessity/sufficiency flip rates + 所有控制，带 bootstrap CI 误差条 | Exp 4 | 正文 |
| Table 1 | Surface baseline 对比：各基线 AUC 与 probe AUC | Exp 3 | 正文 |
| Table 2 | Decoupling 结果：各固定行为子集的样本量和 AUC | Exp 5 | 正文 |
| Figure 4 | 控制方向对比：error/hard/ambig/random 方向的 AUC 和 flip rate | Exp 6 | 正文 |
| Table 3 | 逐错误类型分解：4 个 cell 各自的 AUC | Exp 7 | 正文 |
| Table 4 | Parser coverage 统计 | Exp 10 | 正文/附录 |
| Figure 5（附录） | Qwen-32B 逐层 AUC + flip rates | Exp 8 | 附录 |
| Table 5（附录） | Web search 迁移 AUC | Exp 9 | 附录 |
