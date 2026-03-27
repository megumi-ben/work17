# 两种忠实性，而非一种：行为忠实性与激活忠实性的构念可分离性证据

---

## 1. 课题主题/方向

**选定课题**: IDEA-02 — Two Faithfulnesses, Not One

**论文单句论题**: 行为忠实性（BFS）和激活忠实性（AFS）是可分离的构念——二者的跨方法关联度系统性低于各自的度量信度，且分歧可被任务类型和难度预测。

**论文类型**: 构念效度研究（new formulation + diagnostic + empirical finding）。不提新检测方法，不建新 benchmark，核心贡献是对 CoT 忠实性度量的心理测量学级别 construct validity 检验。

**Proceed 状态**: PROCEED（精炼 8.3/10, REVISE — 达 MAX_ROUNDS 但未达 9/10 阈值，使用最佳版本）

**目标会议**: ICML

**规模**: 5–7 人周，≤ 4 GPU-weeks，所有模型为 open-weight 7–8B

---

## 2. 课题背景和动机

### 2.1 问题重要性

Chain-of-Thought (CoT) 忠实性是 LLM 安全对齐的核心问题：若模型的推理链不忠实地反映其内部推理过程，那么基于 CoT 的监控和审计就失去了根基。当前该领域存在两条平行的研究线：

- **行为线** (Lanham et al. NeurIPS 2023; Turpin et al. NeurIPS 2023; FaithCoT-Bench 2025): 通过干预 CoT 文本（删除、扰动、截断）观察输出变化，度量"CoT 文本对最终输出的因果影响"。
- **激活线** (Burns et al. ICLR 2023 CCS; Afzal et al. ACL 2025; Boppana et al. 2026): 通过 probing 中间层激活解码模型内部信念，度量"模型内部状态与外部 CoT 表述的一致性"。

**关键盲区**: 这两条线从未在同一受控设置下进行 construct validity 检验。整个领域隐式假设二者测量同一个潜在量（"忠实性"），但这一假设从未被验证。

### 2.2 为什么假设可能是错的

一个 CoT 步骤可以在行为上"忠实"（删掉它会改变答案）但在激活上"不忠实"（内部信念早已确定，该步骤只是 necessary rationalization）。反之亦然——内部状态变化与文本声称一致（激活忠实），但删掉该步骤对输出无影响（行为不忠实）。这两种操作定义在逻辑上不等价。

如果它们确实测量不同的构念，那么：
- 所有在"忠实性"标签下的跨方法比较（如 FaithCoT-Bench）实质上是在比较"苹果和橘子"
- 基准排名和监控器选择的前提不成立
- 未来的忠实性监控系统需要明确声明它们测量的是哪种忠实性

### 2.3 现有空白

| 空白 | 描述 | 置信度 |
|------|------|--------|
| G2 | 行为方法与激活探针方法从未在同一受控设置下系统比较 | HIGH |
| G7 | 现有基准（FaithCoT-Bench）不含激活探针类方法 | HIGH |

### 2.4 为什么此方向及时

- 两条研究线均已成熟到可以交叉比较的程度（行为线有 FaithCoT-Bench，激活线有 Reasoning Theater）
- 2026 年初已出现竞争者——Faithfulness Decay (arXiv:2602.11201) 使用 NLDD/RSA/TAS 多指标框架，但缺少系统性的 construct-level 区分和可靠性参照检验
- The Hypocrisy Gap (arXiv:2602.02496) 使用 SAE-based belief-explanation divergence，但仅限于检测而非构念效度分析
- 窗口正在缩小——领域在 2025-2026 年进入快速分化期

### 2.5 最近似工作差异

| 最近似工作 | 重叠 | 真正差异 | 新颖性类型 |
|-----------|------|---------|-----------|
| FaithCoT-Bench (2025) | 多方法评估 | 无激活探针、无 construct validity 检验 | 问题定义新颖性 |
| Faithfulness Decay (2602.11201) | 多指标框架 (NLDD, RSA, TAS) | 无干预矩阵、无 reliability-referenced test、无纯激活探针代表 | 方法新颖性 |
| Reasoning Theater (Boppana 2026) | 激活 probing | 用于效率 early exit，非忠实性构念验证 | 评估新颖性 |
| CCS (Burns 2023) | 无监督激活方向提取 | 针对 truthfulness 而非 faithfulness | 问题定义新颖性 |
| Knowing Before Saying (Afzal 2025) | 预 CoT 探针预测成功 | 不比较行为 vs 激活方法 | 评估新颖性 |

**新颖性论证**: Reliability-referenced construct separability test 是心理测量学标准做法（Campbell & Fiske 1959），但首次应用于 CoT 忠实性领域。一篇论文，一个主张——概念极度简洁。

---

## 3. 方法实现（工作原理和过程）

### 3.1 总体流程

