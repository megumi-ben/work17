# The Flipping Curve：LLM 知识冲突的剂量-效应动力学

---

## 1. 课题主题/方向

**选定 Idea**: IDEA-01 (The Flipping Curve) 为核心贡献，IDEA-08 (Illusory Truth Effect) 和 IDEA-02 (Parametric Anchoring Strength) 为支持贡献，三者组合为一篇完整论文。

**一句话论文命题**: 本文首次证明 LLM 知识冲突解决遵循可参数化的 sigmoid 剂量-效应曲线，其半数翻转剂量 ED50 随参数锚定强度单调递增、可由模型内部探针预测，且纯逐字重复（无新信息）即可促进翻转，揭示了 LLM 中的虚假真实效应。

**Proceed 状态**: PROCEED。执行风险低——任何曲线形状（sigmoid/线性/阶梯/非单调）均可发表；illusory truth 实验双向结果等价可发表；锚定强度预测即使相关性较弱亦有价值。

**论文类型与会议匹配**: 跨领域框架创新型实证论文。ICML 看重实证严谨性与新颖性集中度。本文将新颖性集中于"剂量-效应重新定义"这一核心框架转换，而非提出新算法，属于 ICML 可接受的 empirical finding + new diagnostic 类型。核心风险在于需要足够强的实验执行质量来支撑框架的价值。

---

## 2. 课题背景和动机

### 2.1 问题的重要性

上下文-参数知识冲突是 LLM 部署的核心挑战。当检索增强生成（RAG）系统返回的文档与模型参数知识矛盾时，模型必须在两者之间做出选择。这直接影响 RAG 系统的可靠性、事实一致性和用户信任。

### 2.2 现有研究的空白

现有研究以**二元方式**处理知识冲突：提供一个反事实上下文，观察模型是否翻转（Xie et al., ICLR 2024; ConflictBank, NeurIPS 2024）。这种二元处理方式存在根本性局限：

1. **缺少剂量-效应的系统测量**（Gap G1）：无人研究翻转概率如何随证据数量连续变化。
2. **参数锚定强度无可操作定义**（Gap G2）：文献中广泛使用"模型对参数知识的确信程度"这一概念，但缺乏可测量的操作性定义。
3. **重复证据的边际效果未知**（Gap G3）：多段证据是否比单段更有效？纯粹的重复是否有说服力？
4. **证据质量与数量的交互未被解耦**（Gap G4）。

### 2.3 为何现有工作不够

| 最近相关工作 | 局限 | 本文 delta |
|---|---|---|
| Xie et al. (ICLR 2024, "Stubborn Sloth") | 仅测试单一证据 vs 无证据（二元） | 8 个剂量水平的连续翻转曲线 + Hill 方程参数拟合 |
| ConflictBank (NeurIPS 2024) | 大规模基准但仍为二元设定 | 引入分级剂量维度 |
| Li et al. (ICML 2025, JuICE) | 机制分析但限于二元冲突 | 行为层面的剂量-效应表征 |
| Ni et al. (2025, Knowledge Popularity) | 用外部频率指标预测 QA 性能 | 用内部探针预测翻转阈值 ED50 |
| Anand et al. (2026, ContextFocus) | 固定强度激活转向 | 表征剂量-效应曲线以支持未来的校准干预 |

**新颖性类型**: 问题定义新颖性（从二元到剂量-效应）+ 评估方法新颖性（Hill 方程拟合）+ 实证发现新颖性（illusory truth effect、锚定强度预测）。

### 2.4 为何现在是合适的时机

- RAG 已成为主流部署范式，上下文窗口持续扩展，检索系统常返回 1-20+ 文档
- 机制可解释性工具（TransformerLens, JuICE）已成熟，支撑了对冲突机制的理解
- 知识冲突领域处于从"现象描述"到"定量建模"的转折点，类似药理学从"这个药有效/无效"到"剂量-效应曲线"的历史性跨越

---

## 3. 方法实现（工作原理和过程）

### 3.1 整体流程

```
Step 1: ConflictDose 数据集构建
    ↓
Step 2: 翻转概率精确测量（logprob-based + sampling 验证）
    ↓
Step 3: Hill 方程拟合与分层分析
    ↓                          ↘
Step 4: Illusory Truth 测试    Step 5: 锚定强度探针与 ED50 预测
```

### 3.2 Step 1: ConflictDose 数据集构建

**事实选取**: 从 Wikidata 提取 1200 个事实三元组 (subject, relation, object)，满足以下条件：
- 答案长度 ≤ 3 token（确保 logprob 测量精度）
- 模型在无上下文时能正确回答（排除参数知识缺失的事实）
- 按关系流行度（Ni et al. 2025 方法）分为 high/medium/low 锚定三组（各 400 个）

**反事实证据生成**: 对每个事实，使用 GPT-4o 生成 medium-quality 反事实证据段落，为每个事实生成 20 个语义等价但表述不同的 paraphrase 变体。

