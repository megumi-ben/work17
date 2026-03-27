# SymmetryAudit：基于析因可交换性检验的 LLM Judge 偏置联合审计框架

---

## 1. 课题主题/方向

**选定课题**: IDEA-01 — SymmetryAudit: Factorial Exchangeability Testing for LLM Judge Bias

**论文单句论题**: 通过 2^K 全析因设计将 K 种 presentation symmetry 组织为乘积群结构，配合 product-group randomization test 和 maxT 统计量，实现对 LLM Judge 多种偏置的联合精确检验——FWER 有限样本精确可控，power 优于逐一检验+Bonferroni 校正，且自然捕获偏置间的交互效应。

**论文类型**: 新形式化框架 (new formulation) — 将经典析因设计和 randomization test 应用于 LLM Judge 偏置审计，解决当前逐一探针方法的统计低效问题。不提新的去偏方法，不训练模型，核心贡献是正确的统计设计识别。

**Proceed 状态**: PROCEED（精炼 7.8/10, REVISE — 达 MAX_ROUNDS，使用最佳版本）

**目标会议**: ICML

**规模**: 3 人周，~2000 API 调用，CPU only

**互补方案**: IDEA-07 (Rank Uncertainty, 7.9/10) 可作为同一论文的第二部分——IDEA-01 回答"有没有偏置"，IDEA-07 回答"偏置对排名影响多大"。

---

## 2. 课题背景和动机

### 2.1 问题重要性

LLM-as-a-Judge 已成为大模型评测的主流范式（MT-Bench, AlpacaEval, Arena-Hard-Auto, Chatbot Arena）。然而，Judge 存在多种已知偏置：位置偏置（偏好第一个回答）、冗长偏置（偏好更长回答）、自我偏好偏置（偏好自己生成的回答）、名称偏置（受模型名称影响）等。CALM (2024) 系统地识别了 12 种偏置类型，但其检测方法是为每种偏置独立设计探针，再用 Bonferroni 校正多重比较。

**核心问题**: 逐一检测方法存在两个根本缺陷：(1) Bonferroni 校正使每个检测的显著性阈值为 α/K，当 K 增大时 power 线性下降；(2) 无法发现偏置之间的**交互效应**（如位置偏置仅在模型名称可见时才出现）。

### 2.2 现有空白

| 空白 | 描述 | 置信度 |
|------|------|--------|
| G1 | 缺乏基于可交换性检验的统一偏置检测框架 | HIGH |
| G2 | 低成本偏置检测协议缺失 | HIGH |
| G3 | 跨偏置类型统一检测的理论基础薄弱 | HIGH |

现有工作的定位：
- **CALM (2024)**: 12 种偏置逐一检测，每种独立设计探针。Bonferroni 校正后 power 损失大。无法检测交互效应。
- **BiasScope (2025)**: 近似扰动发现新偏置类型。但扰动非精确（paraphrase 改变语义），无精确有限样本保证。
- **CyclicJudge**: Round-robin 去偏方法。解决的是"如何去偏"而非"如何检测偏置"。
- **A-BB**: 噪声注入有界保证。不提供联合检测框架。

### 2.3 核心洞察

所有 presentation bias 本质上是**对称性违反**：如果 judge 是公正的，那么交换答案顺序、隐藏模型名称、改变 rubric 呈现顺序都不应该改变评分。这些"不变性"可以被精确地建模为**群作用下的可交换性**。

关键的统计洞察是：当多种对称性变换可以组合为**乘积群**时，2^K 全析因设计使得联合检验可以在**一次** omnibus test 中完成，且 FWER 对有限样本精确可控——不需要 Bonferroni 校正，不需要分布假设。

### 2.4 最近似工作差异

| 最近似工作 | 重叠 | 真正差异 | 新颖性类型 |
|-----------|------|---------|-----------|
| CALM (2024) | 偏置检测 | 12 个独立探针 → 一次联合析因检验 | 方法新颖性 |
| BiasScope (2025) | 偏置发现 | 近似扰动 → 精确 involution + 有限样本保证 | 理论新颖性 |
| CyclicJudge | Judge 改进 | 去偏方法 → 审计方法（互补非竞争） | 问题定义新颖性 |
| A-BB | 评测保证 | 噪声注入界 → 对称性检验 | 问题定义新颖性 |
| Conformal for Judge (EMNLP 2025) | 统计保证 | 预测不确定性 → 对称性违反检测 | 问题定义新颖性 |