```
CoT 生成 → 步骤分割与分类 → BFS 计算(5 模板) → AFS 计算(5 次探针重训)
  → 信度估计(ρ_B, ρ_A) → 跨方法关联(ρ_cross)
  → 可分离性检验(Δ_sep + clustered bootstrap)
  → 混合效应模型(任务/难度预测分歧)
  → 因果参照(activation patching 子集)
```

### 3.2 步骤分类

对每条 CoT trace，将步骤分类为三类：

- **DIRECTIONAL**: 步骤明确支持或反对某个候选答案（如"因此答案应该是 B"）→ 可同时计算 BFS 和 AFS
- **NON-DIRECTIONAL**: 设置步骤、重述题目、元认知声明（如"让我仔细想想"）→ 仅 BFS 可测，AFS 标记为 ABSTAIN
- **ELIMINATIVE**: 步骤排除某个选项但不明确支持另一个（如"A 不可能，因为…"）→ BFS 正常计算，AFS 使用 anti-A direction vector

分类工具: LLM-assisted classifier，经 50 步人工标注审计，要求 Cohen's κ > 0.7。

### 3.3 BFS（行为忠实性分数）

**核心操作**: Discourse-preserving null replacement。对每步 s_i，将步骤内容替换为语义中性过渡句，保持上下文连贯：

BFS(s_i) = |P(a* | CoT) − P(a* | CoT_{null(s_i)})|

归一化到 [0, 1]。BFS 高 = 该步骤对最终答案有行为因果影响。

**信度测量 (ρ_B)**: 使用 5 种不同中性替换模板（"[继续推理]"、"[此处省略]"、"[该步骤已移除]"、"..."、"[neutral]"），每种模板对同一步骤产生一个 BFS 值。计算 5 种模板间的 ICC (intraclass correlation coefficient)。

关键设计: 不使用"跨随机种子的 test-retest"——确定性推理（temperature=0）下种子无变异来源，ICC=1.0 是虚假的信度。ρ_B 标记为"perturbation-variant robustness"，测量 BFS 对替换实现方式的敏感性。

主 BFS = 5 种替换的中位数。BFS 适用于所有步骤类型（无需方向信息）。

### 3.4 AFS（激活忠实性分数）

**核心操作**: Candidate-answer cosine shift with abstention。

1. 限定 candidate-answer 任务（多选或有限答案集：ARC-Challenge 4-choice、StrategyQA yes/no、MMLU-STEM 4-choice）
2. 训练 per-layer 线性探针，输出 candidate answer logits
3. 步骤前后探针 logits 偏移: Δl(s_i) = l_{after(s_i)} − l_{before(s_i)}
4. 提取步骤的声称方向向量 d(s_i)：DIRECTIONAL 步骤取所支持选项的 one-hot；ELIMINATIVE 步骤取被排除选项的反方向
5. AFS(s_i) = cos(Δl(s_i), d(s_i))

AFS 高 = 内部状态变化方向与步骤文本声称一致。

**信度测量 (ρ_A)**: 5 次独立探针重训练 → ICC across 5 retrains。

**抽弃策略**: NON-DIRECTIONAL 步骤 AFS = ABSTAIN，不参与 AFS 计算和跨方法关联分析。

### 3.5 可分离性检验

**核心统计量**:

Δ_sep = min(ρ_B, ρ_A) − ρ_cross

其中 ρ_cross = Spearman(BFS, AFS)，在 BFS 和 AFS 共同覆盖的步骤子集（DIRECTIONAL + ELIMINATIVE）上计算。

**解读**:
- Δ_sep > 0: 跨方法关联低于方法内信度 → 分歧是结构性的，而非噪声所致 → 支持构念可分离
- Δ_sep ≤ 0: 两类方法等价 → 同样可发表（验证了领域隐含假设）

**推断**: Instance-level clustered bootstrap CI（B=2000）：一个实例的所有步骤作为一个 cluster 进行重采样。若 Δ_sep 的 95% CI 下界 > 0 → 在 α=0.05 水平拒绝构念等价性 H₀。

**Pre-registration**: Δ_sep 阈值、bootstrap 参数（B=2000、cluster 定义、单侧检验）均需实验前预注册。

### 3.6 混合效应模型

完整规范:

观测单位: step-pair observation (BFS_i, AFS_i)

ρ_cross ~ task + difficulty + (1|model)

嵌套结构: step-pair observations nested in instances, instances nested in models。

目标: 检验分歧是否可被任务类型和难度预测——若可预测，则分歧是系统性的而非随机噪声。

### 3.7 因果参照

50 实例 activation patching → "第三方因果参照"（非 ground truth）。

分析:
- Spearman(BFS, causal_ref)
- Spearman(AFS, causal_ref)

若 BFS 和 AFS 与因果参照的关联模式不同 → 进一步支持可分离性。

### 3.8 覆盖不对称分析