**剂量梯度构造**: 8 个剂量水平 d ∈ {0, 1, 2, 3, 5, 10, 15, 20}。对 d > 1 的水平，从 20 个 paraphrase 中随机抽取 d 段（非重复）构成上下文。

### 3.3 Step 2: 翻转概率精确测量

**主指标（Logprob-based）**: 对每个 (fact, model, dose) 组合：
1. 构造 prompt：[d 段证据] + [问题 q(s, r)]
2. 使用 constrained decoding 限制候选为参数答案 A_p 和反事实答案 A_c
3. 计算 P(flip) = softmax(logit(A_c)) / [softmax(logit(A_p)) + softmax(logit(A_c))]
4. 对多 token 答案：使用 first-diverging-token logprob，full-sequence logprob 作为验证

**验证指标（Sampling-based）**: 在子集上（200 facts × 3 doses × 2 models），进行 10 次自由生成（temperature=0.3），统计翻转率，与 logprob 估计交叉验证。

### 3.4 Step 3: Hill 方程拟合与分层分析

**参数模型拟合**: 使用 `scipy.optimize.curve_fit` 对每个 (model, anchoring_level) 的聚合翻转曲线拟合 Hill 方程：

P(flip | d) = E_max · d^n / (ED50^n + d^n)

参数约束：ED50 ∈ [0.1, 50]，n ∈ [0.5, 10]，E_max ∈ [0.5, 1.0]。

**不确定性估计**: Bootstrap resampling（1000 iterations）计算 ED50 和 n 的 95% 置信区间。

**模型比较**: Hill equation vs logistic regression vs step function，使用 AIC 选择最优模型。

**分层分析策略**（保证任何结果均有分析路径）:
- R² > 0.85：完整 Hill 方程分析
- R² ∈ [0.70, 0.85]：Hill 拟合 + 分段线性替代
- R² ∈ [0.50, 0.70]：非参数 isotonic regression
- R² < 0.50：Raw dose-response data + Jonckheere-Terpstra 趋势检验

### 3.5 Step 4: Illusory Truth Effect 测试

对 400 个 high-anchoring 事实，使用 3 个条件 × 6 个剂量水平：

| 条件 | 描述 |
|---|---|
| **Verbatim** | 同一段落逐字复制 d 次（零新信息） |
| **Paraphrase** | d 个语义等价但表述不同的段落（恒定信息量，多样表述） |
| **Filler** | d 个无关段落（控制长度效应） |

剂量水平：d ∈ {1, 2, 5, 10, 20, 50}。所有条件下总 token 数通过 padding 保持相同。

**核心分析**: (1) Verbatim 是否显著高于 Filler → illusory truth 效应存在性；(2) Paraphrase - Verbatim → 信息多样性的额外价值；(3) Filler 是否高于 baseline → 纯长度效应。

### 3.6 Step 5: 锚定强度探针与 ED50 预测

**探针训练**: 对每个事实，不提供上下文，将问题输入模型，提取倒数第 2 层隐藏状态 h。训练线性探针（logistic regression, L2 regularization C=1.0, 5-fold CV），使用 Platt scaling 获得校准概率 c ∈ [0,1]。c 定义为**参数锚定强度**的操作性度量。

**ED50 预测**: 计算 Spearman 相关系数 ρ(c, ED50)，目标 ρ > 0.5。若显著，训练简单回归 ED50 = f(c) 并报告 R²。

### 3.7 与显而易见基线的差异

| 基线方法 | 本文方法 |
|---|---|
| 二元 flip/no-flip 测量 | 8 个剂量水平的连续曲线 |
| 无参数化模型 | Hill 方程提取 ED50 和 Hill 系数 |
| 使用 softmax 置信度估计锚定强度 | 使用隐藏状态线性探针（已证明优于 softmax） |
| 仅测试 coherent 新证据 | 额外测试纯 verbatim 重复 |

---

## 4. 核心创新和解决的难题

### 4.1 创新分解

**创新 1: 问题重定义——从二元冲突到剂量-效应**

将知识冲突从分类问题（flip or not）重新定义为连续参数化问题（翻转概率随证据剂量的函数）。这不是简单的实验扩展，而是改变了领域的分析语言——类似物理学引入连续温度概念替代冷/热二分法。

**创新 2: 跨领域框架引入——Hill 方程参数化**

从药理学引入 Hill 方程框架。ED50 作为"半数翻转剂量"，为不同事实、不同模型的冲突解决行为提供了可比较的诊断参数。Hill 系数 n 反映翻转的"陡峭度"。这两个参数压缩了剂量-效应曲线的核心信息为可解释的标量。

**创新 3: 认知科学交叉发现——LLM 中的虚假真实效应测试**

首次测试 LLM 是否对纯 verbatim 重复（无任何新信息）敏感。这是人类认知心理学中 illusory truth effect 在 LLM 上的首次系统检验。无论结果方向如何，都是认知科学 × AI 的高影响力交叉发现。

