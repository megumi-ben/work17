# Research Proposal: SymmetryAudit — Factorial Exchangeability Testing for LLM Judge Bias

## Problem Anchor
- **Bottom-line problem**: LLM-as-a-Judge 的偏置检测依赖逐一设计独立探针（如 CALM 的 12 种），缺少统一的统计检验框架来一次性审计多种偏置
- **Must-solve bottleneck**: 一次检验覆盖多种偏置 + 精确的有限样本 FWER 控制
- **Non-goals**: 不是去偏方法；不训练 judge 模型；不设计新 benchmark；不声称检测"未知偏置类型"
- **Constraints**: CPU/API only，单人 3 周，~2000-8000 API 调用
- **Success condition**: (1) Power ≥ 0.8 at δ=0.3, FWER ≤ 0.05 在合成偏置下; (2) 在真实 judge 上检测到显著偏置; (3) 统计上严格优于逐一探针 + Bonferroni

## Skeleton
- **State A**: 审稿人认为 judge 偏置检测需要逐一设计探针，每增加一种偏置就增加一个检测器，多重比较使 power 随因子数线性下降
- **State B**: 对 K 个 presentation-symmetry factors 执行 full 2^K factorial evaluation + product-group randomization test，一次 omnibus 检验覆盖所有主效应和交互效应，FWER 精确可控，power 不随 K 线性下降
- **Skeleton Path**: Step 1 (偏置 = symmetry 违反的形式化) → Step 2 (2^K factorial design) → Step 3 (maxT randomization test over all contrasts) → Step 4 (合成 + 真实验证)

## Technical Gap
CALM 对 K 种偏置分别做 K 次检测，Bonferroni 校正后显著性阈值为 α/K，power 随 K 增大下降。更关键的是，逐一检测无法发现偏置之间的交互效应（如 position bias 仅在模型名称可见时才出现）。SymmetryAudit 的洞察是：所有 presentation symmetries 共享同一 null（judge 对 presentation 变换不变），通过 factorial design + product-group randomization 可以在一次检验中联合测试所有主效应和交互效应。

## Contribution Focus
- **Dominant**: Full 2^K factorial + product-group randomization test 用于 judge bias 的联合精确审计
- **Supporting**: 操作指南——给定 K、效应量 δ、期望 power，所需最小 item 数 n 的简单公式
- **Non-contributions**: 不提出去偏方法, 不训练模型, 不发现新偏置类型, 不声称新统计理论

## Proposed Method

### Complexity Budget
- **Frozen/reused**: LLM judge APIs (GPT-4o, Claude 3.5 等), MT-Bench/Arena-Hard-Auto 数据
- **New**: (1) K=3 binary symmetry factor 定义; (2) 2^K factorial evaluation design; (3) maxT randomization test over 2^K-1=7 contrasts
- **Intentionally excluded**: 去偏, sequential adaptive testing, approximate perturbations (paraphrase/language), bias detector 训练

### Design: K=3 Binary Presentation Factors

每个 factor 是一个精确的 involution（自逆变换）：
1. **f_pos** (位置): 答案 A↔B 交换 — 在 pairwise 评测中
2. **f_anon** (匿名化): 将模型名称替换为通用标签 "Model X" / "Model Y"
3. **f_rubric** (Rubric 顺序): 将 rubric 内评分维度顺序反转

每个 factor 是 binary（apply / don't apply），3 个 factor 产生 2^3 = 8 treatment combinations。

**Scope boundary**: g_lang（语言替换）和 paraphrase 等 approximate perturbations 被明确排除——它们不满足精确 label-preserving 条件。可在附录中作为 exploratory analysis 讨论。

### Data Collection

对每个 item x_i (i=1,...,n)：
- 评估 J(c(x_i)) for all c ∈ {0,1}^3，其中 c=(c_1,c_2,c_3) 指示哪些 factors 被施加
- 每次评估重复 R=3 次取平均，降低 API 内在随机性
- 令 Y_{i,c} = mean of R replicates of J(c(x_i))
- Total API calls: n × 8 × 3 = 24n
- For MT-Bench n=80: 1920 calls; for Arena-Hard n=200: 4800 calls

### Null Hypothesis

H0: 对所有 items i，{Y_{i,c} : c ∈ {0,1}^3} 的联合分布在 product group {±1}^3 的作用下不变。

等价地：所有 main effects 和 interactions 的 population-level 均值为零。

### Test Statistics: 7 Factorial Contrasts

定义 2^K - 1 = 7 个 factorial contrasts（3 main effects + 3 two-way interactions + 1 three-way interaction）：

**Main effects** (k=1,2,3):
β_{i,k} = (1/4) Σ_{c: c_k=1} Y_{i,c} - (1/4) Σ_{c: c_k=0} Y_{i,c}