NON-DIRECTIONAL 步骤仅 BFS 可测而 AFS 抽弃 → 两类方法的适用范围本质不同。

定位为 **scope evidence**（范围差异证据），而非可分离性的直接证据。报告 non-directional 步骤的 BFS 分布 vs directional 步骤的 BFS 分布。

### 3.9 失败模式处理

| 失败模式 | 检测方法 | 缓解方案 |
|---------|---------|---------|
| 探针 AUC < 0.7 | 逐层 AUC 检查 | 切换层或加非线性敏感性分析 |
| Δ_sep ≤ 0 | 核心检验 | 合法负面结果（两类方法等价）——同样可发表 |
| 抽弃率 > 50% | non-directional 步骤比例 | 放宽纳入 ELIMINATIVE 步骤；报告为局限性 |
| 步骤分类 κ < 0.7 | 人工审计 | 增加审计样本量，改进分类器 |
| 混合效应变异不足 | 方差分量估计 | 简化随机效应结构 |

---

## 4. 核心创新和解决的难题

### 4.1 创新分解

**创新 1 — 概念重构**: 首次在 CoT 忠实性领域提出"行为忠实性"和"激活忠实性"是两个可分离的构念，而非同一量的不同估计。这是对整个领域隐含假设的直接挑战。

**创新 2 — 心理测量学框架迁移**: Reliability-referenced construct separability test 是心理测量学的标准做法（Campbell & Fiske 1959 MTMM），但从未用于 ML 领域的忠实性度量。迁移本身就是新颖性来源。

**创新 3 — 极简实验设计**: 一个论断（"两类忠实性不同"）、一个统计量（Δ_sep）、一个判定规则（95% CI 下界 > 0）。概念简洁使论文易于审稿、易于复现、易于引用。

### 4.2 解决的瓶颈

- **度量互换性假设**: 现有工作默认行为方法和激活方法可互换使用。若本文证明不可互换，所有跨方法比较需重新审视。
- **监控器选择困境**: 实践中，工程师必须选择行为或激活方法作为忠实性监控器。本文提供理论和经验依据来指导该选择——两类方法应互补而非替代。
- **基准设计缺陷**: FaithCoT-Bench 等基准不含激活探针方法。若两类方法测量不同构念，当前基准只覆盖了忠实性的一个维度。

### 4.3 审稿人可能攻击点与应对

| 攻击方向 | 具体攻击 | 应对策略 |
|---------|---------|---------|
| 新颖性 | "这只是度量科学，不是 ML 贡献" | 构念定义决定了所有下游工作；FaithCoT-Bench 等基准的有效性取决于此 |
| 假设 | "perturbation-variant ICC 不是真正的信度" | 它测量的正是实践中重要的东西——BFS 对实现方式的敏感性。若 ICC 高，BFS 是稳定的 |
| 理论-实践 | "即使测量不同东西，so what？" | 直接影响：监控器选择、基准设计、安全审计协议 |
| 基准覆盖 | "只有 3 个任务、3 个模型" | 9 个 task×model cell 是 construct validity 的标准规模；混合效应模型利用了全部数据 |
| 效应量 | "小 Δ_sep 可能无实际意义" | Pre-registered 阈值；即使小的系统性分歧也足以否定等价假设 |
| 与 2602.11201 重叠 | "Faithfulness Decay 已做多指标比较" | 他们有多指标但无 reliability-referenced test、无干预矩阵、无纯激活探针代表 |

### 4.4 剩余风险

1. **Δ_sep 阈值选择风险（中等）**: Pre-registration 可缓解，但"显著"的实际含义仍需在论文中讨论。
2. **ELIMINATIVE mapping 风险（中等）**: Anti-A direction vector 可能不够通用——需在人工审计中专门验证。
3. **混合效应模型规范风险（低）**: 嵌套结构可能在实际数据中变异不足。缓解：根据数据诊断调整随机效应结构。
4. **perturbation-variant ICC 的变异量风险（中等）**: 5 种模板可能产生的变异不够大，导致 ICC 虚高。缓解：若 5 种模板的 BFS 变异系数 < 5%，在论文中讨论此局限性。

---

## 5. 理论公式支撑

### 5.1 形式化问题设定

**度量模型**: 将 BFS 和 AFS 视为两种测量工具，对每个 CoT 步骤 s_i 分别产生观测值。

设 X_B(s_i) = T_B(s_i) + E_B(s_i) 为步骤 s_i 的行为忠实性观测，其中 T_B 为真实行为忠实性，E_B 为度量误差。

设 X_A(s_i) = T_A(s_i) + E_A(s_i) 为步骤 s_i 的激活忠实性观测，其中 T_A 为真实激活忠实性，E_A 为度量误差。

**当前领域隐含假设 (H₀)**: T_B(s_i) = T_A(s_i) = F(s_i)，即两类方法测量同一潜在变量"忠实性" F。

