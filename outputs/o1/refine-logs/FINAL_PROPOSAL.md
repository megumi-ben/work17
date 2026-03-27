# Research Proposal: Adaptive Value-of-Information for Budgeted LLM Evaluation

## Problem Anchor
- **核心问题**: 现有 LLM 评测框架在面临不确定性时只能做二元决策（信任 Judge 或升级到人工），缺乏统一的决策理论框架来最优分配有限评测预算到多种降低不确定性的行动中。
- **必须解决的瓶颈**: 评测成本与风险之间缺乏形式化的权衡机制。
- **Non-goals**: 不提出新 UQ 方法、不改进 Judge 准确率、不构建端到端系统。
- **Constraints**: ICML；需理论保证；公开 benchmark；单 GPU；4-6 person-weeks。
- **成功条件**: 在固定风险约束下，VOI 策略相比固定级联显著降低评测成本，且有理论保证。

## Skeleton
- **State A**: 审稿人认为评测不确定性处理是二元问题（信任/升级），成本优化靠 heuristic。
- **State B**: 审稿人理解评测是多行动序贯决策问题，异构 Judge channels 的信息获取满足 adaptive submodularity，贪心 VOI 策略有理论保证且实践中显著优于固定级联。
- **Path**: 固定结构是瓶颈 → 异构 Judge channels 形式化 → 贪心 VOI 近似 → Adaptive submodularity 保证 → 多任务实证

## Technical Gap

Trust or Escalate (ICLR 2025) 将评测决策简化为二元信任/升级。但降低评测不确定性至少有三种成本不同的途径：self-consistency 批采样（$0.05），交叉架构 Judge 查询（$0.05），人工审核（$2.00）。固定级联无法回答"给定当前信念状态，下一步该买什么信息"。关键洞见：最优行动随信念状态剧烈变化——低置信区域适合 cross-judge（多样化视角），中等置信区域适合 self-consistency（巩固信号），极端不确定才需人工。

## Method Thesis

LLM 评测中异构 Judge channels 的信息获取满足 adaptive submodularity。贪心 VOI 策略在固定预算下以 (1-1/e) 因子近似最优地降低评测风险。实践中在固定风险约束下节省 40-60% 评测成本。

## Contribution Focus
- **Dominant contribution**: Adaptive VOI stopping rule for heterogeneous judge channels + adaptive submodularity 证明
- **Supporting contribution**: Conformal-calibrated stopping threshold 提供有限样本风险保证
- **Explicit non-contributions**: 不训练新模型、不提出新 UQ 方法

## Formal Setup

**潜在目标**: q ∈ {0, 1} — 被评测样本的真实二元质量标签（如 Chatbot Arena 中的真实 pairwise preference）。

**初始信念**: β_0 = σ(w · logit_judge + b)，通过 Platt scaling 在 ~200 条人工标注校准样本上校准，得到 P(q=1|x)。

**行动空间**（3 个异构 Judge channels）:

| 行动 | 描述 | 成本 | 观测 |
|------|------|------|------|
| a_1: SC-5 | Self-consistency: 5 次采样，多数投票 → 二元 | $0.05 | Noisy binary: (s_1, p_1) 从校准集估计 |
| a_2: Cross-judge | 不同架构 Judge → 二元 | $0.05 | Noisy binary: (s_2, p_2) 从校准集估计 |
| a_3: Human | 专家人工审核 → 二元 | $2.00 | 近完美 oracle |

每个行动产生一个二元观测 o ∈ {0, 1}。观测条件独立于给定 q（依据：行动使用独立信息源——不同采样/不同模型/人类）。

**后验更新**: 标准 Bayesian：β_{t+1}(q=1) ∝ β_t(q=1) · P(o_t|q=1, a_t)。

**风险函数**: R(β) = min(β, 1-β) — MAP 决策下的误分类概率。

**VOI 计算**:
$$\text{VOI}(a|\beta) = \frac{\mathbb{E}_o[R(\beta) - R(\text{Bayes}(\beta, o, a))]}{c(a)}$$

