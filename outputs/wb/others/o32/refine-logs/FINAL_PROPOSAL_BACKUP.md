# Research Proposal (Backup): Minimax Tournament Design for Biased Non-Transitive LLM Judges

## Problem Anchor
- **核心问题**: 在 LLM judge 同时存在系统偏差（位置偏差 δ）和非传递性（循环密度 ε）的条件下，什么赛制能极小极大最优地恢复 n 个模型的真实排序？
- **瓶颈**: 现有赛制理论假设无偏+WST；LLM 评测实践缺乏理论指导。
- **Success condition**: 推导 tight 极小极大下界 + 匹配上界算法。

## 核心贡献
1. **噪声模型**: BTL + 位置偏差 δ + 低秩反对称非传递扰动 E（rank-r skew-symmetric matrix）
2. **极小极大下界**: 使用 Fano 不等式推导 Kendall tau 距离的极小极大速率，展示三个因子的贡献：信噪比、偏差幅度、非传递秩
3. **最优赛制**: 证明自适应配对（最大化去偏后的 Fisher 信息）是极小极大最优的赛制设计
4. **"负信息" 比较对**: 证明在非传递模型下，某些比较对的 Fisher 信息为负——它们引入循环混淆而非帮助排序。最优赛制必须主动回避这些对。

## 与 IDEA-06+05 的关系
- IDEA-06+05 (Debiased Swiss) 是本论文的 **实用特例** — 它在 BTL+偏差（无非传递性）下给出了具体的 Debiased-Swiss 方法
- 本论文 (IDEA-01) 是 **完整理论** — 处理偏差+非传递性的联合情形，给出极小极大下界
- 建议分两篇论文：IDEA-06+05 先发（理论+实证），IDEA-01 后发（纯理论，更深）

## Status
- **精炼程度**: 未经过完整精炼流程（Phase 4 聚焦于 IDEA-06+05）
- **建议**: 在 IDEA-06+05 论文完成后，单独运行 `/idea-refine` 进行深度精炼