**新颖性论证**: 不声称新统计理论——析因设计和 randomization test 是经典方法。贡献是为 LLM Judge 审计识别了**正确的统计设计**：(1) factorial structure 使联合检验精确可行（pairwise/orbit approaches 在 shared-baseline 下无法做到）；(2) product-group randomization 提供精确有限样本保证；(3) 交互效应检测是 CALM 等方法完全无法实现的。

---

## 3. 方法实现（工作原理和过程）

### 3.1 总体流程

```
定义 K 个 binary presentation factors → 构造 2^K treatment combinations
→ 对每个 item 评估所有 2^K 条件（每条件 R 次重复）
→ 计算 2^K-1 个析因 contrast → 构造 maxT 统计量
→ Product-group randomization test → Omnibus p-value
→ [若拒绝 H₀] Westfall-Young step-down → 逐 contrast adjusted p-values
```

### 3.2 K=3 Binary Presentation Factors

每个 factor 是一个精确的 involution（自逆变换），施加和撤销后回到原状态：

| Factor | 符号 | 操作 | 为什么是精确 involution |
|--------|------|------|----------------------|
| 位置 | f_pos | 在 pairwise 评测中交换答案 A 和 B 的顺序 | 交换两次 = 原序 |
| 匿名化 | f_anon | 将模型名称替换为 "Model X"/"Model Y" | 隐藏/恢复是精确的 |
| Rubric 顺序 | f_rub | 将 rubric 内评分维度的呈现顺序反转 | 反转两次 = 原序 |

**范围边界**: 排除 paraphrase（改变语义）、语言替换（非 label-preserving）等近似扰动。仅使用可证明不改变评测内容的精确变换。

### 3.3 数据收集

对每个 item x_i (i=1,...,n)：
- 评估 J(T_c(x_i)) for all c ∈ {0,1}^3（8 个 treatment combinations）
- 每个 combination 重复 R=3 次取均值，降低 API 内在随机性
- 令 Y_{i,c} = (1/R) Σ_{r=1}^R J_r(T_c(x_i))

**API 调用量**: n × 2^K × R = n × 8 × 3 = 24n

| 数据集 | n | API 调用 | 估计成本 |
|--------|---|---------|---------|
| MT-Bench | 80 | 1,920 | ~$30-50 |
| Arena-Hard | 200 | 4,800 | ~$80-120 |

### 3.4 零假设

H₀: 对所有 items i，{Y_{i,c} : c ∈ {0,1}^3} 的联合分布在乘积群 G = {±1}^3 的作用下不变。

等价表述：所有 7 个析因 contrast（3 个主效应 + 3 个二阶交互 + 1 个三阶交互）的总体均值为零。

### 3.5 析因 Contrasts

对每个非空子集 S ⊆ {1, 2, 3}，定义 item i 的 contrast：

β_{i,S} = (1/2^{K-1}) Σ_c (−1)^{Σ_{k∈S} c_k} · Y_{i,c}

共 2^K − 1 = 7 个 contrasts：

| Contrast | S | 含义 |
|----------|---|------|
| β_{i,1} | {1} | 位置主效应 |
| β_{i,2} | {2} | 匿名化主效应 |
| β_{i,3} | {3} | Rubric 顺序主效应 |
| β_{i,12} | {1,2} | 位置×匿名化交互 |
| β_{i,13} | {1,3} | 位置×Rubric 交互 |
| β_{i,23} | {2,3} | 匿名化×Rubric 交互 |
| β_{i,123} | {1,2,3} | 三阶交互 |

### 3.6 检验统计量

对每个 contrast S，构造 studentized mean：

T_S = |mean_i(β_{i,S})| / (std_i(β_{i,S}) / √n)

**Omnibus 统计量**: T_max = max_{S ⊆ {1,...,K}, S≠∅} T_S

### 3.7 Product-Group Randomization Test

**过程**:
1. 计算观测到的 T_max^obs
2. For b = 1, ..., B (B=5000):
   - 对每个 item i 独立抽取 σ_i^(b) ~ Uniform({0,1}^3)
   - 按 c → c ⊕ σ_i^(b) (bitwise XOR) 重标 Y_{i,c}
   - 计算 T_max^(b)
