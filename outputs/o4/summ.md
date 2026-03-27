# 方案总结（output4）

## 课题主题/方向
不确定性感知的 LLM-as-a-Judge / 自动评测：评测器的不确定性建模与风险控制（Uncertainty-aware LLM Evaluation）。

## 课题背景
随着 LLM-as-a-Judge 被广泛用于模型评测与排行榜构建，系统已经从“能不能打分”进入“打分是否可靠、风险是否可控”的阶段。当前方法多聚焦分数准确率或边际校准，但在真实部署中，关键决策是 top-k 晋级、模型替换、预算分配等系统级动作。这里存在两个核心缺口：第一，单点评分层面的不确定性不能直接传导为决策层安全保证；第二，judge 异质性（不同评审模型的严苛度/判别习惯差异）会导致“总体看起来校准、子群却严重失配”。因此，本课题以“决策风险可证书化”和“异质性下的失效与修复”为主轴，追求 ICML 可接受的理论-方法-实证一体化贡献。

## 10 个 Idea 的核心思想介绍
1. **IDEA-01: Decision-Conformal Leaderboards**  
   把 conformal 校准对象从单条分数转为 leaderboard 决策（如 top-k 晋级），直接对错误晋级风险给有限样本保证。

2. **IDEA-02: Rubric Copulas（多维联合不确定性）**  
   建模多维 rubric 评分之间的相关不确定性，避免“每维都校准但联合决策仍出错”的问题。

3. **IDEA-03: Hidden Heterogeneity Breaks Conformal**  
   证明 pooled conformal 在异质 judge 下会掩盖子群欠覆盖，并通过分层/Mondrian 校准修复条件覆盖。

4. **IDEA-04: Decompose-or-Escalate**  
   在 rubric 评测中按“维度”而不是“整题”选择升级人工评审，最大化单位成本风险下降。

5. **IDEA-05: Counterfactual Uncertainty Attribution**  
   用反事实干预分解不确定性的来源（位置偏置、知识缺口、任务歧义等），而非依赖 judge 文本解释。

6. **IDEA-06: Regret-per-Dollar Evaluation**  
   将评测预算分配建模为序贯决策，优先把预算投给能最大幅降低 leaderboard regret 的动作。

7. **IDEA-07: Cross-Lingual UQ Transfer**  
   研究不确定性信号是否比原始分数更易跨语言迁移，并以潜在难度锚点进行校准迁移。

8. **IDEA-08: Adversarial UQ Stress Testing**  
   设计语义保持攻击下的 UQ 压测，重点检验“被攻击时是否更自信地错”。

9. **IDEA-09: Training Judges to Abstain**  
   训练 judge 在高风险样本上学会“为正确原因拒判/升级”，优化 selective risk 与不确定性排序。

10. **IDEA-10: JudgeUQ-Bench**  
    构建面向 calibration/coverage/decision-risk 的专门基准，系统评估 judge 的不确定性质量而非只看准确率。

## 一段话总结核心思想
这套方案的核心思想是把“评测不确定性”从分数层面升级到决策层面：不仅要知道 judge 的分值是否准，更要知道在有限预算和异质评审条件下，排行榜决策是否可被统计保证。围绕这一点，方案先识别 pooled 校准在子群上的失效，再构建面向 top-k 晋级与风险控制的可证书化方法，形成“失效诊断 -> 条件修复 -> 决策保证”的完整研究链条。

## 2 个最好 Idea 的详细介绍

### 1) IDEA-03：Pooled Conformal Uncertainty for LLM Judges Is Misleading（最优先）
**定位**: 当前版本中最强主线（`IDEA_DISCOVERY_REPORT.md` 精炼分 8.2/10，推荐优先执行）。  

**核心问题**:
- 标准 pooled marginal conformal 只保证总体覆盖，可能在特定 judge/item 子群出现严重欠覆盖，导致部署风险不可见。

**方法主张**:
- 先做 heterogeneity-aware 审计，证明 pooled 校准的子群失效；
- 再按可观测 strata 做 Mondrian/分层重校准，实现更可信的条件覆盖。

**学术价值**:
- 把“marginal valid 但 deployment unsafe”的矛盾系统化并可量化；
- 为 judge 异质性与 conformal UQ 的结合提供可复用范式。

**可行性与资源匹配**:
- 主要是统计建模与重校准，不依赖大规模训练；
- 可在现有 judge 数据上快速复现与扩展。

**关键风险与应对**:
- 风险: within-judge 效应不显著或 strata 质量不足。  
- 应对: 设计 within-judge 对照、增强 difficulty proxy、报告负结果边界条件。

### 2) IDEA-01：Decision-Conformal Leaderboards（最强互补备选）
**定位**: 排行榜决策安全的直接方案（精炼分 7.6/10，工程与产业价值高）。  

**核心问题**:
- per-score 校准无法直接保证 top-k promotion 决策安全，错误晋升概率缺乏可解释证书。

**方法主张**:
- 在 top-k 边界 pair 的 margin 上进行 conformal 风险控制（决策层校准）；
- 采用三路分割和选择性认证，输出“哪些晋级可被认证、哪些需要追加评测”。

**学术价值**:
- 将 conformal 从预测任务推进到 leaderboard 关键决策任务；
- 提供 finite-sample 风险保证，连接统计可靠性与评测平台实践。

**可行性与资源匹配**:
- 主要依赖已有评测数据和校准过程，计算开销低；
- 可快速形成主实验与敏感性分析。

**关键风险与应对**:
- 风险: 证书可能过宽，影响实用性；理论上可能被质疑与 concentration 方法差异不够。  
- 应对: 强化 certification predicate、补充 impossibility 对照与证书宽度-错误率权衡实验。

## 结论
基于 `output4/IDEA_DISCOVERY_REPORT.md` 与 `output4/refine-logs/FINAL_PROPOSAL.md`，最优秀的两个方向是 **IDEA-03** 与 **IDEA-01**。推荐执行策略是以 IDEA-03 为主线（先做失效与修复），IDEA-01 为并行互补（给出决策层证书），两者可组合成一篇更完整的 ICML 论文叙事。