**贪心决策**: a* = argmax_a VOI(a|β_t)。

**停止条件**: R(β_t) ≤ ε̂，其中 ε̂ 是 conformal-calibrated 阈值，确保 P(misclassification) ≤ ε 在有限校准集上成立。

## Core Theorem

**Theorem 1 (Adaptive Submodularity)**:
定义 utility f(π) = R(β_0) - E[R(β_π)]，其中 β_π 是策略 π 的终止信念。在条件独立假设下，f 关于行动序列满足 adaptive submodularity。贪心 VOI 策略在预算约束 B 下满足：

f(π_greedy) ≥ (1-1/e) · f(π*)

**证明路线**: 条件独立 ⇒ 后验更新可分解为独立 likelihood ratios ⇒ diminishing returns property (Golovin & Krause, JMLR 2011, Theorem 5.4)。

**注**: 固定风险下的成本保证作为经验结果呈现（cost-risk Pareto 前沿），不作为定理声称。这避免了 budget-coverage duality 的技术困难，同时保持定理的正确性。

## 参数估计
从 ~200 条人工标注校准样本估计：
- Platt scaling 参数 (w, b) → β_0 校准
- 每个行动的 sensitivity / specificity → 6 个标量参数
- Bootstrap 95% CI 验证参数稳定性
- Conformal quantile 校准停止阈值 ε̂

## 与 Selective Prediction 的关系
当行动空间退化为 {人工审核}，本框架恢复为 Trust or Escalate。本方法严格推广了 selective prediction：在弃权（送人工）之前先尝试成本更低的信息获取行动。

## 关键设计决策
- **为何不用 RL**: 贪心 VOI 有形式化保证；RL 没有；校准数据太小
- **为何二元不用序数**: 更清晰的理论；对 pairwise/correctness 评测足够
- **为何 3 个行动**: 最小充分集，覆盖重复/多样化/权威三个维度；rubric refinement 和 retrieval 会改变潜在目标（drift）
- **为何 conformal 停止**: 有限样本保证，无分布假设

## 失败模式与诊断
- **条件独立违反** → 检验 a_1, a_2 的残差相关 → 引入 copula 修正
- **校准集过小** → bootstrap CI 过宽 → 增大校准集或用更保守的 conformal 修正
- **成本变化** → 参数化成本表，更新不影响理论

## Novelty Argument
- **vs Trust or Escalate**: 二元 → 多行动；heuristic 阈值 → 有理论保证的 VOI
- **vs 通用 VOI/Bayesian optimization**: 不是通用框架应用，而是证明 LLM 评测的特殊结构（异构 Judge channels + 条件独立）使 adaptive submodularity 成立
- **核心新发现**: 最优行动随信念状态剧烈变化——这不是直觉上显然的，它反驳了"固定级联就足够"的默认信念

## Evaluation Sketch
- **数据**: Chatbot Arena pairwise 数据（公开，有真实人工标签）
- **协议**: 每个样本从初始 Judge 开始，运行 adaptive VOI，记录总成本和最终决策
- **Baselines**: (1) Trust-or-Escalate；(2) 按成本排序级联；(3) 随机行动；(4) Oracle
- **指标**: 在 ε ∈ {0.05, 0.10, 0.15} 下的每样本平均成本；实际违约率；行动分配比例
- **Ablation**: 校准集大小 {50, 100, 200, 500}
- **附加**: cost-risk Pareto 前沿；信念状态-行动选择可视化（可解释性）
- **成功**: 多个 ε 水平下一致降低 30%+ 成本且违约率 ≤ 名义水平
- **失败**: 仅在特定 ε 下优于级联，或违约率显著超名义

## Resource Estimate
- **Scale**: MEDIUM (4-6 person-weeks)
- **Compute**: LOW (单 GPU，主要是 API 调用模拟)
- **Data**: Chatbot Arena (公开) + ~200 条校准标注
