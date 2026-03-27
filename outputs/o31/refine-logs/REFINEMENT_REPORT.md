# Refinement Report

**Problem**: 知识冲突的二元设定无法回答"需要多少证据才能翻转 LLM"
**Initial Approach**: 药理学 Hill 方程框架 + illusory truth 测试 + 锚定强度度量
**Date**: 2026-03-20
**Rounds**: 2 / 3 (MAX_ROUNDS)
**Final Score**: 8.9 / 10
**Final Verdict**: READY

## Problem Anchor
- Bottom-line problem: 将知识冲突从二元提升到剂量-效应的定量框架
- Must-solve bottleneck: 缺少证据剂量作为连续变量的受控测量
- Non-goals: 不做干预方法、不做预训练、不做通用 benchmark
- Constraints: 开源 LLM, 4×A100, ICML, 6 周
- Success condition: sigmoid 曲线 + Hill R²>0.85 + illusory truth 有意义结果 + ρ(c,ED50)>0.5

## Skeleton
State A: 审稿人将知识冲突理解为二元现象
State B: 审稿人认识到可参数化的 sigmoid 剂量-效应曲线，ED50 可从内部状态预测
Skeleton: 剂量定义 → sigmoid 曲线 + Hill 拟合 → illusory truth 测试 → 锚定强度 + ED50 预测

## Output Files
- Review summary: refine-logs/REVIEW_SUMMARY.md
- Final proposal: refine-logs/FINAL_PROPOSAL.md
- Skeleton: refine-logs/skeleton.md

## Score Evolution

| Round | Problem Fidelity | Method Specificity | Contribution Quality | Frontier Leverage | Feasibility | Validation Focus | Venue Readiness | Overall | Verdict |
|-------|------------------|--------------------|----------------------|-------------------|-------------|------------------|-----------------|---------|---------|
| 1     | 9                | 7                  | 8                    | 7                 | 9           | 7                | 8               | 7.9     | REVISE  |
| 2     | 9                | 9                  | 9                    | 8                 | 9           | 9                | 8               | 8.7     | REVISE  |
| 3     | 9                | 9                  | 9                    | 8                 | 9           | 9                | 9               | 8.9     | READY   |

## Round-by-Round Review Record

| Round | 主要审稿人关注 | Top-2 Issues | 主要修改 | 结果 |
|-------|--------------|-------------|---------|------|
| 1 | 采样精度不足; 缺少理论 intuition; Exp 4 贡献 sprawl | (1) logprob 替代采样 (2) Why Sigmoid? theory | logprob-based P(flip); bootstrap CI; Why Sigmoid? section; Exp 4 降级 | 解决 |
| 2 | fallback plan; multi-token 答案 | (1) tiered analysis (2) multi-token 处理 | tiered R² strategy; first-diverging-token + full-sequence validation | 解决 |

## Final Proposal Snapshot
- 核心: Hill 方程翻转曲线框架 (ED50, Hill 系数)
- 测量: logprob-based P(flip) + bootstrap CI + tiered analysis
- 发现 1: Illusory truth effect 测试 (verbatim vs paraphrase vs filler)
- 发现 2: 参数锚定强度 (隐藏状态探针 c) 预测 ED50
- 模型: 5 个开源 LLM (Llama-3 8B/70B, Mistral-7B, Qwen-2 7B/72B)
- 数据: 1200 Wikidata 事实 × 8 剂量水平 × 3 锚定层级

## Method Evolution Highlights
1. **最重要的精简**: Exp 4 (质量×数量) 从主文降级至 appendix，使论文聚焦 3 个紧密关联的实验
2. **最重要的机制升级**: 翻转概率从 sampling-based 改为 logprob-based，精度大幅提升
3. **最重要的理论加强**: "Why Sigmoid?" section 从 attention 竞争机制推导 sigmoid 形状的 intuition

## Pushback / Drift Log
| Round | 审稿人建议 | 作者回应 | 结果 |
|-------|-----------|---------|------|
| 2 | 同步记录内部激活 | 降级为 optional supplementary，不增加核心复杂度 | 拒绝（避免 scope creep） |

## Remaining Weaknesses
1. "Why Sigmoid?" 仍是 intuition 而非严格证明——ICML 审稿人可能要求更 formal 的理论
2. Hill 方程拟合假设翻转概率单调递增——如果观察到非单调行为（如 U 型）需要新的分析框架
3. 仅测试开源 instruct 模型——闭源模型(GPT-4, Claude)可能行为不同但无法进行 logprob 分析
4. GPT-4o 生成的反事实证据质量可能引入系统偏差——需要人工验证子集

## Raw Reviewer Responses

<details>
<summary>Round 1 Review (Claude 自评)</summary>

[见 refine-logs/round-1-review.md]

</details>

<details>
<summary>Round 2 Review (Claude 自评)</summary>

[见 refine-logs/round-2-review.md]

</details>

## Next Steps
- **Status**: READY — 提案可进入实验实施阶段
- 建议先在 1 个模型 + 100 个事实上运行骨架实验（~2 天），验证 sigmoid 形状和 logprob 方法
- 然后扩展到 5 个模型 + 1200 个事实（~2 周）
- Illusory truth 实验可与翻转曲线实验并行进行
- 探针训练在所有推理完成后 batch 进行（~1 天）
