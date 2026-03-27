# Review Summary

**Problem**: 语义等价 schema 扰动下的 tool use 误差曲线的受控测量
**Initial Approach**: IDEA-01+05+04+02 合并旗舰论文
**Date**: 2026-03-20
**Rounds**: 1 / 3
**Final Score**: 8.05 / 10
**Final Verdict**: READY (self-review mode)

## Problem Anchor

LLM tool-calling 准确率受 schema 表面形式影响的程度未知，需要受控因子实验框架隔离三维扰动效应。

## Skeleton

State A: Schema 格式无关紧要 → State B: Schema 是被忽视的关键变量
Path: 被忽视的自由度 → 因子方法论 → 非平凡结构 → SIS 指标 → 实用准则

## Round-by-Round Resolution Log

| Round | Main Reviewer Concerns | What This Round Simplified / Modernized | Top-2 Issues Targeted | Solved? | Remaining Risk |
|-------|-------------------------|------------------------------------------|-----------------------|---------|----------------|
| 1 | 理论框架偏弱; Venue readiness 不足 | 增加 attention 归因和相变理论; 增加 ICML 定位论证 | (1) 理论贡献 (2) 影响力论证 | Yes | Self-review bias |

## Overall Evolution

- 方法从 4 个独立 idea 合并为一篇聚焦的旗舰论文
- 理论贡献从无到有（attention 归因 + 相变假说）
- 语义等价验证从简单 BERTScore 升级为三层协议
- Drift avoided: 保持纯测量/诊断定位，不引入新训练方法

## Final Status

- Anchor status: **preserved**
- Focus status: **tight** — 一个框架 + 一个指标 + 一组发现
- Modernity status: **appropriately frontier-aware** — 使用 GPT 生成改写、BERTScore 控制、attention 分析
- Skeleton completeness: **all 5 steps covered**
- Strongest parts: 因子实验设计, SIS 指标定义, 剂量-响应分析
- Remaining weaknesses: Attention 归因的因果性; self-review bias
