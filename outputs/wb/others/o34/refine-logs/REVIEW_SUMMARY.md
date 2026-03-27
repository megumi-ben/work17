# Review Summary

**Problem**: 对抗性元数据下的工具选择劫持防御
**Initial Approach**: 三种路由机制系统性对比（raw / canonicalization / canon+random）
**Date**: 2026-03-20
**Rounds**: 2 / 3
**Final Score**: 8.4 / 10
**Final Verdict**: READY

## Problem Anchor
- 工具路由在对抗性元数据下极度脆弱（ASR 80-97%），缺乏有效运行时防御

## Skeleton
State A: 审稿人知道攻击强但防御弱，不知道防御可按攻击维度正交分解
State B: 理解四维攻击结构 + canonicalization/randomization 各自防御维度 + 正交组合的超加性效果
Path: 四维结构 → 维度盲区 → Canonicalization 机制 → Randomization 机制 → 正交性验证

## Round-by-Round Resolution Log

| Round | Main Concerns | Simplified / Modernized | Top-2 | Solved? | Risk |
|-------|--------------|--------------------------|-------|---------|------|
| 1 | 实现细节不足; 正交性未形式化 | 增加 prompt+edge case; 定义 OI | (1) Canon 实现 (2) OI 定义 | ✓ | 攻击复现 |

## Overall Evolution
- 方法从 high-level 概念变为可实现的技术规范（完整 prompt、JSON schema 约束、fallback 机制）
- 贡献从"两个模块的组合"变为"攻击空间的正交分解"（OI 形式化）
- 实验从庞大的全因子设计变为分层设计（pilot → full）
- 无 drift，无不必要的复杂性增加

## Final Status
- Anchor status: **preserved**
- Focus status: **tight** — 一个主贡献（正交分解）+ 一个支撑贡献（canonicalization 方法）
- Modernity status: **appropriately frontier-aware** — LLM 作为 extractor 使用合理
- Skeleton completeness: **all steps covered**
- Strongest parts: OI 形式化、分层实验设计、canonicalization 的信息提取 vs paraphrasing 的清晰区分
- Remaining weaknesses: 攻击复现验证、自适应攻击限制
