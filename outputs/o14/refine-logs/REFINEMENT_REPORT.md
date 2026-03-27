# Refinement Report — IDEA-02: Two Faithfulnesses, Not One

**问题**: CoT 忠实性研究隐式假设行为方法和激活探针方法测量同一潜在量，缺少 construct validity 检验
**初始方案**: 在受控设置下同时运行两类方法，通过 2×2 干预矩阵揭示系统性不一致
**日期**: 2026-03-18
**轮次**: 3 / 3 (MAX_ROUNDS)
**最终评分**: 8.3 / 10
**最终裁决**: REVISE

⚠️ 达到 MAX_ROUNDS (3) 但未达到评分阈值 (9/10)。最佳评分: 8.3/10 来自 Round 3。使用该版本（含 Round 3 修正）作为最终提案。

## Problem Anchor
两类 CoT 忠实性度量——行为方法（perturbation, deletion）和激活探针方法（probing, CCS, belief decoding）——从未在同一受控设置下进行 construct validity 检验。如果它们测量不同构念，现有所有跨方法比较、基准排名和监控器选择的前提都不成立。

## Skeleton
State A → State B: 从"CoT 忠实性是单一构念"到"行为忠实性和激活忠实性是可分离构念"
Path: 定义歧义 → 操作差异（BFS + AFS）→ reliability-referenced separability test → 多模型多任务实验 → 实际影响

## Output Files
- Score history: refine-logs/score-history.md
- Review summary: refine-logs/REVIEW_SUMMARY.md
- Final proposal: refine-logs/FINAL_PROPOSAL.md

## Score Evolution

| Round | Problem Fidelity | Method Specificity | Contribution Quality | Frontier Leverage | Feasibility | Validation Focus | Venue Readiness | Overall | Verdict |
|-------|------------------|--------------------|----------------------|-------------------|-------------|------------------|-----------------|---------|---------|
| 1     | 6                | 5                  | 7                    | 6                 | 7           | 8                | 6               | 6.2     | REVISE  |
| 2     | 8                | 7                  | 8                    | 8                 | 7           | 6                | 8               | 7.6     | REVISE  |
| 3     | 9                | 8                  | 8                    | 8                 | 8           | 9                | 8               | 8.3     | REVISE  |

**趋势**: 单调上升 6.2 → 7.6 → 8.3。最大单轮提升在 Round 1→2（+1.4），主要因为方法从 taxonomy 升级为 identification test。

## Round-by-Round Review Record

| Round | 主要审稿人关切 | Top-2 Issues | 主要修改 | 结果 |
|-------|----------------|-------------|----------|------|
| 1 | 2×2 矩阵是 taxonomy 非 identification；AFS 定义模糊、BFS 混杂因果与连贯性 | (1) post-hoc taxonomy 无因果支撑 (2) AFS align 未定义 + BFS step deletion artifact | 连续关联度替代矩阵；AFS → candidate-answer cosine shift；BFS → discourse-preserving null replacement；加 reliability baseline + causal calibration + monitor selection | 已解决 |
| 2 | BFS reliability 用 random seeds 对确定性推理是假的；AFS step-direction 对非方向性步骤无定义 | (1) BFS ICC across seeds 无变异来源 (2) non-directional 步骤 AFS 系统性噪声 | BFS reliability → perturbation-variant (5 模板 ICC)；AFS abstention policy (3 类分类)；monitor selection 降为附录；MATH-500 → MMLU-STEM；clustered bootstrap | 已解决 |
| 3 | Δ_sep decision rule 需完全规范；ELIMINATIVE mapping 不充分；coverage asymmetry 是 scope 非 separability；mixed-effects 需规范 | (1) decision rule 需 pre-registration (2) ELIMINATIVE + coverage asymmetry + mixed-effects 规范 | Δ_sep = min(ρ_B, ρ_A) - ρ_cross + clustered bootstrap CI；coverage asymmetry → scope evidence；ELIMINATIVE → anti-A direction vector；mixed-effects 完整嵌套规范 | 已纳入最终提案 |

## Method Evolution Highlights

1. **最重要的方法升级** (Round 1→2): 从 2×2 taxonomy + FII 到 reliability-referenced continuous correlation。这是根本性转变——从描述性分类变为心理测量学标准的 construct validity test。
2. **最重要的操作定义修复** (Round 1→2): BFS 从 raw deletion 到 discourse-preserving null replacement；AFS 从模糊 align 到 candidate-answer cosine shift。两个度量的可复现性从"无法复现"变为"完全可复现"。
3. **最重要的 reliability 修复** (Round 2→3): BFS reliability 从 random seeds（对确定性推理无意义）到 perturbation-variant reliability（5 种替换模板的 ICC）。标记为 "perturbation-variant robustness" 而非 classical test-retest。
4. **最重要的统计升级** (Round 2→3): Naive bootstrap → instance-level clustered bootstrap；加入 mixed-effects 完整嵌套规范（step-pairs in instances in models）。

## Pushback / Drift Log

