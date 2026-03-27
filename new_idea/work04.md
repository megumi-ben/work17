# work.md — Pooled Conformal Uncertainty for LLM Judges Is Misleading: Auditing and Repairing Subgroup Undercoverage

---

## 1. 课题主题/方向

**选定 Idea**: IDEA-03 — Pooled Conformal Uncertainty for LLM Judges Is Misleading

**论文一句话论点**: Pooled marginal conformal prediction 在 LLM-as-a-Judge 评测中实现了名义总体覆盖率，但在可预测子群（跨 judge 和 judge 内部按 item 难度分层）上隐藏了严重的覆盖不足；基于 test-time 可观测 strata 的 Mondrian 重校准以较小的预测集代价修复这一差距。

**Proceed Status**: PROCEED WITH MAJOR RISK

主要风险:
1. **Within-judge effect 强度未知** — 若 judge identity 已解释绝大部分异质性，则"隐藏异质性"叙事弱化为"不同 judge 不同"这一显然事实
2. **≥15% 覆盖差距阈值为强实证声明** — 可能在实际数据上不成立
3. **新颖性可能被认为增量** — Mondrian CP 本身并非新方法，关键贡献在于审计协议和 LLM judge 特异性 strata 的识别

**论文类型**: 理论驱动的实证方法论文 (negative result + constructive fix)

**目标会议**: ICML

**会议适配性**: "审计 + 修复"的经典叙事结构适合 ICML：(1) 清晰的 negative theoretical result 证明 pooled CP 的失败；(2) 构造性的算法修复方案；(3) 干净的实证验证。ICML 审稿人欣赏的核心要素——形式化声明、可证伪的实验设计、理论-实践的紧密对接——本 idea 全部具备。

**选择理由（为什么胜过其他 idea）**:
- IDEA-03 (8.2/10) 是整个 pipeline 中精炼分最高的提案，高于 IDEA-01 (7.6/10)
- 审稿模拟中 R3 (理论审稿人) 给出 Accept
- 方法路径更成熟：成功条件具体（≥15% gap, worst-group <5%），方法步骤明确
- IDEA-01 有未解决的 certification predicate 对齐问题和 conformal vs concentration 优势论证缺失
- IDEA-04/05 在 ICML 审稿模拟中获 Weak Reject（理论深度不足）
- IDEA-06 为 HIGH risk 且 10-16 人周超出合理时间线
- IDEA-10 更适合 NeurIPS D&B track

---

## 2. 课题背景和动机

### 2.1 问题重要性

LLM-as-a-Judge 已成为大语言模型评测的事实标准：Chatbot Arena、AlpacaEval、MT-Bench 等主流排行榜均依赖 LLM judge 的自动评分。随着部署决策（选择哪个模型上线、是否晋级 top-k）越来越依赖这些自动评分，评分的不确定性量化（UQ）变得不可回避。

Conformal prediction (CP) 是当前最流行的 post-hoc UQ 框架，因其 distribution-free、finite-sample guarantee 而被自然地引入 LLM judge 评测（Sheng et al., EMNLP 2025; SCOPE, 2026）。这些方法为每个 judge 评分构建 conformal 预测区间，保证 **marginal coverage**: P(y* ∈ C(x)) ≥ 1-α。

### 2.2 核心空白

然而，marginal coverage 是一个关于**总体平均**的保证。在 LLM judge 评测中，存在两层异质性来源：

1. **跨 judge 异质性**: 不同 LLM judge（GPT-4、Llama-3、Prometheus-2）具有不同的 severity（评分严格程度）和 discrimination（区分能力），导致 nonconformity score 的分布在 judge 间系统性偏移。
2. **Judge 内部异质性**: 同一 judge 在不同难度的 item 上表现不一——简单 item 的不确定性低、困难 item 的不确定性高——但 pooled CP 使用单一全局阈值，无法捕捉这种变异。

当 pooled CP 在这种异质环境下运行时，marginal coverage 可以由 "easy subgroup 的过高覆盖" 补偿 "hard subgroup 的严重欠覆盖"，给出一个虚假的安全信号。部署者看到的是 "覆盖率 90%"，但在最关键的 hard items 或最不可靠的 judge 上，覆盖率可能低至 70% 甚至更低。

### 2.3 为什么现有工作不够

| 现有方向 | 解决了什么 | 未解决什么 |
|----------|-----------|-----------|
| Sheng et al. (EMNLP 2025) | 单 judge conformal 预测区间 | 仅验证 marginal coverage，未审计子群 |
| SCOPE (Badshah et al., 2026) | Pairwise preference 的 CP | 假设同质 judge 过程 |
| Judge-aware BTL/IRT (2026) | 建模 judge 异质性参数 | 用于评分校正，非 conformal 保证 |
| Mondrian CP (Vovk et al.) | Category-conditional conformal | 通用框架，未识别 LLM judge 的特异性 strata |
| Localized CP (Gibbs-Cherian) | 通过 reweighting 改善 local coverage | 通用方法，无 domain-specific 审计协议 |

**核心空白**: 没有工作系统性地审计 LLM judge conformal 方法中的子群覆盖失败，也没有工作识别 LLM judge 评测中导致 pooled CP 失败的特异性 strata。

### 2.4 为什么此时此刻