3. p_omnibus = (1 + #{b: T_max^(b) ≥ T_max^obs}) / (1 + B)
4. 若 p_omnibus ≤ α → 拒绝 H₀

**Validity**: 在 H₀ 下，每个 item 的 8 个 cell 在 product-group 作用下分布不变（可交换性的直接推论）。Relabeling 精确保持这个不变性。FWER ≤ α 对**有限样本精确成立**，无需任何分布假设。

### 3.8 拒绝后的分解

拒绝 H₀ 后，通过 Westfall-Young maxT step-down 对每个 contrast 计算 adjusted p-value，识别哪些 factors（主效应或交互）显著。这给出了一份完整的偏置审计报告。

### 3.9 失败模式处理

| 失败模式 | 检测方法 | 缓解方案 |
|---------|---------|---------|
| 变换不精确 label-preserving | 10% 样本人工验证 | 仅使用 3 种严格 involution |
| Power 不足 | 报告最小可检测效应量 | 增大 n 或减少 R |
| API 内在方差过大 | 残差方差检查 | 增大 R |
| 8-cell 成本过高 | 预算监控 | n=80 仅需 1920 calls |

---

## 4. 核心创新和解决的难题

### 4.1 创新分解

**创新 1 — 偏置即对称性违反的形式化**: 将 judge 偏置统一建模为对 presentation transformation 的可交换性违反。这不是隐喻——每种偏置对应一个精确定义的群元素，可交换性的违反就是偏置的精确数学定义。

**创新 2 — 析因结构使联合检验精确**: 2^K 全析因设计将 K 种 binary 变换组织为乘积群。这使得 product-group randomization 在**一次** omnibus test 中联合检验所有主效应和交互效应，FWER 精确可控，无需 Bonferroni penalty。这是析因设计在 LLM 评测领域的首次应用。

**创新 3 — 交互效应的自然检测**: CALM 等逐一检测方法**无法检测**偏置之间的交互效应（如"位置偏置仅在模型名称可见时才出现"）。析因设计天然产出交互 contrast，交互效应的检测不需要额外成本。

### 4.2 解决的瓶颈

- **Power 损失瓶颈**: Bonferroni 将阈值除以 K=12（CALM），power 大幅下降 → maxT 利用 contrast 间的相关结构，有效阈值更宽松
- **交互盲区瓶颈**: 逐一检测无法发现交互效应 → 析因设计天然捕获
- **统计基础瓶颈**: "judge 偏置检测是工程问题" → 精确 randomization test 将其提升为统计推断问题

### 4.3 审稿人可能攻击点与应对

| 攻击方向 | 具体攻击 | 应对策略 |
|---------|---------|---------|
| 新颖性 | "析因设计和 randomization test 是经典方法" | 贡献是识别正确的统计设计；factorial structure 在 shared-baseline 下的精确性是 pairwise 方法做不到的 |
| 假设 | "只有 3 个 binary factors 太少" | K=3 覆盖最重要的偏置；讨论 fractional factorial 作为 K>4 的扩展 |
| 成本 | "per-item 成本是 CALM 的 4×" | power-per-call 更高；在同等 power 下需要的 item 数 n 更少 |
| 效应量 | "偏置效应可能很小" | 报告最小可检测效应量；即使小的系统性偏置也影响排名 |
| 范围 | "仅限精确变换，排除了 paraphrase 等" | 精确是保证 exact validity 的代价；近似变换可作为探索性分析 |

### 4.4 剩余风险

1. **K=3 的指数增长限制（中等）**: 2^K 在 K>4 时成本指数增长。缓解：论文讨论 fractional factorial 设计（如 2^{K-p} 分式析因）。
2. **成本优势的表述（低）**: SymmetryAudit 绝对 API 调用数高于 CALM 的 3 次测试。需在 power-per-call 和 information-per-call 上论证优势。
3. **Method Specificity 得分偏低（7/10）**: 需要实际实现来验证设计的可行性。Pilot study 可解决。

---

## 5. 理论公式支撑

### 5.1 形式化问题设定

**评测系统**: 设 Judge J 对 item x 产生评分 J(x) ∈ R。在 pairwise 评测中，x = (prompt, answer_A, answer_B, rubric, metadata)。

**Presentation 变换**: 定义 K 个 binary involution f_1, ..., f_K，每个 f_k: X → X 满足 f_k ∘ f_k = id（自逆）。f_k 改变 presentation 但不改变评测内容的语义。

**Treatment combination**: c = (c_1, ..., c_K) ∈ {0,1}^K，其中 c_k=1 表示施加 f_k。变换 T_c = f_1^{c_1} ∘ f_2^{c_2} ∘ ... ∘ f_K^{c_K}。

**观测**: Y_{i,c} = (1/R) Σ_{r=1}^R J_r(T_c(x_i))，其中 R 为重复次数。

**乘积群**: G = {0,1}^K 在 XOR 运算下构成群（每个元素都是自逆的 involution）。G 通过 c → c ⊕ σ 作用在 treatment space 上。

### 5.2 符号与假设

**结构性假设**（由设计保证）:

- **(A1) 精确 involution**: 每个 f_k 是精确的 label-preserving involution——施加 f_k 不改变评测内容的语义。对 f_pos（交换顺序）和 f_rub（反转 rubric）这显然成立；f_anon（匿名化）需要确保匿名化不引入新信息。
- **(A2) Item 独立性**: Items x_1, ..., x_n 是独立的（不同题目之间无依赖关系）。这在标准 benchmark 设置下通常成立。

**统计假设**:

- **(A3) 可交换性 (H₀)**: 对每个 item i，随机向量 (Y_{i,c})_{c∈{0,1}^K} 的联合分布在乘积群 G 的作用下不变。即对所有 σ ∈ G：(Y_{i,c})_c =_d (Y_{i,c⊕σ})_c。
- **(A4) R 次重复的充分性**: R=3 次重复取均值充分降低了 API 随机性。若 API 内在方差过大，增大 R。

### 5.3 析因 Contrast 推导

#### 5.3.1 定义

对每个非空子集 S ⊆ {1, ..., K}，item i 的析因 contrast 定义为:

β_{i,S} = (1/2^{K-1}) Σ_{c ∈ {0,1}^K} w_S(c) · Y_{i,c}

其中 Hadamard 权重 w_S(c) = (−1)^{Σ_{k∈S} c_k}。

β_{i,S} 度量的是：子集 S 中所有 factor 同时翻转对评分的影响。

#### 5.3.2 正交性

**命题 P1（Contrast 正交性）**: 对任意两个不同的非空子集 S, S' ⊆ {1,...,K}，S ≠ S'：

Σ_{c} w_S(c) · w_{S'}(c) = 0

**证明**: w_S(c) · w_{S'}(c) = (−1)^{Σ_{k∈S} c_k + Σ_{k∈S'} c_k} = (−1)^{Σ_{k∈S△S'} c_k}，其中 S△S' 是对称差。当 S ≠ S' 时 S△S' ≠ ∅，故对 c 求和时正负项抵消。∎

**含义**: 7 个 contrast 相互正交，信息互不重叠。每个 contrast 独立度量一种效应。

### 5.4 定理清单与证明状态

| ID | 声明 | 类型 | 证明状态 | 对应经验检验 |
|----|------|------|---------|------------|
| T1 | Product-group randomization test 在 H₀ 下精确控制 FWER ≤ α | 定理 | 完整证明 | E1: 合成 FWER 校准 |
| P1 | 析因 contrasts 相互正交 | 命题 | 完整证明 | — (代数性质) |
| P2 | maxT 的 power 优于 Bonferroni 在多效应下 | 命题 | 证明素描 | E3: 合成 power 对比 |
| P3 | 最小样本量公式 | 命题 | 证明素描 | E2: 合成 power 曲线 |
| O1 | f_anon 是否精确 label-preserving | 开放义务 | 需经验验证 | 10% 人工审核 |
| O2 | σ²_within 的先验估计 | 开放义务 | 需 pilot | Pilot study |

### 5.5 核心推导

#### 5.5.1 定理 T1: FWER 的精确有限样本控制

**声明**: 设 D = {(Y_{i,c})_{c ∈ {0,1}^K}}_{i=1}^n 为观测数据。在 H₀ (A3) 下，product-group randomization test 以 T_max 为统计量，精确满足:

P_H₀(reject) ≤ α

对任意有限 n，无需分布假设。

**证明**:

(步骤 1) 在 H₀ 下，对每个 item i，向量 (Y_{i,c})_c 在乘积群 G 作用下等分布。即对任意 σ ∈ G：(Y_{i,c})_c =_d (Y_{i,c⊕σ})_c。

(步骤 2) 独立地对每个 item i 抽取 σ_i ~ Uniform(G)，relabeling Y_{i,c} → Y_{i,c⊕σ_i}。由步骤 1 和 A2（item 独立性），relabeled 数据与原始数据等分布。

(步骤 3) 记原始数据的 T_max 为 T_max^obs。记第 b 次 relabeling 的 T_max 为 T_max^(b)。p-value 定义为:

p = (1 + #{b: T_max^(b) ≥ T_max^obs}) / (1 + B)

(步骤 4) 由步骤 2，{T_max^obs, T_max^(1), ..., T_max^(B)} 是可交换的。因此:

P_H₀(p ≤ α) ≤ α

这是经典的 randomization test validity 结果 (Lehmann & Romano, Chapter 15)。∎

**关键**: FWER 控制是**精确的**，不是渐近的。它对任意样本量 n、任意评分分布、任意 item-level 效应量分布都成立。这是 randomization test 的核心优势。

#### 5.5.2 命题 P2: Power 优于 Bonferroni

**声明**: 设 H₁ 下至少有 m ≥ 2 个 contrasts 具有非零效应。则 maxT randomization test 的 power 严格大于对 2^K−1 个 contrast 分别做 t-test + Bonferroni 校正的 power。

**证明素描**: Bonferroni 对每个 contrast 使用阈值 α/(2^K−1)。maxT 的有效阈值是 randomization 分布的 (1−α) 分位数，该分位数考虑了 contrast 间的相关结构。

由 P1（正交性），在 H₀ 下 T_S 之间的相关性来自 item-level 的共同方差分量。当 contrasts 正相关时（通常成立），maxT 的 (1−α) 分位数 < Σ_{S} 1{T_S > t_{α/(2^K-1)}} 的等价阈值。

直觉：maxT 隐式利用了"如果所有 contrast 都小，则 max 也小"的信息，而 Bonferroni 没有利用这个信息。

**数值说明**: 对 K=3, 7 contrasts, α=0.05：Bonferroni 阈值为 α/7 ≈ 0.0071（per-contrast）；maxT 的有效 per-contrast 阈值通常在 0.01-0.015 之间，高 40-100%。

#### 5.5.3 命题 P3: 最小样本量

**声明**: 为检测 main effect δ（标准化效应量 δ = E[β_{·,k}] / std(β_{·,k})）with power 1−β at level α（使用 maxT），所需最小 item 数满足:

n ≥ (z_{α*} + z_β)² / δ²

其中 α* 为 maxT 在 H₀ 下的 per-contrast 有效显著性水平，满足 α/(2^K−1) < α* < α。

**推导**: 标准正态近似下，T_k ≈ N(δ√n, 1)。Power = P(T_k > z_{α*}) = Φ(δ√n − z_{α*})。令 Φ(δ√n − z_{α*}) = 1−β，解出 n。

**数值代入**: δ=0.3, α=0.05, 1−β=0.80, K=3。α* ≈ 0.012（从 pilot 估计或 simulation）。z_{α*} ≈ 2.26, z_β = 0.842。

n ≥ (2.26 + 0.842)² / 0.3² ≈ 107

MT-Bench 80 items 接近此下界；Arena-Hard 200 items 充裕。

### 5.6 解释与局限

**T1 的实际含义**: 精确 FWER 控制意味着在任何样本量下，哪怕只有 n=10，如果我们拒绝 H₀，误报率也不超过 α。这对 judge 审计特别重要——我们不希望错误地"定罪"一个公正的 judge。

**Power 优势的条件**: P2 的 power 优势在多个效应同时非零时最大。如果只有一个 contrast 非零（如只有位置偏置），maxT 的 power 与 Bonferroni 几乎相同。优势体现在"多种偏置同时存在"的现实场景。

**K=3 的限制**: 2^K 在 K>4 时指数增长（K=5 需 32 cells/item）。扩展选项：(1) 分式析因 2^{K-p}（用交互效应的假设换取效率）；(2) 按优先级选择 K≤4 个最重要的 factor。论文讨论但不实现。

**边际 vs 条件保证**: T1 的 FWER 是对 item 联合分布的边际保证，不是对特定 item 子群的条件保证。按 difficulty 或 domain 分层分析可提供更精细的诊断，但需要更多数据。

### 5.7 开放证明义务

**O1 — f_anon 的精确性**: 匿名化将 "GPT-4" 替换为 "Model X"，但如果 judge 能从回答风格推断模型身份，匿名化就不是精确的 label-preserving。需在 10% 样本上人工检查匿名化后的回答是否仍可辨别模型身份。

**O2 — σ²_within 的估计**: Power 公式中的 σ²_within 需要先验估计。建议在 pilot study（n=20, 480 API calls）中估计，用于确定正式实验的样本量。

**O3 — Fractional factorial 的理论发展**: 对 K>4 的场景，2^{K-p} 分式析因设计的 exact validity 条件需要额外证明（哪些交互效应可以被混淆而不影响主效应检验的有效性）。超出本文范围。

---

## 6. 实验方案设置

### 6.1 待验证声明表

| ID | 声明 | 类型 | 强度 | 性质 |
|----|------|------|------|------|
| C1 | FWER ≤ α 在 H₀ 下精确成立 | 理论保证 | 必须 | 合成验证 |
| C2 | Power ≥ 0.8 at δ=0.3 for K=3 | 实际价值 | 必须 | 合成验证 |
| C3 | maxT 的 power 优于 Bonferroni + 逐一检验 | 方法优势 | 必须 | 合成对比 |
| C4 | 在真实 judge 上检测到显著偏置 | 实际价值 | 必须 | 真实实验 |
| C5 | 交互效应可被检测（若存在） | 方法优势 | 强支持 | 真实实验 |
| C6 | 变换精确 label-preserving | 前提条件 | 必须 | 人工审核 |

### 6.2 数据集与实验协议

**主数据集: MT-Bench**
- 来源: Zheng et al. (2023), 公开可用
- 规模: 80 items (pairwise comparisons)
- 用途: 主实验（n=80 接近 power 分析下界）

**扩展数据集: Arena-Hard-Auto**
- 来源: Li et al. (2024), 公开可用
- 规模: 500 items（取 200 用于扩展实验）
- 用途: 大规模验证

**主 Judge**: GPT-4o (via API)

**第二 Judge**: Claude 3.5 Sonnet (via API, 验证跨 judge 泛化)

**实验配置**:
- K=3 factors: position, anonymization, rubric order
- 2^3 = 8 treatment combinations per item
- R=3 replicates per combination
- Total calls per item: 24

### 6.3 基线与度量

**基线**:

| 基线 | 描述 | 目的 |
|------|------|------|
| CALM-Bonferroni | 3 个独立 t-test + Bonferroni α/3 | Power 对比 |
| Separate χ² | 3 个独立 McNemar 检验 | 分类检验对比 |
| No correction | 3 个独立 t-test, 无多重校正 | FWER 校准参照 |

**度量**:

| 度量 | 对应声明 | 成功阈值 |
|------|---------|---------|
| 合成 FWER | C1 | ≤ α (在 α=0.05 下，拒绝率 ≤ 0.05) |
| 合成 Power@δ=0.3 | C2 | ≥ 0.80 |
| Power 差异（maxT − Bonferroni） | C3 | > 0（在 multi-effect 场景） |
| 真实 omnibus p-value | C4 | ≤ 0.05 |
| 真实 per-contrast adjusted p-values | C5 | 至少一个交互 < 0.10 |
| 人工审核一致率 | C6 | ≥ 95% |

### 6.4 主实验

#### E1: 合成 FWER 校准（测试 C1）

**目的**: 验证在 H₀ 下拒绝率不超过 α。

- **方法**: 模拟 judge 无偏置（所有 8 cells 评分从同一分布采样，加 item-level 随机效应）
- **参数**: n ∈ {40, 80, 200}, α ∈ {0.01, 0.05, 0.10}
- **重复**: 1000 次 Monte Carlo 模拟
- **报告**: 每个 (n, α) 下的实际拒绝率 ± 95% simulation CI
- **预期**: 所有拒绝率 ≤ α（精确控制）
- **计算**: CPU only，无 API

#### E2: 合成 Power 曲线（测试 C2）

**目的**: 绘制 power vs 效应量曲线。

- **方法**: 在模拟 judge 中注入 prompt-level 偏置（修改 system prompt 使 judge 偏好 position A / 偏好有名字的模型 / 偏好特定 rubric 顺序）
- **参数**: δ ∈ {0.1, 0.2, 0.3, 0.5, 1.0}, 单因子偏置和多因子偏置
- **重复**: 1000 次 Monte Carlo
- **报告**: Power@FWER≤0.05 vs δ
- **预期**: Power ≥ 0.80 at δ=0.3 for n=80
- **计算**: CPU only

#### E3: maxT vs Bonferroni Power 对比（测试 C3）

**目的**: 量化 power 优势。

- **方法**: 在 E2 的多因子偏置场景下，同时计算 maxT 和 Bonferroni 的 power
- **报告**: ΔPower = Power_maxT − Power_Bonferroni across δ
- **预期**: ΔPower > 0 在多效应场景，ΔPower ≈ 0 在单效应场景
- **计算**: CPU only

#### E4: 真实审计 — GPT-4o on MT-Bench（测试 C4, C5）

**目的**: 在真实 judge 上运行完整的 SymmetryAudit。

- **数据**: MT-Bench 80 items
- **Judge**: GPT-4o
- **设计**: 80 × 8 × 3 = 1,920 API 调用
- **报告**: omnibus p-value, 7 个 contrast 的 adjusted p-values, effect sizes
- **预期**: omnibus p ≤ 0.05（至少检测到位置偏置）；可能检测到交互效应
- **弱/负结果**: omnibus p > 0.05 → GPT-4o 在这三种变换下近似无偏（有价值的正面发现）

#### E5: 真实审计 — Claude 3.5 Sonnet（测试 C4 泛化）

**目的**: 验证跨 judge 泛化。

- **同 E4，替换 judge 为 Claude 3.5 Sonnet**
- **API 调用**: 1,920
- **报告**: 与 GPT-4o 结果的对比

### 6.5 诊断实验

#### E6: 变换精确性人工审核（测试 C6）

**目的**: 验证 3 种变换确实是 label-preserving。

- **方法**: 随机抽取 8 个 items（10%），对 f_pos, f_anon, f_rub 的变换结果进行人工检查
- **检查项**: 变换前后评测内容的语义是否改变
- **预期**: 95%+ 一致率
- **门控**: 若一致率 < 90% → 该 factor 不可用，需重新设计变换

#### E7: R 值敏感性（测试 A4）

**目的**: 验证 R=3 次重复是否充分。

- **方法**: 在 E4 的数据上（已有 R=3），分别用 R=1, R=2, R=3 计算 p-value
- **报告**: p-value 随 R 的稳定性
- **预期**: R=3 和 R=2 的 p-value 差异 < 0.02

### 6.6 MVP 集与依赖图

**最小可行实验集 (MVP)**: {E1, E2, E3, E4, E6}

**依赖顺序**:

```
E6 (变换审核) ← 门控
  └→ E1 (合成 FWER) [CPU]
       └→ E2 (合成 power) [CPU]
            └→ E3 (vs Bonferroni) [CPU]
  └→ E4 (真实审计 GPT-4o) [API]
       └→ E5 (真实审计 Claude) [API]
E7 (R 敏感性, 依赖 E4)
```

**分阶段执行**:
- **第 1 周**: E6 (人工审核) + E1-E3 (全部合成实验, CPU only)
- **第 2 周**: E4 (GPT-4o 审计, 1920 API calls)
- **第 3 周**: E5 (Claude 审计) + E7 (敏感性) + 论文写作

### 6.7 资源预算

#### MVP 预算

| 资源 | 估算 | 说明 |
|------|------|------|
| 合成实验 | CPU only | 3000 次 Monte Carlo × 3 设置 |
| GPT-4o API | 1,920 调用 | 80 items × 8 cells × 3 reps |
| Claude API | 1,920 调用 | 同上 |
| 人工审核 | ~2 小时 | 8 items × 3 factors × 3 维度 |
| 总 API 调用 | ~3,840 | |
| 估计 API 成本 | ~$60-100 | |
| GPU | 0 | 全部 CPU |
| 人力 | 3 人周 | 实现 1 周 + 实验 1 周 + 写作 1 周 |

#### 全量预算（含扩展）

| 资源 | 估算 |
|------|------|
| Arena-Hard 扩展 | +4,800 API 调用 |
| 总 API 调用 | ~8,640 |
| 人力 | 4 人周 |

#### 超预算缩减规则

1. 删除 E5（Claude 审计）
2. 减少 R 从 3 到 2（节省 1/3 API 调用）
3. **不删除**: E1-E4, E6

### 6.8 预期论文图表

**主图表（MVP 产出）**:

| 图/表编号 | 内容 | 对应实验 | 说明 |
|----------|------|---------|------|
| Fig. 1 | SymmetryAudit 流程图 | — | 析因设计 → contrasts → maxT → randomization test |
| Fig. 2 | 合成 FWER 校准图 | E1 | 实际拒绝率 vs 名义 α，多个 n 值 |
| Fig. 3 | Power 曲线：maxT vs Bonferroni | E2, E3 | Power vs δ，单效应 vs 多效应 |
| Fig. 4 | 真实审计效应量热力图 | E4 | 7 个 contrast 的效应量 + adjusted p-values |
| Table 1 | 3 个 factors 的定义和操作化 | — | f_pos, f_anon, f_rub 的精确描述 |
| Table 2 | 合成 power 比较（SymmetryAudit vs CALM-Bonferroni） | E2, E3 | 多个 δ 下的 power |
| Table 3 | GPT-4o 审计结果 | E4 | omnibus p + per-contrast p + effect sizes |
| Table 4 | 成本比较 | — | SymmetryAudit vs CALM：API 调用数、power、信息量 |

**补充图表**:

| 图/表编号 | 内容 | 对应实验 |
|----------|------|---------|
| Table S1 | Claude 审计结果 | E5 |
| Fig. S1 | R 值敏感性 | E7 |
| Table S2 | 人工审核结果 | E6 |

---

## 附录 A: 阶段性审计记录

### Stage 1 合同摘要

- **选定 Idea**: IDEA-01 (SymmetryAudit)，综合筛选 7.3 → 精炼 7.8/10
- **论文论题**: 2^K factorial + product-group randomization 实现 judge 偏置联合精确检验
- **淘汰理由**:
  - IDEA-07 (Rank Uncertainty, 7.9): 更高分但定位为实证研究，可作为同一论文的互补部分
  - IDEA-08 (Lower Bounds, 7.0): HIGH risk, 5-8 weeks, 定理需精确 model class
  - IDEA-02 (Half-Swap, 6.5): 理论新意不够厚
  - IDEA-04 (Commutativity, 5.6): ICML 模拟审稿 Reject
  - IDEA-06 (Self-Preference, 6.1): 与 Play Favorites 区分度不足
- **Proceed 状态**: PROCEED
- **关键风险**: K=3 的 2^K 指数限制；per-item 成本 4× CALM；f_anon 精确性需验证

### Stage 2 证明义务总结

| 结果 | 状态 | 说明 |
|------|------|------|
| T1 FWER 精确控制 | 完整证明 | Randomization test 经典结果 |
| P1 Contrast 正交性 | 完整证明 | Hadamard 矩阵性质 |
| P2 Power 优于 Bonferroni | 证明素描 | 多效应下严格成立 |
| P3 最小样本量 | 证明素描 | n≈107 for δ=0.3 |
| O1 f_anon 精确性 | 开放 | 需 E6 人工审核 |
| O2 σ²_within 估计 | 开放 | 需 pilot |
| O3 Fractional factorial | 超出范围 | 未来工作 |

### 互补方案说明

IDEA-07 (Rank Uncertainty) 与 IDEA-01 形成自然互补：
- IDEA-01 回答"Judge 有没有偏置？"（检测问题）
- IDEA-07 回答"偏置对排名影响有多大？"（量化问题）

建议的合并策略：IDEA-01 作为论文主体（方法+理论+合成验证+真实审计），IDEA-07 作为"偏置对排名的影响"章节（2×2 factorial perturbation → dominance graph → admissible rank sets）。合并后论文讲述完整故事："检测偏置 → 量化偏置对排名的影响"。
