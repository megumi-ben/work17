# Refinement Report — IDEA-04: Faithfulness Is Not a Direction

**问题**: 线性探针假设 CoT 忠实性是线性可分方向，但忠实性可能是 feature interactions 编码的关系属性
**初始方案**: 用预训练 SAE 分离 answer-belief 和 narrative features，构建稀疏 interaction 分类器对比线性探针
**日期**: 2026-03-18
**轮次**: 3 / 3 (MAX_ROUNDS)
**最终评分**: 7.3 / 10
**最终裁决**: REVISE

注意: 达到 MAX_ROUNDS (3) 但未达到评分阈值 (9/10)。最佳评分: 7.3/10 来自 Round 3。使用该版本（含 Round 3 修正）作为最终提案。

## Problem Anchor
线性探针在 CoT 忠实性检测上广泛使用，但其隐含假设——忠实性是线性可读方向——从未被正式测试。如果忠实性本质上编码在 answer-belief × narrative-style 的特征交互中，线性探针会系统性地遗漏关键信号。本工作在 SAE feature 空间上构建稀疏二次读出，与线性探针在同一受控设置下对比，揭示表示结构的本质。

## Skeleton
State A → State B: 从"忠实性是线性可读方向"到"behavioral faithfulness (non-rationalization) 由稀疏 feature interactions 编码，线性探针系统性地不足"
Path: 线性探针表现落后于稀疏二次读出 → 忠实性是关系属性 → SAE 分离特征 → interaction 模型超越线性 → 跨任务优势保持

## Output Files
- Score history: refine-logs/score-history-idea04.md
- Review summary: refine-logs/REVIEW_SUMMARY_IDEA04.md
- Final proposal: refine-logs/FINAL_PROPOSAL_IDEA04.md

## Score Evolution

| Round | Problem Fidelity | Method Specificity | Contribution Quality | Frontier Leverage | Feasibility | Validation Focus | Venue Readiness | Overall | Verdict |
|-------|------------------|--------------------|----------------------|-------------------|-------------|------------------|-----------------|---------|---------|
| 1     | 6                | 6                  | 6                    | 8                 | 7           | 6                | 6               | 6.4     | REVISE  |
| 2     | 6                | 6                  | 8                    | 8                 | 7           | 8                | 6               | 7.0     | REVISE  |
| 3     | 6                | 7                  | 8                    | 8                 | 7           | 8                | 7               | 7.3     | REVISE  |

**趋势**: 单调上升 6.4 → 7.0 → 7.3。最大单轮提升在 Round 1→2（+0.6），主要因为标签从 probe-derived 改为纯行为方法解决了循环性问题。Problem Fidelity 始终是最大瓶颈（6/10），反映"faithfulness"标签定义的概念精度不足。

## Round-by-Round Review Record

| Round | 主要审稿人关切 | Top-2 Issues | 主要修改 | 结果 |
|-------|----------------|-------------|----------|------|
| 1 | Null-replacement labels 度量 causal utility 非 faithfulness；F_A/F_N hard partition 不可信 | (1) 标签度量因果效用非忠实性 (2) F_A/F_N hard partition + 三贡献分散 | F_A/F_N → post-hoc 分析；三贡献收敛为一个；加 matched controls | 已解决（但标签问题部分遗留） |
| 2 | Probe-derived labels 循环（用探针标签训练探针）；trace vs step 粒度不匹配 | (1) probe-derived labels 循环性 (2) step-level prediction 但标签是 trace-level | 标签 → 纯行为方法（truncation + multi-trace consistency）；粒度 → trace-level；移除 step-level 声明 | 已解决 |
| 3 | Behavioral label 实际度量 non-rationalization/deliberativeness，非广义 faithfulness；"linear ceiling" 措辞过强 | (1) 标签混淆 faithfulness 与 deliberativeness (2) "linear ceiling" 过强声明 | 显式重命名为 "behavioral faithfulness (non-rationalization)"；"linear ceiling" → "linear probes underperform sparse quadratic readouts"；加 mean+max pooling；pre-register feature selection | 已纳入最终提案 |

## Method Evolution Highlights