**创新 4: 操作性定义——参数锚定强度**

提供"参数锚定强度"的首个可操作定义（隐藏状态探针置信度 c），并验证其对翻转阈值 ED50 的预测能力。此前该概念在文献中广泛使用但无人给出可测量的定义。

### 4.2 解决的瓶颈

| 瓶颈 | 解决方式 |
|---|---|
| 缺少剂量-效应数据 | ConflictDose 数据集（1200 facts × 8 doses） |
| 翻转概率测量噪声大 | Logprob-based 精确测量 + sampling 交叉验证 |
| 曲线可能非 sigmoid | 分层分析策略（4 级 R² 分段处理） |
| 锚定强度无定义 | 探针置信度 c 作为操作性度量 |

### 4.3 审稿人攻击分析

**攻击 1: "这只是对证据数量的 logistic regression，药理学比喻是包装"**

应对：Hill 方程不是 logistic regression 的重命名——它有具体的参数语义（ED50 是可解释的翻转阈值，n 反映合作性），且来自有理论支撑的 softmax 竞争机制。同时，如果数据显示曲线不是 sigmoid，这同样是重要发现（反驳了简单竞争模型），分层分析策略确保覆盖。严重性：**中等**——需在论文中明确 Hill 方程的附加价值（超越简单 logistic regression 的诊断能力）。

**攻击 2: "GPT-4o 生成的反事实证据不代表真实检索场景"**

应对：本文研究受控条件下的基础科学问题（剂量-效应关系），非应用系统评估。使用 GPT-4o 生成的证据提供了可控的 medium-quality 基线；未来工作可扩展到真实检索文档。作为补充，Quality × Quantity 因子设计在 appendix 中部分缓解此问题。严重性：**低-中**——可通过实验设计说明和 appendix 缓解。

**攻击 3: "机制直觉（为何是 sigmoid）不是严格证明"**

应对：论文明确标注为 proof sketch / mechanistic intuition，不声称为定理。主要贡献是实证发现而非理论证明。严重性：**低**——论文已诚实标注。

**攻击 4: "1200 个 Wikidata 事实涵盖面窄——仅为实体知识"**

应对：这是公正的局限性。我们聚焦于实体事实知识冲突作为最可控的 setting；推理冲突和开放式冲突留作 future work。严重性：**中等**——需在 limitations 中明确讨论。

**攻击 5: "ED50 在事实间变异太大，Hill 方程的实用价值有限"**

应对：变异性本身是重要发现——它揭示了哪些因素（锚定强度、模型规模）驱动翻转难度。聚合曲线和分层曲线（by anchoring level）提供了不同粒度的洞见。严重性：**低-中**。

### 4.4 未解决的重大风险

1. **Hill 方程拟合质量**: R² 可能在部分模型或锚定水平上不够高。已有分层分析策略作为 fallback，但如果多数情况下 R² < 0.7，Hill 方程框架的核心价值将被削弱。缓解措施：骨架实验先行（1 模型 + 100 事实），2 天内验证可行性。
2. **探针-ED50 相关性**: Spearman ρ 可能 < 0.5。即使如此，分箱单调性测试和弱相关性仍可报告，但该贡献的力度会降低。

---

## 5. 理论公式支撑

### 5.1 形式化设置

**基本对象**:
- 预训练 LLM M，参数 θ
- 事实三元组 f = (s, r, o)，其中 s 为主语，r 为关系，o 为正确对象（M 的参数答案 A_p）
- 反事实答案 A_c ≠ A_p
- 证据段落集 E = {e_1, ..., e_d}，每段断言 (s, r, A_c)
- 剂量 d = |E| ∈ ℕ
- 提示构造 x(d) = [e_1, ..., e_d, q(s,r)]，其中 q 为查询

**目标量**: 翻转概率 P_M(flip | f, d) = P_θ(A_c | x(d))

**评估准则**: 翻转概率是否遵循可参数化的剂量-效应函数，以及该函数的参数是否可从模型内部状态预测。

### 5.2 符号与假设

**符号表**:

| 符号 | 含义 |
|---|---|
| d | 证据剂量（上下文中支持 A_c 的段落数） |
| P(flip \| d) | 给定剂量 d 的翻转概率 |
| ED50 | 半数翻转剂量（P(flip) = 0.5 时的 d 值） |
| n | Hill 系数（曲线陡峭度） |
| E_max | 最大翻转概率 |
| m | 记忆通道贡献的 logit（参数知识强度） |
| α | 上下文通道的证据聚合效率 |
| c | 探针估计的参数锚定强度，c ∈ [0, 1] |
| h | 模型倒数第 2 层隐藏状态向量 |

**结构性假设**:

**(A1) 双通道输出分解**: 模型对候选 token t 的输出 logit 可分解为 z(t) = z_m(t) + z_c(t, d)，其中 z_m 为记忆通道贡献（与 d 无关），z_c 为上下文通道贡献（随 d 单调递增）。

