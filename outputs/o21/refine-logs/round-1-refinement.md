# Round 1 Refinement

## Problem Anchor
[Verbatim from round 0]
- Bottom-line problem: LLM-as-a-Judge 的偏置检测依赖逐一定义和检测每种偏置，缺少统一的统计检验框架
- Must-solve bottleneck: 无法在一次检验中覆盖多种偏置且保证有限样本 validity
- Non-goals: 不是去偏方法；不训练 judge 模型；不设计新 benchmark
- Constraints: CPU/API only，单人 3-4 周
- Success condition: Power ≥ 0.8, FWER ≤ 0.05; 在真实 judge 上发现偏置; 成本优于逐一探针

## Anchor Check
- 原始 bottleneck: 多种偏置的统一检测 + 有限样本 validity
- 修订后方法是否仍解决: 是——改用 paired contrast 而非 orbit discrepancy，validity 更强
- 审稿人建议中的 drift 风险: "检测未知偏置"这一说法被正确地缩窄为"统一审计预定义对称族"

## Simplicity Check
- Dominant contribution: 基于 factorwise paired contrasts + maxT correction 的 omnibus 可交换性检验
- 移除的组件: Fisher/Cauchy aggregation options (只保留 maxT), closed testing decomposition (移至 appendix), power analysis 理论 (简化为操作指南)
- 拒绝的建议: 无——审稿人建议都是简化方向

## Top-2 Issues Diagnosed

### Issue 1: Test Statistic 的 Calibration 是退化的
- **Reader experience**: 读者看到 D_i = max|J(g(x_i)) - μ_i|/σ_i 后发现这个统计量对 orbit 内标签的重排不变——"permute orbit labels" 不会改变 D_i 的值，所以 permutation null 退化为一个点
- **Hostile reviewer critique**: "Your test statistic is invariant to the permutation you claim to use for calibration. The p-value is always 1. This is a fundamental error."
- **Structural impact**: Skeleton Step 3 (统计检验) 完全崩塌——没有有效的 null distribution 就没有有效的检验

**Fix**: 弃用 orbit-level studentized discrepancy。改用 factorwise paired contrasts across items: 对每个 symmetry factor f（如 position swap），计算每个 item 的 paired difference Δ_{i,f} = J(x_i) - J(g_f(x_i))。在 H0 下，每个 Δ_{i,f} 的符号应该是等概率正负的（Δ 的 sign 是可交换的）。使用 sign-flip randomization test：随机翻转每个 Δ_{i,f} 的符号 B 次，得到 null distribution。这是经典的 randomization test，validity 是精确的。

### Issue 2: "检测未知偏置"的 Claim 超出方法能力
- **Reader experience**: 读者被引导期望方法能发现"CALM 列表之外的偏置"，但方法只测试预定义的 transformation group 内的偏置
- **Hostile reviewer critique**: "You claim to detect unknown biases but your method is limited to biases expressible by your hand-chosen transformation set. How is this different from CALM except that you test them jointly?"
- **Structural impact**: Skeleton Step 1 (形式化为什么自然) 被削弱——如果 claim 和 CALM 一样需要手动定义偏置列表，统一框架的价值就不够

**Fix**: 缩窄 claim 为 "unified audit over a principled presentation-symmetry family"。核心论点不是"检测未知偏置"，而是：(1) 多种偏置的联合检验比逐一检验 power 更高（因为避免了多重比较惩罚）; (2) 框架可扩展——添加新 symmetry factor 只需定义变换，不需要重新设计探针; (3) 提供精确的 family-wise error 控制

## Skeleton Gap Check
| Skeleton Step | Assessment | Action |
|---------------|------------|--------|
| Step 1 形式化 | 需要重写——不再声称检测未知偏置 | 重新定义为 presentation-symmetry family |
| Step 2 orbit 构造 | 替换为 factorwise paired contrasts | 重新设计 |
| Step 3 统计检验 | 完全重做——sign-flip randomization test + maxT | 重建 |
| Step 4 power 验证 | 保持但简化 | 保持 |
| Step 5 真实发现 | 保持但措辞调整 | 保持 |

## Changes Made

### 1. 核心统计量从 orbit discrepancy 改为 factorwise paired contrast
- 审稿人说: D_i 是 permutation-invariant，calibration 退化
- 行动: 改用 Δ_{i,f} = J(x_i) - J(g_f(x_i)) 的 sign-flip randomization test
- 推理: sign-flip test 是经典的精确检验，每个 item 的 sign 在 H0 下独立等概率
- 影响: 修复了核心 validity 问题

