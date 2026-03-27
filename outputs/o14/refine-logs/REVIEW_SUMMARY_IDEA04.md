# Review Summary — IDEA-04: Faithfulness Is Not a Direction

**问题**: 线性探针假设 CoT 忠实性是线性可分方向，但忠实性可能是 feature interactions 编码的关系属性
**初始方案**: 用预训练 SAE 分离 answer-belief 和 narrative features，构建稀疏 interaction 分类器对比线性探针
**日期**: 2026-03-18
**轮次**: 3 / 3
**最终评分**: 7.3 / 10
**最终裁决**: REVISE

## Problem Anchor
线性探针在 CoT 忠实性检测上广泛使用但从未被质疑其结构假设。如果忠实性是 answer-belief × narrative-style 的交互属性而非单一方向，线性探针会系统性遗漏关键信号。

## Skeleton
State A: 审稿人认为 CoT 忠实性可以通过线性探针读出
State B: 审稿人理解 behavioral faithfulness (non-rationalization) 不是单一线性方向，稀疏二次读出显著优于线性探针
Path: 线性探针表现落后于稀疏二次读出 → 忠实性是关系属性 → SAE 分离特征 → interaction 模型超越线性 → 跨任务优势保持

## Round-by-Round Resolution Log

| Round | 主要审稿人关切 | 本轮修改 | Top-2 Issues | 解决? | 剩余风险 |
|-------|----------------|----------|-------------|-------|---------|
| 1 | Null-replacement labels 度量 causal utility 非 faithfulness；F_A/F_N hard partition 不可信；三个贡献太散 | 移除 F_A/F_N 作为方法组件 → 仅作 post-hoc 分析；贡献从三个收敛为一个（线性 vs interaction 的 AUC 对比）；加入 matched controls | (1) null-replacement labels 混淆 causal utility 与 faithfulness (2) F_A/F_N hard partition 基于互信息不可靠 + 三个贡献分散 | 部分：F_A/F_N 降级解决了 partition 问题，但标签定义仍不清晰 | 标签来源仍依赖行为方法，faithfulness 定义需精确化 |
| 2 | Probe-derived labels 造成循环（用探针标签训练探针）；trace vs step 粒度不匹配 | 标签从 probe-derived 完全改为行为方法（truncation test + multi-trace consistency）；预测粒度从 step-level 改为 trace-level；移除 step-level 声明 | (1) probe-derived labels 与 probe classifier 的循环性 (2) trace-level behavioral label 被分配到 step-level 缺乏依据 | 是 | 行为标签定义的"忠实性"含义仍模糊 |
| 3 | Behavioral label 实际度量的是 non-rationalization / deliberativeness，不是广义 faithfulness；应明确重命名 | 论文中显式使用 "behavioral faithfulness (non-rationalization)"；术语精确化段落；用 "linear probes underperform sparse quadratic readouts" 替代 "linear ceiling"；加 mean+max pooling；pre-register feature selection rule | (1) 标签定义混淆 faithfulness 与 deliberativeness (2) "linear ceiling" 措辞过强 | 已纳入提案（术语重命名） | Problem Fidelity 仍停在 6——概念精度仍是最大弱点 |

## Overall Evolution
- **标签方法**: null-replacement (Round 0) → probe-derived (被否决) → 纯行为方法: truncation + multi-trace consistency (Round 2) → 加术语重命名为 behavioral faithfulness / non-rationalization (Round 3)
- **Feature partition**: F_A/F_N hard partition 作为核心方法 (Round 0) → 降级为 post-hoc interpretability analysis (Round 1) → 保持 post-hoc (Round 2-3)
- **预测粒度**: Step-level (Round 0-1) → Trace-level (Round 2-3)，因为行为标签本质上是 trace-level 的
- **措辞**: "linear ceiling" → "linear probes underperform sparse quadratic readouts"（Round 3）
- **聚合**: 未明确 (Round 0-2) → mean+max pooling 作为主要聚合方式 (Round 3)
- **Feature selection**: 未规范 (Round 0-2) → pre-registered rule with K ∈ {50, 100, 200} (Round 3)
- 三轮中核心论点未漂移——始终是"线性探针 vs interaction 模型"的表示结构问题

## Final Status
- Anchor status: **preserved**（核心论点稳定）
- Focus status: **tight**（收敛到单一贡献）
- Skeleton completeness: **all steps covered**
- 最强部分: 方法简洁（冻结 LLM + 冻结 SAE + 轻量分类器）；纯行为标签避免循环；trace-level 预测与标签粒度匹配
- 剩余弱点: Problem Fidelity 停留在 6——behavioral faithfulness (non-rationalization) 与广义 faithfulness 的概念边界仍需在论文 introduction 中更清晰地论证