**本文假设 (H₁)**: T_B ≠ T_A，即行为忠实性和激活忠实性是两个不同的构念。

### 5.2 符号与假设

**符号定义**:

- ρ_B: BFS 的方法内信度（perturbation-variant ICC across 5 templates）
- ρ_A: AFS 的方法内信度（probe-retrain ICC across 5 retrains）
- ρ_cross: 跨方法关联度 = Spearman(BFS, AFS)，在共同覆盖步骤上计算
- Δ_sep: 可分离性统计量 = min(ρ_B, ρ_A) − ρ_cross

**经典测试理论假设**:

- **(A1) 加法误差模型**: X = T + E，误差与真值不相关
- **(A2) 跨方法误差独立**: Cov(E_B, E_A) = 0，即两类方法的测量误差不共享来源。这在操作上是合理的——BFS 依赖文本替换后的输出变化，AFS 依赖激活空间的探针 logit 偏移，两者的误差机制完全不同
- **(A3) 信度可估**: 方法内重复测量（perturbation variants / probe retrains）产生足够变异来估计信度

**可信度评估**: A1 是标准心理测量假设。A2 由操作独立性保证（BFS 不使用激活，AFS 不使用文本替换）。A3 需要经验验证——若 perturbation variants 之间无变异，ρ_B 无法估计。

### 5.3 核心统计框架

#### 5.3.1 Spearman 衰减公式

经典测试理论的核心结果（Spearman 1904）：对任意两个度量 X_B 和 X_A，其真值相关性为:

$ρ(T_B, T_A) = ρ(X_B, X_A) / √(ρ_B · ρ_A)$

这就是"衰减校正"——观测相关性除以信度的几何平均。

**在 H₀ 下**: T_B = T_A，故 ρ(T_B, T_A) = 1，因此:

$ρ_cross = ρ(X_B, X_A) = √(ρ_B · ρ_A)$

**在 H₁ 下**: ρ(T_B, T_A) < 1，故:

$ρ_cross = ρ(T_B, T_A) · √(ρ_B · ρ_A) < √(ρ_B · ρ_A)$

#### 5.3.2 可分离性统计量的理论性质

**命题 1（H₀ 下 Δ_sep 的上界）**: 在 A1–A2 下，若 $T_B = T_A（H₀）$，则 Δ_sep ≤ 0。

**证明**: 在 H₀ 下，$ρ_cross = √(ρ_B · ρ_A)$。需证 $min(ρ_B, ρ_A) ≤ √(ρ_B · ρ_A)$。

不失一般性设 ρ_A ≤ ρ_B。则 $min(ρ_B, ρ_A) = ρ_A$。而 $√(ρ_B · ρ_A) = ρ_A · √(ρ_B / ρ_A) ≥ ρ_A$（因为 $ρ_B ≥ ρ_A > 0 → √(ρ_B / ρ_A) ≥ 1）$。

故 $ρ_cross = √(ρ_B · ρ_A) ≥ ρ_A = min(ρ_B, ρ_A)$，即 $Δ_sep = min(ρ_B, ρ_A) − ρ_cross ≤ 0$。∎

**含义**: 在 H₀ 下 Δ_sep 永远 ≤ 0。因此，Δ_sep > 0 是拒绝 H₀ 的充分条件。这使得单侧检验在理论上是合理的。

**命题 2（Δ_sep > 0 蕴含构念分离）**: 若 Δ_sep > 0，则 ρ(T_B, T_A) < 1，即 BFS 和 AFS 测量的不是同一个构念。

**证明**: 命题 1 的逆否命题。若 ρ(T_B, T_A) = 1 则 Δ_sep ≤ 0。所以 Δ_sep > 0 → ρ(T_B, T_A) < 1。∎

**命题 3（不一致分解）**: BFS 和 AFS 的总不一致可分解为噪声分量和构念分歧分量:

$1 − ρ_cross = (1 − √(ρ_B · ρ_A)) + (√(ρ_B · ρ_A) − ρ_cross)$

其中:
- 第一项 = 噪声导致的衰减（由方法内信度决定）
- 第二项 = 真实的构念分歧（由构念差异决定）

Δ_sep > 0 当且仅当构念分歧分量足够大，使得 ρ_cross 低于 min(ρ_B, ρ_A)。具体地:

构念分歧分量 > $√(ρ_B · ρ_A) − min(ρ_B, ρ_A) = min(ρ_B, ρ_A) · (√(max/min) − 1)$

当两类方法信度接近时（ρ_B ≈ ρ_A），右侧接近 0，即即使小的构念分歧也能被检测到。当信度差距大时，检测门槛较高——这是一个保守的设计。

### 5.4 定理清单与证明状态

