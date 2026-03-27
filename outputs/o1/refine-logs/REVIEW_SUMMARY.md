# 审稿总结

**问题**: 知识编辑的涟漪效应预编辑预测
**日期**: 2026-03-19
**轮次**: 3 / 3
**最终评分**: 8.1 / 10
**最终裁决**: READY

## Problem Anchor
知识编辑无法在编辑前预测涟漪效应影响范围。所有现有方法都是事后评估。

## Skeleton
State A: 涟漪只能事后评估 → State B: 可通过方向性 logit 敏感性 + CRC 事前预测
Path: 低秩提取 → JVP spillover → CRC 校准 → 实验验证

## 逐轮解决记录

| 轮次 | 主要审稿关切 | 本轮简化/现代化 | Top-2 问题 | 解决？ | 剩余风险 |
|------|------------|---------------|-----------|--------|---------|
| 1 | 方法不够具体；conformal overclaim | 切换到 CRC；缩窄 scope | (1) score/label 定义 (2) 统计保证 | 是 | oracle 依赖 |
| 2 | a*(q) oracle 依赖；benchmark-fit | 改为 answer-agnostic；删除 τ | (1) oracle 消除 (2) claim 诚实度 | 是 | logit L2 粗糙度 |
| 3 | logit L2 是粗糙代理 | 无（已 READY） | N/A | N/A | 作为局限标注 |

## 总体演进
- 方法从 answer-aware spillover score 演进为 answer-agnostic directional logit sensitivity
- 统计框架从 vanilla conformal prediction 收紧为 conformal risk control
- 贡献从分散（3 editors × 2 models）聚焦为 one model + one editor 主实验
- 范围声明从隐含的"开放世界安全检查"缩窄为显式的"固定标注池上的校准预测"
- 无 drift 事件——Problem Anchor 始终保持

## 最终状态
- Anchor 状态: 保持
- 聚焦状态: 紧凑
- 现代性状态: 适当使用 frontier 工具（JVP, CRC）
- Skeleton 完整性: 所有步骤已覆盖
- 最强部分: 方向性 spillover score 的几何含义 + CRC 的统计保证
- 剩余弱点: logit L2 范数可能过粗；边际 vs 条件保证的差距