### 2. Claim 从"检测未知偏置"缩窄为"统一审计预定义对称族"
- 审稿人说: 方法只能测试 G 内的偏置，不能检测 G 外的
- 行动: 重新定义 value proposition 为 joint testing power gain + extensibility + exact FWER
- 推理: 这是诚实的 claim 且仍然是有意义的贡献
- 影响: Skeleton Step 1 和论文定位调整

### 3. 聚合方式从三选一改为只用 maxT
- 审稿人说: 三个 option 模糊了方法
- 行动: 主论文只用 maxT，附录提及 Fisher/Cauchy 作为变体
- 推理: maxT 直接控制 FWER，与论文主 claim 一致

## Revised Proposal

# Research Proposal: SymmetryAudit — A Unified Exchangeability Test for LLM-as-a-Judge Bias

## Problem Anchor
[Same as above — verbatim]

## Skeleton (Updated)
- **State A**: 审稿人认为 judge 偏置检测需要逐一设计探针，每增加一种偏置就增加一个检测器，多重比较使 power 越来越低
- **State B**: 将 presentation symmetries 统一为可交换性检验问题后，一次 maxT sign-flip test 可同时审计多种偏置因子，power 不随因子数线性下降，且 FWER 精确可控
- Step 1: Judge 偏置 = presentation symmetry 违反 → Step 2: Factorwise paired contrasts → Step 3: maxT sign-flip randomization test → Step 4: 合成 + 真实验证

## Technical Gap
CALM 对 K 种偏置分别做 K 次检测，Bonferroni 校正后每个检测的显著性阈值为 α/K，power 随 K 增大而下降。这不是工程限制而是统计结构问题。SymmetryAudit 的洞察是：所有 presentation symmetries 共享同一 null hypothesis（judge 对 presentation 变换不变），因此可以构造一个联合检验，利用 maxT resampling 在不牺牲 power 的情况下控制 FWER。

## Method Thesis
通过定义 K 个 presentation-symmetry factors 并对每个 factor 计算 item-level paired contrasts，使用 maxT sign-flip randomization test 实现：(1) 精确的有限样本 FWER 控制, (2) 跨因子联合 power 不低于逐一检验, (3) 自动识别哪些 factors 显著。

## Contribution Focus
- **Dominant**: maxT sign-flip test over factorwise paired contrasts for judge bias auditing
- **Supporting**: 操作指南——给定期望 power 和效应量，所需最小 item 数的简单公式
- **Non-contributions**: 不去偏, 不训练模型, 不发现新偏置类型

## Proposed Method

### Complexity Budget
- **Frozen/reused**: LLM judge APIs, MT-Bench items
- **New**: (1) Symmetry factor 定义; (2) Paired contrast computation; (3) maxT sign-flip test
- **Intentionally excluded**: 去偏, closed testing decomposition (appendix), sequential testing, approximate perturbations

### System Overview

```
Input: Judge J, items {x_1,...,x_n}, K symmetry factors {f_1,...,f_K}
  ↓
Step 1: 对每个 item x_i 和每个 factor f_k，调用 J(x_i) 和 J(f_k(x_i))
        → 得到 paired differences Δ_{i,k} = J(x_i) - J(f_k(x_i))
        Total API calls: n × (K+1) [原始 + K 个变换]
  ↓
Step 2: 对每个 factor f_k，计算 factor-level statistic:
        T_k = |mean({Δ_{i,k}})| / (std({Δ_{i,k}}) / √n)   [studentized mean]
  ↓
Step 3: Omnibus statistic: T_max = max_k T_k
  ↓
Step 4: Sign-flip null: 随机翻转每个 Δ_{i,k} 的符号（同一 item 的所有 factor 同步翻转），
        重复 B=5000 次，得到 T_max 的 null distribution → p_omnibus
  ↓
Step 5: 如果 p_omnibus < α, 对每个 factor k 单独报告 adjusted p_k
        (maxT step-down: p_k = proportion of permutation T_max ≥ T_k)
  ↓
Output: (p_omnibus, {p_1,...,p_K}, effect sizes {mean(Δ_k)})
```

### Symmetry Factors (精确的 presentation symmetries)

仅包含满足 label-preserving 条件的精确变换：
1. **f_pos**: 答案位置交换 (Response A ↔ Response B) — pairwise 评测中
2. **f_anon**: 模型名称匿名化（移除或替换为通用标签）
3. **f_rubric**: Rubric 内评分维度顺序的随机重排

这三个 factor 是精确的 presentation symmetries：在理想无偏 judge 下，变换不应改变评估结果。

**Scope boundary**: g_lang（语言替换）和 paraphrase 等 approximate perturbations 被明确排除——它们不满足精确 label-preserving 条件，其统计 validity 需要额外假设。可作为 exploratory analysis 在附录中讨论。