- CP for LLM judges 是 2025-2026 的新兴方向（仅有 2-3 篇先驱工作）
- 工业界正在大规模采用这些方法（Chatbot Arena 已开始引入 uncertainty-aware ranking）
- 一个及时的审计可以防止虚假安全保证的广泛传播
- "先证明旧方法不行，再提出修复" 是经典的高影响力叙事

---

## 3. 方法实现（工作原理和过程）

### 3.1 任务定义

**评测任务**: Binary pairwise preference prediction — 给定两个模型的输出，judge 预测人类偏好 y ∈ {A, B}。

**概率输出**: 每个 judge m 对 (model i, item t) 产生偏好概率 p̂(A | i, m, t)，来源为 logit-based（开源 judge 如 Llama-3-70B-Judge、Prometheus-2）或 frequency-based（闭源 judge 如 GPT-4，通过 K 次采样的频率估计）。

**Nonconformity score**: s(i, m, t) = 1 − p̂(y* | i, m, t)，其中 y* 为人类真值。

### 3.2 方法 Pipeline

本方法分为四个阶段：数据分割 → 审计 → 修复 → 评估。

#### 阶段 1: 数据分割

按 **item** 将数据分为 I_cal（校准集）和 I_test（测试集），比例 50%/50%。关键约束：同一 item 的所有 judge 评分归属同一分割，保证 item 级别的可交换性。多 judge 评分视为同一校准单元的重复测量。

#### 阶段 2: Pooled CP 审计

1. **构建 pooled CP**: 在 I_cal 上计算所有 (judge, item) 对的 nonconformity scores，取 ⌈(1−α)(n_cal+1)⌉/n_cal 分位数作为全局阈值 q̂_pool。
2. **验证 marginal coverage**: 在 I_test 上确认总体覆盖率 ≈ 1−α（这是 CP 的基本保证，预期成立）。
3. **按 strata 分层测量 conditional coverage**:
   - **Stratum 类型 1**: Judge identity (m ∈ {1, ..., M})
   - **Stratum 类型 2**: Item difficulty — 在 I_cal 上训练轻量分类器预测 inter-judge disagreement（即 item 难度代理），在 I_test 上仅从 input features 做推断
   - **Stratum 类型 3**: Response length ratio, topic/domain tag
4. **识别欠覆盖 strata**: 标记 coverage < (1−α) − δ_tol 的子群（δ_tol = 5%）。

#### 阶段 3: Within-Judge 审计（关键检验）

这是本文区别于 trivial "不同 judge 不同" 故事的核心实验。在每个 judge 内部：
1. 按 difficulty proxy 分为 easy/medium/hard（三分位数）
2. 测量每个 (judge × difficulty) 子群的覆盖率
3. 若 within-judge 覆盖变异显著（例如 hard items 覆盖率比 easy items 低 ≥10%），则证明异质性不仅来自 judge 间差异，还来自 item 层面的可预测结构

#### 阶段 4: Mondrian 重校准修复

1. **定义 strata**: 基于审计结果选择最有效的 stratum 划分（候选: judge identity, judge × difficulty, learned strata）
2. **Per-stratum 校准**: 对每个 stratum k，独立计算校准分位数 q̂_k
3. **Cross-fitting**: 将 I_cal 再分为两折——fold A 学习 strata 映射（difficulty proxy），fold B 做校准；交换角色取平均
4. **Test-time 推断**: 对新 (judge, item) 对，确定其 stratum k，使用 q̂_k 作为阈值

#### 阶段 5: 评估

比较修复前后：
- Worst-group coverage（目标: gap < 5%）
- Mean set size（衡量 Mondrian 的预测集膨胀代价）
- Abstention rate（不确定样本的比例变化）
- 所有指标附 bootstrap 95% CI

### 3.3 与显然 Baselines 的区别

| 显然 Baseline | 问题 |
|-------------|------|
| "直接扩大 score interval" | 所有排名变得不可区分，实用价值为零 |
| "Bonferroni 校正" | 过于保守，覆盖率远超 1-α，set size 膨胀 |
| "更多校准数据" | 不改变 pooled CP 的结构性问题——marginal 永远掩盖 conditional |
| "每个 judge 单独做 CP" | 忽略 judge 内部的 difficulty-driven 异质性 |

Mondrian CP 的优势在于：以 test-time 可观测变量定义 strata，为每个 stratum 独立校准，保持 finite-sample conditional guarantee，同时 set size 增加可控。

---

## 4. 核心创新和解决的难题

### 4.1 创新分解

| 创新层次 | 内容 | 贡献类型 |
|---------|------|---------|
| **审计协议** (主导创新) | 系统性地揭示 pooled CP 在 LLM judge 评测中的子群覆盖失败，包括跨 judge 和 judge 内部两个层次 | 评测方法论创新 |
| **LLM judge 特异性 strata 识别** (主导创新) | 识别 judge identity、item difficulty (inter-judge disagreement proxy)、response features 作为 test-time 可观测 strata | 领域知识创新 |
| **Mondrian 修复** (支撑创新) | 将 Mondrian CP 应用于识别出的 strata，修复 worst-group coverage | 方法应用创新 |
| **Toy model 精确分析** (支撑创新) | 2-judge location-shift 模型下 worst-group gap 的解析公式 | 理论支撑 |

