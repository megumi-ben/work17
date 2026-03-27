# 方案总结（o20）

## 课题主题/方向
面向意图遗漏型幻觉（intent omission hallucination）的约束覆盖建模：研究 LLM 在多约束指令下为何会遗漏用户要求、如何提前预测遗漏、以及如何从理论与方法上给出可验证的改进路径。

## 课题背景
当前多约束指令跟随的主流评测多是后验打分，缺少对“生成过程中遗漏风险”的在线刻画；同时，现有方法常默认约束彼此独立，且把遗漏一概当作错误，忽略了预算约束下的理性取舍。该方向的价值在于：既可形成低资源可复现的分析型研究（适合中小算力团队），又有潜力产出 ICML/ICLR/NeurIPS 关注的机制性或理论性贡献。

## 一段话总结10个idea的核心思想
这 10 个 idea 共同围绕一个主线展开：把“是否遗漏用户意图”从事后现象转化为可建模、可预测、可证明的问题，其中一类工作尝试直接优化覆盖（如集合覆盖解码、反事实可恢复性搜索、Shapley 奖励），一类工作聚焦机制与结构（如约束依赖图、跨粒度覆盖格、残差回路分析、工作记忆调度），另一类工作给出问题边界（预算前沿与 prefix-local 不可能性）；整体目标是在低成本实验条件下建立“检测-解释-干预-理论下界”闭环，为多约束生成的可靠性提供统一研究框架。

## 10个idea的核心思想介绍
1. IDEA-01 Soft Set-Cover Decoding for Intent Coverage
通过“加权集合覆盖”替代纯 token 似然作为解码目标，优先生成能新增约束覆盖的内容，从解码阶段直接抑制意图遗漏。

2. IDEA-02 Constraint Hazard Functions / Online Omission Forecasting
把每个约束的最终遗漏看作可提前预警的风险事件，利用生成中隐状态对“终态遗漏概率”做在线逐约束预测。

3. IDEA-03 Closure-Aware Constraint Graphs
把约束组织为带蕴含/冲突/条件关系的图结构，在图闭包上计算覆盖率，避免把“已蕴含项”或“互斥项”误判为遗漏。

4. IDEA-04 The Budgeted Coverage Frontier
把遗漏从绝对错误重定义为预算约束下的覆盖-连贯性权衡，构建 Pareto 前沿来判断模型输出是“真实次优”还是“预算理性”。

5. IDEA-05 Residual Omission Circuits in Text LLMs
从机制解释角度分析遗漏来源：检验是否是残差流中的约束信息衰减，而非注意力本身导致遗漏。

6. IDEA-06 Counterfactual Recoverability Search
在搜索时评估候选 token 对“剩余约束可恢复性”的影响，提前剪枝会导致后续不可满足的生成路径。

7. IDEA-07 Coverage Lattice for Cross-Granularity
统一 token/span/sentence/document 多粒度覆盖，用格结构解释“某一粒度提升为何会损伤另一粒度”的系统性偏差。

8. IDEA-08 Shapley Coverage Rewards for RL Against Omission
用近似 Shapley 边际贡献分配覆盖奖励，解决多约束场景下 RL 的 credit assignment 问题，降低遗漏与冗余。

9. IDEA-09 Adaptive Constraint Refresh as Working-Memory Scheduling
把约束维护视为工作记忆调度，仅动态刷新高风险约束，避免机械重复全部约束带来的上下文稀释。

10. IDEA-10 Prefix-Only Impossibility of Omission Detection
给出理论下界：仅依赖 prefix 局部可观察信息的检测器，无法在某些自然指令族上稳定低误差预测终态遗漏。

## 最优秀的两个idea（详细介绍）

### 1) IDEA-02: Online Omission Forecasting via Constraint-Aligned Hidden-State Probes（推荐 #1）
- 为什么最好:
综合评分与 IDEA-10 并列第一，但可行性更高（3-4 人周、低到中等算力），能快速形成“可发表的正/负结果”。
- 关键问题:
能否在生成尚未结束时，提前判断“哪个约束最终会被遗漏”。
- 方法核心:
将约束文本编码为向量，与当前时刻隐状态做共享低秩双线性交互，输出逐约束遗漏风险分数；本质是在线风险探针而非后验分类器。
- 实验设计亮点:
在 FAITHQA 多约束查询上做 time-dependent AUROC/AUPRC（t/T=0.25/0.5/0.75），并与 entropy、attention、静态 prompt-only 等基线比较，直接验证“隐状态在线信息增量”。
- 学术与应用价值:
若效果显著，证明遗漏有可提前识别的前兆；若效果不显著，也能给出“在线预测信号不足”的强负结果。两种结果都对后续方法设计有指导意义。

### 2) IDEA-10: The Prefix Locality Barrier（推荐 #2）
- 为什么最好:
理论上最有上限，审稿模拟中理论评审给出 Strong Accept 倾向；若定理成立，属于可长期引用的基础结论。
- 关键问题:
“只看 prefix 的检测器”是否从信息论上就存在不可突破的误差下界。
- 方法核心:
构造自然 substitution-type 指令族，并基于 Le Cam 方法证明下界：在可观察序列近似不可区分但终态遗漏集合可分歧的条件下，任何 prefix-local 检测器都存在非平凡最小误差。
- 实验设计亮点:
用匹配指令对和两样本检验验证“可观察不可区分性”，再以极简 stateful 跟踪器展示与 prefix-local 检测器的可测性能差距。
- 学术与应用价值:
把“遗漏检测困难”从经验现象升级为可证明边界，直接为后续架构设计给出方向：需要显式 coverage state，而不是继续堆叠 prefix-local 打分器。

## 结论
本批 10 个 idea 已形成“实证先行 + 理论兜底”的组合路径：优先以 IDEA-02 快速建立在线遗漏预测证据，再以 IDEA-10 给出可证明的能力边界。该组合在资源受限场景下可执行性高、叙事完整、并具备冲击 ICML/NeurIPS/ICLR 的潜力。