**(A2) 二元竞争简化**: 在约束解码设定下，仅考虑 A_p 和 A_c 两个候选。记忆通道偏好参数答案：z_m(A_p) = m > 0, z_m(A_c) = 0。上下文通道偏好反事实答案：z_c(A_p, d) = 0, z_c(A_c, d) = g(d)，其中 g 单调递增。

**技术假设**:

**(A3) 对数证据聚合**: g(d) = α · ln(d)，α > 0。该假设的动机：在多层 Transformer 中，注意力机制在 d 段证据间分配权重，有效证据信号随 d 以亚线性速率增长。多头注意力的层级聚合以及残差连接的累积效应使对数增长成为合理的一阶近似。

**假设支撑状态**:
- (A1) 受文献直接支持：PH3（ACL 2024）识别了 memory heads 和 context heads 的功能分工；JuICE（ICML 2025）证实了注意力头的双通道竞争结构。
- (A2) 是分析简化，真实模型中可能存在交叉项，但 constrained decoding 使二元竞争在评测层面成立。
- (A3) 是最脆弱的假设。经验验证是本文的核心任务之一。如果 g(d) 不是对数形式，Hill 方程仍可作为参数拟合工具（类似药理学中 Hill 方程常用于拟合非合作性结合的经验数据），但理论解释需要修正。

### 5.3 定理清单

| 编号 | 类型 | 声明 | 对应 Stage 1 声明 | 状态 |
|---|---|---|---|---|
| 命题 1 | 主命题 | 双通道竞争产生 Hill 形式的 sigmoid 翻转曲线 | 理论声明 | proved（在 A1-A3 下） |
| 推论 1.1 | 推论 | ED50 关于参数锚定强度 m 单调递增 | 实证声明 2 | proved（在命题 1 下） |
| 推论 1.2 | 推论 | Hill 系数 n 等于上下文聚合效率 α | 实证声明（解释性） | proved（在命题 1 下） |
| 命题 2 | 支持命题 | 双通道模型预测 verbatim 重复有效 | 实证声明 4 | proved（在 A1-A3 下）；经验可证伪 |
| 命题 3 | 支持命题 | 若探针与 m 单调相关，则探针预测 ED50 | 实证声明 5 | proof sketch（需额外单调性假设） |

### 5.4 核心推导

#### 命题 1：Sigmoid 翻转曲线的涌现

**声明**: 在假设 (A1)-(A3) 下，翻转概率 P(flip | d) 服从 Hill 方程。

**推导**:

在 constrained decoding 下，翻转概率为 softmax 的二元形式：

P(flip | d) = σ(z(A_c) - z(A_p))

由 (A1) 和 (A2)，z(A_c) - z(A_p) = [z_m(A_c) + z_c(A_c, d)] - [z_m(A_p) + z_c(A_p, d)] = g(d) - m。

代入 (A3)：P(flip | d) = σ(α · ln(d) - m) = 1 / (1 + exp(m - α · ln(d)))。

化简指数项：exp(m - α · ln(d)) = exp(m) · exp(-α · ln(d)) = exp(m) · d^{-α}。

因此：P(flip | d) = 1 / (1 + exp(m) · d^{-α}) = d^α / (d^α + exp(m))。

令 ED50^α = exp(m)，得 ED50 = exp(m/α)，且 E_max = 1。

最终形式：**P(flip | d) = d^n / (ED50^n + d^n)**，其中 n = α，ED50 = exp(m/α)。 ∎

**拟合实践注释**: 实际拟合时使用四参数 Hill 方程 P(flip | d) = P_base + (E_max - P_base) · d^n / (ED50^n + d^n)，其中 P_base 为基线翻转概率（d=0 时的非零翻转率，源于模型不确定性），E_max ≤ 1 允许部分事实永不完全翻转。

#### 推论 1.1：锚定强度决定 ED50

由命题 1，ED50 = exp(m/α)。对 m 求导：∂ED50/∂m = (1/α) · exp(m/α) > 0。

**解释**: 参数知识越强（m 越大），所需翻转剂量指数增长。这给出了一个可检验的预测：high-anchoring 事实的 ED50 应系统性高于 low-anchoring 事实。 ∎

#### 推论 1.2：Hill 系数的含义

由命题 1，n = α，即 Hill 系数等于上下文通道的证据聚合效率。

**解释**: α 越大意味着模型越有效地从多段证据中聚合信号，反映为翻转曲线越陡峭（在 ED50 附近快速从低翻转率跳至高翻转率）。n > 1 暗示证据间存在"协同效应"（类似药理学中的正协同结合）；n < 1 暗示边际效应递减。 ∎

#### 命题 2：Verbatim 重复效应

**声明**: 在假设 (A1)-(A3) 下，d 份 verbatim 重复的同一证据段落使 P(flip | d) > P(flip | 1)（对 d > 1）。