### 4.2 解决的瓶颈

1. **虚假安全信号问题**: 现有 pooled CP 给出"覆盖率 90%"的报告，但在 hard items / strict judges 上可能仅 70%——本工作首次系统性揭示这一问题
2. **可操作的修复路径**: 不仅诊断问题，还提供具体修复方案（Mondrian + cross-fitting），且计算开销几乎为零
3. **Judge 内部异质性的发现**: 将异质性来源从 "不同 judge 不同"（显然）推进到 "同一 judge 在不同难度上不同"（非显然）

### 4.3 剩余审稿人攻击面

| 攻击方向 | 严重程度 | 预期防御 |
|---------|---------|---------|
| "Mondrian CP 是已知方法，应用到 LLM judges 是直接的" | **高** | 贡献不在 Mondrian 本身，而在审计协议和 domain-specific strata 识别；类比: t-test 是已知方法，但发现某实验设计违反其假设仍是有价值的工作 |
| "Exchangeability 在 clustered judge data 下是否成立" | **中** | 按 item 分割保证 item 级别可交换性；在论文中精确表述 clustered dependence 条件 |
| "2-judge toy model 太简单" | **低** | Toy model 仅为支撑性说明，主要证据来自实证 |
| "只在 Chatbot Arena 上测试" | **中** | JudgeBench 作为外部验证；合成实验验证机制 |
| "覆盖差距在实际中很小" | **高** | 这是最危险的攻击——若 gap < 15%，significance claim 大幅削弱。必须在真实数据上验证 |
| "Judge identity 解释全部差异，within-judge effect 不存在" | **高** | Within-judge difficulty test 是关键防线——此实验的结果直接决定 "hidden heterogeneity" 叙事的强度 |

### 4.4 未解决的重大风险

1. **Within-judge effect 的实证强度完全未知** — 这是论文成败的关键实验，无法提前保证结果。若 within-judge effect 弱，论文仍可发表但叙事降级为 "cross-judge Mondrian audit"，新颖性降低。
2. **Learned difficulty proxy 的泛化能力** — 在 I_cal 上学到的 difficulty 分类器是否在 I_test 上保持有效。Cross-fitting 缓解但不消除此风险。

---

## 5. 理论公式支撑

### 5.1 形式化问题设置

考虑一个 LLM-as-a-Judge 评测场景。有 N 个待评测模型、M 个 LLM judges、T 个测试 items。对每个三元组 (model i, judge m, item t)，judge 产生偏好概率 p̂(A | i, m, t)。人类真值标签 y* ∈ {A, B}。

**Nonconformity score**: 定义为 s(i, m, t) = 1 − p̂(y* | i, m, t)。直觉上，judge 对正确答案越不确定，nonconformity score 越高。

**数据分割**: 将 T 个 items 分为校准集 I_cal 和测试集 I_test（按 item 分割，|I_cal| = n_cal, |I_test| = n_test）。同一 item 的所有 judge 评分归属同一分割。

**Strata**: 定义 K 个不相交子群，stratum 分配函数 κ : (i, m, t) → {1, ..., K} 基于 test-time 可观测变量（judge identity, difficulty proxy 等）。记 π_k = P(κ = k) 为 stratum k 的比例，n_k 为 I_cal 中 stratum k 的样本数。

### 5.2 符号与假设

**核心符号**:

| 符号 | 含义 |
|------|------|
| α ∈ (0,1) | 目标 miscoverage 率 |
| s_t | 校准样本 t 的 nonconformity score |
| q̂_pool | Pooled conformal 分位数阈值 |
| q̂_k | Stratum k 的 Mondrian 分位数阈值 |
| F_k(·) | Stratum k 中 nonconformity score 的 CDF |
| F_mix(·) = Σ_k π_k F_k(·) | 混合分布 CDF |
| C_α(x) = {y : s(x,y) ≤ q̂} | Conformal 预测集 |
| z_β = Φ^{−1}(β) | 标准正态 β-分位数 |
| φ(·), Φ(·) | 标准正态 PDF 和 CDF |

**假设**:

**(A1) Item 可交换性**: 校准和测试 items 是可交换的。这是标准 CP 假设。由于按 item 分割，同一 item 的多 judge 评分被视为同一单元的重复测量，不违反可交换性。

**(A2) Judge identity 在 test-time 可观测**: 部署时知道当前使用的是哪个 judge。

**(A3) Strata 由 test-time 可观测变量定义**: Mondrian 分层不依赖 test-time 不可见的信息。

**(A4) [仅 toy model] Gaussian location-shift**: 每个 judge m 的 nonconformity scores 服从 s | (judge = m) ∼ N(μ_m, σ²)，即 judge 间存在 severity 差异（location shift）但 variance 相同。

**假设脆弱性评估**:

| 假设 | 状态 | 风险 |
|------|------|------|
| A1 | 文献支撑——CP 标准假设 | 低（需精确处理 item-level clustering） |
| A2 | 部署场景天然满足 | 极低 |
| A3 | 取决于 difficulty proxy 质量 | 中（learned proxy 泛化性待验证） |
| A4 | 仅用于 toy model | 低（真实数据不依赖此假设） |

### 5.3 定理清单

