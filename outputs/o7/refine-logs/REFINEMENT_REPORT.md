# Refinement Report

## IDEA-05: Active Preference Sampling Hurts Small Models
**日期**: 2026-03-18
**轮次**: 2 / 3
**最终评分**: 7.9 / 10
**最终裁决**: READY

## IDEA-07: Policy-Leverage Active Preference Sampling (前一个精炼)
**轮次**: 3 / 3
**最终评分**: 7.6 / 10
**最终裁决**: REVISE（MAX_ROUNDS 达到，使用最佳版本）

---

## IDEA-05 详细报告

### Problem Anchor
- 底层问题: 主动偏好学习的选择性标注改变训练分布，在 1-3B 小模型未覆盖区域导致退化
- 必须解决: 文献忽略覆盖偏移对小模型泛化的影响
- 成功条件: 可复现展示退化 + 后分层校正部分恢复

### Score Evolution

| 轮次 | Problem Fidelity | Method Specificity | Contribution Quality | Frontier Leverage | Feasibility | Validation Focus | Venue Readiness | Overall | Verdict |
|------|------------------|--------------------|---------------------|-------------------|-------------|-----------------|-----------------|---------|---------|
| 1    | 8                | 5                  | 6                   | 7                 | 6           | 6               | 5               | 6.2     | REVISE  |
| 2    | 8                | 8                  | 8                   | 8                 | 8           | 7               | 7               | 7.9     | READY   |

### Round-by-Round Review Record

| 轮次 | 主要问题 | Top-2 Issues | 改变 | 结果 |
|------|---------|-------------|------|------|
| 1 | IPW 机制对确定性选择不成立；贡献分散 | (1) 校正机制不健全 (2) 贡献过多 | 替换为后分层重加权；削减为诊断+最小校正 | 已解决 |

### Method Evolution Highlights
1. **最重要的简化**: 从"精确 IPW + bias-variance 理论 + 多轴 OOD"削减为"后分层重加权 + 未覆盖簇退化"——一个干净的诊断论文
2. **最重要的机制修复**: 从不良定义的精确倾向性评分改为粗糙簇上的后分层加权——统计上可靠，可解释
3. **最重要的诚实重构**: 从"恢复大部分泛化"改为"在 overlap 假设下部分缓解"——诚实声明

### Remaining Weaknesses
1. OOD 评估与机制对齐（3 个最低代表簇）——支持"未覆盖区域伤害"但非通用 OOD 声明
2. 一次性选择模拟 vs 真实多轮主动学习——更简洁但更窄

### Next Steps
- 裁决为 READY：提案已可实施
- 建议先运行 pilot（1 seed, 1 model）验证退化是否存在，再投入全部实验