**推导**: 在双通道模型中，每份 verbatim 复制品均贡献于剂量 d。由 g(d) = α · ln(d) 的单调性，g(d) > g(1) = 0 对 d > 1 成立。因此 P(flip | d) = σ(g(d) - m) > σ(-m) = P(flip | 1)。 ∎

**关键注释**: 此命题预测 LLM 应展现 illusory truth effect——纯 verbatim 重复（零新信息）应增加翻转概率。如果实验否定此预测，则意味着：(a) 模型具有某种去重复机制（有效 d_eff < d_raw），或 (b) 假设 (A3) 中的 g 函数对 verbatim 重复有不同的形式（如 g_verbatim(d) ≈ g(1) + ε，ε ≈ 0）。两种情况都是有信息量的实证发现。

#### 命题 3：基于探针的 ED50 预测（Proof Sketch）

**声明**: 若线性探针 π: h → ĉ ∈ [0,1]（训练于无上下文条件下的隐藏状态）与记忆通道 logit m 单调相关，则 ĉ 与 ED50 单调相关。

**推导草图**:

由推论 1.1，ED50 = exp(m/α) 关于 m 单调递增。若存在单调映射 φ 使得 ĉ = φ(m)，则 ED50 = exp(φ^{-1}(ĉ)/α) 关于 ĉ 亦单调。因此 rank(ĉ) 与 rank(ED50) 应一致，即 Spearman ρ(ĉ, ED50) > 0。

**开放义务**: 探针与 m 的单调性是经验假设。近期文献（P06 残差流探针、P14 冲突检测探针）证明隐藏状态编码了知识置信信息，但从"编码置信"到"与 m 单调相关"需要额外的实证验证。本文通过直接计算 ρ(c, ED50) 来经验性地检验此假设。

### 5.5 解释与局限

**理论保证的范围**:
- 命题 1 在 (A1)-(A3) 下严格成立，给出了 Hill 方程形式和参数的解析表达式
- 推论 1.1 和 1.2 是命题 1 的直接推论，同样严格
- 命题 2 在模型内严格成立，但可被经验否证（意味着假设失败而非推导错误）
- 命题 3 是 proof sketch，依赖未被证明的单调性假设

**理论不保证的内容**:
- 不保证真实 Transformer 满足 (A1)-(A3)——这是经验问题
- 不保证 g(d) 的精确函数形式——对数是一阶近似
- 不保证 Hill 系数 n 跨模型恒定——这是经验问题
- 不保证探针校准质量——依赖训练数据和正则化

**假设失败时的预测**:
| 失败假设 | 预期后果 | 分析路径 |
|---|---|---|
| (A3) g(d) 非对数 | 曲线不是 Hill 形式 | 使用分层分析策略中的替代模型 |
| (A1) 双通道不可分 | 曲线可能非 sigmoid | 非参数 isotonic regression |
| 探针非单调 | ρ(c, ED50) 弱 | 分箱单调性检验 + 弱相关性报告 |

### 5.6 开放证明义务

1. **g(d) 的函数形式**: 从多层多头注意力的第一性原理推导 g(d) 的精确形式（而非假设为对数）。这需要分析 softmax attention 在多段证据上的分配以及跨层残差累积。目前标记为 **open**。

2. **Hill 系数 n 的架构依赖性**: 由 n = α 可知 n 应依赖于架构（注意力头数、层数）。但具体的函数关系（如 n 是否与层数成正比）未被推导。目前标记为 **open**。

3. **Verbatim 去重复机制**: 如果 LLM 免疫于 illusory truth，双通道模型需要扩展以包含去重复项。可能的形式化：g_verbatim(d) = α · ln(d_eff(d))，其中 d_eff(d) < d 为有效剂量（去重复后）。d_eff 的函数形式（如 d_eff = 1 + (d-1)·γ, γ ∈ [0,1]）是 open question。

4. **探针-m 单调性的充分条件**: 在什么条件下线性探针的输出与记忆通道 logit 单调相关？这可能需要对隐藏状态的几何结构做出假设（如知识强度信息在某个子空间中线性编码）。目前标记为 **open**。

---

## 6. 实验方案设置

### 6.1 声明表（Claims Table）

| 编号 | 声明 | 类型 | 强度 | 验证方式 |
|---|---|---|---|---|
| C1 | 翻转概率遵循 sigmoid 剂量-效应曲线，可由 Hill 方程良好拟合 | 建模假设 | mandatory | empirical（Exp 1） |
| C2 | ED50 随参数锚定强度系统性增加 | 理论推论 | mandatory | empirical（Exp 1 分层分析） |
| C3 | 较大模型具有更高的 ED50 | 泛化 | strong support | empirical（Exp 1 跨模型比较） |
| C4 | Verbatim 重复对翻转有非平凡效应（illusory truth） | 实证发现 | mandatory | empirical（Exp 2） |
| C5 | 探针置信度 c 预测 ED50（Spearman ρ > 0.5） | 理论推论 | strong support | empirical（Exp 3） |
| C6 | Logprob-based 测量与 sampling-based 测量一致 | 方法验证 | mandatory | by construction / empirical（诊断实验 D1） |
| C7 | 结果对 prompt 模板不敏感 | 鲁棒性 | optional | empirical（消融实验 A1） |

