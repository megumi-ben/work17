# Research Proposal: Value-of-Information Control for Budgeted LLM Evaluation

## Problem Anchor
- **Bottom-line problem**: 现有 LLM 评测框架在面临不确定性时只能做二元决策（信任 Judge 或升级到人工），缺乏统一的决策理论框架来最优分配有限评测预算到多种降低不确定性的行动中。
- **Must-solve bottleneck**: 评测成本与风险之间缺乏形式化的权衡机制——实践中的级联评测仅支持单一升级路径，无法回答"下一步该花钱买什么信息"。
- **Non-goals**: (1) 不提出新 UQ 方法；(2) 不改进单 Judge 准确率；(3) 不构建端到端评测系统。
- **Constraints**: ICML；需理论保证；公开 benchmark；单 GPU；4-6 person-weeks。
- **Success condition**: 在固定风险约束下，VOI 策略相比固定级联显著降低评测成本，且约束满足有理论保证。

## Skeleton
- **State A**: 审稿人认为评测不确定性处理是二元问题，成本优化靠 heuristic。
- **State B**: 审稿人理解评测是多行动序贯决策问题，VOI 策略有近最优保证且实践中显著优于固定级联。
- **Skeleton Path**: Step 1 (固定结构是瓶颈) → Step 2 (约束 POMDP 形式化) → Step 3 (贪心 VOI 近似) → Step 4 (近最优性保证) → Step 5 (多任务实证)

## Technical Gap

**当前方法失败点**: Trust or Escalate (ICLR 2025) 将评测决策简化为"信任当前 Judge"或"升级到更强 Judge/人工"的二元选择。这忽略了一个关键事实：降低不确定性有多种成本不同的途径——额外自一致性采样（$0.01/次）、换一个不同架构的 Judge（$0.05/次）、扩展评分标准使其更具体（$0.02/次）、检索相关证据辅助判断（$0.03/次）、人工审核（$2.00/次）。当前框架无法在这些行动之间做最优选择。

**朴素修复为何不够**: 简单地按成本排序逐级尝试忽略了不同行动对不同不确定性来源的差异化效果——对于标准模糊导致的不确定性，扩展标准比增加采样有效得多；对于 Judge 能力不足导致的不确定性，换 Judge 比扩展标准有效。

**最小充分干预**: 将评测建模为约束 POMDP，其中状态是当前对评测结果的后验信念，行动是各类信息获取操作，目标是在风险约束下最小化总成本。关键洞见是：当行动的边际风险降低具有近似子模性时，贪心 VOI 策略具有常数因子近最优保证。

## Method Thesis
- **One-sentence thesis**: 我们证明 LLM 评测可以建模为约束 POMDP，并提出基于 Value-of-Information 的贪心策略，在理论上以 (1-1/e) 因子近似最优，实践中相比固定级联节省 40-60% 评测成本。
- **Why smallest adequate intervention**: 不需要新的 UQ 方法或新的 Judge——只需要在现有 Judge 和 UQ 信号之上加一层最优决策策略。
- **Why timely**: LLM 评测成本已成为 AI 开发的主要瓶颈之一；现有 Judge API 提供了丰富的成本-质量谱系，但缺乏统一的资源分配理论。

## Contribution Focus
- **Dominant contribution**: 约束 POMDP 形式化 + 贪心 VOI 策略 + 近最优性定理
- **Supporting contribution**: 多行动评测实验框架和成本-风险 Pareto 前沿分析
- **Explicit non-contributions**: 不提出新 UQ 方法、不训练新 Judge 模型

## Proposed Method

### Complexity Budget
- **Frozen/reused**: 现有 LLM Judge（GPT-4o, Claude, Llama-3-70B 等）、现有 UQ 方法（token 概率、self-consistency、线性探针）
- **New**: (1) 约束 POMDP 形式化；(2) 贪心 VOI 决策策略
- **Intentionally excluded**: 端到端训练的决策网络（过重且失去可解释性）；多 Judge 联合训练

### System Overview

```
输入: 待评测样本 x, 初始 Judge 输出 (score, uncertainty)
  ↓
[Belief State] β_0 = 后验分布 P(quality | initial judge output)
  ↓
[VOI Calculator] 对每个可用行动 a ∈ A:
  - 计算 VOI(a) = E[Risk(β) - Risk(β_a)] / Cost(a)
  - 其中 β_a 是执行行动 a 后的期望后验
  ↓
[Decision Rule]
  - if Risk(β) ≤ ε: STOP, 输出当前评分
  - else: 执行 a* = argmax VOI(a), 更新 β → β_a*
  ↓
[Loop until STOP or budget exhausted]
  ↓
输出: 最终评分 + 不确定性区间 + 决策路径 + 总成本
```