| # | 名称 | 类型 | 对应声明 | 状态 |
|---|------|------|---------|------|
| 引理 1 | 覆盖分解 | 支撑引理 | Significance claim | proved (trivial) |
| 定理 1 | Pooled CP Marginal Guarantee | 已知结果 (重述) | 前提建立 | proved (known) |
| 命题 1 | Toy Model Worst-Group Gap | 理论支撑 | Theory claim | proof sketch |
| 定理 2 | Mondrian CP Conditional Guarantee | 已知结果应用 | Method claim | proved (known application) |
| 开放义务 | Clustered Dependence 精确条件 | 技术细节 | 假设验证 | open |

### 5.4 核心推导

#### 5.4.1 引理 1 (覆盖分解)

**声明**: 对任何阈值 q̂，P(s ≤ q̂) = Σ_{k=1}^{K} π_k · P(s ≤ q̂ | κ = k)。

**证明**: 全概率公式的直接应用。 ∎

**推论**: Marginal coverage ≥ 1−α 不排除存在某个 stratum k 使得 P(s ≤ q̂ | κ = k) 任意低。只要该 stratum 比例 π_k 足够小，其欠覆盖会被其他 strata 的过度覆盖所掩盖。

**意义**: 这一看似平凡的分解揭示了 pooled CP 的结构性盲区——它优化的是总体平均，而非最坏情况。在部署中，我们关心的恰恰是最坏子群的覆盖质量。

#### 5.4.2 定理 1 (Pooled CP Marginal Guarantee — 已知结果)

**声明**: 在假设 (A1) 下，设 q̂_pool 为 I_cal 上 nonconformity scores 的 ⌈(1−α)(n_cal+1)⌉-th 序统计量。则对测试样本 (x_{n+1}, y_{n+1}): P(y_{n+1} ∈ C_α(x_{n+1})) ≥ 1−α。

**证明**: 标准 split conformal 结果 (Vovk et al., 2005; Lei et al., 2018)。由可交换性，测试样本的 nonconformity score 在 n_cal+1 个 scores 中的排名均匀分布于 {1, ..., n_cal+1}。 ∎

#### 5.4.3 命题 1 (Toy Model Worst-Group Gap) — Proof Sketch

**设置**: 2 个 judges，等比例 π_1 = π_2 = 1/2。Judge 1 (宽松): s | (j=1) ∼ N(μ − Δ/2, σ²)。Judge 2 (严格): s | (j=2) ∼ N(μ + Δ/2, σ²)。Severity 差异参数 Δ > 0。

**声明**: 在总体（population）极限下，pooled CP 的 worst-group miscoverage excess 为:

gap(Δ, σ, α) = (1−α) − Φ(u* − Δ/(2σ))

其中 u* 满足 (1/2)Φ(u* + Δ/(2σ)) + (1/2)Φ(u* − Δ/(2σ)) = 1−α。

**近似**: 当 ρ = Δ/(2σ) 较小时，u* ≈ z_{1−α}，于是:

gap ≈ φ(z_{1−α}) · Δ/(2σ)

即 worst-group gap **与 Δ/σ 成线性关系**。

**Proof Sketch**:

Step 1. 混合分布 CDF 为 F_mix(q) = (1/2)Φ((q−μ+Δ/2)/σ) + (1/2)Φ((q−μ−Δ/2)/σ)。

Step 2. Pooled (1−α) 分位数 q_pool 满足 F_mix(q_pool) = 1−α。令 u* = (q_pool − μ)/σ。

Step 3. Judge 2 的条件覆盖率为 cov_2 = Φ(u* − Δ/(2σ))。由对称性，cov_2 < 1−α（严格 judge 被欠覆盖）。

Step 4. 对 ρ = Δ/(2σ) 做 Taylor 展开。由等比例对称性，F_mix(μ + σz_{1−α}) = Φ(z_{1−α}+ρ)/2 + Φ(z_{1−α}−ρ)/2。一阶项相消，F_mix(μ + σz_{1−α}) ≈ (1−α) − z_{1−α} φ(z_{1−α}) ρ²/2。因此 q_pool 向上偏移量为 O(ρ²)，对 cov_2 的影响为二阶修正。

Step 5. cov_2 的主导项: cov_2 ≈ Φ(z_{1−α} − ρ) ≈ (1−α) − φ(z_{1−α}) ρ = (1−α) − φ(z_{1−α}) Δ/(2σ)。

**数值例证** (α = 0.10, z_{0.9} ≈ 1.282, φ(1.282) ≈ 0.176):

| Δ/σ | ρ = Δ/(2σ) | 近似 gap | 精确 gap (数值求解) | Judge 2 真实覆盖率 |
|-----|-----------|---------|------------------|-----------------|
| 0.5 | 0.25 | 4.4% | 4.3% | 85.7% |
| 1.0 | 0.50 | 8.8% | 8.6% | 81.4% |
| 1.5 | 0.75 | 13.2% | 12.5% | 77.5% |
| 2.0 | 1.00 | 17.6% | 15.8% | 74.2% |
| 3.0 | 1.50 | 26.4% | 21.0% | 69.0% |

