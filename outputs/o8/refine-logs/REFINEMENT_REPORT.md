# Refinement Report: IDEA-08

**问题**: 长上下文LLM多跳推理中位置偏置的超线性复合
**初始方案**: 诊断超线性复合 + 逐跳注意力校准
**日期**: 2026-03-18
**轮次**: 2 / 3 (MAX_ROUNDS)
**最终评分**: 7.9 / 10
**最终裁决**: READY

## Problem Anchor
- 底层问题: 位置偏置在多跳推理中通过修剪可达证据图超线性复合
- 必须解决的瓶颈: 现有去偏方法仅验证于单跳
- 成功条件: 实证超线性 + 逐跳校准优于一次性

## Skeleton
State A: 位置偏置是单跳现象 → State B: 超线性复合通过证据图修剪，逐跳校准是正确粒度
Path: 单跳偏置→桥接错选→图修剪→超线性复合→逐跳校准

## Score Evolution

| 轮次 | Problem Fidelity | Method Specificity | Contribution Quality | Frontier Leverage | Feasibility | Validation Focus | Venue Readiness | Overall | Verdict |
|------|------------------|--------------------|----------------------|-------------------|-------------|------------------|-----------------|---------|---------|
| 1    | 8                | 6                  | 6                    | 8                 | 6           | 7                | 6               | 6.7     | REVISE  |
| 2    | 9                | 7                  | 8                    | 8                 | 7           | 9                | 8               | 7.9     | READY   |

## Round-by-Round Review Record

| 轮次 | 审稿人主要关注点 | Top-2 问题 | 所做修改 | 结果 |
|------|------------------|------------|----------|------|
| 1    | HAR算法不够具体；贡献分散；因果识别不充分 | (1) HAR underspecified (2) Causal identification weak | 冻结pre-softmax logit校准合约；添加三组反事实识别实验；合并贡献为一个主张 | 已解决 |
| 2    | 注入粒度（层/头）需固化；REM保持诊断透镜角色 | 执行细节而非概念问题 | — | READY |

## Method Evolution Highlights
1. **最重要的聚焦**: 从4个并行贡献（REM+HAR+HCSR+benchmark）统一为"一个主张+一个方法"
2. **最重要的机制升级**: 添加三组反事实识别实验（独立单跳 vs 联合多跳 vs 桥接救援），使超线性声明有因果支撑
3. **最重要的简化**: 范围收缩到2-hop、一个合成套件+一个自然基准、两个模型规模

## Pushback / Drift Log
| 轮次 | 审稿人建议 | 作者回应 | 结果 |
|------|-----------|---------|------|
| 1 | 添加3-hop和更多数据集 | 拒绝：2-hop已足以建立复合性 | 被采纳（审稿人同意） |
| 2 | 添加activation patching验证 | 标记为可选强化而非必需 | 保持可选 |

## Remaining Weaknesses
1. HAR的层/头注入粒度需在实现时固化（建议先用全层均值，如有必要再细化）
2. 超线性检验的independence-based expectation稳健性检查（可作为附录补充）
3. Oracle hop边界在自然数据集（HotpotQA）上的获取需要仔细实现

## Output Files
- Final proposal: `refine-logs/FINAL_PROPOSAL.md`
- Skeleton: `refine-logs/skeleton.md`
- Round 0 proposal: `refine-logs/round-0-initial-proposal.md`

## Next Steps
- READY: 提案已达会议就绪状态。进入实验实施阶段。
- 推荐实施顺序: (1) 合成数据生成框架 (2) 实验1-3因果识别 (3) HAR实现 (4) HotpotQA评估