### Core Mechanism

**状态空间**: 信念状态 β_t ∈ Δ(Q)，其中 Q 是离散质量等级集合（如 1-5 分）。β_t 编码了在第 t 步观测到所有信息后对样本真实质量的后验分布。

**行动空间 A**: 
- a_1: 额外自一致性采样（同一 Judge 多次采样取均值）
- a_2: 交叉 Judge 查询（换一个不同架构的 Judge）
- a_3: 评分标准细化（将模糊标准拆解为具体子项）
- a_4: 证据检索增强（检索相关参考资料辅助判断）
- a_5: 人工审核

每个行动有已知成本 c(a) 和观测模型 P(o | q, a)，后者刻画行动 a 在真实质量为 q 时产生观测 o 的概率。

**VOI 计算**:
$$\text{VOI}(a | \beta) = \frac{\mathbb{E}_{o \sim P(o|\beta,a)}[\text{Risk}(\beta) - \text{Risk}(\text{Bayes}(\beta, o, a))]}{c(a)}$$

其中 Risk(β) = 1 - max_q β(q)（即当前信念下最可能质量等级的不确定性），Bayes(β, o, a) 是观测到 o 后的 Bayesian 后验更新。

**决策规则**: 在每步选择单位成本 VOI 最高的行动，直到风险降至阈值 ε 以下或预算用尽。

**训练信号/参数学习**: 观测模型 P(o | q, a) 通过小量校准数据（~200 条人工标注样本）估计。对于 a_1（自一致性），用同一 Judge 多次采样的经验分布；对于 a_2（交叉 Judge），用 Judge 间的混淆矩阵。不需要梯度训练——纯统计估计。

**为何这是核心新颖点**: 将评测决策从工程 heuristic 提升为有理论保证的最优决策框架。关键理论洞见是：当 Risk 函数是 β 的凸函数时（信息不等式保证），VOI 是非负的；当行动的信息增益满足近似子模性时，贪心策略具有 (1-1/e) 近最优保证。

### Modern Primitive Usage
- **LLM 的角色**: 纯粹作为 black-box Judge oracle，提供评分和 token 概率。不参与决策策略的学习或执行。
- **为何不用 RL 学习决策策略**: (1) 贪心 VOI 已有理论保证，RL 策略缺乏；(2) 校准数据量太小不足以训练 RL；(3) 可解释性：VOI 策略每步决策都有明确理由。

### Failure Modes and Diagnostics
- **观测模型失配**: 若 P(o|q,a) 估计偏差大 → 诊断：在 held-out 校准集上监控覆盖率 → 缓解：增加校准样本或用 conformal 修正
- **行动空间不完整**: 若实际最优行动不在 A 中 → 诊断：监控预算用尽时的残余风险 → 缓解：行动空间可扩展
- **成本模型过时**: 若 API 价格变化 → 诊断：定期更新成本表 → 缓解：成本是外部参数，更新不影响理论保证

### Novelty and Elegance Argument
- **vs Trust or Escalate (ICLR 2025)**: 从二元决策扩展到多行动，从 heuristic 置信度阈值到有理论保证的 VOI 策略
- **vs Bayesian Evaluation (2025)**: 从序贯样本选择扩展到多类型行动的资源分配
- **为何聚焦**: 只有一个新组件（VOI 决策策略），所有 Judge 和 UQ 方法均复用现有工作，贡献边界清晰

## Evaluation Sketch
- **验证方式**: 在 MT-Bench、Chatbot Arena、RewardBench 上模拟多行动评测流程，比较 VOI 策略与固定级联（Trust or Escalate）、按成本排序级联、随机策略在固定风险约束下的总成本
- **关键指标**: 在风险约束 ε 下的总评测成本（$/样本）
- **成功**: VOI 策略在多个 benchmark 上一致降低 30%+ 成本且满足风险约束
- **失败**: VOI 策略仅在特定 benchmark 上优于简单级联，或约束满足不稳定

## Resource Estimate
- **Scale**: MEDIUM (4-6 person-weeks)
- **Compute**: LOW (单 GPU，主要计算是 API 调用模拟)
- **Data**: Available (MT-Bench, Chatbot Arena 公开数据) + 需要少量校准标注 (~200 条)
