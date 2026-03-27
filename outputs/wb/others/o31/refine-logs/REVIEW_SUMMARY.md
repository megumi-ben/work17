# Review Summary

**Problem**: 知识冲突的二元设定无法定量回答"需要多少证据翻转 LLM"
**Initial Approach**: 药理学剂量-效应框架 (Hill 方程)
**Date**: 2026-03-20
**Rounds**: 2 / 3
**Final Score**: 8.9 / 10
**Final Verdict**: READY

## Problem Anchor
将知识冲突从二元（有/无）重新定义为连续剂量-效应问题，用 Hill 方程参数化翻转曲线，提取 ED50 (半数翻转剂量) 和 Hill 系数 n 作为可解释的诊断参数。

## Skeleton
State A: 知识冲突 = 二元 → State B: 知识冲突 = sigmoid 剂量-效应曲线, ED50 可从内部预测

## Round-by-Round Resolution Log

| Round | 主要关注 | 简化/现代化 | Top-2 Issues | 解决? | 剩余风险 |
|-------|---------|-----------|-------------|------|---------|
| 1 | 采样精度; 缺理论; contribution sprawl | logprob 替代采样; Exp 4 降级 | (1) 精确测量 (2) 理论 intuition | 是 | fallback plan |
| 2 | fallback strategy; multi-token | tiered analysis; first-diverging-token | (1) R² fallback (2) multi-token | 是 | 理论非严格证明 |

## Overall Evolution
- 方法从粗糙的多次采样进化为精确的 logprob 分析
- 贡献从 4 个实验精简为 3 个核心实验 + 1 个 appendix 扩展
- "Why Sigmoid?" section 将论文从纯经验提升到有机制 intuition
- tiered analysis strategy 确保了鲁棒性——任何曲线形状都有分析路径
- Drift 始终为 NONE——所有修改都加强而非偏离 Problem Anchor

## Final Status
- Anchor status: preserved
- Focus status: tight (3 实验围绕同一框架)
- Modernity status: appropriately frontier-aware (logprob, TransformerLens)
- Skeleton completeness: all steps covered
- Strongest parts: Hill 方程框架的清晰性 + illusory truth 的双向可发表性
- Remaining weaknesses: 理论非严格证明; 闭源模型无法测试
