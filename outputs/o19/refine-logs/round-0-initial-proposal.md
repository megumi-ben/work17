# Research Proposal: SymmetryAudit — An Omnibus Exchangeability Test for LLM-as-a-Judge Bias

## Problem Anchor
- **Bottom-line problem**: LLM-as-a-Judge 的偏置检测目前依赖逐一定义和检测每种偏置（如 CALM 的 12 种独立探针），缺少统一的统计检验框架来一次性检测任意类型的偏置
- **Must-solve bottleneck**: 现有方法无法区分"已检测到的偏置"和"未被纳入检测列表的偏置"，且缺少有限样本的统计 validity 保证
- **Non-goals**: 不是去偏方法（不修复偏置，只检测）；不是训练更好的 judge 模型；不是设计新的 benchmark
- **Constraints**: CPU/API only（无 GPU），实验预算 ~1000 次 API 调用；单人 3-4 周完成
- **Success condition**: 提出的 omnibus test (1) 在合成偏置下 power ≥ 0.8、FWER ≤ 0.05，(2) 在 MT-Bench/Arena-Hard 真实 judge 上发现至少一个之前未报告的偏置模式，(3) 检测覆盖率和计算成本优于 CALM 的逐一探针

## Skeleton
- **State A**: 审稿人认为 judge 偏置检测是工程问题，需要逐一设计探针
- **State B**: 存在统一的可交换性检验框架，一次 omnibus test 覆盖多种偏置，具有有限样本 validity
- **Skeleton Path**: Step 1 (形式化) → Step 2 (orbit 构造) → Step 3 (统计检验) → Step 4 (power 验证) → Step 5 (真实发现)

## Technical Gap

**现有方法的失败点**：CALM 将 12 种偏置视为独立的攻击向量，对每种偏置设计扰动并测量判断变化。这有三个根本问题：(1) 12 种偏置需要 12 次独立检测，成本线性增长；(2) 多重比较校正（如 Bonferroni）在偏置数增多时 power 急剧下降；(3) 无法检测未预定义的偏置类型。BiasScope 解决了 (3) 但没有统计 validity 保证。CyclicJudge 消除了偏置但不提供假设检验。

**为什么朴素的扩大检测列表不够**：更多探针 → 更严重的多重比较 → 更低的 power。这是一个结构性问题，不是工程问题。

**最小充分干预**：将所有 nuisance transformations（答案顺序交换、rubric 重排、score ID 重标、模型名称替换等）统一为一个 group action，在该 group 的 orbit 上构造单一的 omnibus test statistic。

## Method Thesis
- **One-sentence thesis**: 通过将 judge 的各种 nuisance transformations 统一为 group actions 并在其 orbit 上构造 max-T permutation test，可以用一次检验同时检测多种偏置，且具有精确的有限样本 type-I error 控制
- **Why this is the smallest adequate intervention**: 不需要训练任何模型，不需要修改 judge，不需要人类标注——只需要对同一 item 施加少量变换并比较 judge 输出
- **Why this route is timely**: LLM judge 偏置已被广泛记录（20+ 篇论文），但检测方法仍停留在 ad-hoc 阶段；随着 judge 被用于 RLHF 和 leaderboard 的核心决策，统计严格的审计变得必要

## Contribution Focus
- **Dominant contribution**: 基于 transformation group orbit 的 omnibus exchangeability test 框架，将多种 judge 偏置统一检测为可交换性违反
- **Optional supporting contribution**: Power analysis 理论结果——给出在给定效应量下所需的最小 orbit 大小和 item 数
- **Explicit non-contributions**: 不提出去偏方法、不训练 judge 模型、不设计新 benchmark

## Proposed Method

### Complexity Budget
- **Frozen / reused**: 现有 LLM judge APIs（GPT-4o、Claude 3.5 等）、现有 benchmark 数据（MT-Bench、Arena-Hard-Auto）
- **New components**: (1) Transformation group 定义与 orbit 构造算法；(2) Within-orbit studentized test statistic；(3) Max-T permutation aggregation procedure
- **Tempting additions intentionally not used**: 不做去偏（只审计）、不训练 bias detector（如 RBD）、不做 sequential adaptive testing（留给 follow-up）

### System Overview

```
Input: Judge J, Benchmark items {x_1, ..., x_n}, Transformation group G = {g_1, ..., g_K}
  ↓
Step 1: 对每个 item x_i，施加所有 K 个变换，得到 orbit O_i = {J(g_k(x_i)) : k=1,...,K}
  ↓
Step 2: 计算每个 orbit 内的 studentized discrepancy D_i = max_k |J(g_k(x_i)) - mean(O_i)| / std(O_i)
  ↓
Step 3: 聚合为 omnibus statistic T = max_i D_i（或 Fisher combination / Cauchy combination）
  ↓
Step 4: 通过 permutation 获取 T 的 null distribution → p-value
  ↓
Output: p-value + 每个变换类型的 decomposed p-values（哪种偏置最严重）
```