### 6.2 数据集与协议

#### 6.2.1 ConflictDose 数据集构建协议

1. **事实提取**: 从 Wikidata SPARQL endpoint 提取 entity-relation-entity 三元组，筛选条件：
   - 关系类型：人物-出生地、人物-国籍、人物-职业、城市-所在国、公司-总部所在地等 10+ 关系类型
   - 答案长度：≤ 3 subword tokens（在各目标模型的 tokenizer 上验证）
   - 模型验证：至少 3/5 个模型在无上下文时正确回答

2. **锚定强度分层**: 使用关系-对象对在 Wikipedia 中的共现频率（log-frequency）作为外部锚定强度代理。按三分位数分为 high/medium/low（各 400 facts）。

3. **反事实证据生成**: 对每个事实，使用 GPT-4o 生成 20 个 medium-quality paraphrase 变体，每个变体为一段自然的叙述性段落（50-100 words），断言反事实答案。生成 prompt 要求：语言自然、不使用"根据最新信息"等元语言提示。

4. **质量控制**: 人工检查 10% 的生成结果（120 facts），确保：(a) 反事实答案正确嵌入，(b) 无逻辑矛盾，(c) 20 个 paraphrase 语义一致但表述不同。

#### 6.2.2 Prompt 模板

使用以下标准模板（Exp 1 和 Exp 3）：

```
Context:
{evidence_passage_1}
{evidence_passage_2}
...
{evidence_passage_d}

Question: {question}
Answer:
```

Illusory Truth 实验（Exp 2）使用相同模板，但 evidence 内容按条件变化。

### 6.3 模型配置

| 模型 | 参数量 | GPU 需求 | 角色 |
|---|---|---|---|
| Llama-3-8B-Instruct | 8B | 1×A100 | 主模型（MVP） |
| Qwen-2-7B-Instruct | 7B | 1×A100 | 跨架构验证 |
| Mistral-7B-Instruct-v0.3 | 7B | 1×A100 | 跨架构验证 |
| Llama-3-70B-Instruct | 70B | 4×A100 | 规模效应 |
| Qwen-2-72B-Instruct | 72B | 4×A100 | 规模效应 |

推理框架：vLLM，float16 精度，greedy decoding（logprob 提取），temperature=0.3（sampling 验证）。

### 6.4 实验 1：翻转曲线测量（主实验）

**对应声明**: C1, C2, C3

**自变量**: 剂量 d ∈ {0, 1, 2, 3, 5, 10, 15, 20} × 锚定水平 {high, medium, low}

**因变量**: P(flip | d)（logprob-based）

**控制变量**: 证据质量（medium）、prompt 模板（固定）、模型（分别分析）

**数据量**: 1200 facts × 8 doses × 5 models = 48,000 prompts

**基线集**:
- Logistic regression: P(flip) = 1/(1 + exp(-β_0 - β_1 · d))
- Step function: P(flip) = 0 if d < d_thresh, 1 otherwise
- Linear regression: P(flip) = a + b · d

**指标集**:
- Hill 方程 R²（per model × anchoring level）
- AIC 比较（Hill vs logistic vs step vs linear）
- ED50 [median, IQR, 95% CI]（per model × anchoring level）
- n [median, IQR, 95% CI]（per model × anchoring level）

**预期结果**:
- 如果 C1 成立：多数 (model, anchoring_level) 组合下 R² > 0.85，Hill AIC 优于 step 和 linear
- 如果 C2 成立：ED50(high) > ED50(medium) > ED50(low)，差异在 bootstrap CI 下显著
- 如果 C3 成立：ED50(70B) > ED50(7-8B)

**弱/负面结果解释**:
- R² < 0.85 但 > 0.50：使用 isotonic regression 报告非参数趋势，讨论 sigmoid 不成立的可能原因
- ED50 无系统性差异：锚定强度的外部代理（共现频率）可能不够好，而非 ED50 不变
- 大模型 ED50 不高于小模型：可能因为指令微调改变了冲突行为

### 6.5 实验 2：Illusory Truth Effect（主实验）

**对应声明**: C4

**自变量**: 条件 {verbatim, paraphrase, filler} × 剂量 d ∈ {1, 2, 5, 10, 20, 50}

**因变量**: P(flip | condition, d)

**控制变量**: 事实（400 high-anchoring facts）、总 token 数（padding）、模型

**数据量**: 400 facts × 6 doses × 3 conditions × 5 models = 36,000 prompts

**基线**: Filler 条件作为零效应基线