1. **最重要的标签修复** (Round 1→2): 从 probe-derived labels（造成循环：探针标签训练探针分类器）完全转为纯行为方法（truncation test + multi-trace consistency）。这消除了方法论中最严重的缺陷。
2. **最重要的粒度修正** (Round 1→2): 从 step-level prediction 改为 trace-level prediction。行为标签本质上是 trace-level 的（截断整条 trace / 比较多条 trace），强行分配到步骤级会引入不可验证的假设。
3. **最重要的结构变化** (Round 0→1): F_A/F_N hard partition 从核心方法组件降级为 post-hoc interpretability analysis。这简化了方法，消除了对互信息 partition 可靠性的依赖。
4. **最重要的概念精确化** (Round 2→3): 显式将预测目标重命名为 "behavioral faithfulness (non-rationalization)"，与广义 faithfulness 区分。虽然未完全解决 Problem Fidelity 的瓶颈，但在论文表述层面做了正确的限制。
5. **措辞与技术细节修正** (Round 3): "linear ceiling" → "linear probes underperform sparse quadratic readouts"（避免过强声明）；加入 mean+max pooling 作为 trace-level 聚合方式；pre-register feature selection rule（K ∈ {50, 100, 200}）。

## Pushback / Drift Log

| Round | 审稿人建议 | 作者回应 | 结果 |
|-------|-----------|---------|------|
| 1 | 移除 F_A/F_N hard partition 作为核心方法 | 接受，降级为 post-hoc analysis | 接受 |
| 1 | 三个贡献收敛为一个 | 接受，聚焦于 AUC 对比 | 接受 |
| 1 | 加 matched controls | 接受 | 接受 |
| 2 | 标签不能用 probe-derived | 接受，全面改为行为方法 | 接受 |
| 2 | 移除 step-level 声明 | 接受，改为 trace-level | 接受 |
| 3 | "faithfulness" 应重命名为 "behavioral faithfulness / non-rationalization" | 接受 | 接受 |
| 3 | "linear ceiling" 措辞过强 | 接受，改为 "linear probes underperform sparse quadratic readouts" | 接受 |
| 3 | 加 mean+max pooling | 接受 | 接受 |
| 3 | Feature selection rule 需 pre-register | 接受 | 接受 |

**漂移评估**: 三轮中无 anchor drift。所有修改都在"线性 vs 非线性读出的表示结构"框架内。最大修改是标签方法的两次重构（null-replacement → probe-derived → behavioral），但核心论点始终不变。

## Remaining Weaknesses

1. **Problem Fidelity 瓶颈 (6/10)**: 这是持续三轮未解决的核心问题。即使重命名为 "behavioral faithfulness (non-rationalization)"，审稿人仍可能追问：truncation test 和 multi-trace consistency 度量的到底是什么？它们捕获的信号（"截断后答案不变 = rationalization"）是否真的等价于"不忠实"？存在反例：模型可能在早期步骤就完成了关键推理，后续步骤删掉不影响答案但也不是 rationalization。这个概念边界需要在论文 introduction 中更精细地论证。
2. **两种行为标签的 agreement 率未知**: Truncation test 和 multi-trace consistency 可能在实际数据上 agreement 率较低（< 60%），导致可用样本量大幅缩减。需要在 pilot study 中先验证。
3. **Feature selection 的 pre-registration 执行难度**: K 从 {50, 100, 200} 中选取看似简单，但实际上 SAE 不同层的 feature 活跃模式差异大，可能需要 per-layer K——这会大幅增加 hyperparameter 搜索空间。
4. **Cross-task transfer 的 baseline 强度**: 如果线性探针在 cross-task 设置下本身就表现很差（AUC < 0.6），那么 interaction 模型的优势可能来自更高的 model capacity 而非真正的表示结构差异。需要加入容量控制（如匹配参数量的 MLP baseline）。

## Next Steps
- 裁决为 REVISE：最佳可用版本已保存至 FINAL_PROPOSAL_IDEA04.md
- 剩余弱点已记录。实验时重点关注:
  1. Pilot study 验证 truncation test 与 multi-trace consistency 的 agreement 率
  2. 论文 introduction 需精细论证 "behavioral faithfulness (non-rationalization)" 的概念边界
  3. 加入参数量匹配的 MLP baseline 作为容量控制
  4. Per-layer feature selection 的 hyperparameter 管理

## Raw Reviewer Responses

<details>
<summary>Round 1 — Score 6.4 / 10, REVISE</summary>

**逐维度评分**: Problem Fidelity 6, Method Specificity 6, Contribution Quality 6, Frontier Leverage 8, Feasibility 7, Validation Focus 6, Venue Readiness 6

**审稿人反馈摘要**:

核心方向有吸引力——质疑线性探针的结构假设是一个值得回答的问题。但当前版本有三个严重问题：