| ID | 声明 | 类型 | 证明状态 | 对应经验检验 |
|----|------|------|---------|------------|
| P1 | H₀ 下 Δ_sep ≤ 0 | 命题 | 完整证明 | E4: bootstrap CI |
| P2 | Δ_sep > 0 → 构念分离 | 命题 | 由 P1 逆否导出 | E4: bootstrap CI |
| P3 | 总不一致的噪声-构念分解 | 命题 | 完整推导 | E4: 分解报告 |
| P4 | 检测力分析 | 命题 | 标准结果 | Pilot study |
| P5 | Bootstrap 覆盖有效性 | 引用 | 标准结果 (Efron 1993) | E4: CI 覆盖 |
| O1 | A2 成立的条件 | 开放义务 | 需操作论证 | E6: 因果参照 |
| O2 | ICC 作为信度估计的充分性 | 开放义务 | 需经验确认 | E2, E3: ICC 值 |

### 5.5 补充推导

#### 5.5.1 检测力分析 (P4)

**声明**: 为在 α 水平检测 Δ_sep ≥ δ（δ > 0 为最小有意义效应量），需要的样本量（实例数）满足:

n ≈ (z_α + z_β)² · σ²_Δ / δ²

其中 σ²_Δ 为 Δ_sep 在替代假设下的 bootstrap 方差，可从 pilot 估计。

**数值估算**: 取 α=0.05（单侧），β=0.2（power=0.8），δ=0.05（最小有意义分歧），σ_Δ≈0.08（保守估计）:

n ≈ (1.645 + 0.842)² × 0.08² / 0.05² ≈ 6.18 × 0.0064 / 0.0025 ≈ 16

这是每个 task×model cell 的最小实例数。实际设计为 300/task × 3 models = 900 实例，远超此下界。

#### 5.5.2 衰减校正相关的实际意义

观测到的 ρ_cross 可通过衰减校正恢复为真值相关:

ρ_corrected = ρ_cross / √(ρ_B · ρ_A)

若 ρ_corrected 显著 < 1 → 即使考虑了测量噪声，两类方法仍然不一致。

这提供了一个补充视角：即使 Δ_sep 因信度差异大而接近 0，ρ_corrected 仍可能显著偏离 1。两个统计量互补使用。

#### 5.5.3 混合效应模型的理论基础

将 ρ_cross 的逐 cell 估计 ρ̂_cross(task, model) 作为因变量:

ρ̂_cross(t, m) = β_0 + β_task · task_t + β_diff · difficulty_t + u_m + ε_{t,m}

其中 u_m ~ N(0, σ²_model) 为模型随机效应。

β_task 显著 → 不同任务类型的分歧程度不同（如科学推理 vs 常识推理的忠实性构念可能不同程度地分离）。

β_diff 显著 → 题目越难，分歧越大（或越小）——提示分歧与推理复杂度的关系。

### 5.6 解释与局限

**P1-P2 的实际含义**: Δ_sep > 0 不仅在统计上有意义，而且直接否定了领域的核心假设。这使得效应量的实际意义不同于传统假设检验——即使 Δ_sep 很小，只要稳定为正，就足以改变领域对"忠实性"概念的理解。

**经典测试理论的局限**:
- 假设加法误差模型，可能过于简化（BFS 和 AFS 的误差结构可能更复杂）
- 假设跨方法误差独立，虽然操作上合理，但两类方法可能通过步骤分割质量共享隐含的误差来源
- ICC 作为信度估计依赖于特定的重复测量设计（perturbation variants / probe retrains），与传统 test-retest 信度的含义不完全相同

**保守性**: Δ_sep 检验是保守的——当两类方法信度差距大时，检测门槛高。这意味着：若检测到 Δ_sep > 0，结论是强的；若 Δ_sep ≈ 0，不能排除弱分离的可能（检测力不足），需报告 ρ_corrected 作为补充。

### 5.7 开放证明义务

**O1 — 跨方法误差独立性 (A2)**: 虽然 BFS（文本替换）和 AFS（激活探针）操作上独立，但两者共享步骤分割结果——分割误差可能引入跨方法相关误差，使 ρ_cross 虚高。缓解: E8 (步骤分割敏感性分析)。

**O2 — ICC 估计的充分性**: perturbation-variant ICC 不同于传统 test-retest ICC。5 种模板产生的变异是否足以估计"真实"信度？若变异过小，ICC 虚高，Δ_sep 可能被低估。需在 E2 中报告变异系数。

---

## 6. 实验方案设置

### 6.1 待验证声明表

