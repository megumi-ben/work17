# Screening Report

**Direction**: 推理深度与事实准确度的拮抗关系：多步推理中的幻觉级联放大效应
**Venue**: ICML
**Date**: 2026-03-19
**Ideas screened**: 6
**Composite weights**: novelty=0.25, venue=0.35, strategic=0.20, feasibility=0.20
**Screening model**: GPT-5.4 (xhigh reasoning) via Codex MCP

## Executive Summary

6 个候选 idea 经过三模块评估（新颖性交叉验证、ICML 审稿人模拟、战略适配评估），**1 个获得 PROCEED 推荐，5 个获得 PROCEED WITH CAUTION**。

**IDEA-11 (Reasoning Depth as Distribution Shift)** 以综合分 7.4/10 排名第一且是唯一达到 PROCEED 门槛的 idea。其核心优势在于提出了推理幻觉的全新归因机制——分布偏移而非优化不稳定——这是一个"解释层"创新，若成立可统一解释 reasoning RL、长 CoT、知识任务失败三类不相关现象。GPT-5.4 给出了 8.5/10 的新颖性评分（6 个 idea 中最高），ICML 审稿人模拟中 R2(Empiricist) 和 R3(Theoretician) 均给出 Accept。

**IDEA-01 (Percolation)** 和 **IDEA-06 (Optimal Stopping)** 并列第二梯队（综合分 6.7/6.4），各有独特理论/应用价值但都有需弥补的短板。IDEA-01 的 percolation 框架被 R3 高度评价但需证明不只是 curve fitting；IDEA-06 的应用价值最高但被 R3 指出理论深度不足。

**意外发现**: IDEA-05 (Counterfactual Editing) 在 Phase 2 中因低 risk/低 effort 被看好，但在 ICML 审稿模拟中得到 Reject——GPT-5.4 认为它太像 P01 的自然 follow-up，概念创新不够。建议降级到 ACL/EMNLP Findings。IDEA-02 (Knowledge Boundary) 因与 EKBM 等大量已有工作重叠，新颖性仅 4.5/10，同样被 ICML 审稿人集体 Reject。

## Per-Idea Detailed Reports

详见 `outputs/SCREENING_RANKED.md`，包含每个 idea 的完整三模块报告。

## Composite Score Summary

| Rank | Idea | Novelty (0.25) | Venue (0.35) | Strategic (0.20) | Feasibility (0.20) | **Composite** | Recommendation |
|------|------|:-:|:-:|:-:|:-:|:-:|---|
| 1 | IDEA-11: Distribution Shift | 8.5 | 7.3 | 7.4 | 6.0 | **7.4** | **PROCEED** |
| 2 | IDEA-01: Percolation | 7.0 | 6.0 | 7.4 | 7.0 | **6.7** | CAUTION |
| 3 | IDEA-06: Optimal Stopping | 6.5 | 5.3 | 7.4 | 7.0 | **6.4** | CAUTION |
| 4 | IDEA-09: Sparse Verification | 6.5 | 5.3 | 7.0 | 7.0 | **6.3** | CAUTION |
| 5 | IDEA-05: Counterfactual Editing | 5.5 | 3.3 | 6.6 | 9.0 | **5.7** | CAUTION |
| 6 | IDEA-02: Knowledge Boundary | 4.5 | 3.3 | 6.2 | 8.0 | **5.1** | CAUTION |

## PROCEED/CAUTION/ABANDON 分布

- **PROCEED**: 1 (IDEA-11)
- **PROCEED WITH CAUTION**: 5 (IDEA-01, 06, 09, 05, 02)
- **ABANDON**: 0

## GPT-5.4 独立推荐

GPT-5.4 的 ICML 天花板排序: **IDEA-11 > IDEA-01 > IDEA-06 ≈ IDEA-09 > IDEA-05 > IDEA-02**

建议:
- 冲 ICML 主会场高分: **IDEA-11** (Distribution Shift)
- 稳且工程可落地: IDEA-06 或 IDEA-09
- 理论漂亮但风险高: IDEA-01
- IDEA-05/02 更适合 ACL/EMNLP Findings