### Core Mechanism: maxT Sign-Flip Test

**Null hypothesis H0**: 对所有 factor k 和所有 item i, E[Δ_{i,k}] = 0（judge 对 presentation symmetries 不变）

**Alternative H1**: 存在至少一个 factor k 使得 E[Δ_{i,k}] ≠ 0

**Test procedure**:
1. 计算观测到的 T_k 和 T_max
2. 生成 B=5000 个 sign-flip 样本：对每个 b ∈ {1,...,B}，独立抽取 ε_i ~ Rademacher(0.5) for i=1,...,n
   - 注意：同一 item 的所有 K 个 factor 使用相同的 ε_i（保持 item-level dependence structure）
   - 计算 T_k^(b) = |mean({ε_i · Δ_{i,k}})| / (std({ε_i · Δ_{i,k}}) / √n)
   - 计算 T_max^(b) = max_k T_k^(b)
3. p_omnibus = (1 + #{b : T_max^(b) ≥ T_max}) / (1 + B)

**Validity**: 在 H0 下，Δ_{i,k} 的符号分布是对称的（可交换性的直接推论）。Sign-flip randomization 精确保持这个对称性。FWER 控制不需要任何分布假设——它对有限样本精确成立。

**Decomposition**: 拒绝 H0 后，对每个 factor k 计算 adjusted p_k = (1 + #{b : T_max^(b) ≥ T_k}) / (1 + B)。这是 Westfall-Young maxT step-down procedure，继承 FWER 控制。

### Why maxT Over Bonferroni

关键优势不在于 maxT 的 FWER 控制更强（Bonferroni 同样控制 FWER），而在于 **power**：
- Bonferroni 对每个 factor 使用阈值 α/K → K 增大时 power 下降
- maxT 利用 factors 之间的相关结构 → 如果 T_k 们正相关（同一 judge 的不同偏置往往共现），effective threshold 高于 α/K
- 理论预测：当 K 个 T_k 的 equicorrelation ρ > 0 时，maxT 的 power 渐近等价于 Bonferroni at K_eff = K/(1 + (K-1)ρ) < K

### Operational Power Guide

给定期望效应量 δ（以 judge 输出标准差为单位），α=0.05，power=0.80：
- 单 factor (K=1): 需要 n ≈ (z_{0.975} + z_{0.80})² / δ² ≈ 8/δ² items
- 多 factor (K=3, ρ≈0.3): n ≈ 10/δ² items（仅比单 factor 多 25%，而非 3×）

这直接告诉用户：审计 3 种偏置的成本约为审计 1 种的 ~1.25×，而非 CALM 式的 3×。

### Failure Modes
1. **变换不精确 label-preserving**: 仅使用三种严格变换, 验证 10% 样本
2. **Power 不足**: 报告 minimum detectable effect size; 增大 n
3. **API 随机性**: 每个 (item, transform) pair 调用 3 次取均值; 残差方差纳入 σ_i

### Novelty and Elegance Argument
- **vs CALM**: CALM 做 K 次独立检测 + Bonferroni, SymmetryAudit 做一次 maxT + sign-flip; power gain 来自利用跨 factor 相关性
- **vs BiasScope**: SymmetryAudit 在精确 symmetries 上有 exact validity; BiasScope 在 approximate perturbations 上做 heuristic discovery; 互补不竞争
- **vs CyclicJudge**: SymmetryAudit 是 audit (检测), CyclicJudge 是 fix (去偏); 前者回答"有没有偏", 后者回答"怎么消除偏"
- **Focus**: 整篇论文只做一件事——maxT sign-flip test 用于 judge presentation-symmetry auditing

## Evaluation Sketch
- **验证方式**: (1) 合成实验: 在已知无偏 judge 上注入 position/anonymization/rubric bias, 测 power 和 FWER; (2) 真实审计: GPT-4o 在 MT-Bench 80 题上审计 3 个 symmetry factors
- **Key metric**: Power@FWER≤0.05 across effect sizes; 成本归一化的检测率 vs CALM-style Bonferroni
- **Success**: Power ≥ 0.8 at δ=0.3, FWER ≤ 0.05; 在 GPT-4o 上检测到显著 position bias
- **Failure**: Power < 0.5 或 FWER > 0.1

## Resource Estimate
- **Scale**: SMALL (3 person-weeks)
- **Compute**: LOW (CPU only; ~80 items × 4 transforms × 3 repeats = 960 API calls for pilot; ~320 items × 4 × 3 = 3840 for full)
- **Data**: Available (MT-Bench 80 items, Arena-Hard-Auto 500 items)