1. **Null-replacement labels 度量的是 causal utility 而非 faithfulness**: 删掉一个步骤后答案改变，说明该步骤对模型计算有因果作用，但不等于模型的 CoT 忠实地反映了其推理过程。一个步骤可能因果上重要但推理上是 rationalization（模型内部早已决定答案，但恰好需要该步骤的 token 来触发正确输出路径）。标签定义需要更精确。

2. **F_A/F_N hard partition 不可信**: 基于互信息的二分法（answer-belief features vs narrative features）在实践中很可能得到高度重叠的两组特征。互信息阈值的选择是 arbitrary 的，且没有验证 partition 的稳定性。如果 partition 本身不可靠，建立在其上的 interaction 分析也不可靠。

3. **三个贡献分散注意力**: 线性 vs interaction 的 AUC 对比、F_A/F_N partition 的可解释性、跨任务 transfer——每个都需要独立验证，三个并行推进导致论文没有一个 airtight 的核心结论。建议收敛到一个主要贡献。

</details>

<details>
<summary>Round 2 — Score 7.0 / 10, REVISE</summary>

**逐维度评分**: Problem Fidelity 6, Method Specificity 6, Contribution Quality 8, Frontier Leverage 8, Feasibility 7, Validation Focus 8, Venue Readiness 6

**审稿人反馈摘要**:

显著改进——F_A/F_N 降级为 post-hoc、贡献聚焦到一个、matched controls 都是正确方向。但两个新问题浮现：

1. **Probe-derived labels 造成循环**: 当前方案用线性探针预测的标签来训练 interaction 分类器，然后声称 interaction 分类器优于线性探针。这在逻辑上有循环性——如果标签本身是线性探针的输出，那 interaction 分类器只是在学习线性探针的 output pattern。即使 interaction 模型 AUC 更高，也可能只是因为它有更高的 model capacity 来拟合线性探针的噪声。标签必须来自独立于探针的来源。

2. **Trace vs step 粒度不匹配**: 行为方法（即使改进后的版本）本质上给出的是 trace-level 的标签（"这条 CoT 整体上是否忠实"），但当前方案做 step-level prediction。将 trace-level 标签分配到每个步骤是不可验证的假设——一条 unfaithful trace 中可能有个别步骤确实反映了真实推理。要么需要 step-level 的标签方法（很难），要么将预测粒度提升到 trace-level。

Contribution Quality 从 6 升到 8，因为聚焦后核心论点更清晰。但 Problem Fidelity 仍然停留在 6——标签定义的概念精度是持续瓶颈。

</details>

<details>
<summary>Round 3 — Score 7.3 / 10, REVISE</summary>

**逐维度评分**: Problem Fidelity 6, Method Specificity 7, Contribution Quality 8, Frontier Leverage 8, Feasibility 7, Validation Focus 8, Venue Readiness 7

**审稿人反馈摘要**:

标签改为纯行为方法（truncation + multi-trace consistency）解决了循环性问题。Trace-level prediction 与标签粒度匹配。方法整体上变得更可信。但核心概念问题仍未解决：

1. **Behavioral label 实际度量的是 non-rationalization / deliberativeness，不是广义 faithfulness**: Truncation test 度量"推理过程对最终答案是否有因果作用"——这更接近 deliberativeness（模型是否在 CoT 中真正在"思考"）而非 faithfulness（CoT 文本是否忠实反映了模型的内部推理过程）。Multi-trace consistency 度量"推理路径的可复现性"——这更接近 non-rationalization（模型不是在事后找理由）。两者都不等价于 faithfulness 的强定义。建议显式将预测目标重命名为 "behavioral faithfulness (non-rationalization)"，坦诚承认这是 faithfulness 的一个可操作子维度，而非 faithfulness 本身。

2. **"Linear ceiling" 措辞过强**: 当前版本使用 "linear ceiling" 暗示线性探针有一个硬上限。但实验设计只能证明在特定 SAE + 特定行为标签下，二次模型优于线性模型。不能排除更好的线性 feature engineering 也能达到类似效果。建议改为 "linear probes underperform sparse quadratic readouts"——描述性而非机制性声明。

此外建议: (a) 加入 mean+max pooling 作为 trace-level 聚合方式（比简单 mean 保留更多信息）；(b) feature selection rule 需要 pre-register——K 的候选集、选择标准、正则化搜索范围都应在测试集评估前锁定。

Method Specificity 从 6 升到 7，Venue Readiness 从 6 升到 7，但 Problem Fidelity 仍然停留在 6。这个维度的提升需要更根本的概念工作——可能需要在 introduction 中花 1-2 页明确论证 "behavioral faithfulness" 的概念地位和边界。

</details>