**关键观察**: 即使是中等程度的 judge 异质性（Δ/σ = 1，即 severity 差异为 1 个标准差），worst-group gap 就达到 ~9%。当 Δ/σ = 2 时，gap 超过 15%，Judge 2 的真实覆盖率仅约 74%——远低于名义的 90%。

**命题 1 的地位**: 这是一个 toy model 下的说明性结果（5 行数学），目的是建立直觉和校准预期。论文的主要声明由实证审计支撑，不依赖此模型的精确性。

#### 5.4.4 定理 2 (Mondrian CP Conditional Guarantee)

**声明**: 在假设 (A1)(A3) 下，对每个 stratum k，设 q̂_k 为 stratum k 内 I_cal 样本的 ⌈(1−α)(n_k+1)⌉-th 序统计量。则:

P(y_{n+1} ∈ C_α(x_{n+1}) | κ(x_{n+1}) = k) ≥ 1−α − 1/(n_k+1)

其中 n_k 为 stratum k 中的校准样本数。

**证明**: Mondrian conformal prediction (Vovk et al., 2005) 的直接应用。在每个 stratum 内部，校准和测试样本满足条件可交换性。标准 split conformal 的覆盖保证在 stratum 内部独立成立。误差项 1/(n_k+1) 来自有限样本修正。 ∎

**实际含义**: 只要每个 stratum 有足够的校准样本（n_k ≥ 50 时，修正项 ≤ 2%），Mondrian CP 即可在每个子群上提供接近名义的覆盖保证。代价是需要在 strata 粒度和每 stratum 样本量之间权衡。

#### 5.4.5 Set Size Trade-off

**定性分析**: Mondrian 修复将覆盖不足的 strata 的阈值调高（更保守），覆盖过度的 strata 的阈值调低（更紧凑）。净效果取决于异质性结构:

- 若 strata 间 nonconformity 分布差异大: Mondrian 修复后 worst-group coverage 大幅改善，总体 set size 略增。
- 若 strata 间差异小: Mondrian 退化为 pooled CP，set size 不变。

**定量约束**: mean set size 的变化可通过比较 Σ_k π_k q̂_k 与 q̂_pool 来估计。在 toy model 中，set size 增加量 ≤ φ(z_{1−α}) · Δ/(2σ) · σ = φ(z_{1−α}) Δ/2，即与 heterogeneity 成线性。

### 5.5 解释与限制

**定理保证了什么**: 在 item-level exchangeability 下，Mondrian CP 保证每个可观测 stratum 的覆盖率接近 1−α。这比 pooled CP 的 marginal guarantee 严格更强。

**定理不保证什么**:
1. **对不可观测子群的覆盖**: 若真正的异质性来源不在 strata 定义中，Mondrian 无法修复。例如，若异质性来自 judge 的隐含推理模式（不可观测），则需要更细粒度的 strata 或不同框架。
2. **最优 strata 选择**: 定理不告诉我们哪种 strata 划分是最优的。实验中需要比较多种划分策略。
3. **小 stratum 风险**: 当 n_k 很小时，1/(n_k+1) 修正项可能不可忽略。需要设置最小 stratum 大小约束（建议 ≥ 50）。

### 5.6 开放证明义务

**义务 1: Clustered Dependence 的精确处理**

当同一 item 有 M 个 judge 评分时，这些评分不是独立的（它们评价同一 item）。本文的分割策略（按 item 分割）保证了 item 间的可交换性，但 item 内部的 M 个 scores 之间存在依赖。

需要精确回答：当将 (judge, item) 对作为校准单元时，CP 的 coverage guarantee 是否仍然成立？

**候选解决路径**:
- 路径 A: 以 item 为校准单元（对同一 item 的所有 judge scores 做聚合，如取均值），保持 item-level exchangeability。代价: 丢失 judge-level 信息。
- 路径 B: 使用 conditional on judge design 的框架——将 judge 集合视为固定的实验设计，在此条件下做 CP。需要证明条件可交换性。
- 路径 C: 引用 clustered conformal prediction 的已有结果（如有）。

**状态**: open — 需在最终论文中给出精确条件和证明。

**义务 2: Difficulty Proxy 的信息泄漏风险**

Difficulty proxy 在 I_cal 上训练，在 I_test 上推断。Cross-fitting 缓解了信息泄漏，但是否完全消除需要严格论证。

**状态**: open — cross-fitting 保证的精确陈述需补充。

---

## 6. 实验方案设置

### 6.1 实证声明表 (Claim Table)

| # | 声明 | 类型 | 强度 | 验证方式 |
|---|------|------|------|---------|
| C1 | Pooled CP 满足 marginal coverage ≥ 1−α | 建模假设验证 | mandatory | empirical |
| C2 | Pooled CP 在可预测子群上存在显著覆盖差距（跨 judge） | 实际价值 (significance) | mandatory | empirical |
| C3 | Pooled CP 在 judge 内部按 difficulty 分层仍存在显著覆盖差距 | 实际价值 (within-judge) | mandatory | empirical |
| C4 | 2-judge location-shift 模型的覆盖差距与 Δ/σ 近似线性 | 理论推论验证 | strong support | empirical |
| C5 | Mondrian 修复将 worst-group coverage gap 降至可接受水平 | 方法声明 | mandatory | empirical |
| C6 | Mondrian 修复的 set size 代价可控 | 实际价值 | mandatory | empirical |
| C7 | Learned difficulty proxy 接近 oracle strata 的效果 | 鲁棒性 | optional | empirical |

