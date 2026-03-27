# Screening Report

**Direction**: 面向 Judge Model 偏置的可交换评测协议设计
**Venue**: ICML
**Date**: 2026-03-19
**Ideas screened**: 6
**Composite weights**: novelty=0.25, venue=0.35, strategic=0.20, feasibility=0.20

## Executive Summary

对 6 个候选 idea 进行了三维度深度筛选（新颖性 × ICML 审稿人模拟 × 战略匹配度），结果分为两个梯队：

**第一梯队（PROCEED，composite ≥ 7.0）**：3 个 idea 通过全部筛选：
1. **IDEA-01 SymmetryAudit** (7.3) — 统一可交换性检验框架，填补 G1+G3 两个核心空白
2. **IDEA-07 Conformal Rank Intervals** (7.3) — bias-robust leaderboard 区间，应用价值最高（R1 给出 Accept）
3. **IDEA-08 Randomization Lower Bounds** (7.0) — 理论锚点，R3 (Theoretician) 给出 Accept

**第二梯队（CAUTION，5.0-6.9）**：3 个 idea 需要改进或合并：
4. IDEA-02 Half-Swap (6.5) — 实用但理论新意不足，建议与 IDEA-08 组合
5. IDEA-06 Conditional Self-Preference (6.1) — 与 Play Favorites 区分度不够
6. IDEA-04 Bias Commutativity (5.6) — 建议并入 IDEA-01 作为 case study

**战略建议**：最佳 ICML 投稿路径有两条：
- **路径 A**：IDEA-08 (theory) + IDEA-01 (method) + IDEA-02 (protocol) 组成一篇完整论文，标题类似 "Randomization Is Necessary and Sufficient: Exchangeability Tests for Unbiased LLM Evaluation"
- **路径 B**：IDEA-07 单独成篇 "Bias-Robust Leaderboards via Conformal Rank Intervals"，聚焦 trustworthy benchmarking

GPT-5.4 的独立推荐与此一致：选 3 个继续推进时选 IDEA-08 > IDEA-07 ≈ IDEA-01。

## 详细评审结果

详见 `outputs/SCREENING_RANKED.md`，包含每个 idea 的完整三模块评审报告。

## 方法论说明

- **Module A (Novelty)**: 通过 WebSearch 多轮检索 + GPT-5.4 (xhigh reasoning) 交叉验证
- **Module B (Venue)**: GPT-5.4 模拟 3 位 ICML 审稿人（Applied/Empiricist/Theoretician）+ Meta Review
- **Module C (Strategic)**: Claude 基于 5 维度（Longevity/Roadmap/Application/Uniqueness/Iteration）评估
- **Composite**: 加权平均（novelty 0.25 + venue 0.35 + strategic 0.20 + feasibility 0.20）
- **Feasibility scores**: 基于 CPU/API 可行性评估（所有 idea 均无需 GPU）