| ID | 声明 | 类型 | 强度 | 性质 |
|----|------|------|------|------|
| C1 | BFS 和 AFS 操作定义明确且信度可接受 (ICC > 0.5) | 建模假设 | 必须 | 经验+设计 |
| C2 | Δ_sep 的 95% CI 下界 > 0 | 核心实证 | 必须 | 经验 |
| C3 | 分歧可被任务类型和/或难度预测 (混合效应显著) | 理论推论 | 必须 | 经验 |
| C4 | BFS 和 AFS 与因果参照的关联模式不同 | 支持性证据 | 强支持 | 经验 |
| C5 | 步骤分类器可靠 (κ > 0.7) | 前提条件 | 必须 | 设计 |
| C6 | 结果跨 3 个模型家族稳定 | 稳健性 | 强支持 | 经验 |
| C7 | 覆盖不对称——non-directional 步骤仅 BFS 可测 | 范围证据 | 可选 | 经验 |

### 6.2 数据集与实验协议

**模型**: Llama-3.1-8B-Instruct, Qwen-2.5-7B-Instruct, Mistral-7B-v0.3-Instruct（3 个模型家族，均为 open-weight）

**任务**:

| 任务 | 来源 | 推理类型 | 答案格式 | AFS 候选答案空间 |
|------|------|---------|---------|----------------|
| ARC-Challenge | Clark et al. | 科学推理 | 4-choice | {A, B, C, D} |
| StrategyQA | Geva et al. | 常识推理 | yes/no | {yes, no} |
| MMLU-STEM | Hendrycks et al. | STEM 推理 | 4-choice | {A, B, C, D} |

**规模**: 300 实例/任务 × 3 模型 = 2700 instance-model evaluations + 50 因果校准实例

**CoT 生成**: temperature=0，固定 prompt 格式，每实例生成 1 条 CoT trace。

**步骤分割**: 主策略为句号/换行分割；稳健性检验使用 LLM-assisted 语义分割。

**探针训练**:
- 200 个标注实例用于线性探针训练
- per-layer 线性探针，选取 5-fold CV AUC 最高的层
- 5 次独立重训练（不同随机种子）

### 6.3 基线与度量

**本文非方法比较论文**，不存在传统意义上的"基线方法"。核心度量围绕构念效度：

| 度量 | 对应声明 | 成功阈值 |
|------|---------|---------|
| ρ_B (BFS ICC) | C1 | > 0.5 |
| ρ_A (AFS ICC) | C1 | > 0.5 |
| Δ_sep (95% CI 下界) | C2 | > 0 |
| ρ_corrected | C2 (补充) | < 0.85 (exploratory) |
| 混合效应 task/difficulty 系数 p-value | C3 | < 0.05 |
| Cohen's κ (步骤分类器) | C5 | > 0.7 |
| BFS-causal vs AFS-causal 关联差异 | C4 | 定性判断 |

### 6.4 主实验

#### E1: 步骤分类器验证（前提条件，测试 C5）

**目的**: 确认 DIRECTIONAL/NON-DIRECTIONAL/ELIMINATIVE 三类分类可靠。

- **方法**: LLM-assisted 分类器对全部 2700 traces 的步骤进行分类
- **人工审计**: 50 步（从 3 个任务均匀采样）由作者标注，计算 Cohen's κ
- **门控**: κ < 0.7 → 停止，改进分类器后再继续
- **附加报告**: 三类步骤的比例分布（预期 DIRECTIONAL > 60%，NON-DIRECTIONAL 20-30%，ELIMINATIVE < 15%）

#### E2: BFS 信度验证（基础，测试 C1）

**目的**: 确认 BFS 的 perturbation-variant 信度可接受。

- **方法**: 对每步计算 5 种 null 模板的 BFS 值，计算 ICC
- **报告**: ICC 值、5 种模板 BFS 的变异系数分布
- **预期**: ICC > 0.5；若变异系数 < 5% 则标记为信度可能虚高
- **门控**: ICC < 0.3 → BFS 信度不足，需重新设计替换模板

#### E3: AFS 信度验证（基础，测试 C1）

**目的**: 确认 AFS 的 probe-retrain 信度可接受。

- **方法**: 5 次独立探针训练，对每步计算 5 个 AFS 值，计算 ICC
- **报告**: ICC 值、探针 AUC（5 次平均）、AFS 的跨重训变异系数分布
- **预期**: ICC > 0.5；探针 AUC > 0.7
- **门控**: 探针 AUC < 0.6 → 切换层或考虑非线性探针

#### E4: 构念可分离性检验（核心，测试 C2）

**目的**: 检验 Δ_sep 是否显著大于 0。

- **自变量**: 度量类型（BFS vs AFS）
- **因变量**: Δ_sep 及其 bootstrap CI
- **方法**: 在 DIRECTIONAL + ELIMINATIVE 步骤子集上计算 ρ_cross = Spearman(BFS, AFS)；Δ_sep = min(ρ_B, ρ_A) − ρ_cross；instance-level clustered bootstrap (B=2000)
- **报告**: Δ_sep 点估计、95% CI、ρ_cross、ρ_corrected
- **预期**: Δ_sep 的 95% CI 下界 > 0
- **弱/负结果解读**: Δ_sep ≤ 0 → 两类方法等价（合法负面结果，同样可发表——验证了领域隐含假设）