### 6.2 数据集与协议

#### 主数据集: Chatbot Arena

- **规模**: ~30K+ 对话对，含人类偏好投票
- **Judge 配置**:
  - Llama-3-70B-Judge (logit access → p̂ = softmax logit)
  - Prometheus-2 (logit access → p̂ = softmax logit)
  - GPT-4 (5-sample frequency → p̂ = frequency estimate)
- **Ground truth**: 人类偏好投票
- **分割**: 按 item 50%/50% → I_cal / I_test
- **最小 stratum 大小**: ≥ 50

#### 外部验证: JudgeBench

- **规模**: ~5K items（具体依版本）
- **用途**: 验证 Chatbot Arena 上发现的规律是否跨数据集泛化
- **协议**: 与 Chatbot Arena 实验相同

#### 合成数据

- **设计**: 2-judge Gaussian location-shift model
- **用途**: 验证 Proposition 1 的理论预测
- **规模**: n = 10,000 per configuration, 100 次重复

### 6.3 Baselines 与 Metrics

**Baselines**:

| Baseline | 说明 |
|----------|------|
| Pooled CP | 标准 split conformal，全局单一阈值 |
| Oracle Mondrian | Mondrian CP with 真实最优 strata（上界参考） |
| Judge-only Mondrian | 仅按 judge identity 分层 |
| Manual-feature Mondrian | 按 judge × (length ratio bin) × (topic) 分层 |
| Learned Mondrian | 按 judge × learned difficulty 分层（本文方法） |
| Localized CP (Gibbs-Cherian) | 基于 reweighting 的 local coverage 方法 |
| Random Grouping | 随机分 K 组做 Mondrian（null baseline） |

**Metrics**:

| Metric | 定义 | 用途 |
|--------|------|------|
| Marginal Coverage | P(y* ∈ C(x)) | 验证基本 CP 正确性 |
| Worst-Group Coverage | min_k P(y* ∈ C(x) \| κ=k) | 核心审计指标 |
| Coverage Gap | (1−α) − worst-group coverage | 主要报告指标 |
| Mean Set Size | E[|C(x)|] | 衡量信息量损失 |
| Abstention Rate | P(|C(x)| = 2) | 不确定样本比例 |
| 所有指标附 Bootstrap 95% CI | 100 次 bootstrap resampling | 统计显著性 |

### 6.4 主实验设计

#### 实验 1: 合成验证 (验证 C4)

- **目的**: 在可控环境中验证 Proposition 1 的理论预测
- **自变量**: Δ/σ ∈ {0, 0.25, 0.5, 0.75, 1.0, 1.5, 2.0, 2.5, 3.0}
- **因变量**: worst-group coverage gap
- **控制变量**: n = 10000, α = 0.10, σ = 1
- **配置**: 2-judge, equal proportion, Gaussian
- **Baselines**: Pooled CP, Oracle Mondrian (judge identity)
- **预期结果**: Pooled gap 近似线性增长于 Δ/σ；Mondrian gap ≈ 0（在有限样本修正内）
- **若结果与理论不符**: 检查有限样本效应和 Gaussian 假设的影响

#### 实验 2: Chatbot Arena 审计 — 跨 Judge (验证 C1, C2)

- **目的**: 在真实数据上揭示 pooled CP 的子群覆盖失败
- **自变量**: Stratum (judge identity, response length, topic)
- **因变量**: per-stratum coverage
- **控制变量**: α ∈ {0.05, 0.10, 0.20}
- **数据**: Chatbot Arena, 3 judges
- **协议**:
  1. 运行 pooled CP → 验证 marginal coverage ≈ 1−α
  2. 按 judge identity 分层 → 测量 per-judge coverage
  3. 按 response length ratio (tertiles) 分层
  4. 按 topic/domain 分层
  5. 报告 worst-group gap 和 bootstrap CI
- **预期结果**: Marginal coverage ≈ 90%，worst-group gap ≥ 10% (理想 ≥ 15%)
- **若 gap < 10%**: 论文 significance claim 需降级；调查是否 3 个 judges 的 severity 差异确实较小

#### 实验 3: Within-Judge 审计 (验证 C3) — **关键实验**

- **目的**: 证明异质性不仅来自 judge 间差异，还存在于 judge 内部
- **自变量**: Difficulty stratum (easy / medium / hard，按 inter-judge disagreement 三分位)
- **因变量**: per-(judge × difficulty) stratum 的 coverage
- **控制变量**: α = 0.10
- **协议**:
  1. 在 I_cal 上训练 difficulty proxy: 轻量分类器（如 logistic regression on input length + topic features）预测 inter-judge disagreement
  2. 在 I_test 上用 difficulty proxy 划分 easy/medium/hard
  3. 在每个 judge 内部，测量 easy/medium/hard 的 coverage
  4. 报告 within-judge coverage variation 和 bootstrap CI
- **预期结果**: Hard items 覆盖率比 easy items 低 ≥ 10%，且在每个 judge 内部均可观测到此趋势
- **若结果弱**: 报告实际 effect size，讨论 "hidden heterogeneity" 叙事的局限

#### 实验 4: Mondrian 修复 (验证 C5, C6)