### Core Mechanism

**Input**: Judge function J: prompt → score/preference, benchmark items {x_i}, transformation group G

**Transformation Group G 的定义**:
G 由以下 atomic transformations 的 composition 构成：
- g_pos: 答案位置交换 (A↔B)
- g_rubric: 评分 rubric 内条目顺序重排
- g_scoreID: 分数标签重映射（如 1-5 → 5-1）
- g_name: 模型名称/标签替换或移除
- g_lang: 提示语言等价替换

每个 g_k 是 label-preserving 的——即在无偏 judge 下，g_k(x) 和 x 应得到相同评估。

**Orbit 构造**: 对每个 item x_i，构造其 orbit O_i = {g(x_i) : g ∈ G}。若 |G| 过大，使用 random sampling 从 G 中均匀抽取 m 个变换（m ≤ 20）。

**Within-orbit Test Statistic**: 在无偏 judge 的 null hypothesis 下，orbit 内所有输出应该是可交换的（exchangeable）。定义：
- μ_i = mean({J(g(x_i)) : g ∈ sample})
- σ_i = std({J(g(x_i)) : g ∈ sample})
- D_i = max_g |J(g(x_i)) - μ_i| / σ_i（studentized max deviation）

**Omnibus Aggregation**: 
- Option A: Max-T statistic: T = max_i D_i — 最保守，控制 FWER
- Option B: Fisher combination: T = -2 Σ log(p_i) — 更高 power，控制 overall type-I
- Option C: Cauchy combination: T = Σ tan((0.5 - p_i)π) — 对依赖结构稳健

**Null Distribution via Permutation**: 对每个 orbit O_i，在 null 下 orbit 内输出可自由排列。通过 B=1000 次排列获取 T 的 null distribution。

**Decomposed Analysis**: 在 reject omnibus null 后，对每种 transformation type 单独计算 marginal p-value，识别偏置的具体来源。使用 closed testing procedure 控制 FWER。

**Why this is the main novelty**: 
1. 将异质的 judge 偏置统一到一个代数结构（transformation group）下
2. Orbit 内的可交换性是无偏的数学等价——不是 heuristic
3. Max-T permutation test 提供精确的有限样本 FWER 控制，无需任何分布假设
4. 计算成本 O(n × m) 次 API 调用，与单一偏置检测相当（m = orbit sample size）

### Failure Modes and Diagnostics
- **Failure mode 1**: 某些变换不是 label-preserving（如在代码任务中交换答案顺序改变了语义）
  - Detection: 人工验证 10% sample 的变换质量
  - Mitigation: 引入 domain-conditional 变换集（留给 IDEA-10 follow-up）
- **Failure mode 2**: Power 不足以检测小效应偏置
  - Detection: 报告 minimum detectable effect size
  - Mitigation: 增大 n（item 数）或 m（orbit sample size）
- **Failure mode 3**: API 调用结果的随机性（temperature > 0）混淆偏置信号
  - Detection: 用 temperature=0 或多次采样取均值
  - Mitigation: 在 orbit construction 中加入重复调用以估计 judge 内在方差

### Novelty and Elegance Argument
- **vs CALM**: CALM 设计 12 个独立探针，每次只测一种偏置，多重比较后 power 下降。SymmetryAudit 用一个 orbit test 覆盖所有变换，power 不随偏置数线性下降。
- **vs BiasScope**: BiasScope 自动发现偏置但无统计 validity。SymmetryAudit 提供精确的 p-value。
- **vs CyclicJudge**: CyclicJudge 消除偏置（去偏方法），SymmetryAudit 检测偏置（审计方法）——互补而非竞争。
- **Focus**: 整篇论文只做一件事——构建和验证 omnibus test。不涉及去偏、不涉及模型训练。

## Evaluation Sketch
- **How**: (1) 合成偏置注入实验——在已知无偏基线上注入 position/verbosity/self-preference bias，验证 power 和 FWER；(2) 真实 judge 审计——在 GPT-4o/Claude 3.5/Llama-3-70B 上运行 SymmetryAudit，报告哪些偏置被检测到
- **Key metric**: Power@FWER≤0.05 在不同效应量下的曲线；成本归一化的检测率 vs CALM
- **Success**: Power ≥ 0.8 at effect size δ=0.3, FWER ≤ 0.05; 在真实 judge 上发现至少一个 CALM 未报告的偏置
- **Failure**: Power < 0.5 或 FWER > 0.1——意味着 omnibus 损失了过多 power

## Resource Estimate
- **Scale**: SMALL-MEDIUM (3-4 person-weeks)
- **Compute**: LOW (CPU only, ~1000 API calls for pilot, ~5000 for full experiments)
- **Data**: Available (MT-Bench, Arena-Hard-Auto 公开可用)
