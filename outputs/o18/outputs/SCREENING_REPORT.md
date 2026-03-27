# Screening Report

**Direction**: 长上下文中"证据定位失败"与"证据使用失败"的可分离建模
**Venue**: ICML
**Date**: 2026-03-19
**Ideas screened**: 6
**Composite weights**: novelty=0.25, venue=0.35, strategic=0.20, feasibility=0.20

## Executive Summary

对6个候选idea进行了完整的三模块筛选：新颖性验证（Module A, gpt-5.4 交叉验证）、ICML审稿模拟（Module B, 3位审稿人+meta review）、战略评估（Module C, 5维度量化）。

**核心发现**：IDEA-09（Identifiability Theory）是唯一达到 PROCEED 阈值（7.6/10）的idea，在ICML审稿模拟中获得了 Accept 裁决（R2和R3均给出 Accept）。其理论贡献——证明黑盒场景下两类失败的可辨识性条件——被审稿人视为"最ICML-shaped"的工作。

**重要建议**：将 IDEA-09（理论）与 IDEA-01 BiPPL（诊断工具）合并为一篇论文，形成"Theory + Method + Experiments"的完整叙事。单独的 BiPPL venue score 仅 4.7（Weak Accept），但与理论结合后可显著提升。

**出乎意料的发现**：
- IDEA-10（Channel Capacity）新颖性最高（8.5/10），但因 synthetic 味道过重被 R1/R2 质疑，venue score 仅 5.3
- IDEA-05（Addressability）虽然最便宜最快（1-2周），但新颖性不足（4.5/10），R&R和LongCite已有类似工作
- IDEA-04（Hierarchical Sampling）被审稿人认为是"统计 bookkeeping"，venue score 最低（3.3）

详细的 per-idea 报告见 `outputs/SCREENING_RANKED.md`。
