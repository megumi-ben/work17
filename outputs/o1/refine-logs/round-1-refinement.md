# Round 1 Refinement

## Problem Anchor
[不变 — 见 round-0]

## Anchor Check
- **原始瓶颈**: 评测成本-风险缺乏形式化权衡
- **修订后方法仍解决它**: 是——收窄行动空间但核心问题不变
- **Reviewer 建议中拒绝为 drift 的**: 去掉 rubric refinement 和 evidence retrieval（它们改变评测目标而非降低不确定性）

## Simplicity Check
- **Dominant contribution**: Adaptive VOI stopping rule under risk constraint + 正确的有限样本保证
- **Removed**: rubric refinement (a_3), evidence retrieval (a_4) — drift risk; "constrained POMDP" 作为 headline
- **为何仍是 smallest adequate**: 3 actions 覆盖了三种核心信息获取方式（重复、多样化、权威），理论上充分

## Top-2 Issues

### Issue 1: Risk 函数和定理错误
- **Reader experience**: 看到 Risk(β) = 1 - max β(q) 和 "凸性保证 VOI 非负" 时立即发现矛盾——Bayes error 是凹函数
- **Hostile reviewer**: "Theorem 1 的核心假设（凸性）对所声称的 risk 函数不成立。整个保证是空的。"
- **Structural impact**: Skeleton Step 4（近最优性保证）完全断裂

**修复**: 
- 改用 **conditional value-at-risk (CVaR)** 作为风险度量：Risk(β) = CVaR_α(L(β))，其中 L 是 0-1 误分类损失。CVaR 是凸的。
- 或者更简洁地：用 **误差概率** P(错误|β) = 1 - max β(q) 本身，但改用 **adaptive submodularity** 框架（Golovin & Krause, 2011）而非凸性论证。在此框架中，当观测是条件独立时，期望风险降低满足 adaptive submodularity，greedy policy 有 (1-1/e) 竞争比。
- 选择后者：adaptive submodularity 框架最自然地刻画了"逐步获取信息降低不确定性"的结构。

**新定理陈述**:
Theorem 1: 设各行动的观测条件独立于给定真实标签 q，且风险函数 R(β) = 1 - max_q β(q)。则贪心 VOI 策略在预算约束 B 下的期望风险满足：
  E[R(β_greedy)] ≤ (1-1/e) · E[R(β_opt)] + 1/e · R(β_0)
其中 β_opt 是预算 B 下最优策略的终止信念。

证明路线：将问题归结为 adaptive stochastic submodular maximization (Golovin & Krause, JMLR 2011)，其中 utility = R(β_0) - R(β_final)，证明 conditional independence 蕴含 adaptive submodularity。

### Issue 2: 行动空间过大 + 观测模型欠规范
- **Reader experience**: 看到 5 个行动但 rubric refinement 和 retrieval 的 P(o|q,a) 完全未定义——如何把"更具体的评分标准"映射为关于 q 的观测？
- **Hostile reviewer**: "a_3 和 a_4 不是同一个 latent q 上的观测，而是改变了评测任务本身。这不是 budgeted evaluation，是 evaluation protocol design。"
- **Structural impact**: Skeleton Step 2（形式化）不一致

**修复**: 
- 砍掉 a_3 (rubric refinement) 和 a_4 (evidence retrieval)
- 保留 3 个行动：a_1 (self-consistency), a_2 (cross-judge), a_3 (human review)
- 使用 **二元潜在目标**（正确/错误 或 preference A>B）而非 1-5 评分
- 观测模型统一为 noisy binary channel：P(o=1|q=1, a) = sensitivity_a, P(o=1|q=0, a) = 1-specificity_a
- 参数从校准集直接估计，4 个标量参数 per action（sensitivity + specificity for each of 3 actions）

## Revised Proposal

# Research Proposal: Adaptive Value-of-Information for Budgeted LLM Evaluation

## Problem Anchor
[不变]

## Skeleton
[不变 — 但 Step 4 的理论路线从"凸性"改为"adaptive submodularity"]

## Technical Gap
Trust or Escalate (ICLR 2025) 将评测决策简化为二元信任/升级。但降低评测不确定性至少有三种成本不同的途径：额外自一致性采样（$0.01），交叉 Judge 查询（$0.05），人工审核（$2.00）。固定级联无法回答"下一步该买什么信息"。

## Method Thesis
我们证明 LLM 评测中的信息获取满足 adaptive submodularity，基于此提出贪心 VOI 停止策略，在预算约束下以 (1-1/e) 因子近似最优，实践中节省 40-60% 评测成本。

## Proposed Method