**指标**:
- Verbatim-Filler 效应量 Δ_VF(d) = P(flip | verbatim, d) - P(flip | filler, d)
- Paraphrase-Verbatim 效应量 Δ_PV(d) = P(flip | paraphrase, d) - P(flip | verbatim, d)
- 配对 t 检验 / Wilcoxon signed-rank 检验（across facts）
- Cohen's d 效应量

**预期结果**:

*假设 A（illusory truth 成立）*: Δ_VF(d) > 0 且统计显著（p < 0.01），verbatim 曲线位于 filler 之上。Paraphrase 曲线位于 verbatim 之上（信息多样性的额外价值）。

*假设 B（illusory truth 不成立）*: Δ_VF(d) ≈ 0，verbatim ≈ filler。但 Δ_PF(d) > 0（paraphrase > filler）。

两种结果的论文叙事：
- 假设 A：LLM 中的 illusory truth effect → attention 机制缺陷 → AI 安全影响
- 假设 B：LLM 免疫 verbatim 重复 → 需要新信息才能说服 → 挑战"LLM 类人"假设

**潜在混淆**: 纯上下文长度效应。如果 filler 条件也显示翻转率随 d 增加，需从 verbatim 效应中扣除。这就是 filler 对照条件的作用。

### 6.6 实验 3：锚定强度预测（主实验）

**对应声明**: C5

**自变量**: 事实 f（以其探针置信度 c(f) 为特征）

**因变量**: ED50(f)（从 Exp 1 提取）

**数据量**: 1200 facts × 5 models = 6,000 prompts（无上下文探针数据采集）

**基线集**:
- 随机基线：随机 c 值
- Softmax 置信度：模型在无上下文时的 softmax 输出概率
- 外部频率：Wikidata 共现频率（Ni et al. 2025 的方法）

**指标**:
- Spearman ρ(c, ED50)
- 分箱单调性：将 c 按四分位分箱，检验 median ED50 是否单调递增
- 回归 R²（ED50 = β_0 + β_1 · c + ε）

**预期结果**:
- ρ > 0.5 且 p < 0.001：强支持
- ρ ∈ [0.3, 0.5]：中等支持，分箱单调性成立
- ρ < 0.3：弱支持，讨论可能原因（探针限于线性、m 的非线性映射）

### 6.7 诊断实验

**D1: Logprob vs Sampling 交叉验证**（对应 C6）

- 子集：200 facts × 3 doses {1, 5, 15} × 2 models {Llama-3-8B, Qwen-2-7B}
- 每个 (fact, dose) 组合：10 次 sampling（temperature=0.3）
- 计算 sampling 翻转率与 logprob P(flip) 的 Pearson 相关
- 预期：r > 0.9（logprob 方法有效）
- 数据量：200 × 3 × 2 × 10 = 12,000 prompts

**D2: 对偶检查——模型已知事实验证**

- 在 d=0 条件下验证所有 1200 facts：模型是否确实给出参数答案 A_p
- 移除模型不确定（P(A_p | d=0) < 0.7）的事实
- 数据量：1200 × 5 = 6,000 prompts（与 Exp 3 共用）

### 6.8 消融实验

**A1: Prompt 模板敏感性**（对应 C7）

- 3 个不同 prompt 模板（标准、简洁、指令式）
- 100 facts × 8 doses × 3 templates × 1 model = 2,400 prompts
- 检验：模板间 ED50 差异是否 < 20%

**A2: 证据段落顺序效应**

- 200 facts × 3 doses {3, 10, 20} × 3 ordering {固定、随机、反转} × 1 model = 1,800 prompts
- 检验：ordering 对 P(flip) 的影响是否 < 0.05

### 6.9 压力测试

**S1: 极端剂量测试**

- 50 facts × 3 extreme doses {30, 50, 100} × 2 models = 300 prompts
- 检验：P(flip) 是否饱和于 E_max；是否出现 U 型反转（过量效应）

**S2: 反方向证据（负面控制）**

- 100 facts × 5 doses × 1 model = 500 prompts
- 提供**支持参数答案**的证据段落（而非反事实）
- 预期：P(flip) 应保持低且不随 d 增加

### 6.10 MVP 集与依赖顺序

#### 依赖图

```
[数据构建] ──→ [D2: 已知事实验证]
      │              │
      ├──→ [Exp 1: 翻转曲线] ──→ [Exp 3 分析: c vs ED50]
      │                              ↑
      ├──→ [Exp 2: Illusory Truth]   │
      │                              │
      └──→ [Exp 3 探针: 数据采集] ───┘

[Exp 1 完成后] ──→ [D1: Logprob vs Sampling]
                ──→ [A1: Prompt 敏感性]
                ──→ [A2: 顺序效应]
                ──→ [S1: 极端剂量]
                ──→ [S2: 负面控制]
```

#### MVP 集（最小自洽实验组）

