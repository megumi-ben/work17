# Review Summary — IDEA-02: Two Faithfulnesses, Not One

**问题**: CoT 忠实性研究隐式假设行为方法和激活探针方法测量同一潜在量
**初始方案**: 在受控设置下同时运行两类方法，进行 construct validity 检验
**日期**: 2026-03-18
**轮次**: 3 / 3
**最终评分**: 8.3 / 10
**最终裁决**: REVISE

## Problem Anchor
两类 CoT 忠实性度量（行为方法 vs 激活探针）从未在同一受控设置下做过 construct validity 检验。如果它们测量的是不同构念，所有跨方法比较都在 comparing apples and oranges。

## Skeleton
State A: 审稿人认为"CoT 忠实性"是单一构念，不同方法只是不同估计器
State B: 行为忠实性和激活忠实性是可分离构念，系统性不一致可被预测
Path: 定义歧义 → 操作差异（BFS + AFS）→ reliability-referenced separability test → 多模型多任务实验 → 实际影响

## Round-by-Round Resolution Log

| Round | 主要审稿人关切 | 本轮修改 | Top-2 Issues | 解决? | 剩余风险 |
|-------|----------------|----------|-------------|-------|---------|
| 1 | 2×2 矩阵是 post-hoc taxonomy 非 identification；AFS 未定义 | 连续关联度替代矩阵；AFS 精确化为 candidate-answer cosine shift；BFS 改 discourse-preserving null replacement；加 reliability baseline + causal calibration | (1) 2×2 taxonomy 无因果支撑 (2) AFS align 函数未定义、BFS 混杂因果与连贯性 | 是 | Reliability baseline 用 random seeds 对确定性推理可能无意义 |
| 2 | BFS reliability 用 random seeds 对确定性推理是假的；AFS step-direction 对非方向性步骤无定义 | BFS reliability → perturbation-variant reliability (5 模板)；AFS 加 abstention policy (DIRECTIONAL/NON-DIRECTIONAL/ELIMINATIVE)；monitor selection 降为附录；MATH-500 → MMLU-STEM；clustered bootstrap | (1) BFS ICC across seeds 无变异来源 (2) 非方向性步骤的 AFS 系统性噪声 | 是 | Δ_sep decision rule 未完全规范；coverage asymmetry 定位不清 |
| 3 | Δ_sep 需要 pre-registration 级 decision rule；ELIMINATIVE mapping 不充分；coverage asymmetry 是 scope 非 separability；mixed-effects 需完整规范 | Δ_sep = min(ρ_B, ρ_A) - ρ_cross 作为 headline statistic + clustered bootstrap CI；coverage asymmetry 重定位为 scope evidence；ELIMINATIVE → anti-A direction vector；mixed-effects 完整规范 | (1) decision rule 需 pre-registration (2) ELIMINATIVE mapping + coverage asymmetry framing | 已纳入提案 | 实验前需 pre-register Δ_sep 阈值 |

## Overall Evolution
- 核心方法从 2×2 taxonomy + FII 变为 reliability-referenced separability test（ρ_cross vs min(ρ_B, ρ_A)）
- BFS 从 raw deletion 变为 discourse-preserving null replacement，reliability 从 random seeds 变为 perturbation-variant (5 模板 ICC)
- AFS 从模糊 align 函数变为 candidate-answer cosine shift + abstention policy
- 统计从 naive bootstrap 升级为 instance-level clustered bootstrap + mixed-effects model
- Monitor selection experiment 从主论文降为附录
- 三轮中未发生 anchor drift——核心问题始终是 construct validity

## Final Status
- Anchor status: **preserved**
- Focus status: **tight**
- Skeleton completeness: **all steps covered**
- 最强部分: Reliability-referenced separability test 是心理测量学标准做法首次用于 CoT faithfulness；BFS perturbation-variant reliability 定义合理；AFS abstention policy 处理了 non-directional 步骤
- 剩余弱点: Δ_sep decision rule 需 pre-registration；mixed-effects 完整规范待实验确认；ELIMINATIVE mapping 仍需人工审计验证