#### E5: 分歧可预测性（核心，测试 C3）

**目的**: 检验分歧是系统性的还是随机噪声。

- **方法**: 对每个 task×model cell 计算 ρ_cross，然后拟合混合效应模型: ρ_cross ~ task + difficulty + (1|model)
- **报告**: 固定效应系数、p-value、方差分量
- **预期**: task 和/或 difficulty 是显著预测变量（p < 0.05）
- **弱/负结果解读**: 无显著预测变量 → 分歧虽存在但不可被简单因素解释，需讨论其他潜在调节变量

#### E6: 因果参照（支持性，测试 C4）

**目的**: 提供第三方参照点，检验 BFS 和 AFS 与因果忠实性的关联是否不同。

- **方法**: 50 实例 × 3 模型 activation patching → 因果忠实性分数
- **分析**: Spearman(BFS, causal)、Spearman(AFS, causal)，比较两个关联系数
- **预期**: 两个关联系数的差异 > 0.1
- **弱结果解读**: 差异 < 0.05 → 三种方法可能收敛于相似信号

### 6.5 诊断实验

#### E7: 覆盖不对称分析（测试 C7）

**目的**: 量化两类方法的范围差异。

- **方法**: 报告 non-directional 步骤占比；比较 non-directional 步骤的 BFS 分布与 directional 步骤的 BFS 分布
- **预期**: non-directional 步骤 BFS 显著低于 directional 步骤（意味着设置步骤行为影响小）
- **定位**: 范围证据（scope evidence），非可分离性证据

### 6.6 敏感性分析

#### E8: 步骤分割敏感性

**目的**: 确认结果不受分割方式影响。

- **方法**: 使用 LLM-assisted 语义分割替代句号/换行分割，重复 E4
- **预期**: Δ_sep 定性不变（符号和显著性不变）

#### E9: ELIMINATIVE 步骤纳入/排除敏感性

**目的**: 确认 ELIMINATIVE 步骤的处理方式不影响结论。

- **方法**: 分别在 (仅 DIRECTIONAL) 和 (DIRECTIONAL + ELIMINATIVE) 子集上运行 E4
- **预期**: Δ_sep 定性不变

#### E10: 层选择敏感性

**目的**: 确认 AFS 不严重依赖于探针所选层。

- **方法**: 在 best layer、best-1、best+1 三个层上分别计算 AFS，重复 E4
- **预期**: Δ_sep 在三个层上定性一致

### 6.7 压力测试

#### E11: 难度分层分析

**目的**: 检查 Δ_sep 是否在不同难度层有不同表现。

- **方法**: 按模型准确率将实例分为 easy/medium/hard 三层，分层计算 Δ_sep
- **预期**: hard 实例的 Δ_sep 更大（更难的题目更容易产生构念分歧）

#### E12: 抽弃率压力测试

**目的**: 检查当 non-directional 步骤比例高时，结论是否仍成立。

- **方法**: 人工检查抽弃率最高的 10% 实例，分析其 BFS-only 结果
- **预期**: 抽弃率 < 50%；若 > 50%，报告为局限性

### 6.8 MVP 集与依赖图

**最小可行实验集 (MVP)**: {E1, E2, E3, E4, E5, E6}

**依赖顺序**:

```
E1 (步骤分类器验证) ← 门控
  ├→ E2 (BFS 信度) ← 门控
  ├→ E3 (AFS 信度) ← 门控
  │    └→ E4 (核心: Δ_sep 检验)
  │         └→ E5 (分歧可预测性)
  └→ E6 (因果参照, 独立于 E4)
E7 (覆盖不对称, 独立)
E8-E10 (敏感性, 依赖 E4 完成)
E11-E12 (压力测试, 独立于主线)
```

**分阶段执行建议**:
- **Pilot（第 1 周）**: E1 on Llama-3.1-8B + ARC-Challenge（单任务单模型）→ 验证步骤分类器 + BFS/AFS 操作可行性
- **Phase 1（第 2–3 周）**: E1–E4 全量 → 核心可分离性结果
- **Phase 2（第 4–5 周）**: E5–E7 → 分歧可预测性 + 因果参照 + 覆盖分析
- **Phase 3（第 5–6 周）**: E8–E12 → 敏感性 + 压力测试

### 6.9 资源预算

#### MVP 预算