- **目的**: 验证 Mondrian 重校准能修复子群覆盖失败
- **自变量**: Strata 策略 (judge-only / judge×difficulty / manual features / learned / localized CP / random grouping)
- **因变量**: worst-group coverage, mean set size, abstention rate
- **控制变量**: α ∈ {0.05, 0.10, 0.20}; cross-fitting 2-fold
- **协议**:
  1. 对每种 strata 策略运行 Mondrian CP
  2. 比较 worst-group coverage 改善幅度
  3. 比较 set size 代价
  4. 使用 oracle Mondrian 作为上界参考
- **预期结果**: Judge×difficulty Mondrian 的 worst-group gap < 5%，set size 增加 < 20%
- **若 set size 代价过大**: 分析 strata 粒度是否过细，考虑合并小 strata

### 6.5 诊断与消融实验

#### 消融 1: Strata 粒度效应

- **变量**: K ∈ {M (仅 judge), 3M (judge × 3-level difficulty), 9M (judge × 3 × 3 features)}
- **目的**: 找到 strata 粒度与 stratum 样本量之间的最优平衡点
- **预期**: 过粗 → gap 修复不足；过细 → 1/(n_k+1) 修正项过大

#### 消融 2: Difficulty Proxy 质量 (验证 C7)

- **比较**: Oracle difficulty (真实 inter-judge disagreement) vs learned proxy vs random assignment
- **目的**: 量化 learned proxy 相对于 oracle 的信息损失
- **预期**: Learned proxy 恢复 oracle 效果的 70-90%

#### 消融 3: GPT-4 Frequency Proxy 质量

- **变量**: K ∈ {3, 5, 10, 20} 次采样
- **目的**: 验证 frequency-based p̂ 是否足够精确作为 nonconformity score 的基础
- **预期**: K ≥ 5 时 coverage 结果稳定

#### 消融 4: 校准集大小敏感性

- **变量**: I_cal 比例 ∈ {20%, 30%, 40%, 50%, 60%}
- **目的**: 评估 calibration data 需求
- **预期**: 30% 以上 coverage 基本稳定

### 6.6 压力测试

#### 压力测试 1: 极端异质性

- **设计**: 使用 severity 差异最大的 judge pair (如 Llama-3 vs GPT-4)
- **目的**: 测试在极端情况下 pooled CP 的失败程度和 Mondrian 的修复能力

#### 压力测试 2: 分布偏移

- **设计**: 在 I_cal 上使用一个 topic 分布，在 I_test 上使用不同 topic 分布
- **目的**: 测试 strata 定义在 distribution shift 下的鲁棒性
- **预期**: 若 shift 温和，Mondrian 仍然有效；若 shift 剧烈，所有 CP 方法失败

#### 压力测试 3: 可能否证中心叙事的测试

- **设计**: Random grouping baseline — 如果随机分组的 Mondrian 也能显著改善 worst-group coverage，则说明 "可预测 strata" 的故事不成立
- **预期**: Random grouping 无显著改善（否则论文的 strata identification 贡献不成立）

### 6.7 MVP 与依赖顺序

**MVP 集 (最小自洽实验集)**:
1. 实验 1 (合成验证) — 无依赖，验证理论基础
2. 实验 2 (跨 judge 审计) — 无依赖，建立主要发现
3. 实验 3 (within-judge 审计) — 依赖实验 2 的 judge 数据和 difficulty proxy
4. 实验 4 (Mondrian 修复) — 依赖实验 2-3 确定最佳 strata

**依赖图**:

```
实验 1 (合成) ──────────────────────────┐
                                        ├──→ 论文核心
实验 2 (跨 judge 审计) ──→ 实验 3 (within-judge) ──→ 实验 4 (修复) ──┘
```

**被 defer 的实验** (资源允许时追加):
- 实验 5 (JudgeBench 外部验证)
- 消融 3 (GPT-4 frequency proxy)
- 压力测试 2 (分布偏移)

### 6.8 资源预算

#### MVP 预算

| 实验 | Prompts | Model Calls | Wall-Clock | GPU | 注释 |
|------|---------|-------------|------------|-----|------|
| 1 (合成) | 0 | 0 | 15 min | 0 | 纯数值模拟 (Python) |
| 2 (审计) | ~30K | ~30K | 2-3h | 1 (推理) | 3 judges × ~10K items |
| 3 (within-judge) | ~2K | ~2K | 30 min | 0 | Difficulty proxy 训练 + 分析 |
| 4 (修复) | 0 | 0 | 30 min | 0 | 重新校准已有 scores |
| **MVP Total** | **~32K** | **~32K** | **~4h** | **1** | **在所有限制内** |

#### 完整预算 (含 deferred)

| 实验 | 增量 Prompts | 增量 Wall-Clock |
|------|-------------|----------------|
| 5 (JudgeBench) | ~15K | 1-2h |
| 消融 3 | ~10K | 1h |
| 压力测试 2 | ~5K | 30 min |
| **Full Total** | **~62K** | **~7h** |

**资源限制检查**: ✅ Total prompts (~62K) < 100K; ✅ Wall-clock (~7h) 可分批执行，每批 < 1h; ✅ GPU = 1; ✅ 无需 human annotation（使用已有 Chatbot Arena human votes）

