# 精炼报告: IDEA-10

**问题**: Prefix-local检测器能否可靠预测LLM的意图遗漏
**初始方法**: 构造等价前缀指令族，证明不可能性定理
**日期**: 2026-03-19
**轮次**: 3 / 3 (MAX_ROUNDS)
**最终得分**: 7.5 / 10
**最终裁决**: REVISE

## Problem Anchor
LLM在多约束查询中系统性遗漏用户意图。缺乏形式化界限证明prefix-local检测器在原理上是否能保证低遗漏率。

## Skeleton
State A: 遗漏是能力问题 → State B: prefix-local信息结构性不足
Path: 定义检测器类 → 构造指令族 → Le Cam下界 → 经验验证 → Stateful gap

## 输出文件
- 评审摘要: refine-logs/REVIEW_SUMMARY.md
- 最终提案: refine-logs/FINAL_PROPOSAL.md
- Skeleton: refine-logs/skeleton.md

## Score Evolution

| Round | Problem Fidelity | Method Specificity | Contribution Quality | Frontier Leverage | Feasibility | Validation Focus | Venue Readiness | Overall | Verdict |
|-------|------------------|--------------------|----------------------|-------------------|-------------|------------------|-----------------|---------|---------|
| 1     | 8                | 5                  | 7                    | 8                 | 7           | 6                | 6               | 6.7     | REVISE  |
| 2     | 7                | 6                  | 8                    | 9                 | 6           | 8                | 6               | 7.2     | REVISE  |
| 3     | 8                | 6                  | 8                    | 9                 | 7           | 8                | 7               | 7.5     | REVISE  |

## 逐轮评审记录

| Round | 主要审稿人关注 | Top-2 Issues | 主要修改 | 结果 |
|-------|---------------|-------------|---------|------|
| 1 | 定理形式化不足; 从检测器限制到架构必要性跳跃未论证 | (1) 检测器类/可观察量定义不精确 (2) Claim scope过大 | 分离BB/GB access regime; 缩窄claim; 精简evaluation | 部分解决 |
| 2 | 遗漏定义是"当前未满足"而非"终态遗漏"; 不可区分性不匹配完整可观察量 | (1) Definition 4用错误目标 (2) Theorem 1假设与检测器定义不对齐 | 改为终态遗漏预测; Le Cam方法; 降级gray-box | 部分解决 |
| 3 | 检测器需访问指令文本; 分歧假设需per-coordinate; 生成法则需完全指定 | (1) D(I,O_t)形式化 (2) β分歧假设精确化 | 加入I到检测器输入; Hamming距离假设; 0-1决策误差 | 接近解决 |

## 方法演变亮点
1. **最重要的简化**: 从两个定理(BB+GB)缩减为一个主定理(BB) + 经验扩展(GB)
2. **最重要的机制升级**: 从朴素TV下界升级为Le Cam方法的Bayes-risk下界，数学更清晰
3. **最重要的范围校准**: 移除"架构必要性"claim，保留为讨论而非形式化主张

## Pushback / Drift 日志
| Round | 审稿人说 | 作者回应 | 结果 |
|-------|---------|---------|------|
| 1 | 需要更多LLM家族和检测器类型 | 推回: 精简到2模型2检测器 | 采纳推回 |
| 2 | 需将gray-box形式化 | 降级为经验扩展 | 采纳降级 |
| 3 | 需完全指定(M,π,T) | 同意,列为剩余待解决 | 待解决 |

## 剩余弱点
1. 检测器"知道约束集但不能维护外部状态"的形式化边界仍需打磨
2. 生成法则(M,π,T)需完全指定以支撑概率陈述
3. β分歧假设需在实验中经验验证其非平凡性
4. Method Specificity仍为6/10——实现时需将所有定义对齐到同一个概率空间

## 下一步
- REVISE状态: 最佳版本已保存。剩余弱点集中在定理精确化而非方向性问题。
- 建议: 在正式写论文时，与理论CS背景的合作者一起打磨定理陈述的最后细节。
- 实验可以立即开始: 指令族构造和经验验证部分已足够清晰。
