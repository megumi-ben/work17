# 精炼报告

**问题**: ICL排列偏差的免训练表示空间去偏
**初始方案**: Nullspace Projection + Alignment诊断（IDEA-05+IDEA-02组合）
**日期**: 2026-03-18
**轮次**: 3 / 3 (MAX_ROUNDS)
**最终分数**: 8.3 / 10
**最终裁决**: READY

## Problem Anchor
[见FINAL_PROPOSAL.md — ICL排列偏差在表示空间积累，输出层校准无法修复]

## Skeleton
State A → State B: 从"不知排列偏差在哪层、能否免训练修复" → "alignment层是主要受害者，低秩nuisance可投影移除"
Path: 差异化影响 → Alignment受害 → 低秩结构 → 正交性 → 投影去偏

## 输出文件
- 审稿摘要: refine-logs/REVIEW_SUMMARY.md（此文件）
- 最终提案: refine-logs/FINAL_PROPOSAL.md
- 骨架: refine-logs/skeleton.md
- 分数历史: refine-logs/score-history.md

## Score Evolution

| Round | Problem Fidelity | Method Specificity | Contribution Quality | Frontier Leverage | Feasibility | Validation Focus | Venue Readiness | Overall | Verdict |
|-------|------------------|--------------------|----------------------|-------------------|-------------|------------------|-----------------|---------|---------|
| 1     | 8                | 5                  | 6                    | 7                 | 5           | 6                | 6               | 6.1     | REVISE  |
| 2     | 9                | 6                  | 8                    | 8                 | 7           | 7                | 7               | 7.4     | REVISE  |
| 3     | 9                | 8                  | 9                    | 8                 | 7           | 8                | 8               | 8.3     | READY   |

## 逐轮记录

| 轮次 | 主要审稿关注 | Top-2修改 | 结果 |
|------|-------------|-----------|------|
| 1 | V_nuis定义模糊; 前向传播超标; 贡献过多 | 精确化协议+修复预算 | 解决 |
| 2 | 校准查询协议模糊; V_nuis per-layer未明确 | 定义校准池+per-layer分离 | 解决 |
| 3 | 全部维度≥7 | 无需修改 | READY |

## 方法演化亮点
1. **最重要的简化**: 从3个贡献（诊断+方法+正交性扩展）合并为单一贡献（ONP方法），诊断降级为动机
2. **最重要的具体化**: 从模糊的"提取隐状态做SVD"到精确的"C个无标签校准查询×3swap，per-layer SVD，r≤2"
3. **最重要的现代化定位**: 从"几何校准"到"activation-space nuisance removal for ICL"，承接representation engineering范式

## 推回/漂移日志
| 轮次 | 审稿建议 | 作者回应 | 结果 |
|------|----------|----------|------|
| 1 | 移除oblique projection | 接受——简化 | 移除 |
| 1 | 添加跨排列迁移测试 | 接受——关键验证 | 添加为主实验 |
| 2 | 明确calibration query protocol | 接受——精确化 | 定义校准池 |

## 剩余风险
1. **核心经验性风险**: 低秩nuisance basis能否从局部swap迁移到全排列空间？如果不能，方法失效（但失败本身可发表）
2. **范围限制**: 仅适用于固定demo集+开放权重模型+分类任务
3. **谱阈值选择**: 0.3×σ_1是设计选择而非理论推导，需在论文中诚实声明

## 下一步
- READY: 提案已达venue-ready水平，可进入实验实施
- 核心实验优先级: 跨查询迁移测试 > 随机投影对照 > baseline对比 > 消融