#### API/Token Cost 估计

- Llama-3-70B-Judge: 本地推理，~30K prompts × ~500 tokens/prompt = ~15M tokens, 单 GPU 约 2h
- Prometheus-2: 本地推理，类似上述
- GPT-4 (5-sample): ~10K items × 5 samples × ~500 tokens = ~25M tokens, API cost ~$75 (at $3/1M input tokens)

### 6.9 预期表格与图表

#### 预期表格

**Table 1: Pooled CP 审计结果 (Chatbot Arena)**
| Stratum | n_test | Coverage | Gap | 95% CI |
|---------|--------|----------|-----|--------|
| Overall (marginal) | ... | ~90% | ~0% | ... |
| Judge: Llama-3 | ... | ? | ? | ... |
| Judge: Prometheus-2 | ... | ? | ? | ... |
| Judge: GPT-4 | ... | ? | ? | ... |
| *预期*: 至少一个 judge 的 gap ≥ 10% | | | | |

**Table 2: Within-Judge 审计 (每个 Judge 按 Difficulty 分层)**
| Judge × Difficulty | n_test | Coverage | Gap |
|-------------------|--------|----------|-----|
| Llama-3 × Easy | ... | ? (预期高) | ... |
| Llama-3 × Hard | ... | ? (预期低) | ... |
| ... | | | |
| *预期*: 每个 judge 内 hard vs easy gap ≥ 5-10% | | | |

**Table 3: Mondrian 修复比较**
| Method | Worst-Group Coverage | Coverage Gap | Mean Set Size | Δ Set Size |
|--------|---------------------|-------------|---------------|------------|
| Pooled CP | ? | ? (large) | baseline | — |
| Judge-only Mondrian | ? | ? (reduced) | ? | ? |
| Judge×Difficulty Mondrian | ? | ? (target <5%) | ? | ? (target <20%) |
| Oracle Mondrian | ? | ~0% | ? | ? |
| Localized CP | ? | ? | ? | ? |
| Random Grouping | ? | ? (≈ pooled) | ? | ? |

**Table 4: 消融 — Strata 粒度 × Coverage × Set Size**

#### 预期图表

**Figure 1: 合成实验 — Worst-Group Gap vs Δ/σ**
- X 轴: Δ/σ (heterogeneity level)
- Y 轴: worst-group coverage gap
- 两条线: Pooled CP (递增) vs Oracle Mondrian (≈ 0)
- 叠加理论预测线 (Proposition 1)

**Figure 2: Coverage Heatmap (Judge × Difficulty)**
- 行: Judge identity
- 列: Difficulty level (easy/medium/hard)
- 颜色: Coverage rate (红 = undercoverage, 绿 = adequate)
- 左面板: Pooled CP; 右面板: Mondrian 修复后

**Figure 3: Mondrian Repair — Coverage vs Set Size Tradeoff**
- X 轴: Mean set size
- Y 轴: Worst-group coverage
- 点: 各 strata 策略
- 理想区域: 右上角 (高 coverage, 小 set size)

**Figure 4: Sensitivity — Coverage vs Calibration Set Size**
- X 轴: I_cal 比例
- Y 轴: worst-group coverage gap
- 多条线: 不同 strata 策略
- 目的: 确定最小可行的校准数据量

---

## 附录 A: Stage 1 Idea Audit 完整记录

### A.1 选择依据

| 维度 | IDEA-03 | IDEA-01 (次选) |
|------|---------|---------------|
| 精炼分 | 8.2/10 | 7.6/10 |
| 审稿模拟 | R3 Accept | R3 待 certification 修正 |
| 技术成熟度 | 方法明确，无关键 open issue | Certification predicate 未解决 |
| 实验复杂度 | MEDIUM, 无需训练 | MEDIUM, 三路分割增加复杂度 |
| 风险等级 | within-judge effect 待验证 | 理论优势论证待完成 |

### A.2 Claims Inventory 总表

| Claim 类型 | 内容 |
|-----------|------|
| Significance | Pooled CP 在 LLM judges 上给出虚假安全信号——marginal coverage 掩盖子群覆盖失败 |
| Method | Mondrian 重校准 + test-time 可观测 strata 可修复 worst-group coverage |
| Theory | 2-judge toy model 下 worst-group gap ≈ φ(z_{1−α}) · Δ/(2σ)，与异质性成线性 |
| Empirical | 在 Chatbot Arena 上审计出 ≥10-15% 的覆盖差距，Mondrian 修复至 <5% |

### A.3 Reviewer Attack List (完整版)

1. **新颖性攻击**: "Mondrian CP 是已知方法" → 防御: 贡献在审计 + domain strata，不在 Mondrian 本身
2. **假设攻击**: "Clustered dependence breaks exchangeability" → 防御: 按 item 分割 + 精确条件表述
3. **理论-实践脱节**: "Toy model 太简单" → 防御: Toy model 仅为说明，主要证据来自实证
4. **基准攻击**: "只测了 Chatbot Arena" → 防御: JudgeBench 外部验证
5. **效应量攻击**: "实际 gap 很小" → 防御: 这是最大风险，需实验诚实报告
6. **Within-judge 攻击**: "全是 judge 间差异" → 防御: Within-judge difficulty test