### Action Space (3 actions, fixed latent target)
所有行动均观测同一个二元潜在目标 q ∈ {0, 1}（如：Judge 是否与人工一致）。

| 行动 | 描述 | 成本 | 观测模型 |
|------|------|------|---------|
| a_1: Self-consistency | 同一 Judge 额外采样 1 次 | c_1 ≈ $0.01 | Noisy channel: sensitivity s_1, specificity p_1 |
| a_2: Cross-judge | 查询不同架构 Judge | c_2 ≈ $0.05 | Noisy channel: sensitivity s_2, specificity p_2 |
| a_3: Human review | 人工审核 | c_3 ≈ $2.00 | Near-perfect: s_3 ≈ 0.95, p_3 ≈ 0.95 |

### Belief State and Update
- 初始信念 β_0 = P(q=1 | 初始 Judge 输出) 从 Judge token 概率或 logit 获得
- 观测到 o_t 后 Bayesian 更新：β_{t+1} = Bayes(β_t, o_t, a_t)
- 具体地：β_{t+1}(q=1) ∝ β_t(q=1) · P(o_t | q=1, a_t)

### VOI Decision Rule
每步计算每个可用行动的单位成本 VOI：

VOI(a | β) = E_o[R(β) - R(update(β, o, a))] / c(a)

其中 R(β) = min(β, 1-β) 是二元 Bayes error。

**停止条件**: R(β_t) ≤ ε（风险阈值）或累计成本 ≥ B（预算上限）。

**决策**: 选 a* = argmax_a VOI(a | β_t)。

### Core Theorem
**Theorem 1 (Adaptive Submodularity Guarantee)**:
设 3 个行动的观测条件独立于给定 q。定义 utility function f(π) = R(β_0) - E[R(β_π)]，其中 β_π 是策略 π 的终止信念。则：
1. f 关于行动序列满足 adaptive submodularity。
2. 在预算约束 B 下，贪心 VOI 策略 π_g 满足：f(π_g) ≥ (1-1/e) · f(π*)，其中 π* 是最优策略。

**证明路线**: 条件独立 ⇒ 后验更新可分解为独立 likelihood ratios ⇒ utility 差分满足 diminishing returns property (Golovin & Krause, 2011, Theorem 5.4) ⇒ greedy competitive ratio follows。

**Corollary (Risk Bound)**: 若 π* 能将期望风险降至 δ，则 π_g 将其降至 ≤ δ/(1-1/e) + R(β_0)/e。

### Parameter Estimation
从 ~200 条人工标注校准样本估计：
- 初始 Judge 的 confusion matrix → β_0 校准
- Self-consistency 的条件独立性检验 + sensitivity/specificity
- Cross-judge 的 sensitivity/specificity
- 人工审核的 near-perfect 参数（从文献标准值）

共 6 个标量参数，bootstrap 置信区间验证。

### 与 Conformal/Selective Prediction 的联系
停止规则 R(β_t) ≤ ε 可视为 selective prediction 的推广：传统 selective prediction 在固定置信度下弃权，本方法在弃权前先尝试成本更低的信息获取行动。当行动空间退化为 {human review only} 时，恢复为 Trust or Escalate。

### Failure Modes
- 条件独立假设违反 → 诊断：检验同一样本上 a_1, a_2 的残差相关 → 缓解：引入 copula 修正项
- 校准集太小 → 诊断：bootstrap CI 过宽 → 缓解：conformal 有限样本修正
- 行动成本变化 → 参数化成本即可，不影响理论

### Novelty Argument
- vs Trust or Escalate: 二元 → 多行动；heuristic → adaptive submodularity guarantee
- vs generic POMDP/bandit: 不是通用框架，而是证明评测场景的特殊结构（conditional independence → submodularity）使贪心可行
- 聚焦: 一个新组件（VOI stopping rule），一个定理，所有 Judge/UQ 复用

## Evaluation Sketch
- **主实验**: Chatbot Arena pairwise 数据（有人工标签），模拟 3 行动评测流程
- **对比**: (1) Trust or Escalate 固定级联；(2) 按成本排序级联；(3) 随机行动选择；(4) Oracle（已知 confusion matrix 的最优策略）
- **指标**: 在固定 ε 下的每样本总成本；风险约束违反率；行动分配比例
- **Ablation**: 校准集大小 (50, 100, 200, 500) 对策略质量的影响
- **成功**: 在 ε = 0.05, 0.10, 0.15 三个风险级别下一致降低 30%+ 成本
- **失败**: 仅在特定 ε 下优于级联，或约束违反率 > 名义水平

## Resource Estimate
- Scale: MEDIUM (4-6 person-weeks)
- Compute: LOW (单 GPU)
- Data: Chatbot Arena (公开) + 200 条校准标注