**Two-way interactions** (j<k):
β_{i,jk} = (1/4) Σ_{c: c_j⊕c_k=1} Y_{i,c} - (1/4) Σ_{c: c_j⊕c_k=0} Y_{i,c}

**Three-way interaction**:
β_{i,123} = 类似的 Hadamard contrast

对每个 contrast m ∈ {1,...,7}:
T_m = |mean_i(β_{i,m})| / (std_i(β_{i,m}) / √n) [studentized mean]

**Omnibus statistic**: T_max = max_{m=1,...,7} T_m

### Randomization Test: Product-Group Exact Calibration

在 H0 下，对每个 item i，独立抽取 σ_i ∈ {±1}^3 并执行 relabeling c → c ⊕ σ_i（bitwise XOR）。这将 8 个 cell 按 product group 作用重新排列。

**Procedure**:
1. 计算观测到的 T_m 和 T_max
2. For b = 1,...,B (B=5000):
   - 对每个 i 独立抽取 σ_i^(b) ~ Uniform({0,1}^3)
   - 按 c → c ⊕ σ_i^(b) 重标 Y_{i,c}
   - 计算所有 T_m^(b) 和 T_max^(b)
3. p_omnibus = (1 + #{b: T_max^(b) ≥ T_max}) / (1 + B)

**Validity**: 在 H0 下，每个 item 的 8 个 cell 在 product-group 作用下分布不变——这是可交换性的直接推论。Relabeling 精确保持这个不变性。FWER ≤ α 对有限样本精确成立，无需任何分布假设。

### Decomposition (附录)

拒绝 H0 后，可通过 Westfall-Young maxT step-down 对每个 contrast 计算 adjusted p-value，识别哪些 factors（主效应或交互）显著。

### Cost Analysis

| Method | API Calls (n=80, K=3) | FWER Control | Captures Interactions | Exact Validity |
|--------|----------------------|--------------|----------------------|----------------|
| CALM (3 separate tests) | 480 (2n×3) | Bonferroni α/3 | No | Per-test only |
| SymmetryAudit | 1920 (24n) | maxT exact | Yes | Joint exact |

SymmetryAudit 的 per-item 成本是 CALM 的 4× (8 cells vs 2)，但：(1) 无 Bonferroni penalty → 更高 power; (2) 联合检验自然捕获交互效应（CALM 完全无法检测）; (3) 一次审计生成完整的 main effect + interaction 报告。

**成本优势的正确表述**: SymmetryAudit 不是在绝对 API 调用数上便宜，而是在 power-per-call 和 information-per-call 上更高效。在需要同等 power 水平时，SymmetryAudit 所需的 total n（item 数）更少。

### Failure Modes and Diagnostics
1. **变换不精确 label-preserving**: 仅使用 3 种严格 involution; 在 10% 样本上人工验证
2. **Power 不足**: 报告 minimum detectable effect size at α=0.05, power=0.80; 增大 n
3. **API 内在方差**: R=3 重复取均值; 残差方差纳入 studentization 的分母
4. **8-cell 成本过高**: n=80 仅需 1920 calls，GPT-4o 成本约 $20-50; 如预算紧张可减少 R

### Novelty and Elegance Argument
- **不声称新统计理论**: factorial design + randomization test 是经典方法。贡献是为 FM judge auditing 识别了正确的统计设计
- **vs CALM**: 联合检验 vs 逐一探针; power gain from avoiding Bonferroni + 交互效应检测
- **vs BiasScope**: SymmetryAudit 在精确 symmetries 上有 exact validity; BiasScope 做 approximate perturbation discovery; 互补
- **vs CyclicJudge**: audit (检测) vs fix (去偏) — 互补不竞争
- **核心 insight**: factorial structure 是关键——它使得 multi-factor joint testing 变得 exact，而 pairwise/orbit approaches 在 shared-baseline 下无法做到

## Evaluation Sketch
- **合成实验**: 在模拟 judge 中注入 prompt-level 偏置（修改 system prompt 使 judge 偏好 position A/偏好有名字的模型/偏好特定 rubric 顺序），验证 power curves 和 FWER calibration across δ ∈ [0.1, 0.5, 1.0]
- **真实审计**: GPT-4o on MT-Bench 80 items, 1920 API calls; 报告 omnibus p-value + per-factor effect sizes
- **对比**: 与 CALM-style Bonferroni at matched FWER 比 power; 与 separate chi-squared tests 比
- **Key metric**: Power@FWER≤0.05 vs effect size δ
- **Success**: Power ≥ 0.8 at δ=0.3; FWER ≤ 0.05; 在 GPT-4o 上检测到显著 position bias 和/或交互效应
- **Failure**: Power < 0.5 或 FWER > 0.1

## Resource Estimate
- **Scale**: SMALL (3 person-weeks)
- **Compute**: LOW (CPU only; 1920-4800 API calls depending on dataset)
- **Data**: Available (MT-Bench 80 items, Arena-Hard-Auto 500 items, 均公开)