| Round | 审稿人建议 | 作者回应 | 结果 |
|-------|-----------|---------|------|
| 1 | 加入 activation patching 做 causal calibration | 接受，但限定为 50-instance 小切片，防止论文变成 interpretability paper | 接受（限定范围） |
| 1 | 加入 monitor selection downstream experiment | 接受 | 接受 |
| 2 | Monitor selection experiment 有 anchor drift 风险 | 接受，降为附录 | 接受 |
| 2 | MATH-500 candidate-answer 定义不清 | 接受，替换为 MMLU-STEM | 接受 |
| 3 | Coverage asymmetry 不是 separability 而是 scope | 接受，重新定位为 scope evidence | 接受 |
| 3 | Decision rule 需要 pre-registration | 接受，建议 pre-register Δ_sep 阈值 | 接受 |

**漂移评估**: 三轮中无 anchor drift。所有修改都在 construct validity 框架内。最大漂移风险出现在 Round 1 的 monitor selection experiment，已在 Round 2 降级为附录。

## Remaining Weaknesses

1. **Δ_sep decision rule 需 pre-registration**: Δ_sep = min(ρ_B, ρ_A) - ρ_cross 作为 headline statistic，但具体的"显著"阈值和 bootstrap 参数需要在实验前 pre-register，否则有 p-hacking 风险。
2. **ELIMINATIVE mapping 需验证**: Anti-A direction vector 是否准确捕捉排除性步骤的含义——需要在人工审计中专门验证这一类别。
3. **Coverage asymmetry 已降级为 scope evidence**: 不再是 separability 的直接论据，但 scope 差异本身仍需要清晰论证其对结论的影响。
4. **Mixed-effects 模型规范待实验确认**: step-pairs nested in instances nested in models 的嵌套结构是否在实际数据中有足够的变异来源来估计所有随机效应——可能需要根据数据调整。

## Next Steps
- 裁决为 REVISE：最佳可用版本已保存至 FINAL_PROPOSAL.md
- 剩余弱点已记录。实验时重点关注: (1) Pre-register Δ_sep 阈值和 bootstrap 参数 (2) ELIMINATIVE 人工审计 (3) Mixed-effects 模型诊断 (4) Perturbation-variant reliability 是否在 5 种模板间有足够变异

## Raw Reviewer Responses

<details>
<summary>Round 1 — Score 6.2 / 10, REVISE</summary>

"This is well anchored... main issue is identification. 2×2 is post-hoc taxonomy, AFS undefined, BFS confounds causal and coherence."

**逐维度评分**: Problem Fidelity 6, Method Specificity 5, Contribution Quality 7, Frontier Leverage 6, Feasibility 7, Validation Focus 8, Venue Readiness 6

**Top issues 诊断**:
- 2×2 矩阵是数据出来后贴标签，不是因果设计。Off-diagonal cells 可能来自噪声或 discourse breakdown artifact，非构念差异。
- AFS 的 align 函数完全未定义，不可复现。BFS 的 raw step deletion 混杂了因果重要性和 discourse coherence——删掉步骤后输入 malformed。

</details>

<details>
<summary>Round 2 — Score 7.6 / 10, REVISE</summary>

"Real improvement... reliability-referenced comparison is closer to construct-validity. BFS reliability needs meaningful definition (deterministic inference makes seeds pointless). Step-direction extraction still bottleneck."

**逐维度评分**: Problem Fidelity 8, Method Specificity 7, Contribution Quality 8, Frontier Leverage 8, Feasibility 7, Validation Focus 6, Venue Readiness 8

**Top issues 诊断**:
- BFS reliability 用 "ICC across random seeds" 对确定性推理（temperature=0）无意义——多次运行得到完全相同结果，ICC=1.0 是假的 reliability。需要的是对 perturbation 实现方式的敏感性分析。
- AFS 的 step-direction 提取对非方向性步骤（setup, clarification, summary）无定义。强行贴方向标签引入系统性噪声；跳过则选择性测量，对比不公平。

</details>

<details>
<summary>Round 3 — Score 8.3 / 10, REVISE</summary>

"Materially better. Credible core test, cleaner task design. Decision rule needs full specification. Coverage asymmetry is scope not separability. Overall 8.3 REVISE."

**逐维度评分**: Problem Fidelity 9, Method Specificity 8, Contribution Quality 8, Frontier Leverage 8, Feasibility 8, Validation Focus 9, Venue Readiness 8

**剩余问题**:
- Δ_sep decision rule 需要 pre-registration 级的完整规范——阈值、bootstrap 参数、单侧/双侧都要明确。
- ELIMINATIVE mapping: "排除选项 A" 映射为 anti-A direction vector，但实际中排除可能同时暗示多个方向，mapping 不够通用。
- Coverage asymmetry 是两类方法 scope 的差异证据，不是 construct separability 的直接证据，应重新定位。
- Mixed-effects 规范不完整：需要明确观测单位（step-pair）、嵌套结构（step-pairs in instances in models）、fixed vs random effects。

</details>
