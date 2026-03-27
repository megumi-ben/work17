# 方案总结（10个 Idea + Top2）

## 课题主题/方向
本轮课题聚焦于**评测器的不确定性建模与风险控制（Uncertainty-aware LLM Evaluation）**。核心问题是：在 LLM-as-a-Judge 场景下，如何在成本受限条件下可靠识别评测不确定性、控制误判风险，并实现可部署的在线稳健评测。

## 课题背景
随着 LLM 评测器被广泛用于自动对齐评估、开放生成打分和多轮对话质检，传统“单次打分 + 固定阈值”的方案暴露出三类瓶颈：条件覆盖失效、漂移下静默失准、以及多信息源评测成本失控。现有工作多解决其中单点问题（如校准、弃权、融合、去偏），缺少统一的风险控制框架和序贯决策机制。该方向的学术价值在于把评测器从“静态分数器”升级为“可校准、可监控、可预算优化”的决策系统。

## 10个 Idea 的核心思想介绍
1. **IDEA-01 Worst-Slice Conformal Calibration**：在最差子群上做条件化 conformal 校准，修复边际有效但局部失效的问题。
2. **IDEA-02 Turnwise Risk Budgets**：建模多轮对话中不确定性的逐轮传播，并在关键轮次分配审核预算。
3. **IDEA-03 Covariate-Conditioned Debiasing**：将 Judge 误差建模为协变量条件函数，实现异质偏差校正。
4. **IDEA-04 Correlation-Aware Aggregation**：考虑评测器错误相关性，避免“更多 Judge 反而更差”的集成退化。
5. **IDEA-05 Conformal Critique Sets**：将开放生成评测从标量分数转为“可覆盖真实缺陷的 critique 集合”预测。
6. **IDEA-06 Value-of-Information Control**：把评测动作（额外采样、跨 Judge、人工）统一成 VOI 序贯决策，最优分配预算。
7. **IDEA-07 Asymmetric Harm-Conformal Evaluation**：按危害不对称性做风险校准，使高风险误放行成本被显式控制。
8. **IDEA-08 Anytime-Calibrated Judges under Drift（CalibWatch）**：通过 e-process 在线监测校准漂移，触发式重校准而非固定周期重标注。
9. **IDEA-09 Counterfactual Decomposition of Uncertainty**：用反事实干预分解不确定性来源（语义歧义/评分规则不足/模型能力不足）。
10. **IDEA-10 Shared Latent Utility Model**：统一 pointwise 与 pairwise judging 为同一潜在效用的噪声观测问题。

## 一段话总结10个 Idea 的总体核心思想
这 10 个 idea 的共同主线是：把“评测误差”从一个静态统计量，升级为可分解、可决策、可在线控制的动态风险对象。它们从四个层面形成闭环：校准层（worst-slice、harm-aware、conformal sets）、结构层（相关误差与潜在效用统一建模）、决策层（VOI 预算分配）、时序层（多轮传播与漂移监控）。整体目标是在有限标注和有限预算下，获得对评测风险的可证明控制，而不是仅追求平均准确率提升。

## 最优秀的两个 Idea（详细介绍）

### Top 1: IDEA-08 CalibWatch（Anytime-Calibrated LLM Judges Under Drift）
- **入选理由**：在最终报告中作为首推方案，精炼分数最高（8.0/10），且最贴合真实生产痛点。
- **核心问题**：Judge 校准会因 prompt、模型版本或数据分布变化而静默失效，固定周期重校准要么太贵要么太慢。
- **核心创新**：
  - 在校准残差上维护 witness-based e-process，做 anytime-valid 漂移检测；
  - 用 alpha-spending 支持无限次重校准触发；
  - 目标是最小检测延迟并维持风险控制，而非仅离线校准分数。
- **方法价值**：将“评测器校准”从一次性离线步骤变成在线监控系统，理论上连接序贯检验与风险控制。
- **资源要求**：中等（主要是在线模拟与校准实验），不依赖大规模训练，适合中等算力与有限标注预算。
- **主要风险**：minimax delay 下界证明与真实漂移模拟的外部效度需进一步打磨。

### Top 2: IDEA-06 Adaptive VOI for Budgeted Evaluation
- **入选理由**：筛选阶段综合分最高（7.8），精炼后仍保持高质量（7.4/10），工程可落地性强。
- **核心问题**：评测不确定时，不应只在“信任或人工升级”之间二选一，而应在多种信息获取动作间做最优选择。
- **核心创新**：
  - 将评测流程建模为多行动序贯决策（self-consistency、跨模型 Judge、人工审核等）；
  - 以 VOI/cost 比值做贪心选择，并在 adaptive submodularity 假设下给出近似最优保证；
  - 结合 conformal 阈值实现风险约束下的预算最优停止。
- **方法价值**：把 selective prediction 的二元范式扩展为统一评测预算控制框架，具备直接产业价值。
- **资源要求**：中低到中等（单 GPU + API 调用可完成核心实验），适合快速做高质量实证。
- **主要风险**：adaptive submodularity 的证明边界与条件独立假设在实际数据中的满足程度。

## 结论
若目标是优先冲击 ICML 并贴近真实部署场景，建议主线推进 **IDEA-08（CalibWatch）**；若目标是快速形成“理论可证 + 工程可落地”的风险-成本优化论文，**IDEA-06（Adaptive VOI）**是最稳并行方案。二者组合可形成完整叙事：先保证评测系统在漂移下不失准，再在此基础上实现预算最优决策。