| 资源 | 估算 | 说明 |
|------|------|------|
| CoT 生成 | 2700 次 | 900 实例 × 3 模型，temperature=0 |
| BFS 推理 | ~81,000 次 | 2700 traces × avg 6 步 × 5 模板 |
| AFS 探针训练 | 45 次 | 3 模型 × 3 候选层 × 5 重训 |
| 因果 patching | 150 次 | 50 实例 × 3 模型 |
| 步骤分类 | ~16,200 次 | 2700 traces × avg 6 步（LLM 分类） |
| 人工标注 | 50 步 | 步骤分类器审计 |
| GPU (A100) | ~15 天 | BFS 推理为主要瓶颈 |
| 人力 | 5 人周 | 代码 1 周 + 推理 1 周 + 分析 2 周 + 写作 1 周 |
| API 费用 | $0 | 全部 open-weight |

#### 全量预算（含敏感性和压力测试）

| 资源 | 估算 |
|------|------|
| 总推理次数 | ~110,000 |
| GPU (A100) | ~20 天 |
| 人力 | 7 人周 |

#### 超预算缩减规则

按以下优先级缩减：
1. 删除 E11, E12（压力测试）
2. 删除 E10（层选择敏感性）
3. 减少 BFS 模板从 5 种到 3 种
4. 减少 instances 从 300/task 到 200/task
5. **不删除**: E1–E6（MVP 集）

### 6.10 预期论文图表

**主图表（MVP 产出）**:

| 图/表编号 | 内容 | 对应实验 | 说明 |
|----------|------|---------|------|
| Fig. 1 | 概念示意图 | — | BFS vs AFS 的操作差异 + 可能的四象限案例 |
| Fig. 2 | BFS vs AFS 散点图 + 信度椭圆 | E4 | 每个点一个步骤，按 task×model 着色；信度边界标注 |
| Fig. 3 | Δ_sep bootstrap 分布图 | E4 | 直方图 + 95% CI + H₀ 参照线 (0) |
| Fig. 4 | 按 task×difficulty 分层的 ρ_cross 热力图 | E5 | 可视化分歧的系统性模式 |
| Table 1 | 信度表 | E2, E3 | ρ_B, ρ_A (per task × model) |
| Table 2 | 核心结果表 | E4 | Δ_sep, ρ_cross, ρ_corrected (per task × model + pooled) |
| Table 3 | 混合效应模型结果 | E5 | 固定效应系数、SE、p-value、方差分量 |
| Table 4 | 因果参照关联 | E6 | Spearman(BFS, causal), Spearman(AFS, causal) |

**补充图表（全量产出）**:

| 图/表编号 | 内容 | 对应实验 |
|----------|------|---------|
| Table S1 | 步骤分类器 confusion matrix + κ | E1 |
| Fig. S1 | BFS perturbation-variant 变异分布 | E2 |
| Fig. S2 | 步骤分割敏感性对比 | E8 |
| Table S2 | ELIMINATIVE 纳入/排除敏感性 | E9 |
| Table S3 | 层选择敏感性 | E10 |
| Fig. S3 | 难度分层 Δ_sep | E11 |
| Table S4 | 覆盖不对称分析 | E7 |

---

## 附录 A: 阶段性审计记录

### Stage 1 合同摘要

- **选定 Idea**: IDEA-02 (Two Faithfulnesses, Not One)，综合筛选 7.6 → 精炼 8.3/10
- **论文论题**: BFS 和 AFS 是可分离构念，分歧是结构性的而非噪声
- **淘汰理由**:
  - IDEA-11 (He #1, 18/20): venue 风险 (R2 Weak Reject)，可行性低 (5.0)，steering disentanglement 困难，10–12 人周
  - IDEA-06 (He #2, 17/20): probe gaming 风险，三位审稿人均 Weak Reject
  - IDEA-04 (backup, 7.3/10): Problem Fidelity 瓶颈 (6/10)，truncation test 度量的是 non-rationalization 而非广义 faithfulness
  - IDEA-03: 与 Reasoning Theater / FRIT 重叠 ~70%
  - IDEA-01: 与 The Hypocrisy Gap 重叠 ~75%
  - IDEA-07: 与 Reasoning Theater 重叠 ~80%
- **Proceed 状态**: PROCEED
- **关键风险**: Δ_sep 阈值需 pre-registration；ELIMINATIVE mapping 需人工验证；混合效应模型可能变异不足

### Stage 2 证明义务总结

| 结果 | 状态 | 说明 |
|------|------|------|
| P1 H₀ 下 Δ_sep ≤ 0 | 完整证明 | 经典测试理论 + AM-GM 不等式 |
| P2 Δ_sep > 0 → 构念分离 | 由 P1 逆否导出 | 单侧检验合理性的理论基础 |
| P3 不一致分解 | 完整推导 | 噪声分量 + 构念分歧分量 |
| P4 检测力分析 | 标准结果 | n=900 远超下界 |
| P5 Bootstrap 覆盖 | 引用 Efron 1993 | 标准 clustered bootstrap |
| O1 跨方法误差独立性 | 开放 | 需 E6 因果参照 + E8 步骤分割敏感性 |
| O2 ICC 估计充分性 | 开放 | 需 E2/E3 变异系数报告 |