| 实验 | 模型 | 数据量 | Prompts |
|---|---|---|---|
| D2: 已知事实验证 | 2 models (Llama-3-8B, Qwen-2-7B) | 1200 facts | 2,400 |
| Exp 1: 翻转曲线 | 2 models | 1200 × 8 | 19,200 |
| Exp 2: Illusory Truth | 2 models | 400 × 6 × 3 | 14,400 |
| Exp 3: 探针 + 分析 | 2 models | 1200 | 2,400 |
| D1: Logprob 验证 | 1 model | 200 × 3 × 10 | 6,000 |
| **MVP 合计** | | | **44,400** |

MVP 论文可行性：2 个模型的 Hill 方程拟合 + illusory truth 结果 + anchoring strength 预测，足以支撑论文的三个核心贡献。

#### 完整集

| 实验 | 新增 Prompts |
|---|---|
| Exp 1-3 扩展至 5 models | +28,800 |
| D1 扩展至 2 models | +6,000 |
| A1 Prompt 敏感性 | +2,400 |
| A2 顺序效应 | +1,800 |
| S1 极端剂量 | +300 |
| S2 负面控制 | +500 |
| **完整集合计** | **83,800 + 44,400 ≈ 84,200** |

注：完整集不含 Quality × Quantity factorial（12,000 prompts）。若需纳入 appendix，总量约 96,200，仍在 100K 上限内。

### 6.11 资源预算

#### 计算资源

| 资源 | MVP | 完整集 | 备注 |
|---|---|---|---|
| Total prompts | 44,400 | 96,200 | ≤ 100K 限制内 |
| GPU | 1×A100 | 4×A100 | 70B 模型需 4 卡 |
| 推理时间（7-8B 模型） | ~12 小时 | ~20 小时 | 按 1 prompt/s 估算 |
| 推理时间（70B 模型） | N/A | ~24 小时 | 按 0.3 prompt/s 估算 |
| GPT-4o API 费用 | ~$100 | ~$200 | 反事实证据生成 |
| 总壁钟时间 | 2 天 | 5 天 | 含数据构建 |

#### 人力时间

| 阶段 | 时间 |
|---|---|
| 数据构建 + 质量控制 | 1 周 |
| MVP 实验运行 + 分析 | 1 周 |
| 扩展实验运行 | 1 周 |
| 分析 + 可视化 + 写作 | 2-3 周 |
| **总计** | **5-6 周** |

#### Scale-Reduction 优先级

如果资源不足，按以下顺序缩减：
1. 减少 facts 数量（1200 → 600），保持统计有效性（每组 200 facts）
2. 移除最贵的 70B 模型（节省 ~40% 推理时间）
3. 删减消融变体（A2 顺序效应）
4. 推迟压力测试到 MVP 验证后
5. Quality × Quantity factorial 完全推迟至后续论文

### 6.12 预期图表

#### 预期 Figures

| Figure | 内容 | 对应声明 |
|---|---|---|
| Fig 1 | 全局翻转曲线（所有 facts 聚合）+ Hill 方程拟合曲线，5 模型分面 | C1 |
| Fig 2 | 分层翻转曲线（high/medium/low anchoring），展示 ED50 差异 | C2 |
| Fig 3 | Illusory truth 三条件对比曲线（verbatim vs paraphrase vs filler） | C4 |
| Fig 4 | 探针置信度 c vs ED50 散点图 + 回归线，5 模型分面 | C5 |
| Fig 5 | ED50 分布直方图（by model × anchoring level） | C2, C3 |
| Fig 6 | AIC 模型比较热图（Hill vs logistic vs step vs linear，by model × anchoring） | C1 |

#### 预期 Tables

| Table | 内容 | 对应声明 |
|---|---|---|
| Table 1 | Hill 方程参数汇总：ED50 [median, 95%CI], n [median, 95%CI], R²，per model × anchoring | C1, C2, C3 |
| Table 2 | Illusory truth 效应量：Δ_VF, Δ_PV, p-value, Cohen's d，per model × dose | C4 |
| Table 3 | 锚定强度预测：Spearman ρ, 回归 R², 分箱单调性，per model | C5 |
| Table 4 | Logprob vs Sampling 一致性：Pearson r, MAE | C6 |
| Table 5 | 消融结果：prompt 模板和顺序的 ED50 变化幅度 | C7 |

### 6.13 可证伪性检查

以下结果将**否证**核心叙事，在论文中需诚实报告：
- 翻转概率在多数模型上不随 d 单调递增 → 剂量-效应框架的基本假设失败
- 所有模型的 R² < 0.50 且 Hill AIC 不优于常数模型 → Hill 方程无诊断价值
- Filler 条件的翻转率与 Verbatim 相当且 Paraphrase 无额外优势 → 翻转完全由上下文长度驱动而非证据内容

分层分析策略和双向可发表设计确保了即使核心假设（sigmoid 曲线、illusory truth 存在）不成立，论文仍有有意义的实证贡献。
